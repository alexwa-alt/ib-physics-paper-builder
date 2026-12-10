"""scripts/ingest_ib_mcq.py (Paper 1A) on synthetic pages: no IBO material is stored in this repository.

The pages imitate the real layout: a bold "N." at x=43 starts a question, options "A." to "D." sit at x=71, and the
markscheme's answer key lists "N." then a letter (or a dash for numbers the paper does not use)."""
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import ingest_ib as I  # noqa: E402
import ingest_ib_mcq as M  # noqa: E402


def divider(doc, fid):
    doc.new_page(width=595, height=842).insert_text((60, 100), "SOURCE FILE\n" + fid, fontsize=14)


def paper(doc, layout):
    """layout: one list per page of (question number or None) blocks; a block with None carries the question above on."""
    doc.new_page(width=595, height=842).insert_text((60, 100), "Instructions to candidates", fontsize=12)
    for blocks in layout:
        page = doc.new_page(width=595, height=842)
        page.insert_text((285, 50), "- 2 -", fontsize=11)
        y = 80
        for q in blocks:
            if q:
                page.insert_text((43, y), f"{q}.", fontname="hebo", fontsize=11)
                page.insert_text((71, y), f"Which statement about item {q} is correct?", fontsize=11)
                y += 30
            for letter in "ABCD":
                page.insert_text((71, y), f"{letter}.", fontsize=11)
                page.insert_text((99, y), "an option", fontsize=11)
                y += 25
            y += 30


def key_page(doc, answers, rows=60):
    """answers: {question number: letter}; every other number up to rows is a dash."""
    doc.new_page(width=595, height=842).insert_text((60, 100), "Markscheme", fontsize=14)
    page = doc.new_page(width=595, height=842)
    page.insert_text((285, 50), "- 3 -", fontsize=11)
    for n in range(1, rows + 1):
        col, row = divmod(n - 1, 15)
        x, y = 60 + col * 120, 100 + row * 20
        page.insert_text((x, y), f"{n}.", fontsize=10)
        page.insert_text((x + 40, y), answers.get(n, "–"), fontsize=10)


def build(answers=None):
    doc = pymupdf.open()
    divider(doc, "ibphys_sl_2025may_qp_p1atz1")
    paper(doc, [[1, 2, 3], [None, 4]])            # Q3 runs over the page break; its options are on page 2
    divider(doc, "ibphys_sl_2025may_ms_p1atz1")
    key_page(doc, answers if answers is not None else {1: "B", 2: "D", 3: "A", 4: "C"})
    return doc


def test_answer_key_ignores_dashes():
    doc = build()
    files = I.find_files(doc)
    assert M.answer_key(doc, *files["ibphys_sl_2025may_ms_p1atz1"]) == {1: "B", 2: "D", 3: "A", 4: "C"}


def test_questions_are_found_and_split_across_pages():
    doc = build()
    files = I.find_files(doc)
    warn = []
    regions = I.split_questions(doc, *files["ibphys_sl_2025may_qp_p1atz1"], warn, "x")
    assert sorted(regions) == [1, 2, 3, 4] and not warn
    assert len(regions[3]) == 2          # Q3 starts on the first page and continues on the second
    img = M.question_image(doc, regions[3], 100)
    one = M.question_image(doc, regions[1], 100)
    assert img.height > one.height       # the two parts are stacked into a single image


def test_a_banked_question_gets_a_late_answer():
    q = {"id": "q1", "answer": None, "refs": [{"paper": "p", "q": 1}]}
    assert M.fill_answer(q, "p", 1, "B") and q["answer"] == "B" and q["refs"][0]["answer"] == "B"
    assert not M.fill_answer(q, "p", 1, "C") and q["answer"] == "B"      # never overwrites
    assert not M.fill_answer({"answer": None, "refs": []}, "p", 1, None)


def test_old_paper_1_is_a_different_bank_from_paper_1a():
    from ingest_ib import wanted_paper
    old, new = {"paper": "1"}, {"paper": "1A"}
    assert wanted_paper(old, "ibphys_sl_2024may_qp_p1tz1") and not wanted_paper(new, "ibphys_sl_2024may_qp_p1tz1")
    assert wanted_paper(new, "ibphys_sl_2025may_qp_p1atz1") and not wanted_paper(old, "ibphys_sl_2025may_qp_p1atz1")
