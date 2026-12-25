# B+ transcription: volume notes for *De blasphemia* (ed. M. H. Dziewicki, 1893)

Read with `scripts/w3/BT-BRIEF.md` (which governs). SLUG `blasphemia`, OFFSET 43 (p. 1 = n0044, p. 2 = n0045,
plate-checked 2026-12-24). Text pp. 1–288, eighteen chapters; p. 288 ends with *Explicit hoc opusculum …* (copy any
explicit as text, body lines, not headings).

- **Margins, all OUT.** The layout alternates by page. On ODD pages the English side-notes stand in the RIGHT margin, and
  the LEFT margin carries the line numbers together with manuscript folio sigla (`29ᵃ`, `A 37ᶜ`) and scripture
  references (`4 Reg. XVIII, 17—37`, `Matth. IX, 3`). On EVEN pages the side-notes stand in the LEFT margin and the line
  numbers, sigla and scripture references in the RIGHT (`Ps. CXLVI, 1`, `B.`, `1 Tim. I, 13`). None of these is text.
- ⚠ **Line numbers share their margin with sigla and scripture references**, often printed in small stacked pieces
  (`Ps.` / `CXLVI,` / `1` beside lines 11–13; `1 Tim.` / `I, 13`). A line number is a bare 5, 10, 15 … in sequence. A
  number that is part of a reference (`I, 13`, `XXVI, 65`) or a folio (`29ᵃ`) is NOT a line marker. Count the lines
  from the top to check.
- **Folio bars** `|` inside the text pair with the margin sigla: leave them out, and leave no gap: a bar inside a word
  joins the word (`fru | ctibus` → `fructibus`); a bar before a comma leaves no space before it (`naturalis, que`).
- **Single capital letters in the margin** (`B.`, `C.`) are margin marks: out.
- **No footnote figures.** The apparatus at the page foot is keyed by LINE number (`2. succincte C.`), in tiers
  (readings; then the editor's notes, which may be English: `3. I should have preferred …`; sources: `12. St. Aug.
  Enarratio …`). All of it is OUT; there are no `^N` marks in this volume.
- **Italics** (quotations, words discussed: *insipiens detraccio honoris domini*, *blas*, *Primo*) are written as plain
  text: no markup.
- **Quotation marks** as printed: the edition uses both “…” and the low-high „…“ form (`„blasfemum“`); copy what stands.
- **Superscripts:** ordinals as modifier letters as printed: `4ᵗᵒ Reg.`, `Thym. 1°`, `79ᵃ distinccione`.
- **Headings:** chapters are headed `CAPITULUM PRIMUM.`, `CAPITULUM SECUNDUM.` …: write each as a `# ` line exactly as
  printed, keeping the capitals. Is the heading line counted in the line numbers? The printed numbers decide (on pp. 1 and
  41 it IS counted: the printed 5 stands beside the fourth body line). Put each marker where the print has it.
- ⚠ **The edition prints the manuscript's spellings; copy them, never the classical form.** Expect *blasfemia*, *aput*,
  *sicud*, *michi*, *eciam*, *Cristus*, *anticristus*, *Thym.*, *-cio* for *-tio*, *symonia*, *wlt*. Read each letter:
  measured on earlier volumes, nearly every transcription error was a reader "correcting" a form.
- **A word broken at the line end:** write the fragment with its hyphen and start the next line with the rest; when you
  report a reading, the reading is the WHOLE word. **A number inside the column is text** (`psalmo 146`, `Act. 12`, `4ᵗᵒ`).
- **Write each page once with the Write tool**, format checked before writing: a second write may be refused.
- ⛔ **Touch only YOUR pages.** No command (sed, python) over `bt/p*.txt` or any glob: other agents write there at the
  same time. Fix your own page by naming its file. Keep any working notes in a file named for your pages
  (`/private/tmp/claude-501/s/979677683763/scratchpad/bt-pNNN-notes.txt`), never a shared name.
- Anything this format cannot hold (a gloss in small type in the column, a table, a page with no line numbers): name
  the page in your report.
