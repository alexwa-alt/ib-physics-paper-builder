"""The raw tagging pilot with a fake AI (no network)."""
import json
from types import SimpleNamespace as NS

import pytest
from PIL import Image

import common
import derive_tags
import raw_tags
import tag_raw


def test_ib_code():
    assert tag_raw.ib_code("1.2.3") == "A.2.3" and tag_raw.ib_code("5.3.1h") == "E.3.1" and tag_raw.ib_code("2.1") == "B.1"


def test_pick_spreads_over_years():
    qs = [{"id": f"q{i}", "refs": [{"year": 2016 + i // 10}]} for i in range(90)]
    years = [derive_tags.question_year(q) for q in tag_raw.pick(qs, 9)]
    assert len(set(years)) == 9 and tag_raw.pick(qs, 500) == sorted(qs, key=lambda q: (derive_tags.question_year(q), q["id"]))


@pytest.fixture
def env(tmp_path, monkeypatch):
    Image.new("L", (300, 120), 255).save(tmp_path / "a.png")
    monkeypatch.setattr(tag_raw, "SITE", tmp_path)
    monkeypatch.setattr(raw_tags, "RAW_DIR", tmp_path / "raw")
    q = {"id": "p1-1", "image": "a.png", "levels": ["sl"], "answer": "B",
         "refs": [{"year": 2018, "session": "may", "component": "1"}]}
    return NS(bank={"id": "physics-p1", "kind": "mcq"}, q=q, mapping=derive_tags.load_mapping())


def test_request_names_both_guides_and_the_answer(env):
    syl = {"objectives": [{"code": "1.1.1", "section": "1.1", "level": "sl", "text": "Motion is described"}]}
    content, tokens = tag_raw.request_content(env.bank, [env.q], env.mapping, syl)
    head = content[0]["text"]
    assert '"guide2025"' in head and '"guide2016"' in head and "A.1.1 [SL] Motion is described" in head
    assert "2: Mechanics" in head and tokens > 0
    assert any("correct answer B" in c.get("text", "") for c in content)
    assert any(c["type"] == "image" for c in content)


def answer(qid, **kw):
    a = {"id": qid, "summary": "A ball is dropped and its speed is found.", "concepts": ["free_fall"],
         "difficulty": 1, "mcq_type": "calculation", "links": {"guide2025": [{"code": "A.1.2"}]}}
    a.update(kw)
    return a


def test_save_answer_keeps_the_original_and_reports_rejections(env):
    text = "Here you go:\n" + json.dumps({"results": [answer("p1-1")]})
    assert tag_raw.save_answer(env.bank, [env.q], text, "m", "fp") == {}
    rec = raw_tags.load_raw("physics-p1")["p1-1"]
    assert rec["raw_answer"]["id"] == "p1-1" and rec["syllabus"] == "fp"
    bad = tag_raw.save_answer(env.bank, [env.q], json.dumps({"results": [answer("p1-1", difficulty=9)]}), "m", "fp")
    assert "difficulty" in bad["p1-1"]
    assert "not JSON" in tag_raw.save_answer(env.bank, [env.q], "nonsense", "m", "fp")["p1-1"]
    assert "no answer" in tag_raw.save_answer(env.bank, [env.q], '{"results": []}', "m", "fp")["p1-1"]


def test_review_lists_currency(env, tmp_path):
    tag_raw.save_answer(env.bank, [env.q], json.dumps({"results": [answer("p1-1")]}), "m", "fp")
    cfg = common.load_config()
    md = tag_raw.review_markdown(cfg, [common.get_bank(cfg, "physics-p1")], env.mapping)
    assert "### p1-1" in md and "**current**" in md and "guide2025: A.1.2 (full, 0.7)" in md
