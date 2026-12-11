"""Move raw tags that were saved under OLD question ids (before the banks were merged) to the merged banks.

Why: a tagging batch sent before the bank merge comes back under ids such as p3-1250. site/data/id_map.json says which
merged question each old id became ({old bank: {old id: new id}}). This copies each such record to the new bank's file
under the new id, unless that question already has a record there, then deletes the old files.

Usage: python scripts/remap_raw.py [--keep-old]
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "tagging" / "raw"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--keep-old", action="store_true")
    args = ap.parse_args()
    id_map = json.loads((ROOT / "site" / "data" / "id_map.json").read_text())
    for suffix in (".jsonl", ".rejected.jsonl"):
        have, out, n_old = {}, {}, 0
        for new_bank in ("p1a", "p1b", "p2"):
            p = RAW / f"physics-{new_bank}{suffix}"
            have[new_bank] = {json.loads(l)["id"] for l in p.read_text(encoding="utf-8").splitlines() if l.strip()} if p.exists() else set()
        for old_bank, mapping in id_map.items():
            p = RAW / f"physics-{old_bank}{suffix}"
            if old_bank in ("p1a", "p1b", "p2") or not p.exists():
                continue
            for line in p.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                rec = json.loads(line)
                new = mapping.get(rec.get("id"))
                if not new:
                    continue
                bank = new.split("-")[0]
                if new in have[bank]:
                    continue
                if isinstance(rec.get("answer"), dict) and rec["answer"].get("id") == rec["id"]:
                    rec["answer"]["id"] = new
                rec["id"] = new
                out.setdefault(bank, []).append(json.dumps(rec, ensure_ascii=False, separators=(",", ":")))
                have[bank].add(new)
                n_old += 1
        for bank, lines in out.items():
            with open(RAW / f"physics-{bank}{suffix}", "a", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
        print(f"{suffix}: moved {n_old} records " + ", ".join(f"{b} {len(l)}" for b, l in out.items()))
    if not args.keep_old:
        for old_bank in id_map:
            if old_bank not in ("p1a", "p1b", "p2"):
                for suffix in (".jsonl", ".rejected.jsonl"):
                    (RAW / f"physics-{old_bank}{suffix}").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
