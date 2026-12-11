"""Read scanned IB papers (the 1999 papers have no text layer) with Claude vision, one page per request.

For every page of the chosen question papers and their mark schemes it asks the model for the page as structured JSON:
the question label, the full question text (equations as LaTeX), the marks, and for every figure its position on the page
plus a detailed written description. The raw answers are saved, untouched, in tagging/scan/<file id>.json so that nothing
here ever has to be paid for twice; scripts/ingest_ib_scan.py turns them into questions and crops the figures (no AI).

Why one page per request: the pages are separate scans, a question may continue over several pages, and a failed page
can then be re-read alone. Pages already in the JSON are skipped, so re-running only reads what is missing.

Usage: python scripts/scan_read.py --pdf input/*.pdf --only ibphys_sl_1999may_qp_p2 [--with-ms] [--dry-run]
Needs CLAUDE_API_KEY (a GitHub secret, so run it through the workflow "10. Read scanned papers").
"""
import argparse
import concurrent.futures as cf
import io
import json
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from ingest_ib import find_files, open_pdfs  # noqa: E402

OUT = ROOT / "tagging" / "scan"
EDGE = 1568                      # longest side sent to the model, in pixels (about 1,900 input tokens a page)
PRICE_IN, PRICE_OUT = 2.0, 10.0  # US$ per million tokens (Sonnet)

PROMPT = """This is one scanned page from an IB Diploma Physics examination (1999). Transcribe it as JSON, nothing else.

Page kinds: "question" (exam questions), "markscheme" (the marking scheme), "cover" (cover, instructions, data booklet,
formulae, blank, section divider) or "other".

Return {"kind": ..., "paper_code": the code in the page header such as "M99/430/S(2)", "page_no": printed page number or null,
"items": [...]}. Each item is one question (or one continuation of a question from the previous page):
  "label": the question's label exactly as printed, e.g. "A2", "B1", "C3" or "17" (the bold number/letter at the left
           margin). Use "" when the item is the top of the page continuing a question from the previous page.
  "top", "bottom": where the item starts and ends, as fractions of the page height (0 = top edge, 1 = bottom edge),
           covering the question text, its figures and its answer lines, but NOT the page header or the footer
           ("Turn over", "(This question continues...)" or the printer's number such as 229-236).
  "text": the full text of the item in Markdown. Keep part labels on their own lines in the form "(a)", "(b)(i)". Put every
          equation, symbol, unit and number in LaTeX between $ signs (for example $3.0\\times10^{8}\\ \\mathrm{m\\,s^{-1}}$).
          Write a figure as a line "[Figure F1]" at the place it appears. Mark allocations like [3] are NOT part of the
          text: give them in "marks". Leave out the dotted answer lines. Multiple choice: write the stem, then the options
          as lines "A. ...", "B. ..." (a figure used as an option is "A. [Figure F2]").
  "marks": a list of [part label, marks] pairs for each printed mark allocation, e.g. [["(a)", 2], ["(b)(i)", 3]].
           Empty if none.
  "figures": for every diagram, graph, circuit, table drawn as a picture, or photograph in the item:
       {"id": "F1" (unique on this page), "kind": one of "graph", "circuit", "ray-diagram", "force-diagram",
        "apparatus", "wave-diagram", "field-diagram", "table", "photo", "other",
        "top", "bottom", "left", "right": its box as fractions of the page (include axis labels, captions and option
        letters that belong to it, but not the question text),
        "description": a description complete enough for someone who cannot see it to answer the question: every label,
        value, unit, axis range, the shape and key points of curves, positions and directions. Say what is drawn, do not
        interpret beyond what is printed.}
  Plain tables of numbers that are typed should go in "text" as Markdown tables rather than figures.

For a MARK SCHEME page, "items" are the answers instead: "label" is the question label printed at the left ("B1" or "A2";
if two numbers are printed, e.g. "B1. 1.", use the first), "text" the full scheme text in Markdown with LaTeX, "marks" the
mark allocations printed at the right, and "figures" as above if the scheme has a drawing. For a MULTIPLE CHOICE answer
key use items {"label": "1", "text": "C"} for each row, in order.

Be exact: copy the wording, numbers and units as printed even if odd. If something is illegible write [illegible] rather
than guessing. Output only the JSON object."""


def page_png(page, edge=EDGE):
    scale = edge / max(page.rect.width, page.rect.height)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), colorspace=pymupdf.csGRAY)
    return pix.tobytes("png")


def read_page(client, model, png, usage):
    import base64
    b64 = base64.standard_b64encode(png).decode("ascii")
    msg = client.messages.create(
        model=model, max_tokens=8000, output_config={"effort": "low"},
        messages=[{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64}},
            {"type": "text", "text": PROMPT}]}])
    usage["in"] += msg.usage.input_tokens
    usage["out"] += msg.usage.output_tokens
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("no JSON in the answer: " + text[:200])
    return json.loads(m[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", required=True, nargs="+")
    ap.add_argument("--only", required=True, help="file id prefix, e.g. ibphys_sl_1999may_qp_p2 or ibphys_sl_1999 (all of them)")
    ap.add_argument("--with-ms", action="store_true", help="also read the matching mark schemes")
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    def want(fid):
        ids = {fid, fid.replace("_ms_", "_qp_")}
        return any(i.startswith(args.only) for i in ids) and (args.with_ms or "_qp_" in fid)

    doc = open_pdfs(args.pdf, want)
    files = find_files(doc)
    todo = []
    OUT.mkdir(parents=True, exist_ok=True)
    for fid, (a, b) in sorted(files.items()):
        if not want(fid):
            continue
        path = OUT / f"{fid}.json"
        saved = json.loads(path.read_text()) if path.exists() else {}
        for k, pno in enumerate(range(a, b + 1), 1):
            if str(k) not in saved:
                todo.append((fid, k, pno))
    n_in = 2000
    est = len(todo) * (n_in * PRICE_IN + 1300 * PRICE_OUT) / 1e6
    print(f"{len(todo)} pages to read, estimated cost about US${est:.2f}")
    if args.dry_run or not todo:
        return
    from tag_claude import make_client
    client = make_client()
    usage = {"in": 0, "out": 0}
    results, failed = {}, []

    def job(t):
        fid, k, pno = t
        for attempt in range(2):
            try:
                return t, read_page(client, args.model, page_png(doc[pno]), usage)
            except Exception as e:  # noqa: BLE001
                err = e
        return t, err

    with cf.ThreadPoolExecutor(args.workers) as ex:
        for t, res in ex.map(job, todo):
            if isinstance(res, Exception):
                failed.append((t[0], t[1], str(res)[:150]))
            else:
                results.setdefault(t[0], {})[str(t[1])] = res
    for fid, pages in results.items():
        path = OUT / f"{fid}.json"
        saved = json.loads(path.read_text()) if path.exists() else {}
        saved.update(pages)
        path.write_text(json.dumps(dict(sorted(saved.items(), key=lambda kv: int(kv[0]))), ensure_ascii=False, indent=0))
    cost = (usage["in"] * PRICE_IN + usage["out"] * PRICE_OUT) / 1e6
    print(f"read {sum(len(v) for v in results.values())} pages, {len(failed)} failed, "
          f"tokens in {usage['in']:,} out {usage['out']:,}, cost US${cost:.2f}")
    for f in failed:
        print("  !", *f)


if __name__ == "__main__":
    main()
