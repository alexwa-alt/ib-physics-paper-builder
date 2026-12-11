"""Add raw IB Physics Paper 1A (multiple choice) past papers to an MCQ bank.

Input is the "super PDF" made by scripts/apps_script/compile_papers.gs (see ingest_ib.py for how its divider pages
work). No AI is used. For each question paper this script
  * finds where each question starts (the bold "N." at the left margin; several questions share a page),
  * crops each question to its own greyscale image (a question that runs over a page break is stacked into one),
  * reads the answer letter from the answer-key table in the matching markscheme ("1. B  16. A  31. -  ..."),
  * adds the question to site/data/<bank>/questions.json in the same format as the other multiple-choice banks.

The page-finding code is shared with ingest_ib.py (Paper 2), so the two always agree on page geometry.

Things to know about the IB layout:
  * The answer key lists 60 numbers whatever the paper: unused numbers show a dash. Standard level uses 1-25 and
    higher level 1-40 (new syllabus, first examined 2025), so the number of questions is read from the paper, not
    assumed. A paper and its key that disagree are reported as a warning.
  * Standard and higher level papers share many questions. They are banked separately here (each keeps its own
    reference); run scripts/merge_duplicates.py afterwards to merge repeats.
  * Questions already in the bank (same paper id and number) are skipped, so it is safe to run again. A banked
    question with no answer yet gets it filled in once its markscheme is in the PDF.
  * New questions have no topic section yet (papers are in exam order). Run the tagger afterwards.

Usage:
  python scripts/ingest_ib_mcq.py --bank physics-p1a --pdf input/ib_physics_compiled_part1.pdf [part2.pdf ...]
  python scripts/ingest_ib_mcq.py --bank physics-p1a --pdf ... --only ibphys_sl_2025may   # a pilot: one session
  python scripts/ingest_ib_mcq.py --bank physics-p1a --pdf ... --dry-run                   # report only
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

import pymupdf
from PIL import Image

from common import bank_paths, config_outline, get_bank, load_config, save_json, to_16_grey, write_manifest
from ingest_ib_old import content_rect_old
from ingest_ib import (check_cover, content_rect, find_files, open_pdfs, parse_id, split_questions,  # noqa: F401 (shared geometry)
                       wanted_paper)

# In the key a question number is followed by its letter, or by a dash when the paper has no such question.
KEY_RE = re.compile(r"(?<!\d)(\d{1,2})\.\s*\n\s*([ABCD–—−-])\s*(?=\n|$)")
GAP_PX = 0.1                 # white gap, in inches, between the parts of a question that runs over a page


def answer_key(doc, first, last):
    """{question number: letter} from the markscheme pages; dashes (unused numbers) are left out."""
    text = "\n".join(doc[p].get_text() for p in range(first, last + 1))
    return {int(n): letter for n, letter in KEY_RE.findall(text) if letter in "ABCD"}


def trim(img, pad=8, threshold=200):
    """Crop the white border away, keeping a small margin (the same as ingest_mcq.py)."""
    box = img.point(lambda v: 255 if v < threshold else 0).getbbox()
    if not box:
        return img
    x0, y0, x1, y1 = box
    return img.crop((max(0, x0 - pad), max(0, y0 - pad), min(img.width, x1 + pad), min(img.height, y1 + pad)))


def question_image(doc, regions, dpi, rect_fn=content_rect):
    """One image for a question: each page's part rendered, trimmed and stacked. Returns (image, parts used).
    rect_fn picks the part of the page to keep (papers before 2016 have wider margins: see ingest_ib_old.py)."""
    parts = []
    for pno, y0, y1 in regions:
        rect = rect_fn(doc[pno], y0, y1)
        if rect is None:
            continue                       # only white space between this question and the next
        pix = doc[pno].get_pixmap(dpi=dpi, clip=rect, colorspace=pymupdf.csGRAY, alpha=False)
        parts.append(trim(Image.frombytes("L", (pix.width, pix.height), pix.samples)))
    if not parts:
        return None
    if len(parts) == 1:
        return to_16_grey(parts[0])
    gap = int(dpi * GAP_PX)
    img = Image.new("L", (max(p.width for p in parts), sum(p.height for p in parts) + gap * (len(parts) - 1)), 255)
    y = 0
    for p in parts:
        img.paste(p, (0, y))
        y += p.height + gap
    return to_16_grey(img)


def fill_answer(question, paper, number, letter):
    """Give a banked question the answer letter from a markscheme, only if it has none yet. True if it changed."""
    if not letter or question.get("answer"):
        return False
    question["answer"] = letter
    for r in question.get("refs", []):
        if r.get("paper") == paper and r.get("q") == number:
            r["answer"] = letter
    return True


def report_missing(no_scheme, questions):
    """Say which papers have no answers, in the log and (on GitHub) on the run's summary page."""
    gaps = {}
    for q in questions:
        for r in q.get("refs", []):
            if not (q.get("answer") or r.get("answer")):
                gaps[r["paper"]] = gaps.get(r["paper"], 0) + 1
    lines = []
    if no_scheme:
        lines.append("Question papers with NO markscheme in the PDF (add it to the Drive folder, compile again and run "
                     "this script again to fill the answers in): " + ", ".join(sorted(no_scheme)))
    if gaps:
        lines.append("Banked questions that still have no answer letter: "
                     + ", ".join(f"{p} ({n})" for p, n in sorted(gaps.items())))
    if not lines:
        return
    print("\nMISSING MARKSCHEMES / ANSWERS")
    for line in lines:
        print("  " + line)
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write("## Missing markschemes / answers\n\n" + "\n\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True, help="an MCQ bank, e.g. physics-p1a")
    ap.add_argument("--pdf", required=True, nargs="+", help="the compiled super PDF (all parts, if there are several)")
    ap.add_argument("--only", help="only paper ids starting with this, e.g. ibphys_sl_2025may")
    ap.add_argument("--from-year", type=int, help="skip papers older than this year")
    ap.add_argument("--dry-run", action="store_true", help="report what would be added; write nothing")
    args = ap.parse_args()

    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    if bank["kind"] != "mcq":
        sys.exit(f"{args.bank} is not an MCQ bank (use ingest_ib.py for structured banks)")
    paths = bank_paths(cfg, bank["id"])
    dpi = cfg["render_dpi"]
    folder, prefix = paths["images"], paths["image_prefix"]

    chapters, sections = config_outline(cfg, bank["id"])      # the syllabus topics questions are filed under
    existing = {"kind": bank["kind"], "questions": [], "sections": sections, "chapters": chapters}
    if paths["questions"].exists():
        existing = json.loads(paths["questions"].read_text())
        existing["sections"] = existing.get("sections") or sections
        existing["chapters"] = existing.get("chapters") or chapters
    have = {(r["paper"], r["q"]) for q in existing["questions"] for r in q.get("refs", [])}
    by_ref = {(r["paper"], r["q"]): q for q in existing["questions"] for r in q.get("refs", [])}
    sn = max([r["sn"] for q in existing["questions"] for r in q.get("refs", [])] or [0])

    doc = open_pdfs(args.pdf, lambda fid: wanted_paper(bank, fid, args.only, args.from_year))
    files = find_files(doc)
    papers = sorted((f for f in files if "_qp_" in f and wanted_paper(bank, f, args.only, args.from_year)),
                    key=lambda f: (parse_id(f)["year"], parse_id(f)["session"] != "may", parse_id(f)["level"],
                                   parse_id(f)["tz"]))
    print(f"{', '.join(args.pdf)}: {len(doc)} pages, {len(files)} source files, {len(papers)} question papers to read")
    if not args.dry_run:
        folder.mkdir(parents=True, exist_ok=True)

    warnings, added, skipped, filled, no_scheme = [], [], 0, [], []
    for qp_id in papers:
        meta = parse_id(qp_id)
        ms_id = qp_id.replace("_qp_", "_ms_")
        regions = split_questions(doc, *files[qp_id], warnings, qp_id, loose=meta["year"] < 2016)
        check_cover(doc, *files[qp_id], meta, warnings, qp_id)
        key = answer_key(doc, *files[ms_id]) if ms_id in files else {}
        if ms_id not in files:
            warnings.append(f"{qp_id}: no markscheme in the PDF, so no answers")
            no_scheme.append(qp_id)
        elif not key:
            warnings.append(f"{ms_id}: no answer key found in the markscheme")
        print(f"  {qp_id}: {len(regions)} questions, {len(key)} answers")
        if key and set(key) != set(regions):
            warnings.append(f"{qp_id}: the paper has questions {sorted(regions)[:1]}-{max(regions, default=0)} but the "
                            f"key answers {sorted(key)[:1]}-{max(key)}; check the missing ones: "
                            f"{sorted(set(regions) ^ set(key))}")
        for q in sorted(regions):
            if (qp_id, q) in have:
                skipped += 1
                old = by_ref.get((qp_id, q))
                if old is not None and fill_answer(old, qp_id, q, key.get(q)):     # a markscheme that arrived later
                    filled.append(old["id"])
                continue
            img = question_image(doc, regions[q], dpi, content_rect_old if meta["year"] < 2016 else content_rect)
            if img is None:
                warnings.append(f"{qp_id} Q{q}: no content found, left out")
                continue
            sn += 1
            name = f"{sn}.png"
            if not args.dry_run:
                img.save(folder / name, optimize=True)
            answer = key.get(q)
            if answer is None and key:
                warnings.append(f"{qp_id} Q{q}: no answer found in the markscheme")
            added.append({
                "id": f'{bank.get("id_prefix", "q")}{sn}', "image": f"{prefix}/{name}",
                "w_mm": round(img.width / dpi * 25.4, 1), "h_mm": round(img.height / dpi * 25.4, 1),
                "chapter": None, "section": None, "levels": [meta["level"]], "answer": answer,
                "refs": [{"sn": sn, "q": q, "paper": qp_id, "session": meta["session"], "year": meta["year"],
                          "component": meta["component"], "level": meta["level"], "tz": meta["tz"],
                          "answer": answer}],
            })

    print(f"\nAdded {len(added)} questions, skipped {skipped} already in the bank, {len(filled)} answers filled in, "
          f"{len(warnings)} warnings")
    for w in warnings:
        print("  !", w)
    report_missing(no_scheme, existing["questions"] + added)
    if args.dry_run or not (added or filled):
        return
    existing["questions"] += added
    existing["generated"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    save_json(paths["questions"], existing, compact=True)
    save_json(paths["data"] / "ingest_review.json",
              {"generated": existing["generated"], "added": len(added), "warnings": warnings})
    write_manifest(cfg)
    print(f"Saved {paths['questions']}")


if __name__ == "__main__":
    main()
