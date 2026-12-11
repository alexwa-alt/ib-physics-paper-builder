"""List every paper in the compiled PDFs (the release): one line per paper number and year, and which banks read it.

Reads only the divider pages, so it is quick. Use it to check that every kind of paper made it into the release and
is read by a bank (config.yaml: banks > paper).

Usage:  python scripts/list_release_papers.py --pdf input/ib_physics_compiled_part*.pdf
"""
import argparse
import collections
import re
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).parent))
from common import bank_papers, load_config  # noqa: E402
from ingest_ib import DIVIDER_RE, parse_id  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", required=True, nargs="+")
    args = ap.parse_args()
    cfg = load_config()
    banks = {}
    for s, v in cfg["subjects"].items():
        for k, b in v["banks"].items():
            for p in bank_papers(b):
                banks[p] = f"{banks[p]} and {s}-{k}" if p in banks else f"{s}-{k}"

    seen = {}
    for path in args.pdf:
        with pymupdf.open(path) as doc:
            for p in doc:
                m = DIVIDER_RE.match(p.get_text()[:200])
                if m:
                    seen[m[1]] = parse_id(m[1])
    count = collections.defaultdict(lambda: collections.Counter())
    for fid, meta in seen.items():
        if meta["kind"] == "qp":
            count[meta["component"]][meta["year"]] += 1
    print(f"{len(seen)} files in {len(args.pdf)} PDFs ({sum(1 for m in seen.values() if m['kind'] == 'qp')} question papers)")
    for comp in sorted(count):
        years = count[comp]
        bank = banks.get(comp)
        print(f"\nPaper {comp}: {sum(years.values())} question papers, {min(years)}-{max(years)}  ->  "
              + (f"read by {bank}" if bank else "NOT READ BY ANY BANK"))
        print("  " + "  ".join(f"{y}:{n}" for y, n in sorted(years.items())))
    other = sorted(set(re.sub(r"_(sl|hl)_.*", "", f) for f in seen))
    if other != ["ibphys"]:
        print("\nOther file id prefixes:", other)


if __name__ == "__main__":
    main()
