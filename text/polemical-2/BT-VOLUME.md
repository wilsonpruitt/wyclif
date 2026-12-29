# B+ transcription: notes for *Polemical Works* II (ed. R. Buddensieg, 1883), all fifteen tracts

Read with `scripts/w3/BT-BRIEF.md` (which governs, except where this file adds to it). SLUG and pages: your task.
**Leaf = page − 371** (p. 400 = n0029). Page image: `text/SLUG/raw/leaves/nLLLL.jpg` (four digits).

## Part 1: the text column → `text/SLUG/bt/pNNN.txt`
- **The column ends at the first short rule.** Below it come two tiers of footnotes: letters (*a*, *b*: sources), then, under a
  second rule, figures (readings of the manuscripts). Sometimes only one tier. None of that goes in `bt/`.
- **Footnote FIGURES** (small raised italic numerals, 1–99+, running through a chapter) → `^N` right after the word
  (`omnisciens^6 et omnivolens^7`; after a comma or colon if printed there: `sacra,^8`). Get every one: they run in sequence, so
  check that none is missing. A figure printed before its word stays before it (`^2Motus`).
- **Footnote LETTERS** (small raised italic *a*, *b*, *c* …, keyed to the upper foot tier) → LEAVE OUT of the text (`Ioh. 13ᵇ` prints 13 +
  note letter b: write `Ioh. 13`). The note letter *o* looks like a degree sign: check the letter sequence. A raised letter with no entry
  at the foot is text: keep it and report it.
- **Line numbers** 5, 10, 15, 20 stand in italics at the outer edge, often close against the text (`5per annos` = line 5, *per annos*).
  Heading lines are NOT counted. A page has about 20–25 lines.
- **Bars** `|` and `||` inside the text, and `|| C fol. 20ᵃ` in the margin, are manuscript divisions: OUT, no gap left inside a word.
- **Headings** `CAP. II.` → `# CAP. II.` On a tract's first page every line above the first body line is a `# ` line, as printed; where
  words there or in a closing colophon are scrambled (*Pexlitic responosi*), that is what the print has: copy letter for letter. A closing
  colophon printed in the column: `¶` before its first line.
- **Dashes** ` — ` in the text: keep, a space each side. **Parentheses** and italic words in them (the editor's conjectures) as printed.
- The page-foot signature (`Wiclif, Polemical Works.   26`) is OUT.
- ⚠ **The print's spellings, never the classical form:** *Cristus*, *deus* with small d, *fundacio*, *sangwine*, *michi*, *hii*/*hiis*,
  *ypocrita*, *dyabolus*, *eciam*, *anticristus*, *Sathanas*, *Iesu* with I. u/v and i/j as printed. An odd form is usually the print's: copy it.
- **pp. 437–440 (`religionibus-vanis`) only:** the editor copied one codex letter by letter, with long s and its odd punctuation. Write the long s
  (ſ) as plain `s` (a letter shape, not a spelling); keep everything else exactly: *Vnusquisque*, *diuisio*, *criste*, capitals and commas.

## Part 2: the page foot → `text/SLUG/foot/pNNN.txt` (written AFTER that page's text file)
Copy both tiers in full, one entry per line, joining the print's line breaks:
```
b [Gregorius, l. 3]: cp. Greg. Opp. (Edit. of the Benedict.) Paris 1705, tom. I, 588
---
10 regnat CDKβ | repugnat AE
50 sexti ABCDG,E³ in mar. | om. E
```
- Upper tier: letter, then in square brackets the text word it follows and its line, then the note as printed.
- `---` between the tiers. Lower tier: figure, then the readings as printed; for the print's wide space between readings write ` | `.
  Sigla are capitals (A B C D E F G H J K, `Ol`), Greek α β γ (never *ß*); a raised figure after a siglum is a hand: `E¹`, `β²`.
  Italic editorial words (*om.*, *in mar.*, *ud.*, *cr. out*) as plain text.
- An entry that runs on from the previous page or on to the next: copy what this page prints.
- `CAP. II.` printed inside the foot marks where a chapter's own numbering starts: its own line.
- A letter missing before a chapter's first entry (`v. 17`): write `a [19, l. 1]: v. 17`. Unreadable: `[?word]`.

## Working rules
- View a page once; write its two files with the Write tool, format settled before writing. Foot too small to read: ONE crop of the lower
  half in your own scratch file.
- ⛔ Touch only YOUR pages' files; never a command over a glob. Open nothing else in `text/`, `chunks/` or `witnesses/`.
- Report in under 120 words: pages done; `[?…]` marks; missing or repeated footnote figures; headings and short pages; anything the format
  could not hold.
