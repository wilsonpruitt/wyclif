# Per-wave agent prompts — *De contrarietate-dominorum* (WORKFLOW stage 8). Fill {…}. Translation and ledger on Opus, connectives on

⚠ **SCRATCH FILES (every agent):** the scratchpad is shared. Work only in your own subfolder of it, `<scratchpad>/<slug>-<W or step>/`; never delete or import anything outside it (2026-12-29: two translators used the same file names, and one cleared the folder).
# Sonnet; never a check on chunks a translation agent is writing; never alongside `relatin.py`.

Ported 2026-12-24 from `chunks/civ-dom-3b/WAVE-PROMPTS.md`.

Build connectives: `.venv/bin/python chunks/contrarietate-dominorum/_connectives/extract.py {W} <chunk ids>` → `body-{W}.md`.
Apply connectives: `.venv/bin/python chunks/contrarietate-dominorum/_connectives/apply.py {W}`.
Apply ledger: `.venv/bin/python chunks/contrarietate-dominorum/_verify/apply.py {W}`. Coordinator rows + glossary + card line:
`.venv/bin/python chunks/contrarietate-dominorum/coord.py {W} <prev last ledger prefix, e.g. QY01> "Wave {W} (…): …"`.

## Notes for this volume
- Ledger ids are `QY…` (`QY01-1`). Note changes as `01-a n3: "old exact phrase" → "new phrase"`; headnote `01-a n0`.
- No plain `"` inside a quoted phrase (write `\"`); a failed apply has already written earlier rows: `git checkout` the
  chunks and re-run; an empty last LEDGER cell is written `|  |` (two spaces). At every pause
  `grep -L 'status: translated' chunks/contrarietate-dominorum/wyc-*.md`.
- A bt fix shifts B+ positions on that page: re-run bplus.py (queue 0), then `relatin.py contrarietate-dominorum` ⛔ never while a
  translation agent is writing.

## Current prompts: the agent is told only "follow § X of WAVE-PROMPTS.md with W = …"

### § B2. Connective check (Sonnet)
Read `chunks/contrarietate-dominorum/CARD.md` § "The four error classes", item 2 (connective table and the "now" rule),
`chunks/civ-dom-1/_connectives/RESULTS-6.md` (your format, worked; other volume) and the coordinator note at the end of `chunks/civ-dom-1/_connectives/RESULTS-4.md`
(a scripture quotation keeps its Douay–Rheims wording: never propose a change inside a quoted Bible verse). Then read
`chunks/contrarietate-dominorum/_connectives/body-W.md`: each ¶ gives the Latin (every *sed/autem* in **bold**) and our English. For
EVERY bold occurrence decide: (a) minor premiss / next step → "now"; (b) adversative → "but"; (c) continuative *autem*
→ "and"; *non … sed* → "but" ("rather" is *ymmo/pocius*). Check the English has it, rendered per its class; an omitted
*sed/autem* is an error unless the English construction carries it (say how). Do NOT edit chunks. Write ONE file
`chunks/contrarietate-dominorum/_connectives/RESULTS-W.md`: ## Changes (table: chunk | page | Latin phrase | was | now | reason —
"was"/"now" exact English strings, each occurring once in the chunk; no `"` characters inside them) · ## Doubtful, left
as they are · ## Totals. Changes only where the card decides it. ⛔ Cover EVERY ### paragraph of body-W.md: its
first line gives the number of paragraphs and occurrences (`grep -c '^### '`, and count the bold words); your Totals must
equal that count (wave 9's first pass silently skipped 4 paragraphs). Reply in under 60 words.

### § C2. Ledger check (Opus)
Your rows: `chunks/contrarietate-dominorum/_verify/rows-W.md`; worked example `chunks/civ-dom-1/_verify/RESULTS-10.md` (other volume, same format). For each row
find the claim's source and check it: work, locus, wording against Wyclif's Latin (in the chunk named in column 2,
`chunks/contrarietate-dominorum/wyc-contrarietate-dominorum-NN-x.md`; Latin in `>` lines, note `[^n]`). Internal cross-references ("V. supra, f. …",
"above, ch. N") are checked against this tract's own chunks (page.line). Do NOT edit LEDGER.md
or any chunk. Write ONE file `chunks/contrarietate-dominorum/_verify/RESULTS-W.md`.
Sources: PL TEI ~/patrologia/sources/pl/tei/*.xml (`grep -l` a distinctive phrase; Gratian = 21354.xml); Wyclif's other
works `sources/ia-ocr/latinworksNNwycl.txt` (map: `sources/wyclif_society_archive_org.csv`; *De apostasia* = latinworks01wycl.txt,
with its English live in `chunks/apostasia/`); Buddensieg's page feet in `text/contrarietate-dominorum/apparatus_read.json` and `text/contrarietate-dominorum/foot/` (by leaf = page − 371); Friedberg OCR archive.org BD1141951 / BD1141952 (`curl -sL
https://archive.org/download/<ID>/<ID>_djvu.txt` into your scratchpad once); scripture `.venv/bin/python
scripts/w3/bible.py "Luc 17:23"`; web: corpusthomisticum.org, Aristotle (Bekker via archive.org if perseus refuses),
Grosseteste (Luard; Goering–Westermann *Dicta*), thelatinlibrary.com. Never grep the whole PL with -r on a broad pattern
twice. Each row ends in exactly one status: `verified` (read at that locus; source + locus + how, dated), `editor`
(Buddensieg, quoted), or `untraced` (two obvious places tried; say where). For a wrong identification give the corrected
one; where a note overstates or has a wrong locus give `21-a n4: "old exact phrase" → "new phrase"` (⛔ no `"`
characters inside the phrases; each old phrase occurs once in the chunk). Format: table `id | status | how / source |
note change (or —)`, then a short list for the coordinator. Ledger ids are `QY…`. Be economical. Reply in under 60 words.

### § T2. Translation (Opus)
Read `chunks/contrarietate-dominorum/_briefs/contrarietate-dominorum-<first>-<last>.md` and follow it exactly: it assigns the wave's chunks.
The card in the brief governs, with the glossary rows it carries; the connective rule (*sed* before *ergo* = "now", even inside one
sentence); Douay–Rheims wording inside scripture even against a ruled term (G note).
⭐ The brief's apparatus was read from the plates: letters = the editor's sources, figures = readings keyed to the raised figures
in the Latin. Read the finished chunks before yours (same tract) for continuity, and `chunks/blasphemia/wyc-blasphemia-05-b.md` as a
model of layout.
Rules: write only the wave's chunk files plus the two report files; never LEDGER.md, GLOSSARY.md, CARD.md, text/, git,
relatin.py. Notes numbered and anchored in the same edit. Note density per the card (≤ 1 per 70 Latin words); the editor's
sense-neutral variants go in the variant list, not notes. A suspected transcription slip (a word split at a folio bar, half
a word lost at a line break, a stray figure): check the plate; the editor's own oddities stay as printed. The chunk Latin
is the established text. An emendation of your own only where the print cannot be construed, marked ours (T note). Run
the brief's lint and fix it.
Report files: (1) `chunks/contrarietate-dominorum/_verify/rows-W.md` — `# Wave W ledger rows (Contr. dom.)`, blank line,
`| id | chunk / note | claim | status | how |`, `|---|---|---|---|---|`, rows `| QY05-1 | 05 n. 4 | claim | editor or
to-verify | basis |` (one note per row; no `"` in cells). (2) `chunks/contrarietate-dominorum/_glossary/props-W.md` — terms the card and
GLOSSARY.md do not rule, one per line exactly `term — rendering — where — why` (no `|`).
Report back short: chunks, Latin word counts, note counts, lint; Latin doubts (page.line); slips confirmed on the plate;
decisions for the coordinator.
