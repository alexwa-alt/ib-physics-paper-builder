"""Clean up the open concept vocabulary: merge near-duplicate names (free, no AI).

The raw tagger invents concept names ("mass_defect", "nuclear_mass_defect", "mass_defects"). This script reads every
concept in tagging/raw, groups the ones that mean the same thing by plain rules, and writes the result to
tagging/mapping/concepts.yaml as an alias table (alias -> canonical name). derive_tags.py applies it, so the raw
tags are never changed and a merge can be undone by editing the yaml.

  python scripts/concepts.py            # rebuild the alias table and tagging/concepts-report.md
  python scripts/concepts.py --raw-dir tagging/experiments/x/raw   # look at an experiment instead
  CLAUDE_API_KEY=... python scripts/concepts.py --ai   # also ask Claude Haiku (text only, a few cents) to propose merges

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


AI_PROMPT = """Below are concept names used to tag IB Physics exam questions, each with how many times it is used.
Find groups of names that mean EXACTLY the same physics idea (spelling variants, word order, a trailing "equation" or
"law", singular/plural, abbreviations). For each group choose the clearest name as canonical.
Do NOT merge a general idea with a more specific one (kinetic_energy is not rotational_kinetic_energy), or two
different laws, quantities or devices, even if they sound alike. When unsure, leave names alone.
Return JSON only: {{"groups": [{{"canonical": "name", "aliases": ["name", ...]}}]}}. Use only the names given.

{names}"""
AI_CHUNK = 150
AI_CACHE = ROOT / "tagging" / "mapping" / "ai-cache.json"   # answers already paid for; a re-run only asks what is missing


def ai_aliases(client, counts, model="claude-haiku-5-5", chunk=AI_CHUNK):
    """{alias: canonical} proposed by the AI. Names are sorted by their word set so near-duplicates sit together;
    chunks overlap by a tenth so a group is not cut in two. Only names that exist are accepted."""
    from common import parse_json_text
    names = sorted(counts, key=lambda c: (" ".join(sorted(words(c))), c))
    step = max(1, int(chunk * 0.9))
    out = {}
    parts = [names[i:i + chunk] for i in range(0, len(names), step)]
    parts = [p for p in parts if len(p) >= 2]

    import hashlib, json, threading, time
    cache = {}
    if AI_CACHE.exists():
        try:
            cache = json.loads(AI_CACHE.read_text(encoding="utf-8"))
        except ValueError:
            cache = {}
    lock = threading.Lock()

    def ask(part):
        key = hashlib.sha1((model + "\n" + "\n".join(f"{n} ({counts[n]})" for n in part)).encode()).hexdigest()
        if key in cache:
            return cache[key]
        for attempt in range(3):          # a failed or empty answer is retried, then skipped (never stops the run)
            try:
                msg = client.messages.create(
                    model=model, max_tokens=6000, output_config={"effort": "low"}, timeout=180,
                    messages=[{"role": "user", "content": AI_PROMPT.format(
                        names="\n".join(f"{n} ({counts[n]})" for n in part))}])
                text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
                groups = parse_json_text(text).get("groups", [])
                with lock:                     # saved as soon as it arrives, so a timeout loses nothing
                    cache[key] = groups
                    AI_CACHE.parent.mkdir(parents=True, exist_ok=True)
                    AI_CACHE.write_text(json.dumps(cache), encoding="utf-8")
                return groups
            except (ValueError, AttributeError):
                continue
            except Exception as e:      # network or API trouble
                print(f"  chunk failed ({type(e).__name__}), try {attempt + 1}", flush=True)
        return []

    from concurrent.futures import ThreadPoolExecutor
    done = [0]

    def run(part):
        t0 = time.time()
        groups = ask(part)
        done[0] += 1
        print(f"  AI chunk {done[0]}/{len(parts)} done in {time.time() - t0:.0f}s ({len(groups)} groups)", flush=True)
        return part, groups

    with ThreadPoolExecutor(max_workers=10) as pool:
        results = list(pool.map(run, parts))          # same order as the chunks, so the result is repeatable
    for part, groups in results:
        known = set(part)
        for g in groups:
            canon = g.get("canonical") if isinstance(g, dict) else None
            if canon not in known:
                continue
            for a in g.get("aliases") or []:
                if a in known and a != canon and a not in out:
                    out[a] = canon
    # resolve chains (a -> b -> c) so every alias points at a final name
    for a in list(out):
        seen = {a}
        while out[a] in out and out[a] not in seen:
            seen.add(out[a])
            out[a] = out[out[a]]
    return {a: c for a, c in out.items() if a != c}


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
    ap.add_argument("--ai", action="store_true", help="also ask Claude Haiku for merge proposals")
    args = ap.parse_args()
    counts = collect(args.raw_dir)
    table = load_table()
    aliases = cluster(counts, table.get("keep_separate", []), table.get("force", {}))
    if args.ai:
        from tag_claude import make_client
        apart = {frozenset(p) for p in table.get("keep_separate", [])}
        for a, c in ai_aliases(make_client(), counts).items():
            if a not in aliases and frozenset((a, c)) not in apart:
                aliases[a] = c
        for a in list(aliases):                       # chains again, now that two sources are combined
            seen = {a}                                # a loop (a -> b -> a) must stop, not spin forever
            while aliases[a] in aliases and aliases[a] not in seen:
                seen.add(aliases[a])
                aliases[a] = aliases[aliases[a]]
        for a in [a for a, c in aliases.items() if a == c]:
            del aliases[a]                            # a name never maps to itself
        for a in [a for a, c in aliases.items() if c in aliases]:
            del aliases[a]                            # still pointing at another alias: a cycle, so leave it unmerged
    out = {"keep_separate": table.get("keep_separate", []), "force": table.get("force", {}),
           "aliases": dict(sorted(aliases.items()))}
    PATH.parent.mkdir(parents=True, exist_ok=True)
    PATH.write_text("# Built by scripts/concepts.py. Edit force / keep_separate by hand; aliases are rebuilt.\n"
                    + yaml.safe_dump(out, sort_keys=False, allow_unicode=True), encoding="utf-8")
    (ROOT / "tagging" / "concepts-report.md").write_text(report(counts, aliases), encoding="utf-8")
    print(f"{len(counts)} concepts, {len(aliases)} merged into others -> {len(counts) - len(aliases)} distinct")


if __name__ == "__main__":
    main()
