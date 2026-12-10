"""The tagger on a synthetic IB site, with the AI faked (no network, no IBO material).

Walks the whole job the way workflow 2 will run it once the ingest has finished: read the syllabus once, file
section-less questions under a topic, tag each bank, and mark the Standard/Higher level repeat of a multiple-choice
question. The fake AI answers by reading the prompt, so the test also checks what the prompts say."""
import json
import re
import sys

import pytest
from PIL import Image

import common
import tag


def png(path, size=(300, 120)):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("L", size, 255).save(path)


@pytest.fixture
def site(tmp_path, monkeypatch):
    """site/ with Paper 1A (two questions: the same one set at SL and at HL) and Paper 2 (one question), none placed."""
    root = tmp_path
    (root / "input").mkdir()
    (root / "input" / "syllabus.pdf").write_bytes(b"%PDF-1.4 fake")
    site = root / "site"
    for rel in ("images/p1a/1.png", "images/p1a/2.png", "images/p2/1_1.png", "images/p2/1_2.png"):
        png(site / rel)
    cfg = common.load_config()
    chapters, sections = common.config_outline(cfg, "physics-p1a")
    mcq = {"kind": "mcq", "chapters": chapters, "sections": sections, "questions": [
        {"id": f"q{i}", "image": f"images/p1a/{i}.png", "w_mm": 80, "h_mm": 30, "chapter": None, "section": None,
         "levels": [lv], "answer": "B", "refs": [{"sn": i, "q": i, "paper": f"ibphys_{lv}_2025may_qp_p1atz1"}]}
        for i, lv in ((1, "sl"), (2, "hl"))]}
    structured = {"kind": "structured", "chapters": chapters, "sections": sections, "questions": [
        {"id": "p2-1", "pages": [{"image": "images/p2/1_1.png", "w_mm": 80, "h_mm": 30},
                                 {"image": "images/p2/1_2.png", "w_mm": 80, "h_mm": 30}],
         "ms": [], "ms_status": "ok", "total": 7, "chapter": None, "section": None, "levels": ["sl"], "answer": None,
         "refs": [{"sn": 1, "q": 1, "paper": "ibphys_sl_2025may_qp_p2tz1"}]}]}
    for bank, data in (("p1a", mcq), ("p2", structured)):
        (site / "data" / bank).mkdir(parents=True)
        (site / "data" / bank / "questions.json").write_text(json.dumps(data))
    monkeypatch.setattr(common, "SITE", site)
    monkeypatch.setattr(tag, "SITE", site)
    monkeypatch.setattr(tag, "ROOT", root)
    monkeypatch.setattr(common, "MANIFEST_FILE", site / "data" / "manifest.json")
    monkeypatch.setattr(tag.time, "sleep", lambda s: None)
    monkeypatch.setattr(tag, "make_client", lambda: object())
    monkeypatch.setattr(tag, "image_part", lambda p: f"[image {p.name}]")
    monkeypatch.setattr(sys, "argv", ["tag.py", "--no-generate"])
    return site


class FakeAI:
    """Answers each kind of request by reading the prompt, and keeps the prompts."""
    def __init__(self):
        self.prompts = []

    def __call__(self, client, models, parts):
        text = next(p for p in parts if isinstance(p, str))      # (the syllabus request starts with the PDF itself)
        self.prompts.append(text)
        ids = [m[1] for p in parts[1:] if isinstance(p, str) for m in [re.match(r"Question id ([\w-]+)", p)] if m]
        if "List every numbered learning objective" in text:
            n = re.search(r'Theme (\d) "', text)[1]
            return {"objectives": [
                {"code": f"{n}.1.1", "section": f"{n}.1", "level": "sl", "text": "an SL point"},
                {"code": f"{n}.1.2", "section": f"{n}.1", "level": "ahl", "text": "an HL point"}]}, "fake"
        if "filing" in text:
            return {"results": [{"id": i, "section": "1.1", "confidence": "high", "reason": "kinematics"} for i in ids]}, "fake"
        if "Paper 1A" in text:
            return {"results": [{"id": i, "subpoints": ["1.1.1"], "section_ok": True, "suggested_section": None,
                                 "type": "calculation", "difficulty": 2,
                                 "text": "A ball is thrown upwards. Which graph shows its velocity? A B C D"}
                                for i in ids]}, "fake"
        return {"results": [{"id": i, "subpoints": ["1.1.2"], "section_ok": True, "suggested_section": None,
                             "types": ["explanation", "bogus"], "difficulty": 3, "marks": 99,
                             "text": "A trolley rolls down a ramp and the student explains the motion shown."}
                            for i in ids]}, "fake"


def test_the_whole_tagging_job(site, monkeypatch):
    ai = FakeAI()
    monkeypatch.setattr(tag, "ask", ai)
    tag.main()
    # the syllabus was read once, one request per Theme, with levels kept
    syllabus = json.loads((site / "data" / "syllabus.json").read_text())
    assert syllabus["complete"] and len(syllabus["objectives"]) == 10
    assert {o["level"] for o in syllabus["objectives"]} == {"sl", "hl"}
    # section-less questions were filed, then tagged
    mcq = json.loads((site / "data" / "p1a" / "questions.json").read_text())["questions"]
    assert [(q["section"], q["chapter"]) for q in mcq] == [("1.1", 1), ("1.1", 1)]
    tags = json.loads((site / "data" / "p1a" / "tags.json").read_text())
    assert tags["q1"]["status"] == "done" and tags["q1"]["type"] == "calculation" and tags["q1"]["subpoints"] == ["1.1.1"]
    assert tags["q2"]["repeat_of"] == "q1"                  # the same question set at SL and at HL
    p2 = json.loads((site / "data" / "p2" / "tags.json").read_text())["p2-1"]
    assert p2["status"] == "done" and p2["types"] == ["explanation"]        # the made-up type was dropped
    assert p2["marks"] == 7                                  # the paper's own total, not the AI's guess (99)
    # what the prompts told the AI
    tagging = [p for p in ai.prompts if "You are tagging" in p]
    assert len(tagging) == 2
    mcq_prompt = next(p for p in tagging if "Paper 1A" in p)
    assert "IB Diploma Programme Physics" in mcq_prompt and "Theme A: Space, time and motion" in mcq_prompt
    assert "1.1.2 [HL] an HL point" in mcq_prompt and "1.1.1 [SL] an SL point" in mcq_prompt
    assert "1.1 A.1 Kinematics" in mcq_prompt and "Cambridge" not in mcq_prompt
    # nothing left to do on a second run: no further requests
    before = len(ai.prompts)
    tag.main()
    assert len(ai.prompts) == before


def test_without_the_syllabus_pdf_nothing_is_tagged_but_questions_are_still_filed(site, monkeypatch, capsys):
    (site.parent / "input" / "syllabus.pdf").unlink()
    ai = FakeAI()
    monkeypatch.setattr(tag, "ask", ai)
    tag.main()
    assert "add the IB subject guide" in capsys.readouterr().out
    assert not [p for p in ai.prompts if "You are tagging" in p]
    mcq = json.loads((site / "data" / "p1a" / "questions.json").read_text())["questions"]
    assert all(q["section"] == "1.1" for q in mcq)


def test_with_no_questions_yet_it_waits(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(common, "SITE", tmp_path / "site")
    monkeypatch.setattr(common, "MANIFEST_FILE", tmp_path / "site" / "data" / "manifest.json")
    monkeypatch.setattr(sys, "argv", ["tag.py", "--no-generate"])
    tag.main()
    assert "run workflow 1" in capsys.readouterr().out


def test_the_syllabus_can_be_read_before_any_question_exists(tmp_path, monkeypatch, capsys):
    (tmp_path / "input").mkdir()
    (tmp_path / "input" / "syllabus.pdf").write_bytes(b"%PDF-1.4 fake")
    monkeypatch.setattr(common, "SITE", tmp_path / "site")
    monkeypatch.setattr(common, "MANIFEST_FILE", tmp_path / "site" / "data" / "manifest.json")
    monkeypatch.setattr(tag, "ROOT", tmp_path)
    monkeypatch.setattr(tag.time, "sleep", lambda s: None)
    monkeypatch.setattr(tag, "make_client", lambda: object())
    ai = FakeAI()
    monkeypatch.setattr(tag, "ask", ai)
    monkeypatch.setattr(sys, "argv", ["tag.py", "--syllabus-only"])
    tag.main()
    assert "read 10 learning objectives" in capsys.readouterr().out
    assert json.loads((tmp_path / "site" / "data" / "syllabus.json").read_text())["complete"]
    n = len(ai.prompts)
    tag.main()                                                   # already read: no further requests
    assert len(ai.prompts) == n and "already been read" in capsys.readouterr().out


def test_syllabus_only_says_what_is_missing_without_the_pdf(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(common, "SITE", tmp_path / "site")
    monkeypatch.setattr(common, "MANIFEST_FILE", tmp_path / "site" / "data" / "manifest.json")
    monkeypatch.setattr(tag, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["tag.py", "--syllabus-only"])
    tag.main()                                                   # no key needed: nothing is asked of the AI
    assert "input/syllabus.pdf" in capsys.readouterr().out
