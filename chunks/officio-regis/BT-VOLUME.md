# B+ transcription: volume notes for *De officio regis* (ed. A. W. Pollard & C. Sayle, 1887)

Read with `scripts/w3/BT-BRIEF.md` (which governs). SLUG `officio-regis`, OFFSET 35 (p. 1 = n0036; p. 66 = n0101,
plate-checked 2026-11-28). Text pp. 1–281; p. 281 ends *Finitur, De Officio Regis.*

- **Margins, all OUT.** The layout alternates by page: on even pages the line numbers stand in the RIGHT margin and
  the English side-notes in the left; on odd pages the line numbers stand in the LEFT margin, the English side-notes
  in the right, and the left margin also carries manuscript folio sigla (`Fol. 105 a.`, `2 b.`) and scripture
  references (`Matt. xvii. 24–27.`, `De Eccl. 22 (148 d.) p. 146.`). None of these is text.
- ⚠ **Folio sigla stand in the SAME margin as the line numbers** (p. 66: `ad 15 b.` at line 2, where `15 b.` is
  folio 15b, not line 15; p. 1: `2 b.` beside line 5). A line number is a bare 5, 10, 15 … in sequence; a number
  followed by `a.`/`b.`, or out of sequence, is a siglum: no marker. Count lines from the top to check.
- **Asterisk `*` in a text line** marks where a manuscript folio changes (it pairs with a margin siglum): leave it
  out, like the folio bars.
- **Footnote figures ARE printed** (`versibilia¹`, `virtutes ²`): the apparatus at the page foot is keyed by them
  (`¹ visibilia, B.`). Write each as `^N` right after its word (`versibilia^1`). The apparatus itself is OUT.
- **Editors' square brackets inside a word** (`domin[i]um`) are printed: copy them as printed.
- **Manuscript glosses printed in small type** below the text (p. 13: *Glossa inferiori margine fol. 4 b c prima manu
  scripta. Super hoc processu …*): OUT of the column, like the apparatus; name the page and the gloss's first words in
  your report so it can be handled separately.
- **Small capitals** (the first word of a chapter: CONSEQUENTER, SED) are written in ordinary case (`Consequenter`).
- **Headings:** p. 1 has the title `# De Officio Regis.` and no chapter heading (chapter I begins directly).
  Later chapters are headed `CAPITULUM N.` (one in brackets: `[CAPITULUM II.]`, one spelled out: `CAPITULUM
  DECIMUM.`): write each as a `# ` line exactly as printed, keeping the capitals (the small-capitals rule above is
  for the body only). The closing `Finitur, De Officio Regis.` is a `# ` line.
- **Line numbers restart on each page.** Whether a heading line is counted: the printed numbers decide.
- ⚠ **The edition prints the manuscript's spellings; copy them, never the classical form** (measured on *Civ. dom.*:
  *improperat* for the printed *inproperat*, *apud* for *aput*). Expect *in-* before *p/b* (*inprimis*), *eciam*,
  *set*, *sicud*, *michi*, *-cio* for *-tio*, *cristiane*, *armoniam*. Read each letter.
- **A word broken at the line end:** write the fragment with its hyphen and start the next line with the rest; when
  you report a reading, the reading is the WHOLE word. **A number inside the column is text** (*Matth. xvii*, `2°`).
- **Write each page once with the Write tool**, format checked before writing: a second write may be refused.
- ⛔ **Touch only YOUR pages.** No command (sed, python) over `bt/p*.txt` or any glob: other agents write there at
  the same time. Fix your own page by naming its file.
- **A chapter may begin with no heading** (p. 46: small-capital *Habito* at line 5, no CAPITULUM line): write `¶`
  and the word in ordinary case, invent no heading, and name the page in your report.
