"""Build a crosswalk from the OLD syllabus topics to the CURRENT guide, from how the questions were actually tagged. No AI.

Each tagged question carries the old-guide topic codes the tagger recorded (old_topics, 2016 numbering such as 2.1 or D.4)
and its current-guide links (subpoints, e.g. 1.1.5 = A.1.5). For every old topic this counts where its questions landed.
It is evidence, not an official crosswalk: it shows what the tagger did, which is also a fair check of the tagger.

Writes tagging/crosswalk.md (readable) and tagging/crosswalk.csv (one row per old topic and new topic / objective).
Old-topic titles come from the contents pages of input/syllabus-2016-old.pdf when it is there.

Usage: python scripts/build_crosswalk.py
"""
import collections
import csv
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BANKS = ("p1a", "p1b", "p2")


def old_titles():
    titles = {}
    try:
        import pymupdf
        d = pymupdf.open(ROOT / "input" / "syllabus-2016-old.pdf")
        for pno in range(30, 45):
            for line in d[pno].get_text().splitlines():
                m = re.match(r"^\s*([A-D]?\.?\d{1,2}\.\d|[A-D]\.\d)\s*[–-]\s*(.+?)\s*$", line.replace("\t", " "))
                if m:
                    titles.setdefault(m[1].replace(" ", ""), m[2])
    except Exception as e:  # noqa: BLE001
        print("no old titles:", e, file=sys.stderr)
    return titles


def letter(code):
    t, rest = code.split(".", 1)
    return f"{chr(64 + int(t))}.{rest}"


def main():
    eras = yaml.safe_load((ROOT / "tagging" / "mapping" / "eras.yaml").read_text())
    main_names = {str(k): v for k, v in eras["old_topics"].items()}
    titles = old_titles()
    sec_titles, obj = {}, {}
    syl = json.loads((ROOT / "site" / "data" / "syllabus.json").read_text())
    for o in syl["objectives"]:
        obj[o["code"]] = o["text"]
    qd = json.loads((ROOT / "site" / "data" / "p1a" / "questions.json").read_text())
    for s in qd["sections"]:
        if not s.get("legacy"):
            sec_titles[s["code"]] = s["title"]

    per = collections.defaultdict(lambda: {"n": 0, "none": 0, "topics": collections.Counter(), "objs": collections.Counter(),
                                           "years": [], "tw": 0})
    for bank in BANKS:
        d = ROOT / "site" / "data" / bank
        tags = json.loads((d / "tags.json").read_text())
        tags = tags.get("questions", tags)
        qs = {q["id"]: q for q in json.loads((d / "questions.json").read_text())["questions"]}
        for qid, v in tags.items():
            year = qs[qid]["refs"][0]["year"] if qid in qs else None
            if year is None or year >= 2025:
                continue
            olds = v.get("old_topics") or []
            subs = v.get("subpoints") or []
            for o in set(olds):
                r = per[o]
                r["n"] += 1
                r["years"].append(year)
                if not subs:
                    r["none"] += 1
                for s in subs:
                    r["objs"][s] += 1
                for sec in {".".join(s.split(".")[:2]) for s in subs}:
                    r["topics"][sec] += 1

    def sort_key(c):
        m = re.match(r"(\d+)\.(\d+)", c)
        return (0, int(m[1]), int(m[2])) if m else (1, ord(c[0]), int(c.split(".")[1]) if "." in c else 0)

    md = ["# Old topic -> current guide crosswalk (what the tagger did)", "",
          "Built from the old-guide topic codes and current-guide links recorded on every question set before 2025. "
          "A row shows where the questions of one old sub-topic landed. `unmapped` = no objective in the current themes A-E "
          "(content dropped, or a skill). Shares add to more than 100% because a question can link to several topics. "
          "Treat low-count rows (n < 10) with care. Old codes are the 2016 numbering; for 2000-2015 they are approximate.", ""]
    rows = []
    group = None
    for old in sorted(per, key=sort_key):
        r = per[old]
        mainkey = old.split(".")[0]
        if mainkey != group:
            group = mainkey
            md += ["", f"## Old topic {mainkey}: {main_names.get(mainkey, '')}", "",
                   "| old sub-topic | n | unmapped | goes to (current topic: share of questions) | most-used objectives |",
                   "|---|---|---|---|---|"]
        n = r["n"]
        tops = [f"{letter(t + '.0')[:-2] if False else letter(t)} {sec_titles.get(t, '').split(' ', 1)[-1]}: {100 * c // n}%"
                for t, c in r["topics"].most_common(3) if c * 10 >= n or c >= 5]
        objs = ", ".join(f"{letter(o)} ({c})" for o, c in r["objs"].most_common(4))
        label = f"{old} {titles.get(old, '')}".strip()
        md.append(f"| {label} | {n} | {100 * r['none'] // n}% | {'; '.join(tops) or '-'} | {objs or '-'} |")
        for t, c in r["topics"].most_common():
            rows.append([old, titles.get(old, ""), n, "topic", letter(t), sec_titles.get(t, ""), c, round(c / n, 3)])
        for o, c in r["objs"].most_common(10):
            rows.append([old, titles.get(old, ""), n, "objective", letter(o), obj.get(o, "")[:100], c, round(c / n, 3)])
        rows.append([old, titles.get(old, ""), n, "unmapped", "", "", r["none"], round(r["none"] / n, 3)])
    (ROOT / "tagging" / "crosswalk.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    with (ROOT / "tagging" / "crosswalk.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["old_code", "old_title", "n_questions", "level", "new_code", "new_title", "questions", "share"])
        w.writerows(rows)
    print(f"{len(per)} old sub-topics; wrote tagging/crosswalk.md and crosswalk.csv")


if __name__ == "__main__":
    main()
