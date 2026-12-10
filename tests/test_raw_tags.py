"""The raw tagging layer and the derivation of site tags from it (no AI, no network)."""
import json

import pytest

import derive_tags as d
import raw_tags as r

MAPPING = {"eras": [{"id": "current", "first_year": 2025, "last_year": 2100},
                    {"id": "guide2016", "first_year": 2016, "last_year": 2024}],
           "retired_concepts": ["ray_tracing_lens"], "concept_map": {"free_fall": ["A.1.2"]},
           "currency": {"current_min": 0.9, "partly_min": 0.4, "min_confidence": 0.5}}


def good(**kw):
    base = {"summary": "A ball is dropped from a tower; find the speed at the ground.",
            "concepts": ["Free fall", "kinematic equations"], "difficulty": 2, "mcq_type": "calculation",
            "current": [{"code": "a.1.2", "coverage": "full", "confidence": 0.9}],
            "old": [{"code": "2.1"}]}
    base.update(kw)
    return base


def part(label, marks, current, concepts=("free_fall",), ct="calculate", skills=()):
    return {"label": label, "marks": marks, "command_term": ct, "skills": list(skills),
            "concepts": list(concepts), "current": current, "old": [], "needs_data_booklet": False}


def link(code, cov="full", conf=0.9):
    return {"code": code, "coverage": cov, "confidence": conf, "note": ""}


def test_validate_cleans_and_normalises():
    rec, why = r.validate_raw(good(), "mcq")
    assert why is None
    assert rec["concepts"] == ["free_fall", "kinematic_equations"]
    assert rec["current"][0]["code"] == "A.1.2"


@pytest.mark.parametrize("change,kind", [
    ({"difficulty": 5}, "mcq"), ({"summary": "short"}, "mcq"), ({"mcq_type": "weird"}, "mcq"),
    ({"current": [{"code": "Z.9"}]}, "mcq"), ({"concepts": ["!!"]}, "mcq"), ({}, "structured")])
def test_validate_rejects(change, kind):
    rec, why = r.validate_raw(good(**change), kind)
    assert rec is None and why


def test_unknown_command_term_becomes_other_and_bad_maths_dropped():
    rec, _ = r.validate_raw(good(maths=["algebra", "magic"], parts=[part("a", 2, [], ct="Weigh")]), "structured")
    assert rec["parts"][0]["command_term"] == "other" and rec["maths"] == ["algebra"]


def test_storage_round_trip_newest_wins(tmp_path):
    p = tmp_path / "x.jsonl"
    r.append_raw("b", "q1", {"a": 1}, model="m", path=p)
    r.append_raw("b", "q1", {"a": 2}, model="m", raw_answer={"orig": True}, path=p)
    got = r.load_raw("b", p)
    assert got["q1"]["tags"] == {"a": 2} and got["q1"]["raw_answer"] == {"orig": True}
    assert got["q1"]["prompt_version"] == r.PROMPT_VERSION


def test_codes_and_eras():
    assert d.to_site_code("A.2.3") == "1.2.3" and d.section_of("E.5.1") == "5.5"
    assert d.era_of(2025, MAPPING) == "current" and d.era_of(2019, MAPPING) == "guide2016"
    assert d.era_of(1999, MAPPING) is None
    assert d.question_year({"refs": [{"year": 2018}, {"year": 2021}]}) == 2021


def test_currency_by_marks():
    tags = {"concepts": ["free_fall"], "current": [], "parts": [
        part("a", 6, [link("A.1.2")]), part("b", 2, [link("A.1.2", "none")])]}
    label, share, why = d.currency(tags, MAPPING)      # 6 of 8 marks covered = 0.75
    assert (label, share) == ("partly", 0.75) and "b" in why
    legacy = {"concepts": ["x_thing"], "current": [], "parts": [part("a", 4, [])]}
    assert d.currency(legacy, MAPPING)[0] == "legacy"


def test_retired_concept_overrides_a_link():
    tags = {"concepts": ["ray_tracing_lens"], "current": [link("C.2.1")], "parts": []}
    assert d.currency(tags, MAPPING)[0] == "legacy"


def test_low_confidence_links_ignored():
    tags = {"concepts": ["free_fall"], "current": [link("A.1.2", conf=0.2)], "parts": []}
    assert d.currency(tags, MAPPING)[0] == "legacy"


def test_cross_check_flags_disagreement():
    tags = {"concepts": ["free_fall"], "current": [link("C.2.1")]}
    assert d.cross_check(tags, MAPPING) == ["concept table and AI disagree on the topic"]
    assert d.cross_check({"concepts": ["free_fall"], "current": [link("A.1.4")]}, MAPPING) == []


def test_derive_mcq_record():
    raw = {"model": "m", "tags": r.validate_raw(good(), "mcq")[0]}
    q = {"id": "p1-1", "refs": [{"year": 2018}]}
    rec = d.derive_one(q, raw, {"kind": "mcq", "valid_codes": {"1.1", "1.2"}}, MAPPING, "now")
    assert rec["status"] == "done" and rec["type"] == "calculation" and rec["era"] == "guide2016"
    assert rec["subpoints"] == ["1.1"]            # objective-level code absent from the syllabus file -> the topic
    assert rec["currency"] == "current" and rec["old_topics"] == ["2.1"] and rec["section_ok"] is True


def test_derive_theory_types_and_marks():
    parts = [part("a", 2, [link("B.2.1")], ct="state"), part("b", 3, [link("B.2.1")], ct="explain")]
    raw = {"model": "m", "tags": r.validate_raw(good(parts=parts, mcq_type=None), "structured")[0]}
    q = {"id": "p2-1", "total": 5, "refs": [{"year": 2025}]}
    rec = d.derive_one(q, raw, {"kind": "structured", "focus": "theory",
                                "skills_allowed": {"recall", "explanation"}, "valid_codes": None}, MAPPING)
    assert rec["types"] == ["recall", "explanation"] and rec["marks"] == 5 and rec["era"] == "current"


def test_unreadable_is_skipped():
    raw = {"model": "m", "tags": dict(r.validate_raw(good(), "mcq")[0], unreadable=True)}
    assert d.derive_one({"id": "q", "refs": []}, raw, {"kind": "mcq"}, MAPPING) is None


def test_real_mapping_file_loads():
    m = d.load_mapping()
    assert d.era_of(2020, m) == "guide2016" and d.era_of(2001, m) == "guide1999"
