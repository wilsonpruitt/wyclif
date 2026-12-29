# B+ transcription: volume notes for *De oratione et ecclesiae purgatione* (Polemical Works I, ed. R. Buddensieg, 1883)

Read with `scripts/w3/BT-BRIEF.md` (which governs, except where this file adds to it). SLUG `oratione-et-purgatione`,
OFFSET 119 (p. 342 = n0461). Text pp. 342–354, five chapters. **One manuscript only (E)**, so the foot figures are few and
start again with each chapter.

## Part 1: the text column → `text/oratione-et-purgatione/bt/pNNN.txt`
- **The column ends at the first short rule.** Below it come two tiers of footnotes: letters (*a*, *b*: sources), then,
  under a second rule, figures (readings of the manuscripts). None of that goes in `bt/`.
- **Footnote FIGURES** (small raised italic numerals, 1–99+, running through a chapter) → `^N` right after the word
  (`omnisciens^6 et omnivolens^7`; after a comma or colon if printed there: `sacra,^8`). Get every one; the numbers run
  in sequence, so check that none is missing. A figure printed before its word stays before it (`^2Motus`).
- **Footnote LETTERS** (small raised italic *a*, *b*, *c* …, keyed to the upper foot tier) → LEAVE OUT of the text
  (`Ioh. 13ᵇ` prints 13 + note letter b: write `Ioh. 13`). The foot file records where each stood. If a raised
  letter has no entry in the upper foot tier, it is text: keep it and report it.
- **Line numbers** 5, 10, 15, 20 stand in italics in the outer margin (right on even pages, left on odd), level with
  their line. Heading lines are NOT counted. A page has about 23 lines.
- **Bars** `|` and `||` inside the text, and the marks `|| E fol. 68ᵇ` in the margin, are manuscript divisions: OUT, no
  gap left inside a word.
- **Headings** `CAP. II.` → `# CAP. II.` On p. 342 every line above the first body line is a `# ` line, as printed; scrambled
  words, if any, are what the print has. A closing colophon, if printed in the column, is copied letter for letter, `¶` before its
  first line.
- **Dashes** ` — ` in the text: keep, with a space each side. **Parentheses** and italic words inside them (the editor's
  own conjectures) as printed: `(word)`.
- The page-foot signature (`Wiclif, Polemical Works.   2`) is OUT.
- ⚠ **The print's spellings, never the classical form:** *Cristus*, *deus* with small d, *fundacio*, *sangwine*, *michi*,
  *hii*/*hiis*, *ypocrita*, *dyabolus*, *eciam*, *dileccio*, *anticristus*, *Iesu* with I. u/v and i/j as printed. An
  odd form is usually what the page prints: copy it.

## Part 2: the page foot → `text/oratione-et-purgatione/foot/pNNN.txt` (written AFTER that page's text file)
Copy both tiers in full, one entry per line, joining the print's line breaks:
```
a [acute, l. 8]: see Matthew, E. W. h. u. 313
---
2 fuerunt multi f secte per Cristo contrarie (sic) cod.
5 quam ex defectu (ud.) ex cod., quam is corr. into que
```
- Upper tier: letter, then in square brackets the text word it follows and its line, then the note as printed.
- `---` between the tiers. Lower tier: figure, then the readings as printed. The print separates readings with a wide
  space: write ` | ` there. The only siglum is `E` (hands `E¹`, `E²`) or `cod.`; a raised figure after a siglum
  is a hand: `E¹`, `α²`. Italic editorial words (*om.*, *in mar.*) as plain text.
- An entry that runs on from the previous page or on to the next: copy what this page prints.
- `CAP. II.` printed inside the foot marks where a chapter's own numbering starts: give it its own line.
- A note marked `*)`, `**)` below the figures (if any) follows them, one per line, with its mark.
- An upper-tier entry printed without its letter (often a chapter's first) gets it in the bracket form: `a [19, l. 1]: v. 17`.
- Unreadable: `[?word]`.

## Working rules
- Page image: `text/oratione-et-purgatione/raw/leaves/nLLLL.jpg`, LLLL = page + 119. View a page once; write its two
  files with the Write tool, format settled before writing. If the foot is too small to read, make ONE crop of the
  lower half in your own scratch file and view that.
- ⛔ Touch only YOUR pages' files; never a command over a glob. Open nothing else in `text/`, `chunks/` or `witnesses/`.
- Report in under 120 words: pages done; `[?…]` marks; missing or repeated footnote figures; headings and short pages;
  anything the format could not hold.
