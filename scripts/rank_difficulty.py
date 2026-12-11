"""Trial: rank questions by difficulty WITHIN a topic, from their saved text (no images), into five bands.

Why: the existing difficulty tag (1-3, one label per question) puts 57-83% of questions in the middle band. Here Claude
sees a whole group of questions on the same topic at once and has to spread them over bands 1-5.

How: questions are grouped by bank and syllabus topic (first two numbers of the first sub-point, e.g. 2.5). A group of up
to 48 is ranked in one request. A bigger group first has 12 spread-out "anchor" questions ranked, then the rest are ranked in
chunks of 36 with the anchors shown at their fixed bands, so the chunks share one scale.

Writes tagging/difficulty-trial.json ({question id: band}) and tagging/difficulty-trial.md (how the bands fall, against the
current 1-3 tag and against marks). Changes nothing on the site.

Usage: python scripts/rank_difficulty.py [--bank p2] [--limit-groups N] [--model ...] [--dry-run]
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
ONE_REQUEST, ANCHORS, CHUNK = 48, 12, 36
PRICE_IN, PRICE_OUT = 2.0, 10.0      # US$ per million tokens, Sonnet 5.5 at the normal (not batch) price

PROMPT = """You are ranking IB Diploma Physics exam questions by difficulty for a teacher who builds papers.
All the questions below are on the same syllabus topic. Give each one a band from 1 to 5, relative to the others and to what
IB students can do:
1 = routine recall or a single direct step.
2 = a short standard calculation or explanation.
3 = a typical multi-step question that most prepared students can do.
4 = demanding: several steps, or an unfamiliar situation, or a subtle idea; separates good students.
5 = very demanding: only the strongest students will get it fully right.
Use the whole scale: if the group has a clear spread, bands 1 and 5 must both be used. Judge the physics demanded, not the
length of the text. A question with several parts is as hard as its hardest substantial part. Marks, where given, show how
much work the examiners expected. Diagrams are not shown, so do not mark a question hard just because you cannot see it.
{anchor_note}
Answer with JSON only: {{"bands": {{"<question id>": <1-5>, ...}}}} covering every question marked TO RANK."""


def topic_of(tag):
    sp = (tag.get("subpoints") or [])
    m = re.match(r"(\d+\.\d+)", sp[0]) if sp else None
    return m[1] if m else "other"


def load_items(only=None):
    items = []
    for bank in BANKS:
        if only and bank != only:
            continue
        d = ROOT / "site" / "data" / bank
        tags = json.loads((d / "tags.json").read_text())
        tags = tags.get("questions", tags)
        qs = {q["id"]: q for q in json.loads((d / "questions.json").read_text())["questions"]}
        for qid, t in tags.items():
            if qid not in qs or not (t.get("text") or "").strip():
                continue
            q = qs[qid]
            items.append({"id": qid, "bank": bank, "topic": topic_of(t), "text": t["text"].strip()[:900],
                          "marks": q.get("total") or None, "old": t.get("difficulty"), "levels": q.get("levels") or []})
    return items


def render(batch, fixed=None):
    lines = []
    for it in batch:
        extra = f" [{it['marks']} marks]" if it["marks"] else ""
        lines.append(f"{it['id']}{extra}: {it['text']}")
    out = "TO RANK:\n" + "\n\n".join(lines)
    if fixed:
        out = "REFERENCE questions (already banded; do not re-rank, use them to set the scale):\n" + "\n\n".join(
            f"{it['id']} (band {b}){' [' + str(it['marks']) + ' marks]' if it['marks'] else ''}: {it['text']}" for it, b in fixed) + "\n\n" + out
    return out


def ask(client, model, batch, fixed, usage):
    note = "The REFERENCE questions fix the scale; place the new ones against them." if fixed else ""
    msg = client.messages.create(model=model, max_tokens=6000, output_config={"effort": "low"},
                                 messages=[{"role": "user", "content": PROMPT.format(anchor_note=note) + "\n\n" + render(batch, fixed)}])
    usage["in"] += msg.usage.input_tokens
    usage["out"] += msg.usage.output_tokens
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    m = re.search(r"\{.*\}", text, re.S)
    bands = json.loads(m[0])["bands"] if m else {}
    want = {it["id"] for it in batch}
    return {k: int(v) for k, v in bands.items() if k in want and str(v).isdigit() and 1 <= int(v) <= 5}


def rank_group(client, model, group, usage):
    rnd = random.Random(group[0]["topic"] + group[0]["bank"])
    group = sorted(group, key=lambda i: i["id"])
    if len(group) <= ONE_REQUEST:
        return ask(client, model, group, None, usage)
    anchors = rnd.sample(group, ANCHORS)
    got = ask(client, model, anchors, None, usage)
    fixed = [(a, got[a["id"]]) for a in anchors if a["id"] in got]
    rest = [i for i in group if i not in anchors]
    for k in range(0, len(rest), CHUNK):
        got.update(ask(client, model, rest[k:k + CHUNK], fixed, usage))
    return got


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank")
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--limit-groups", type=int)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    items = load_items(args.bank)
    groups = collections.defaultdict(list)
    for it in items:
        groups[(it["bank"], it["topic"])].append(it)
    keys = sorted(groups, key=lambda k: -len(groups[k]))
    if args.limit_groups:
        keys = keys[:args.limit_groups]
    n = sum(len(groups[k]) for k in keys)
    toks = sum(len(i["text"]) for k in keys for i in groups[k]) / 4 * 1.25 + 700 * (n // 30 + len(keys))
    print(f"{n} questions in {len(keys)} groups; about {toks / 1e6:.2f}M input tokens, "
          f"est US${toks / 1e6 * PRICE_IN + n * 14 / 1e6 * PRICE_OUT * 3:.2f}")
    if args.dry_run:
        return
    client, usage, result = make_client(), {"in": 0, "out": 0}, {}
    with cf.ThreadPoolExecutor(6) as ex:
        futs = {ex.submit(rank_group, client, args.model, groups[k], usage): k for k in keys}
        for f in cf.as_completed(futs):
            try:
                result.update(f.result())
            except Exception as e:
                print("group failed", futs[f], e)
    cost = usage["in"] / 1e6 * PRICE_IN + usage["out"] / 1e6 * PRICE_OUT
    print(f"ranked {len(result)} of {n}; {usage['in']:,} in / {usage['out']:,} out tokens = US${cost:.2f}")
    (ROOT / "tagging").mkdir(exist_ok=True)
    (ROOT / "tagging" / "difficulty-trial.json").write_text(json.dumps(result, separators=(",", ":")))
    by = {i["id"]: i for i in items}
    md = ["# Difficulty ranking trial (text only, Sonnet)", "", f"{len(result)} of {n} questions ranked. Cost US${cost:.2f}.", ""]
    for bank in BANKS:
        ids = [i for i in result if by[i]["bank"] == bank]
        if not ids:
            continue
        c = collections.Counter(result[i] for i in ids)
        o = collections.Counter(by[i]["old"] for i in ids)
        md += [f"## {bank} ({len(ids)})", "", "New band: " + ", ".join(f"{b}: {c[b]} ({c[b] * 100 // len(ids)}%)" for b in range(1, 6)),
               "", "Old tag: " + ", ".join(f"{b}: {o[b]} ({o[b] * 100 // len(ids)}%)" for b in (1, 2, 3)), "",
               "Old tag (rows) against new band (columns):", "", "| old | 1 | 2 | 3 | 4 | 5 |", "|---|---|---|---|---|---|"]
        for ob in (1, 2, 3):
            row = collections.Counter(result[i] for i in ids if by[i]["old"] == ob)
            md.append(f"| {ob} | " + " | ".join(str(row[b]) for b in range(1, 6)) + " |")
        if bank != "p1a":
            md += ["", "Mean new band by marks:", ""]
            for lo, hi in ((0, 3), (4, 6), (7, 10), (11, 99)):
                v = [result[i] for i in ids if by[i]["marks"] and lo <= by[i]["marks"] <= hi]
                if v:
                    md.append(f"- {lo}-{hi} marks: {sum(v) / len(v):.2f} (n={len(v)})")
        md.append("")
    # five examples per band for a teacher to judge
    rnd = random.Random(1)
    md += ["## Examples to judge (random, five per band)", ""]
    for b in range(1, 6):
        pool = [i for i in result if result[i] == b]
        md.append(f"### Band {b}")
        for i in rnd.sample(pool, min(5, len(pool))):
            md.append(f"- `{i}` (old {by[i]['old']}): {by[i]['text'][:240]}")
        md.append("")
    (ROOT / "tagging" / "difficulty-trial.md").write_text("\n".join(md), encoding="utf-8")


if __name__ == "__main__":
    main()
