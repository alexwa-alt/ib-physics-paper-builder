"""Raw tagging with Claude (see PLAN-TAGGING.md and scripts/raw_tags.py).

The pilot sends a small, evenly spread sample of questions (across banks and years) to Claude one request at a
time, saves the answers to tagging/raw/<bank>.jsonl (kept verbatim), and writes tagging/pilot-review.md so a teacher
can read the tags next to the questions before the full run is paid for.

  CLAUDE_API_KEY=... python scripts/tag_raw.py pilot --count 30
  python scripts/tag_raw.py pilot --tag haiku-low --model claude-haiku-5-5 --effort low --no-markscheme
                                                      # an experiment: saved apart in tagging/experiments/haiku-low
  python scripts/tag_raw.py compare haiku-low         # how closely it agrees with the saved baseline
  python scripts/tag_raw.py submit --dry-run          # the full run: Message Batches API (half price); then wait, apply
  python scripts/tag_raw.py pilot --dry-run          # which questions, and the estimated cost; sends nothing
  python scripts/tag_raw.py review                   # rebuild the review file from what is saved

The current guide's objectives come from site/data/syllabus.json (workflow 2a).
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import raw_tags  # noqa: E402
from common import ROOT, SITE, bank_paths, get_bank, iter_banks, load_config, load_json, parse_json_text  # noqa: E402
from derive_tags import load_mapping, era_of, question_year  # noqa: E402
from tag import now  # noqa: E402
from tag_claude import gh_output, image_block, image_tokens, make_client, split_by_size  # noqa: E402

PER_REQUEST = 3      # the pilot's request size (the full run uses raw_tagging.per_request in config.yaml)
SHARE = {"p1a": 13, "p1b": 6, "p2": 14}      # pilot mix, scaled to --count
GUIDE_TEXT = {"guide2025": "the CURRENT guide (first assessment 2025), Themes A-E",
              "guide2016": "the guide for exams 2016-2024 (topics 1-12 and options A-D)"}
MAX_EDGE = {"mcq": 0, "structured": 1200}


def raw_settings(cfg, **overrides):
    """config.yaml `raw_tagging:` plus command-line overrides (None means no override)."""
    rs = {"model": "claude-sonnet-5-5", "effort": "medium", "max_tokens": 16000, "markscheme_pages": True,
          "per_request": {"mcq": 8, "structured": 3}, "cache_ttl": "1h", "max_usd": 40,
          "lean": False, "max_edge": {"mcq": 0, "structured": 1200},
          "prices": {"input": 1.0, "output": 5.0, "cache_read": 0.05, "cache_write": 1.25}}
    rs.update(cfg.get("raw_tagging") or {})
    rs.update({k: v for k, v in overrides.items() if v is not None})
    if overrides.get("model") or overrides.get("effort"):
        rs.pop("by_kind", None)                         # a command-line choice applies to every bank
    return rs


def cli_overrides(args):
    """Command-line switches that change the settings: --no-markscheme, --lean, --edge N (structured page size)."""
    o = {}
    if getattr(args, "no_markscheme", False):
        o["markscheme_pages"] = False
    if getattr(args, "lean", False):
        o["lean"] = True
    if getattr(args, "edge", None):
        o["max_edge"] = {"mcq": 0, "structured": args.edge}
    return o


def for_kind(rs, kind):
    """rs with the model / effort chosen for this kind of bank (config.yaml raw_tagging.by_kind), if any."""
    return {**rs, **(rs.get("by_kind") or {}).get(kind, {})}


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
    """Always every guide, so the instructions are identical in every request and can be cached."""
    return {g: GUIDE_TEXT.get(g, g) for g in ("guide2025", "guide2016")}


def static_head(mapping, syllabus, lean=False):
    """The text that is the same in every request: instructions, current objectives, old topics."""
    head = raw_tags.instructions(guides_for(None, mapping),
                                 era_note="Question ids and the year each was set are given before its images.", lean=lean)
    head += "\n\nObjectives of the current guide ([SL] standard level, [HL] additional higher level):\n"
    head += objectives_text(syllabus)
    head += "\n\nTopics of the older guide (core 1-8, additional higher level 9-12, options A-D):\n"
    head += old_topics_text(mapping)
    return head


MAX_SIDE = 7000


def image_part(path, edge, dry):
    """(content blocks, tokens). In a dry run the image is only measured, not read and encoded."""
    if not dry:
        block, size = image_block(path, edge or MAX_SIDE)      # the API refuses anything over 8,000 px a side
        return [block], image_tokens(*size)
    from PIL import Image
    with Image.open(path) as im:
        w, h = im.size
    if edge and max(w, h) > edge:
        scale = edge / max(w, h)
        w, h = int(w * scale), int(h * scale)
    return [], image_tokens(w, h)


def request_content(bank, qs, mapping, syllabus, rs=None, dry=False):
    """The message content (text and image blocks) for one request, and its estimated input tokens.
    The shared head comes first and carries the cache marker; everything after it changes per request."""
    rs = rs or raw_settings({})
    kind = bank["kind"]
    head = static_head(mapping, syllabus, rs["lean"])
    edge_for = rs["max_edge"]
    content = [{"type": "text", "text": head, "cache_control": {"type": "ephemeral", "ttl": rs["cache_ttl"]}}]
    tokens = len(head) // 4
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
            blocks, tk = image_part(SITE / pg["image"], edge_for[kind], dry)
            content += [{"type": "text", "text": f"Question page {i + 1}:"}] + blocks
            tokens += tk
        for i, pg in enumerate(q.get("ms") or [] if rs["markscheme_pages"] else []):
            blocks, tk = image_part(SITE / pg["image"], edge_for[kind], dry)
            content += [{"type": "text", "text": f"Mark scheme page {i + 1}:"}] + blocks
            tokens += tk
    return content, tokens


def ask(client, rs, content):
    msg = client.messages.create(
        model=rs["model"], max_tokens=rs["max_tokens"], output_config={"effort": rs["effort"]},
        messages=[{"role": "user", "content": content}])
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    return text, usage_dict(msg.usage)


def usage_dict(u, n=1):
    return {"in": getattr(u, "input_tokens", 0) or 0, "out": getattr(u, "output_tokens", 0) or 0,
            "cache_read": getattr(u, "cache_read_input_tokens", 0) or 0,
            "cache_write": getattr(u, "cache_creation_input_tokens", 0) or 0, "n": n}


def cost_usd(u, prices, batch=True):
    """Dollars for a usage dict. `prices` are batch prices; a normal (non-batch) request costs double."""
    c = (u["in"] * prices["input"] + u["out"] * prices["output"] + u["cache_read"] * prices["cache_read"]
         + u["cache_write"] * prices["cache_write"]) / 1e6
    return c if batch else c * 2


def save_answer(bank, qs, text, model, fingerprint, usage=None, variant="full"):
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
                            raw_answer=item, now=now(), usage=dict(usage, n=len(qs)) if usage else None, variant=variant)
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


def use_experiment(tag):
    """Send everything an experiment writes to tagging/experiments/<tag>/ so the baseline is never touched."""
    if not tag:
        return ROOT / "tagging" / "pilot-review.md"
    base = ROOT / "tagging" / "experiments" / tag
    raw_tags.RAW_DIR = base / "raw"
    return base / "review.md"


def pilot(args):
    cfg, mapping = load_config(), load_mapping()
    rs = raw_settings(cfg, model=args.model, effort=args.effort, **cli_overrides(args))
    review_path = use_experiment(args.tag)
    syllabus = load_json(bank_paths(cfg, "physics-p1a")["syllabus"])
    if not syllabus or not syllabus.get("complete"):
        sys.exit("The syllabus has not been read yet: run workflow 2a first.")
    scale = args.count / sum(SHARE.values())
    jobs, tokens = [], 0
    for bank_id, bank in iter_banks(cfg):
        short = bank_id.split("-", 1)[1]
        if getattr(args, "kind", None) and bank["kind"] != args.kind:
            continue
        data = load_json(bank_paths(cfg, bank_id)["questions"])
        done = raw_tags.load_raw(bank_id)
        every = (data or {}).get("questions", [])
        # The same sample every time, so a re-run only redoes the ones that were rejected or failed.
        qs = [q for q in pick(every, max(1, round(SHARE.get(short, 3) * scale))) if q["id"] not in done] if every else []
        for i in range(0, len(qs), PER_REQUEST):
            content, tk = request_content(bank, qs[i:i + PER_REQUEST], mapping, syllabus, rs, dry=args.dry_run)
            jobs.append((bank, qs[i:i + PER_REQUEST], content))
            tokens += tk
    n = sum(len(j[1]) for j in jobs)
    out_est = sum(len(j[1]) * out_per_q(rs, j[0]["kind"]) for j in jobs)
    cost = cost_usd({"in": tokens, "out": out_est, "cache_read": 0, "cache_write": 0}, rs_prices(rs), batch=False)
    print(f"{n} questions in {len(jobs)} requests with {rs['model']} at effort {rs['effort']}"
          f"{'' if rs['markscheme_pages'] else ', no mark-scheme pages'}: about {tokens:,} input tokens, "
          f"estimated US${cost:.2f} (normal, not batch, prices)")
    if args.dry_run:
        return
    if cost > args.max_usd:
        sys.exit(f"Estimate is above --max-usd {args.max_usd}; nothing sent.")
    client = make_client()
    fp = raw_tags.fingerprint(ROOT / "input" / "syllabus.pdf")
    bad, total = {}, {"in": 0, "out": 0, "cache_read": 0, "cache_write": 0}
    for bank, qs, content in jobs:
        try:
            text, usage = ask(client, rs, content)
        except Exception as e:
            print(f"  {bank['id']} request failed: {type(e).__name__}: {str(e)[:150]}")
            continue
        failed = save_answer(bank, qs, text, rs["model"], fp, usage, "lean" if rs["lean"] else "full")
        bad.update(failed)
        for k in total:
            total[k] += usage[k]
        print(f"  {bank['id']} {[q['id'] for q in qs]}: {len(qs) - len(failed)} saved "
              f"(in {usage['in']}, cache read {usage['cache_read']}, out {usage['out']})")
    for qid, why in bad.items():
        print(f"  REJECTED {qid}: {why}")
    print(f"Actual: {total} = US${cost_usd(total, rs_prices(rs), batch=False):.3f} at normal prices")
    review(args, review_path)


# Output tokens per question by (model, effort) and kind, measured on the 30-question pilot (thinking included).
OUT_TABLE = {("claude-sonnet-5-5", "medium"): {"mcq": 500, "structured": 1600},
             ("claude-sonnet-5-5", "low"): {"mcq": 471, "structured": 1248},
             ("claude-haiku-5-5", "low"): {"mcq": 1162, "structured": 2702},
             ("claude-haiku-5-5", "medium"): {"mcq": 1357, "structured": 3496}}
# The same with the lean prompt (--lean / raw_tagging.lean): about 25-30% fewer output tokens.
OUT_LEAN = {("claude-sonnet-5-5", "low"): {"mcq": 400, "structured": 878},
            ("claude-haiku-5-5", "low"): {"mcq": 875, "structured": 2000}}


def out_per_q(rs, kind):
    r = for_kind(rs, kind)
    key = (r["model"], r["effort"])
    table = OUT_LEAN if rs["lean"] and key in OUT_LEAN else OUT_TABLE
    return table.get(key, OUT_TABLE[("claude-sonnet-5-5", "medium")])[kind]


def rs_prices(rs):
    """Prices for rs['model'] (batch price, per million tokens): config.yaml prices, scaled for other models."""
    p = dict(rs["prices"])
    factor = MODEL_PRICE_FACTOR.get(rs["model"], 1.0)
    return {k: v * factor for k, v in p.items()}


MODEL_PRICE_FACTOR = {"claude-sonnet-5-5": 1.0, "claude-haiku-5-5": 0.05, "claude-haiku-5-5-latest": 0.05}     # Haiku 5.5 is $0.10/$0.50 vs $2/$10


def review(args, path=None):
    cfg, mapping = load_config(), load_mapping()
    banks = [b for _, b in iter_banks(cfg)]
    path = path or use_experiment(getattr(args, "tag", None))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(review_markdown(cfg, banks, mapping), encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)}")


# ------------------------------------------------------------------ comparing two runs
def _sections(t, guide="guide2025"):
    """Topic-level codes (A.2) of the current-guide links, question level and every part."""
    links = list(t["links"].get(guide, [])) + [l for p in t.get("parts", []) for l in p["links"].get(guide, [])]
    return {l["code"].rsplit(".", 1)[0] if l["code"].count(".") > 1 else l["code"]
            for l in links if l["coverage"] != "none"}


def agreement(a, b, mapping):
    """How closely two raw tag sets for the SAME question agree (each metric 0-1)."""
    import derive_tags
    ca, cb = set(a["concepts"]), set(b["concepts"])
    sa, sb = _sections(a), _sections(b)
    m = {"currency": float(derive_tags.currency(a, mapping)[0] == derive_tags.currency(b, mapping)[0]),
         "topic": float(bool(sa & sb)) if (sa or sb) else 1.0,
         "concepts": len(ca & cb) / len(ca | cb) if ca | cb else 1.0,
         "difficulty": float(abs(a["difficulty"] - b["difficulty"]) <= 0)}
    if a["parts"] or b["parts"]:
        ma, mb = [p["marks"] for p in a["parts"]], [p["marks"] for p in b["parts"]]
        m["part_marks"] = float(ma == mb)
    return m


def compare(args):
    """Compare an experiment with the baseline (tagging/raw) on the questions both have."""
    cfg, mapping = load_config(), load_mapping()
    exp_dir = ROOT / "tagging" / "experiments" / args.tag / "raw"
    base_dir = ROOT / "tagging" / "experiments" / args.baseline / "raw" if args.baseline else ROOT / "tagging" / "raw"
    rows, usage = {}, {"base": {"in": 0, "out": 0, "cache_read": 0, "cache_write": 0}, "exp": {"in": 0, "out": 0, "cache_read": 0, "cache_write": 0}}
    nq = 0
    for bank_id, bank in iter_banks(cfg):
        A = raw_tags.load_raw(bank_id, base_dir / f"{bank_id}.jsonl")
        B = raw_tags.load_raw(bank_id, exp_dir / f"{bank_id}.jsonl")
        for qid in sorted(set(A) & set(B)):
            nq += 1
            for k, v in agreement(A[qid]["tags"], B[qid]["tags"], mapping).items():
                rows.setdefault((bank["kind"], k), []).append(v)
            for key, rec in (("base", A[qid]), ("exp", B[qid])):
                u = rec.get("usage")
                if u:
                    for k in usage[key]:
                        usage[key][k] += u[k] / max(1, u["n"])
    print(f"{nq} questions in both. Agreement with {args.baseline or 'the baseline'} (1.00 = identical):")
    for (kind, metric), vals in sorted(rows.items()):
        print(f"  {kind:10} {metric:11} {sum(vals) / len(vals):.2f}  (n={len(vals)})")
    if nq:
        print("Output tokens per question:", {k: round(v["out"] / nq) for k, v in usage.items()})


# ------------------------------------------------------------------ the full run (Message Batches API)
def short_of(bank_id):
    return bank_id.split("-", 1)[1]


def custom_id(bank, qs):
    """'p1_12-13-14': bank, then the question numbers (ids themselves are too long for the 64-character limit)."""
    prefix = bank.get("id_prefix", "q")
    return short_of(bank["id"]) + "_" + "-".join(q["id"][len(prefix):] for q in qs)


def decode_id(cid, cfg):
    short, nums = cid.split("_", 1)
    bank_id = f"physics-{short}"
    prefix = get_bank(cfg, bank_id).get("id_prefix", "q")
    return bank_id, [prefix + n for n in nums.split("-")]


def decode_groups(cid, cfg):
    """[(bank id, question ids in that bank, {id in the answer: current id})] for one request's custom id.
    A batch sent before the banks were merged names old ids (p3-1250); site/data/id_map.json says what they became."""
    short, nums = cid.split("_", 1)
    bank_id = f"physics-{short}"
    try:
        prefix = get_bank(cfg, bank_id).get("id_prefix", "q")
        ids = [prefix + n for n in nums.split("-")]
        return [(bank_id, ids, {})]
    except (SystemExit, KeyError, ValueError):
        pass
    id_map = load_json(SITE / "data" / "id_map.json") or {}
    groups = {}
    for n in nums.split("-"):
        old = f"{short}-{n}"
        new = (id_map.get(short) or {}).get(old)
        if new:
            g = groups.setdefault("physics-" + new.split("-")[0], ([], {}))
            if new not in g[0]:
                g[0].append(new)
            g[1][old] = new
    return [(b, ids, ren) for b, (ids, ren) in groups.items()]


def needs_work(bank, rec):
    """No raw record yet, or a multiple-choice record from before the `text` field existed (prompt version 1)."""
    return rec is None or (bank["kind"] == "mcq" and not rec["tags"].get("text"))


def build_full(cfg, mapping, rs, only=None, limit=None, dry=False, max_year=None):
    """[(bank, questions, request)] for every question with no raw record yet."""
    syllabus = load_json(bank_paths(cfg, "physics-p1a")["syllabus"])
    if not syllabus or not syllabus.get("complete"):
        sys.exit("The syllabus has not been read yet: run workflow 2a first.")
    jobs = []
    for bank_id, bank in iter_banks(cfg):
        if only and bank_id != only:
            continue
        done = raw_tags.load_raw(bank_id)
        todo = [q for q in (load_json(bank_paths(cfg, bank_id)["questions"]) or {}).get("questions", [])
                if needs_work(bank, done.get(q["id"])) and (not max_year or (question_year(q) or 0) <= max_year)]
        size = rs["per_request"][bank["kind"]]
        groups = [todo[i:i + size] for i in range(0, len(todo), size)]
        if limit:
            groups = groups[::max(1, len(groups) // limit)][:limit]
        for qs in groups:
            content, tokens = request_content(bank, qs, mapping, syllabus, rs, dry)
            kr = for_kind(rs, bank["kind"])
            jobs.append((bank, qs, tokens, {
                "custom_id": custom_id(bank, qs),
                "params": {"model": kr["model"], "max_tokens": kr["max_tokens"],
                           "output_config": {"effort": kr["effort"]},
                           "messages": [{"role": "user", "content": content}]}}))
    return jobs


def estimate_full(jobs, rs, head_tokens):
    """Dollars at batch prices, treating the shared head as one cache write then cache reads, per model."""
    total, by_model = 0.0, {}
    for model in {for_kind(rs, j[0]["kind"])["model"] for j in jobs}:
        mine = [j for j in jobs if for_kind(rs, j[0]["kind"])["model"] == model]
        m = dict(rs, model=model)
        body = sum(j[2] for j in mine) - head_tokens * len(mine)
        out = sum(len(j[1]) * out_per_q(rs, j[0]["kind"]) for j in mine)
        u = {"in": body, "out": out, "cache_read": head_tokens * max(0, len(mine) - 1), "cache_write": head_tokens}
        c = cost_usd(u, rs_prices(m))
        total += c
        by_model[model] = (c, u)
    return total, by_model


def submit(args):
    cfg, mapping = load_config(), load_mapping()
    rs = raw_settings(cfg, model=args.model, effort=args.effort, **cli_overrides(args))
    syllabus = load_json(bank_paths(cfg, "physics-p1a")["syllabus"])
    jobs = build_full(cfg, mapping, rs, args.bank, args.limit, dry=args.dry_run, max_year=args.max_year)
    if not jobs:
        print("Nothing to tag: every question has raw tags.")
        gh_output(batch="")
        return
    head_tokens = len(static_head(mapping, syllabus, rs["lean"])) // 4
    cost, by_model = estimate_full(jobs, rs, head_tokens)
    by_bank = {}
    for bank, qs, tk, _ in jobs:
        by_bank.setdefault(bank["id"], [0, 0])
        by_bank[bank["id"]][0] += len(qs)
        by_bank[bank["id"]][1] += 1
    for b, (nq, nr) in by_bank.items():
        print(f"{b}: {nq} questions in {nr} requests")
    print(f"\nMark-scheme pages {'on' if rs['markscheme_pages'] else 'off'}; cached head {head_tokens:,} tokens.")
    for model, (c, u) in by_model.items():
        kinds = sorted({j[0]["kind"] for j in jobs if for_kind(rs, j[0]["kind"])["model"] == model})
        eff = {for_kind(rs, k)["effort"] for k in kinds}
        print(f"  {model} (effort {'/'.join(sorted(eff))}) for {'/'.join(kinds)}: US${c:.2f} "
              f"(~{(u['in'] + u['cache_read'] + u['cache_write']) / 1e6:.1f}M tokens in, {u['cache_read'] / 1e6:.1f}M of them cached reads; "
              f"~{u['out'] / 1e6:.1f}M out)")
    print(f"Estimated cost at batch prices: US${cost:.2f}")
    max_usd = args.max_usd if args.max_usd is not None else rs["max_usd"]
    if args.dry_run:
        print("Dry run: nothing sent.")
        return
    if cost > max_usd:
        sys.exit(f"The estimate is above the spending cap of ${max_usd}.")
    client = make_client()
    running = [b.id for b in client.messages.batches.list(limit=20) if b.processing_status in ("in_progress", "canceling")]
    if running and not args.force:
        sys.exit("A Claude batch is already being processed (" + ", ".join(running) + "); nothing sent.")
    ids = []
    for group in split_by_size([j[3] for j in jobs]):
        batch = client.messages.batches.create(requests=group)
        ids.append(batch.id)
        print(f"Sent batch {batch.id} ({len(group)} requests).")
    print(f"\nBatch id(s): {','.join(ids)}")
    gh_output(batch=",".join(ids))


def wait(args):
    client = make_client()
    ids = [i for i in args.batch.split(",") if i]
    deadline = time.time() + args.max_minutes * 60
    while True:
        states = [client.messages.batches.retrieve(i) for i in ids]
        left = sum(s.request_counts.processing for s in states)
        if all(s.processing_status == "ended" for s in states):
            print("All batches have finished.")
            gh_output(done="true")
            return
        if time.time() > deadline:
            print(f"Still working ({left} requests left); this job will hand over to a new one.")
            gh_output(done="false")
            return
        print(f"{time.strftime('%H:%M')} {left} requests still being processed", flush=True)
        time.sleep(60)


def apply(args):
    cfg = load_config()
    rs = raw_settings(cfg, model=args.model)
    client = make_client()
    fp = raw_tags.fingerprint(ROOT / "input" / "syllabus.pdf")
    total = {"in": 0, "out": 0, "cache_read": 0, "cache_write": 0}
    dollars = 0.0
    counts = {"saved": 0, "rejected": 0, "failed_requests": 0}
    banks, questions = {}, {}
    for batch_id in [i for i in args.batch.split(",") if i]:
        for item in client.messages.batches.results(batch_id):
            counted = False
            for bank_id, qids, rename in decode_groups(item.custom_id, cfg):
                if bank_id not in banks:
                    banks[bank_id] = get_bank(cfg, bank_id)
                    questions[bank_id] = {q["id"]: q for q in load_json(bank_paths(cfg, bank_id)["questions"])["questions"]}
                qs = [questions[bank_id][i] for i in qids if i in questions[bank_id]]
                done = raw_tags.load_raw(bank_id)
                qs = [q for q in qs if needs_work(banks[bank_id], done.get(q["id"]))]    # a re-collected batch never saves twice
                if not qs:
                    continue
                r = item.result
                if r.type != "succeeded":
                    counts["failed_requests"] += len(qs)
                    err = getattr(r, "error", None)
                    print(f"  request {item.custom_id[:60]} {r.type}: {str(getattr(err, 'error', err))[:300]}")
                    continue
                usage = usage_dict(r.message.usage)
                if not counted:
                    counted = True
                    for k in total:
                        total[k] += usage[k]
                    dollars += cost_usd(usage, rs_prices(dict(rs, model=r.message.model)))   # each request at its own model's price
                text = "".join(b.text for b in r.message.content if b.type == "text")
                for old, new in rename.items():
                    text = text.replace(f'"{old}"', f'"{new}"')
                failed = save_answer(banks[bank_id], qs, text, r.message.model, fp, usage, "lean" if rs["lean"] else "full")
                counts["saved"] += len(qs) - len(failed)
                counts["rejected"] += len(failed)
    print(f"Saved raw tags for {counts['saved']} questions; {counts['rejected']} answers failed the checks "
          f"(kept in tagging/raw/*.rejected.jsonl); {counts['failed_requests']} questions were in requests that failed.")
    print(f"Tokens: {total}  = US${dollars:.2f} at batch prices (each request priced for its own model)")
    n = counts["saved"] + counts["rejected"]
    if n:
        print(f"Per question: {total['out'] // n} output tokens.")
    review(args)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--model")
        p.add_argument("--effort", choices=["low", "medium", "high"])
        p.add_argument("--no-markscheme", action="store_true", help="do not send mark-scheme pages")
        p.add_argument("--lean", action="store_true", help="ask for a more compact answer (fewer output tokens)")
        p.add_argument("--edge", type=int, help="shrink structured-question pages to this many pixels (default 1200)")
        p.add_argument("--dry-run", action="store_true")

    p = sub.add_parser("pilot")
    common(p)
    p.add_argument("--count", type=int, default=30)
    p.add_argument("--max-usd", type=float, default=10)
    p.add_argument("--tag", help="save this run apart, in tagging/experiments/<tag>")
    p.add_argument("--kind", choices=["mcq", "structured"], help="only this kind of bank")
    p.set_defaults(fn=pilot)
    c = sub.add_parser("compare")
    c.add_argument("tag")
    c.add_argument("--baseline", help="another experiment's tag (default: the main pilot)")
    c.set_defaults(fn=compare)
    r = sub.add_parser("review")
    r.add_argument("--tag")
    r.set_defaults(fn=review)
    sm = sub.add_parser("submit")
    common(sm)
    sm.add_argument("--bank")
    sm.add_argument("--limit", type=int, help="a trial: only this many requests from each bank")
    sm.add_argument("--max-usd", type=float)
    sm.add_argument("--max-year", type=int, help="only questions set in this year or earlier")
    sm.add_argument("--force", action="store_true")
    sm.set_defaults(fn=submit)
    w = sub.add_parser("wait")
    w.add_argument("--batch", required=True)
    w.add_argument("--max-minutes", type=int, default=320)
    w.set_defaults(fn=wait)
    ap_ = sub.add_parser("apply")
    ap_.add_argument("--batch", required=True)
    ap_.add_argument("--model")
    ap_.set_defaults(fn=apply)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
