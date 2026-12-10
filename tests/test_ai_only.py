"""A bank with no past questions yet holds only AI-written questions (ai_only in config.yaml)."""
import random

import context
import generate
import store
from common import load_config
from conftest import FakeEngine, mcq

CHEM = mcq(stem="Which quantity is a vector?", options=["speed", "distance", "displacement", "mass"],
           answer="C", subpoints=["1.1.3"], explanation="Displacement has a direction; the others "
           "are scalars.")


def test_empty_bank_can_generate(p1a_empty):
    """A bank with no past papers (the way a new bank starts) can still be written for. The test empties the loaded data to stand in for a bank that has none."""
    cfg = load_config()
    cfg["subjects"]["physics"]["banks"]["p1a"]["ai_only"] = True
    data = context.load_bank_data(cfg, "physics-p1a")
    data["questions"] = []
    writer = FakeEngine([{"questions": [CHEM]}])
    reviewer = FakeEngine([{"verdicts": [{"n": 1, "ok": True}]}])
    request = {"bank": "physics-p1a", "count": 1, "section": "1.1"}
    drafts, _ = generate.generate(cfg, request, writer, reviewer, store.empty(), random.Random(1))
    assert len(drafts) == 1 and drafts[0]["bank"] == "physics-p1a"
    assert "EXAMPLE QUESTIONS" not in writer.sent[0]["contents"][1]       # nothing to show yet


def test_approved_questions_become_examples(p1a_empty):
    cfg = load_config()
    data = context.load_bank_data(cfg, "physics-p1a")
    target = context.choose_targets(data, {"section": "1.1"}, rng=random.Random(1))
    approved = [{"status": "live", "section": "1.1", "tag": {"text": "Which quantity is the rate of change of velocity?",
                                                              "subpoints": ["1.1.3"]}},
                {"status": "hidden", "section": "1.1", "tag": {"text": "hidden one", "subpoints": ["1.1.3"]}}]
    assert context.examples_for(data, target, 4, random.Random(1), approved) == ["Which quantity is the rate of change of velocity?"]
