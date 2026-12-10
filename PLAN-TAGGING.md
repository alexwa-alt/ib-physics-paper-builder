# Plan: tagging the question bank once, for every syllabus

## The idea
The IB syllabus has changed (2016 guide, 2025 guide, earlier ones back to 1999). If the AI were asked only
"which 2025 objective is this?", any change of mind, or any older era, would mean paying for the AI again.
So the AI **describes the physics once, in detail**, and ordinary code works out each syllabus view afterwards.

```
question images ──AI (paid, once)──► tagging/raw/<bank>.jsonl     (raw, verbose, syllabus-independent)
                                          │
tagging/mapping/eras.yaml  ───────────────┤   (data you can edit: eras, retired concepts, concept table)
                                          ▼
                         scripts/derive_tags.py (free, instant)
                                          ▼
                         site/data/<bank>/tags.json   (what the website reads)
```

## What the AI records (scripts/raw_tags.py)
Per question: a summary, fine-grained concepts (open vocabulary, snake_case), keywords, context, maths demand,
formulas, difficulty with a reason, data-booklet need, and **links keyed by guide**: `links: {"guide2025": [...],
"guide2016": [...]}`, each link a code with coverage (full / partial / none) and confidence. Structured questions are tagged **per part** with marks,
command term, skills and the same links. The AI's original answer is kept verbatim, with the prompt version and a
fingerprint of the syllabus files it saw.

## What code derives (scripts/derive_tags.py)
* **era** from the exam year (eras.yaml): guide2025, guide2016, guide2009, guide1999. `current_guide` in eras.yaml says
  which guide counts as current.
* **currency** per question: `current` / `partly` / `legacy`, by the share of marks whose parts the current
  guide covers (>= 0.9 current, >= 0.4 partly), ignoring low-confidence links, and forcing legacy for concepts
  listed as retired. A one-line reason is stored for staff.
* The site's existing fields (`subpoints`, `difficulty`, `type`/`types`/`skills`, `marks`, `text`), so the
  site needs no change to start using the tags.
* **Cross-check**: the AI's direct links against a concept-to-objective table; disagreements are flagged.

## When the IB publishes a new guide
No re-tagging. Add an era for it in eras.yaml (new id, close the previous era's `last_year`), set `current_guide`,
read the guide with workflow 2a, add its entries to the concept table (the AI sees only the concept list, not the
question images: a few dollars), and re-run derive_tags.py. Links stored for the earlier guides stay as a record.
Only questions the cross-check flags need another look from the AI.

## Site (next step, after the pilot)
"Syllabus status" filter: Current only (the default for students), Current + partly, Everything. Legacy items in
a labelled group; staff can override; the paper builder defaults to current content.

## Order of work
1. **Schema and derivation** (done: raw_tags.py, derive_tags.py, eras.yaml, tests). No AI spend.
2. **Pilot**: about 30 varied questions across banks and eras; you review the tags; I adjust wording/schema.
   Then freeze `PROMPT_VERSION`.
3. **Full run**, probably through the Batch API (half price) for all 3,127 questions.
4. **Fill eras.yaml** (`retired_concepts`, `concept_map`) from the concept list the AI produced; re-derive.
5. **Site changes** (status filter, Paper 3 option filter).
6. **Pre-2016 papers**: scanned, so more expensive; same schema and one more mapping entry per era.

## Still to do first
* Run workflow **2a "Read the syllabus with Claude"** (about $1, uses `CLAUDE_API_KEY`; no Gemini needed). It writes
  `site/data/syllabus.json`, which the tagging prompts need.
* Verify `old_topics` and the 2009/1999 dates in eras.yaml against the guides.
