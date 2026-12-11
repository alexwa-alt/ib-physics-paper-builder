import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import merge_duplicates as md

TEXT = "Which statement about the reactivity of metals is correct? A one B two C three D four"


def q(n, paper, level, answer="A", section="9.1", sn=None):
    return {"id": f"q{n}", "image": f"images/{n}.png", "section": section, "levels": [level], "answer": answer,
            "refs": [{"sn": sn or n, "q": 5, "paper": paper, "level": level, "answer": answer}]}


def tags(*ids, text=TEXT):
    return {i: {"text": text} for i in ids}


def test_core_and_extended_copy_are_grouped():
    qs = [q(1, "p21", "hl"), q(2, "p11", "sl"), q(3, "p21", "hl", answer="B")]
    assert md.find_groups(qs, tags("q1", "q2", "q3"), lambda a, b: True) == [["q1", "q2"]]


def test_different_text_section_or_picture_is_not_merged():
    qs = [q(1, "a", "sl"), q(2, "b", "sl", section="9.2"), q(3, "c", "sl"), q(4, "d", "sl")]
    t = tags("q1", "q2", "q3", "q4")
    t["q4"]["text"] = TEXT.replace("one", "uno")
    assert md.find_groups(qs, t, lambda a, b: a["id"] == "q1" and b["id"] == "q3") == [["q1", "q3"]]
    assert md.find_groups(qs, t, lambda a, b: False) == []


def test_short_or_unanswered_text_is_left_alone():
    qs = [q(1, "a", "sl"), q(2, "b", "sl")]
    assert md.find_groups(qs, tags("q1", "q2", text="Short"), lambda a, b: True) == []
    qs[0]["answer"] = qs[1]["answer"] = None
    assert md.find_groups(qs, tags("q1", "q2"), lambda a, b: True) == []


def test_merge_keeps_lowest_id_and_every_paper():
    qs = [q(1, "p21", "hl", sn=10), q(2, "p11", "sl", sn=3), q(3, "p23", "hl", sn=11)]
    t, p = tags("q1", "q2", "q3"), {"q1": {}, "q2": {}, "q3": {}}
    kept, removed = md.merge(qs, t, p, [["q1", "q2", "q3"]])
    assert removed == {"q2", "q3"} and [x["id"] for x in kept] == ["q1"]
    assert kept[0]["levels"] == ["sl", "hl"]
    assert [r["paper"] for r in kept[0]["refs"]] == ["p11", "p21", "p23"]      # sorted by sn
    assert set(t) == {"q1"} and set(p) == {"q1"}


def test_merge_does_not_repeat_a_paper_reference():
    a, b = q(1, "p21", "hl"), q(2, "p21", "hl")
    kept, _ = md.merge([a, b], tags("q1", "q2"), {}, [["q1", "q2"]])
    assert len(kept[0]["refs"]) == 1


def _page(path, scale=1.0, number=False, diagram=None):
    """A fake question image: three text lines (and optionally a diagram) drawn at a given scale."""
    from PIL import Image, ImageDraw
    w, h = round(600 * scale), round(240 * scale)
    img = Image.new("L", (w, h), 255)
    d = ImageDraw.Draw(img)
    x0 = round(80 * scale) if number else 0
    if number:
        d.rectangle([4, 4, 4 + round(10 * scale), 4 + round(14 * scale)], fill=0)
    for i in range(3):
        d.rectangle([x0, round((6 + i * 30) * scale), x0 + round(400 * scale), round((20 + i * 30) * scale)], fill=0)
    if diagram == "circle":
        d.ellipse([x0, round(100 * scale), x0 + round(120 * scale), round(220 * scale)], fill=0)
    elif diagram == "square":
        d.rectangle([x0, round(100 * scale), x0 + round(120 * scale), round(220 * scale)], fill=0)
    img.save(path)
    return path


def test_scaled_check_ignores_size_and_question_number(tmp_path):
    a = _page(tmp_path / "a.png")
    b = _page(tmp_path / "b.png", scale=1.25, number=True)
    assert md.same_picture_scaled(a, b)


def test_scaled_check_accepts_matching_diagram_and_rejects_different_one(tmp_path):
    a = _page(tmp_path / "a.png", diagram="circle")
    assert md.same_picture_scaled(a, _page(tmp_path / "b.png", scale=1.25, number=True, diagram="circle"))
    assert not md.same_picture_scaled(a, _page(tmp_path / "c.png", scale=1.25, number=True, diagram="square"))
    assert not md.same_picture_scaled(a, _page(tmp_path / "d.png"))        # one has a diagram, the other none


def test_image_only_grouping_needs_same_answer_and_identical_picture():
    import numpy as np
    page_a = np.zeros((60, 80), dtype=bool); page_a[10:20, 10:70] = True
    page_b = np.zeros((60, 80), dtype=bool); page_b[30:50, 10:30] = True
    ink = {"p1-1": page_a, "p1-2": page_a.copy(), "p1-3": page_a.copy(), "p1-4": page_b}
    qs = [{"id": "p1-1", "answer": "B"}, {"id": "p1-2", "answer": "B"}, {"id": "p1-3", "answer": "C"},
          {"id": "p1-4", "answer": "B"}, {"id": "p1-5", "answer": None}]
    ink["p1-5"] = page_a.copy()
    groups = md.find_groups_by_image(qs, lambda q: ink[q["id"]], lambda a, b: True)
    assert groups == [["p1-1", "p1-2"]]                     # not p1-3 (other answer), p1-4 (other shape), p1-5 (no answer)
    # the strict pixel check has the last word
    assert md.find_groups_by_image(qs, lambda q: ink[q["id"]], lambda a, b: False) == []


def test_ids_with_a_prefix_sort_in_the_order_they_were_made():
    assert md._id_number({"id": "p1-12"}) == 12 and md._id_number({"id": "q7"}) == 7
    qs = [{"id": "p1-10"}, {"id": "p1-9"}]
    assert [q["id"] for q in sorted(qs, key=md._id_number)] == ["p1-9", "p1-10"]


# ---------------------------------------------------------------- structured banks (1B, 2)
def _sq(i, total=5, pages=2, option=None, ms=True):
    return {"id": f"p2-{i}", "total": total, "option": option, "levels": ["sl"], "ms_status": "ok" if ms else "missing",
            "pages": [{"image": f"p{i}_{k}.png"} for k in range(pages)], "ms": [{"image": f"m{i}.png"}] if ms else [],
            "refs": [{"sn": i, "q": i, "paper": f"paper{i}", "year": 2018}]}


def test_structured_groups_need_same_marks_pages_option_and_every_page_identical():
    import numpy as np
    import merge_duplicates as md
    qs = [_sq(1), _sq(2), _sq(3, total=6), _sq(4, pages=3), _sq(5, option={"letter": "A"}), _sq(6)]
    ink = {q["id"]: [np.zeros((40, 40), bool) for _ in q["pages"]] for q in qs}
    for q in qs:
        for a in ink[q["id"]]:
            a[5:10, 5:30] = True
    differs = {"p2-6": 1}                                   # question 6 differs from question 1 on its second page
    ident = lambda a, b, i: not (differs.get(a["id"]) == i or differs.get(b["id"]) == i)
    groups = md.find_groups_structured(qs, lambda q: ink[q["id"]], ident)
    assert groups == [["p2-1", "p2-2"]]


def test_structured_merge_hands_over_a_missing_mark_scheme():
    import merge_duplicates as md
    a, b = _sq(1, ms=False), _sq(2)
    b["levels"] = ["hl"]
    kept, removed = md.merge([a, b], {"p2-1": {}, "p2-2": {}}, {}, [["p2-1", "p2-2"]])
    assert removed == {"p2-2"} and kept[0]["ms"] == [{"image": "m2.png"}] and kept[0]["ms_status"] == "ok"
    assert b["ms"] == []                                    # not left on the repeat, so its file is not deleted
    assert kept[0]["levels"] == ["sl", "hl"] and len(kept[0]["refs"]) == 2


def test_id_map_follows_a_merge(tmp_path):
    import json
    import merge_duplicates as md
    path = tmp_path / "id_map.json"
    path.write_text(json.dumps({"p1": {"p1-1": "p1a-5", "p1-2": "p1a-6"}, "p1a": {"q4": "p1a-4"}}))
    md.update_id_map(path, "p1a", [["p1a-4", "p1a-5"]])
    m = json.loads(path.read_text())
    assert m["p1"]["p1-1"] == "p1a-4" and m["p1"]["p1-2"] == "p1a-6"       # repointed at the kept question
    assert m["p1a"] == {"q4": "p1a-4", "p1a-5": "p1a-4"}                   # the removed id gets an entry
