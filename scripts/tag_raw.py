"""Raw tagging with Claude (see PLAN-TAGGING.md and scripts/raw_tags.py).

The pilot sends a small, evenly spread sample of questions (across banks and years) to Claude one request at a
time, saves the answers to tagging/raw/<bank>.jsonl (kept verbatim), and writes tagging/pilot-review.md so a teacher
can read the tags next to the questions before the full run is paid for.

  CLAUDE_API_KEY=... python scripts/tag_raw.py pilot --count 30
  python scripts/tag_raw.py pilot --dry-run          # which questions, and the estimated cost; sends nothing
  python scripts/tag_raw.py review                   # rebuild the review file from what is saved

The current guide's objectives come from site/data/syllabus.json (workflow 2a).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import raw_tags  # noqa: E402
from common import ROOT, SITE, bank_paths, get_bank, iter_banks, load_config, load_json, parse_json_text  # noqa: E402
from derive_tags import load_mapping, era_of, question_year  # noqa: E402
from tag import now  # noqa: E402
from tag_claude import image_block, image_tokens, make_client, settings  # noqa: E402

PER_REQUEST = 3
SHARE = {"p1a": 5, "p1": 8, "p1b": 3, "p2": 7, "p3": 7}      # pilot mix, scaled to --count
GUIDE_TEXT = {"guide2025": "the CURRENT guide (first assessment 2025), Themes A-E",
              "guide2016": "the guide for exams 2016-2024 (topics 1-12 and options A-D)"}
MAX_EDGE = {"mcq": 0, "structured": 1200}


def ib_code(code):
    """syllabus.json code '1.2.3' (or '1.2.3h') -> the IB's 'A.2.3'."""
    parts = code.rstrip("h").split(".")
    return ".".join([chr(64 + int(parts[0]))] + parts[1:])


def objectives_text(syllabus):
    lines = [f'{ib_code(o["code"])} [{o["level"].upper()}] {o["text"]}' for o in syllabus.get("objectives", [])]
    return "\n".join(lines)


def old_topics_text(mapping):
    return "\n".join(f"{k}: {v}" for k, v in mapping["old_topics"].items())


def pick(questions, n):
    """n questions spread evenly across the bank's years (a deterministic sample)."""
    ordered = sorted(questions, key=lambda q: (question_year(q) or 0, q["id"]))
    if n >= len(ordered):
        return ordered
    step = len(ordered) / n
    return [ordered[int(i * step + step / 2)] for i in range(n)]


def guides_for(qs, mapping):
    eras = {era_of(question_year(q), mapping) for q in qs}
    return {g: GUIDE_TEXT.get(g, g) for g in ["guide2025"] + sorted(e for e in eras if e and e != "guide2025")}


def request_content(bank, qs, mapping, syllabus):
    """The message content (text and image blocks) for one request, and its estimated input tokens."""
    kind = bank["kind"]
    guides = guides_for(qs, mapping)
    head = raw_tags.instructions(guides, era_note="Question ids and the year each was set are given before its images.")
    head += "\n\nObjectives of the current guide ([SL] standard level, [HL] additional higher level):\n"
    head += objectives_text(syllabus)
    if len(guides) > 1:
        head += "\n\nTopics of the older guide (core 1-8, additional higher level 9-12, options A-D):\n"
        head += old_topics_text(mapping)
    content, tokens = [{"type": "text", "text": head}], len(head) // 4
    for q in qs:
        ref = (q.get("refs") or [{}])[0]
        label = (f'Question id "{q["id"]}" - set in {ref.get("year")} {ref.get("session", "")}, '
                 f'level {"/".join(x.upper() for x in q.get("levels", []))}, paper {ref.get("component")}')
        if kind == "mcq":
            label += f', correct answer {q.get("answer")}'
        else:
            label += f', {q.get("total")} marks in all'
            if q.get("option"):
                label += f', option {q["option"]}'
        content.append({"type": "text", "text": label})
        pages = q.get("pages") or [{"image": q["image"]}]
        for i, pg in enumerate(pages):
            block, size = image_block(SITE / pg["image"], MAX_EDGE[kind])
            content += [{"type": "text", "text": f"Question page {i + 1}:"}, block]
            tokens += image_tokens(*size)
        for i, pg in enumerate(q.get("ms") or []):
            block, size = image_block(SITE / pg["image"], MAX_EDGE[kind])
            content += [{"type": "text", "text": f"Mark scheme page {i + 1}:"}, block]
            tokens += image_tokens(*size)
    return content, tokens


def ask(client, cs, content):
    msg = client.messages.create(
        model=cs["model"], max_tokens=cs["max_tokens"], output_config={"effort": cs["effort"]},
        messages=[{"role": "user", "content": content}])
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    return text, msg.usage


def save_answer(bank, qs, text, model, fingerprint):
    """Validate and store each question's answer. Returns {id: reason} for the ones rejected."""
    try:
        result = parse_json_text(text)
    except ValueError as e:
        return {q["id"]: f"response was not JSON: {e}" for q in qs}
    if isinstance(result, dict):
        result = result.get("results")
    by_id = {str(r.get("id")): r for r in result or [] if isinstance(r, dict)}
    failed = {}
    for q in qs:
        item = by_id.get(q["id"])
        rec, why = raw_tags.validate_raw(item, bank["kind"]) if item else (None, "no answer for this question")
        if rec is None:
            failed[q["id"]] = why
            if item:
                raw_tags.append_rejected(bank["id"], q["id"], why, item)
            continue
        raw_tags.append_raw(bank["id"], q["id"], rec, model=model, syllabus_fingerprint=fingerprint,
                            raw_answer=item, now=now())
    return failed


def review_markdown(cfg, banks, mapping):
    out = ["# Pilot review: raw tags", "",
           "Read each tag next to its question (images are in `site/`). Things to judge: are the concepts the right",
           "size, are the links to the current guide sensible, would the currency rating (see `derive_tags.py`) be",
           "right, and are the part marks correct?", ""]
    import derive_tags
    for bank in banks:
        raws = raw_tags.load_raw(bank["id"])
        if not raws:
            continue
        qs = {q["id"]: q for q in load_json(bank_paths(cfg, bank["id"])["questions"])["questions"]}
        out += [f"## {bank['id']} ({len(raws)} questions)", ""]
        for qid, rec in raws.items():
            q, t = qs.get(qid, {}), rec["tags"]
            label, share, why = derive_tags.currency(t, mapping)
            ref = (q.get("refs") or [{}])[0]
            img = (q.get("pages") or [{"image": q.get("image")}])[0]["image"]
            out += [f"### {qid} - {ref.get('year')} {ref.get('session', '')} {'/'.join(q.get('levels', []))}",
                    f"Image: `site/{img}` | difficulty {t['difficulty']} | **{label}** ({share}): {why}",
                    f"- Summary: {t['summary']}",
                    f"- Concepts: {', '.join(t['concepts'])}",
                    f"- Context: {t['context'] or '-'} | maths: {', '.join(t['maths']) or '-'} | "
                    f"formulas: {'; '.join(t['formulas']) or '-'}"]
            for g, ls in t["links"].items():
                out.append(f"- {g}: " + ", ".join(f"{l['code']} ({l['coverage']}, {l['confidence']})" for l in ls))
            for p in t["parts"]:
                cur = ", ".join(f"{l['code']}/{l['coverage']}"
                                for l in p["links"].get(mapping["current_guide"], []))
                out.append(f"  - part {p['label']} [{p['marks']}] {p['command_term']}: {', '.join(p['concepts'])}"
                           f" -> {cur or 'no current link'}")
            if t["syllabus_notes"]:
                out.append(f"- Notes: {t['syllabus_notes']}")
            out.append("")
    return "\n".join(out)


def pilot(args):
    cfg, mapping = load_config(), load_mapping()
    cs = settings(cfg)
    syllabus = load_json(bank_paths(cfg, "physics-p1a")["syllabus"])
    if not syllabus or not syllabus.get("complete"):
        sys.exit("The syllabus has not been read yet: run workflow 2a first.")
    scale = args.count / sum(SHARE.values())
    jobs, tokens = [], 0
    for bank_id, bank in iter_banks(cfg):
        short = bank_id.split("-", 1)[1]
        data = load_json(bank_paths(cfg, bank_id)["questions"])
        done = raw_tags.load_raw(bank_id)
        every = (data or {}).get("questions", [])
        # The same sample every time, so a re-run only redoes the ones that were rejected or failed.
        qs = [q for q in pick(every, max(1, round(SHARE.get(short, 3) * scale))) if q["id"] not in done] if every else []
        for i in range(0, len(qs), PER_REQUEST):
            content, tk = request_content(bank, qs[i:i + PER_REQUEST], mapping, syllabus)
            jobs.append((bank, qs[i:i + PER_REQUEST], content))
            tokens += tk
    p = cs["prices"]                                  # batch prices; this run is not batch, so double them
    cost = (tokens * p["input"] + len(jobs) * cs["output_tokens_per_question"] * PER_REQUEST * p["output"]) * 2 / 1e6
    print(f"{sum(len(j[1]) for j in jobs)} questions in {len(jobs)} requests, about {tokens:,} input tokens, "
          f"estimated US${cost:.2f}")
    if args.dry_run:
        for bank, qs, _ in jobs:
            print(" ", bank["id"], [q["id"] for q in qs])
        return
    if cost > args.max_usd:
        sys.exit(f"Estimate is above --max-usd {args.max_usd}; nothing sent.")
    client = make_client()
    fp = raw_tags.fingerprint(ROOT / "input" / "syllabus.pdf")
    bad = {}
    for bank, qs, content in jobs:
        try:
            text, usage = ask(client, cs, content)
        except Exception as e:
            print(f"  {bank['id']} request failed: {type(e).__name__}: {str(e)[:150]}")
            continue
        failed = save_answer(bank, qs, text, cs["model"], fp)
        bad.update(failed)
        print(f"  {bank['id']} {[q['id'] for q in qs]}: {len(qs) - len(failed)} saved "
              f"(in {usage.input_tokens}, out {usage.output_tokens})")
    for qid, why in bad.items():
        print(f"  REJECTED {qid}: {why}")
    review(args)


def review(args):
    cfg, mapping = load_config(), load_mapping()
    banks = [b for _, b in iter_banks(cfg)]
    path = ROOT / "tagging" / "pilot-review.md"
    path.write_text(review_markdown(cfg, banks, mapping), encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pilot")
    p.add_argument("--count", type=int, default=30)
    p.add_argument("--max-usd", type=float, default=10)
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(fn=pilot)
    r = sub.add_parser("review")
    r.set_defaults(fn=review)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
