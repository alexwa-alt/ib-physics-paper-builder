"""Rescue answers saved in tagging/raw/<bank>.rejected.jsonl that now pass raw_tags.validate_raw (it repairs blank part
labels and missing parts), for questions that still have no raw tags. Free: no API call. Run scripts/derive_tags.py after.

Usage: python scripts/salvage_rejected.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import datetime as dt  # noqa: E402

from common import iter_banks, load_config  # noqa: E402
from raw_tags import append_raw, fingerprint, load_raw, validate_raw  # noqa: E402


def main():
    cfg = load_config()
    fp = fingerprint(ROOT / "input" / "syllabus.pdf")
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    for bid, bank in iter_banks(cfg):
        rej = ROOT / "tagging" / "raw" / f"{bid}.rejected.jsonl"
        qf = ROOT / "site" / "data" / bid.replace("physics-", "") / "questions.json"
        if not rej.exists() or not qf.exists():
            continue
        ids = {q["id"] for q in json.loads(qf.read_text())["questions"]}
        have = load_raw(bid)
        saved, last = 0, {}
        for line in rej.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                last[r["id"]] = r
        for qid, r in last.items():
            if qid in have or qid not in ids or not isinstance(r.get("answer"), dict):
                continue
            rec, why = validate_raw(r["answer"], bank["kind"])
            if rec is None:
                continue
            append_raw(bid, qid, rec, model="salvaged from a rejected answer", syllabus_fingerprint=fp,
                       raw_answer=r["answer"], now=now)
            saved += 1
        print(f"{bid}: salvaged {saved}")


if __name__ == "__main__":
    main()
