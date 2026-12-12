"""Audit how well questions are mapped to the current guide's objectives.

Why: the mapping (tags.json "subpoints") came from AI passes that were only checked against each other. This measures the
real error rate on a stratified random sample of the OLD papers (2025 papers are left out: they were written for the current guide).

Steps (each can be run alone):
  sample   Draw the sample (seeded, so it is repeatable) -> tagging/audit/sample.json. Free.
  free     Free sanity check of the 2025 papers (no AI): links that disagree with where the question's concept lives.
  run      An independent "auditor" (Claude, looking at the question image, NOT shown the existing mapping) says which
           objective(s) of the current guide the question assesses, or "none" -> tagging/audit/results.jsonl (resumable).
  report   Compares the auditor with the existing mapping -> tagging/audit/report.md and disagreements.csv. Free.

Verdict for each question (auditor vs existing):
  exact        some objective is in both lists
  same_topic   different objective, same topic (e.g. A.2 in both)
  same_theme   different topic, same theme letter (A-E)
  wrong_theme  no theme in common
  agree_none   both say the current guide does not cover it
  forced_link  existing mapping links it but the auditor says the guide does not cover it
  missed_link  existing mapping has no link but the auditor finds one

Usage: python scripts/audit_mapping.py {sample|free|run|report|all} [--dry-run] [--per-stratum N] [--max-usd 10]
"""
import argparse
import collections
import concurrent.futures as cf
import csv
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from common import SITE, load_config, iter_banks  # noqa: E402

AUDIT = ROOT / "tagging" / "audit"
SAMPLE, RESULTS = AUDIT / "sample.json", AUDIT / "results.jsonl"
BANKS = ("p1a", "p1b", "p2")
PRICE_IN, PRICE_OUT, PRICE_CACHE = 3.0, 15.0, 0.3      # per million tokens; deliberately on the high side for the budget check
MAX_EDGE = 1568
SEED = 20261211

# stratum -> sample size. Strata are a partition: demoted first, then unlinked, then era x bank (linked questions only).
TARGETS = {"demoted": 70, "unlinked": 70,
           "guide2016:p1a": 80, "guide2016:p1b": 25, "guide2016:p2": 80,
           "guide2009:p1a": 100, "guide2009:p2": 100, "guide1999:p1a": 100, "guide1999:p2": 100}


def ib_code(code):
    parts = code.rstrip("h").split(".")
    return ".".join([chr(64 + int(parts[0]))] + parts[1:])


def raw_links():
    """id -> the tagger's own guide2025 links (before the concept table demoted any), from the raw tag files."""
    out = {}
    for p in sorted((ROOT / "tagging" / "raw").glob("physics-p*.jsonl")):
        if p.name.endswith(".rejected.jsonl"):
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                out[r["id"]] = (r.get("tags") or {}).get("links", {}).get("guide2025", [])
    return out


def load_bank(bank):
    d = json.loads((SITE / "data" / bank / "questions.json").read_text())
    qs = {q["id"]: q for q in d["questions"]}
    t = json.loads((SITE / "data" / bank / "tags.json").read_text())
    return qs, t.get("questions", t.get("tags", t)), d.get("kind")


def strata():
    """{stratum: [(bank, id)]} for the old papers."""
    raw = raw_links()
    out = collections.defaultdict(list)
    for bank in BANKS:
        _, tags, _ = load_bank(bank)
        for qid, t in tags.items():
            era = t.get("era")
            if era == "guide2025":
                continue
            linked = bool(t.get("subpoints"))
            tagger = [l for l in raw.get(qid, []) if l.get("coverage") in ("full", "partial")]
            if not linked and tagger:
                key = "demoted"
            elif not linked:
                key = "unlinked"
            else:
                key = f"{era}:{bank}"
            out[key].append((bank, qid))
    return out


def cmd_sample(args):
    st = strata()
    rnd = random.Random(SEED)
    sample = []
    for key, n in TARGETS.items():
        pool = sorted(st.get(key, []))
        n = min(n, len(pool)) if not args.per_stratum else min(args.per_stratum, len(pool))
        for bank, qid in rnd.sample(pool, n):
            sample.append({"stratum": key, "bank": bank, "id": qid})
    AUDIT.mkdir(parents=True, exist_ok=True)
    SAMPLE.write_text(json.dumps({"seed": SEED, "sizes": {k: len(v) for k, v in st.items()}, "items": sample}, indent=0))
    print(f"sample of {len(sample)} questions")
    for k in TARGETS:
        print(f"  {k:16s} {sum(1 for s in sample if s['stratum'] == k):4d} of {len(st.get(k, []))}")
    return sample


def cmd_extend(args):
    """Add every demoted question not yet in the sample (so all of them get audited)."""
    meta = json.loads(SAMPLE.read_text())
    have = {i["id"] for i in meta["items"]}
    add = [{"stratum": "demoted", "bank": b, "id": q} for b, q in sorted(strata().get("demoted", [])) if q not in have]
    meta["items"] += add
    SAMPLE.write_text(json.dumps(meta, indent=0))
    print(f"added {len(add)} demoted questions; sample is now {len(meta['items'])}")


PROMOTE_CONF = 0.7


def cmd_promote(args):
    """Re-promote demoted questions where the auditor found a confident link (full, or partial with confidence >= 0.7).
    Writes tagging/mapping/promotions.json {id: [links]}, which derive_tags.py injects for a question with no usable link."""
    rows = json.loads((AUDIT / "rows.json").read_text())
    promo, kept = {}, 0
    for r in rows:
        if r["stratum"] != "demoted" or r["verdict"] != "missed_link":
            continue
        conf = float(r.get("confidence") or 0)
        if r["covered"] == "full" or (r["covered"] == "partial" and conf >= PROMOTE_CONF):
            promo[r["id"]] = [{"code": c, "coverage": r["covered"], "confidence": max(conf, 0.5), "note": "mapping audit"}
                              for c in r["codes"][:3]]
        else:
            kept += 1
    out = ROOT / "tagging" / "mapping" / "promotions.json"
    out.write_text(json.dumps(dict(sorted(promo.items())), indent=0))
    print(f"promoted {len(promo)} demoted questions; {kept} stay demoted (auditor links were low-confidence partial)")


def cmd_free(args):
    """2025 papers: a link whose theme none of the question's concepts is ever linked to elsewhere (needs >= 3 other questions)."""
    concept_theme = collections.defaultdict(collections.Counter)
    rows = []
    for bank in BANKS:
        _, tags, _ = load_bank(bank)
        for qid, t in tags.items():
            letters = {ib_code(c)[0] for c in t.get("subpoints", [])}
            for c in t.get("concepts", [])[:2]:
                for L in letters:
                    concept_theme[c][L] += 1
            rows.append((bank, qid, t, letters))
    flagged, n = [], 0
    for bank, qid, t, letters in rows:
        if t.get("era") != "guide2025" or not letters:
            continue
        n += 1
        lead = (t.get("concepts") or [None])[0]
        seen = concept_theme.get(lead)
        if not seen or sum(seen.values()) < 4:
            continue
        common = {L for L, k in seen.items() if k / sum(seen.values()) >= 0.15}
        if not letters & common:
            flagged.append((bank, qid, sorted(letters), lead, dict(seen)))
    print(f"2025 papers with a link: {n}; links whose theme disagrees with where the lead concept usually lives: {len(flagged)}")
    for f in flagged:
        print("  ", f)
    AUDIT.mkdir(parents=True, exist_ok=True)
    (AUDIT / "free-check-2025.json").write_text(json.dumps({"checked": n, "flagged": flagged}, indent=1))
    return flagged


def guide_text():
    syl = json.loads((SITE / "data" / "syllabus.json").read_text())
    return "\n".join(f'{ib_code(o["code"])} [{o["level"].upper()}] {o["text"]}' for o in syl["objectives"]), \
        {ib_code(o["code"]) for o in syl["objectives"]}


PROMPT = """You are an expert IB Physics examiner auditing a question bank. Below is the complete list of objectives of the CURRENT IB Physics
guide (first assessed 2025), each marked [SL] (everyone) or [HL] (higher level only). Themes are A-E (A Space, time and motion; B The particulate
nature of matter; C Wave behaviour; D Fields; E Nuclear and quantum physics).

{guide}

You will be shown one past-paper question (an image, possibly several pages). It may come from an older course, so some questions are about
content the current guide no longer contains. Decide independently, from the physics the question actually assesses:
- "codes": the 1-4 objectives of the list above that the question mainly assesses, best first (copy codes exactly, e.g. "B.2.3");
  leave empty if the current guide does not cover what the question asks.
- "covered": "full" if the objectives cover it, "partial" if only some of it, "none" if not covered at all.
- "confidence": 0.0-1.0.
- "reason": one short sentence.
Be strict about "none": use it only when you cannot point to any objective (for example dropped option topics). Skills such as uncertainties,
graphs or experimental design count as covered only if an objective in the list names them.
Answer with JSON only: {{"codes": ["B.2.3"], "covered": "full|partial|none", "confidence": 0.8, "reason": "..."}}"""


def content_for(bank, q, kind, guide, dry=False):
    from tag_raw import image_part
    ref = (q.get("refs") or [{}])[0]
    label = f'Question "{q["id"]}" - {ref.get("year")} {ref.get("session", "")}, paper {ref.get("component")}'
    if kind != "mcq" and q.get("total"):
        label += f', {q["total"]} marks'
    content = [{"type": "text", "text": PROMPT.format(guide=guide), "cache_control": {"type": "ephemeral"}},
               {"type": "text", "text": label}]
    tokens = len(guide) // 4
    for i, pg in enumerate(q.get("pages") or [{"image": q["image"]}]):
        blocks, tk = image_part(SITE / pg["image"], MAX_EDGE, dry)
        content += [{"type": "text", "text": f"Page {i + 1}:"}] + blocks
        tokens += tk
    return content, tokens


def done_ids():
    if not RESULTS.exists():
        return set()
    return {json.loads(l)["id"] for l in RESULTS.read_text().splitlines() if l.strip()}


def cmd_run(args):
    sample = json.loads(SAMPLE.read_text())["items"]
    guide, valid = guide_text()
    todo = [s for s in sample if s["id"] not in done_ids()]
    banks = {b: load_bank(b) for b in BANKS}
    est_in = sum(content_for(s["bank"], banks[s["bank"]][0][s["id"]], banks[s["bank"]][2], guide, dry=True)[1] - len(guide) // 4
                 for s in todo)
    est = (est_in * PRICE_IN + len(todo) * (len(guide) // 4) * PRICE_CACHE + len(todo) * 150 * PRICE_OUT) / 1e6
    print(f"{len(todo)} questions to audit (of {len(sample)}); estimated cost about US${est:.2f}")
    if args.dry_run or not todo:
        return
    if est > args.max_usd:
        sys.exit(f"Estimate US${est:.2f} is over the limit of US${args.max_usd}")
    from tag_claude import make_client
    client = make_client()
    usage = {"in": 0, "cache_w": 0, "cache_r": 0, "out": 0}

    def spent():
        return (usage["in"] * 2.0 + usage["cache_w"] * 2.5 + usage["cache_r"] * 0.2 + usage["out"] * 10.0) / 1e6   # real prices

    def one(s):
        if spent() > args.max_usd * 0.9:
            return {**s, "error": "budget reached"}
        qs, _, kind = banks[s["bank"]]
        content, _ = content_for(s["bank"], qs[s["id"]], kind, guide)
        for attempt in range(3):
            try:
                msg = client.messages.create(model=args.model, max_tokens=1000, output_config={"effort": "medium"},
                                             messages=[{"role": "user", "content": content}])
                break
            except Exception as e:                          # noqa: BLE001
                err = str(e)[:200]
                msg = None
        if msg is None:
            return {**s, "error": err}
        usage["in"] += msg.usage.input_tokens
        usage["cache_w"] += getattr(msg.usage, "cache_creation_input_tokens", 0) or 0
        usage["cache_r"] += getattr(msg.usage, "cache_read_input_tokens", 0) or 0
        usage["out"] += msg.usage.output_tokens
        text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
        m = re.search(r"\{.*\}", text, re.S)
        try:
            r = json.loads(m[0])
        except Exception:                                   # noqa: BLE001
            return {**s, "error": "unparseable: " + text[:150]}
        codes = [c for c in r.get("codes", []) if c in valid][:4]
        cov = r.get("covered") if r.get("covered") in ("full", "partial", "none") else ("none" if not codes else "partial")
        if not codes:
            cov = "none"
        return {**s, "codes": codes, "covered": cov, "confidence": r.get("confidence"), "reason": str(r.get("reason", ""))[:300]}

    AUDIT.mkdir(parents=True, exist_ok=True)
    first, rest = todo[0], todo[1:]
    with RESULTS.open("a", encoding="utf-8") as out, cf.ThreadPoolExecutor(6) as ex:
        out.write(json.dumps(one(first), ensure_ascii=False) + "\n")       # the first call writes the prompt cache
        out.flush()
        for r in ex.map(one, rest):
            out.write(json.dumps(r, ensure_ascii=False) + "\n")
            out.flush()
    cost = spent()
    print(f"audited {len(todo)}; cost about US${cost:.2f} ({usage})")


def verdict(existing, aud_codes, aud_cov):
    ex, au = set(existing), set(aud_codes)
    if not ex and (not au or aud_cov == "none"):
        return "agree_none"
    if ex and (not au or aud_cov == "none"):
        return "forced_link"
    if not ex:
        return "missed_link"
    if ex & au:
        return "exact"
    topic = lambda s: {".".join(c.split(".")[:2]) for c in s}      # noqa: E731
    if topic(ex) & topic(au):
        return "same_topic"
    if {c[0] for c in ex} & {c[0] for c in au}:
        return "same_theme"
    return "wrong_theme"


def cmd_report(args):
    meta = json.loads(SAMPLE.read_text())
    sizes = meta["sizes"]
    res = [json.loads(l) for l in RESULTS.read_text().splitlines() if l.strip()]
    ok = [r for r in res if "error" not in r]
    banks = {b: load_bank(b) for b in BANKS}
    rows = []
    for r in ok:
        _, tags, _ = banks[r["bank"]]
        t = tags[r["id"]]
        existing = [ib_code(c) for c in t.get("subpoints", [])]
        v = verdict(existing, r["codes"], r["covered"])
        rows.append({**r, "existing": existing, "verdict": v, "currency": t.get("currency"), "concepts": t.get("concepts", [])[:3]})
    order = ["exact", "same_topic", "same_theme", "wrong_theme", "agree_none", "forced_link", "missed_link"]
    GOOD = {"exact", "agree_none"}
    OK_THEME = GOOD | {"same_topic", "same_theme"}
    L = ["# Mapping audit", "",
         f"{len(ok)} questions audited by an independent Claude reader that was **not shown** the existing mapping ({len(res) - len(ok)} failed). "
         "2025 papers are not sampled (see the free check at the end).", "",
         "Verdicts: **exact** = same objective; **same_topic** = same topic (e.g. A.2), different objective; **same_theme** = same theme letter only; "
         "**wrong_theme** = no theme in common; **agree_none** = both say not covered; **forced_link** = we link it, auditor says not covered; "
         "**missed_link** = we have no link, auditor found one.", "",
         "## By stratum", "", "| stratum | in bank | audited | " + " | ".join(order) + " | right theme or better |", "|---|---|---|" + "---|" * (len(order) + 1)]
    by = collections.defaultdict(list)
    for r in rows:
        by[r["stratum"]].append(r)
    est = collections.defaultdict(float)
    total_pop = 0
    for k in TARGETS:
        g = by.get(k, [])
        if not g:
            continue
        c = collections.Counter(x["verdict"] for x in g)
        n = len(g)
        pop = sizes.get(k, n)
        total_pop += pop
        for v in order:
            est[v] += pop * c[v] / n
        okn = sum(c[v] for v in OK_THEME)
        L.append(f"| {k} | {pop} | {n} | " + " | ".join(f"{c[v]} ({100 * c[v] // n}%)" for v in order) + f" | {100 * okn // n}% |")
    L += ["", "## Estimated for the whole of the old-paper bank (strata weighted by size)", "",
          "| verdict | estimated questions | share |", "|---|---|---|"]
    for v in order:
        L.append(f"| {v} | {est[v]:.0f} | {100 * est[v] / total_pop:.1f}% |")
    linked_pop = sum(sizes.get(k, 0) for k in TARGETS if ":" in k)
    L += ["", f"Among questions that have a link (about {linked_pop} in the linked strata plus the demoted/unlinked ones), "
          "the figures above separate accuracy of links (exact / same_topic / same_theme / wrong_theme / forced_link) from accuracy of 'no link' (agree_none / missed_link).", ""]
    # demoted
    d = by.get("demoted", [])
    if d:
        c = collections.Counter(x["verdict"] for x in d)
        L += ["## The demoted forced fits", "",
              f"Of {len(d)} audited, the auditor also found the current guide does NOT cover {c['agree_none']} ({100 * c['agree_none'] // len(d)}%) "
              f"(demotion was right); it found a link for {c['missed_link']} ({100 * c['missed_link'] // len(d)}%) (demotion may have been too harsh).", ""]
    dis = [r for r in rows if r["verdict"] in ("wrong_theme", "forced_link", "missed_link")]
    L += [f"## Disagreements to review ({len(dis)})", "", "Full list with image paths: `tagging/audit/disagreements.csv`.", ""]
    for r in sorted(dis, key=lambda r: (r["verdict"], r["id"]))[:60]:
        L.append(f"- `{r['id']}` [{r['stratum']}] **{r['verdict']}**: ours {r['existing'] or 'none'} vs auditor {r['codes'] or 'none'} "
                 f"({r['covered']}, {r['confidence']}): {r['reason']}")
    with (AUDIT / "disagreements.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "bank", "stratum", "verdict", "our_codes", "auditor_codes", "auditor_coverage", "confidence", "reason", "concepts", "image"])
        for r in sorted(dis, key=lambda r: (r["verdict"], r["id"])):
            q = banks[r["bank"]][0][r["id"]]
            img = (q.get("pages") or [{"image": q.get("image")}])[0]["image"]
            w.writerow([r["id"], r["bank"], r["stratum"], r["verdict"], " ".join(r["existing"]), " ".join(r["codes"]), r["covered"],
                        r["confidence"], r["reason"], " ".join(r["concepts"]), "site/" + str(img)])
    (AUDIT / "rows.json").write_text(json.dumps(rows, ensure_ascii=False, indent=0))
    free = AUDIT / "free-check-2025.json"
    if free.exists():
        f = json.loads(free.read_text())
        L += ["", "## Free check of the 2025 papers", "",
              f"{f['checked']} linked 2025 questions; {len(f['flagged'])} have a link whose theme is unusual for their lead concept "
              "(not necessarily wrong): " + ", ".join(x[1] for x in f["flagged"][:40])]
    (AUDIT / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:40]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["sample", "extend", "free", "run", "report", "promote", "all"])
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--per-stratum", type=int)
    ap.add_argument("--max-usd", type=float, default=10.0)
    args = ap.parse_args()
    steps = ["sample", "free", "run", "report"] if args.step == "all" else [args.step]
    for s in steps:
        {"sample": cmd_sample, "extend": cmd_extend, "free": cmd_free, "run": cmd_run, "report": cmd_report, "promote": cmd_promote}[s](args)
        if args.dry_run and s == "run":
            break


if __name__ == "__main__":
    main()
