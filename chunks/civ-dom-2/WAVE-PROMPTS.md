# Per-wave agent prompts — *De civili dominio* II (WORKFLOW stage 8)

## Current prompts: the agent is told only "follow § X of WAVE-PROMPTS.md with W = …"

### § B2. Connective check (Sonnet)
Read `chunks/civ-dom-2/CARD.md` § "The four error classes", item 2 (connective table and the "now" rule),
`chunks/civ-dom-1/_connectives/RESULTS-6.md` (your format, worked; other volume) and the coordinator note at the end of `chunks/civ-dom-1/_connectives/RESULTS-4.md`
(a scripture quotation keeps its Douay–Rheims wording: never propose a change inside a quoted Bible verse). Then read
`chunks/civ-dom-2/_connectives/body-W.md`: each ¶ gives the Latin (every *sed/autem* in **bold**) and our English. For
EVERY bold occurrence decide: (a) minor premiss / next step → "now"; (b) adversative → "but"; (c) continuative *autem*
→ "and"; *non … sed* → "but" ("rather" is *ymmo/pocius*). Check the English has it, rendered per its class; an omitted
*sed/autem* is an error unless the English construction carries it (say how). Do NOT edit chunks. Write ONE file
`chunks/civ-dom-2/_connectives/RESULTS-W.md`: ## Changes (table: chunk | page | Latin phrase | was | now | reason —
"was"/"now" exact English strings, each occurring once in the chunk; no `"` characters inside them) · ## Doubtful, left
as they are · ## Totals. Changes only where the card decides it. Reply in under 60 words.

### § C2. Ledger check (Opus)
Your rows: `chunks/civ-dom-2/_verify/rows-W.md`; worked example `chunks/civ-dom-1/_verify/RESULTS-10.md` (other volume, same format). For each row
find the claim's source and check it: work, locus, wording against Wyclif's Latin (in the chunk named in column 2,
`chunks/civ-dom-2/wyc-civ-dom-2-NN-x.md`; Latin in `>` lines, note `[^n]`). Internal cross-references ("V. supra, f. …",
"above, ch. N") are checked against this volume's own chunks (the editor's page.line). Do NOT edit LEDGER.md
or any chunk. Write ONE file `chunks/civ-dom-2/_verify/RESULTS-W.md`.
Sources: PL TEI ~/patrologia/sources/pl/tei/*.xml (`grep -l` a distinctive phrase; Gratian = 21354.xml); Wyclif's other
works `sources/ia-ocr/latinworksNNwycl.txt` (map: `sources/wyclif_society_archive_org.csv`; *De mand. div.* + *De statu
innoc.* = latinworks17wycl.txt; *De dom. div.* with FitzRalph *De paup. Salv.* I–IV in the same folder); Loserth's Introduction
in latinworks07wycl.txt (it covers Book II); Friedberg OCR archive.org BD1141951 / BD1141952 (`curl -sL
https://archive.org/download/<ID>/<ID>_djvu.txt` into your scratchpad once); scripture `.venv/bin/python
scripts/w3/bible.py "Luc 17:23"`; web: corpusthomisticum.org, Aristotle (Bekker via archive.org if perseus refuses),
Grosseteste (Luard; Goering–Westermann *Dicta*), thelatinlibrary.com. Never grep the whole PL with -r on a broad pattern
twice. Each row ends in exactly one status: `verified` (read at that locus; source + locus + how, dated), `editor`
(the editor's, quoted), or `untraced` (two obvious places tried; say where). For a wrong identification give the corrected
one; where a note overstates or has a wrong locus give `05-a n4: "old exact phrase" → "new phrase"` (⛔ no `"`
characters inside the phrases; each old phrase occurs once in the chunk). Format: table `id | status | how / source |
note change (or —)`, then a short list for the coordinator. Be economical. Reply in under 60 words.

### § T2. Translation (Opus)
Read `chunks/civ-dom-2/_briefs/civ-dom-2-<first>-<last>.md` and follow it exactly: it assigns the wave's chunks.
The card in the brief is REVIEWED: its vocabulary list (all waves' rulings; full list GLOSSARY.md), iusticia = justice
(never righteousness), the one-manuscript rule (Vienna 1341; Loserth's `Cod.:` corrections per the card), the connective rule (*sed* before *ergo* = "now", even inside one sentence), the ~300-word headnote limit; Douay–Rheims wording inside scripture
even against a ruled term (G note). The brief's apparatus (Loserth's `Cod.:` readings and sources, keyed by LINE number) was read from the plates: where a reading matters and looks wrong, check the
plate foot (`text/civ-dom-2/raw/leaves/nLLLL.jpg`, LLLL = page + 7, four digits: p. 1 = n0008). Read the reviewed example
`chunks/civ-dom-3a/wyc-civ-dom-3a-01-a.md` (Book III) first; you may read the previous chunk for continuity.
Rules: write only the wave's chunk files plus the two report files; never LEDGER.md, GLOSSARY.md, CARD.md, text/, git,
relatin.py. Notes numbered and anchored in the same edit. Note density per the card (one per 70–100 Latin words); the editor's
sense-neutral corrections go in the variant list, not notes. A suspected transcription slip (word split at a folio `*`,
half a word lost at a line break, a stray figure): check the plate; the editor's own oddities stay as printed. The chunk Latin
is the established text. An emendation of your own only where the print cannot be construed, marked ours (T note). Run
the brief's lint and fix it.
Report files: (1) `chunks/civ-dom-2/_verify/rows-W.md` — `# Wave W ledger rows (De civ. dom. II)`, blank line,
`| id | chunk / note | claim | status | how |`, `|---|---|---|---|---|`, rows `| M05a-1 | 05-a n. 4 | claim | editor or
to-verify | basis |` (one note per row; no `"` in cells). (2) `chunks/civ-dom-2/_glossary/props-W.md` — terms the card and
GLOSSARY.md do not rule, one per line exactly `term — rendering — where — why` (no `|`).
(3) `chunks/civ-dom-2/_review/king-W.md` — the card's "King and lords" list for the wave (page.line — one line each).
Report back short: chunks, Latin word counts, note counts, lint; Latin doubts (page.line); slips confirmed on the plate;
decisions for the coordinator.

Coordinator facts for § C2 (from wave 1, 2026-12-29): Loserth's "Appendix I / II" were never printed (Introduction p. XXI n. 3) · the determinations against the monks (Outred, Binham/Vyrinham) = latinworks25wycl.txt pp. 405–430 · chapter numerals cited in this book lose figures (VII for XXXVII, IV for XLI of Book I): test Book I before accepting the editor's locus · Friedberg i OCR, *Fasc. Ziz.* and Walsingham are already in the scratchpad folder `/private/tmp/claude-501/s/126063856148/scratchpad/ledger-1/` if it still exists: look before downloading · check about 20 rows in ≤ 45 tool calls.

- Opponent of chs. 1–4: probably Henry Crumpe (Poole, *DNB* 13, 1888; settled at M01a-2). Do not reopen. Inside note text use straight double quotes only where the change can be parsed; otherwise curly, the coordinator converts.
- **Economy from wave 6 on (cap 17.5M):** § C2 in ≤ 30 tool calls, several rows per call (batch the greps and reads in one command); do not re-verify what LEDGER.md already has as `verified` for another volume (cite that row); note changes in curly quotes for glosses; text errors in a `## Text changes` table (form: RESULTS-4.md). § T2: a ledger row only for a note claim that is not already verified in LEDGER.md and not simply the editor's foot (≤ 18 rows a wave). § B2 now runs once per three waves.
