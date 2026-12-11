"""scripts/merge_banks.py: folding the old banks into 1A, 1B and 2 on a small made-up site."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import merge_banks  # noqa: E402
from common import split_allows  # noqa: E402


def mcq(bank, sn, prefix):
    return {"id": f"{prefix}{sn}", "image": f"images/{bank}/{sn}.png", "refs": [{"sn": sn, "q": sn, "paper": "x", "year": 2018}]}


def structured(bank, sn, option=None, prefix=None):
    return {"id": f"{prefix or bank + '-'}{sn}", "option": option, "total": 5,
            "pages": [{"image": f"images/{bank}/{sn}_1.png"}], "ms": [{"image": f"images/{bank}/{sn}_ms1.png"}],
            "refs": [{"sn": sn, "q": sn, "paper": "x", "year": 2018}]}


def write(site, bank, questions):
    d = site / "data" / bank
    d.mkdir(parents=True)
    (d / "questions.json").write_text(json.dumps({"kind": "x", "questions": questions, "sections": [], "chapters": []}))
    for q in questions:
        for img in ([q["image"]] if q.get("image") else []) + [i["image"] for i in (q.get("pages") or []) + (q.get("ms") or [])]:
            (site / img).parent.mkdir(parents=True, exist_ok=True)
            (site / img).write_text(f"{bank}:{q['id']}:{img}")


def build(tmp_path):
    site, raw = tmp_path / "site", tmp_path / "raw"
    raw.mkdir()
    write(site, "p1a", [mcq("p1a", 76, "q"), mcq("p1a", 77, "q")])
    write(site, "p1", [mcq("p1", 1, "p1-"), mcq("p1", 2, "p1-")])
    write(site, "p1b", [structured("p1b", 8)])
    write(site, "p2", [structured("p2", 1), structured("p2", 2)])
    write(site, "p3", [structured("p3", 1), structured("p3", 2, {"letter": "A", "name": "Relativity"}),
                       structured("p3", 3, {"letter": "C", "name": "Imaging"})])
    (raw / "physics-p1.jsonl").write_text(json.dumps({"id": "p1-2", "tags": {}}) + "\n")
    (raw / "physics-p3.rejected.jsonl").write_text(json.dumps({"id": "p3-3", "answer": {"id": "p3-3"}}) + "\n")
    return site, raw


def test_merge_moves_renames_and_maps(tmp_path):
    site, raw = build(tmp_path)
    merge_banks.apply(site, raw)
    load = lambda b: json.loads((site / "data" / b / "questions.json").read_text())["questions"]
    assert [q["id"] for q in load("p1a")] == ["p1a-76", "p1a-77", "p1a-78", "p1a-79"]     # own ids renamed, legacy continue after
    assert [q["id"] for q in load("p1b")] == ["p1b-8", "p1b-9"]                             # Paper 3 question with no option
    assert [q["id"] for q in load("p2")] == ["p2-1", "p2-2", "p2-3", "p2-4"]                # the two Option questions
    legacy = load("p1a")[2]
    assert legacy["image"] == "images/p1a/78.png" and legacy["refs"][0]["sn"] == 78
    assert (site / "images/p1a/78.png").read_text() == "p1:p1-1:images/p1/1.png"           # the picture moved with it
    opt = load("p2")[3]
    assert opt["pages"][0]["image"] == "images/p2/4_1.png" and opt["ms"][0]["image"] == "images/p2/4_ms1.png"
    assert (site / "images/p2/4_ms1.png").read_text() == "p3:p3-3:images/p3/3_ms1.png"
    assert not (site / "data/p1").exists() and not (site / "images/p3").exists()
    ids = json.loads((site / "data/id_map.json").read_text())
    assert ids["p1"] == {"p1-1": "p1a-78", "p1-2": "p1a-79"} and ids["p1a"]["q76"] == "p1a-76"
    assert ids["p3"] == {"p3-1": "p1b-9", "p3-2": "p2-3", "p3-3": "p2-4"}
    assert json.loads((raw / "physics-p1a.jsonl").read_text())["id"] == "p1a-79"           # raw tags follow the question
    assert json.loads((raw / "physics-p2.rejected.jsonl").read_text())["answer"]["id"] == "p2-4"
    assert not (raw / "physics-p1.jsonl").exists()


def test_dry_run_changes_nothing(tmp_path):
    site, raw = build(tmp_path)
    merge_banks.apply(site, raw, dry_run=True)
    assert (site / "data/p3").exists() and not (site / "data/id_map.json").exists()


def test_split_allows():
    option, none = {"letter": "B"}, None
    split = {"paper_split": {"3": "option"}}
    assert split_allows(split, "3", option) and not split_allows(split, "3", none)
    assert split_allows({"paper_split": {"3": "no_option"}}, "3", none)
    assert split_allows(split, "2", none)                      # a paper with no rule: everything
    assert split_allows({}, "3", option)


def test_option_letter_comes_from_the_paper_heading():
    import derive_tags
    q = {"id": "p2-9", "option": {"letter": "C", "name": "Imaging"}, "refs": [{"year": 2018}], "total": 6}
    raw = {"tags": {"summary": "s", "text": "t", "concepts": [], "keywords": [], "difficulty": 2, "parts": [], "links": {},
                    "option": None}}
    check = {"kind": "structured", "focus": "theory", "valid_codes": None, "skills_allowed": set()}
    rec = derive_tags.derive_one(q, raw, check, derive_tags.load_mapping())
    assert rec["option"] == "C"
    q2 = dict(q, option=None)
    assert "option" not in derive_tags.derive_one(q2, {"tags": dict(raw["tags"], option="A")}, check, derive_tags.load_mapping())
