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
