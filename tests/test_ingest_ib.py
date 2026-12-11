"""scripts/ingest_ib.py on synthetic pages (no IBO material is stored in this repository).

The pages imitate the real layout: a bold "N." at x=43 starts a question, "[n]" marks sit at the right, and the
markscheme is a landscape table (Question | Answers | Notes | Total) drawn with long horizontal lines. 2025 papers
print the question number only in a question's first row; 2024 papers repeat it on every row. Both are covered."""
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import ingest_ib as I  # noqa: E402


def divider(doc, fid):
    page = doc.new_page(width=595, height=842)
    page.insert_text((60, 100), "SOURCE FILE\n" + fid, fontsize=14)


def question_paper(doc, layout):
    """layout: one list per page of (question number or None, [marks]) blocks, top to bottom."""
    doc.new_page(width=595, height=842).insert_text((60, 100), "Instructions to candidates", fontsize=12)  # cover
    for blocks in layout:
        page = doc.new_page(width=595, height=842)
        page.insert_text((300, 50), "- 2 -", fontsize=10)
        y = 90
        for q, marks in blocks:
            if q:
                page.insert_text((43, y), f"{q}.", fontname="hebo", fontsize=11)
            for m in marks:
                page.insert_text((99, y + 14), "Calculate something.", fontsize=11)
                page.insert_text((520, y + 14), f"[{m}]", fontsize=11)
                y += 60
            y += 40
    doc.new_page(width=595, height=842).insert_text((216, 394), "Please do not write on this page.", fontsize=11)


def markscheme(doc, pages, repeat_number):
    """pages: one list per page of (question number, sub-part label, total); a page that follows another with the
    same question number carries it on, with no heading row."""
    doc.new_page(width=842, height=595).insert_text((60, 100), "Markscheme", fontsize=14)  # cover
    for i, rows in enumerate(pages):
        page = doc.new_page(width=842, height=595)
        page.insert_text((409, 46), f"- {i + 4} -", fontsize=10)
        top = 85
        if i == 0:
            for x, t in ((66, "Question"), (314, "Answers"), (630, "Notes"), (763, "Total")):
                page.insert_text((x, top + 12), t, fontsize=10)
            page.draw_line((47, top), (804, top))
            top += 16
            page.draw_line((47, top), (804, top))
        else:
            page.draw_line((47, top), (804, top))
        y = top
        for n, (q, label, total) in enumerate(rows):
            if q is not None and (repeat_number or n == 0 or rows[n - 1][0] != q):
                page.insert_text((51, y + 20), f"{q}.", fontsize=10)
            page.insert_text((80, y + 20), label, fontsize=10)
            page.insert_text((773, y + 40), str(total), fontsize=10)
            y += 80
            page.draw_line((47, y), (804, y))


def build(repeat_number):
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2025may_qp_p2tz1")
    # Q1 and Q2 on one page (Q2 starts part-way down), Q3 over two pages
    question_paper(doc, [[(1, [2, 1]), (2, [3])], [(3, [2])], [(None, [2, 2])]])
    divider(doc, "ibphys_sl_2025may_ms_p2tz1")
    markscheme(doc, [[(1, "a", 2), (1, "b", 1), (2, "a", 3), (3, "a", 2)], [(3, "b", 2), (3, "c", 2)]], repeat_number)
    return doc


def test_parse_id():
    assert I.parse_id("ibphys_hl_2019nov_ms_p1atz3") == {
        "level": "hl", "year": 2019, "session": "nov", "kind": "ms", "component": "1A", "tz": "tz3"}
    assert I.parse_id("ibphys_sl_2008may_qp_p2")["tz"] == ""
    assert I.parse_id("0625_s25_qp_61") is None


def test_find_files_ignores_section_pages():
    doc = pymupdf.open()
    doc.new_page().insert_text((60, 100), "SECTION\nStandard Level (SL)", fontsize=14)
    divider(doc, "ibphys_sl_2025may_qp_p2tz1")
    doc.new_page().insert_text((60, 100), "body", fontsize=11)
    doc.new_page().insert_text((60, 100), "SECTION\nStandard Level (SL)\nPaper 3", fontsize=14)
    divider(doc, "ibphys_sl_2025may_ms_p2tz1")
    doc.new_page().insert_text((60, 100), "body", fontsize=11)
    files = I.find_files(doc)
    assert files == {"ibphys_sl_2025may_qp_p2tz1": (2, 2), "ibphys_sl_2025may_ms_p2tz1": (5, 5)}


def test_split_questions_handles_part_page_starts_continuations_and_blank_pages():
    doc = build(False)
    files = I.find_files(doc)
    warnings = []
    regions = I.split_questions(doc, *files["ibphys_sl_2025may_qp_p2tz1"], warnings, "x")
    assert warnings == []
    assert sorted(regions) == [1, 2, 3]
    real = {q: [r for r in v if I.content_rect(doc[r[0]], r[1], r[2])] for q, v in regions.items()}   # not blank strips
    assert len(real[1]) == 1 and len(real[2]) == 1         # Q1 and Q2 share a page, cut at Q2's number
    assert regions[1][0][2] <= regions[2][0][1] + 1
    assert len(real[3]) == 2                               # Q3 carries on to the next page
    page = doc[regions[1][0][0]]
    assert I.region_marks(page, *regions[1][0][1:]) == 3
    assert I.region_marks(page, *regions[2][0][1:]) == 3
    assert I.region_marks(doc[regions[3][1][0]], *regions[3][1][1:]) == 4


def test_markscheme_rows_assigned_to_questions_and_marks_add_up():
    for repeat in (False, True):                           # 2025 style and 2024 style numbering
        doc = build(repeat)
        files = I.find_files(doc)
        warn = []
        segs = I.ms_segments(doc, *files["ibphys_sl_2025may_ms_p2tz1"], warn)
        assert warn == []
        assert {q: sum(m for _, _, m in v) for q, v in segs.items()} == {1: 3, 2: 3, 3: 6}
        assert len(segs[3]) == 2                           # Q3 continues on a second page with no heading row


def test_content_rect_ignores_header_and_blank_space():
    doc = build(False)
    page = doc[2]
    rect = I.content_rect(page, I.HEADER_Y, I.FOOTER_Y)
    assert rect.y0 >= I.HEADER_Y and rect.y1 <= I.FOOTER_Y
    assert I.content_rect(page, 700, 770) is None          # nothing down there


# ---------- Paper 1B: marks printed as "[2]", the stated maximum, and the cover-date check ----------

def test_bracketed_total_marks_are_read():
    """Paper 1B's markscheme prints each part's marks as [1] in the Total column (Paper 2 prints a bare 1)."""
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2025may_ms_p1btz1")
    markscheme(doc, [[(1, "a", 2), (1, "b", 1), (2, "a", 3)]], repeat_number=False)
    for page in doc:                      # turn "2" into "[2]" in the Total column
        for w in page.get_text("words"):
            if w[0] > 748 and w[4].isdigit():
                page.add_redact_annot(pymupdf.Rect(w[:4]), text=f"[{w[4]}]", fontsize=10)
        page.apply_redactions()
    files = I.find_files(doc)
    segs = I.ms_segments(doc, *files["ibphys_sl_2025may_ms_p1btz1"], [])
    assert {q: sum(m for _, _, m in s) for q, s in segs.items()} == {1: 3, 2: 3}


def test_stated_maximum_total_is_found():
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2025may_ms_p1btz1")
    doc.new_page(width=842, height=595).insert_text((60, 100), "Candidates are required to answer ALL questions. "
                                                                "Maximum total = [20 marks].", fontsize=10)
    assert I.stated_total(doc, *I.find_files(doc)["ibphys_sl_2025may_ms_p1btz1"]) == 20


def test_a_paper_filed_under_the_wrong_session_is_flagged():
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2022nov_qp_p1atz1")
    doc.new_page(width=595, height=842).insert_text((60, 100), "29 April 2025   Physics   Paper 1A", fontsize=10)
    meta = I.parse_id("ibphys_sl_2022nov_qp_p1atz1")
    warn = []
    I.check_cover(doc, *I.find_files(doc)["ibphys_sl_2022nov_qp_p1atz1"], meta, warn, "x")
    assert len(warn) == 1 and "April 2025" in warn[0] and "wrong Drive folder" in warn[0]
    ok = []
    I.check_cover(doc, *I.find_files(doc)["ibphys_sl_2022nov_qp_p1atz1"], dict(meta, year=2025, session="may"), ok, "x")
    assert ok == []


# ---------- Paper 3: Section/Option headings between questions, per-option mark totals, wrong-level files ----------

def paper3(doc):
    doc.new_page(width=595, height=842).insert_text((60, 100), "Instructions to candidates", fontsize=12)   # cover
    page = doc.new_page(width=595, height=842)                       # Section A: Q1 (6 marks)
    page.insert_text((266, 80), "Section A", fontsize=11)
    page.insert_text((43, 120), "1.", fontname="hebo", fontsize=11)
    page.insert_text((99, 134), "Calculate something.", fontsize=11)
    page.insert_text((520, 134), "[6]", fontsize=11)
    page = doc.new_page(width=595, height=842)                       # Section B starts part-way down page 2
    page.insert_text((43, 90), "2.", fontname="hebo", fontsize=11)
    page.insert_text((99, 104), "Last bit of the Section A question.", fontsize=11)
    page.insert_text((520, 104), "[2]", fontsize=11)
    page.insert_text((266, 200), "Section B", fontsize=11)
    page.insert_text((43, 220), "Answer all of the questions from one of the options.", fontsize=11)
    page.insert_text((43, 250), "Option A — Relativity", fontname="hebo", fontsize=11)
    page.insert_text((43, 280), "3.", fontname="hebo", fontsize=11)
    page.insert_text((99, 294), "Length contraction.", fontsize=11)
    page.insert_text((520, 294), "[4]", fontsize=11)
    page = doc.new_page(width=595, height=842)
    page.insert_text((43, 90), "Option B — Engineering physics", fontname="hebo", fontsize=11)
    page.insert_text((43, 120), "4.", fontname="hebo", fontsize=11)
    page.insert_text((99, 134), "Moment of inertia.", fontsize=11)
    page.insert_text((520, 134), "[4]", fontsize=11)


def test_section_and_option_headings_are_cut_off_and_options_recorded():
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2024may_qp_p3tz1")
    paper3(doc)
    warn, options = [], {}
    regions = I.split_questions(doc, *I.find_files(doc)["ibphys_sl_2024may_qp_p3tz1"], warn, "x", options)
    assert sorted(regions) == [1, 2, 3, 4] and not warn
    assert options == {1: None, 2: None, 3: ("A", "Relativity"), 4: ("B", "Engineering physics")}
    # question 2 stops above the "Section B" heading; question 3 starts at its own number, below the headings
    _, y0, y1 = regions[2][0]
    assert y1 < 200
    _, y0, y1 = regions[3][0]
    assert y0 > 256            # below the "Option A" heading (its text ends near y=253)


def test_stated_total_without_brackets_and_wrong_level_file():
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2023nov_ms_p3tz1")
    doc.new_page(width=842, height=595).insert_text((60, 100), "Subject Details: Physics HL Paper 3 Markscheme\n"
                                                                "Maximum total = 45 marks.", fontsize=10)
    first_last = I.find_files(doc)["ibphys_sl_2023nov_ms_p3tz1"]
    assert I.stated_total(doc, *first_last) == 45
    warn = []
    I.check_level(doc, *first_last, I.parse_id("ibphys_sl_2023nov_ms_p3tz1"), warn, "x")
    assert len(warn) == 1 and "HL" in warn[0] and "SL" in warn[0]
    ok = []
    I.check_level(doc, *first_last, dict(I.parse_id("ibphys_sl_2023nov_ms_p3tz1"), level="hl"), ok, "x")
    assert ok == []


def test_from_year_skips_older_papers():
    from scripts.ingest_ib import wanted_paper
    bank = {"paper": "2"}
    assert wanted_paper(bank, "ibphys_sl_2015may_qp_p2tz1")
    assert not wanted_paper(bank, "ibphys_sl_2015may_qp_p2tz1", from_year=2016)
    assert wanted_paper(bank, "ibphys_sl_2016may_qp_p2tz1", from_year=2016)
    assert not wanted_paper(bank, "ibphys_sl_2016may_qp_p1atz1", from_year=2016)   # wrong paper number still refused


def test_level_cover_beats_a_typo_in_the_heading():
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2025may_ms_p1btz2")
    doc.new_page(width=842, height=595).insert_text((60, 100), "Markscheme\nStandard level\nPaper 1B", fontsize=10)
    doc.new_page(width=842, height=595).insert_text((60, 100), "Subject Details: Physics HL Paper 1B Markscheme", fontsize=10)
    first_last = I.find_files(doc)["ibphys_sl_2025may_ms_p1btz2"]
    warn = []
    I.check_level(doc, *first_last, I.parse_id("ibphys_sl_2025may_ms_p1btz2"), warn, "x")
    assert warn == []
    I.check_level(doc, *first_last, dict(I.parse_id("ibphys_sl_2025may_ms_p1btz2"), level="hl"), warn, "x")
    assert len(warn) == 1          # a cover that says Standard level still flags an HL-filed file
