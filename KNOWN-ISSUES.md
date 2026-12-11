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

## Papers before 2016 (read December 2026)
Workflow 1 with from_year 2000 reads 2000-2015 (about 3,000 multiple-choice and 2,440 structured questions); 1999 is scanned
images and has NOT been read (needs OCR). Paper 2/3 before 2016 are read by `scripts/ingest_ib_old.py`, Paper 1 by `ingest_ib_mcq.py`.
- **Marks**: about 20% of old Paper 2 and 14% of Paper 3 questions have a mark-scheme total that disagrees with the paper's own
  [n] total (2000-2002 schemes are counted about double). Only the marks shown are affected.
- **Missing answer letters** (old Paper 1, the key could not be read): 2001 Nov HL Q35, 2001 Nov SL Q28, 2002 May SL Q10,
  2003 May HL Q7/37/39, 2003 May SL Q13/29, 2007 Nov HL Q25, 2009 May HL TZ2 Q31.
- **Syllabus**: 2009-2015 questions were set under the 2009 guide and 2000-2008 under the 1999 guide. Neither guide has been
  read, so tags link to the 2025 guide and the 2016 topic list only. `tagging/mapping/eras.yaml` still marks the era dates
  "verify". Currency (current / partly / legacy) for these years is approximate.
- **Untagged**: 74 old questions still have no tags after two attempts (the AI answer failed the checks).
- Option letters before 2016 run A-J and 2016-2024 run A-D; one filter covers both, so the letters mean different things by era.

## Difficulty (five bands)
`tagging/difficulty.json` ({question id: band 1-5}) comes from `scripts/rank_difficulty.py` (workflow 9): questions are ranked
within a topic from their saved text only, so diagrams and graphs are invisible to it. `derive_tags.py` copies the band to
`tag.band` and sets `tag.difficulty` (1-3, used by the paper builders) from it. Re-run workflow 9 after new questions are tagged.

## Raw tagging leftovers (December 2026)
- 19 questions failed the AI checks twice (18 in Paper 3 with no parts or an empty part label, 1 in old Paper 1). In
  December 2026 the 18 Paper 3 questions were tagged by hand (record `variant: manual`, model "claude-code manual"): I read
  each question image and checked the codes against the syllabus file. The 19th, `p1a-1027` (was `p1-627`; May 2019 HL Paper 1 TZ2 Q27),
  cannot be tagged: its image holds only the four answer options (the stem was cropped away during extraction). It is
  marked unreadable and stays untagged. Fix the crop in Drive or the extraction, then delete its line in
  `tagging/raw/physics-p1a.jsonl` and tag it again.
- Concept names are open vocabulary (about 3,300 distinct). `scripts/concepts.py --ai` merges near-duplicates for a few cents.

## 1999 papers and the full-text sidecar

- **1999 papers are scans** (no text layer). `scripts/scan_read.py` (workflow 10) reads each page with Claude vision and saves the raw
  answer in `tagging/scan/<file id>.json` (US$4.21 for all 338 pages); `scripts/ingest_ib_scan.py` turns that into questions with no
  AI: question crops, separate figure crops, mark-scheme crops, and the full text. Re-running skips questions already in a bank.
  Imported: 140 multiple choice (1A) and 112 structured/option questions (Bank 2). Paper 3 of 1999 has options A-H (HL D-H) only.
- **Two-level labels:** 1999 Paper 2 section B prints "B1. 1." and "B1. 2." (two questions under one label). They are stored as
  `B1.1`, `B1.2`.
- **Known rough edges:** some crops include the "SECTION B" banner or the "(This question continues...)" line; the model's mark-scheme
  mark lists are unreliable (question totals come from the paper); HL May 1999 Paper 2 B2.1 has no mark scheme found; five mark-scheme
  items had no position and were cropped as the whole page; figure descriptions are approximate (shapes right, positions rough).
  Not de-duplicated: questions shared by SL and HL papers appear twice.
- **Full-text sidecar** `tagging/fulltext/<bank>.json` ({question id: text, ms_text, figures, source}) covers every question in
  every bank. 1999: `source: "vision"` (clean text, LaTeX equations, figure descriptions). 2000-2026: `source: "text-layer"`
  (free, from the PDF, by `scripts/build_fulltext.py`); equations and graphs come out as scattered fragments, so retagging from it
  is reliable for wording but not for diagrams. Mark-scheme text is as the PDF gives it. The site does not load these files.
- 1999 questions are tagged (raw tags, concept names) but have **no difficulty band yet**.

## Old-topic crosswalk

`scripts/build_crosswalk.py` (no AI) writes `tagging/crosswalk.md` / `crosswalk.csv`: for every old sub-topic code the tagger recorded, where
its questions landed in the current guide. It is evidence of what the tagger did, not an official table. Old codes with no title are not in
the 2016 guide (the tagger used 2009/1999 numbering for older papers, or the code is noise, e.g. old "topic" E/F rows with 1-2 questions).
Re-run it after any re-derive of the tags.
