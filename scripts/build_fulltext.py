"""Build the free full-text "sidecar" for the questions already in the banks (2000 onwards). No AI, no key.

The compiled PDFs of 2000-2026 have a text layer. This re-runs the same splitters the extract scripts used, to find each
question's regions on the pages, but instead of drawing the regions as pictures it reads the text inside them with PyMuPDF
(page.get_text(clip=...)). The result goes into tagging/fulltext/<bank>.json, next to the 1999 entries read from scans:
    {question id: {"text": ..., "ms_text": ..., "figures": [], "source": "text-layer"}}
Questions are found through their refs (paper file id + question label), so the bank itself is not touched. Figures are
only text labels here (no descriptions): the screenshots stay the thing the site and the paper builders show.
Entries made by scripts/ingest_ib_scan.py (source "vision") are never overwritten.

Usage: python scripts/build_fulltext.py --bank physics-p2 --pdf input/*.pdf [--only PREFIX] [--from-year Y] [--to-year Y]
"""
import argparse
import json
import re
import sys
from pathlib import Path

from common import bank_paths, get_bank, load_config
from ingest_ib import (content_rect, find_files, ms_segments, open_pdfs, parse_id, split_questions, wanted_paper)
from ingest_ib_mcq import answer_key
from ingest_ib_old import content_rect_old, label_key, ms_old, split_old  # noqa: F401

ROOT = Path(__file__).resolve().parent.parent
FULLTEXT = ROOT / "tagging" / "fulltext"
DOTS = re.compile(r"^[\s.·…_\-–—]{6,}$")
NOISE = re.compile(r"^\s*(\(?This question continues.*|Turn over|-\s*\d+\s*-|\d{4}-\d{3,4}|\d+)\s*$", re.I)


def clip_text(page, rect):
    lines = []
    for ln in page.get_text("text", clip=rect).splitlines():
        ln = ln.strip()
        if not ln or DOTS.match(ln) or NOISE.match(ln):
            continue
        lines.append(ln)
    return "\n".join(lines)


def region_text(doc, regions, rect_fn):
    parts = []
    for pno, y0, y1 in regions:
        rect = rect_fn(doc[pno], y0, y1)
        if rect is not None:
            parts.append(clip_text(doc[pno], rect))
    return "\n\n".join(p for p in parts if p)


def ms_text(doc, segs):
    return "\n\n".join(t for t in (clip_text(doc[pno], rect) for pno, rect, _ in segs) if t)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True)
    ap.add_argument("--pdf", required=True, nargs="+")
    ap.add_argument("--only")
    ap.add_argument("--from-year", type=int, default=2000)
    ap.add_argument("--to-year", type=int, default=2100)
    args = ap.parse_args()

    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    paths = bank_paths(cfg, bank["id"])
    questions = json.loads(paths["questions"].read_text())["questions"]
    by_ref = {}
    for q in questions:
        for r in q.get("refs", []):
            by_ref.setdefault((r["paper"], r["q"]), q["id"])
    out_path = FULLTEXT / f"{bank['id']}.json"
    side = json.loads(out_path.read_text()) if out_path.exists() else {}
    mcq = bank["kind"] == "mcq"

    def want(fid):
        m = parse_id(fid)
        return wanted_paper(bank, fid, args.only, args.from_year) and m and m["year"] <= args.to_year

    doc = open_pdfs(args.pdf, want)
    files = find_files(doc)
    papers = sorted(f for f in files if "_qp_" in f and want(f))
    print(f"{len(doc)} pages, {len(papers)} question papers")
    done = missing = 0
    for qp_id in papers:
        meta = parse_id(qp_id)
        ms_id = qp_id.replace("_qp_", "_ms_")
        old = meta["year"] < 2016
        warns, texts = [], {}
        if mcq:
            regions = split_questions(doc, *files[qp_id], warns, qp_id, loose=old)
            rect_fn = content_rect_old if old else content_rect
            key = answer_key(doc, *files[ms_id]) if ms_id in files else {}
            for q, reg in regions.items():
                texts[q] = (region_text(doc, reg, rect_fn), key.get(q) or "")
        elif old:
            names = {}
            regions = split_old(doc, *files[qp_id], warns, qp_id, names)
            numeric = not regions
            if numeric:
                regions = split_old(doc, *files[qp_id], warns, qp_id, names, numeric=True)
            segs = ms_old(doc, *files[ms_id], warns, numeric) if ms_id in files else {}
            for q, reg in regions.items():
                k = int(q[1:]) if q[0] == "Q" else q
                texts[k] = (region_text(doc, reg, content_rect_old), ms_text(doc, segs.get(q, [])))
        else:
            regions = split_questions(doc, *files[qp_id], warns, qp_id, {})
            segs = ms_segments(doc, *files[ms_id], warns) if ms_id in files else {}
            for q, reg in regions.items():
                texts[q] = (region_text(doc, reg, content_rect), ms_text(doc, segs.get(q, [])))
        for q, (t, m) in texts.items():
            qid = by_ref.get((qp_id, q))
            if qid is None:
                continue
            if side.get(qid, {}).get("source") == "vision":
                continue
            side[qid] = {"text": t, "ms_text": m, "figures": [], "source": "text-layer"}
            done += 1
            if len(t) < 20:
                missing += 1
        print(f"  {qp_id}: {len(texts)} questions")
    FULLTEXT.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(dict(sorted(side.items())), ensure_ascii=False, indent=0))
    print(f"wrote {done} entries ({missing} with almost no text) to {out_path}")


if __name__ == "__main__":
    main()
