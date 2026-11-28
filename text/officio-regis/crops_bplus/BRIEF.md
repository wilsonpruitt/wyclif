# B+ crop read: *De officio regis* (Pollard & Sayle 1887), 2026-11-28

Each item is a place where a blind transcription (`bt`) disagrees with Fordham's text and/or the six-scan OCR
vote (`vote`), or has words neither has. Decide what the PRINT has. The red box marks the whole printed line;
the word(s) are in the item's `forms`. Read the whole line, exactly as printed (medieval spelling, no normalising).

**Inputs:** `text/officio-regis/crops_bplus/sheet_NNN.jpg` + `sheet_NNN.tsv` (columns `n page pos rule forms`).
If a strip is not enough, the full page is `text/officio-regis/raw/leaves/nLLLL.jpg` (LLLL = page + 35, four
digits). Read no other file.

**`reading`, by rule:**
- `SUB` / `BT-ONLY`: the print's words for the `bt=` run, exactly as printed. If the print has the `bt` words,
  `reading` = the `bt` run. If the print has nothing there (the transcriber added it), `∅`. Main-column text only:
  margin side-notes, margin sigla and footnotes are never the reading.
- `AGREE`: Fordham and the vote agree with each other against `bt`. Same as SUB: the print's words for the `bt=` run.
  These are the likeliest transcription errors (the reader "correcting" the print). Read each letter.
- **A word broken at the line end: the reading is the WHOLE word**, never the fragment (`doc-` is wrong).
- **A number inside the column is text** (*Matth. xvii*, `2°`), never a margin numeral.

**Output:** `text/officio-regis/bplus_decisions.tsv`, header `page	pos	rule	forms	reading	note`, one row per
sheet row, `page pos rule forms` copied EXACTLY from the sheet `.tsv` (tabs; never retype `forms`, copy it). `note`:
what the ink showed, briefly ("print = bt" when the transcription was right). Write the file once at the end
(a Python script that copies the four columns from the sheet files and adds yours is the safe way).

**This volume (Pollard & Sayle):**
- `*` in a text line = manuscript folio change, never a reading; margin sigla (`Fol. 105 a.`, `15 b.`, `G.`) and the
  margin scripture references are never readings.
- `†` = the editors' crux: print, keep it. Editors' square brackets in a word (`domin[i]um`) are printed: keep them.
- Superscript `^N` in `bt` = a printed footnote figure; Fordham and the OCR often lose or misread them (`20` for `2°`,
  a figure glued to the word). A degree sign after a numeral is written `°` (`2°`, `vi°`), a raised a as `ᵃ`.
- Old-style figure `1`/`i`/`I` before a book name (*1 Regis*): take the `bt` form; don't spend time on it.
- Damaged type: a letter whose ink is broken but whose space and remains are there is the letter. A genuine
  misprint stays as printed.
- p. 1 item `De Officio Regis.`: the printed title above the text (a heading, not a running head): `reading` = bt if printed.

## Second task: line numbers on 11 pages (same agent, after the sheets)

The transcription marks a printed line number (5, 10, 15 …, in the margin) on the line its baseline is level with.
On these pages the marker disagrees with a count of the lines from the top. For each, open the full page
(`raw/leaves/nLLLL.jpg`, crop with `sips` into a scratch dir outside `text/` if needed), count the printed text
lines from the top of the column (a chapter heading counts as a line only if the numbers show the print counts it),
and say which line the printed number truly stands level with:

| page | printed number | the transcription's line count there |
|---|---|---|
| 6 | 20 | 19 |
| 16 | 30 | 31 |
| 18 | 30 | 31 |
| 24 | 20 | 21 |
| 35 | 10 and 20 | 11 and 19 |
| 72 | 20 | 21 |
| 74 | 25 | 30 (!) |
| 118 | 25 | 26 |
| 147 | 25 | 26 |
| 151 | 20 | 21 |
| 206 | 5, 10, 20 | 6, 11, 19 |
| 244 | 5 | 6 |
| 247 | 35 | 34 |

Write `text/officio-regis/marker_check.tsv` (page, number, level_with_line_count, first_words_of_that_line, verdict)
where verdict is `print irregular` (the printed numbers really are off: leave it), `bt line missing/extra` (the
transcription has a line too few or too many: say which), or `bt marker misplaced` (say which line it belongs on).
Write it once.

**Report back** (short): rows written, how many the transcription had right, every row where it was wrong
(page, bt, print), any you could not decide; and the marker verdicts.
