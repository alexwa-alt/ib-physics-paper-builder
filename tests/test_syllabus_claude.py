"""Reading the syllabus with Claude (the AI is faked: no network)."""
import json
from types import SimpleNamespace as NS

import common
import syllabus_claude as sc


class FakeClient:
    def __init__(self, fail_first=False):
        self.calls, self.fail_first = [], fail_first
        self.messages = self

    def create(self, **kw):
        self.calls.append(kw)
        if self.fail_first and len(self.calls) == 1:
            raise ValueError("bad json")
        prompt = kw["messages"][0]["content"][1]["text"]
        theme = int(prompt.split("Theme ")[1].split(" ")[0])
        objs = [{"code": f"{theme}.1.{i}", "section": f"{theme}.1", "level": "hl" if i == 2 else "sl",
                 "text": f"Understanding {i}"} for i in (1, 2)]
        text = "```json\n" + json.dumps({"objectives": objs}) + "\n```"
        return NS(content=[NS(type="text", text=text)],
                  usage=NS(input_tokens=10, output_tokens=5, cache_read_input_tokens=0))


def setup(tmp_path, monkeypatch):
    (tmp_path / "input").mkdir()
    (tmp_path / "input" / "syllabus.pdf").write_bytes(b"%PDF-1.4 fake")
    monkeypatch.setattr(sc, "ROOT", tmp_path)
    cfg = common.load_config()
    return cfg, common.get_bank(cfg, "physics-p1a"), tmp_path / "syllabus.json"


def test_reads_every_theme_and_caches_the_pdf(tmp_path, monkeypatch):
    cfg, bank, path = setup(tmp_path, monkeypatch)
    client = FakeClient()
    data = sc.build(client, cfg, bank, path)
    assert data["complete"] and len(data["chapters_done"]) == 5 and len(data["objectives"]) == 10
    assert {o["level"] for o in data["objectives"]} == {"sl", "hl"}
    block = client.calls[0]["messages"][0]["content"][0]
    assert block["type"] == "document" and block["cache_control"] == {"type": "ephemeral"}
    assert json.loads(path.read_text())["read_by"]


def test_failed_theme_is_retried_on_the_next_run(tmp_path, monkeypatch):
    cfg, bank, path = setup(tmp_path, monkeypatch)
    data = sc.build(FakeClient(fail_first=True), cfg, bank, path)
    assert not data["complete"] and data["chapters_done"] == [2, 3, 4, 5]
    client = FakeClient()
    data = sc.build(client, cfg, bank, path)
    assert data["complete"] and len(client.calls) == 1          # only Theme 1 was asked again


def test_estimate_is_small():
    assert 0.2 < sc.estimate(common.load_config(), 84, 5) < 3
