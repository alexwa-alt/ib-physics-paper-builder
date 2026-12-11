"""Band only the questions that have no difficulty band yet (for example after a new import), against banded ones.

Why: scripts/rank_difficulty.py ranks the whole bank from scratch (about US$3.5) and could move bands already looked at.
Here, for every bank and syllabus topic that has unbanded questions, up to 12 already-banded questions of the same topic
(spread over the bands, using the bands the site shows: difficulty.json overridden by the two image files) are shown as
fixed REFERENCE questions and the new ones are ranked against them, from their saved text. Existing bands never change.

Adds the new bands to tagging/difficulty.json and writes tagging/difficulty-new-report.md.

Usage: python scripts/rank_difficulty_new.py [--dry-run]
"""
import argparse
import collections
import concurrent.futures as cf
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from rank_difficulty import ANCHORS, CHUNK, PRICE_IN, PRICE_OUT, ask, load_items  # noqa: E402
from tag_claude import make_client  # noqa: E402

FILES = ["difficulty.json", "difficulty-images.json", "difficulty-images-p2.json"]


def effective_bands():
    bands = {}
    for f in FILES:                                  # later files override earlier ones, as in derive_tags.load_bands
        p = ROOT / "tagging" / f
        if p.exists():
            bands.update(json.loads(p.read_text()))
    return bands


def pick_anchors(pool, bands, rnd):
    by = collections.defaultdict(list)
    for it in pool:
        by[bands[it["id"]]].append(it)
    out = []
    while len(out) < ANCHORS and any(by.values()):
        for b in (3, 2, 4, 1, 5):
            if by[b] and len(out) < ANCHORS:
                out.append(by[b].pop(rnd.randrange(len(by[b]))))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    bands = effective_bands()
    items = load_items()
    groups = collections.defaultdict(list)
    for it in items:
        groups[(it["bank"], it["topic"])].append(it)
    jobs = []
    for key, g in groups.items():
        new = [i for i in g if i["id"] not in bands]
        old = [i for i in g if i["id"] in bands]
        if new:
            jobs.append((key, new, pick_anchors(old, bands, random.Random(str(key))) if old else []))
    n = sum(len(j[1]) for j in jobs)
    print(f"{n} unbanded questions in {len(jobs)} topic groups")
    toks = n * 330 + sum(len(j[2]) * 330 + 700 for j in jobs) * 1.3
    print(f"estimated cost about US${toks / 1e6 * PRICE_IN + n * 40 / 1e6 * PRICE_OUT:.2f}")
    if args.dry_run or not n:
        return
    client, usage, result = make_client(), {"in": 0, "out": 0}, {}

    def run(job):
        key, new, anchors = job
        fixed = [(a, bands[a["id"]]) for a in anchors]
        got = {}
        for k in range(0, len(new), CHUNK):
            got.update(ask(client, args.model, sorted(new[k:k + CHUNK], key=lambda i: i["id"]), fixed or None, usage))
        return got

    with cf.ThreadPoolExecutor(6) as ex:
        futs = {ex.submit(run, j): j[0] for j in jobs}
        for f in cf.as_completed(futs):
            try:
                result.update(f.result())
            except Exception as e:  # noqa: BLE001
                print("group failed", futs[f], e)
    cost = usage["in"] / 1e6 * PRICE_IN + usage["out"] / 1e6 * PRICE_OUT
    print(f"ranked {len(result)} of {n}; US${cost:.2f}")
    path = ROOT / "tagging" / "difficulty.json"
    cur = json.loads(path.read_text())
    cur.update(result)
    path.write_text(json.dumps(cur, separators=(",", ":")))
    c = collections.Counter(result.values())
    (ROOT / "tagging" / "difficulty-new-report.md").write_text(
        f"# Difficulty of newly imported questions\n\n{len(result)} of {n} ranked against up to {ANCHORS} banded questions per topic "
        f"(text only). Cost US${cost:.2f}.\n\nBands: " + ", ".join(f"{b}: {c[b]}" for b in range(1, 6)) + "\n")


if __name__ == "__main__":
    main()
