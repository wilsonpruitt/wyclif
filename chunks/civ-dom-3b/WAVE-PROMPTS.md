# Per-wave agent prompts — *De civili dominio* III, tome 2 (WORKFLOW stage 8). Fill {…}. Opus, at most 2 at once (never while a
# translation agent is writing the same chunks; never alongside `relatin.py`).

Adapted from `chunks/ecclesia/CLOSEOUT-PROMPTS.md` §§B–C so these checks run per wave, not at the end.

## B. Connective check — wave {W}

⚑ From wave 4 on this check runs on **Sonnet** (Wilson, 2026-12-05): waves 1–3 on Opus found 0 changes in 107
occurrences. The ledger check (C) stays on Opus.

Build: `.venv/bin/python chunks/civ-dom-3b/_connectives/extract.py {W} <chunk ids>` → `body-{W}.md`.
Apply: `.venv/bin/python chunks/civ-dom-3b/_connectives/apply.py {W}` (exact `was` → `now`, once-only).

> You are checking *sed* and *autem* in Wyclif, *De civili dominio* III (ed. Loserth), ~/wyclif. Read
> `chunks/civ-dom-3b/CARD.md` § "The four error classes", item 2 (connective table and the "now" rule), and
> `chunks/ecclesia/_connectives/RESULTS-01.md` (your format and the classes, worked). Then read
> `chunks/civ-dom-3b/_connectives/body-{W}.md`: each ¶ gives the Latin (every *sed/autem* in **bold**) and
> our English. For EVERY bold occurrence decide: (a) minor premiss / next step → "now"; (b) adversative →
> "but"; (c) continuative *autem* → "and"; *non … sed* → "but" ("rather" is *ymmo/pocius*). Check the
> English has it, rendered per its class; an omitted *sed/autem* is an error unless the English
> construction carries it (say how).
> Do NOT edit chunks. Write ONE file `chunks/civ-dom-3b/_connectives/RESULTS-{W}.md`: ## Changes (table:
> chunk | page | Latin phrase | was | now | reason — "was"/"now" exact English strings, each occurring once in
> the chunk, so a find/replace works) · ## Doubtful, left as they are · ## Totals (occurrences checked, by
> class; changes). Changes only where the card decides it; a defensible reading stays and goes under Doubtful
> if it is a real toss-up. Reply in under 60 words.

## C. LEDGER — wave {W}

Rows: `chunks/civ-dom-3b/_verify/rows-{W}.md` (the wave's to-verify / editor rows, cut from LEDGER.md).

> You are closing source-identification rows for Wyclif, *De civili dominio* III (ed. Loserth 1903), in ~/wyclif.
> Your rows: `chunks/civ-dom-3b/_verify/rows-{W}.md`. For each row, find the claim's source and check it:
> work, locus, wording against Wyclif's Latin (in the chunk named in column 2,
> `chunks/civ-dom-3b/wyc-civ-dom-3b-NN-x.md`; the Latin is in the `>` lines, the note is `[^n]`).
> Do NOT edit LEDGER.md or any chunk. Write ONE file `chunks/civ-dom-3b/_verify/RESULTS-{W}.md`.
>
> Sources. Local PL TEI: ~/patrologia/sources/pl/tei/*.xml (`grep -l` a distinctive phrase; Gratian =
> 21354.xml). Wyclif's other works, Society OCR: `sources/ia-ocr/latinworksNNwycl.txt` (which volume is which:
> `sources/wyclif_society_archive_org.csv`); Loserth's Introduction (for this book) is in
> latinworks07wycl.txt (and `_djvu.txt`). Scripture: `.venv/bin/python scripts/w3/bible.py "Luc 17:23"`. Friedberg OCR:
> archive.org BD1141951 (Decretum), BD1141952 (Decretals): `curl -sL https://archive.org/download/<ID>/<ID>_djvu.txt`
> into your scratchpad once, grep with ' +' between words. Web (WebFetch / archive.org advancedsearch):
> corpusthomisticum.org (Thomas), perseus.tufts.edu or the Bekker text for Aristotle, archive.org for
> Wyclif's own works (`sources/ia-ocr/`) and
> Grosseteste's *Dicta* / letters (Luard's *Epistolae*, Rolls Series), thelatinlibrary.com.
> Never grep the whole PL with -r on a broad pattern twice; narrow by phrase.
>
> Each row ends in exactly one status: `verified` (you read the source at that locus; give source + locus +
> how, dated {DATE}), `editor` (the editor' identification, which you could not check further but which he
> gives explicitly — quote his foot), or `untraced` (looked for in at least the obvious two places; say
> where). "Not local" is not a reason to stop: try the web source. For a wrong identification, give the
> corrected one. Where the chunk note overstates (asserts what is now untraced, or a wrong locus), give the
> exact replacement note text (chunk, note number, old phrase → new phrase). Format: a table
> `id | status | how / source | note change (or —)`, then a short list of anything the coordinator must
> decide. Be economical: don't re-read a source for each row that shares it. Reply in under 60 words.

## Notes for this volume (tome 1 2026-12-05; tome 2 2026-12-24: chunk ids 19-a … 27-f, reg-a … reg-d; ledger ids B19a-1 …, Breg-a → `Brega-1`)

- Ledger ids are `B…` (`B02a-1`, `B11a-1`); `_verify/apply.py` matches those. Note changes as
  `01-a n3: "old exact phrase" → "new phrase"` ; headnote changes as `01-a n0`.
- Carried from *De euch.*: no plain `"` inside a quoted phrase (write `\"`); anchor generic phrases on the note's
  ledger tag; a failed apply has already written earlier rows: `git checkout` and re-run; at every pause
  `grep -L 'status: translated' chunks/civ-dom-3b/wyc-*.md`.
- A bt fix shifts B+ positions on that page: re-run bplus.py (queue 0), then `relatin.py civ-dom-3b` ⛔ never while
  a translation agent is writing.

## Current prompts: the agent is told only "follow § X of WAVE-PROMPTS.md with W = …"

### § B2. Connective check (Sonnet)
Read `chunks/civ-dom-3b/CARD.md` § "The four error classes", item 2 (connective table and the "now" rule),
`chunks/civ-dom-1/_connectives/RESULTS-6.md` (your format, worked; other volume) and the coordinator note at the end of `chunks/civ-dom-1/_connectives/RESULTS-4.md`
(a scripture quotation keeps its Douay–Rheims wording: never propose a change inside a quoted Bible verse). Then read
`chunks/civ-dom-3b/_connectives/body-W.md`: each ¶ gives the Latin (every *sed/autem* in **bold**) and our English. For
EVERY bold occurrence decide: (a) minor premiss / next step → "now"; (b) adversative → "but"; (c) continuative *autem*
→ "and"; *non … sed* → "but" ("rather" is *ymmo/pocius*). Check the English has it, rendered per its class; an omitted
*sed/autem* is an error unless the English construction carries it (say how). Do NOT edit chunks. Write ONE file
`chunks/civ-dom-3b/_connectives/RESULTS-W.md`: ## Changes (table: chunk | page | Latin phrase | was | now | reason —
"was"/"now" exact English strings, each occurring once in the chunk; no `"` characters inside them) · ## Doubtful, left
as they are · ## Totals. Changes only where the card decides it. Reply in under 60 words.

### § C2. Ledger check (Opus)
Your rows: `chunks/civ-dom-3b/_verify/rows-W.md`; worked example `chunks/civ-dom-1/_verify/RESULTS-10.md` (other volume, same format). For each row
find the claim's source and check it: work, locus, wording against Wyclif's Latin (in the chunk named in column 2,
`chunks/civ-dom-3b/wyc-civ-dom-3b-NN-x.md`; Latin in `>` lines, note `[^n]`). Internal cross-references ("V. supra, f. …",
"above, ch. N") are checked against this volume's own chunks (the editor' page.line). Do NOT edit LEDGER.md
or any chunk. Write ONE file `chunks/civ-dom-3b/_verify/RESULTS-W.md`.
Sources: PL TEI ~/patrologia/sources/pl/tei/*.xml (`grep -l` a distinctive phrase; Gratian = 21354.xml); Wyclif's other
works `sources/ia-ocr/latinworksNNwycl.txt` (map: `sources/wyclif_society_archive_org.csv`; *De mand. div.* + *De statu
innoc.* = latinworks17wycl.txt; *De dom. div.* with FitzRalph *De paup. Salv.* I–IV in the same folder); Loserth's Introduction
in latinworks07wycl.txt (tome 2); Friedberg OCR archive.org BD1141951 / BD1141952 (`curl -sL
https://archive.org/download/<ID>/<ID>_djvu.txt` into your scratchpad once); scripture `.venv/bin/python
scripts/w3/bible.py "Luc 17:23"`; web: corpusthomisticum.org, Aristotle (Bekker via archive.org if perseus refuses),
Grosseteste (Luard; Goering–Westermann *Dicta*), thelatinlibrary.com. Never grep the whole PL with -r on a broad pattern
twice. Each row ends in exactly one status: `verified` (read at that locus; source + locus + how, dated), `editor`
(the editor', quoted), or `untraced` (two obvious places tried; say where). For a wrong identification give the corrected
one; where a note overstates or has a wrong locus give `21-a n4: "old exact phrase" → "new phrase"` (⛔ no `"`
characters inside the phrases; each old phrase occurs once in the chunk). Format: table `id | status | how / source |
note change (or —)`, then a short list for the coordinator. Be economical. Reply in under 60 words.

### § T2. Translation (Opus)
Read `chunks/civ-dom-3b/_briefs/civ-dom-3b-<first>-<last>.md` and follow it exactly: it assigns the wave's chunks.
The card in the brief is REVIEWED: its vocabulary list (all waves' rulings; full list GLOSSARY.md), iusticia = justice
(never righteousness), the one-manuscript rule (Vienna 1340; Loserth's `Cod.:` corrections per the card), the connective rule (*sed* before *ergo* = "now", even inside one sentence), the
the ~300-word headnote limit; Douay–Rheims wording inside scripture
even against a ruled term (G note). The brief's apparatus (Loserth's `Cod.:` readings and sources, keyed by LINE number) is OCR: where a page has none or a reading matters, read the
plate foot (`text/civ-dom-3b/raw/leaves/nLLLL.jpg`, LLLL = page − 355, four digits: p. 377 = n0022). Read the reviewed example
`chunks/civ-dom-3a/wyc-civ-dom-3a-01-a.md` (tome 1) first; you may read the previous chunk for continuity.
Rules: write only the wave's chunk files plus the two report files; never LEDGER.md, GLOSSARY.md, CARD.md, text/, git,
relatin.py. Notes numbered and anchored in the same edit. Note density per the card (one per 70–100 Latin words); the editor'
sense-neutral corrections go in the variant list, not notes. A suspected transcription slip (word split at a folio `*`,
half a word lost at a line break, a stray figure): check the plate; the editor' own oddities stay as printed. The chunk Latin
is the established text. An emendation of your own only where the print cannot be construed, marked ours (T note). Run
the brief's lint and fix it.
Report files: (1) `chunks/civ-dom-3b/_verify/rows-W.md` — `# Wave W ledger rows (De civ. dom. III)`, blank line,
`| id | chunk / note | claim | status | how |`, `|---|---|---|---|---|`, rows `| B05a-1 | 05-a n. 4 | claim | editor or
to-verify | basis |` (one note per row; no `"` in cells). (2) `chunks/civ-dom-3b/_glossary/props-W.md` — terms the card and
GLOSSARY.md do not rule, one per line exactly `term — rendering — where — why` (no `|`).
Report back short: chunks, Latin word counts, note counts, lint; Latin doubts (page.line); slips confirmed on the plate;
decisions for the coordinator.
