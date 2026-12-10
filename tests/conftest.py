import copy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "generator"))


class FakeEngine:
    """Stands in for gemini.Gemini / claude.Claude: returns scripted replies and records what it was sent."""

    def __init__(self, replies, max_calls=20):
        self.replies = list(replies)
        self.sent = []
        self.calls = self.input_tokens = self.output_tokens = self.cached_tokens = 0
        self.max_calls = max_calls
        self.model = "fake-model"

    def has_budget(self, needed=1):
        return self.calls + needed <= self.max_calls

    def ask(self, contents, schema, temperature=None, light=False):
        self.sent.append({"contents": contents, "schema": schema.__name__, "light": light})
        self.calls += 1
        self.input_tokens += 1000
        self.output_tokens += 500
        reply = self.replies.pop(0)
        if callable(reply):
            reply = reply(contents)
        return schema.model_validate(copy.deepcopy(reply))

    def cost(self, prices):
        return 0.0


def mcq(stem="Which quantity is a vector?", options=("mass", "speed", "velocity", "energy"), answer="C",
        subpoints=("1.1.5",), working="", explanation="Velocity has a direction; mass, speed and energy do not.",
        level="extended", difficulty=2, table=()):
    return {"stem": stem, "options": list(options), "answer": answer, "subpoints": list(subpoints),
            "working": working, "explanation": explanation, "level": level, "difficulty": difficulty,
            "table": [list(r) for r in table]}


import json

import pytest

# A small made-up IB Physics Paper 1A bank, so the generator, fill, auto and review tests do not depend on real data
# (which is IBO material and not stored in tests). Codes follow config.yaml: theme A = 1, so A.1 is section "1.1".
IB_OBJECTIVES = [
    ("1.1.1", "core", "Distinguish between distance and displacement, and between speed and velocity"),
    ("1.1.2", "core", "Describe uniform and non-uniform motion using position-time and velocity-time graphs"),
    ("1.1.3", "core", "Determine acceleration from the gradient of a velocity-time graph"),
    ("1.1.4", "core", "Determine displacement from the area under a velocity-time graph"),
    ("1.1.5", "extended", "Apply the equations of motion for constant acceleration"),
    ("1.1.6", "extended", "Analyse projectile motion by resolving the velocity into components"),
]
IB_SECTIONS = [{"code": "1.1", "title": "A.1 Kinematics", "chapter": 1}]


@pytest.fixture
def ib_site(tmp_path, monkeypatch):
    """Points common.SITE at a temporary site with a syllabus and a few past questions for physics-p1a."""
    import common
    site = tmp_path / "site"
    (site / "data" / "p1a").mkdir(parents=True)
    objectives = [{"code": c, "section": c.rsplit(".", 1)[0], "level": lvl, "text": t} for c, lvl, t in IB_OBJECTIVES]
    (site / "data" / "syllabus.json").write_text(json.dumps({"objectives": objectives, "chapters_done": [1]}))
    texts = {"q1": ("Which quantity is a vector?\nA mass\nB speed\nC velocity\nD energy", ["1.1.1"], "1.1"),
             "q2": ("A car slows from 20 m s-1 to rest in 5.0 s. What is its acceleration?\nA 4.0\nB 0.25\nC -4.0\nD -0.25",
                    ["1.1.3"], "1.1"),
             "q3": ("A ball is thrown horizontally from a cliff. Which statement about its horizontal velocity is correct?\n"
                    "A it increases\nB it decreases\nC it is constant\nD it is zero", ["1.1.6"], "1.1")}
    questions, tags = [], {}
    for n, (qid, (text, subpoints, section)) in enumerate(texts.items(), 1):
        questions.append({"id": qid, "image": f"images/p1a/{n}.png", "w_mm": 100.0, "h_mm": 40.0, "chapter": int(section[0]),
                          "section": section, "levels": ["extended"], "answer": "C",
                          "refs": [{"sn": n, "q": n, "paper": "ibphys_sl_2024may_qp_p1atz1", "session": "may", "year": 2024,
                                    "component": "1A", "level": "sl", "answer": "C"}]})
        tags[qid] = {"status": "done", "subpoints": subpoints, "section_ok": True, "suggested_section": None,
                     "type": "conceptual", "difficulty": 1, "text": text, "model": "test", "updated": "2026-01-01T00:00:00+00:00"}
    (site / "data" / "p1a" / "questions.json").write_text(json.dumps(
        {"generated": "2026-01-01T00:00:00+00:00", "chapters": [{"num": 1, "title": "Theme A"}],
         "sections": IB_SECTIONS, "questions": questions}))
    (site / "data" / "p1a" / "tags.json").write_text(json.dumps(tags))
    monkeypatch.setattr(common, "SITE", site)
    return site


@pytest.fixture
def p1a_empty(ib_site, monkeypatch):
    """Paper 1A as a bank with no past questions yet (AI-written questions only), as a new bank starts."""
    import context
    real = context.load_bank_data

    def load(cfg, bank_id):
        data = real(cfg, bank_id)
        if bank_id == "physics-p1a":
            data = dict(data, questions=[], tags={})
            data["bank"] = dict(data["bank"], ai_only=True)
        return data
    monkeypatch.setattr(context, "load_bank_data", load)
