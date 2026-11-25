# Review R01: *De civili dominio* I, chunks prol, 01-a, 01-b, 02-a, 02-b, 02-c (four-class reading, Sonnet)

Method: sentence by sentence, Latin (`>` blocks) against English, with CARD.md (whole), REVIEW-prol-01a.md as format model, GLOSSARY.md grepped per term. Scripture checked with bible.py (Hos 8:4, Col 1:16). Every connective accounted for; the rulings of REVIEW-prol-01a are already applied in prol and 01-a and were not re-reported. Strings are copied exactly from the files (each on one line, grep-checked to occur once in its chunk).

## prol

No rows. Both principles, the headnote and notes 1-2 agree with the Latin and the card.

Counts: class 1: 0 · 2: 0 · 3: 0 · 4: 0 (error 0, weak 0).

## 01-a

No rows. Checked: the *sed* / *set* minors (2.7-3.27: "Now" before *ergo* at 2.9, 2.15, 2.21 ✓; 4.14 "now to Peter's distribution" ✓; *Iste autem* "Now" ✓), the *ymmo*, *enim*, *nam*, *ergo* renderings, Douay inside Matt. 6:22-23 and John 12:25, *intelligit per* "means by", *movet* subject/object, *ius* / *iusticia* family, *ratificacio*, *bonum de genere*.

Counts: class 1: 0 · 2: 0 · 3: 0 · 4: 0 (error 0, weak 0).

## 01-b

No rows. Checked: *quemcunque autem* "and" ✓; Augustine's *autem* / *vero* ✓; *Sed nullum est pertinens* "now" before *ergo* ✓; *Sed et hoc omnes rectiloqui* ("Now ... too" brings the premiss to bear on *palam sequitur*) ✓; *Hoc ergo habito* ✓; *Contra, si Deus* ✓; Hos. 8:4 "but not by me" is Douay verbatim ✓; 1 Cor. 13:3 ✓; the † at *relacio* and *quocunque* noted; *esse primum / secundum* ✓.

Counts: class 1: 0 · 2: 0 · 3: 0 · 4: 0 (error 0, weak 0).

## 02-a

| # | chunk · page.line | Latin | current English | class | severity | proposed English | reason |
|---|---|---|---|---|---|---|---|
| 1 | 02-a · 8.24 | *Licet autem raciones tres predicte dent fidem* | Now although the three reasons aforesaid | 2 | weak | And although the three reasons aforesaid | *Autem* here only extends the discourse to the further six reasons; it brings no minor premiss. Card: continuative *autem* is "and", "not 'now'". |
| 2 | 02-a · 10.30 | *debemus tamen communicare cum ipso, specialiter correpcione fraterna et aliis bonis* | yet we ought to communicate with him | 1 | error | yet we ought to [share]{g:communicare} with him | GLOSSARY (wave 7) *communicare* "share", "Not 'communicate'" (the one *communicare* in the chunk, so it carries the tag). "Communicate with him" says we ought to hold converse with the sinner, not share goods with him, which is what *correpcione fraterna et aliis bonis* and *de quanto media sunt* say; it also contradicts the sense of the refusal to *donare / prestare* just above. |

Counts: class 1: 1 (error 1) · 2: 1 (weak 1) · 3: 0 · 4: 0. Totals: error 1, weak 1.

## 02-b

| # | chunk · page.line | Latin | current English | class | severity | proposed English | reason |
|---|---|---|---|---|---|---|---|
| 1 | 02-b · 11.22 | *dans sibi quidquid communicatum est reprobis* | giving to her whatever is communicated to the reprobate | 1 | error | giving to her whatever is [shared]{g:communicare} with the reprobate | GLOSSARY *communicare* "share", not "communicate". Wyclif's point is that the church is given all that the reprobate share in (goods of nature and fortune). First occurrence in the chunk: tagged. |
| 2 | 02-b · 11.25 | *Deus communicando dat et vult ipsum habere talia* | God, communicating, gives and wills him to have such things | 1 | error | God, sharing, gives and wills him to have such things | Same ruled row; second occurrence, untagged. |

Counts: class 1: 2 (error 2) · 2: 0 · 3: 0 · 4: 0. Totals: error 2, weak 0.

## 02-c

| # | chunk · page.line | Latin | current English | class | severity | proposed English | reason |
|---|---|---|---|---|---|---|---|
| 1 | 02-c · 15.22 | *secundum iniusticiam iam instantem* | according to [injustice]{g:iniusticia} then present | 3 | weak | according to [injustice]{g:iniusticia} already present | *Iam* is "already / now", not "then": no past moment is in view. Note 4 itself says "the predestinate man's present injustice", answering *secundum presentem iusticiam* above; "then" introduces a time the Latin does not name. |

Counts: class 1: 0 · 2: 0 · 3: 1 (weak 1) · 4: 0. Totals: error 0, weak 1.

## Batch totals

error 3 (02-a 1, 02-b 2) · weak 2 (02-a 1, 02-c 1). Both errors are one cause: *communicare* rendered "communicate" against the wave-7 ruling.

## Verified and applied 2026-11-24

Opus, against the Latin and CARD.md (with the stage-9 rulings: *communicare / communicacio* CONTEXTUAL; 1 Tim 6:17 "lends" only where Wyclif argues from *prestat*; *fucus sophisticus* sophistical pretence). Lint: 124 chunks, 0 problems.

- prol, 01-a, 01-b: no rows. Stage-9 grep of these chunks: no *communicare*, *fucus* or 1 Tim 6:17; nothing to bring into line.
- 02-a row 1 (8.24 *Licet autem*): **applied**. A continuative *autem* opening the six further reasons; no minor premiss. "And although …".
- 02-a row 2 (10.30 *communicare cum ipso*): **applied**, plus the C note the CONTEXTUAL ruling requires: "[share]{g:communicare} with him"; new n. 13 (goods: fraternal correction *et aliis bonis*, against the refusal to lend or bestow; not communion with the sinner). Old nn. 13–16 renumbered 14–17; the transcription notes' two "(n. 13)" now "(n. 14)". No LEDGER row cites 02-a nn. 13–16 (L02a-1 n. 1, L02a-2/3 n. 10): LEDGER untouched.
- 02-b row 1 (11.22 *communicatum est reprobis*): **applied** ("[shared]{g:communicare} with the reprobate"); the C point added to n. 2, which is anchored at this sentence (code now **G/C.**), so no renumbering.
- 02-b row 2 (11.25 *communicando*): **applied** ("God, sharing, gives").
- 02-c row 1 (15.22 *iam instantem*): **rejected**. "Then present" is relative to *peccaverit* ("however gravely he has sinned"): the injustice present at the time he sinned, which is the Latin's point; n. 4 already ties it to *presentem iusticiam*. "Already" adds nothing the Latin needs.
