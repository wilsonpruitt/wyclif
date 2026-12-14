# STUDIUM-RETROFIT.md (Wyclif): LEDGER.md → XREFS.tsv

Written 2026-12-14 (Sonnet, main session) at Wilson's ask. **Not launched.** Needs "which model,
and go?" first. Sonnet; guess **150–250K tokens** (state the actual afterwards).

✅ **RUN 2026-12-14 (Sonnet).** `python3 scripts/xrefs.py` → 4,666 ledger rows, 2,069 not citations,
**2,929 places** (1,808 with a work/locus target; the rest name an author only), review 0.
FitzRalph 98: *De pauperie* 50, *Summa* 25, *Defensio* 3, sermon 1, no work named 19. All 16
*Summa* refs with book and chapter exist in the `~/fitzralph` site (11 distinct chapters). Addresses:
all but 2 rows carry page.line, none outside its chunk's pages. No chunk or ledger row was changed.
Not checked: most author rows were only sampled; "author only" rows may hide a work the parser missed.

## Read first (only these)
1. This file.
2. `~/scotus/STUDIUM-RETROFIT.md` (top "RUN" note) and `~/scotus/scripts/xrefs.py`: the finished
   model. Imitate its columns, id forms and author table; do not copy its table parsing.
3. `~/studium/FRAMEWORK.md` "Purpose": why this exists (primary sources connected; minor masters
   get a platform; links decide what to translate).
4. `LEDGER.md` header (statuses) and `CONVENTIONS.md` §11. Do **not** read the chunks through.

## The job
Convert the source identifications **already in `LEDGER.md`** into `xrefs/<work>.tsv`, one row per
place cited. **No re-reading, no new identifications, nothing from memory.**

Columns (same as Scotus): `from  cue  to_as_printed  to  kind  status  note  comment  chunk`.

## What the ledger looks like (measured 2026-12-14)
- About 4,670 five-cell rows: `id | chunk / note | claim | status | how / next step`. About 2,040
  claims name an author (Augustine 665, Gregory 195, Aristotle 163, Jerome 131, Bernard 102,
  FitzRalph 91, Thomas 89, Gratian 86, Grosseteste 84, Chrysostom 78, Ambrose 77, Anselm 57).
- Status: `verified` 3,942 · `editor` 388 · `untraced` 318 · `to-verify` 3. Keep it verbatim.
- `chunk / note` mostly looks like `01-a n. 4` with **no work name** (the work is told by the `id`
  prefix), or `ecclesia-01-a / n20`. First build the prefix→work map, and check every row's chunk
  file exists under `chunks/<work>/`. Report rows that resolve to none or to two.
- Claims are free text. Many are **not** citations (dates, manuscripts, Bible wordings, facts about
  editions). Skip those, and report the count skipped. A claim with several authorities gives
  several rows.
- "Augustine" in quotation marks means a false or disputed attribution (e.g. V-13, Ps.-Augustine):
  take the identification the row gives, put the printed name in `cue`, and say so in `comment`.

## Rules
- `from`: `wyclif.<work>:<page.line>` of the paragraph containing the note marker. Chunks head
  paragraphs `## ¶1 · 9.11–10.24`; find the marker `[^N]` and take that heading's range. Headnote
  claims: `wyclif.<work>:headnote`.
- Chunks with `-a`/`-b` variants of the same text (the ecclesia pilot has two sets, e.g.
  `ecclesia-01a` and `ecclesia-01-a`): take only the set the site builds (`site/build.py` says
  which), and say which you dropped.
- `to`: `author.work:locus`, using the Scotus script's slugs (`thomas.st:I.q45a5`,
  `henry.summa:a24q6`, `augustine.de-trin:XV 27.50`). FitzRalph: `fitzralph.pauperie`,
  `fitzralph.summa`, `fitzralph.defensio`, `fitzralph.sermo`. **For the Summa, use Wyclif's book and
  chapter so it can be matched to `~/fitzralph`.** Scripture is out of scope unless the script gets
  it for free.
- `kind`: `adversary` (a master argued with, including friars and opponents by name) · `source` (an
  authority cited) · `internal` (Wyclif's own works).
- **Attribution by rule only where the work names its author** (ST → Thomas). Otherwise, send to
  review.
- Unparsed rows → `xrefs/REVIEW.md`. A Sonnet reviewer resolves them **from the ledger row only**;
  fix the ledger or the script and re-run. Never edit a TSV by hand.

## Check before committing (the Scotus run passed its parser and was still wrong)
- Sample 40 rows against their claims.
- Every FitzRalph row read by eye (about 91). This is the thread that matters.
- List every `to` slug once and look for junk (shelfmarks, page numbers, "Loserth" as an author:
  modern editors are **never** an author here).
- `git diff --stat`: nothing under `chunks/` changed.

## Also
- Add to `CONVENTIONS.md` §11 (future blocks): each source claim begins `Author, *Work* locus`, one
  authority per row where possible, and `scripts/xrefs.py` runs after a work closes.
- Commit locally. No push, no site build, no deploy.

## Report
Rows by work; places by author; FitzRalph by work (*De pauperie* / *Summa* / other); how many
*Summa* places match a book and chapter in `~/fitzralph`; skipped and review counts; then update
`~/.claude/projects/-Users-wilsonpruitt/memory/wyclif-latin-works.md` in two lines.
