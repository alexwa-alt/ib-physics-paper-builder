import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import remove_papers as R  # noqa: E402


def q(i, *papers, images=("a.png",)):
    return {"id": f"q{i}", "image": images[0], "pages": [{"image": x} for x in images[1:]],
            "refs": [{"paper": p, "q": i, "sn": i} for p in papers]}


def test_removes_only_questions_from_the_named_papers():
    qs = [q(1, "ibphys_sl_2022nov_qp_p1atz1"), q(2, "ibphys_sl_2025may_qp_p1atz1"), q(3, "ibphys_sl_2022nov_qp_p1atz2")]
    tags, pl = {"q1": {}, "q2": {}, "q3": {}}, {"q1": {}, "q3": {}}
    kept, removed, trimmed, images = R.remove(qs, tags, pl, ["ibphys_sl_2022nov_"])
    assert removed == ["q1", "q3"] and [x["id"] for x in kept] == ["q2"] and trimmed == 0
    assert tags == {"q2": {}} and pl == {}
    assert images == ["a.png", "a.png"]


def test_merged_question_keeps_its_other_papers_and_images():
    qs = [q(1, "ibphys_sl_2022nov_qp_p1atz1", "ibphys_hl_2025may_qp_p1atz1")]
    kept, removed, trimmed, images = R.remove(qs, {}, {}, ["ibphys_sl_2022nov_"])
    assert removed == [] and trimmed == 1 and images == []
    assert [r["paper"] for r in kept[0]["refs"]] == ["ibphys_hl_2025may_qp_p1atz1"]


def test_every_image_of_a_question_is_collected():
    qs = [{"id": "p3-1", "pages": [{"image": "1.png"}, {"image": "2.png"}], "ms": [{"image": "1_ms1.png"}],
           "refs": [{"paper": "ibphys_sl_2023nov_qp_p3", "q": 1, "sn": 1}]}]
    _, removed, _, images = R.remove(qs, {}, {}, ["ibphys_sl_2023nov_qp_p3"])
    assert removed == ["p3-1"] and sorted(images) == ["1.png", "1_ms1.png", "2.png"]
