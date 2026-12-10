"""Clean up the open concept vocabulary: merge near-duplicate names (free, no AI).

The raw tagger invents concept names ("mass_defect", "nuclear_mass_defect", "mass_defects"). This script reads every
concept in tagging/raw, groups the ones that mean the same thing by plain rules, and writes the result to
tagging/mapping/concepts.yaml as an alias table (alias -> canonical name). derive_tags.py applies it, so the raw
tags are never changed and a merge can be undone by editing the yaml.

  python scripts/concepts.py            # rebuild the alias table and tagging/concepts-report.md
  python scripts/concepts.py --raw-dir tagging/experiments/x/raw   # look at an experiment instead

Rules, in order (the most frequent concept in a group is its canonical name; ties go to the shorter name):
  1. Split a name into words, drop filler words (of, the, and, in, ...), reduce plurals and -ing / -ed endings.
  2. Names with the same set of words are the same concept ("energy_of_photon" = "photon_energy").
  3. A name whose words are all inside another's joins it when the single extra word is only a "qualifier" such as
     law, equation, formula, curve, graph, relation ("wave_speed" + "wave_speed_equation"). Other extra words change
     the meaning ("kinetic_energy" is NOT "rotational_kinetic_energy"), so those stay separate.
Edit `force` (alias: canonical) and `keep_separate` (pairs) by hand in the yaml; they survive a rebuild.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import raw_tags  # noqa: E402
from common import ROOT  # noqa: E402

PATH = ROOT / "tagging" / "mapping" / "concepts.yaml"
FILLER = {"of", "the", "and", "in", "on", "to", "a", "an", "for", "with", "by", "from", "at", "using", "use", "based"}
QUALIFIERS = {"law", "equation", "formula", "curve", "graph", "relation", "relationship", "principle", "concept",
              "value", "calculation", "definition", "expression", "rule"}
SYNONYMS = {"centripetal": "centripetal", "e": "electric", "em": "electromagnetic", "ke": "kinetic", "pe": "potential",
            "emf": "emf", "sho": "shm", "harmonic_motion": "shm"}


def stem(w):
    w = SYNONYMS.get(w, w)
    for suffix, minlen in (("ies", 4), ("ing", 5), ("ed", 4), ("es", 4), ("s", 4)):
        if w.endswith(suffix) and len(w) >= minlen + len(suffix) - 3 and not w.endswith(("ss", "us", "is")):
            w = w[: -len(suffix)] + ("y" if suffix == "ies" else "")
            break
    return w


def words(name):
    return frozenset(stem(w) for w in name.split("_") if w and w not in FILLER)


def collect(raw_dir=None):
    """Counter of concept names over every question and part in the raw files."""
    counts = Counter()
    d = Path(raw_dir) if raw_dir else raw_tags.RAW_DIR
    for f in sorted(d.glob("*.jsonl")):
        if f.name.endswith(".rejected.jsonl"):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            t = json.loads(line)["tags"]
            counts.update(t["concepts"])
            for p in t.get("parts", []):
                counts.update(p["concepts"])
    return counts


def cluster(counts, keep_separate=(), force=None):
    """{alias: canonical} for every concept that should be merged into another."""
    force = dict(force or {})
    apart = {frozenset(p) for p in keep_separate}
    order = sorted(counts, key=lambda c: (-counts[c], len(c), c))
    canon, wordsets, aliases = [], {}, {}
    for name in order:
        if name in force:
            aliases[name] = force[name]
            continue
        w = words(name)
        target = None
        for c in canon:
            if frozenset((name, c)) in apart:
                continue
            cw = wordsets[c]
            extra = (w ^ cw)
            if w == cw or (min(len(w), len(cw)) >= 2 and (w <= cw or cw <= w) and len(extra) == 1 and extra <= QUALIFIERS):
                target = c
                break
        if target:
            aliases[name] = target
        else:
            canon.append(name)
            wordsets[name] = w
    return aliases


def load_table(path=PATH):
    if Path(path).exists():
        return yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    return {}


def apply_aliases(concepts, aliases):
    """Canonical names, in order, without repeats."""
    return list(dict.fromkeys((aliases or {}).get(c, c) for c in concepts))


def report(counts, aliases):
    groups = {}
    for a, c in aliases.items():
        groups.setdefault(c, []).append(a)
    lines = [f"# Concept clean-up report", "",
             f"{len(counts)} concepts -> {len(counts) - len(aliases)} after merging ({len(aliases)} merged).", "",
             "Check the groups below; to undo one, add the pair to `keep_separate` in tagging/mapping/concepts.yaml.", ""]
    for c, al in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        lines.append(f"- **{c}** ({counts[c]}) <- " + ", ".join(f"{a} ({counts[a]})" for a in sorted(al)))
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw-dir")
    args = ap.parse_args()
    counts = collect(args.raw_dir)
    table = load_table()
    aliases = cluster(counts, table.get("keep_separate", []), table.get("force", {}))
    out = {"keep_separate": table.get("keep_separate", []), "force": table.get("force", {}),
           "aliases": dict(sorted(aliases.items()))}
    PATH.parent.mkdir(parents=True, exist_ok=True)
    PATH.write_text("# Built by scripts/concepts.py. Edit force / keep_separate by hand; aliases are rebuilt.\n"
                    + yaml.safe_dump(out, sort_keys=False, allow_unicode=True), encoding="utf-8")
    (ROOT / "tagging" / "concepts-report.md").write_text(report(counts, aliases), encoding="utf-8")
    print(f"{len(counts)} concepts, {len(aliases)} merged into others -> {len(counts) - len(aliases)} distinct")


if __name__ == "__main__":
    main()
