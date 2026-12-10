# Known problems with the source papers

Found by the dry runs of workflow 1 (from 2016). The plan is to extract everything first, then clean up. The extractor
skips any question already in a bank, so a bad question is **not** replaced by re-running: remove it first, fix the
Drive file, compile again, then extract again. Tag questions only after the cleanup (tagging costs money).

## Wrong files in the Drive folder (fix in Drive, then run compileAll again)
The Drive connector cannot edit these (Shared Drive), so they have to be fixed by hand.

| Where | Problem | Cleanup after extraction |
|---|---|---|
| 2022 November folder: Paper 1A, 1B, 2 (TZ1-3 SL, papers and markschemes) | These are the 2025 papers (covers say April/May 2025). 2022 November had no such papers. About 75 Paper 1A questions are duplicates of 2025. | Remove every question whose paper id starts `ibphys_sl_2022nov_` from physics-p1a, p1b and p2. |
| 2023 November: SL Paper 3 markscheme (TZ1) | It is the HL markscheme (45 marks, not 35). | Remove `ibphys_sl_2023nov_qp_p3` questions from physics-p3, fix the file, extract again. |
| Paper 1B TZ2 markschemes (SL, 2025 May and 2022 November) | Two files are named HL but filed as SL; marks cannot be checked. | Check the two files; remove and extract again if wrong. |

## How to clean up
Actions > **8. Remove papers (cleanup)**: give the paper-id prefixes (for example `ibphys_sl_2022nov_` and
`ibphys_sl_2023nov_qp_p3`), leave "dry run" ticked first to see the counts, then untick it. After fixing the Drive file and
compiling again, run **1. Extract questions** (its "only" box takes one paper id) to bring the corrected paper back.

## Warnings that may be the script, not Drive (to investigate)
- "No markscheme rows found" (Paper 2: 37, Paper 3: 34): mostly May 2016 (SL and HL), May 2017 TZ2, November 2020, and
  November 2025 SL Paper 2 TZ3 (no markscheme in the PDF).
- Paper 3 marks that do not add up (about 7 files: May 2016 HL, November 2016 HL, May 2019 TZ2, and others).
- Paper 1A: HL May 2025 TZ2 question 33 has no answer in the key.

## Not read yet
- Papers before 2016 use another layout (questions numbered A1, B2 per option). Workflow 1 skips them (from_year = 2016).
