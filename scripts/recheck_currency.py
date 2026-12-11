"""Re-check, ONE DECISION PER CONCEPT, which questions the 2025 guide really does not cover.

Why: the raw tagger judged "is this in the current guide?" question by question, so the same idea got different answers
(15 HL photoelectric-effect questions were "not covered" while 50 others were mapped to E.2). Here every question that has no
current-guide objective is grouped by its lead concept; Claude sees the whole 2025 objective list (with SL/HL level) and, for
each concept, the concept name plus a few sample questions, and decides once: which objectives cover it (full / partial),
or none (and what the old syllabus called it), or "skill" (a tool / inquiry / practical skill that belongs to no theme).

Writes tagging/mapping/concept_links.json: {concept: {"coverage", "codes": ["E.2.3", ...], "confidence", "old_home", "reason"}}
and tagging/recheck-report.md. derive_tags.py uses the codes (only for a question that has no usable link of its own) and
the table can be edited by hand. Existing links of mapped questions are never changed.

Usage: python scripts/recheck_currency.py [--dry-run] [--limit N]
"""
import argparse
import collections
import concurrent.futures as cf
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from tag_claude import make_client  # noqa: E402

BANKS = ("p1a", "p1b", "p2")
BATCH = 15
PRICE_IN, PRICE_OUT = 2.0, 10.0
OUT = ROOT / "tagging" / "mapping" / "concept_links.json"


def letter_code(code):
    """'5.2.3' (site numbering) -> 'E.2.3' (guide numbering)."""
    t, rest = code.split(".", 1)
    return f"{chr(64 + int(t))}.{rest}"


def guide_text():
    syl = json.loads((ROOT / "site" / "data" / "syllabus.json").read_text())
    lines = [f"{letter_code(o['code'])} [{o['level'].upper()}] {o['text']}" for o in syl["objectives"]]
    return "\n".join(lines), {letter_code(o["code"]) for o in syl["objectives"]}


PROMPT = """You are checking, for a teacher, which old IB Physics exam content is still examinable under the CURRENT IB Physics guide
(first assessed 2025). Below is the complete list of the current guide's objectives, each marked SL (everyone) or HL (higher level only).

{guide}

Different old questions were judged one at a time and inconsistently, so you now decide ONCE PER CONCEPT. For each concept below you get
its name, how many old questions carry it and a few samples. Decide from the PHYSICS the questions assess, not from the old topic names.
- covered "full": an objective above (SL or HL) covers what the questions ask; give the 1-3 best objective codes (as written above).
- covered "partial": only some of what is asked is in the guide (say which objective(s) and what is missing).
- covered "none": the physics is not in the current guide (for example old Options: imaging, astrophysics beyond what is listed,
  engineering physics, relativity beyond what is listed; or old core topics that were dropped). Say what it was called in the old syllabus.
- covered "skill": it is a general skill or tool (uncertainties and errors, units, graphs, significant figures, experimental design) that
  the current guide examines but which belongs to no theme A-E.
Be strict about "none": only when you cannot point to an objective. If an objective covers the idea, even at HL only, it is covered.

Answer with JSON only: {{"concepts": {{"<concept>": {{"coverage": "full|partial|none|skill", "codes": ["E.2.3"], "confidence": 0.0-1.0,
"old_home": "short", "reason": "one sentence"}}}}}}  covering every concept listed."""


def collect(limit=None):
    groups = collections.defaultdict(list)
    for bank in BANKS:
        d = ROOT / "site" / "data" / bank
        tags = json.loads((d / "tags.json").read_text())
        tags = tags.get("questions", tags)
        for qid, v in tags.items():
            if not v.get("subpoints") and v.get("concepts"):
                groups[v["concepts"][0]].append((qid, (v.get("text") or "").strip(), v.get("era"), v.get("currency")))
    keys = sorted(groups, key=lambda c: -len(groups[c]))
    return {k: groups[k] for k in (keys[:limit] if limit else keys)}


def render(batch, groups):
    out = []
    rnd = random.Random(1)
    for c in batch:
        qs = groups[c]
        sample = rnd.sample(qs, min(3, len(qs)))
        eras = collections.Counter(q[2] for q in qs)
        out.append(f"CONCEPT {c} ({len(qs)} questions; eras {dict(eras)})\n" + "\n".join(
            f"  - {q[1][:420].replace(chr(10), ' ')}" for q in sample))
    return "\n\n".join(out)


def ask(client, model, guide, batch, groups, usage):
    content = [{"type": "text", "text": PROMPT.format(guide=guide), "cache_control": {"type": "ephemeral"}},
               {"type": "text", "text": render(batch, groups)}]
    msg = client.messages.create(model=model, max_tokens=8000, output_config={"effort": "low"},
                                 messages=[{"role": "user", "content": content}])
    usage["in"] += msg.usage.input_tokens + (getattr(msg.usage, "cache_creation_input_tokens", 0) or 0)
    usage["cached"] += getattr(msg.usage, "cache_read_input_tokens", 0) or 0
    usage["out"] += msg.usage.output_tokens
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    m = re.search(r"\{.*\}", text, re.S)
    return json.loads(m[0])["concepts"] if m else {}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    groups = collect(args.limit)
    guide, valid = guide_text()
    done = json.loads(OUT.read_text()) if OUT.exists() else {}
    todo = [c for c in groups if c not in done]
    n_req = (len(todo) + BATCH - 1) // BATCH
    est = n_req * ((len(guide) // 4) * 0.2 + BATCH * 330) * PRICE_IN / 1e6 + n_req * BATCH * 90 * PRICE_OUT / 1e6
    print(f"{sum(len(v) for v in groups.values())} unmapped questions, {len(groups)} concepts ({len(todo)} to decide, {n_req} requests); "
          f"estimated cost about US${est + 0.1:.2f}")
    if args.dry_run or not todo:
        return
    client, usage = make_client(), {"in": 0, "cached": 0, "out": 0}
    batches = [todo[i:i + BATCH] for i in range(0, len(todo), BATCH)]
    ask(client, args.model, guide, batches[0][:1], groups, usage)           # first call writes the cache for the others
    with cf.ThreadPoolExecutor(6) as ex:
        for res in ex.map(lambda b: ask(client, args.model, guide, b, groups, usage), batches):
            for c, r in res.items():
                if c not in groups or not isinstance(r, dict):
                    continue
                codes = [x for x in r.get("codes", []) if x in valid]
                cov = r.get("coverage") if r.get("coverage") in ("full", "partial", "none", "skill") else "none"
                if cov in ("full", "partial") and not codes:
                    cov = "none"
                done[c] = {"coverage": cov, "codes": codes[:3], "confidence": float(r.get("confidence") or 0.7),
                           "old_home": str(r.get("old_home", ""))[:80], "reason": str(r.get("reason", ""))[:200]}
    OUT.write_text(json.dumps(dict(sorted(done.items())), ensure_ascii=False, indent=0))
    cost = (usage["in"] * PRICE_IN + usage["cached"] * 0.2 + usage["out"] * PRICE_OUT) / 1e6
    cov = collections.Counter(done[c]["coverage"] for c in groups if c in done)
    nq = collections.Counter()
    for c in groups:
        if c in done:
            nq[done[c]["coverage"]] += len(groups[c])
    rep = ["# Concept-level re-check of 'not covered by the current guide'", "",
           f"{len(groups)} concepts / {sum(len(v) for v in groups.values())} questions were unmapped. Cost US${cost:.2f}.", "",
           "| decision | concepts | questions |", "|---|---|---|"]
    rep += [f"| {k} | {cov[k]} | {nq[k]} |" for k in ("full", "partial", "none", "skill")]
    rep += ["", "## Newly covered (largest first)", ""]
    for c in sorted((c for c in groups if c in done and done[c]["coverage"] in ("full", "partial")), key=lambda c: -len(groups[c]))[:80]:
        d = done[c]
        rep.append(f"- `{c}` ({len(groups[c])} q) -> {', '.join(d['codes'])} ({d['coverage']}, {d['confidence']:.2f}): {d['reason']}")
    rep += ["", "## Confirmed not covered (largest first)", ""]
    for c in sorted((c for c in groups if c in done and done[c]["coverage"] == "none"), key=lambda c: -len(groups[c]))[:80]:
        rep.append(f"- `{c}` ({len(groups[c])} q), old: {done[c]['old_home']}: {done[c]['reason']}")
    (ROOT / "tagging" / "recheck-report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print(f"decided {len(done)} concepts; US${cost:.2f}")
    print(dict(cov), dict(nq))


if __name__ == "__main__":
    main()
