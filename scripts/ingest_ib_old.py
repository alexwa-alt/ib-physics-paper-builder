"""Add IB Physics Paper 2 and Paper 3 past papers from BEFORE 2016 to a structured bank (no AI).

Papers from 2003 (checked on 2003, 2008 and 2013) use a different layout from 2016 on, so ingest_ib.py cannot read them:
  * questions are labelled by section or option, not numbered straight through: Paper 2 has A1, A2, ... B1, B2 ...;
    Paper 3 has A1, A2 ... then B1 ... for each option (the letter is the option);
  * the markscheme is plain prose (no table): each question starts with its bold label at the left margin, and the
    marks are printed as [2] or [2 max] at the right.
Everything else (finding the files in the compiled PDF, cropping and saving the images, the bank format) is shared
with ingest_ib.py. The question label ("A1", "C2") is stored as the question's `q`.

Usage (same arguments as ingest_ib.py):
  python scripts/ingest_ib_old.py --bank physics-p2 --pdf input/ib_physics_compiled_part*.pdf --to-year 2015 [--only ibphys_sl_2013may] [--dry-run]
"""
import argparse
import datetime as dt
import json
import re
import sys

import pymupdf

from common import bank_paths, bank_papers, config_outline, get_bank, load_config, save_json, split_allows
from ingest_ib import (HEADER_Y, FOOTER_Y, MARK_RE, OPTION_RE, PAD, QP_SCALE, MS_SCALE, check_cover, check_level,
                       find_files, is_blank, open_pdfs, parse_id, render, wanted_paper)

LABEL_RE = re.compile(r"([A-J])(\d{1,2})\.(?:\s.{0,20})?")  # a bold "B2." at the left margin (a markscheme may add "Part 1")
SECTION_OLD_RE = re.compile(r"SECTION\s+([A-C])\b", re.I)
MS_MARK_RE = re.compile(r"\[(\d{1,2})(?:\s*max)?\]")  # "[2]" or "[2 max]" at the right of a markscheme row
LABEL_X = 80                                          # labels sit left of this (points)
MS_HEADER_Y, MS_FOOTER_Y = 52, 800


def label_key(label):
    return (label[0], int(label[1:]))


NUM_RE = re.compile(r"(\d{1,2})\.")          # the newer layout (Nov 2013 to 2015): a bold "4." at the left margin


def starts(page, y_min, y_max, numeric=False):
    """[(label, y)] for each bold label at the left margin, top to bottom. In numeric mode a plain number comes back as
    "#4" (its letter is the option heading above it, see label_events)."""
    out = []
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            spans = line["spans"]
            if not spans:
                continue
            t = spans[0]["text"].strip()
            x0, y0 = line["bbox"][:2]
            m = (NUM_RE if numeric else LABEL_RE).fullmatch(t)
            if m and x0 < LABEL_X and y_min - 8 <= y0 <= y_max and "Bold" in spans[0]["font"]:
                out.append(("#" + m[1] if numeric else m[1] + m[2], y0))
    return sorted(out, key=lambda s: s[1])


def head_lines(page):
    """[(y, 'section' or 'option', info)] for 'SECTION A' and 'Option A - name' lines."""
    out = []
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            t = "".join(s["text"] for s in line["spans"]).replace("\xa0", " ").strip()
            x0, y0 = line["bbox"][:2]
            if not HEADER_Y - 8 <= y0 <= FOOTER_Y:
                continue
            m = OPTION_RE.fullmatch(t)
            if m and x0 < 75:
                out.append((y0, "option", (m[1], m[2].strip())))
            elif SECTION_OLD_RE.fullmatch(t):
                out.append((y0, "section", SECTION_OLD_RE.fullmatch(t)[1].upper()))
    return sorted(out, key=lambda h: h[0])


def label_events(page, y_min, y_max, numeric, letter):
    """([(y, label or None, option info)], letter): labels and headings on one page, top to bottom. In numeric mode
    a label gets the letter of the last 'Option X' heading ('Q' when there is none: Paper 2 numbers straight through)."""
    items = [(y, "lab", lab) for lab, y in starts(page, y_min, y_max, numeric)]
    items += [(y, kind, info) for y, kind, info in head_lines(page)]
    out = []
    for y, kind, val in sorted(items, key=lambda i: i[0]):
        if kind == "lab":
            out.append((y - 4, letter + val[1:] if val.startswith("#") else val, None))
        else:
            if kind == "option":
                letter = val[0]
            out.append((y - 4, None, val))
    return out, letter


def split_old(doc, first, last, warnings, label, names, numeric=False):
    """{label: [(page, y0, y1)]}. names is filled with {option letter: option name}."""
    regions, current, last_n, letter = {}, None, {}, "Q"
    for pno in range(first, last + 1):
        page = doc[pno]
        if is_blank(page):
            continue
        events = []
        found, letter = label_events(page, HEADER_Y, FOOTER_Y, numeric, letter)
        for y, lab, info in found:
            if lab is None:
                if isinstance(info, tuple):
                    names[info[0]] = info[1]
                events.append((y, None, info))
                continue
            ltr, n = ("*" if numeric else lab[0]), int(lab[1:])     # numeric: one count for the whole paper
            if n == last_n.get(ltr, 0) + 1 or (n == 1 and ltr not in last_n):
                last_n[ltr] = n
                events.append((y, lab, None))
            elif n > last_n.get(ltr, 0) + 1:
                warnings.append(f"{label}: page {pno + 1} has {lab}. but number {last_n.get(ltr, 0) + 1} was expected")
                last_n[ltr] = n
                events.append((y, lab, None))
        edges = [(HEADER_Y, current)]
        for y, lab, head in events:
            edges.append((y, lab))
        edges.append((FOOTER_Y, None))
        for (y0, q), (y1, _) in zip(edges, edges[1:]):
            if q is not None and y1 - y0 > 3:
                regions.setdefault(q, []).append((pno, y0, y1))
        current = edges[-2][1] if len(edges) > 2 else current
    return regions


def x_range(page, y0, y1):
    """The widest horizontal extent of the text and drawings between y0 and y1, kept inside the page's printed area
    (older papers have wider margins and a hatched strip on one side that must stay out)."""
    xs0, xs1 = [], []
    for b in page.get_text("blocks"):
        if y0 - 1 <= b[1] and b[3] <= y1 + 1 and "Turn over" not in b[4]:
            xs0.append(b[0]); xs1.append(b[2])
    return xs0, xs1


def content_rect_old(page, y0, y1):
    top, bottom = max(y0, HEADER_Y), min(y1, FOOTER_Y)
    boxes = []
    for b in page.get_text("dict")["blocks"]:          # lines, not blocks: a block can run across two questions
        for ln in b.get("lines", []):
            r = pymupdf.Rect(ln["bbox"])
            txt = "".join(sp["text"] for sp in ln["spans"])
            if txt.strip() and top - 1 <= (r.y0 + r.y1) / 2 <= bottom + 1 and "Turn over" not in txt:
                boxes.append(r)
    for d in page.get_drawings():
        r = d["rect"]
        if r.y0 >= top and r.y1 <= bottom and r.width < page.rect.width * 0.95 and r.x0 > 20 and r.x1 < page.rect.width - 20:
            boxes.append(r)
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"])
        if r.y0 >= top and r.y1 <= bottom and r.x0 > 20:
            boxes.append(r)
    if not boxes:
        return None
    u = pymupdf.Rect(boxes[0])
    for r in boxes[1:]:
        u |= r
    left = max(18, min(u.x0, 40) - 4) if u.x0 < 60 else max(18, u.x0 - 6)
    right = min(page.rect.width - 18, u.x1 + 6)
    return pymupdf.Rect(left, max(u.y0 - PAD, top), right, min(u.y1 + PAD + 6, bottom))


def region_marks_old(page, y0, y1):
    clip = pymupdf.Rect(0, max(y0, HEADER_Y), page.rect.width, min(y1, FOOTER_Y))
    return sum(int(m) for m in MARK_RE.findall(page.get_text(clip=clip)))


def ms_old(doc, first, last, warn, numeric=False):
    """{label: [(page, Rect, marks)]} from a prose markscheme: a row block starts at a bold label and runs to the next."""
    out, cur, letter, started = {}, None, "Q", not numeric
    for pno in range(first, last + 1):
        page = doc[pno]
        if not started:                                # the numbered marking instructions come before the first heading
            started = bool(head_lines(page))
            if not started:
                continue
        found, letter = label_events(page, MS_HEADER_Y, MS_FOOTER_Y, numeric, letter)
        edges = [(y, lab) for y, lab, _ in found]
        edges = [(MS_HEADER_Y + 8, cur)] + edges + [(MS_FOOTER_Y, None)]
        for (y0, q), (y1, nxt) in zip(edges, edges[1:]):
            if q is None or y1 - y0 < 6:
                continue
            clip = pymupdf.Rect(0, y0, page.rect.width, y1)
            body = page.get_text(clip=clip).strip()
            if not body:
                continue
            right = page.get_text(clip=pymupdf.Rect(page.rect.width * 0.6, y0, page.rect.width, y1))
            marks = sum(int(m) for m in MS_MARK_RE.findall(right))        # the marks column, "[2]" or "[2 max]"
            rect = content_rect_old(page, y0, y1)
            if rect is None:
                continue
            out.setdefault(q, []).append((pno, pymupdf.Rect(rect.x0, rect.y0, rect.x1, rect.y1), marks))
        cur = edges[-2][1] if len(edges) > 2 else cur
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True)
    ap.add_argument("--pdf", required=True, nargs="+")
    ap.add_argument("--only")
    ap.add_argument("--from-year", type=int, default=0)
    ap.add_argument("--to-year", type=int, default=2015)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    if bank["kind"] != "structured" or not set(bank_papers(bank)) & {"2", "3"}:
        sys.exit("this reads Paper 2 and Paper 3 only")
    paths = bank_paths(cfg, bank["id"])
    dpi = cfg["render_dpi"]
    prefix, folder = paths["image_prefix"], paths["images"]
    chapters, sections = config_outline(cfg, bank["id"])
    existing = {"kind": bank["kind"], "questions": [], "sections": sections, "chapters": chapters}
    if paths["questions"].exists():
        existing = json.loads(paths["questions"].read_text())
    have = {(r["paper"], r["q"]) for q in existing["questions"] for r in q.get("refs", [])}
    sn = max([r["sn"] for q in existing["questions"] for r in q.get("refs", [])] or [0])

    def want(fid):
        m = parse_id(fid)
        return wanted_paper(bank, fid, args.only, args.from_year) and m and m["year"] <= args.to_year

    doc = open_pdfs(args.pdf, want)
    files = find_files(doc)
    papers = sorted((f for f in files if "_qp_" in f and want(f)),
                    key=lambda f: (parse_id(f)["year"], parse_id(f)["session"] != "may", parse_id(f)["level"], parse_id(f)["tz"]))
    print(f"{len(doc)} pages, {len(files)} source files, {len(papers)} question papers to read")
    warnings, added = [], []
    if not args.dry_run:
        folder.mkdir(parents=True, exist_ok=True)
    for qp_id in papers:
        meta = parse_id(qp_id)
        ms_id = qp_id.replace("_qp_", "_ms_")
        names = {}
        regions = split_old(doc, *files[qp_id], warnings, qp_id, names)
        numeric = not regions                          # Nov 2013 to 2015: plain numbers, options restart at 1
        if numeric:
            regions = split_old(doc, *files[qp_id], warnings, qp_id, names, numeric=True)
        check_cover(doc, *files[qp_id], meta, warnings, qp_id)
        check_level(doc, *files[qp_id], meta, warnings, qp_id)
        if not regions:
            warnings.append(f"{qp_id}: no labelled questions found (file has {files[qp_id][1] - files[qp_id][0] + 1} pages; "
                            f"probably an incomplete file in Drive)")
        segs = ms_old(doc, *files[ms_id], warnings, numeric) if ms_id in files else {}
        if ms_id not in files:
            warnings.append(f"{qp_id}: no markscheme in the PDF")
        print(f"  {qp_id}: {len(regions)} questions, markscheme blocks for {len(segs)}")
        for q in sorted(regions, key=label_key):
            ref = f"{qp_id} {q}"
            if (qp_id, int(q[1:]) if q[0] == "Q" else q) in have:
                continue
            opt = {"letter": q[0], "name": names.get(q[0], "")} if meta["component"] == "3" else None
            if not split_allows(bank, meta["component"], opt):
                continue                      # Paper 3 is shared: 1B takes questions with no option, Paper 2 those with one
            sn += 1
            qimgs, total = [], 0
            for k, (pno, y0, y1) in enumerate(regions[q], 1):
                rect = content_rect_old(doc[pno], y0, y1)
                if rect is None:
                    continue
                total += region_marks_old(doc[pno], y0, y1)
                name = f"{sn}_{k}.png"
                info = render(doc, pno, rect, dpi, folder / name, QP_SCALE) if not args.dry_run else {"w_mm": 0, "h_mm": 0}
                qimgs.append({"image": f"{prefix}/{name}", **info})
            if not qimgs:
                warnings.append(f"{ref}: no content found, left out")
                sn -= 1
                continue
            mimgs, mark_sum = [], 0
            for k, (pno, rect, marks) in enumerate(segs.get(q, []), 1):
                name = f"{sn}_ms{k}.png"
                info = render(doc, pno, rect, dpi, folder / name, MS_SCALE) if not args.dry_run else {"w_mm": 0, "h_mm": 0}
                mimgs.append({"image": f"{prefix}/{name}", **info})
                mark_sum += marks
            if not mimgs:
                status = "missing"
                warnings.append(f"{ref}: no markscheme found")
            else:
                status = "ok"
                if mark_sum != total:
                    warnings.append(f"{ref}: markscheme marks add up to {mark_sum}, paper's [n] marks add up to {total} - check")
            added.append({
                "id": f'{bank.get("id_prefix", "p2-")}{sn}', "pages": qimgs, "ms": mimgs, "ms_status": status,
                "total": total, "chapter": None, "section": None, "levels": [meta["level"]], "answer": None, "option": opt,
                "refs": [{"sn": sn, "q": int(q[1:]) if q[0] == "Q" else q, "paper": qp_id, "session": meta["session"], "year": meta["year"],
                          "component": meta["component"], "level": meta["level"], "tz": meta["tz"]}]})
    print(f"\nAdded {len(added)} questions, {len(warnings)} warnings")
    for w in warnings:
        print("  !", w)
    if args.dry_run or not added:
        return
    existing["questions"] += added
    existing["generated"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    save_json(paths["questions"], existing, compact=True)
    print("saved", paths["questions"])


if __name__ == "__main__":
    main()
