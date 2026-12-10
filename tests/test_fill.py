import subprocess

import generate
import store
import sync
import vault
import fill
from common import load_config
from conftest import FakeEngine, mcq


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def test_publish_retries_on_top_of_someone_elses_push(tmp_path, monkeypatch):
    origin = tmp_path / "origin.git"
    git(tmp_path, "init", "--quiet", "--bare", "-b", "main", str(origin))
    a, b = tmp_path / "a", tmp_path / "b"
    for d in (a, b):
        git(tmp_path, "clone", "--quiet", str(origin), str(d))
        git(d, "config", "user.email", "t@example.com")
        git(d, "config", "user.name", "t")
    (a / "log.txt").write_text("start\n")
    git(a, "add", "log.txt"); git(a, "commit", "-qm", "start"); git(a, "push", "-q", "origin", "HEAD:main")
    git(b, "pull", "-q", "origin", "main")
    monkeypatch.chdir(b)
    monkeypatch.delenv("GITHUB_REF_NAME", raising=False)   # in CI this is the branch under test, not main
    calls = []

    def apply():
        calls.append(1)
        if len(calls) == 1:          # meanwhile another job pushes a change
            (a / "log.txt").write_text((a / "log.txt").read_text() + "other job\n")
            git(a, "commit", "-qam", "other"); git(a, "push", "-q", "origin", "HEAD:main")
        p = b / "log.txt"
        p.write_text(p.read_text() + "this job\n")
        return "ok"

    real_fetch_reset = sync.git
    assert sync.publish(apply, ["log.txt"], "mine", sleep=lambda s: None) == "ok"
    git(a, "pull", "-q", "origin", "main")
    assert (a / "log.txt").read_text() == "start\nother job\nthis job\n"      # nothing lost
    assert len(calls) == 2 and real_fetch_reset is sync.git


def chem(i):   # (kept under this name: test_auto imports it) a made-up multiple choice question. Each one is built
    # from its own words, so the generator's "too close to another question" check passes.
    t = [f"{k}{i}" for k in ("alpha", "bravo", "cobalt", "delta", "echo", "foxtrot", "golf", "hotel")]
    return mcq(stem=f"Trolley {t[0]} pushes cart {t[1]} along track {t[2]} under force {t[3]}. "
                    f"Which statement about gadget {t[4]} is correct?",
               options=[f"{t[5]} rises", f"{t[6]} falls", f"{t[7]} stays zero", f"{t[0]} doubles"],
               answer="A", subpoints=["1.1.1"], explanation=f"Only {t[5]} matches the data.")


def test_fill_stops_at_target_and_budget(tmp_path, monkeypatch, p1a_empty):
    cfg = load_config()
    monkeypatch.setattr(store, "STAFF", tmp_path)
    monkeypatch.setattr(store, "load_generated", lambda c, b: {"questions": []})   # ignore the real released questions
    lock = vault.new_lock("a-long-password", "tok", "x/y", "main")
    key = vault.key_from_lock(lock, "a-long-password")
    monkeypatch.setattr(fill, "ROUND", 2)
    cfg["generator"]["batch_size"] = 2
    n = iter(range(1000))

    def engines(gcfg, engine):
        w = FakeEngine([lambda c: {"questions": [chem(next(n)), chem(next(n))]} for _ in range(20)])
        r = FakeEngine([{"verdicts": [{"n": 1, "ok": True}, {"n": 2, "ok": True}]} for _ in range(20)])
        w.cost = r.cost = lambda prices: 0.5
        return w, r, [{"input": 0, "output": 0}]

    assert fill.fill(cfg, key, "physics-p1a", 5, 100, "claude", "f1", 5, make_engines=engines) == "done"
    data = store.load(key)
    assert len(data["banks"]["physics-p1a"]["drafts"]) >= 5
    assert all(r["fill"] == "f1" for r in data["runs"]) and store.runs_today(data) == []   # not in the daily limit
    # a cap of $2.50 stops a new fill after three rounds of $1
    assert fill.fill(cfg, key, "physics-p1a", 500, 2.5, "claude", "f2", 5, make_engines=engines) == "budget"
    assert fill.spent(store.load(key), "f2") == 3.0


def test_all_banks_lists_every_bank_ai_can_write_for():
    cfg = load_config()
    assert set(fill.ai_banks(cfg)) == {"physics-p1a", "physics-p1"}       # multiple choice only, until IB structured writing exists
    cfg["generator"]["structured"]["banks"].append("physics-p2")
    assert "physics-p2" in fill.ai_banks(cfg)
    cfg["generator"]["structured"]["banks"].remove("physics-p2")
    assert "physics-p2" not in fill.ai_banks(cfg)   # structured, but not in generator: structured: banks


def test_fill_many_goes_bank_by_bank_and_stops_on_budget_or_time(monkeypatch):
    calls = []

    def fake_fill(cfg, key, bank_id, *args, **kw):
        calls.append(bank_id)
        return {"a": "done", "b": "stopped", "c": "budget"}.get(bank_id, "done")

    monkeypatch.setattr(fill, "fill", fake_fill)
    assert fill.fill_many({}, None, ["a", "b", "d"], 5, 10, "claude", "f", 5) == \
        ("stopped", {"a": "done", "b": "stopped", "d": "done"})      # a refusal in one bank doesn't stop the others
    calls.clear()
    assert fill.fill_many({}, None, ["a", "c", "d"], 5, 10, "claude", "f", 5)[0] == "budget" and calls == ["a", "c"]
    t = iter([0, 0, 6 * 3600])
    calls.clear()
    assert fill.fill_many({}, None, ["a", "a", "d"], 5, 10, "claude", "f", 5, clock=lambda: next(t))[0] == "time"
    assert calls == ["a"]
