"""find_files must not mistake an exam page headed 'SECTION A' for a divider between files (pre-2016 papers have them)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import pymupdf
from ingest_ib import find_files


def _doc(pages):
    d = pymupdf.open()
    for t in pages:
        d.new_page().insert_text((72, 72), t)
    return d


def test_section_a_page_is_not_a_divider():
    d = _doc(["SOURCE FILE\nibphys_sl_2003may_qp_p2\nPhysics_paper_2_SL.pdf", "PHYSICS\nPAPER 2", "SECTION A\nCandidates must answer all questions", "A1. text"])
    assert find_files(d) == {"ibphys_sl_2003may_qp_p2": (1, 3)}


def test_real_divider_still_ends_a_file():
    d = _doc(["SOURCE FILE\nibphys_sl_2003may_qp_p2\nx.pdf", "A1. text", "SECTION\nStandard Level (SL)\nPaper 2 - Structured questions", "SOURCE FILE\nibphys_sl_2003may_ms_p2\ny.pdf", "MARKSCHEME"])
    f = find_files(d)
    assert f["ibphys_sl_2003may_qp_p2"] == (1, 1)
