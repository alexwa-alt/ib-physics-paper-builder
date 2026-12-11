import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from audit_mapping import verdict, ib_code


def test_verdicts():
    assert verdict(["A.1.2"], ["A.1.2"], "full") == "exact"
    assert verdict(["A.1.2"], ["A.1.5"], "full") == "same_topic"
    assert verdict(["A.1.2"], ["A.3.1"], "full") == "same_theme"
    assert verdict(["A.1.2"], ["B.1.1"], "full") == "wrong_theme"
    assert verdict([], [], "none") == "agree_none"
    assert verdict(["A.1.2"], [], "none") == "forced_link"
    assert verdict([], ["C.1.1"], "full") == "missed_link"


def test_ib_code():
    assert ib_code("1.2.3") == "A.2.3" and ib_code("5.1.2h") == "E.1.2"
