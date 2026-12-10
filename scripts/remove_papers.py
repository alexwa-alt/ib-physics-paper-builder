"""Remove the questions that came from certain papers, so a faulty paper can be fixed in Drive and extracted again.

The extractor skips any question already in a bank, so re-running it never replaces a bad question. Run this first:
it takes out every question whose paper id starts with one of the given prefixes, with its tags, placements and image
files. Then fix the file in Drive, compile again, and run "1. Extract questions" (use its "only" box for one paper).

A question that has been merged from several papers (a repeat found by merge_duplicates.py) loses only the references
to the removed papers; it stays if it still has another paper, and its images are kept.

Usage:
  python scripts/remove_papers.py --bank physics-p1a --prefix ibphys_sl_2022nov_            # report only
  python scripts/remove_papers.py --bank all --prefix ibphys_sl_2022nov_ --apply            # make the change
  several prefixes: --prefix ibphys_sl_2022nov_ --prefix ibphys_sl_2023nov_qp_p3
"""
import argparse
import os
import sys

from common import bank_paths, get_bank, load_config, load_json, save_json, write_manifest


def image_files(obj):
    """Every 'image' path inside a question (the question pages, the markscheme pages, a single image)."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "image" and isinstance(v, str):
                yield v
            else:
                yield from image_files(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from image_files(v)


def remove(questions, tags, placements, prefixes):
    """Returns (kept questions, removed ids, references dropped from kept questions, image paths to delete).
    Tags and placements are edited in place."""
    prefixes = tuple(prefixes)
    kept, removed, trimmed, images = [], [], 0, []
    for q in questions:
        refs = q.get("refs", [])
        gone = [r for r in refs if str(r.get("paper", "")).startswith(prefixes)]
        if not gone:
            kept.append(q)
        elif len(gone) == len(refs):
            removed.append(q["id"])
            tags.pop(q["id"], None)
            placements.pop(q["id"], None)
            images += list(image_files(q))
        else:
            q["refs"] = [r for r in refs if r not in gone]
            trimmed += len(gone)
            kept.append(q)
    return kept, removed, trimmed, images


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True, help="a bank id, or 'all' for every bank")
    ap.add_argument("--prefix", required=True, action="append",
                    help="remove questions from papers whose id starts with this, e.g. ibphys_sl_2022nov_")
    ap.add_argument("--apply", action="store_true", help="write the change (default: report only)")
    args = ap.parse_args()
    prefixes = [p.strip() for raw in args.prefix for p in raw.split(",") if p.strip()]
    if not prefixes or any(len(p) < 8 for p in prefixes):
        sys.exit("Each prefix must be at least 8 characters (for example ibphys_sl_2022nov_), so a typo cannot empty a bank.")

    cfg = load_config()
    banks = [f"{s}-{b}" for s, v in cfg["subjects"].items() for b in v["banks"]] if args.bank == "all" else [args.bank]
    total = 0
    for bank in banks:
        get_bank(cfg, bank)
        paths = bank_paths(cfg, bank)
        qdata = load_json(paths["questions"], None)
        if not qdata or not qdata.get("questions"):
            print(f"{bank}: no questions")
            continue
        tags, placements = load_json(paths["tags"], {}), load_json(paths["placements"], {})
        before = qdata["questions"]
        kept, removed, trimmed, images = remove(before, tags, placements, prefixes)
        print(f"{bank}: {len(removed)} questions removed ({len(before)} -> {len(kept)})"
              + (f", {trimmed} references trimmed from merged questions" if trimmed else "")
              + f", {len(images)} image files")
        total += len(removed)
        if not args.apply or not (removed or trimmed):
            continue
        qdata["questions"] = kept
        save_json(paths["questions"], qdata, compact=True)
        for key, obj in (("tags", tags), ("placements", placements)):
            if paths[key].exists():            # an untagged bank has no such file: do not create an empty one
                save_json(paths[key], obj)
        site = paths["data"]
        while site.name != "site":
            site = site.parent
        for rel in images:
            f = site / rel
            if f.exists():
                os.remove(f)
    if args.apply:
        write_manifest(cfg)
    print(f"{total} questions {'removed' if args.apply else 'would be removed'} in all."
          + ("" if args.apply else " Report only. Add --apply to make the change."))


if __name__ == "__main__":
    main()
