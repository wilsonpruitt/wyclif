# B+ transcription: volume notes for *De civili dominio* II (ed. J. Loserth, 1900)

Read with `scripts/w3/BT-BRIEF.md` (which governs, except where this file adds to it). SLUG `civ-dom-2`, **OFFSET 7**
(leaf = page + 7: p. 1 = n0008, p. 2 = n0009, plate-checked 2026-12-29). Scope: pp. 1–283: chapters I–XVIII (pp. 1 to
about 275), then the manuscript's own table of chapters, `INCIPIUNT CAPITULA LIBRI 4TI.` (about p. 275 to p. 283).

## Part 1: the text column → `text/civ-dom-2/bt/pNNN.txt`
- **Margins, all OUT.** English side-notes (outer margin: right on odd pages, left on even), manuscript folio sigla
  (`153ᵃ`, `Fol. 153ᵃ`) and single capital section letters (`A`, `B`).
- ⚠ **Line numbers** 5, 10, 15 … stand on the LEFT on odd pages and on the RIGHT on even pages, in the same margin as the
  sigla. A siglum (`153ᶜ`) or a letter is NOT a line marker. Count lines from the top to check: **the chapter heading line
  IS counted** (p. 1: heading = 1, *temporales possent* = 5; p. 2: *corporis fricacionem* = 5, *sim, tum quia* = 10).
- **Headings:** `CAPITULUM PRIMUM.`, `CAPITULUM SECUNDUM.` …: a `# ` line exactly as printed, capitals kept.
- **Folio bars** `|` inside the text: leave them out and leave no gap: a bar inside a word joins the word.
- **No footnote figures**, no `^N`: the foot is keyed by LINE number.
- **Italics** as plain text, no markup.
- **Scripture and law references printed inside the column** (`Joh. XI, 42`) are TEXT: copy them as printed.
- **The running head** (`2 DE CIVILI DOMINIO. [CAP. I.`, `CAP. I.] LIBER SECUNDUS. 3`) and the printer's signature at the
  foot (`De Civili Dominio. II. 1`) are out.
- **The table of chapters IS text:** its heading as a `# ` line, the body like any other; side-note labels out. The volume's
  text ends on p. 283 (`… Amen.`).
- ⚠ **Loserth prints the manuscript's spellings; copy them, never the classical form.** Both forms of a word may stand on
  one page (*mihi* and *michi*, *apud* and *aput*). Expect *sicud*, *eciam*, *tocius*, *-cio* for *-tio*, *Bernhardus*,
  *Anshelmus*, *legittime*, *inpossibile*. Read each letter: nearly every transcription error on earlier volumes was a
  reader "correcting" a form.
- **Marker order:** number first: `5| temporales …`, `15| ¶Sed demum …`. Markers ONLY on lines with a printed number.

## Part 2: the page foot → `text/civ-dom-2/foot/pNNN.txt` (written AFTER that page's text file)
The foot has two tiers, both keyed by line number: the manuscript's readings (`1. Cod.: cogitarem; rogarem in marg.`),
then the sources (`1. De Civili Dominio I, 265 et seqq.`). Copy both in full, one entry per line, joining the print's line
breaks, `---` between the tiers:
```
1. Cod.: cogitarem; rogarem in marg. with mark of reference.
5-6. Cod.: aufugere temporalia.
---
1. De Civili Dominio I, 265 et seqq.
8. Cf. Serm. III, 188, 189.
```
- Read the figures with care (3 / 5 / 8, 1 / 7): they are the only link to the text. If an entry's word stands on a
  different line of the page, copy the printed number and add ` [word stands at l. N]`.
- A page with only one tier: keep the `---` line and leave the other side empty. No foot at all: write `(no foot)`.
- An entry that runs on to the next page: copy what this page prints. Unreadable: `[?word]`.

## Working rules
- Page image: `text/civ-dom-2/raw/leaves/nLLLL.jpg`. View a page once, then write its two files with the Write tool, format
  settled before writing (a second write may be refused). If the foot is too small to read, make ONE crop of the lower part
  in your own scratch folder and view that.
- ⛔ Touch only YOUR pages' files; never a command over a glob. Open nothing else in `text/`, `chunks/`, `sources/`.
- Report in under 120 words: pages done; `[?…]` marks; headings (page, line); odd forms you kept that look like misprints;
  anything the format could not hold.
