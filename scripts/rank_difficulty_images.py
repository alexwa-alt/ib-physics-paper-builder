"""Re-rank the DIAGRAM-LED multiple-choice questions (bank 1A) by difficulty from their page images.

Why: scripts/rank_difficulty.py ranks from the saved text, which cannot show a diagram or graph. A question whose
transcription mentions a diagram, graph, circuit, table, axes or figure is shown here as the image, against up to 12 text-only
reference questions from the same topic whose bands are fixed (they come from tagging/difficulty.json, so the scale is the same).

Writes tagging/difficulty-images.json ({question id: band}); derive_tags.py lets it override difficulty.json. Also writes
tagging/difficulty-images-report.md (how many moved, and by how much).

Usage: python scripts/rank_difficulty_images.py [--limit-groups N] [--dry-run]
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
from rank_difficulty import PROMPT, topic_of  # noqa: E402
from tag_claude import image_block, image_tokens, make_client  # noqa: E402

DIAGRAM_RE = re.compile(r"\[[^\]]*(diagram|graph|figure|circuit|table|axes|sketch|plot|picture|image)", re.I)
ANCHORS, CHUNK, EDGE = 12, 20, 1400
PRICE_IN, PRICE_OUT = 2.0, 10.0
BANK = "p1a"


def load():
    d = ROOT / "site" / "data" / BANK
    tags = json.loads((d / "tags.json").read_text())
    tags = tags.get("questions", tags)
    qs = {q["id"]: q for q in json.loads((d / "questions.json").read_text())["questions"]}
    bands = json.loads((ROOT / "tagging" / "difficulty.json").read_text())
    return tags, qs, bands


def image_path(q):
    img = q.get("image") or (q.get("pages") or [{}])[0].get("image")
    return ROOT / "site" / img if img else None


def ask(client, model, topic_anchors, batch, usage):
    note = ("Reference questions (text only, already banded) fix the scale; the questions to rank are given as page images, "
            "so use the diagrams and graphs in them.")
    content = [{"type": "text", "text": PROMPT.format(anchor_note=note)}]
    content.append({"type": "text", "text": "REFERENCE questions (do not re-rank):\n\n" + "\n\n".join(
        f"{a['id']} (band {b}): {a['text'][:700]}" for a, b in topic_anchors)})
    content.append({"type": "text", "text": "TO RANK (each is a page image):"})
    for it in batch:
        blk, _ = image_block(it["path"], EDGE)
        content += [{"type": "text", "text": f"Question {it['id']}:"}, blk]
    msg = client.messages.create(model=model, max_tokens=4000, output_config={"effort": "low"},
                                 messages=[{"role": "user", "content": content}])
    usage["in"] += msg.usage.input_tokens
    usage["out"] += msg.usage.output_tokens
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    m = re.search(r"\{.*\}", text, re.S)
    bands = json.loads(m[0])["bands"] if m else {}
    want = {it["id"] for it in batch}
    return {k: int(v) for k, v in bands.items() if k in want and str(v).isdigit() and 1 <= int(v) <= 5}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--limit-groups", type=int)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    tags, qs, bands = load()
    dia, plain = collections.defaultdict(list), collections.defaultdict(list)
    for qid, t in tags.items():
        if qid not in bands or qid not in qs or not (t.get("text") or "").strip():
            continue
        it = {"id": qid, "text": t["text"].strip(), "old": bands[qid], "path": image_path(qs[qid])}
        if DIAGRAM_RE.search(t["text"]) and it["path"] and it["path"].exists():
            dia[topic_of(t)].append(it)
        else:
            plain[topic_of(t)].append(it)
    topics = sorted(dia, key=lambda k: -len(dia[k]))
    if args.limit_groups:
        topics = topics[:args.limit_groups]
    n = sum(len(dia[t]) for t in topics)
    toks = sum(image_tokens(*__import__("PIL.Image", fromlist=["x"]).open(i["path"]).size) + 150 for t in topics for i in dia[t]) \
        + 2500 * sum(-(-len(dia[t]) // CHUNK) for t in topics)
    print(f"{n} diagram-led questions in {len(topics)} topics; about {toks / 1e6:.2f}M input tokens, "
          f"est US${toks / 1e6 * PRICE_IN + n * 40 / 1e6 * PRICE_OUT:.2f}")
    if args.dry_run:
        return
    client, usage, result = make_client(), {"in": 0, "out": 0}, {}

    def run(topic):
        rnd = random.Random("img" + topic)
        pool = sorted(plain[topic], key=lambda i: (i["old"], i["id"])) or sorted(dia[topic], key=lambda i: (i["old"], i["id"]))
        step = max(1, len(pool) // ANCHORS)
        anchors = [(p, p["old"]) for p in pool[::step][:ANCHORS]]
        items = sorted(dia[topic], key=lambda i: i["id"])
        rnd.shuffle(items)
        out = {}
        for k in range(0, len(items), CHUNK):
            out.update(ask(client, args.model, anchors, items[k:k + CHUNK], usage))
        return out

    with cf.ThreadPoolExecutor(5) as ex:
        futs = {ex.submit(run, t): t for t in topics}
        for f in cf.as_completed(futs):
            try:
                result.update(f.result())
            except Exception as e:
                print("topic failed", futs[f], e)
    cost = usage["in"] / 1e6 * PRICE_IN + usage["out"] / 1e6 * PRICE_OUT
    print(f"ranked {len(result)} of {n}; {usage['in']:,} in / {usage['out']:,} out tokens = US${cost:.2f}")
    (ROOT / "tagging" / "difficulty-images.json").write_text(json.dumps(result, separators=(",", ":")))
    old = {i["id"]: i["old"] for t in topics for i in dia[t]}
    moved = collections.Counter(result[i] - old[i] for i in result)
    md = ["# Diagram-led 1A questions re-ranked from images", "", f"{len(result)} of {n} ranked. Cost US${cost:.2f}.", "",
          "Change in band (new minus old): " + ", ".join(f"{d:+d}: {moved[d]}" for d in sorted(moved)), "",
          "| old \\ new | 1 | 2 | 3 | 4 | 5 |", "|---|---|---|---|---|---|"]
    for o in range(1, 6):
        row = collections.Counter(result[i] for i in result if old[i] == o)
        md.append(f"| {o} | " + " | ".join(str(row[b]) for b in range(1, 6)) + " |")
    md += ["", "## Biggest moves (up to 8 each way)", ""]
    byid = {i["id"]: i for t in topics for i in dia[t]}
    for sign, title in ((1, "Harder with the diagram"), (-1, "Easier with the diagram")):
        md.append(f"### {title}")
        big = sorted((i for i in result if (result[i] - old[i]) * sign >= 2), key=lambda i: -abs(result[i] - old[i]))[:8]
        for i in big:
            md.append(f"- `{i}` {old[i]} -> {result[i]}: {byid[i]['text'][:200]}")
        md.append("")
    (ROOT / "tagging" / "difficulty-images-report.md").write_text("\n".join(md), encoding="utf-8")


if __name__ == "__main__":
    main()
