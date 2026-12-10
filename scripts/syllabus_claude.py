"""Read the IB subject guide (input/syllabus.pdf) into learning objectives with Claude instead of Gemini.

Writes the same file as `tag.py --syllabus-only` (site/data/syllabus.json), so both taggers can use it. One request
per Theme (A to E): the whole guide is sent each time, but the PDF is marked for "prompt caching" (the API keeps
it for a few minutes, so Themes 2 to 5 pay about a tenth of the input price). Progress is saved after every Theme,
and a re-run skips Themes already done.

  CLAUDE_API_KEY=... python scripts/syllabus_claude.py
  python scripts/syllabus_claude.py --dry-run     # show the size and estimated cost, send nothing
  python scripts/syllabus_claude.py --redo        # read it again from scratch

The PDF must have at most 100 pages (an API limit); the current guide has 84.
"""
import argparse
import base64
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, bank_paths, get_bank, load_config, load_json, parse_json_text, save_json  # noqa: E402
from tag import CONTEXT, SYLLABUS_PROMPT, add_objectives, now  # noqa: E402
from tag_claude import make_client, settings  # noqa: E402

MAX_PAGES = 100
PDF_TOKENS_PER_PAGE = 2500          # rough, for the estimate only


def page_count(pdf):
    import fitz                      # PyMuPDF, already in requirements.txt
    with fitz.open(str(pdf)) as doc:
        return doc.page_count


def ask(client, model, effort, pdf_block, prompt, max_tokens=16000):
    msg = client.messages.create(
        model=model, max_tokens=max_tokens, output_config={"effort": effort},
        messages=[{"role": "user", "content": [pdf_block, {"type": "text", "text": prompt}]}])
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    return parse_json_text(text), msg.usage


def estimate(cfg, pages, themes):
    cs = settings(cfg)
    p = cs["prices"]
    first = pages * PDF_TOKENS_PER_PAGE
    inp = first * 1.25 + (themes - 1) * first * 0.1          # one cache write, then cheap reads
    out = themes * 3000
    return (inp * p["input"] * 2 + out * p["output"] * 2) / 1e6   # prices are at batch (half) price; this is not batch


def build(client, cfg, bank, path, redo=False):
    pdf = ROOT / bank["syllabus"]["pdf"]
    if not pdf.exists():
        sys.exit(f"No syllabus PDF at {bank['syllabus']['pdf']}.")
    chapters, sections = bank["syllabus"]["chapters"], bank["syllabus"]["sections"]
    data = {"objectives": [], "chapters_done": []} if redo else load_json(path, {"objectives": [], "chapters_done": []})
    cs = settings(cfg)
    block = {"type": "document", "cache_control": {"type": "ephemeral"},
             "source": {"type": "base64", "media_type": "application/pdf",
                        "data": base64.standard_b64encode(pdf.read_bytes()).decode()}}
    for ch in chapters:
        if ch["num"] in data["chapters_done"]:
            continue
        secs = [s for s in sections if s["code"].split(".")[0] == str(ch["num"])]
        prompt = SYLLABUS_PROMPT.format(subject=bank["subject_name"], context=CONTEXT, num=ch["num"],
                                        title=ch["title"],
                                        sections="\n".join(f'{s["code"]} {s["title"]}' for s in secs))
        print(f"Reading Theme {ch['num']} {ch['title']}")
        try:
            result, usage = ask(client, cs["model"], cs["effort"], block, prompt)
        except Exception as e:                          # malformed JSON, overloaded: try again on the next run
            print(f"  failed ({type(e).__name__}: {str(e)[:150]}) - will retry next run")
            continue
        added = add_objectives(data, result, {s["code"] for s in secs})
        if not added:
            print("  no valid objectives returned - will retry next run")
            continue
        data["chapters_done"].append(ch["num"])
        data["generated"] = now()
        data["read_by"] = cs["model"]
        save_json(path, data)
        print(f"  {added} objectives (input tokens {usage.input_tokens}, cached read "
              f"{getattr(usage, 'cache_read_input_tokens', 0)}, output {usage.output_tokens})")
    data["complete"] = all(ch["num"] in data["chapters_done"] for ch in chapters)
    save_json(path, data)
    n = {c["num"]: sum(1 for o in data["objectives"] if o["section"].startswith(f"{c['num']}.")) for c in chapters}
    print("Objectives per Theme:", n, "| complete" if data["complete"] else "| NOT complete: run again")
    return data


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", default="physics-p1a", help="any bank of the subject (they share one syllabus)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--redo", action="store_true")
    args = ap.parse_args()
    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    pdf = ROOT / bank["syllabus"]["pdf"]
    pages = page_count(pdf)
    print(f"{pdf.name}: {pages} pages; about US${estimate(cfg, pages, len(bank['syllabus']['chapters'])):.2f} estimated")
    if pages > MAX_PAGES:
        sys.exit(f"{pages} pages is over the API's {MAX_PAGES}-page limit; split the PDF first.")
    if args.dry_run:
        return
    build(make_client(), cfg, bank, bank_paths(cfg, bank["id"])["syllabus"], redo=args.redo)


if __name__ == "__main__":
    main()
