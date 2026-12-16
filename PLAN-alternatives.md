# Plan: Make Alternatives for the IB Physics banks

Adapts two plans from the Cambridge repo (`alexwa-alt/paper-2-builder`): `PLAN-alternative-tests.md` (the overall feature and
multiple choice) and `PLAN-alternative-structured.md` (written questions), plus that repo's `docs/ALTERNATIVES_PORTING.md`, which is
the checklist for exactly this port. Read those first; the Cambridge code and its tests are the real specification.

**What the feature is.** Classes sit the same test on different days, so students pass answers on. For a question already in a
bank, the AI (Claude) writes *variants*: new numbers, a new context, or both. Code checks each variant (arithmetic, marks, a blind
re-solve by a second AI call), and a teacher accepts it before it can be used. Accepted variants are stored encrypted in the repo
and reused, so nothing is paid for twice. Staff only; internal assessment only; never shown publicly.

**Budget: US$50 of API credit, before the monthly reset.** Every trial below has a spend ceiling, and the total is planned to leave
a reserve. Nothing here is spent until you say go for that trial.

## Glossary (new terms, in order of use)

- **Workflow / Action**: a job that runs on GitHub's computers (files in `.github/workflows/`). You start one from the **Actions** tab.
  This is where all AI calls happen, so the API key never reaches the browser.
- **Secret**: a password stored in GitHub (Settings > Secrets). Needed here: `CLAUDE_API_KEY` (pays for Claude) and `SITE_PASSWORD`
  (encrypts and decrypts staff data).
- **Bank**: one set of questions. This repo has three: `physics-p1a` (1A multiple choice, 4,177), `physics-p1b` (1B data, 67),
  `physics-p2` (2 structured, 2,999).
- **Text version**: a faithful typed copy of a question that is held only as a picture. The AI cannot edit a picture, so it needs
  this first. See the "biggest gap" below.
- **Blind solve**: a second AI call answers the new question without seeing the answer, then its answer is compared with the stored
  one. The original question is solved the same way as a **control**; if the control fails, the check is "uncertain", not "pass".
- **Message Batches API**: Anthropic's bulk mode, half the normal price, results in under an hour. Used for anything not urgent.
- **ECF** (error carried forward) and **OWTTE** ("or words to that effect"): IB mark-scheme conventions the checks must understand.
- **Pass rate**: the share of written variants that survive every automatic check. The Cambridge repo reached 83 to 97% only after
  a series of fixes; we expect to start lower (it started at 59%) and the trials exist to climb that curve cheaply.

## What is already here, and what is missing

| Already here (copied from Cambridge) | Missing (this plan) |
|---|---|
| `scripts/generator/*`: Claude wrapper, encrypted vault, store, sync, figure and circuit drawers, page renderer, checks | `scripts/alternatives/*.py` (20 files) and 12 launcher scripts `scripts/alternatives_*.py` |
| Staff vault, `site/vault.js`, `site/staff.js`, `build-paper.yml` (the encrypted send-wait-receive pattern) | `site/altai.js`, `site/alternatives.js`, `site/review.js` and hooks in `index.html`, `styles.css`, `app.js` |
| Tagging (difficulty, concepts, SL/HL `levels`, themes A-E) | Workflows `alternatives.yml` (live), `alternatives-pilot.yml`, `alternatives-structured-pilot.yml` |
| `enrich_claude.py` and workflow *enrich-claude* (text versions of structured questions) | The `alternatives:` block in `config.yaml`, tests `tests/test_alternatives*.py`, `test_review*.py` and the two `.mjs` checks |
| Test suite for all of the above | The bank list in **both** `config.yaml` and `site/altai.js` (a bank missing from either is silently hidden) |

### The biggest gap: no faithful text versions yet

The Cambridge pipeline needs `mcq_text.json` (multiple choice) or `enriched.json` (structured) for each bank. **This repo has
neither.** `tags.json` has a short `text` field (about 160 to 260 characters), which is a search summary, not a full question, and
cannot be used. Questions are cropped images. So before any variant is written, each question we want to vary must be read into text.

- 1A and 1B: check whether `scripts/enrich_claude.py` covers them. If it does not, port the Cambridge `mcq_transcribe.py` approach
  (two independent readings that must agree).
- 2 Structured: `enrich_claude.py` already exists; it was written for Cambridge's banks and must be checked on IB layouts
  (marks in `[n]`, "Award [1] for", options A-D, SL/HL).
- **Do not enrich whole banks.** Do not run the workflow with its default `max_usd: 40`; that is most of the credit. Enrich only
  the questions in a trial, then only the questions in tests a teacher actually builds. Trial 2 measures the real price per
  question so we know what is affordable.

## IB changes, in order of risk (from section 3 of the porting guide)

1. **Marking.** IB schemes use "Award [1] for…" bullets, ECF, OWTTE, alternative answers and bracketed marks, not Cambridge's one
   point per mark. Rewrite `structured_schema.Part.mark_points`, `structured_prompts.py`, the blind-marking prompt and the equivalence
   audit around IB style. Highest risk: a plausible but wrong mark scheme is the worst failure.
2. **SL/HL and Themes A-E.** The generator schema has no SL/HL (README: "still SL/HL-less"). A variant must keep its level and
   learning objective, and a question set at both SL and HL (already marked as a repeat) needs its variants linked.
3. **1B data and Option questions.** Uncertainties, significant figures, propagated percentage uncertainty, graphs. The Cambridge
   `numbers_rules` never handled these. Options A-D (relativity, engineering physics, imaging, astrophysics) need their own rules.
4. **Constants.** Keep Physics only. List the **IB data booklet** values (`input/data-booklet.pdf`) as "never change". On Cambridge this
   one fix lifted Chemistry Paper 2 from 66% to 93%.
5. **Bank paths.** IB banks live at `site/data/p2/`, not `site/data/physics/p4/`. Check `common.bank_paths` in both repos. Banks go in
   `config.yaml` `alternatives.banks` **and** `AltAI.BANKS`; structured banks also need `alt_index.json`.
6. **Page layout.** `render.py` uses a 160 mm page and 40 pt of working space per mark, sized for Cambridge. Retune for IB pages.
7. **Privacy.** The Cambridge pilot reports contain question text because those papers are public. **This repo is private and the
   papers are IBO copyright**: reports stay in the repo (private), Actions logs show counts and cost only, never question text.

Do **not** port "chain mode" (rewriting part by part): measured worse on Cambridge (46 vs 71%, 59 vs 83%).

## Lessons to build in from day one (each cost real money on Cambridge)

Port these *before* the first paid run, or we repeat the expensive discovery:

1. Code, not the AI, chooses the new input values (`suggest_values`); the AI alone picks near-identical numbers.
2. Table interpolation hints, so "read from the table" answers are recomputed from the new table.
3. Repairs at high effort, feeding the exact failing check back to the AI; one final **arbiter** call decides real fault vs false
   alarm (variants it clears must be flagged for teacher review).
4. Answer autofix and carry-forward (a later part uses an earlier answer), and a control solve using the printed pages.
5. A free **pre-filter** that skips questions whose only numbers sit inside formulas (no AI call at all).
6. The importer must **report what it skipped and why**; Cambridge silently dropped "uncertain" solves for a while.
7. Spend caps stop only *new* questions; in-flight calls overshoot (a $5 cap spent $6.61). **Set each cap at about 75% of the
   ceiling you can afford.**
8. Workflows that pipe through `tee` hide failures: use `set -o pipefail`. Quote YAML values (`no` is read as false).
9. Encrypted `.enc` files do not merge in git: use `alternatives_merge_banks.py`; never hand-resolve conflicts.
10. Dispatch one data-writing workflow at a time (`group: data-writes`, only one can queue). Push code only when no run is waiting.

## Budget

Ceilings, not forecasts. Cambridge benchmarks: multiple-choice numbers about $0.011 to 0.019 per variant; whole-question structured
about $0.11 to 0.15 (Paper 4 style) and $0.26 to 0.31 (long Paper 6/1B style); templates $0.013 to 0.02 per question. IB prices are
unmeasured; Trial 2 and 3 replace these guesses with real numbers.

| Trial | Ceiling (US$) | Running total |
|---|---|---|
| 0, 1: build, free steps | 0 | 0 |
| 2: text versions (enrichment) pilot | 3 | 3 |
| 3: 1A multiple choice | 3 | 6 |
| 4: Paper 2 structured, round 1 | 4 | 10 |
| 5: Paper 2 structured, round 2 (fixes) | 3 | 13 |
| 6: 1B data and Options | 5 | 18 |
| 7: templates (cheap route) | 2 | 20 |
| 8: live job end to end, with teachers | 4 | 24 |
| 9: one real unit test, on demand | 10 | 34 |
| **Reserve, untouched until Trial 9 is reviewed** | **16** | 50 |

Rules: after every trial, record real spend against the ceiling in `pilot-reports/`. If a trial's real spend is more than 1.5x its
ceiling, **stop and fix cost before the next trial**. If total spend reaches $34, stop starting trials; the reserve is for fixing
what Trial 9 finds, not for widening scope. Check the balance on the Anthropic console before and after each paid run, since the
estimate in the log can differ from the invoice.

## Phases and trials

Each phase ships and is useful on its own. A **trial** is a small, capped, real run followed by a read-through by hand and a written
report. Trials are meant to be about **every two to three days** (one per working session), so a problem is found within a trial or
two of the change that caused it, not at the end. Please tell me the date of the monthly reset so the calendar can be fitted to it;
if it is soon, Trials 2 to 5 are the ones to run first and 6 to 9 can wait for next month's credit.

### Phase A: port the code with no spending (Trials 0 and 1)

**Trial 0, port and test (cost 0).** Attach the Cambridge repo read-only. Copy `tests/test_alternatives*.py` and `test_review*.py`
first, then the core, launchers and site files from the table above. Replace Cambridge fixtures with IB ones (the sample data in
`site/data/p*/questions.json`). Goal: test suite green. *Check:* `pytest` passes in CI (`tests.yml`); no Cambridge-only text
(IGCSE, Extended, 0625) left in user-visible strings (search deliberately, do not replace blindly).

**Trial 1, free steps on real IB data (cost 0).** Run `alternatives_index.py`, the bank counts and the free pre-filter on the real
banks. *Check:* a count of how many questions of each bank contain a calculation, a table, a figure; how many are class A (text
only), B (redrawable figure) and C (shuffle only), per the Cambridge classification. This replaces guessing: Cambridge found only
31% of structured questions rewritable, and IB will differ. Also run **Shuffle only** (no AI) through the new screen and export, so
the screen, PDF and Word output are settled for free.

### Phase B: text versions (Trial 2)

**Trial 2, text-version pilot (ceiling $3).** Enrich about 30 questions: 10 per bank, chosen to include SL and HL, a 1B data
question and an Option question. Use the existing pilot box and Message Batches. *Check by hand:* compare each text version with the
picture; count transcription errors (wrong number, missing unit, dropped part). *Measure:* dollars per question. *Gate:* if more
than about 1 in 10 is wrong, fix the prompt before anything else; every later check trusts this text. Also decide, with the measured
price, how many questions in total can ever be enriched.

### Phase C: multiple choice (Trial 3)

**Trial 3, 1A numbers and context (ceiling $3).** 20 enriched questions with a calculation; the cheapest and best-understood
pipeline. *Check:* read every variant and the failures report; confirm data-booklet constants are never changed; confirm each
keeps its answer letter logic and level. *Gate:* pass rate at or above 70% and zero wrong answer keys among the variants you read.
Fixes found here go into the tests so they cannot return.

### Phase D: structured (Trials 4 and 5)

Rewrite the marking schema and prompts for IB style first (change 1 above), with unit tests using a fake AI (free).

**Trial 4, Paper 2, class A questions, 15 questions (ceiling $4).** Numbers first, then one context-shift batch. *Check by hand,
every mark scheme:* does it follow IB wording ("Award [1] for…"), do marks per part and in total match the original, is ECF
handled, is the blind solve credible. Read the variants that failed as well as the ones that passed; the failures show which of
*our* checks is wrong (on Cambridge, the first runs failed mostly on our own checks).

**Trial 5, same questions plus 10 new ones, after fixes (ceiling $3).** *Gate:* pass rate rising from Trial 4, no mark scheme you
would not give to a colleague. This is the "are the mark schemes trustworthy?" gate the Cambridge plan sets before any wider use;
a second teacher should read at least five.

### Phase E: data and Options (Trial 6)

**Trial 6, 1B data and Options A-D (ceiling $5).** About 8 questions from 1B and 8 from the Options. *Check:* uncertainty
calculations recomputed by code, significant figures follow the original, the new data still shows the same relationship, an
anomalous point is still anomalous. Expect low pass rates and an honest "cannot be rewritten" for many; the Cambridge Paper 6
equivalents were the hardest, and 1B is mostly figures and graphs (Phase 4 of the Cambridge plan). If the rate is poor, leave 1B
as shuffle-only and say so on the screen rather than spend more.

### Phase F: cheaper route, then the live system (Trials 7 and 8)

**Trial 7, templates (ceiling $2).** One AI call writes a parametric template and code makes many variants (about $0.013 to 0.02
per question on Cambridge; 59 to 73% pass on Physics Paper 4; suits calculation questions, not recall). Run on 20 calculation
questions through the batch API. *Gate:* if the pass rate and the mark-scheme quality hold, templates become the default route for
calculation questions and whole-question rewriting is kept for the rest, which stretches the remaining budget.

**Trial 8, live job end to end (ceiling $4).** Switch the banks on in both lists, add `CLAUDE_API_KEY` and `SITE_PASSWORD`, run
the website's Make Alternatives for a small real test (about 8 questions, 2 alternatives) with one or two colleagues, from
the browser to the review screen to the PDF and Word export. *Check:* review is fast enough that a teacher will actually do it
(the main risk in the Cambridge plan); version A (scanned) beside typeset variants looks acceptable; the cost estimate shown
before sending matches the real cost within about 30%.

### Phase G: a real test (Trial 9)

**Trial 9, one real unit test (ceiling $10).** Pick a unit test you will really set in the next weeks. Build it normally, then
Make Alternatives. Enrich only its questions; write variants; review and accept; export. Record time spent by teachers, spend, pass
rate and every change a teacher made. *Gate:* the reserve is used only to fix what this finds. Anything left at the monthly reset
is simply not spent: nothing in this plan needs spending to "use up" the credit.

## 24-hour version (agreed 16 December 2026: 1A first, then Paper 2, 1B left out, the owner does the checking)

The credit resets in 24 hours, so the trials are compressed and run back to back. Spend only what a trial needs; unspent credit is fine.

| Step | What | Ceiling | Status |
|---|---|---|---|
| 0 | Port the backend, tests green | $0 | **Done** (526 tests pass; 22 skipped with a stated reason: they check Cambridge data) |
| 1 | Adapt the 1A text reader and prompts to IB (data-booklet constants, level, age) | $0 | **Done** |
| 2a | Workflow **13a**, `numeric` = yes, `limit` = 120: read the numeric 1A questions into checked text | $1.5 | Waiting for someone to click Run workflow |
| 2b | Workflow **13a**, `numeric` = no, `limit` = 100: more questions, for the new-context test | $1.0 | After 2a, once its cost per question is known |
| 3 | Workflow **13b**: 1A new numbers and new context, 10 + 10 questions (`store` = no the first time) | $3 | After 2a and 2b |
| 4 | Read about 30 Paper 2 questions into text with `enrich_claude` (pilot box), then adapt IB marking | $3 | After 3 |
| 5 | Workflow **13c**: Paper 2 structured, about 15 class-A questions | $4 | After 4; the owner reads every mark scheme |
| 6 | One fix-and-rerun round, then stop | $3 | If the pass rate or a mark scheme needs it |

Facts found while porting, for planning: only **241** of the 4,177 1A questions are numeric with plain-text options (the New numbers
candidates), 1,805 are readable as text in all, and the other 2,372 have diagram or table options and stay pictures. Workflows are
numbered 13a to 13c because 9a and 9b are already the difficulty jobs here. The Cambridge repo's `physics-p2` was *multiple choice*;
here `physics-p2` is *structured* and 1A is `physics-p1a`: every default was changed by hand.

### Measured so far (16 December 2026; real spend US$5.70 of 50)

| Run | What | Cost | Result |
|---|---|---|---|
| 13a x2 | Read 180 1A questions into checked text | $0.77 | 136 kept (76%); 52 numeric. About $0.0043 a question |
| 13b | 1A pilot: 20 numbers + 10 context, 2 variants each | $0.26 | numbers 34/35 variants passed; context 10/10; 17/17 and 5/5 questions got a good variant |
| 2c | Read 100 Paper 2 questions into text (batch) | $1.14 | 32 class A (no figure), 11 B (redrawable), 57 C (shuffle only); 25 with a calculation. About $0.011 a question |
| 13c trial 1 | Paper 2, class A, 15 questions | $1.36 | 20 of 23 variants passed (87%); 7 variants "uncertain" because the solver lost marks on the original |
| 13c trial 2 | Paper 2, classes A and B, 15 questions, after fixes | $2.17 | 20 of 20 variants passed; 10 uncertain |

Not yet done: teacher reading of every mark scheme (owner), 1B (left out), the website screens, storing variants (`store` is off).

## Standing rules for every trial

- One trial at a time. Report written to `pilot-reports/alternatives-<bank>-trial<N>.md` (private repo) before the next trial.
- Every run stores its good variants (the owner's standing rule on Cambridge).
- Actions logs show counts and cost only, never question text.
- Dry run or cost estimate first; paid run only after you approve the number.
- After each trial, add a failing-then-passing test for every bug found, so the suite carries the learning.
- Never auto-accept a variant. A teacher's accept tick is required, and variants cleared by the arbiter are flagged.

## Decisions I need from you

1. **The reset date**, so trials can be scheduled around it.
2. **Are `CLAUDE_API_KEY` and `SITE_PASSWORD` already set** as secrets in this repo? (I cannot see secrets.) Trial 2 onwards needs
   the first; the staff vault needs the second.
3. **Do you agree to start with 1A multiple choice and Paper 2 structured, leaving 1B data as the last and optional?** It is the
   cheapest, best-tested path and the most likely to produce something your colleagues can use quickly.
4. **Who reads the mark schemes** in Trials 4 and 5? A second physics teacher at least once is what keeps the largest risk (a wrong
   but plausible mark scheme) under control.
5. **Daily cost cap** (undecided on Cambridge too): I suggest `max_calls` only, as there, plus the 75% rule above, unless you want
   a dollar limit in `config.yaml`.
