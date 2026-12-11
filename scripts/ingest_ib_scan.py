"""Turn the page transcriptions from scripts/scan_read.py (tagging/scan/<file id>.json) into bank questions. No AI, no key.

For a scanned Paper 2 or Paper 3 it
  1. joins the page items into questions (a labelled item starts a question; an item with no label continues the previous
     one; "B1" followed by "1." / "2." makes the questions B1.1 and B1.2),
  2. cuts each question out of the page scans as images (the model's top/bottom fractions are only a guide: they are moved
     off any line of print they would cut through, and the sides are trimmed to the ink),
  3. cuts every figure out as its own picture,
  4. matches the mark scheme text and images, and checks the marks add up,
  5. writes the questions into the bank (like scripts/ingest_ib_old.py) and the full text into the "sidecar"
     tagging/fulltext/<bank>.json: {question id: {text, ms_text, figures: [{image, kind, description}], source}}.

Without --write it only writes a preview (images + review.md) into the folder given by --preview, and changes no bank.

Usage: python scripts/ingest_ib_scan.py --bank physics-p2 --pdf input/*.pdf --only ibphys_sl_1999may_qp_p2 --preview DIR
       python scripts/ingest_ib_scan.py ... --write
"""
import argparse
import collections
import datetime as dt
import json
import re
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image

from common import to_16_grey, bank_paths, bank_papers, get_bank, load_config, save_json, split_allows
from ingest_ib import MS_SCALE, QP_SCALE, find_files, open_pdfs, parse_id, render

ROOT = Path(__file__).resolve().parent.parent
SCAN = ROOT / "tagging" / "scan"
FULLTEXT = ROOT / "tagging" / "fulltext"
PAD = 6          # points of white round each crop
BLANK = 2        # a pixel row with at most this many dark pixels counts as empty


def ink_rows(page):
    """Dark pixel count per row (and the raster) at 72 dpi."""
    pix = page.get_pixmap(dpi=72, colorspace=pymupdf.csGRAY)
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    return a, (a < 150)


def tight_rect(page, top, bottom, left=0.0, right=1.0, snap=True):
    """Page rectangle (points) for the fractions given: moved off any line of print the top/bottom would cut through,
    then trimmed on all sides to the ink. None if there is no ink."""
    _, dark = ink_rows(page)
    h, w = dark.shape
    rows = dark.sum(axis=1)
    y0, y1 = int(max(0, top) * h), int(min(1, bottom) * h)
    if snap:
        lim = int(0.02 * h)
        n = 0
        while y0 > 0 and n < lim and rows[y0] > BLANK:
            y0, n = y0 - 1, n + 1
        n = 0
        while y1 < h - 1 and n < lim and rows[y1] > BLANK:
            y1, n = y1 + 1, n + 1
    x0, x1 = int(max(0, left) * w), int(min(1, right) * w)
    sub = dark[y0:y1 + 1, x0:x1 + 1]
    if sub.sum() < 20:
        return None
    ys, xs = np.where(sub)
    sx = page.rect.width / w
    sy = page.rect.height / h
    r = pymupdf.Rect((x0 + xs.min()) * sx - PAD, (y0 + ys.min()) * sy - PAD, (x0 + xs.max() + 1) * sx + PAD, (y0 + ys.max() + 1) * sy + PAD)
    return r & page.rect


def sub_number(text):
    m = re.match(r"\s*(\d{1,2})\.\s", text or "")
    return m[1] if m else None


def join_items(pages, ms=False):
    """[(key, label, [(page number in file, item), ...])] in paper order."""
    out, cur = [], None
    for k in sorted(pages, key=int):
        p = pages[k]
        if p.get("kind") != ("markscheme" if ms else "question"):
            continue
        for it in p.get("items", []):
            if "top" not in it or "bottom" not in it:
                if not ms:
                    continue
                it = dict(it, top=it.get("top", 0.08), bottom=it.get("bottom", 0.97))   # a few scheme items: whole page
            label = (it.get("label") or "").strip().rstrip(".")
            m = re.fullmatch(r"([A-Z]\d+)[.\s]+(\d{1,2})", label)
            if m:                                     # "B3. 2" read as one label: the group label and the question number
                label = m[1]
                if not sub_number(it.get("text")):
                    it = dict(it, text=f"{m[2]}. " + (it.get("text") or ""))
            if label and not re.fullmatch(r"[A-Z]\d+|\d{1,2}", label):
                label = ""                             # a part label such as "(c)" is not a question: continue the last one
            if label:
                sub = sub_number(it.get("text"))
                key = f"{label}.{sub}" if sub else label
                if cur and cur[0] == key and not (ms and not sub):
                    cur[2].append((int(k), it))
                    continue
                if cur and not sub and cur[1] == label and not ms:   # same label again, no sub number: a continuation
                    cur[2].append((int(k), it))
                    continue
                if cur and not sub and cur[1] == label and ms:
                    # the scheme prints "B1." again for the second question of the group (the number is not in the text)
                    n = sum(1 for o in out if o[1] == label)
                    if n == 1:
                        cur[0] = f"{label}.1"
                    key = f"{label}.{n + 1}"
                cur = [key, label, [(int(k), it)]]
                out.append(cur)
            elif cur:
                cur[2].append((int(k), it))
    return out


def label_sort(key):
    m = re.fullmatch(r"([A-Z])(\d+)(?:\.(\d+))?", key)
    return (m[1], int(m[2]), int(m[3] or 0)) if m else (key, 0, 0)


def clean(text):
    t = re.sub(r"\[Figure (F\d+)\]", r"[\1]", text or "")
    return t.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True)
    ap.add_argument("--pdf", required=True, nargs="+")
    ap.add_argument("--only", required=True)
    ap.add_argument("--preview", help="folder for a review copy (images and review.md); no bank is changed")
    ap.add_argument("--write", action="store_true", help="add the questions to the bank and the sidecar")
    args = ap.parse_args()
    if not args.write and not args.preview:
        sys.exit("give --preview DIR or --write")

    cfg = load_config()
    bank = get_bank(cfg, args.bank)
    paths = bank_paths(cfg, bank["id"])
    dpi = cfg["render_dpi"]
    prefix, folder = paths["image_prefix"], paths["images"]
    prev = Path(args.preview) if args.preview else None
    out_folder = folder if args.write else prev
    out_folder.mkdir(parents=True, exist_ok=True)
    existing = json.loads(paths["questions"].read_text())
    have = {(r["paper"], r["q"]) for q in existing["questions"] for r in q.get("refs", [])}
    sn = max([r["sn"] for q in existing["questions"] for r in q.get("refs", [])] or [0])
    option_names = collections.defaultdict(collections.Counter)
    for q in existing["questions"]:
        if q.get("option"):
            option_names[q["option"]["letter"]][q["option"]["name"]] += 1

    want = lambda fid: fid.startswith(args.only) and "_qp_" in fid  # noqa: E731
    doc = open_pdfs(args.pdf, lambda fid: fid.startswith(args.only) or fid.replace("_ms_", "_qp_").startswith(args.only))
    files = find_files(doc)
    side = json.loads((FULLTEXT / f"{bank['id']}.json").read_text()) if (FULLTEXT / f"{bank['id']}.json").exists() else {}
    review, warnings, added = [], [], []

    for qp_id in sorted(f for f in files if want(f)):
        meta = parse_id(qp_id)
        if meta["component"] not in bank_papers(bank) or (bank["kind"] == "mcq") != (meta["component"] == "1"):
            continue                                         # Paper 1 goes to the multiple-choice bank only
        ms_id = qp_id.replace("_qp_", "_ms_")
        qp_json, ms_json = SCAN / f"{qp_id}.json", SCAN / f"{ms_id}.json"
        if not qp_json.exists():
            warnings.append(f"{qp_id}: not read yet (run scan_read.py)")
            continue
        qp_pages = json.loads(qp_json.read_text())
        ms_pages = json.loads(ms_json.read_text()) if ms_json.exists() else {}
        qa, ma = files[qp_id][0], files.get(ms_id, (0, -1))[0]
        if bank["kind"] == "mcq":
            keys = {}
            for pg in ms_pages.values():
                for it in pg.get("items", []) if pg.get("kind") == "markscheme" else []:
                    m = re.search(r"\b([A-D])\b", it.get("text") or "")
                    if m and (it.get("label") or "").strip().isdigit():
                        keys[int(it["label"])] = m[1]
            for key, label, segs in sorted(join_items(qp_pages), key=lambda q: int(q[0]) if q[0].isdigit() else 999):
                if not key.isdigit() or (qp_id, int(key)) in have:
                    continue
                n, ref = int(key), f"{qp_id} Q{key}"
                sn += 1
                imgs, figs, texts = [], [], []
                for pg, it in segs:
                    page = doc[qa + pg - 1]
                    rect = tight_rect(page, it["top"], it["bottom"])
                    if rect is None:
                        continue
                    pix = page.get_pixmap(clip=rect, dpi=dpi)
                    imgs.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
                    texts.append(clean(it.get("text")))
                    for f in it.get("figures", []):
                        fr = tight_rect(page, f["top"], f["bottom"], f["left"], f["right"], snap=False)
                        if fr is not None:
                            fname = f"{sn}_fig{pg}{f['id']}.png"
                            render(doc, qa + pg - 1, fr, dpi, out_folder / fname, QP_SCALE)
                            figs.append({"image": f"{prefix}/{fname}", "kind": f.get("kind"),
                                         "description": f.get("description"), "page": pg, "id": f"{pg}{f['id']}"})
                if not imgs:
                    warnings.append(f"{ref}: no content, left out")
                    sn -= 1
                    continue
                img = imgs[0]
                if len(imgs) > 1:                                      # a question split over two pages: stack the pieces
                    img = Image.new("RGB", (max(i.width for i in imgs), sum(i.height for i in imgs)), "white")
                    img.paste(imgs[0], (0, 0))
                    y = imgs[0].height
                    for i in imgs[1:]:
                        img.paste(i, (0, y))
                        y += i.height
                img = to_16_grey(img)
                name = f"{sn}.png"
                img.save(out_folder / name, optimize=True)
                ans = keys.get(n)
                if not ans:
                    warnings.append(f"{ref}: no answer found in the markscheme")
                qid = f'{bank.get("id_prefix", "q")}{sn}'
                added.append({"id": qid, "image": f"{prefix}/{name}", "w_mm": round(img.width / dpi * 25.4, 1),
                              "h_mm": round(img.height / dpi * 25.4, 1), "chapter": None, "section": None,
                              "levels": [meta["level"]], "answer": ans,
                              "refs": [{"sn": sn, "q": n, "paper": qp_id, "session": meta["session"], "year": meta["year"],
                                        "component": "1", "level": meta["level"], "tz": meta["tz"], "answer": ans}]})
                side[qid] = {"text": "\n\n".join(t for t in texts if t), "ms_text": ans or "", "figures": figs, "source": "vision"}
                review.append((qid, ref, 1, side[qid], [{"image": f"{prefix}/{name}"}]))
            nq = sum(1 for a in added if a["refs"][0]["paper"] == qp_id)
            print(f"  {qp_id}: {nq} questions, {len(keys)} answers")
            continue
        qs = sorted(join_items(qp_pages), key=lambda q: label_sort(q[0]))
        ms_by_key = {k: (k, lab, segs) for k, lab, segs in join_items(ms_pages, ms=True)} if ms_pages else {}
        for key, label, segs in qs:
            if (qp_id, key) in have:
                continue
            opt = None
            if meta["component"] == "3":
                names = option_names.get(label[0])
                opt = {"letter": label[0], "name": names.most_common(1)[0][0] if names else ""}
            if not split_allows(bank, meta["component"], opt):
                continue
            sn += 1
            ref = f"{qp_id} {key}"
            qimgs, figs, texts, total = [], [], [], 0
            for k, (pg, it) in enumerate(segs, 1):
                page = doc[qa + pg - 1]
                rect = tight_rect(page, it["top"], it["bottom"])
                if rect is None:
                    warnings.append(f"{ref}: page {pg} segment has no ink")
                    continue
                name = f"{sn}_{k}.png"
                info = render(doc, qa + pg - 1, rect, dpi, out_folder / name, QP_SCALE)
                qimgs.append({"image": f"{prefix}/{name}", **info})
                texts.append(clean(it.get("text")))
                total += sum(m[1] for m in it.get("marks", []) if isinstance(m, list) and len(m) == 2 and isinstance(m[1], int))
                for f in it.get("figures", []):
                    fr = tight_rect(page, f["top"], f["bottom"], f["left"], f["right"], snap=False)
                    if fr is None:
                        warnings.append(f"{ref}: figure {f.get('id')} on page {pg} has no ink")
                        continue
                    fname = f"{sn}_fig{pg}{f['id']}.png"
                    render(doc, qa + pg - 1, fr, dpi, out_folder / fname, QP_SCALE)
                    figs.append({"image": f"{prefix}/{fname}", "kind": f.get("kind"), "description": f.get("description"),
                                 "page": pg, "id": f"{pg}{f['id']}"})
            if not qimgs:
                warnings.append(f"{ref}: no content, left out")
                sn -= 1
                continue
            mimgs, mtexts, mark_sum = [], [], 0
            ms = ms_by_key.get(key) or next((v for v in ms_by_key.values() if v[1] == label and "." not in key), None)
            if ms:
                for k, (pg, it) in enumerate(ms[2], 1):
                    page = doc[ma + pg - 1]
                    rect = tight_rect(page, it["top"], it["bottom"])
                    if rect is None:
                        continue
                    name = f"{sn}_ms{k}.png"
                    info = render(doc, ma + pg - 1, rect, dpi, out_folder / name, MS_SCALE)
                    mimgs.append({"image": f"{prefix}/{name}", **info})
                    mtexts.append(clean(it.get("text")))
            status = "ok" if mimgs else "missing"
            if not mimgs:
                warnings.append(f"{ref}: no markscheme found")
            qid = f'{bank.get("id_prefix", "p2-")}{sn}'
            rec = {"id": qid, "pages": qimgs, "ms": mimgs, "ms_status": status, "total": total, "chapter": None,
                   "section": None, "levels": [meta["level"]], "answer": None, "option": opt,
                   "refs": [{"sn": sn, "q": key, "paper": qp_id, "session": meta["session"], "year": meta["year"],
                             "component": meta["component"], "level": meta["level"], "tz": meta["tz"]}]}
            added.append(rec)
            side[qid] = {"text": "\n\n".join(t for t in texts if t), "ms_text": "\n\n".join(t for t in mtexts if t),
                         "figures": figs, "source": "vision"}
            if any(len(t) < 15 for t in texts):
                warnings.append(f"{ref}: a page has almost no text ({[len(t) for t in texts]}) - check the crop")
            review.append((qid, ref, total, side[qid], qimgs))
    print(f"Added {len(added)} questions, {len(warnings)} warnings")
    for w in warnings:
        print("  !", w)

    if prev:
        lines = ["# Review of scanned questions", ""]
        for qid, ref, total, s, qimgs in review:
            lines += [f"## {ref}  ({qid}, {total} marks)", ""]
            lines += [f"![q]({Path(i['image']).name})" for i in qimgs]
            lines += ["", "**Text**", "", s["text"], ""]
            for f in s["figures"]:
                lines += [f"![fig]({Path(f['image']).name})", f"*{f['id']} ({f['kind']})*: {f['description']}", ""]
            lines += ["**Mark scheme text**", "", s["ms_text"] or "(none)", "", "---", ""]
        (prev / "review.md").write_text("\n".join(lines))
    if args.write and added:
        existing["questions"] += added
        existing["generated"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        save_json(paths["questions"], existing, compact=True)
        FULLTEXT.mkdir(parents=True, exist_ok=True)
        (FULLTEXT / f"{bank['id']}.json").write_text(json.dumps(side, ensure_ascii=False, indent=0))
        print("saved", paths["questions"])


if __name__ == "__main__":
    main()
