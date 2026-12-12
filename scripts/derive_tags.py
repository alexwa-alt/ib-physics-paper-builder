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
import json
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


STRONG_LINK = 0.6               # a full link at least this confident is never overridden by a concept decision
SKILL_CONCEPTS = set()          # filled by load_mapping


def load_mapping(path=MAPPING):
    m = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    import concepts
    table = concepts.load_table()                    # tagging/mapping/concepts.yaml, built by scripts/concepts.py
    m.setdefault("aliases", {**table.get("aliases", {}), **table.get("force", {})})
    cl = Path(path).parent / "concept_links.json"      # one decision per concept, from scripts/recheck_currency.py
    links = json.loads(cl.read_text(encoding="utf-8")) if cl.exists() else {}
    m["concept_links"] = {c: d for c, d in links.items() if d.get("coverage") in ("full", "partial") and d.get("codes")}
    m["skill_concepts"] = {c for c, d in links.items() if d.get("coverage") == "skill"}
    m["uncovered_concepts"] = {c for c, d in links.items() if d.get("coverage") == "none"}
    pr = Path(path).parent / "promotions.json"          # demoted questions the mapping audit re-linked (scripts/audit_mapping.py promote)
    m["promotions"] = json.loads(pr.read_text(encoding="utf-8")) if pr.exists() else {}
    SKILL_CONCEPTS.clear()
    SKILL_CONCEPTS.update(m["skill_concepts"])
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
    if concepts and concepts[0] in SKILL_CONCEPTS:      # a tool / inquiry skill (concept_links.json: "skill")
        return 1.0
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


BAND_TO_LEVEL = {1: 1, 2: 1, 3: 2, 4: 3, 5: 3}     # five bands to the older three levels the paper builders use


def load_bands():
    """{question id: band 1-5} from tagging/difficulty.json (scripts/rank_difficulty.py), overridden by difficulty-images.json."""
    out = {}
    for name in ("difficulty.json", "difficulty-images.json", "difficulty-images-p2.json"):      # the image-based ranking of diagram questions overrides
        p = ROOT / "tagging" / name
        if p.exists():
            out.update(json.loads(p.read_text()))
    return out


def with_concept_links(tags, mapping, current_era=False):
    """A question with no usable current-guide link of its own gets the links decided for its first concept that has
    a decision (tagging/mapping/concept_links.json, see scripts/recheck_currency.py). Its own links always win."""
    table = mapping.get("concept_links")
    guide, mc = mapping["current_guide"], mapping.get("currency", {}).get("min_confidence", 0.5)
    own = links_for(tags, mapping) + [l for p in tags.get("parts") or [] for l in links_for(p, mapping)]
    uncovered = mapping.get("uncovered_concepts") or ()
    if own and not current_era and (tags.get("concepts") or [None])[0] in uncovered and not any(
            l["coverage"] == "full" and l["confidence"] >= STRONG_LINK for l in own):
        # The concept was judged outside the current guide and the question's own links are only partial or weak: a
        # forced fit to the nearest objective. The concept decision wins, so the question counts as not covered.
        strip = lambda o: dict(o, links={g: ([] if g == guide else ls) for g, ls in (o.get("links") or {}).items()})  # noqa: E731
        return dict(strip(tags), parts=[strip(p) for p in tags.get("parts") or []])
    if not table or _best(own, mc):
        return tags
    for c in tags.get("concepts") or []:
        d = table.get(c)
        if d:
            new = [{"code": code, "coverage": d["coverage"], "confidence": max(d.get("confidence", 0.7), mc),
                    "note": "concept re-check"} for code in d["codes"]]
            return dict(tags, links=dict(tags.get("links") or {}, **{guide: new}))
    return tags


def derive_one(q, raw, check, mapping, now="", bands=None):
    """One question's tags.json record from its raw record; None if the raw answer says it is unusable."""
    tags = canonical(raw["tags"], mapping.get("aliases"))
    if tags.get("unreadable"):
        return None
    tags = with_concept_links(tags, mapping, (question_year(q) or 0) >= 2025)   # a 2025+ paper is the current guide by definition
    promo = (mapping.get("promotions") or {}).get(q.get("id"))
    if promo and not _best(links_for(tags, mapping), mapping.get("currency", {}).get("min_confidence", 0.5)):
        tags = dict(tags, links=dict(tags.get("links") or {}, **{mapping["current_guide"]: promo}))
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
    band = (bands or {}).get(q.get("id"))
    if band:                      # ranked within its topic: five bands; `difficulty` (1-3) follows it for the paper builders
        out["band"] = band
        out["difficulty"] = BAND_TO_LEVEL[band]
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
    # No mark scheme (structured: none found in the paper's markscheme file; multiple choice: no answer letter). The site hides
    # these by default (a checkbox at the bottom of the filters shows them).
    no_ms = (not q.get("answer")) if check["kind"] == "mcq" else q.get("ms_status") == "missing"
    if no_ms:
        out["no_ms"] = True
    label, share, why = currency(tags, mapping)
    out.update({"era": era, "currency": label, "currency_share": share, "currency_why": why,
                "level_now": None, "concepts": tags["concepts"], "keywords": tags["keywords"],
                "old_topics": sorted({l["code"] for obj in [tags] + parts
                                     for g, ls in (obj.get("links") or {}).items()
                                     if g != mapping["current_guide"] for l in ls}),
                "check": cross_check(tags, mapping), "model": raw.get("model"), "updated": now})
    # The option letter comes from the paper's own "Option A" heading (read by ingest_ib.py), which is more reliable than
    # the AI's guess: the AI left it out for about 60% of option questions and named one for a question with no option.
    letter = (q.get("option") or {}).get("letter") if isinstance(q.get("option"), dict) else None
    if letter or (not q.get("option") and "option" not in q and tags.get("option")):
        out["option"] = letter or tags["option"]
    return out


def legacy_sections(mapping, data):
    """The old option sub-topics as site sections: ({"A.1": "6.1", ...}, chapters, sections).

    Option A-D become topics numbered after the bank's current ones (6 = A ... 9 = D if there are five themes);
    "A.3" becomes section "6.3". Only the lookup is built here; file_under_sections adds the ones in use."""
    titles = mapping.get("old_option_topics") or {}
    top = max((c["num"] for c in data.get("chapters", []) if not c.get("legacy")), default=0)
    codes, chapters, sections = {}, {}, {}
    for old, title in titles.items():
        letter, n = old.split(".")
        ch = top + ord(letter) - 64
        codes[old] = f"{ch}.{n}"
        chapters[ch] = {"num": ch, "title": f"Old syllabus, {mapping['old_topics'][letter]}", "legacy": True}
        sections[f"{ch}.{n}"] = {"code": f"{ch}.{n}", "title": f"{old} {title}", "chapter": ch, "legacy": True}
    return codes, chapters, sections


def file_under_sections(data, tags, mapping=None):
    """Give each section-less question a topic section, so the site's Topic filter has something to list.

    1. The section of its first current-guide learning objective (1.1.5 -> 1.1). Papers on the current syllabus carry
       no topic headings, so extract.py finds no section.
    2. Failing that, its 2016-guide option sub-topic (old_option_topics in eras.yaml, e.g. Option C.3 Fibre optics),
       filed under extra "Old syllabus" topics that are added to the bank's section list when used.
    A section filled in here is marked "section_from": "tags" so a later run, after the tags change, may update it; a
    section from anywhere else (page headings, place.py) is never touched. Returns how many questions changed."""
    data["sections"] = [s for s in data.get("sections", []) if not s.get("legacy")]   # rebuilt below
    data["chapters"] = [c for c in data.get("chapters", []) if not c.get("legacy")]
    valid = {s["code"] for s in data.get("sections", [])}
    codes, leg_ch, leg_sec = legacy_sections(mapping or {}, data)
    used = set()
    changed = 0
    for q in data.get("questions", []):
        if q.get("section") and q.get("section_from") != "tags":
            continue
        rec = tags.get(q["id"]) or {}
        subs = rec.get("subpoints") or []
        sec = ".".join(subs[0].split(".")[:2]) if subs else None
        if sec not in valid:
            sec = next((codes[o] for o in rec.get("old_topics") or [] if o in codes), None)
            if sec:
                used.add(sec)
        if sec != q.get("section"):
            changed += 1
        if sec:
            q["section"], q["chapter"], q["section_from"] = sec, int(sec.split(".")[0]), "tags"
        else:
            q["section"] = q["chapter"] = None
            q.pop("section_from", None)
    for code in sorted(used, key=lambda c: tuple(map(int, c.split(".")))):
        data["sections"].append(leg_sec[code])
        if leg_sec[code]["chapter"] not in {c["num"] for c in data["chapters"]}:
            data["chapters"].append(leg_ch[leg_sec[code]["chapter"]])
    data["chapters"].sort(key=lambda c: c["num"])
    return changed


def derive_bank(cfg, bank, mapping, now=""):
    """Write the bank's tags.json from tagging/raw. Returns (written, skipped_ids, flagged_ids)."""
    paths = bank_paths(cfg, bank["id"])
    qdata = load_json(paths["questions"]) or {}
    questions = qdata.get("questions", [])
    raws = raw_tags.load_raw(bank["id"])
    bands = load_bands()
    syl = load_json(paths["syllabus"]) or {}
    check = {"kind": bank["kind"], "focus": bank.get("focus"),
             "valid_codes": {o["code"] for o in syl.get("objectives", [])} or None,
             "skills_allowed": set(cfg["theory_types"] if bank.get("focus") == "theory" else cfg["skills"])
             if bank["kind"] == "structured" else set()}
    tags, skipped, flagged = {}, [], []
    for q in questions:
        raw = raws.get(q["id"])
        rec = derive_one(q, raw, check, mapping, now, bands) if raw else None
        if rec is None:
            skipped.append(q["id"])
            continue
        tags[q["id"]] = rec
        if rec["check"]:
            flagged.append(q["id"])
    if tags:
        save_json(paths["tags"], tags)
        before = json.dumps(qdata, sort_keys=True)
        file_under_sections(qdata, tags, mapping)
        if json.dumps(qdata, sort_keys=True) != before:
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
