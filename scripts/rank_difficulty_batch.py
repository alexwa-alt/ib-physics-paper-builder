"""Re-rank the structured questions (bank 2) by difficulty from their page images, with the Message Batches API (half price).

Every question is shown as its page images (shrunk to 1,000 px), in chunks of 8 from one topic, against up to 12 text-only
reference questions from the same topic whose current bands (tagging/difficulty.json) are fixed, so the scale stays the same.

One run: build requests, send them, wait for Anthropic, save. If the wait runs out, run again with --batch <ids> to collect.
Writes tagging/difficulty-images-p2.json ({question id: band}); derive_tags.py lets it override difficulty.json.
Also tagging/difficulty-images-p2-report.md.

Usage: python scripts/rank_difficulty_batch.py [--dry-run] [--batch id,id] [--max-usd 12] [--max-minutes 330]
"""
import argparse
import collections
import json
import random
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from rank_difficulty import PROMPT, topic_of  # noqa: E402
from tag_claude import image_block, image_tokens, make_client, split_by_size  # noqa: E402

BANK, EDGE, CHUNK, ANCHORS = "p2", 1000, 8, 12
PRICE_IN, PRICE_OUT = 1.0, 5.0            # US$ per million tokens, Sonnet 5.5 at batch price
MODEL = "claude-sonnet-5-5"


def load():
    d = ROOT / "site" / "data" / BANK
    tags = json.loads((d / "tags.json").read_text())
    tags = tags.get("questions", tags)
    qs = {q["id"]: q for q in json.loads((d / "questions.json").read_text())["questions"]}
    bands = json.loads((ROOT / "tagging" / "difficulty.json").read_text())
    items = []
    for qid, t in tags.items():
        if qid in qs and qid in bands and qs[qid].get("pages"):
            items.append({"id": qid, "text": (t.get("text") or "").strip(), "old": bands[qid], "topic": topic_of(t),
                          "marks": qs[qid].get("total"), "pages": [ROOT / "site" / p["image"] for p in qs[qid]["pages"]]})
    return items


def build(items, dry):
    by = collections.defaultdict(list)
    for it in items:
        by[it["topic"]].append(it)
    reqs, tokens = [], 0
    for topic, group in sorted(by.items()):
        pool = sorted(group, key=lambda i: (i["old"], i["id"]))
        anchor_pool = pool[::max(1, len(pool) // (ANCHORS + 4))][:ANCHORS + 4]     # spread over the bands
        rest = list(group)
        random.Random("b" + topic).shuffle(rest)
        for k in range(0, len(rest), CHUNK):
            batch = rest[k:k + CHUNK]
            anchors = [a for a in anchor_pool if a not in batch][:ANCHORS]          # a question is never its own reference
            ref = "REFERENCE questions (text only, already banded; do not re-rank):\n\n" + "\n\n".join(
                f"{a['id']} (band {a['old']}){' [' + str(a['marks']) + ' marks]' if a['marks'] else ''}: {a['text'][:600]}"
                for a in anchors)
            note = "The reference questions fix the scale; the questions to rank are given as page images (use the figures in them)."
            content = [{"type": "text", "text": PROMPT.format(anchor_note=note) + "\n\n" + ref + "\n\nTO RANK (page images):"}]
            tokens += 1500
            for it in batch:
                content.append({"type": "text", "text": f"Question {it['id']}" + (f" [{it['marks']} marks]" if it["marks"] else "") + ":"})
                for pth in it["pages"]:
                    if dry:
                        from PIL import Image
                        w, h = Image.open(pth).size
                        s = min(1, EDGE / max(w, h))
                        tokens += image_tokens(int(w * s), int(h * s))
                    else:
                        blk, size = image_block(pth, EDGE)
                        content.append(blk)
                        tokens += image_tokens(*size)
            if not dry:
                cid = "p2-" + re.sub(r"[^A-Za-z0-9]", "_", topic) + f"-{k // CHUNK}"
                reqs.append({"custom_id": cid[:64], "params": {"model": MODEL, "max_tokens": 3000, "output_config": {"effort": "low"},
                                                              "messages": [{"role": "user", "content": content}]}})
    return reqs, tokens


def collect(client, ids, items):
    old = {i["id"]: i for i in items}
    result, usage = {}, {"in": 0, "out": 0}
    for bid in ids:
        for res in client.messages.batches.results(bid):
            if res.result.type != "succeeded":
                continue
            m = res.result.message
            usage["in"] += m.usage.input_tokens
            usage["out"] += m.usage.output_tokens
            text = "".join(b.text for b in m.content if getattr(b, "type", "") == "text")
            mm = re.search(r"\{.*\}", text, re.S)
            try:
                bands = json.loads(mm[0])["bands"] if mm else {}
            except ValueError:
                continue
            for k, v in bands.items():
                if k in old and str(v).isdigit() and 1 <= int(v) <= 5:
                    result[k] = int(v)
    return result, usage


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--batch")
    ap.add_argument("--max-usd", type=float, default=12)
    ap.add_argument("--max-minutes", type=int, default=330)
    args = ap.parse_args()
    items = load()
    if not args.batch:
        reqs, tokens = build(items, args.dry_run)
        n_req = -(-len(items) // CHUNK)
        cost = tokens / 1e6 * PRICE_IN + len(items) * 45 / 1e6 * PRICE_OUT
        print(f"{len(items)} questions in about {n_req if args.dry_run else len(reqs)} requests; about {tokens / 1e6:.2f}M input tokens; "
              f"estimated US${cost:.2f} at batch prices")
        if args.dry_run:
            return
        if cost > args.max_usd:
            sys.exit(f"Above the cap of US${args.max_usd}")
        client = make_client()
        ids = [client.messages.batches.create(requests=g).id for g in split_by_size(reqs)]
        print("batches:", ",".join(ids), flush=True)
    else:
        client = make_client()
        ids = [i for i in args.batch.split(",") if i]
    deadline = time.time() + args.max_minutes * 60
    while True:
        states = [client.messages.batches.retrieve(i) for i in ids]
        if all(s.processing_status == "ended" for s in states):
            break
        if time.time() > deadline:
            sys.exit(f"Not finished yet. Run again with --batch {','.join(ids)}")
        print(f"{time.strftime('%H:%M')} {sum(s.request_counts.processing for s in states)} requests still processing", flush=True)
        time.sleep(60)
    result, usage = collect(client, ids, items)
    cost = usage["in"] / 1e6 * PRICE_IN + usage["out"] / 1e6 * PRICE_OUT
    print(f"ranked {len(result)} of {len(items)}; {usage['in']:,} in / {usage['out']:,} out = US${cost:.2f}")
    (ROOT / "tagging" / "difficulty-images-p2.json").write_text(json.dumps(result, separators=(",", ":")))
    old = {i["id"]: i for i in items}
    moved = collections.Counter(result[i] - old[i]["old"] for i in result)
    md = ["# Structured questions (bank 2) re-ranked from images", "", f"{len(result)} of {len(items)} ranked. Cost US${cost:.2f}.", "",
          "Change in band (new minus old): " + ", ".join(f"{d:+d}: {moved[d]}" for d in sorted(moved)), "",
          "| old \\ new | 1 | 2 | 3 | 4 | 5 |", "|---|---|---|---|---|---|"]
    for o in range(1, 6):
        row = collections.Counter(result[i] for i in result if old[i]["old"] == o)
        md.append(f"| {o} | " + " | ".join(str(row[b]) for b in range(1, 6)) + " |")
    now = collections.Counter(result.values())
    md += ["", "New spread: " + ", ".join(f"{b}: {now[b]} ({now[b] * 100 // max(1, len(result))}%)" for b in range(1, 6)), "",
           "## Biggest moves", ""]
    for sign, title in ((1, "Harder from the images"), (-1, "Easier from the images")):
        md.append(f"### {title}")
        for i in sorted((i for i in result if (result[i] - old[i]["old"]) * sign >= 2), key=lambda i: -abs(result[i] - old[i]["old"]))[:8]:
            md.append(f"- `{i}` {old[i]['old']} -> {result[i]}: {old[i]['text'][:200]}")
        md.append("")
    (ROOT / "tagging" / "difficulty-images-p2-report.md").write_text("\n".join(md), encoding="utf-8")


if __name__ == "__main__":
    main()
