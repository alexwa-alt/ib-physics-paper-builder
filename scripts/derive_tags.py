"""Turn the raw, syllabus-independent tags into the site's tags.json, plus a syllabus-status rating.

Free to run (no AI): change tagging/mapping/eras.yaml, run this again, and the site's tags change.

  python scripts/derive_tags.py                  # every bank that has raw tags
  python scripts/derive_tags.py --bank physics-p2
  python scripts/derive_tags.py --report         # also print the cross-check disagreements

Each tags.json record keeps everything scripts/tag.py writes (status, subpoints, section_ok, difficulty, text, type /
types / skills, marks, model, updated) and adds:
  era            which guide the question was set under (guide2025, guide2016, ...)
  currency       current | partly | legacy: is it examinable under the CURRENT guide?
  currency_share share of marks (or parts) covered, 0-1
  currency_why   a one-line reason for staff
  level_now      sl / hl / null: the level of the objective now (needs syllabus.json levels; null when unknown)
  concepts, keywords, old_topics, check   (check = cross-check flags, see below)
"""
import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import raw_tags  # noqa: E402
from common import ROOT, bank_paths, get_bank, iter_banks, load_config, load_json, save_json  # noqa: E402

MAPPING = ROOT / "tagging" / "mapping" / "eras.yaml"

CT_TO_TYPE = {   # command term -> the Paper 2 "types" ids in config.yaml (theory_types)
    "state": "recall", "define": "recall", "identify": "recall", "list": "recall", "label": "recall",
    "measure": "recall", "describe": "explanation", "explain": "explanation", "outline": "explanation",
    "discuss": "explanation", "justify": "explanation", "comment": "explanation", "compare": "explanation",
    "compare and contrast": "explanation", "contrast": "explanation", "distinguish": "explanation",
    "evaluate": "explanation", "show": "explanation", "derive": "explanation",
    "calculate": "calculation", "determine": "calculation", "estimate": "calculation", "solve": "calculation",
    "deduce": "calculation", "find": "calculation",
    "sketch": "data", "plot": "data", "draw": "data", "annotate": "data", "construct": "data",
    "suggest": "application", "predict": "application"}


def load_mapping(path=MAPPING):
    m = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    import concepts
    table = concepts.load_table()                    # tagging/mapping/concepts.yaml, built by scripts/concepts.py
    m.setdefault("aliases", {**table.get("aliases", {}), **table.get("force", {})})
    return m


def canonical(tags, aliases):
    """A copy of the raw tags with concept names replaced by their canonical names (raw tags are never changed)."""
    if not aliases:
        return tags
    import concepts
    out = dict(tags, concepts=concepts.apply_aliases(tags["concepts"], aliases))
    out["parts"] = [dict(p, concepts=concepts.apply_aliases(p["concepts"], aliases)) for p in tags.get("parts") or []]
    return out


def era_of(year, mapping):
    for e in mapping["eras"]:
        if year is not None and e["first_year"] <= year <= e["last_year"]:
            return e["id"]
    return None


def question_year(q):
    years = [r.get("year") for r in q.get("refs", []) if r.get("year")]
    return max(years) if years else None      # a merged question is current if ANY paper that used it is


def to_site_code(code):
    """Current-guide id 'A.2.3' -> the config.yaml numbering '1.2.3' (theme A = 1 ... E = 5)."""
    letter, rest = code.split(".", 1)
    return f"{ord(letter) - 64}.{rest}"


def section_of(code):
    return ".".join(to_site_code(code).split(".")[:2])


def links_for(obj, mapping):
    """An object's (question's or part's) links to the CURRENT guide; other guides' links are kept but unused here."""
    return (obj.get("links") or {}).get(mapping["current_guide"], [])


def _best(links, min_conf):
    """The strongest usable link per objective: full beats partial beats none."""
    rank = {"full": 2, "partial": 1, "none": 0}
    best = {}
    for l in links:
        if l["confidence"] < min_conf:
            continue
        if l["code"] not in best or rank[l["coverage"]] > rank[best[l["code"]]["coverage"]]:
            best[l["code"]] = l
    return best


def _score(links, concepts, retired, min_conf, skills=(), examined=()):
    """0, 0.5 or 1: how far the current guide covers this part.

    Skills rule: the syllabus file lists content objectives only, but skills such as handling uncertainties, taking
    readings or planning an investigation are examined whatever the topic. A part with no content coverage that
    tests one of `examined` (eras.yaml: skills_still_examined) therefore counts as covered."""
    if concepts and all(c in retired for c in concepts):
        return 0.0
    if set(skills) & set(examined):
        return 1.0
    best = _best(links, min_conf)
    return max(({"full": 1.0, "partial": 0.5, "none": 0.0}[l["coverage"]] for l in best.values()), default=0.0)


def currency(tags, mapping):
    """(label, share, why). A part's weight is its marks; with no marks, every part counts equally."""
    cfg = mapping.get("currency", {})
    retired = set(mapping.get("retired_concepts") or [])
    mc = cfg.get("min_confidence", 0.5)
    examined = mapping.get("skills_still_examined") or []
    parts = tags.get("parts") or []
    if parts:
        weights = [p["marks"] if p.get("marks") else None for p in parts]
        if any(w is None for w in weights):
            weights = [1] * len(parts)
        scores = [_score(links_for(p, mapping) or links_for(tags, mapping), p["concepts"] or tags["concepts"], retired, mc, p["skills"], examined)
                  for p in parts]
        total = sum(weights) or 1
        share = sum(w * s for w, s in zip(weights, scores)) / total
        gone = [p["label"] for p, s in zip(parts, scores) if s == 0]
    else:
        skills = ["practical"] if tags.get("mcq_type") == "practical" else []
        share = _score(links_for(tags, mapping), tags["concepts"], retired, mc, skills, examined + ["practical"])
        gone = []
    if share >= cfg.get("current_min", 0.9):
        label = "current"
    elif share >= cfg.get("partly_min", 0.4):
        label = "partly"
    else:
        label = "legacy"
    why = {"current": "covered by the current guide",
           "partly": "parts " + ", ".join(gone) + " are not in the current guide" if gone
           else "only partly covered by the current guide",
           "legacy": "not covered by the current guide"}[label]
    return label, round(share, 2), why


def cross_check(tags, mapping):
    """Flags when the AI's direct links and the concept table disagree (both must say something to compare)."""
    table = mapping.get("concept_map") or {}
    from_table = {to for c in tags["concepts"] for to in table.get(c, [])}
    direct = {l["code"] for l in links_for(tags, mapping) if l["coverage"] != "none"}
    flags = []
    if from_table and direct and not any(d.split(".")[:2] == t.split(".")[:2] for d in direct for t in from_table):
        flags.append("concept table and AI disagree on the topic")
    unknown = [c for c in tags["concepts"] if table and c not in table]
    if unknown:
        flags.append("concepts not in the table: " + ", ".join(unknown[:4]))
    return flags


def derive_one(q, raw, check, mapping, now=""):
    """One question's tags.json record from its raw record; None if the raw answer says it is unusable."""
    tags = canonical(raw["tags"], mapping.get("aliases"))
    if tags.get("unreadable"):
        return None
    year = question_year(q)
    era = era_of(year, mapping)
    parts = tags.get("parts") or []
    links = links_for(tags, mapping) + [l for p in parts for l in links_for(p, mapping)]
    best = _best(links, mapping.get("currency", {}).get("min_confidence", 0.5))
    ranked = sorted(best.values(), key=lambda l: (-{"full": 2, "partial": 1, "none": 0}[l["coverage"]],
                                                  -l["confidence"], l["code"]))
    valid = check.get("valid_codes")
    codes = []
    for l in ranked:
        c = to_site_code(l["code"])
        if valid and c not in valid:                  # an objective-level code the syllabus file lacks: use the topic
            c = ".".join(c.split(".")[:2])
            if c not in valid:
                continue
        if c not in codes:
            codes.append(c)
    out = {"status": "done", "subpoints": codes[:3], "section_ok": True, "suggested_section": None,
           "difficulty": tags["difficulty"], "text": tags.get("text") or tags["summary"]}
    if check["kind"] == "mcq":
        out["type"] = tags["mcq_type"]
    elif check.get("focus") == "theory":
        types = [CT_TO_TYPE.get(p["command_term"]) for p in parts]
        out["types"] = [t for t in dict.fromkeys(types) if t and t in check["skills_allowed"]]
    else:
        sk = [s for p in parts for s in p["skills"] if s in check["skills_allowed"]]
        out["skills"] = list(dict.fromkeys(sk))
    if parts or q.get("total"):
        out["marks"] = q.get("total") or sum(p["marks"] or 0 for p in parts) or None
    label, share, why = currency(tags, mapping)
    out.update({"era": era, "currency": label, "currency_share": share, "currency_why": why,
                "level_now": None, "concepts": tags["concepts"], "keywords": tags["keywords"],
                "old_topics": sorted({l["code"] for obj in [tags] + parts
                                     for g, ls in (obj.get("links") or {}).items()
                                     if g != mapping["current_guide"] for l in ls}),
                "check": cross_check(tags, mapping), "model": raw.get("model"), "updated": now})
    if tags.get("option"):
        out["option"] = tags["option"]
    return out


def file_under_sections(data, tags):
    """Give each section-less question the section of its first learning objective (1.1.5 -> 1.1).

    Papers on the current syllabus carry no topic headings, so extract.py finds no section and the site's Topic filter
    would be empty. A section filled in here is marked "section_from": "tags" so a later run, after the tags change,
    may update it; a section from anywhere else (page headings, place.py) is never touched.
    Returns how many questions changed."""
    valid = {s["code"] for s in data.get("sections", [])}
    changed = 0
    for q in data.get("questions", []):
        if q.get("section") and q.get("section_from") != "tags":
            continue
        subs = (tags.get(q["id"]) or {}).get("subpoints") or []
        sec = ".".join(subs[0].split(".")[:2]) if subs else None
        if sec not in valid:
            sec = None
        if sec != q.get("section"):
            changed += 1
        if sec:
            q["section"], q["chapter"], q["section_from"] = sec, int(sec.split(".")[0]), "tags"
        else:
            q["section"] = q["chapter"] = None
            q.pop("section_from", None)
    return changed


def derive_bank(cfg, bank, mapping, now=""):
    """Write the bank's tags.json from tagging/raw. Returns (written, skipped_ids, flagged_ids)."""
    paths = bank_paths(cfg, bank["id"])
    qdata = load_json(paths["questions"]) or {}
    questions = qdata.get("questions", [])
    raws = raw_tags.load_raw(bank["id"])
    syl = load_json(paths["syllabus"]) or {}
    check = {"kind": bank["kind"], "focus": bank.get("focus"),
             "valid_codes": {o["code"] for o in syl.get("objectives", [])} or None,
             "skills_allowed": set(cfg["theory_types"] if bank.get("focus") == "theory" else cfg["skills"])
             if bank["kind"] == "structured" else set()}
    tags, skipped, flagged = {}, [], []
    for q in questions:
        raw = raws.get(q["id"])
        rec = derive_one(q, raw, check, mapping, now) if raw else None
        if rec is None:
            skipped.append(q["id"])
            continue
        tags[q["id"]] = rec
        if rec["check"]:
            flagged.append(q["id"])
    if tags:
        save_json(paths["tags"], tags)
        if file_under_sections(qdata, tags):
            save_json(paths["questions"], qdata, compact=True)
    return len(tags), skipped, flagged


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()
    cfg, mapping = load_config(), load_mapping()
    for _id, bank in iter_banks(cfg):
        if args.bank and bank["id"] != args.bank:
            continue
        if not raw_tags.raw_path(bank["id"]).exists():
            continue
        n, skipped, flagged = derive_bank(cfg, bank, mapping)
        print(f"{bank['id']}: wrote tags for {n} questions; {len(skipped)} without usable raw tags; "
              f"{len(flagged)} flagged by the cross-check")
        if args.report:
            for qid in flagged:
                print("  flagged:", qid)


if __name__ == "__main__":
    main()
