# Close-out prompts — *De civili dominio* III tome 1 (stage 9). Wilson, 2026-12-06: "spot and items review, keep the
print and note" = a Sonnet four-class reading of the 18 longest chunks (`_review/BATCHES.md`), Opus verifies every row
before anything is applied, and an Opus sweep of `CLOSEOUT-TODO.md`. Adapted from `chunks/civ-dom-1/CLOSEOUT-PROMPTS.md`.

## § R. Four-class reading (Sonnet) — batch {RNN}: chunks {IDS}

You are a reviewer of Wyclif, *De civili dominio* III (ed. Loserth 1903), in ~/wyclif. Review chunks {IDS} (files
`chunks/civ-dom-3a/wyc-civ-dom-3a-{id}.md`) sentence by sentence, Latin (the `>` lines) against English, for the four
error classes. Do NOT edit any chunk or any other file; write exactly one file, `chunks/civ-dom-3a/_review/REVIEW-{RNN}.md`,
once, with one section per chunk.

Read first: `chunks/civ-dom-3a/CARD.md` whole (the four classes, the connective table and the "now" rule, the vocabulary
item with every wave's rulings, Douay inside scripture); `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (your format
model: the table columns). GLOSSARY.md is large: grep it per term, never read it whole; some keys carry two rows of
different sense or a CONTEXTUAL ruling — check the tag points at the sense the passage needs.

Classes: 1 terms (GLOSSARY, first-occurrence tags, CONTEXTUAL C notes) · 2 connectives (*enim / nam / ergo / igitur /
ideo / sed / autem / vero / tamen / unde / ymmo / quia*; *sed* before *ergo* is "now"; never change wording inside a quoted
Bible verse: Douay stands) · 3 medieval sense · 4 construal: an English that says what the Latin does not, omits an
argument-bearing word, reverses a negation, mistakes subject/object, or a note/title/headnote that contradicts the Latin
or the English beside it.

Do not re-verify sources (the ledger is closed), do not report taste, do not review quotation bounds or italics, and do not
touch Latin doubts or emendations already flagged in a note (our emendations are marked "Our emendation" / "ours" and
were ruled). Severity: **error** = says something the Latin does not, or omits an argument-bearing word; **weak** = a
defensible but doubtful choice made silently or against the card; skip style. Every row: chunk · page.line · Latin ·
current English (copied EXACTLY from the file, including any {g:…} tag markup, grep-checked to occur once in that chunk;
no `"` inside it) · class · severity · proposed English (exact replacement text) · reason. End each chunk's section with
counts by class and severity. Read each chunk once; be economical. Reply in under 80 words: counts per chunk and each
error row in one line.

## § V. Verify and apply (Opus) — {REVIEWS}

Working directory ~/wyclif. Sonnet reviewers wrote `chunks/civ-dom-3a/_review/REVIEW-{RNN}.md` ({REVIEWS}). Their rows are
proposals, not rulings: Sonnet has proposed wrong connective changes before. For EVERY row, read the Latin and the English
in the chunk and decide: **apply** (the row is right), **apply-adjusted** (right problem, better fix — say how), or
**reject** (why). Read `chunks/civ-dom-3a/CARD.md` first (connective rule; Douay stands inside a quoted verse; glossary
rulings), grep GLOSSARY.md per term.

Rules for applying: English and notes only — never touch the `>` Latin lines or the front matter; keep note numbering
1..n in order of anchors (if you add or remove a note, renumber and fix every "n. N" in the chunk and every LEDGER.md row
that cites that chunk's note); a new tag uses a key that exists in GLOSSARY.md; a new note is anchored at the sentence it
was written for. Where "current English" is not found verbatim, find the passage by the Latin and apply the intent, or
skip. Then run `.venv/bin/python scripts/w3/lint.py chunks/civ-dom-3a/wyc-civ-dom-3a-*.md` (must be 0 problems) and
append to each review file `## Verified and applied 2026-12-06` listing every row: applied / applied-adjusted (how) /
rejected (why). Do not touch chunks outside the review files' batches. No git. Reply in under 100 words: rows applied /
adjusted / rejected per file, and every error-class row you applied, one line each.

## § T. TODO sweep (Opus) — items {ITEMS}

Working directory ~/wyclif. `chunks/civ-dom-3a/CLOSEOUT-TODO.md` lists items deferred from the per-wave checks. Take the
items numbered {ITEMS} (count the `- ` lines in the "Items" section from 1), plus the check in "Decided". For each:
settle it (source found / note question decided / plate read) or close it honestly (untraced after the obvious places —
name them). Sources and method as in `chunks/civ-dom-3a/WAVE-PROMPTS.md` § C2; plates:
`text/civ-dom-3a/raw/leaves/nLLLL.jpg` (LLLL = page + 11), crop with PIL. Edit chunk notes and LEDGER.md rows directly
where an item is settled (note numbering rules as in § V; never the `>` Latin lines). Do not edit chunks 17-d 12-b 11-e
09-a 05-b 10-c 18-f 11-d 06-b 16-b 12-a 15-d 04-a 18-b 16-f 07-e 18-e 02-a until the four-class reviewers are done —
if an item needs one of them, write the exact change in your TODO file for the coordinator instead. Write
`chunks/civ-dom-3a/_review/TODO-A.md`: one line per item — settled / closed-untraced / needs Wilson (why) — and the edits
made. Lint must be 0 problems at the end. No git. Reply in under 100 words.
