"""Merge duplicate multiple-choice questions into one question that lists every paper it appeared in.

Many Cambridge questions are printed more than once: the same question is in the Core paper and the Extended paper of a
session, and some are reused in later sessions. The older banks already hold such repeats as ONE question with several
"refs" (one per paper). This script does the same for repeats that were imported as separate questions.

Two questions are merged only when ALL of these agree (so nothing is merged on a guess):
  * the transcribed text, including the answer options, is identical (ignoring case and punctuation);
  * the answer letter is the same;
  * they sit in the same topic section;
  * the two question images look the same: either extract.visually_identical (the import's own check) or, for copies
    scanned at a different size, a scaled comparison (same_picture_scaled): no diagram in either, or the diagrams match.
The lowest id is kept. Its refs gain the other questions' refs (so every paper still shows), its levels become the
union (Core + Extended) and the other questions are removed with their tags, placements and image files.

Before any tagging there is no transcribed text, so add --by-image: the match then needs the same answer letter and a
pixel-for-pixel identical picture (question number ignored). Run it again with text after tagging to catch the rest.

Structured banks (1B, 2) have no answer letter or word-for-word text, so they are merged by picture alone and very
strictly: the same option (or none), the same total marks, the same number of pages, and EVERY page pixel-for-pixel
identical (question number ignored). The lowest id is kept; if it has no mark scheme but the repeat has one, it takes
the repeat's. Mark schemes are never compared (their layout differs between papers).

Usage:
  python scripts/merge_duplicates.py --bank physics-p1a --by-image   # report only, before tagging
  python scripts/merge_duplicates.py --bank physics-p2               # structured bank: by picture, report only
  python scripts/merge_duplicates.py --bank chemistry-p2            # report only
  python scripts/merge_duplicates.py --bank chemistry-p2 --apply    # make the change
"""
import argparse
import os
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from common import bank_paths, get_bank, load_config, load_json, save_json, write_manifest

TOKEN = re.compile(r"[a-z0-9]+")
MIN_CHARS = 25


# ---------------------------------------------------------------- comparing pictures that are scaled differently
# Older images are about 20% smaller than newer ones and the newer ones carry the question number, so a pixel-for-pixel
# match fails even for the same question. The text is already known to be identical, so what could still differ is a
# DIAGRAM (or table). So: bring both images to the same text size, call any band of ink much taller than a line of
# text a "graphic", and require (a) neither image has a graphic, or (b) the graphics match when scaled.
GRAPHIC_TIMES_LINE = 2.2      # a band this many times taller than the median text line is a graphic
SCALED_MAX_DIFF = 0.02        # fraction of a graphic's ink allowed to differ after scaling


def _ink(path):
    """Boolean ink array, cropped to the ink, with a lone question number at the left removed."""
    a = np.asarray(Image.open(path).convert("L")) < 160
    xs = np.where(a.any(axis=0))[0]
    a = a[:, xs[0]:]
    cols = a.any(axis=0)
    x = int(np.argmin(cols)) if not cols.all() else len(cols)       # width of the leading ink
    g = x
    while g < len(cols) and not cols[g]:
        g += 1
    if 0 < x < 30 and g - x >= 25 and g < len(cols):                # a short mark, then a clear gap: the number
        a = a[:, g:]
    ys, xs = np.where(a.any(axis=1))[0], np.where(a.any(axis=0))[0]
    return a[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]


def _bands(a):
    rows, out, y = a.any(axis=1), [], 0
    while y < len(rows):
        if rows[y]:
            start = y
            while y < len(rows) and rows[y]:
                y += 1
            out.append((start, y))
        else:
            y += 1
    return out


def _graphics(path):
    a = _ink(path)
    bands = _bands(a)
    line = float(np.median([e - s for s, e in bands]))
    return a, line, [(s, e) for s, e in bands if e - s > GRAPHIC_TIMES_LINE * line]


def _normalised(a, line, s, e, target=30.0):
    c = a[s:e]
    xs = np.where(c.any(axis=0))[0]
    c = c[:, xs[0]:xs[-1] + 1]
    k = target / line
    im = Image.fromarray((~c * 255).astype("uint8")).resize(
        (max(1, round(c.shape[1] * k)), max(1, round((e - s) * k))), Image.LANCZOS)
    return np.asarray(im) < 170


def _grow(a, times=2):
    for _ in range(times):
        p = np.pad(a, 1)
        h, w = a.shape
        a = np.logical_or.reduce([p[dy:dy + h, dx:dx + w] for dy in range(3) for dx in range(3)])
    return a


def same_picture_scaled(path_a, path_b):
    """True if two images of one question differ only in scale / question number (see the notes above)."""
    a, la, ga = _graphics(path_a)
    b, lb, gb = _graphics(path_b)
    if not ga and not gb:
        return True
    if len(ga) != len(gb):
        return False
    for x, y in zip(ga, gb):
        p, q = _normalised(a, la, *x), _normalised(b, lb, *y)
        if abs(p.shape[0] - q.shape[0]) > max(4, 0.06 * p.shape[0]) or abs(p.shape[1] - q.shape[1]) > max(4, 0.06 * p.shape[1]):
            return False
        h, w = min(p.shape[0], q.shape[0]), min(p.shape[1], q.shape[1])
        p, q = p[:h, :w], q[:h, :w]
        diff = (p & ~_grow(q)) | (q & ~_grow(p))
        if diff.sum() / max(1, int(q.sum())) > SCALED_MAX_DIFF:
            return False
    return True


def normalise(text):
    return " ".join(TOKEN.findall((text or "").lower()))


def _id_number(q):
    """The number at the end of an id ("q12" -> 12, "p1-12" -> 12), so ids sort in the order they were made."""
    m = re.search(r"(\d+)$", q["id"])
    return int(m.group(1)) if m else 0


def find_groups(questions, tags, same_picture):
    """Groups (lists of ids, lowest first) of questions that can safely be merged.
    same_picture(question_a, question_b) -> bool is the image comparison (passed in so tests need no images)."""
    buckets = {}
    for q in questions:
        text = normalise((tags.get(q["id"]) or {}).get("text"))
        if len(text) >= MIN_CHARS and q.get("answer"):
            buckets.setdefault((text, q["answer"], q.get("section")), []).append(q)
    groups = []
    for members in buckets.values():
        clusters = []
        for q in sorted(members, key=_id_number):
            for c in clusters:
                if same_picture(c[0], q):
                    c.append(q)
                    break
            else:
                clusters.append([q])
        groups += [[m["id"] for m in c] for c in clusters if len(c) > 1]
    return groups


# ---------------------------------------------------------------- image-only matching (before any tagging)
# Without transcribed text the match must rest on the picture alone, so it is strict: the same answer letter, a
# near-identical shape signature (a cheap filter), and then every pixel of the two crops must agree (question
# number removed, so "5." in the SL paper and "12." in the HL paper do not matter). The scaled check is NOT used here:
# it assumes the text is already known to be identical.
SIGNATURE = 16            # the signature is a SIGNATURE x SIGNATURE grid of light/dark cells
SIZE_SLACK = 3            # pixels; the same question cropped twice is the same size to within this
SIGNATURE_BITS = 14       # at most this many cells may differ for two questions to be compared pixel by pixel


def signature(ink):
    """A 256-bit fingerprint (as an int) of a cropped ink array: its shape at 16x16."""
    img = Image.fromarray((ink * 255).astype("uint8")).resize((SIGNATURE, SIGNATURE), Image.BILINEAR)
    cells = np.asarray(img).ravel() > 40
    return int("".join("1" if c else "0" for c in cells), 2)


def find_groups_by_image(questions, ink_of, identical):
    """Groups of questions that are the same picture. ink_of(question) -> cropped ink array without the number;
    identical(question_a, question_b) -> bool is the strict pixel comparison (both passed in so tests need no files).
    Only questions with an answer letter and the same answer letter are ever grouped."""
    groups = []
    by_answer = {}
    for q in sorted(questions, key=_id_number):
        if q.get("answer"):
            by_answer.setdefault(q["answer"], []).append(q)
    for members in by_answer.values():
        clusters = []                                  # [signature, [questions]]
        for q in members:
            ink = ink_of(q)
            sig = signature(ink)
            for c in clusters:
                head = ink_of(c[1][0]).shape                   # crops of one question differ by a pixel or two at most
                if (abs(head[0] - ink.shape[0]) <= SIZE_SLACK and abs(head[1] - ink.shape[1]) <= SIZE_SLACK
                        and bin(c[0] ^ sig).count("1") <= SIGNATURE_BITS and identical(c[1][0], q)):
                    c[1].append(q)
                    break
            else:
                clusters.append([sig, [q]])
        groups += [[m["id"] for m in c[1]] for c in clusters if len(c[1]) > 1]
    return groups


def find_groups_structured(questions, page_inks, identical_page):
    """Groups of structured questions that are the same question printed twice (see the module notes).
    page_inks(question) -> list of cropped ink arrays, one per page; identical_page(question_a, question_b, i) -> bool."""
    buckets = {}
    for q in sorted(questions, key=_id_number):
        if not q.get("pages") or not q.get("total"):
            continue
        key = (q["total"], len(q["pages"]), (q.get("option") or {}).get("letter"))
        buckets.setdefault(key, []).append(q)
    groups = []
    for members in buckets.values():
        clusters = []                                    # [signature of page 1, shapes of every page, [questions]]
        for q in members:
            inks = page_inks(q)
            sig, shapes = signature(inks[0]), [a.shape for a in inks]      # only these stay in memory, not the pictures
            del inks
            for c in clusters:
                if (len(c[1]) == len(shapes)
                        and all(abs(a[0] - b[0]) <= SIZE_SLACK and abs(a[1] - b[1]) <= SIZE_SLACK for a, b in zip(c[1], shapes))
                        and bin(c[0] ^ sig).count("1") <= SIGNATURE_BITS
                        and all(identical_page(c[2][0], q, i) for i in range(len(shapes)))):
                    c[2].append(q)
                    break
            else:
                clusters.append([sig, shapes, [q]])
        groups += [[m["id"] for m in c[2]] for c in clusters if len(c[2]) > 1]
    return groups


def merge(questions, tags, placements, groups):
    """Returns (new question list, removed ids). Tags and placements are edited in place."""
    by_id = {q["id"]: q for q in questions}
    removed = set()
    for ids in groups:
        keep = by_id[ids[0]]
        refs = list(keep["refs"])
        levels = set(keep.get("levels", []))
        for other_id in ids[1:]:
            other = by_id[other_id]
            have = {(r["paper"], r["q"]) for r in refs}
            refs += [r for r in other["refs"] if (r["paper"], r["q"]) not in have]
            levels |= set(other.get("levels", []))
            removed.add(other_id)
            if other.get("ms") and not keep.get("ms"):           # structured: the kept question lacked a mark scheme
                keep["ms"], keep["ms_status"] = other["ms"], other.get("ms_status", "ok")
                other["ms"] = []                                  # so its files are not deleted with the repeat
            tags.pop(other_id, None)
            placements.pop(other_id, None)
        keep["refs"] = sorted(refs, key=lambda r: r["sn"])
        keep["levels"] = sorted(levels, key=lambda l: ["sl", "hl"].index(l) if l in ("sl", "hl") else 9)
    return [q for q in questions if q["id"] not in removed], removed


def update_id_map(path, bank_key, groups):
    """Keep site/data/id_map.json (old id -> current id, written by merge_banks.py) true after a merge: an id that pointed
    at a removed question now points at the one kept, and a removed id that was never renamed gets an entry of its own."""
    m = load_json(path)
    if m is None:
        return
    gone = {other: ids[0] for ids in groups for other in ids[1:]}
    for table in m.values():
        for old, new in table.items():
            if new in gone:
                table[old] = gone[new]
    own = m.setdefault(bank_key, {})
    for removed, kept in gone.items():
        own.setdefault(removed, kept)
    save_json(path, m)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True)
    ap.add_argument("--apply", action="store_true", help="write the change (default: report only)")
    ap.add_argument("--by-image", action="store_true",
                    help="match on the picture alone (use before tagging, when no question text exists yet)")
    args = ap.parse_args()
    cfg = load_config()
    structured = get_bank(cfg, args.bank).get("kind") == "structured"
    paths = bank_paths(cfg, args.bank)
    qdata = load_json(paths["questions"], {"questions": []})
    tags, placements = load_json(paths["tags"], {}), load_json(paths["placements"], {})
    from extract import visually_identical
    d = cfg["dedupe"]
    site = paths["questions"].parent
    while site.name != "site":
        site = site.parent

    def same_picture(a, b):
        pa, pb = site / a["image"], site / b["image"]
        return (visually_identical(pa, pb, d["max_diff_pixels"], d["max_diff_per_patch"])
                or same_picture_scaled(pa, pb))

    before = qdata["questions"]
    if structured:
        import tempfile
        tmp = Path(tempfile.mkdtemp())
        cache = {}

        def page_inks(q):
            if q["id"] not in cache:
                if len(cache) > 200:                       # the whole bank's pictures would not fit in memory
                    cache.clear()
                cache[q["id"]] = [_ink(site / pg["image"]) for pg in q["pages"]]
            return cache[q["id"]]

        def identical_page(a, b, i):
            paths = []
            for q in (a, b):
                p = tmp / f"{q['id']}_{i}.png"
                if not p.exists():
                    Image.fromarray((page_inks(q)[i] * 255).astype("uint8")).save(p)
                paths.append(p)
            return visually_identical(paths[0], paths[1], d["max_diff_pixels"], d["max_diff_per_patch"])

        groups = find_groups_structured(before, page_inks, identical_page)
    elif args.by_image:
        import tempfile
        tmp = Path(tempfile.mkdtemp())
        cache = {}

        def ink_of(q):
            if q["id"] not in cache:
                cache[q["id"]] = _ink(site / q["image"])
            return cache[q["id"]]

        def identical(a, b):
            paths = []
            for q in (a, b):
                p = tmp / f"{q['id']}.png"
                if not p.exists():
                    Image.fromarray((ink_of(q) * 255).astype("uint8")).save(p)
                paths.append(p)
            return visually_identical(paths[0], paths[1], d["max_diff_pixels"], d["max_diff_per_patch"])

        groups = find_groups_by_image(before, ink_of, identical)
    else:
        groups = find_groups(before, tags, same_picture)
    papers = sum(len(q["refs"]) for q in before)      # counted before merging: merge() edits the questions in place
    kept, removed = merge(before, tags, placements, groups)
    images = {q["id"]: [q["image"]] if q.get("image") else [] for q in before}
    if structured:                           # every file a question owns (merge() has already handed adopted mark schemes to the kept question)
        images = {q["id"]: [i["image"] for i in (q.get("pages") or []) + (q.get("ms") or [])] for q in before}
    print(f"{args.bank}: {len(groups)} groups -> {len(removed)} duplicate questions removed "
          f"({len(before)} -> {len(kept)}); paper references unchanged at {papers}")
    if not args.apply:
        print("Report only. Add --apply to make the change.")
        return
    assert sum(len(q["refs"]) for q in kept) == papers, "a paper reference was lost"
    qdata["questions"] = kept
    save_json(paths["questions"], qdata, compact=True)
    for key, obj in (("tags", tags), ("placements", placements)):
        if paths[key].exists():                  # an untagged bank has no such file: do not create an empty one
            save_json(paths[key], obj)
    for rid in removed:
        for name in images[rid]:
            if (site / name).exists():
                os.remove(site / name)
    update_id_map(site / "data" / "id_map.json", args.bank.split("-", 1)[-1], groups)
    write_manifest(cfg)


if __name__ == "__main__":
    main()
