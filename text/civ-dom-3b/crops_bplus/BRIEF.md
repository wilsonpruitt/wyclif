# B+ crop read: *De civili dominio* III, tome 2 (Loserth 1904), 2026-12-24

Each item is a place where a blind transcription (`bt`) disagrees with the two-scan OCR vote (`vote`), or has words
the vote lacks. There is NO Fordham text for this volume (`fordham=` is always empty). Decide what the PRINT has.
The red box marks the whole printed line; the word(s) are in the item's `forms`. Read the whole line, exactly as
printed (medieval spelling, no normalising).

**Inputs:** `text/civ-dom-3b/crops_bplus/sheet_NNN.jpg` + `sheet_NNN.tsv` (columns `n page pos rule forms`).
If a strip is not enough, the full page is `text/civ-dom-3b/raw/leaves/nLLLL.jpg` (LLLL = page − 355, four digits: p. 377 = n0022).
Read no other file.

**`reading`, by rule:**
- `SUB` / `BT-ONLY`: the print's words for the `bt=` run, exactly as printed. If the print has the `bt` words,
  `reading` = the `bt` run. If the print has nothing there (the transcriber added it), `∅`. Main-column text only:
  margin side-notes (English), margin sigla (`A 37ᶜ`, `B 49ᵃ`, single letters `B.`, `I.`), margin scripture references
  and the footnotes are never the reading. Many `vote=` forms are garbage from side-notes glued into the column
  (`biasphemyand`): ignore them and read the print.
- **A word broken at the line end: the reading is the WHOLE word**, never the fragment (`doc-` is wrong).
- **A number inside the column is text** (`Jac. I`, `79ᵃ`, `X°`, `centum 50`), never a margin numeral.
- Ordinals are written with modifier letters / degree sign as in `bt` (`79ᵃ`, `X°`, `4ᵒʳ`, `53ᵘˢ`); old-style figure
  `o` in a number is a zero (`5o` = `50`).
- Folio bars `|` are not text; a word the bar splits is one word.
- Damaged type: a letter whose ink is broken but whose space and remains are there is the letter. A genuine
  misprint stays as printed. Never "correct" a medieval spelling (*aput*, *apostota*, *sicud*, *sangwis*, *con-*
  before *p*): it is what the edition prints.
- A heading item (`CAPITULUM …`): the reading is the heading as printed, if it is printed.

**Output:** your own file, named in your task (`text/civ-dom-3b/bplus_decisions.partN.tsv`), header
`page	pos	rule	forms	reading	note`, one row per sheet row of YOUR sheets, `page pos rule forms` copied EXACTLY from
the sheet `.tsv` (tabs; never retype `forms`: copy it). `note`: what the ink showed, briefly ("print = bt" when the
transcription was right). Keep any working notes in a file named for your part (`dec.partN.txt`), never a shared name. Write the file once at the end: a Python script that copies the four columns from the
sheet files and adds yours is the safe way. Report: sheets done, rows, how many differ from `bt`, and any doubt.
