# B+ crop read: *De civili dominio* I (Poole 1885), 2026-11-24

Each item is a place where a blind transcription (`bt`) disagrees with Fordham's text and/or the two-scan OCR
vote (`vote`), or has words neither has. Decide what the PRINT has. The red box marks the whole printed line;
the word(s) are in the item's `forms`. Read the whole line, exactly as printed (medieval spelling, no normalising).

**Inputs:** `text/civ-dom-1/crops_bplus/sheet_NNN.jpg` + `sheet_NNN.tsv` (columns `n page pos rule forms`).
If a strip is not enough, the full page is `text/civ-dom-1/raw/leaves/nLLLL.jpg` (LLLL = page + 39, four
digits). Read no other file.

**`reading`, by rule:**
- `SUB` / `BT-ONLY`: the print's words for the `bt=` run, exactly as printed. If the print has the `bt` words,
  `reading` = the `bt` run. If the print has nothing there (the transcriber added it), `∅`. Main-column text only:
  margin side-notes, margin sigla and footnotes are never the reading.
- `AGREE`: Fordham and the vote agree with each other against `bt`. Same as SUB: the print's words for the `bt=` run.
  These are the likeliest transcription errors (the reader "correcting" the print: *improperat* for the printed
  *inproperat*, *apud* for *aput*). Read each letter.
- `OMIT`: the words the print has after `after=` that the transcription left out, or `∅` if none.

**Output:** the decisions file named in your task, header `page	pos	rule	forms	reading	note`, one row per
sheet row, `page pos rule forms` copied EXACTLY from the sheet `.tsv` (tabs; never retype `forms`, copy it). `note`:
what the ink showed, briefly ("print = bt" when the transcription was right). Write the file once at the end.

**Report back** (short): rows written, how many the transcription had right, every row where it was wrong
(page, bt, print), any you could not decide.

**This volume (Poole):**
- `*` in a text line = manuscript folio change, never a reading; margin sigla (`[107B`, `C`, `57A`) are never readings.
- `†` = Poole's crux: print, keep it.
- Fordham's text ends at p. ~300 and often carries Poole's footnote words into the column (p. 1's long `fordham=`
  run is a footnote): the PRINT's column decides, not Fordham.
- Old-style figure `1`/`i` before a book name (*1 Cor.* / *i Cor.*): take the `bt` form; don't spend time on it.
- Damaged type: a letter whose ink is broken but whose space and remains are there is the letter (*leg·s* = *legis*).
  A genuine misprint stays as printed.
- Pp. 443–460 are the medieval *registrum* (summary of chapters); chapter numerals in their margin are not text.
