# Known problems with the source papers

Found by the dry runs of workflow 1 (from 2016). The plan is to extract everything first, then clean up. The extractor
skips any question already in a bank, so a bad question is **not** replaced by re-running: remove it first, fix the
Drive file, compile again, then extract again. Tag questions only after the cleanup (tagging costs money).

## Wrong files in the Drive folder (fix in Drive, then run compileAll again)
The Drive connector cannot edit these (Shared Drive), so they have to be fixed by hand.

| Where | Problem | Cleanup after extraction |
|---|---|---|
| 2022 November folder: Paper 1A, 1B, 2 (TZ1-3 SL, papers and markschemes) | These are the 2025 papers (covers say April/May 2025). 2022 November had no such papers. About 75 Paper 1A questions are duplicates of 2025. | Remove every question whose paper id starts `ibphys_sl_2022nov_` from physics-p1a, p1b and p2. |
| 2023 November: SL Paper 3 markscheme (TZ1) | It is the HL markscheme (45 marks, not 35). | Remove `ibphys_sl_2023nov_qp_p3` questions from physics-p1b and physics-p2, fix the file, extract again. |
| 2023 November: Paper 1 TZ1 and TZ2 (SL and HL) | Probably one a copy of the other: 38 of 40 HL and 28 of 30 SL questions are pixel-identical across the two time zones (found by `merge_duplicates.py --by-image`). | Check both files in Drive. If one is a copy, remove its questions: `ibphys_sl_2023nov_qp_p1tz2` and `ibphys_hl_2023nov_qp_p1tz2` (or tz1) from physics-p1a, then extract again. |
| Paper 1B markschemes (2025 May TZ2, 2025 Nov TZ3, SL and HL) | Fixed in `scripts/ingest_ib.py` (December 2026): the files are correct. The importer read the Total column from the wrong place (it sits at a slightly different x in these files), so it saw 0 marks; and the SL TZ2 markscheme has a typo inside it ("Physics HL" under a "Standard level" cover), which now no longer triggers the wrong-level warning. | None. |

## How to clean up
Actions > **8. Remove papers (cleanup)**: give the paper-id prefixes (for example `ibphys_sl_2022nov_` and
`ibphys_sl_2023nov_qp_p3`), leave "dry run" ticked first to see the counts, then untick it. After fixing the Drive file and
compiling again, run **1. Extract questions** (its "only" box takes one paper id) to bring the corrected paper back.

## Warnings that may be the script, not Drive (to investigate)
- "No markscheme rows found" (Paper 2: 37, Paper 3: 34): mostly May 2016 (SL and HL), May 2017 TZ2, November 2020, and
  November 2025 SL Paper 2 TZ3 (no markscheme in the PDF).
- Paper 3 marks that do not add up (about 7 files: May 2016 HL, November 2016 HL, May 2019 TZ2, and others).
- Paper 1A: HL May 2025 TZ2 question 33 has no answer in the key.

## Notes on the old Paper 1 questions (now in physics-p1a)
Extracted for 2016-2024 (1,720 questions, no warnings). The SL paper of November 2024 is not in the release. SL and HL
repeats are few by pixel match (about 50 groups); merge the rest with the text-based mode after tagging.

## Not read yet
- Papers before 2016 use another layout (questions numbered A1, B2 per option). Workflow 1 skips them (from_year = 2016).

## Raw tagging leftovers (December 2026)
- 19 questions failed the AI checks twice (18 in Paper 3 with no parts or an empty part label, 1 in old Paper 1). In
  December 2026 the 18 Paper 3 questions were tagged by hand (record `variant: manual`, model "claude-code manual"): I read
  each question image and checked the codes against the syllabus file. The 19th, `p1a-1027` (was `p1-627`; May 2019 HL Paper 1 TZ2 Q27),
  cannot be tagged: its image holds only the four answer options (the stem was cropped away during extraction). It is
  marked unreadable and stays untagged. Fix the crop in Drive or the extraction, then delete its line in
  `tagging/raw/physics-p1a.jsonl` and tag it again.
- Concept names are open vocabulary (about 3,300 distinct). `scripts/concepts.py --ai` merges near-duplicates for a few cents.
