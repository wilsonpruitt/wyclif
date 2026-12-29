# WORKFLOW — one volume, from scans to site (from M5 on)

*The score for every volume after the Dialogus. Current volume: *De benedicta incarnacione* (the first B+ volume, see § B+ below and `chunks/incarnacione/PILOT-LATIN.md`); *De potestate pape*: `chunks/potestate-pape/RESUME.md` (De ecclesia: `M5-RESUME.md`). Built from what the Dialogus measured (PLAN § Cost,
2026-09-29). Runs on the Claude Code plan, not the API (no API budget); `scripts/pilot/translate_api.py`
stays as the priced alternative. Hard stop before each volume: state the estimate, ask "which model, and go?"*

**The one cost rule.** Cost is round trips, not reading: every agent turn re-sends its whole context.
So each stage hands an agent everything it needs in one file, and the agent writes its output once.
Measured on Dialogus ch. 2 + 14: one agent per chunk ≈ 93k tokens/chunk; one agent per brief ≈ 55k/chunk;
the same shape as a single API call ≈ 40k/chunk at $0.22/page.

## B+: how the Latin is established (Wilson, 2026-10-21; every volume from *De benedicta incarnacione* on)

A blind Sonnet transcription of each page is the text, and Fordham and the vote only check it. The pilot,
*De incarn.* pp. 3–12, measured it: 0 word errors in ~2,780 words at 9.4K tokens/page. Correcting Fordham
cost 11.2K/page and kept one of Fordham's errors. The vote with plate crops cost 18K/page and still left 30
errors, among them lost foot lines and lost line openings that no scan has. For a B+ volume:

- `touch text/SLUG/BPLUS`. `vote.py` then writes its pages to `text/SLUG/vote/` and never overwrites the text.
- Stages 1–2 run as below (the vote is free). **Stages 3, 3b, 4 and 4b do not run:** their errors are the
  vote's, not the transcription's. Stage 2B replaces them.
- **2B. Transcribe and check.**
  1. `.venv/bin/python scripts/w3/fetchleaves.py SLUG FIRST LAST` (the primary scan's page images).
  2. Sonnet agents with `scripts/w3/BT-BRIEF.md`, ~10 pages each, give each one SLUG, the pages and the
     OFFSET. Pages are independent, so agents may run in parallel (a few at a time).
  3. `.venv/bin/python scripts/w3/bplus.py SLUG`. A word Fordham or the vote supports stands; a run both
     witnesses garble (non-word, other spacing, cut off, known OCR confusion) stands by rule
     (`bplus_rules.tsv`, for audit); the rest go to `bplus_queue.tsv` (SUB, BT-ONLY, OMIT, and AGREE:
     Fordham and the vote agreeing with each other against the transcription, which always goes to the plate).
  4. `crops.py SLUG --queue bplus_queue.tsv --out crops_bplus --decisions bplus_decisions.tsv`, then one Sonnet
     agent reads the sheets into `bplus_decisions.tsv` (page, pos, rule, forms, reading, note: SUB/BT-ONLY:
     the print's words for the run or `∅`; OMIT: the words the print has there or `∅`).
  5. Re-run `bplus.py`: queue 0, stale 0.
  It writes `pNNN.la.txt` and `pNNN.tok.jsonl` in the vote's format, with the printed line (`ln`) counted on
  the transcription, so stages 5 onward run unchanged.
- **Measured on *De benedicta incarnacione* (2026-10-21):** 232 pages, 59,555 words, 23 transcription agents
  ≈ 2.32M (≈10K/page), crop reads 44 + 7 items ≈ 0.1M. The check caught 9 transcription errors, all of them a
  typo or the reader "correcting" the print (*humanitus* → *humanitas* ×3, Harris's misprints *antem* and
  *moriebatnr* fixed, *sententiam* for *sentenciam*): the brief now forbids it. Before the AGREE rule the
  three *humanitus* passed (the lexicon lacks the word): audit `bplus_rules.tsv` for runs where a witness
  has a different real word.
- **Pages without Fordham** rest on the vote alone, so expect more queue items there. A volume with no
  Fordham at all is untested.
- To fix a transcription error found later, edit `bt/pNNN.txt` and re-run `bplus.py`, then `relatin.py`.
  Never edit `pNNN.la.txt`: it is regenerated.
- **Footnote figures (Harris keys his apparatus by them, not by line):** `bplus.py` keeps them as `foot`
  tokens and writes them as superscripts on the word before (`Prelibato¹`) in the page text and the
  scaffolds, so the translator can match figure to apparatus; `boundaries.py` and the word counts ignore
  them. The transcription's `> ` argument lines (the editor's bracketed chapter summary) become their own
  ¶ block, marked by a comment; the CARD says what of it is translated.
- **Stage 5 side-notes are a per-volume decision.** Loserth's are short notes (*De pot. pape*: 559 bands,
  0.66M); Harris's margin is a running English abstract (*De incarn.*: ≈8,100 OCR lines, 21,500 words,
  ≈2.3M to transcribe fresh). *De incarn.* drops them (Wilson, 2026-10-21: `META[...]['sidenotes']=False`,
  the headnote says so once); the margin's scripture references still reach the scaffold as "margin
  matter". Size the margin (`wc -l sidenotes/SLUG.tsv`) before promising the pass.

## Short works (lessons of *De fundatione sectarum*, 2026-12-29)

- The B+ readers copy the page foot (`text/SLUG/foot/`) in the same pass as the text; no separate foot pass.
- `scripts/w3/tesswit.py` makes the second witness where no other scan is usable.
- One ledger check at the end for the whole tract (`rows-all.md`), not one per wave; connectives in two runs.
- The coordinator reads every chunk against the Latin; this replaces the close-out readers at this size.
- A line range must not end on a word split over the line; check the ranges and the footnote figures before the commit.

## Stages (SLUG = the volume, e.g. `ecclesia`)

1. **Witnesses.** `.venv/bin/python scripts/w3/witness.py SLUG` — all free scans + Fordham → token streams;
   also writes `sidenotes/SLUG.tsv` and **`text/SLUG/apparatus.json`** (the editor's page-foot apparatus,
   by leaf; the briefs need it). ⚠ *De ecclesia* and *De officio regis* must be rebuilt: delete their
   `text/SLUG/witnesses/` first (witness.py skips existing files).
2. **Vote.** `.venv/bin/python scripts/w3/vote.py SLUG` → `text/SLUG/pNNN.la.txt` + `plate_queue.tsv`.
3. **Plate pass (Latin; vote-text volumes only, see § B+).** `scripts/w3/crops.py SLUG` → crop sheets; one Opus agent per ~40 sheets writes
   `plate_decisions.tsv`; re-run vote.py.
3b. **Lost runs (from 2026-10-07; every volume, essential without Fordham).** After the re-vote:
   `.venv/bin/python scripts/w3/lostruns.py SLUG` diffs each page against every other scan for runs of 3+ words
   the text lacks, and scores how much of each run the text already has. Read every LIKELY LOST row (score
   < 0.75) on the plate and restore it by `tokenfix.tsv` (a multi-word `fixed`; `^word` = the page's first token
   only). *De potestate pape*: 42 rows, 1 real loss (p. 216, two lines, with no GAP queued), 0.21 against ≥ 0.80
   for every garbled-but-present run. It sees the pivot's OWN losses, not ones every scan shares (M2 lesson 2).
   If a page's pivot leaf has no OCR at all (faded), the vote skips it silently: `text/SLUG/pivotpatch.tsv`
   (page, witness, leaf, note) takes the page from another scan. Check `ls text/SLUG/p*.la.txt | wc -l`.
4. **Majority-error sweep.** `.venv/bin/python scripts/w3/nonword.py SLUG` → `text/SLUG/nonwords.tsv`.
   Filter to OCR-confusion suspects (rn/m, ni/h, c/e, u/n, a bracket read as *j* …) and read those on the
   plates in the same pass as stage 3 or 5. Never trust `catalog/lexicon/agreed.txt` as evidence.
4b. **Scar sweep (from 2026-10-01; De ecclesia found ~600 scars left after stage 4).** vote.py's `scar_fix`
   now strips the character class (`%`, `3o`, quote marks, `numerUS`, alinea letters) on every run. Then:
   `python3 scripts/w3/pl_lexicon.py` (once per machine) → `scars.py SLUG` → `scarqueue.py SLUG`
   (rule fixes as `plate_decisions.part97.tsv`; the rest as `scar_queue.tsv`) → `crops.py SLUG --queue
   scar_queue.tsv --out crops_scars` → one **Sonnet** agent per ~9 sheets with `crops_scars/BRIEF.md` →
   readings as OVERRIDE rows → merge into `plate_decisions.tsv` → `vote.py` (stale must be 0) →
   `relatin.py SLUG` (Latin of DRAFT chunks only). Add confirmed pairs to `catalog/lexicon/ocr_artifacts.tsv`.
   Measured on *De ecclesia*: ~230 by rule, 142 on the plates, 224K tokens.
   **Commas read as stops (from 2026-10-07):** every scan reads many of the print's commas as full stops. Loserth
   capitalises after every stop, so `vote.py` turns `word. lower` within one line into `word, lower` (*De potestate
   pape*: 418; plate sample 12/13). Line-end cases go to `commas_eol.tsv`: read them on the plate and write pair
   tokenfix rows (`word. next` → `word, || next`); *De pot. pape* 111 → 84 commas, 12 stops, 2 no stop. That file
   is rewritten by every vote run, so run the FULL vote before reading it. Earlier volumes (Dialogus, *De ecclesia*) still
   carry the stops: a re-vote would fix their Latin. Side-note English (*may*, *is*, *has*) often sits right after one.
   One-off fixes no rule reaches and no position can carry: `text/SLUG/tokenfix.tsv` (page, printed, fixed),
   applied by the vote's writer. ⚠ A folio mark is still glued to its token when PAIR rows apply (`no| mine`, `an| tipapa.`): write the pair with the `|`. After any Latin change, `relatin.py SLUG --also <translated> --dry` must show 0.
   ⛔ **tokenfix repairs the OCR, never the print.** If the plate shows the "wrong" form (Loserth's misprint:
   *faciendo*, *69*, *novam* in *De ecclesia*), the Latin keeps it and the English follows a conjecture with a
   T note "our emendation" (standing rule). A row whose printed form is a real word or a numeral needs "plate:"
   in its note, i.e. it was read on the plate, not inferred.
5. **Scaffolds + side-notes.** `.venv/bin/python scripts/w3/chapters.py SLUG` → `chunks/SLUG/wyc-SLUG-NN.md`.
   Then ONE plate agent per ~10 chapters corrects the OCR side-notes against the plates (it is image work;
   kept out of translation, where it cost extra round trips). The same agent, on the same pages, does two
   more things (lessons of the *De ecclesia* close-out, which paid for them at the end instead):
   - **Italics — track, don't verify.** Italics are the editor's call (Loserth marking what he took for a
     quotation), not the manuscript's (Wilson, 2026-10-04). So: record the italic runs only as a by-product of
     this plate pass, and `brief.py` inlines them per page so the translator sees the editor's quotation
     bounds as evidence. No separate italics pass, no review rows for quotation bounds, no close-out check of
     them. ✅ **From the data, not the plates (2026-10-07):** the primary scan's `_abbyy.gz` marks italics, so
     `python3 scripts/w3/italics.py SLUG` → `text/SLUG/italics.tsv` (page, text; pages numbered from the
     running heads, since ABBYY indices drift against the leaves; apparatus runs dropped). Read the plate
     only for a scan without ABBYY.
   - **Boundaries.** `python3 scripts/w3/boundaries.py SLUG` lists every ¶ or chunk end without a stop
     (*De ecclesia*: 58). Read each on the plate: a false ¶ break (an alinea letter read as a break) is
     merged before translation; it lost *plus* at 46.24 (and the S2 plate check found four more lost words).
     ⚠ **A false ¶ usually hides a LOST WORD** (*De potestate pape*, 2026-10-07: 6 of 11 false breaks). The side-note
     box swallows the first word of the line beside it, in every scan alike (so no vote or cross-scan diff sees it),
     and the shortened line reads as an indent. `boundaries.py` also lists ¶s opening in lower case (a false break
     even after a stop). Restore the word with a pair tokenfix (`prev first` → `prev word first`), which also
     removes the break; `a || b` sets both tokens and keeps the second's ¶. The printer's signature line
     (*De Potestate Pape. 14*) is dropped by the vote.
     A merge is a row in `text/SLUG/paramerge.tsv` (page, first, note: the first word of the false ¶ as it
     stands in `pNNN.la.txt`; ✅ built 2026-10-07), since `pNNN.la.txt` is regenerated on every vote;
     `vote.py` reports an unmatched row as STALE. A chunk split inside a sentence is moved to the
     nearest stop (12-c ended on *patet*). Verse lines and headings stay.
6. **Volume card.** `chunks/SLUG/CARD.md`, adapted from `chunks/dialogus/CARD.md` (editor, sigla, the
   volume's register). Per PLAN, the FIRST chunk is translated and reviewed in a fresh session against the
   four classes before the rest run; card changes land before stage 7.
7. **Translate, in briefs.** `.venv/bin/python scripts/w3/brief.py SLUG NN NN NN` (3–5 chunks) →
   `chunks/SLUG/_briefs/…md` and the one-line agent prompt. One Opus agent per brief, one brief at a time
   (so each brief inherits the glossary rulings of the last — not a RAM limit any more). Between briefs the coordinator rules glossary proposals (census + dikaiosune rule; Wilson for
   genuinely doubtful register) and commits.
   ⛔ **Never re-vote or `relatin.py` pages that a RUNNING translation agent's chunks cover** (incl. a chunk's first
   page shared with the previous chunk's last). relatin refreshes every DRAFT chunk whose Latin changed, and a chunk
   still in an agent's hands is a draft: *De pot. pape* 08-c's finished translation was overwritten this way
   (2026-10-08) and had to be redone. Before each commit: every chunk an agent reported must show `status: translated`
   and no `[ENGLISH]` (`grep -L 'status: translated'`; `grep -l '\[ENGLISH\]'`).
8. **Per-wave checks, not at the end** (the Dialogus close-out cost 1.3M doing them at the end; *De ecclesia*
   ~5.3M, because two of these were skipped or deferred):
   - ledger rows from the agent's report → `LEDGER.md`, and verify THAT wave's rows against the sources
     (local PL at `~/patrologia/sources/pl/tei/`; `bible.py`; the editor's intro OCR). "Not local" is not a
     reason to defer: use the web sources in `chunks/ecclesia/CLOSEOUT-PROMPTS.md` §C (corpusthomisticum for
     Thomas incl. *In Sent.*; archive.org Friedberg, Quaracchi Bonaventure; Wyclif's own works in
     `sources/ia-ocr/`, *Summa* book 4 = *De civ. dom.* II, book 5 = *De civ. dom.* III). *De ecclesia*
     deferred 243 rows and paid ~1.9M to close them at the end;
   - *sed/autem*: run `chunks/ecclesia/_connectives/extract.py` adapted to the wave's chunks, and the check
     agent on it (~45K per brief), then `apply.py`. *De ecclesia* skipped this ("agent's own report only")
     and found 69 errors at the end, mostly a minor premiss before *ergo* rendered "but";
   - **glossary conform:** when a term is ruled, grep the already-translated chunks for it and conform tags,
     renderings and notes in the same commit. Most class-1 review rows were tags and notes that predated a
     ruling made on those very lines;
   - split-tag check (`grep -o '\]{g:[^}]*}[A-Za-z]'`) and `lint.py chunks/SLUG/*.md` (it now checks every
     tag key, incl. ones with spaces or capitals, which the site cannot render).
9. **Close-out.** A four-class review of the long, dense chunks only (short ones were clean), and the
   Latin doubts on the plates. If stages 5 and 8 ran as written, there is no connective pass and no ledger
   backlog here. Rewrite PLAN's cost row from the measured rate.
10. **Site.** `site/build.py` renders the Dialogus only: generalize it to render every translated work
    under `/SLUG/` and add the volume to `READ_NOW`; then `build.py` and the CLI deploy
    ([[reference_wyclif-deploy]] in memory; the Vercel project is NOT git-connected — keep it so).
    ⛔ Every deploy is Wilson's per-deploy OK.

## Standing traps (all met on the Dialogus)
- ⛔ The page-foot apparatus from OCR (`apparatus.json`) misses whole feet and drops single entries (*De civ. dom.* III
  tome 2: no foot on 29 pages, 59 entries dropped on 33 more). Before cutting briefs, compare every page's plate foot with
  the OCR on 900-px contact sheets (Sonnet, ≈ 0.3M per 300 pp.) and fix `apparatus.json`; a brief with no foot is read as
  "this page has no foot". Tools and precedent: `chunks/civ-dom-3b/_closeout/`.
- `bible.py` book aliases: check a new abbreviation resolves to the right book (Isaiah once returned 1 Samuel).
- Speaker and chapter structure comes from the Latin; data shown on the site must be computed, not written
  from expectation (the home-page caption was wrong once).
- The site's `scrub()` strips process words (LEDGER ids, scaffold, pilot, OVERRIDE, review codes); grep
  `site/dist` for leaks after every build.
- `vercel link` git-connects the project silently: run `npx vercel git disconnect` after any new link.
