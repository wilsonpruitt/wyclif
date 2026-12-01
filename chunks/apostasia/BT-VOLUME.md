# B+ transcription: volume notes for *De apostasia* (ed. M. H. Dziewicki, 1889)

Read with `scripts/w3/BT-BRIEF.md` (which governs). SLUG `apostasia`, OFFSET 39 (p. 1 = n0040; p. 61 = n0100,
plate-checked 2026-12-01). Text pp. 1–254, seventeen chapters; p. 254 ends *Explicit Tractatus de Apostasia Magistri
Johannis Wiclef doctoris ewangelici.* (copy it as text, a body line, not a heading).

- **Margins, all OUT.** The layout alternates by page. On ODD pages the English side-notes stand in the RIGHT margin, and
  the LEFT margin carries the line numbers together with manuscript folio sigla (`A 37ᶜ`, `B 49ᵃ`) and scripture
  references (`Jac. I, 27`, `Prov. VI, 12—14`, `Job. XXXIV, 18`). On EVEN pages the side-notes stand in the LEFT margin
  and the line numbers, sigla and scripture references in the RIGHT. None of these is text.
- ⚠ **Line numbers share their margin with sigla and scripture references**, which are often printed in small stacked
  pieces (`Jac.` / `I, 27` beside lines 9–10; `A 37ᵇ` / `B 49ᵇ`). A line number is a bare 5, 10, 15 … in sequence. A
  number that is part of a reference (`I, 27`, `VIII, 27`) or a folio (`B 128ᵈ`) is NOT a line marker. Count the lines
  from the top to check.
- **Folio bars** `|` inside the text pair with the margin sigla: leave them out, and leave no gap: a bar inside a word
  joins the word (`fru | ctibus` → `fructibus`); a bar before a comma leaves no space before it (`naturalis, que`).
- **Single capital letters in the margin** (`B.`, `C.`, `I.`) are margin marks: out.
- **No footnote figures.** The apparatus at the page foot is keyed by LINE number (`2. perscrutando BE.`), in two tiers
  (readings, then sources: `13. Decr. Grat. …`). The apparatus is OUT; there are no `^N` marks in this volume.
- **Italics** (quotations: *Si quis*, *apostasie*, *retro*) are written as plain text: no markup.
- **Superscripts:** ordinals as modifier letters as printed: `79ᵃ distinccione`, `Jacob. 1°`, `Actuum X°`.
- **Headings:** chapters are headed `CAPITULUM PRIMUM.`, `CAPITULUM SECUNDUM.` … : write each as a `# ` line exactly
  as printed, keeping the capitals. Is the heading line counted in the line numbers? The printed numbers decide
  (on p. 1 it is not: line 5 is the fifth body line).
- **Small capitals** at a chapter opening, if any, in ordinary case.
- ⚠ **The edition prints the manuscript's spellings; copy them, never the classical form.** Expect *aput*, *apostota*,
  *apostotare*, *sicud*, *michi*, *eciam*, *ewangelium*, *sangwis*, *tingwere*, *-cio* for *-tio*, *symonia*. Read each
  letter: measured on earlier volumes, nearly every transcription error was a reader "correcting" a form.
- **A word broken at the line end:** write the fragment with its hyphen and start the next line with the rest; when you
  report a reading, the reading is the WHOLE word. **A number inside the column is text** (`Jac. I`, `79ᵃ`, `X°`).
- **Write each page once with the Write tool**, format checked before writing: a second write may be refused.
- ⛔ **Touch only YOUR pages.** No command (sed, python) over `bt/p*.txt` or any glob: other agents write there at the
  same time. Fix your own page by naming its file.
- Anything this format cannot hold (a gloss in small type in the column, a table, a page with no line numbers): name
  the page in your report.
