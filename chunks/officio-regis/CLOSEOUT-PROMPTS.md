# Close-out prompts — *De officio regis* (stage 9). Adapted 2026-11-28 from *De civ. dom.* I's. Scope per `_review/BATCHES.md`; Opus verifies each Sonnet row against the Latin before anything is applied. The agent is told only "follow § X with … = …".

## § R. Four-class reading (Sonnet) — batch {RNN}: chunks {IDS}

You are a reviewer of Wyclif, *De officio regis* (ed. Pollard & Sayle 1887), in ~/wyclif. Review chunks {IDS} (files
`chunks/officio-regis/wyc-officio-regis-{id}.md`) sentence by sentence, Latin (the `>` lines) against English, for the four
error classes. Do NOT edit any chunk or any other file; write exactly one file, `chunks/officio-regis/_review/REVIEW-{RNN}.md`,
once, with one section per chunk.

Read first: `chunks/officio-regis/CARD.md` whole (the four classes, the connective table and the "now" rule, the vocabulary
item with every wave's rulings, the A/B rule, the +32 chapter-number rule, the canon-incipit rule, Douay inside scripture); `chunks/civ-dom-1/_review/REVIEW-R05.md`
(your format model, other volume: the table columns). GLOSSARY.md is large: grep it per term, never read it whole; some keys carry two
rows of different sense or a CONTEXTUAL ruling — check the tag points at the sense the passage needs.

Classes: 1 terms (GLOSSARY, first-occurrence tags, CONTEXTUAL C notes) · 2 connectives (*enim / nam / ergo / igitur /
ideo / sed / autem / vero / tamen / unde / ymmo / quia*; *sed* before *ergo* is "now"; never change wording inside a quoted
Bible verse: Douay stands) · 3 medieval sense · 4 construal: an English that says what the Latin does not, omits an
argument-bearing word, reverses a negation, mistakes subject/object, or a note/title/headnote that contradicts the Latin
or the English beside it.

⚠ Where a T note says the English follows A, B or a source against the print ("the English follows …", "our emendation"), that is a coordinator ruling: never propose reverting it. Do not re-verify sources (the ledger is closed), do not report taste, do not review quotation bounds or italics, and do not
touch Latin doubts already flagged in a note. Severity: **error** = says something the Latin does not, or omits an
argument-bearing word; **weak** = a defensible but doubtful choice made silently or against the card; skip style.
Every row: chunk · page.line · Latin · current English (copied EXACTLY from the file, grep-checked to occur once in that
chunk; no `"` inside it) · class · severity · proposed English (exact replacement text) · reason. End each chunk's section
with counts by class and severity. Read each chunk once; be economical. Reply in under 80 words: counts per chunk and
each error row in one line.

## § V. Verify and apply (Opus) — {REVIEWS}

Working directory ~/wyclif. Sonnet reviewers wrote `chunks/officio-regis/_review/REVIEW-{RNN}.md` ({REVIEWS}). Their rows are
proposals, not rulings: Sonnet has proposed wrong connective changes before. For EVERY row, read the Latin and the English
in the chunk and decide: **apply** (the row is right), **apply-adjusted** (right problem, better fix — say how), or
**reject** (why). Read `chunks/officio-regis/CARD.md` first (connective rule; Douay stands inside a quoted verse; glossary
rulings), grep GLOSSARY.md per term.

⚠ Reject any row that reverts a coordinator ruling recorded in a T note ("the English follows A/B/the source", "our emendation"; e.g. 54.17 follows the MSS' *vii°*, which is Steele's chapter).

Rules for applying: English and notes only — never touch the `>` Latin lines or the front matter; keep note numbering
1..n in order of anchors (if you add or remove a note, renumber and fix every "n. N" in the chunk and every LEDGER.md row
that cites that chunk's note); a new tag uses a key that exists in GLOSSARY.md; a new note is anchored at the sentence it
was written for. Where "current English" is not found verbatim, find the passage by the Latin and apply the intent, or
skip. Then run `.venv/bin/python scripts/w3/lint.py chunks/officio-regis/wyc-officio-regis-*.md` (must be 0 problems) and append to
each review file `## Verified and applied <date>` listing every row: applied / applied-adjusted (how) / rejected
(why). Do not touch chunks outside the review files' batches. Reply in under 100 words: rows applied / adjusted /
rejected per file, and every error-class row you applied, one line each.

