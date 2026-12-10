# Plan: importing the pre-2016 papers cheaply (December 2026)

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
