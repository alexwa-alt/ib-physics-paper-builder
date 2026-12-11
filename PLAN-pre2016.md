# Plan: importing the pre-2016 papers cheaply (December 2026)
> **Update (December 2026):** the banks were reorganised into 1A, 1B and 2 (see `PLAN-bank-reorganisation.md`). The old Paper 1 questions
> (2009-2024) now sit in `physics-p1a`, and the old Paper 3 (options only before 2016) in `physics-p2`; names below that mention
> `physics-p1` or `physics-p3` mean those. The pre-2016 questions are not tagged yet, so they are hidden by the default Syllabus status filter.

## What I found (checked, not assumed)
- The pre-2016 papers are **already in the release PDFs** (the 35 `ib_physics_compiled_part*.pdf` files made by the Apps Script).
  The Drive folders go back to 1999, and the compiled PDFs contain every session from May 1999 to November 2015:
  **276 question papers** (92 each of Paper 1, 2 and 3; SL and HL; 7,343 pages). Nothing needs to be re-compiled or re-uploaded.
- **264 of the 276 papers have a text layer** (the selectable text inside a PDF, as opposed to a photo of a page). Only the 12 papers
  from 1999 are scans. So no OCR (reading text out of pictures) is needed for 2000-2015, and the existing splitter, which finds each
  question number in the text layer, should work with little change. Splitting uses no AI and costs nothing.
- Because the text layer exists, **tagging can send the question's text instead of its image** (fewer tokens, so cheaper). Images are
  only needed where a question has a figure.

## Why it is worth doing
Many pre-2016 questions (kinematics, circuits, waves, thermal) are still in the current syllabus. The "Syllabus status" filter
already hides the rest by default and groups it as Legacy, so adding these questions mostly adds usable current questions.
Expect the bank to grow by roughly 2.5 times before merging SL/HL repeats (my estimate: 6,000 to 8,000 questions; the splitter
will give the exact number).

## Phases
1. **Pilot, free.** Split three sample sessions (May 2003, May 2008, May 2013) into a scratch bank, with no AI. This tests the three
   layout families (2000-03, 2004-08, 2009-15) and shows what breaks.
2. **Splitter changes, free.** Remove the `from_year` limit; fix what the pilot shows. The known gaps:
   - Paper 3 before 2016 numbers questions per option (A1, B2 ...) and each question records its option;
   - the mark schemes before 2016 are prose, not the 2016+ table, so first read only the multiple-choice answer key (cheap and the most
     useful) and crop structured mark schemes by question number as a second step;
   - store each question's text (from the text layer) next to its image, so tagging can use it.
3. **Import 2009-2015 first** (7 years, about 40% of the volume, and the closest to the 2016 syllabus), check, then 2000-2008.
   Skip 1999 (scans) unless wanted.
4. **Tag with the raw-tagging system** (no changes to the design): text-only for most questions, the image added when the question has
   a figure. Cost estimate: US$0.001 to 0.003 per question, so about **US$8 to 20 for everything, about US$4 to 8 for 2009-2015**.
   Cheaper settings: Haiku for multiple-choice and for Paper 3 options (mostly legacy, only the rating matters), Sonnet low only
   for Paper 2, batch pricing, the same cap (`max_usd`).
5. **Merge repeats** (SL/HL and TZ1/TZ2 copies) with `merge_duplicates.py --by-image`, then re-derive the tags (free).

## Decisions and prerequisites
- Which years: all of 2000-2015 (recommended in two steps), or only 2009-2015?
- Era dates in `eras.yaml` (`guide2009`, `guide1999`) are still unverified; they only change the era label, not the currency rating.
- Size: images add roughly 300 MB (now 191 MB); fine for a school server, near GitHub Pages' 1 GB limit if Pages is used.

## Pilot results (free, no AI spend)

Run on May 2003, May 2008 and May 2013 (TZ1), plus a dry run of Papers 2 and 3 over all of 1999-2015.

- **Nothing is wrong with the Drive files for 2003 Paper 2.** The "2-page file" was a bug in `find_files`, which treated
  an exam page headed "SECTION A" as a divider. Fixed (with a test). All 276 pre-2016 papers are the expected length.
- **Paper 1** (`ingest_ib_mcq.py`) works unchanged except that 2003-era pages are wider than the fixed crop. Years before 2016
  now use the adaptive crop from `ingest_ib_old.py`. A few images lose a few pixels at the very bottom edge (to check).
- **Papers 2 and 3, 2000 to May 2013** (`ingest_ib_old.py`, new): 74 of 88 papers per component read correctly
  (about 530 Paper 2 questions and 1,550 Paper 3 questions across 2000-2015 once the newer papers are added).
- **Nov 2013 to 2015** (14 papers per component) use the newer numbered layout. The 2016+ splitter reads their questions,
  but their mark schemes are prose, not tables, so a hybrid is still needed.
- **Mark totals**: about 20% of Paper 2 and 14% of Paper 3 questions have a mark-scheme total that disagrees with the
  paper's `[n]` total. 2000-2002 schemes are counted about double (layout difference). These only affect the marks shown.
- **Image size**: about 465 MB in total, not 300 MB. Run `compress_images.py` after import.
- 1999 papers are scans: skipped.


## Outcome (December 2026)
- 2000-2015 imported (1999 not: scans). Tagged with Claude from the page images (Haiku for multiple choice, Sonnet for
  structured): about US$9.7 for 2009-2015 and US$9.7 for 2000-2008, plus about US$0.5 for a second try on the leftovers.
- The banks were merged into 1A, 1B and 2 while this ran (PR 6); `scripts/remap_raw.py` and `decode_groups` in
  `scripts/tag_raw.py` translate ids from before the merge through `site/data/id_map.json`.
- Concepts were merged again afterwards (workflow 2f) and difficulty re-ranked (workflow 9).
- Still open: 1999 scans, the 1999 and 2009 syllabus guides, the 74 untagged questions, the missing answer letters.
