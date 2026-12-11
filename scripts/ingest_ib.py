"""Add raw IB Physics past papers to a structured bank: 2 Structured or 1B Data (see `papers:` in config.yaml).

Input is the "super PDF" made by scripts/apps_script/compile_papers.gs: every question paper and markscheme one
after another, each preceded by a divider page that reads "SOURCE FILE" and then an id such as
ibphys_sl_2025may_qp_p2tz1  (level, session, question paper or markscheme, paper number, time zone).

No AI is used. For each question paper this script
  * finds where each question starts (the bold question number at the left margin, e.g. "3."),
  * crops each page to its content (dropping the running header, barcode, hatched margin and "Turn over"),
    so a question that runs over several pages becomes several images, and a question that starts part-way down a
    page is cut at the next question's number,
  * finds the question's rows in the matching markscheme table (Question | Answers | Notes | Total) and crops them,
  * adds the question to site/data/<bank>/questions.json in the same format the other structured banks use.

Paper 1B uses exactly the same layout (short questions with parts, answered in boxes), except that its markscheme
prints each part's marks as "[1]" in the Total column; both forms are read. Which papers a bank holds is set by
"papers:" in config.yaml (["2", "3"] for physics-p2, ["1B", "3"] for physics-p1b).

Paper 3 (the old syllabus only, 2016-2024: Section A, then Section B with Options A-D) has the same layout again. It is
shared between two banks: its Section A questions (no option) go to physics-p1b, its Option questions to physics-p2
(`paper_split:` in config.yaml). Paper 1 (old) goes to physics-p1a beside Paper 1A, and the tags mark it Legacy.
"Section B" / "Option A - Relativity" headings between questions are cut off the question above, and each question
records the option it belongs to. 2016-2024 papers number questions 1, 2, 3 ... straight through; earlier papers
number them per option (A1, B2 ...) and have a different markscheme, which this script does not read yet.

Questions already in the bank (same paper and question number) are skipped, so it is safe to run again.
New questions have no section yet (papers are in exam order, not topic order). Run the tagger afterwards.

Usage:
  python scripts/ingest_ib.py --bank physics-p2 --pdf input/ib_physics_compiled_part1.pdf [part2.pdf ...]
  python scripts/ingest_ib.py --bank physics-p1b --pdf input/ib_physics_compiled_part1.pdf [part2.pdf ...]
  python scripts/ingest_ib.py --bank physics-p2 --pdf ... --only ibphys_sl_2025may    # a pilot: one session
  python scripts/ingest_ib.py --bank physics-p2 --pdf ... --from-year 2016 --dry-run                   # report only, write nothing
"""
import argparse
import datetime as dt
import json
import re
import sys

import pymupdf
from PIL import Image

from common import bank_paths, bank_papers, config_outline, split_allows, get_bank, load_config, save_json, to_16_grey, write_manifest

# A divider page: "SOURCE FILE" then the id. A "SECTION" page (a heading before each group) is also a boundary.
ID_RE = re.compile(r"ibphys_(?P<level>sl|hl)_(?P<year>\d{4})(?P<term>may|nov)_(?P<kind>qp|ms)_p(?P<paper>\d[ab]?)(?P<tz>tz\d)?")
DIVIDER_RE = re.compile(r"\s*SOURCE FILE\s*\n\s*(" + ID_RE.pattern + r")\b")
MARK_RE = re.compile(r"\[(\d{1,2})\]")          # "[2]" at the end of a question part
QNUM_RE = re.compile(r"\d{1,2}\.")               # a bold "3." at the left margin starts a question

# Question paper page geometry (points, A4 portrait). The running header (page number, session code) sits above
# HEADER_Y; the barcode and "Turn over" below FOOTER_Y; a hatched strip fills the outer margin (left on even pages,
# right on odd pages), so the crop is kept between LEFT_X and RIGHT_X.
HEADER_Y, FOOTER_Y, LEFT_X, RIGHT_X = 60, 775, 36, 562
PAD = 8
# Markscheme table: landscape A4. Question number column ends near x=75, the Total column starts near x=748 (720-763 in practice; read from the
# "Total" heading of each page, MS_TOTAL_X is only the fallback).
MS_NUM_X, MS_TOTAL_X, MS_LEFT, MS_RIGHT = 75, 748, 44, 807
# Print size recorded for each image (mm), scaled so mixed banks look consistent on the site.
QP_SCALE, MS_SCALE = 0.82, 0.70


def parse_id(fid):
    """'ibphys_sl_2025may_qp_p2tz1' -> metadata, or None."""
    m = ID_RE.fullmatch(fid)
    if not m:
        return None
    d = m.groupdict()
    return {"level": d["level"], "year": int(d["year"]), "session": d["term"], "kind": d["kind"],
            "component": d["paper"].upper(), "tz": d["tz"] or ""}


# ---------- reading the compiled PDF ----------

def find_files(doc):
    """{file id: (first page, last page)} (0-based, inclusive, divider page excluded). SECTION pages end the
    file before them and belong to no file."""
    marks = []
    for p in doc:
        head = p.get_text()[:200]
        m = DIVIDER_RE.match(head)
        if m:
            marks.append((p.number, m[1]))
        elif head.lstrip().startswith("SECTION") and len(p.get_text()) < 200 and "Level (" in head:
            marks.append((p.number, None))      # a divider page ("SECTION / Standard Level (SL) / Paper 2 ..."), not an exam page headed "SECTION A"
    out = {}
    for i, (pno, fid) in enumerate(marks):
        if fid is None:
            continue
        end = marks[i + 1][0] - 1 if i + 1 < len(marks) else len(doc) - 1
        out[fid] = (pno + 1, end)
    return out


def open_pdfs(paths, keep=None):
    """One document from one or more compiled PDFs. With keep (a function of a file id), only the files it accepts
    are copied in, with their divider page, so a 350 MB set never has to fit in memory all at once."""
    def part_number(path):
        m = re.search(r"(\d+)(?!.*\d)", str(path).rsplit("/", 1)[-1])
        return (int(m[1]) if m else 0, str(path))
    if len(paths) == 1 and keep is None:
        return pymupdf.open(paths[0])
    doc = pymupdf.open()
    for path in sorted(paths, key=part_number):          # part2 before part10
        with pymupdf.open(path) as part:
            for fid, (first, last) in find_files(part).items():
                if keep is None or keep(fid):
                    doc.insert_pdf(part, from_page=first - 1, to_page=last)
    return doc


def wanted_paper(bank, fid, only=None, from_year=None):
    meta = parse_id(fid)
    if not meta or meta["component"] not in bank_papers(bank):
        return False
    if from_year and meta["year"] < from_year:
        return False
    return not only or fid.startswith(only)


MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"]
DATE_RE = re.compile(r"\b(?:\d{1,2}\s+)?(" + "|".join(MONTHS) + r")\s+(\d{4})\b", re.I)
MAX_RE = re.compile(r"Maximum total\s*=\s*\[?(\d+)\s*marks?\]?", re.I)      # "= [20 marks]" or "= 35 marks"
SECTION_RE = re.compile(r"Section [A-C]")
OPTION_RE = re.compile(r"Option ([A-H]) [^\w\s] (.+)")        # "Option A \u2014 Relativity" (Paper 3); any dash-like mark
LEVEL_RES = (re.compile(r"\b(Standard|Higher) level\b", re.I), re.compile(r"Physics (SL|HL)\b"))


def check_cover(doc, first, last, meta, warnings, label):
    """Warn when the date printed on the cover is not the session the file is filed under (a paper put in the wrong
    Drive folder gets the wrong session in its id, and would be banked under it)."""
    for pno in range(first, min(first + 3, last + 1)):
        m = DATE_RE.search(doc[pno].get_text()[:1500])
        if m:
            year, term = int(m[2]), "may" if MONTHS.index(m[1].lower()) < 7 else "nov"
            if (year, term) != (meta["year"], meta["session"]):
                warnings.append(f"{label}: the cover says {m[1].title()} {year} but the file is filed as "
                                f"{meta['year']} {meta['session']} - probably in the wrong Drive folder; check before using")
            return


def check_level(doc, first, last, meta, warnings, label):
    """Warn when the cover or the markscheme's heading names the other level (an HL markscheme filed with an SL paper)."""
    covers, headings = set(), set()          # "Standard level" on the cover; "Physics HL" in the Subject Details line
    for pno in range(first, min(first + 4, last + 1)):
        text = doc[pno].get_text()[:2500]
        for rx, found in zip(LEVEL_RES, (covers, headings)):
            found |= {"sl" if m.lower() in ("standard", "sl") else "hl" for m in rx.findall(text)}
    # The cover decides when it names a level: the IB's own heading is sometimes a typo (the 2025 May SL Paper 1B TZ2
    # markscheme says "Physics HL" under a "Standard level" cover).
    seen = covers or headings
    if seen - {meta["level"]}:
        other = "/".join(sorted(x.upper() for x in seen - {meta["level"]}))
        warnings.append(f"{label}: the file names {other} level but it is filed as {meta['level'].upper()} - "
                        f"probably the wrong file in the Drive folder; check before using")


def stated_total(doc, first, last):
    """The 'Maximum total = [20 marks]' printed at the start of a markscheme, or None."""
    for pno in range(first, min(first + 4, last + 1)):
        m = MAX_RE.search(doc[pno].get_text())
        if m:
            return int(m[1])
    return None


# ---------- question papers ----------

def is_blank(page):
    t = page.get_text()
    return "Please do not write on this page" in t or ("BLANK PAGE" in t and len(t) < 300)


def question_starts(page, loose=False):
    """[(question number, y)] for each bold question number at the left margin, top to bottom.
    loose (papers before 2016): the full stop may be missing ("20") or set in a separate span ("5" then ".")."""
    out = []
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            spans = line["spans"]
            if not spans:
                continue
            if loose:                            # a thin space may come before the bold number
                spans = [sp for sp in spans if sp["text"].strip()]
                if not spans:
                    continue
            t = spans[0]["text"].strip()
            if loose and len(spans) > 1 and spans[1]["text"].strip() == ".":
                t += "."
            if loose and t.isdigit():
                t += "."
            x0, y0 = line["bbox"][:2]
            if QNUM_RE.fullmatch(t) and x0 < 60 and HEADER_Y - 8 <= y0 <= FOOTER_Y and "Bold" in spans[0]["font"]:
                out.append((int(t[:-1]), y0))
    return sorted(out, key=lambda s: s[1])


def headings(page):
    """[(y, 'section' or 'option', (letter, name) or None)] for the "Section B" and "Option A - Relativity" lines."""
    out = []
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            t = "".join(s["text"] for s in line["spans"]).replace("\xa0", " ").strip()
            x0, y0 = line["bbox"][:2]
            if not HEADER_Y - 8 <= y0 <= FOOTER_Y:
                continue
            m = OPTION_RE.fullmatch(t)
            if m and x0 < 60:
                out.append((y0, "option", (m[1], m[2].strip())))
            elif SECTION_RE.fullmatch(t):
                out.append((y0, "section", t[-1]))
    return sorted(out, key=lambda h: h[0])


def split_questions(doc, first, last, warnings, label, options=None, loose=False):
    """{question number: [(page number, y0, y1)]} in page order. y0..y1 is the part of the page that belongs to the
    question. A "Section"/"Option" heading ends the question above it and belongs to none (its instruction line
    goes with it). Raises nothing: problems are added to warnings and the questions found so far are kept.
    If options is a dict, it is filled with {question: (letter, name)} for questions inside an option."""
    regions, expected, current, option = {}, 1, None, None
    for pno in range(first, last + 1):
        page = doc[pno]
        if is_blank(page):
            continue
        events = []                      # (y, question number, or None for a heading)
        for n, y in question_starts(page, loose):
            if n == expected:
                events.append((y - 4, n, None))
                expected += 1
            elif n > expected:
                warnings.append(f"{label}: page {pno + 1} has a number {n}. but question {expected} was expected - "
                                f"later questions may be missing")
        for y, kind, info in headings(page):
            events.append((y - 4, None, (kind, info)))
        events.sort(key=lambda e: e[0])
        edges = [(HEADER_Y, current)]
        for y, n, head in events:
            if n is None:                # a heading: nothing belongs to it until the next question number
                if head[0] == "option":
                    option = head[1]
                elif head[1] == "A":     # "Section A": the questions every candidate answers
                    option = None
                edges.append((y, None))
            else:
                if options is not None:
                    options[n] = option
                edges.append((y, n))
        edges.append((FOOTER_Y, None))
        for (y0, q), (y1, _) in zip(edges, edges[1:]):
            if q is not None and y1 - y0 > 3:
                regions.setdefault(q, []).append((pno, y0, y1))
        current = edges[-2][1] if len(edges) > 2 else current
    return regions


def content_rect(page, y0, y1):
    """The part of the page, between y0 and y1, that holds the question: text, drawings and pictures."""
    top, bottom = max(y0, HEADER_Y), min(y1, FOOTER_Y)
    boxes = []
    for b in page.get_text("blocks"):
        r = pymupdf.Rect(b[:4])
        txt = b[4]
        if r.y0 >= top - 1 and r.y1 <= bottom + 1 and r.x1 > LEFT_X and r.x0 < RIGHT_X and "Turn over" not in txt:
            boxes.append(r)
    for d in page.get_drawings():
        r = d["rect"]
        if r.y0 >= top and r.y1 <= bottom and r.x0 >= LEFT_X - 2 and r.x1 <= RIGHT_X + 2:
            boxes.append(r)
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"])
        if r.y0 >= top and r.y1 <= bottom and r.x0 >= LEFT_X - 2 and r.x1 <= RIGHT_X + 2:
            boxes.append(r)
    if not boxes:
        return None
    u = pymupdf.Rect(boxes[0])
    for r in boxes[1:]:
        u |= r
    # the full width keeps every page of a question the same width, so they line up when stacked
    return pymupdf.Rect(LEFT_X, max(u.y0 - PAD, top), RIGHT_X, min(u.y1 + PAD + 6, bottom))


def region_marks(page, y0, y1):
    """Sum of the [n] marks printed in this part of the page."""
    clip = pymupdf.Rect(LEFT_X, max(y0, HEADER_Y), RIGHT_X, min(y1, FOOTER_Y))
    return sum(int(m) for m in MARK_RE.findall(page.get_text(clip=clip)))


# ---------- markschemes ----------

def table_borders(page):
    """y of the long horizontal lines of a markscheme table, top to bottom."""
    return sorted({round((d["rect"].y0 + d["rect"].y1) / 2, 1) for d in page.get_drawings()
                   if d["rect"].width > 250 and d["rect"].height < 3})


def ms_pages(doc, first, last):
    """[(page number, 'Question' heading word or None)] for the pages that hold markscheme rows. The first page of a
    question's rows repeats the heading row (Question | Answers | Notes | Total); pages that carry a long row on
    have no heading, only the table borders."""
    out = []
    for pno in range(first, last + 1):
        page = doc[pno]
        words = page.get_text("words")
        head = {w[4]: w for w in words if w[1] < 140 and w[4] in ("Question", "Answers", "Notes", "Total")}
        if {"Question", "Answers", "Total"} <= set(head):
            out.append((pno, head["Question"]))
        elif len(table_borders(page)) >= 2 and page.get_text().lstrip()[:1] in ("\u2013", "-", "\u2212"):
            out.append((pno, None))               # starts with the "- 7 -" page number line
    return out


def ms_segments(doc, first, last, warn):
    """{question number: [(page number, Rect, marks in the Total column)]} in page order.
    A row is the space between two horizontal table borders. The question number is printed in the first column of
    the question's first row (2024 papers repeat it on every row); rows without one carry on the question above."""
    out = {}
    cur = None
    total_x = MS_TOTAL_X                      # where the Total column starts; it moves a little from file to file
    for pno, qword in ms_pages(doc, first, last):
        page = doc[pno]
        words = page.get_text("words")
        heading = [w[0] for w in words if w[1] < 140 and w[4] == "Total"]
        if heading:                           # pages that carry rows on have no heading: keep the last position
            total_x = heading[0] - 8
        borders = table_borders(page)
        if qword is not None:
            below = [b for b in borders if b > qword[1] + 5]   # the border under the heading row, then the rows
            header_top = max([b for b in borders if b < qword[1] + 2] or [qword[1] - 4])
        else:                                                  # a page that carries rows on: no heading row
            below = borders
            header_top = borders[0]
        if len(below) < 2:
            warn.append(f"markscheme page {pno + 1}: table borders not found")
            continue
        rows = [(a, b) for a, b in zip(below, below[1:]) if b - a > 6]
        blocks = []        # [question, top, bottom, marks]
        for y0, y1 in rows:
            label = [w[4] for w in words if w[0] < MS_NUM_X and y0 <= w[1] < y1 and re.fullmatch(r"\d{1,2}\.?", w[4])]
            if label:
                cur = int(label[0].rstrip("."))
            if cur is None:
                continue                  # rows before question 1 (none expected)
            tot = [int(w[4].strip("[]")) for w in words
                   if w[0] >= total_x and y0 <= w[1] < y1 and re.fullmatch(r"\[?\d{1,2}\]?", w[4])]   # "2" or "[2]"
            marks = tot[-1] if tot else 0
            if blocks and blocks[-1][0] == cur:
                blocks[-1][2] = y1
                blocks[-1][3] += marks
            else:
                blocks.append([cur, y0, y1, marks])
        for i, (q, y0, y1, marks) in enumerate(blocks):
            top = header_top if i == 0 else y0       # the first block keeps the table's heading row (if any)
            out.setdefault(q, []).append((pno, pymupdf.Rect(MS_LEFT - 3, top - 1, MS_RIGHT + 3, y1 + 1), marks))
    return out


# ---------- rendering ----------

def render(doc, pno, rect, dpi, path, scale):
    pix = doc[pno].get_pixmap(clip=rect, dpi=dpi)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    img = to_16_grey(img)  # 16 shades of grey: about a third of the size, same look (see common.py)
    img.save(path, optimize=True)
    return {"w_mm": round(img.width / dpi * 25.4 * scale, 1), "h_mm": round(img.height / dpi * 25.4 * scale, 1)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True, help="a structured bank, e.g. physics-p2")
    ap.add_argument("--pdf", required=True, nargs="+", help="the compiled super PDF (all parts, if there are several)")
    ap.add_argument("--only", help="only paper ids starting with this, e.g. ibphys_sl_2025may")
    ap.add_argument("--from-year", type=int, help="skip papers older than this year (papers before 2016 are laid out "
                    "differently and are not read reliably yet)")
    ap.add_argument("--dry-run", action="store_true", help="report what would be added; write nothing")
    args = ap.parse_args()

    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    if bank["kind"] != "structured":
        sys.exit(f"{args.bank} is not a structured bank")
    paths = bank_paths(cfg, bank["id"])
    dpi = cfg["render_dpi"]
    prefix, folder = paths["image_prefix"], paths["images"]

    chapters, sections = config_outline(cfg, bank["id"])      # the syllabus topics questions are filed under
    existing = {"kind": bank["kind"], "questions": [], "sections": sections, "chapters": chapters}
    if paths["questions"].exists():
        existing = json.loads(paths["questions"].read_text())
        existing["sections"] = existing.get("sections") or sections
        existing["chapters"] = existing.get("chapters") or chapters
    have = {(r["paper"], r["q"]) for q in existing["questions"] for r in q.get("refs", [])}
    sn = max([r["sn"] for q in existing["questions"] for r in q.get("refs", [])] or [0])

    doc = open_pdfs(args.pdf, lambda fid: wanted_paper(bank, fid, args.only, args.from_year))   # question papers and markschemes
    files = find_files(doc)
    papers = sorted((f for f in files if "_qp_" in f and wanted_paper(bank, f, args.only, args.from_year)),
                    key=lambda f: (parse_id(f)["year"], parse_id(f)["session"] != "may", parse_id(f)["level"],
                                   parse_id(f)["tz"]))
    print(f"{', '.join(args.pdf)}: {len(doc)} pages, {len(files)} source files, {len(papers)} question papers to read")

    warnings, added, skipped = [], [], 0
    if not args.dry_run:
        folder.mkdir(parents=True, exist_ok=True)

    for qp_id in papers:
        meta = parse_id(qp_id)
        ms_id = qp_id.replace("_qp_", "_ms_")
        options = {}
        regions = split_questions(doc, *files[qp_id], warnings, qp_id, options)
        check_cover(doc, *files[qp_id], meta, warnings, qp_id)
        check_level(doc, *files[qp_id], meta, warnings, qp_id)
        if not regions:
            warnings.append(f"{qp_id}: no numbered questions found - an older layout (papers before 2016 number "
                            f"questions A1, B2 ... per option), not read yet")
        segs = ms_segments(doc, *files[ms_id], warnings) if ms_id in files else {}
        if ms_id not in files:
            warnings.append(f"{qp_id}: no markscheme in the PDF")
        print(f"  {qp_id}: {len(regions)} questions, markscheme rows for questions {sorted(segs)}")
        for q in sorted(regions):
            ref = f"{qp_id} Q{q}"
            if not split_allows(bank, meta["component"], options.get(q)):
                continue                          # Paper 3: a no-option question belongs to 1B, an Option question to Paper 2
            if (qp_id, q) in have:
                skipped += 1
                continue
            sn += 1
            qimgs, total = [], 0
            for k, (pno, y0, y1) in enumerate(regions[q], 1):
                rect = content_rect(doc[pno], y0, y1)
                if rect is None:
                    continue                      # only white space between this question and the next
                total += region_marks(doc[pno], y0, y1)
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
                warnings.append(f"{ref}: no markscheme rows found")
            else:
                status = "ok"
                if mark_sum != total:
                    warnings.append(f"{ref}: markscheme marks add up to {mark_sum}, paper's [n] marks add up to {total} - check")
            added.append({
                "id": f'{bank.get("id_prefix", "p2-")}{sn}',
                "pages": qimgs, "ms": mimgs, "ms_status": status, "total": total,
                "chapter": None, "section": None,
                "levels": [meta["level"]], "answer": None,
                "option": ({"letter": options[q][0], "name": options[q][1]} if options.get(q) else None),
                "refs": [{"sn": sn, "q": q, "paper": qp_id, "session": meta["session"], "year": meta["year"],
                          "component": meta["component"], "level": meta["level"], "tz": meta["tz"]}],
            })
        if ms_id in files:
            check_cover(doc, *files[ms_id], meta, warnings, ms_id)
            check_level(doc, *files[ms_id], meta, warnings, ms_id)
            stated = stated_total(doc, *files[ms_id])
            by_q = {q: sum(m for _, _, m in s) for q, s in segs.items()}
            common = sum(m for q, m in by_q.items() if not options.get(q))       # no option: everyone answers it
            totals = {opt[0]: common + sum(m for q, m in by_q.items() if options.get(q) and options[q][0] == opt[0])
                      for opt in set(o for o in options.values() if o)} or {"": common}
            if stated is not None and segs:
                for letter, got in sorted(totals.items()):
                    if got != stated:
                        what = f"Section A plus Option {letter}" if letter else "its rows"
                        warnings.append(f"{ms_id}: the markscheme says the paper is out of {stated} marks but {what} add "
                                        f"up to {got} - a question or row may be missing")
        extra = sorted(set(segs) - set(regions))
        if extra:
            warnings.append(f"{ms_id}: markscheme has rows for questions {extra} that were not found in the paper")

    print(f"\nAdded {len(added)} questions, skipped {skipped} already in the bank, {len(warnings)} warnings")
    for w in warnings:
        print("  !", w)
    if args.dry_run or not added:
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
