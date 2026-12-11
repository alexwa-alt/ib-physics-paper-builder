"""One-off reorganisation: fold the old banks into three (1A, 1B, 2). Free to run (no AI).

  physics-p1a  = Paper 1A  +  the old Paper 1 (2016-2024, legacy)
  physics-p1b  = Paper 1B  +  Paper 3 questions with no option (Section A: experimental / data)
  physics-p2   = Paper 2   +  Paper 3 questions that belong to an Option (A-D)

What it does, in order:
  1. gives every incoming question a new id ("p1a-401", "p1b-32", "p2-466") that continues the target bank's numbering,
     and renames the old multiple-choice ids "q76" to "p1a-76" so all three banks use "<bank>-<number>";
  2. moves the question and mark-scheme images into the target bank's image folder (file names follow the new number);
  3. moves the raw tags (tagging/raw/*.jsonl) across under the new ids;
  4. writes site/data/id_map.json (old id -> new id, per old bank) so anything that still holds an old id can find it;
  5. deletes the old folders and raw files.
Afterwards run  python scripts/derive_tags.py  to rebuild each bank's tags.json (types for Paper 3 option questions that
now sit in Paper 2, legacy sections, and so on), then  python scripts/merge_duplicates.py  if you want repeats merged.

  python scripts/merge_banks.py --dry-run     # report only
  python scripts/merge_banks.py               # do it
"""
import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, SITE, load_json, save_json  # noqa: E402

# target bank -> [(old bank, which of its questions come across)], in order. The first entry keeps its numbers.
PLAN = {
    "p1a": [("p1a", "all"), ("p1", "all")],
    "p1b": [("p1b", "all"), ("p3", "no_option")],
    "p2": [("p2", "all"), ("p3", "option")],
}
OLD_BANKS = ["p1", "p3"]          # folders deleted afterwards (p1a, p1b and p2 are kept: they are the new banks)


def picks(question, which):
    has_option = bool(question.get("option"))
    return which == "all" or (which == "option" and has_option) or (which == "no_option" and not has_option)


def number_of(question):
    refs = question.get("refs") or []
    if refs:
        return refs[0]["sn"]
    return int(re.search(r"(\d+)$", question["id"]).group(1))


def image_names(question):
    """Every image path a question uses (picture of the question, its pages, its mark scheme)."""
    out = [question["image"]] if question.get("image") else []
    out += [p["image"] for p in question.get("pages") or []]
    out += [m["image"] for m in question.get("ms") or []]
    return out


def new_image_path(path, old_n, new_n, new_dir):
    """images/p3/12_ms1.png -> images/p1b/40_ms1.png ; images/p1/7.png -> images/p1a/401.png"""
    name = Path(path).name
    m = re.match(rf"^{old_n}(?=[_.])", name)
    if not m:
        raise ValueError(f"image {path} does not start with its question number {old_n}")
    return f"{new_dir}/{new_n}{name[m.end():]}"


def retarget(question, target, new_n):
    """A copy of the question with its id, number and image paths changed for the target bank."""
    old_n = number_of(question)
    q = json.loads(json.dumps(question))
    q["id"] = f"{target}-{new_n}"
    for r in q.get("refs") or []:
        r["sn"] = new_n
    moves = []
    new_dir = f"images/{target}"

    def fix(item):
        new = new_image_path(item["image"], old_n, new_n, new_dir)
        moves.append((item["image"], new))
        item["image"] = new
    if q.get("image"):
        fix(q)
    for item in (q.get("pages") or []) + (q.get("ms") or []):
        fix(item)
    return q, moves


def rewrite_raw_line(line, id_map):
    rec = json.loads(line)
    old = rec.get("id")
    if old in id_map:
        rec["id"] = id_map[old]
        if isinstance(rec.get("answer"), dict) and rec["answer"].get("id") == old:
            rec["answer"]["id"] = id_map[old]
    return json.dumps(rec, ensure_ascii=False, separators=(",", ":"))


def plan_merge(site, raw_dir):
    """(new question files {target: data}, id maps {old bank: {old id: new id}}, image moves [(src, dst)], raw lines)."""
    old = {b: load_json(site / "data" / b / "questions.json") for b in {b for p in PLAN.values() for b, _ in p}}
    result, maps, moves, raw_out = {}, {b: {} for b in old}, [], {}
    for target, sources in PLAN.items():
        base_bank = sources[0][0]
        data = json.loads(json.dumps(old[base_bank]))
        data["questions"] = []
        next_n = max([number_of(q) for q in old[base_bank]["questions"]] or [0]) + 1     # new ones continue after the bank's own
        used = {}
        for bank, which in sources:
            for q in sorted(old[bank]["questions"], key=number_of):
                if not picks(q, which):
                    continue
                if bank == base_bank:
                    new_n = number_of(q)               # the bank's own questions keep their numbers
                else:
                    new_n, next_n = next_n, next_n + 1
                nq, mv = retarget(q, target, new_n)
                if nq["id"] in used:
                    raise SystemExit(f"duplicate id {nq['id']} ({q['id']} and {used[nq['id']]})")
                used[nq["id"]] = q["id"]
                data["questions"].append(nq)
                maps[bank][q["id"]] = nq["id"]
                moves += [(site / a, site / b) for a, b in mv]
        result[target] = data
    for target, sources in PLAN.items():
        lines = []
        for bank, _ in sources:
            for suffix in (".jsonl", ".rejected.jsonl"):
                p = raw_dir / f"physics-{bank}{suffix}"
                if p.exists():
                    lines += [(target, suffix, rewrite_raw_line(ln, maps[bank])) for ln in p.read_text(encoding="utf-8").splitlines()
                              if ln.strip() and json.loads(ln).get("id") in maps[bank]]
        raw_out[target] = lines
    return result, maps, moves, raw_out


def apply(site, raw_dir, dry_run=False):
    result, maps, moves, raw_out = plan_merge(site, raw_dir)
    total_old = {b: len(load_json(site / "data" / b / "questions.json")["questions"]) for b in maps}
    for b, m in maps.items():
        print(f"  old {b}: {total_old[b]} questions, {len(m)} moved or renamed")
    for t, d in result.items():
        print(f"  new {t}: {len(d['questions'])} questions")
    print(f"  {len(moves)} images to move")
    if dry_run:
        return
    for src, dst in moves:
        if dst.exists() and dst != src and src.exists():
            raise SystemExit(f"{dst} already exists (a different question's picture); stopping before anything is lost")
    # Two passes so that a rename inside one folder (images/p1a/76.png stays, but others shift) cannot overwrite a file
    # that has not been moved yet: first to a temporary name, then to the final one.
    staged = []
    for src, dst in moves:
        if src == dst:
            continue
        tmp = src.with_name(src.name + ".moving")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(src, tmp)
        staged.append((tmp, dst))
    for tmp, dst in staged:
        shutil.move(tmp, dst)
    for t, d in result.items():
        d["generated"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        save_json(site / "data" / t / "questions.json", d, compact=True)
    for t, lines in raw_out.items():
        for suffix in (".jsonl", ".rejected.jsonl"):
            body = [ln for tt, s, ln in lines if s == suffix and tt == t]
            p = raw_dir / f"physics-{t}{suffix}"
            if body:
                p.write_text("\n".join(body) + "\n", encoding="utf-8")
            elif p.exists():
                p.unlink()
    for b in OLD_BANKS:
        shutil.rmtree(site / "data" / b, ignore_errors=True)
        shutil.rmtree(site / "images" / b, ignore_errors=True)
        for suffix in (".jsonl", ".rejected.jsonl"):
            (raw_dir / f"physics-{b}{suffix}").unlink(missing_ok=True)
    save_json(site / "data" / "id_map.json", {b: {o: n for o, n in m.items() if o != n} for b, m in maps.items()})
    print("done: now run  python scripts/derive_tags.py")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    apply(SITE, ROOT / "tagging" / "raw", args.dry_run)


if __name__ == "__main__":
    main()
