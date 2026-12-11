"""The raw tagging layer and the derivation of site tags from it (no AI, no network)."""
import json

import pytest

import derive_tags as d
import raw_tags as r

MAPPING = {"current_guide": "guide2025",
           "eras": [{"id": "guide2025", "first_year": 2025, "last_year": 2100},
                    {"id": "guide2016", "first_year": 2016, "last_year": 2024}],
           "retired_concepts": ["ray_tracing_lens"], "concept_map": {"free_fall": ["A.1.2"]},
           "currency": {"current_min": 0.9, "partly_min": 0.4, "min_confidence": 0.5}}


def good(**kw):
    base = {"summary": "A ball is dropped from a tower; find the speed at the ground.",
            "concepts": ["Free fall", "kinematic equations"], "difficulty": 2, "mcq_type": "calculation",
            "links": {"guide2025": [{"code": "a.1.2", "coverage": "full", "confidence": 0.9}],
                      "guide2016": [{"code": "2.1"}]}}
    base.update(kw)
    return base


def part(label, marks, current, concepts=("free_fall",), ct="calculate", skills=()):
    return {"label": label, "marks": marks, "command_term": ct, "skills": list(skills),
            "concepts": list(concepts), "links": {"guide2025": current}, "needs_data_booklet": False}


def link(code, cov="full", conf=0.9):
    return {"code": code, "coverage": cov, "confidence": conf, "note": ""}


def test_validate_cleans_and_normalises():
    rec, why = r.validate_raw(good(), "mcq")
    assert why is None
    assert rec["concepts"] == ["free_fall", "kinematic_equations"]
    assert rec["links"]["guide2025"][0]["code"] == "A.1.2"


@pytest.mark.parametrize("change,kind", [
    ({"difficulty": 5}, "mcq"), ({"summary": "short"}, "mcq"), ({"mcq_type": "weird"}, "mcq"),
({"concepts": ["!!"]}, "mcq")])
def test_validate_rejects(change, kind):
    rec, why = r.validate_raw(good(**change), kind)
    assert rec is None and why


def test_structured_slips_are_repaired():
    rec, why = r.validate_raw(good(), "structured")                       # no parts: one part (a) is added
    assert why is None and [p["label"] for p in rec["parts"]] == ["(a)"]
    rec, why = r.validate_raw(good(parts=[part("", 2, []), part("", 1, [])]), "structured")   # blank labels
    assert why is None and [p["label"] for p in rec["parts"]] == ["(a)", "(b)"]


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
    assert d.era_of(2025, MAPPING) == "guide2025" and d.era_of(2019, MAPPING) == "guide2016"
    assert d.era_of(1999, MAPPING) is None
    assert d.question_year({"refs": [{"year": 2018}, {"year": 2021}]}) == 2021


def test_currency_by_marks():
    tags = {"concepts": ["free_fall"], "links": {}, "parts": [
        part("a", 6, [link("A.1.2")]), part("b", 2, [link("A.1.2", "none")])]}
    label, share, why = d.currency(tags, MAPPING)      # 6 of 8 marks covered = 0.75
    assert (label, share) == ("partly", 0.75) and "b" in why
    legacy = {"concepts": ["x_thing"], "links": {}, "parts": [part("a", 4, [])]}
    assert d.currency(legacy, MAPPING)[0] == "legacy"


def test_retired_concept_overrides_a_link():
    tags = {"concepts": ["ray_tracing_lens"], "links": {"guide2025": [link("C.2.1")]}, "parts": []}
    assert d.currency(tags, MAPPING)[0] == "legacy"


def test_low_confidence_links_ignored():
    tags = {"concepts": ["free_fall"], "links": {"guide2025": [link("A.1.2", conf=0.2)]}, "parts": []}
    assert d.currency(tags, MAPPING)[0] == "legacy"


def test_cross_check_flags_disagreement():
    tags = {"concepts": ["free_fall"], "links": {"guide2025": [link("C.2.1")]}}
    assert d.cross_check(tags, MAPPING) == ["concept table and AI disagree on the topic"]
    assert d.cross_check({"concepts": ["free_fall"], "links": {"guide2025": [link("A.1.4")]}}, MAPPING) == []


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
    assert rec["types"] == ["recall", "explanation"] and rec["marks"] == 5 and rec["era"] == "guide2025"


def test_unreadable_is_skipped():
    raw = {"model": "m", "tags": dict(r.validate_raw(good(), "mcq")[0], unreadable=True)}
    assert d.derive_one({"id": "q", "refs": []}, raw, {"kind": "mcq"}, MAPPING) is None


def test_real_mapping_file_loads():
    m = d.load_mapping()
    assert d.era_of(2020, m) == "guide2016" and d.era_of(2001, m) == "guide1999" and m["current_guide"] == "guide2025"


def test_links_are_keyed_by_guide_and_unknown_guides_dropped():
    rec, why = r.validate_raw(good(links={"guide2025": [{"code": "B.2"}], "guide2016": [{"code": "d.4"}],
                                          "guide3000": [{"code": "x"}]}), "mcq")
    assert why is None and set(rec["links"]) == {"guide2025", "guide2016"}
    assert rec["links"]["guide2016"][0]["code"] == "D.4"
    rec, why = r.validate_raw(good(links={"guide2016": [{"code": "A.2.3"}, {"code": "7.1.5"}, {"code": "d.4.2"}],
                                          "guide2025": [{"code": "TOOL 3"}, {"code": "B.2"}]}), "mcq")
    assert why is None and [l["code"] for l in rec["links"]["guide2016"]] == ["A.2", "7.1", "D.4"]   # deep codes are cut to the topic; "TOOL 3" (below) is dropped
    assert [l["code"] for l in rec["links"]["guide2025"]] == ["B.2"]


def test_a_new_guide_only_changes_the_mapping():
    """Same raw tags, a different current guide: the rating follows the links stored for that guide."""
    raw = r.validate_raw(good(links={"guide2025": [{"code": "A.1.2"}], "guide2016": [{"code": "2.1"}]}), "mcq")[0]
    assert d.currency(raw, MAPPING)[0] == "current"
    assert d.currency(raw, dict(MAPPING, current_guide="guide2016"))[0] == "current"
    assert d.currency(raw, dict(MAPPING, current_guide="guide2009"))[0] == "legacy"      # nothing stored for it yet


def test_instructions_name_the_guides():
    text = r.instructions({"guide2025": "current guide", "guide2016": "guide for 2016-2024"})
    assert '"guide2025": current guide' in text and '"guide2016"' in text


def test_sloppy_shapes_are_tolerated():
    rec, why = r.validate_raw(good(formulas="v = u + at; s = ut", keywords=None, context=None,
                                   concepts=[f"idea number {i}" for i in range(14)], maths="algebra"), "mcq")
    assert why is None and rec["formulas"] == ["v = u + at", "s = ut"] and rec["keywords"] == []
    assert rec["context"] == "" and len(rec["concepts"]) == 10 and rec["maths"] == ["algebra"]


def test_rejected_answers_are_kept(tmp_path):
    p = tmp_path / "x.rejected.jsonl"
    r.append_rejected("b", "q1", "why", {"id": "q1"}, path=p)
    assert json.loads(p.read_text())["reason"] == "why"


def test_skills_rule_rescues_uncertainty_parts_but_not_content_ones():
    m = dict(MAPPING, skills_still_examined=["uncertainties", "planning"])
    unc = {"concepts": ["zero_error"], "links": {}, "parts": [
        dict(part("a", 2, []), skills=["uncertainties"]), dict(part("b", 2, [], concepts=("zero_error",)), skills=["planning"])]}
    assert d.currency(unc, m)[0] == "current"
    content = {"concepts": ["concave_mirror"], "links": {}, "parts": [dict(part("a", 4, []), skills=["graphs"])]}
    assert d.currency(content, m)[0] == "legacy"                      # graphs are tied to the (removed) topic
    retired = {"concepts": ["ray_tracing_lens"], "links": {}, "parts": [dict(part("a", 4, [], concepts=("ray_tracing_lens",)), skills=["uncertainties"])]}
    assert d.currency(retired, dict(m, retired_concepts=["ray_tracing_lens"]))[0] == "legacy"


def test_practical_mcq_counts_as_a_skill():
    m = dict(MAPPING, skills_still_examined=["uncertainties"])
    assert d.currency({"concepts": ["x_y"], "links": {}, "parts": [], "mcq_type": "practical"}, m)[0] == "current"
    assert d.currency({"concepts": ["x_y"], "links": {}, "parts": [], "mcq_type": "conceptual"}, m)[0] == "legacy"


def test_concept_aliases_are_applied_without_touching_the_raw_tags():
    raw = {"model": "m", "tags": r.validate_raw(good(concepts=["wave_speed_equation", "wave_speed"]), "mcq")[0]}
    m = dict(MAPPING, aliases={"wave_speed_equation": "wave_speed"})
    rec = d.derive_one({"id": "q", "refs": [{"year": 2025}]}, raw, {"kind": "mcq"}, m)
    assert rec["concepts"] == ["wave_speed"] and raw["tags"]["concepts"] == ["wave_speed_equation", "wave_speed"]


def test_mcq_text_is_kept_and_used_for_site_text():
    raw = {"model": "m", "tags": r.validate_raw(good(text="Which is right?\nA. x\nB. y\nC. z\nD. w"), "mcq")[0]}
    rec = d.derive_one({"id": "q", "refs": [{"year": 2025}]}, raw, {"kind": "mcq"}, MAPPING)
    assert rec["text"].startswith("Which is right?")
    plain = {"model": "m", "tags": r.validate_raw(good(), "mcq")[0]}
    assert d.derive_one({"id": "q", "refs": [{"year": 2025}]}, plain, {"kind": "mcq"}, MAPPING)["text"].startswith("A ball")


def test_only_mcq_without_text_is_redone():
    import tag_raw
    mcq, st = {"kind": "mcq"}, {"kind": "structured"}
    assert tag_raw.needs_work(mcq, None) and tag_raw.needs_work(st, None)
    assert tag_raw.needs_work(mcq, {"tags": {"text": ""}}) and not tag_raw.needs_work(mcq, {"tags": {"text": "x"}})
    assert not tag_raw.needs_work(st, {"tags": {}})


def test_file_under_sections_from_first_objective():
    data = {"sections": [{"code": "1.1"}, {"code": "2.3"}],
            "questions": [{"id": "a", "section": None, "chapter": None},
                          {"id": "b", "section": "2.3", "chapter": 2},          # from page headings: untouched
                          {"id": "c", "section": None, "chapter": None},        # objective not in the section list
                          {"id": "d", "section": None, "chapter": None}]}        # untagged
    tags = {"a": {"subpoints": ["1.1.5", "2.3.1"]}, "b": {"subpoints": ["1.1.2"]}, "c": {"subpoints": ["9.9.1"]}}
    assert d.file_under_sections(data, tags) == 1
    qs = {q["id"]: q for q in data["questions"]}
    assert (qs["a"]["section"], qs["a"]["chapter"]) == ("1.1", 1)
    assert qs["b"]["section"] == "2.3" and "section_from" not in qs["b"]
    assert qs["c"]["section"] is None and qs["d"]["section"] is None
    tags["a"]["subpoints"] = ["2.3.1"]                      # tags changed: a tag-derived section follows
    assert d.file_under_sections(data, tags) == 1 and qs["a"]["section"] == "2.3"


def test_file_under_sections_old_options():
    mapping = {"old_topics": {"C": "Option C: Imaging"}, "old_option_topics": {"C.3": "Fibre optics", "C.4": "Medical imaging (HL)"}}
    def fresh():
        return {"chapters": [{"num": 1, "title": "Theme A"}, {"num": 2, "title": "Theme B"}],
                "sections": [{"code": "1.1", "title": "A.1", "chapter": 1}],
                "questions": [{"id": "a", "section": None}, {"id": "b", "section": None}, {"id": "c", "section": None}]}
    data = fresh()
    tags = {"a": {"subpoints": ["1.1.2"], "old_topics": ["C.3"]},      # current objective wins
            "b": {"subpoints": [], "old_topics": ["9.4", "C.3"]},      # old option topic
            "c": {"subpoints": [], "old_topics": ["C.6"]}}             # no such option topic: stays unfiled
    d.file_under_sections(data, tags, mapping)
    qs = {q["id"]: q for q in data["questions"]}
    assert qs["a"]["section"] == "1.1" and qs["b"]["section"] == "5.3" and qs["c"]["section"] is None
    assert qs["b"]["chapter"] == 5
    assert [c["num"] for c in data["chapters"]] == [1, 2, 5] and data["chapters"][-1]["title"] == "Old syllabus, Option C: Imaging"
    assert data["sections"][-1] == {"code": "5.3", "title": "C.3 Fibre optics", "chapter": 5, "legacy": True}
    d.file_under_sections(data, {"b": {"subpoints": []}}, mapping)    # tags change: unused old sections go away
    assert [c["num"] for c in data["chapters"]] == [1, 2] and len(data["sections"]) == 1


def test_difficulty_band_sets_both_fields():
    raw = {"model": "m", "tags": r.validate_raw(good(), "mcq")[0]}
    q = {"id": "p1-1", "refs": [{"year": 2018}]}
    check = {"kind": "mcq", "valid_codes": {"1.1", "1.2"}}
    rec = d.derive_one(q, raw, check, MAPPING, "now", {"p1-1": 5})
    assert rec["band"] == 5 and rec["difficulty"] == 3
    assert "band" not in d.derive_one(q, raw, check, MAPPING, "now", {})      # not ranked yet: the old 1-3 tag stays
