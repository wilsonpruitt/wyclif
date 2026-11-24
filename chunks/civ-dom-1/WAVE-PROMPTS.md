# Per-wave agent prompts — *De civili dominio* I (WORKFLOW stage 8). Fill {…}. Opus, at most 2 at once (never while a
# translation agent is writing the same chunks; never alongside `relatin.py`).

Adapted from `chunks/ecclesia/CLOSEOUT-PROMPTS.md` §§B–C so these checks run per wave, not at the end.

## B. Connective check — wave {W}

⚑ From wave 4 on this check runs on **Sonnet** (Wilson, 2026-11-24): waves 1–3 on Opus found 0 changes in 107
occurrences. The ledger check (C) stays on Opus.

Build: `.venv/bin/python chunks/civ-dom-1/_connectives/extract.py {W} <chunk ids>` → `body-{W}.md`.
Apply: `.venv/bin/python chunks/civ-dom-1/_connectives/apply.py {W}` (exact `was` → `now`, once-only).

> You are checking *sed* and *autem* in Wyclif, *De civili dominio* I (ed. Poole), ~/wyclif. Read
> `chunks/civ-dom-1/CARD.md` § "The four error classes", item 2 (connective table and the "now" rule), and
> `chunks/ecclesia/_connectives/RESULTS-01.md` (your format and the classes, worked). Then read
> `chunks/civ-dom-1/_connectives/body-{W}.md`: each ¶ gives the Latin (every *sed/autem* in **bold**) and
> our English. For EVERY bold occurrence decide: (a) minor premiss / next step → "now"; (b) adversative →
> "but"; (c) continuative *autem* → "and"; *non … sed* → "but" ("rather" is *ymmo/pocius*). Check the
> English has it, rendered per its class; an omitted *sed/autem* is an error unless the English
> construction carries it (say how).
> Do NOT edit chunks. Write ONE file `chunks/civ-dom-1/_connectives/RESULTS-{W}.md`: ## Changes (table:
> chunk | page | Latin phrase | was | now | reason — "was"/"now" exact English strings, each occurring once in
> the chunk, so a find/replace works) · ## Doubtful, left as they are · ## Totals (occurrences checked, by
> class; changes). Changes only where the card decides it; a defensible reading stays and goes under Doubtful
> if it is a real toss-up. Reply in under 60 words.

## C. LEDGER — wave {W}

Rows: `chunks/civ-dom-1/_verify/rows-{W}.md` (the wave's to-verify / editor rows, cut from LEDGER.md).

> You are closing source-identification rows for Wyclif, *De civili dominio* I (ed. Poole 1885), in ~/wyclif.
> Your rows: `chunks/civ-dom-1/_verify/rows-{W}.md`. For each row, find the claim's source and check it:
> work, locus, wording against Wyclif's Latin (in the chunk named in column 2,
> `chunks/civ-dom-1/wyc-civ-dom-1-NN-x.md`; the Latin is in the `>` lines, the note is `[^n]`).
> Do NOT edit LEDGER.md or any chunk. Write ONE file `chunks/civ-dom-1/_verify/RESULTS-{W}.md`.
>
> Sources. Local PL TEI: ~/patrologia/sources/pl/tei/*.xml (`grep -l` a distinctive phrase; Gratian =
> 21354.xml). Wyclif's other works, Society OCR: `sources/ia-ocr/latinworksNNwycl.txt` (which volume is which:
> `sources/wyclif_society_archive_org.csv`); Poole's own foot-notes (rich: Grosseteste quoted at length) and preface are in
> latinworks04wycl.txt (and `_djvu.txt`). Scripture: `.venv/bin/python scripts/w3/bible.py "Luc 17:23"`. Friedberg OCR:
> archive.org BD1141951 (Decretum), BD1141952 (Decretals): `curl -sL https://archive.org/download/<ID>/<ID>_djvu.txt`
> into your scratchpad once, grep with ' +' between words. Web (WebFetch / archive.org advancedsearch):
> corpusthomisticum.org (Thomas), perseus.tufts.edu or the Bekker text for Aristotle, archive.org for
> FitzRalph's *De pauperie Salvatoris* (printed in the Society's *De dominio divino* volume, `sources/ia-ocr/`) and
> Grosseteste's *Dicta* / letters (Luard's *Epistolae*, Rolls Series), thelatinlibrary.com.
> Never grep the whole PL with -r on a broad pattern twice; narrow by phrase.
>
> Each row ends in exactly one status: `verified` (you read the source at that locus; give source + locus +
> how, dated {DATE}), `editor` (Poole's identification, which you could not check further but which he
> gives explicitly — quote his foot), or `untraced` (looked for in at least the obvious two places; say
> where). "Not local" is not a reason to stop: try the web source. For a wrong identification, give the
> corrected one. Where the chunk note overstates (asserts what is now untraced, or a wrong locus), give the
> exact replacement note text (chunk, note number, old phrase → new phrase). Format: a table
> `id | status | how / source | note change (or —)`, then a short list of anything the coordinator must
> decide. Be economical: don't re-read a source for each row that shares it. Reply in under 60 words.

## Notes for this volume (2026-11-24)

- Ledger ids are `L…` (`Lprol-1`, `L01a-1`, `Lrega-1`); `_verify/apply.py` matches those. Note changes as
  `01-a n3: "old exact phrase" → "new phrase"` (also `prol n1`, `reg-a n2`); headnote changes as `prol n0`.
- Carried from *De euch.*: no plain `"` inside a quoted phrase (write `\"`); anchor generic phrases on the note's
  ledger tag; a failed apply has already written earlier rows: `git checkout` and re-run; at every pause
  `grep -L 'status: translated' chunks/civ-dom-1/wyc-*.md`.
- A bt fix shifts B+ positions on that page: re-run bplus.py (queue 0), then `relatin.py civ-dom-1` ⛔ never while
  a translation agent is writing.

## Current prompts (from wave 12): the agent is told only "follow § X of WAVE-PROMPTS.md with W = …"

### § B2. Connective check (Sonnet)
Read `chunks/civ-dom-1/CARD.md` § "The four error classes", item 2 (connective table and the "now" rule),
`chunks/civ-dom-1/_connectives/RESULTS-6.md` (your format, worked) and the coordinator note at the end of `RESULTS-4.md`
(a scripture quotation keeps its Douay–Rheims wording: never propose a change inside a quoted Bible verse). Then read
`chunks/civ-dom-1/_connectives/body-W.md`: each ¶ gives the Latin (every *sed/autem* in **bold**) and our English. For
EVERY bold occurrence decide: (a) minor premiss / next step → "now"; (b) adversative → "but"; (c) continuative *autem*
→ "and"; *non … sed* → "but" ("rather" is *ymmo/pocius*). Check the English has it, rendered per its class; an omitted
*sed/autem* is an error unless the English construction carries it (say how). Do NOT edit chunks. Write ONE file
`chunks/civ-dom-1/_connectives/RESULTS-W.md`: ## Changes (table: chunk | page | Latin phrase | was | now | reason —
"was"/"now" exact English strings, each occurring once in the chunk; no `"` characters inside them) · ## Doubtful, left
as they are · ## Totals. Changes only where the card decides it. Reply in under 60 words.

### § C2. Ledger check (Opus)
Your rows: `chunks/civ-dom-1/_verify/rows-W.md`; worked example `chunks/civ-dom-1/_verify/RESULTS-10.md`. For each row
find the claim's source and check it: work, locus, wording against Wyclif's Latin (in the chunk named in column 2,
`chunks/civ-dom-1/wyc-civ-dom-1-NN-x.md`; Latin in `>` lines, note `[^n]`). Internal cross-references ("V. supra, f. …",
"above, ch. N") are checked against this volume's own chunks (Poole's folio sigla in the Latin). Known pattern (card):
Wyclif's chapter numbers for *De mand. div.* often miss Loserth's — locate the matter and say so. Do NOT edit LEDGER.md
or any chunk. Write ONE file `chunks/civ-dom-1/_verify/RESULTS-W.md`.
Sources: PL TEI ~/patrologia/sources/pl/tei/*.xml (`grep -l` a distinctive phrase; Gratian = 21354.xml); Wyclif's other
works `sources/ia-ocr/latinworksNNwycl.txt` (map: `sources/wyclif_society_archive_org.csv`; *De mand. div.* + *De statu
innoc.* = latinworks17wycl.txt; *De dom. div.* with FitzRalph *De paup. Salv.* I–IV in the same folder); Poole's foot-notes
and preface in latinworks04wycl.txt; Friedberg OCR archive.org BD1141951 / BD1141952 (`curl -sL
https://archive.org/download/<ID>/<ID>_djvu.txt` into your scratchpad once); scripture `.venv/bin/python
scripts/w3/bible.py "Luc 17:23"`; web: corpusthomisticum.org, Aristotle (Bekker via archive.org if perseus refuses),
Grosseteste (Luard; Goering–Westermann *Dicta*), thelatinlibrary.com. Never grep the whole PL with -r on a broad pattern
twice. Each row ends in exactly one status: `verified` (read at that locus; source + locus + how, dated), `editor`
(Poole's, quoted), or `untraced` (two obvious places tried; say where). For a wrong identification give the corrected
one; where a note overstates or has a wrong locus give `21-a n4: "old exact phrase" → "new phrase"` (⛔ no `"`
characters inside the phrases; each old phrase occurs once in the chunk). Format: table `id | status | how / source |
note change (or —)`, then a short list for the coordinator. Be economical. Reply in under 60 words.

### § T2. Translation (Opus)
Read `chunks/civ-dom-1/_briefs/civ-dom-1-<first>-<last>.md` and follow it exactly: it assigns the wave's four chunks.
The card in the brief is REVIEWED: its vocabulary list (all waves' rulings; full list GLOSSARY.md), iusticia = justice
(never righteousness), the 2da manu rule, the connective rule (*sed* before *ergo* = "now", even inside one sentence), the
rule on Wyclif's *De mand. div.* chapter numbers, the ~300-word headnote limit; Douay–Rheims wording inside scripture
even against a ruled term (G note). ⛔ The brief's apparatus text has LOST Poole's readings block on most pages: read
`text/civ-dom-1/readings_strips/pNNN.jpg` for EVERY page (blank or cut-off: the full plate). Read the reviewed example
`chunks/civ-dom-1/wyc-civ-dom-1-01-a.md` first; you may read the previous chunk for continuity.
Rules: write only the four chunk files plus the two report files; never LEDGER.md, GLOSSARY.md, CARD.md, text/, git,
relatin.py. Notes numbered and anchored in the same edit. Note density per the card (one per 70–100 Latin words); Poole's
sense-neutral corrections go in the variant list, not notes. A suspected transcription slip (word split at Poole's `*`,
half a word lost at a line break, a stray figure): check the plate; Poole's own oddities stay as printed. The chunk Latin
is the established text. An emendation of your own only where the print cannot be construed, marked ours (T note). Run
the brief's lint and fix it.
Report files: (1) `chunks/civ-dom-1/_verify/rows-W.md` — `# Wave W ledger rows (De civ. dom. I)`, blank line,
`| id | chunk / note | claim | status | how |`, `|---|---|---|---|---|`, rows `| L23a-1 | 23-a n. 4 | claim | editor or
to-verify | basis |` (one note per row; no `"` in cells). (2) `chunks/civ-dom-1/_glossary/props-W.md` — terms the card and
GLOSSARY.md do not rule, one per line exactly `term — rendering — where — why` (no `|`).
Report back short: chunks, Latin word counts, note counts, lint; Latin doubts (page.line); slips confirmed on the plate;
decisions for the coordinator.
