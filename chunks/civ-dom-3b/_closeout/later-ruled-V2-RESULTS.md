# Later-ruled close-out, list V2: results

Source: `later-ruled-V2.tsv` (50 candidate rows, 6 chunks: 20-a, 24-a, 24-b, 24-i, 25-a, 25-d), done alongside the stage-9 rows of `_review/REVIEW-R03.md` (2026-12-24, Opus). Each candidate was checked against the chunk's `>` Latin, the GLOSSARY row and the English. No `>` lines were touched. Every touched chunk lints to 0 problems. Nothing is committed.

**Tally:** 1 English-substance change; 14 first-occurrence tags; 1 kept against the row, with a note; 4 skipped because the English already agrees and tagging is optional; 30 false positives (29 with no ruled sense in the chunk, 1 dealt with under another row).

## English-substance changes (row rendering replaces a conflicting one)

| chunk | row | Latin | old → new |
|---|---|---|---|
| 25-a | peccabilis / inpeccabilis (w50) | *si iure hoc est a natura peccabili* (566) | "from a sinful nature" → "from a nature [able to sin]{g:peccabilis}"; n. 17 records it (= REVIEW-R03 row 24) |

## Kept against the row, with a note

| chunk | row | Latin | decision |
|---|---|---|---|
| 25-d | peccabilis / inpeccabilis (w50) | *ante istos actus peccabiles* (576) | "these sinful acts" kept: "able to sin" is said of persons and does not construe of acts. n. 13 says so. The chunk's other hit, *peccabilitas*, is tagged (REVIEW-R03 row 4). |

## Tag-only changes (rendering already matched; first occurrence tagged)

| chunk | key | old → new |
|---|---|---|
| 20-a | cecare | "this sophism blinds [the world]" → "this sophism [blinds]{g:cecare} [the world]" |
| 20-a | testamentum | "the making of a testament" → "… a [testament]{g:testamentum}" (n. 11 names the row) |
| 20-a | purgatorium | "whether in purgatory" → "whether in [purgatory]{g:purgatorium}" |
| 24-a | peccatum-originale | "with respect to original sin" → "… [original sin]{g:peccatum-originale}" |
| 24-a | privacio | "as habit and privation" → "as habit and [privation]{g:privacio}" |
| 24-a | culpa | "in grace or in fault" → "in grace or in [fault]{g:culpa}" |
| 24-a | originaliter | "in sinning originally" → "in sinning [originally]{g:originaliter}" |
| 24-a | gravedo | "to know the gravity of sins" → "to know the [gravity]{g:gravedo} of sins" |
| 24-a | indurare | "finally be hardened" → "finally be [hardened]{g:indurare}" |
| 24-b | purgatorium | "punished in purgatory" → "punished in [purgatory]{g:purgatorium}" |
| 24-b | gravedo | "the degree of its gravity" → "the degree of its [gravity]{g:gravedo}" |
| 24-i | culpa | "a more perilous fault" → "a more perilous [fault]{g:culpa}" |
| 25-a | causa-efficiens | "as it has an efficient cause" → "as it has an [efficient cause]{g:causa-efficiens}" |
| 25-d | mereri | "A man can indeed merit" → "A man can indeed [merit]{g:mereri}" |

(Not on the list but done along the same lines: 25-a *originaliter* "did not sin [originally]{g:originaliter}". The wave 44, 46 and 47 tags from REVIEW-R03 rows 4, 12 and 26 are recorded in its Disposition.)

## Skipped: the English agrees and tagging is optional

| chunk | row | why |
|---|---|---|
| 24-b | acceptacio (divina) | Latin is the gerund *ad acceptandum* ("more prone to accept"), not the noun; the English agrees |
| 24-b | culpa | only in the sermon title *De Distinccione Culparum* ("*On the Distinction of Faults*"), which agrees; titles are not tagged |
| 24-i | premiacio | the gerund *ad premiandum* inside Bernard ("more prone to rewarding"); agrees |
| 24-i | eleccio (ceca) | *veritas in eleccione* "truth in the choice"; agrees. Left untagged because `eleccio` is also the key of the election rows |

## False positives (no occurrence of the ruled sense)

| chunk | row | hit actually found |
|---|---|---|
| 20-a | constitucio civilis / ecclesiastica | none |
| 20-a | civis / civitas | *civiliter*, *civilis* (civil lordship); *civilitas* has its own tagged row |
| 20-a | utilitas / potestas (Hugh) | *potestas* in a list of a community's forms, not Hugh's pair |
| 20-a | communitas (bonorum) | the community as an aggregate person, not the community of goods |
| 20-a | ecclesiasticus (singular) | the adjective *bona ecclesiastica* |
| 20-a | bona virtutis / bona nature (Archdeacon) | *bona nature / fortune* of ¶8, already tagged under the triad row |
| 20-a | testacio / testari / testator | *potestas* |
| 20-a | pompa | none |
| 24-a | simplicitas (oculi) | *simpliciter* |
| 24-a | ignorancia invincibilis / dampnabilis | *peccator dampnabilis*, *dampnabile simpliciter* (of sinner and sin, not ignorance) |
| 24-a | intellectus (of a proposition) | *potencia intellectiva* |
| 24-a | volicio confusa / distincta | *volendo confuse*, already tagged `confuse` |
| 24-a | dimittere (peccata) | *dimitterent malam consuetudinem*, "give up their evil custom", not forgiving sins |
| 24-a | posse loycum / naturale | none |
| 24-a | inesse (dubium de inesse) | *potuit inesse creature*, *nata est inesse* |
| 24-b | simplicitas (oculi) | *simpliciter* |
| 24-b | gratificare (ad denarium) | *gracia gratificante* |
| 24-b | vicium | the adjective *operibus viciosis* |
| 24-b | posse loycum / naturale | *videtur posse colligi* |
| 24-i | dignitas (ad penam, ad premium) | *amore vel odio dignus* (Eccles. 9:1, Douay) |
| 24-i | intellectus (of a proposition) | the faculty (*informat intellectum*, *superior intellectu*) |
| 24-i | volicio confusa / distincta | *distincte intenderit* |
| 25-a | peccabilitas | the hit is *peccabili*, dealt with under the *peccabilis* row above |
| 25-a | expediencia / expediens | none |
| 25-a | difficultacio | *difficultas* |
| 25-a | posse loycum / naturale | none |
| 25-a | inesse (dubium de inesse) | *debet inesse creature*, *alterum inesse* |
| 25-d | posse loycum / naturale | *possibilitas loyca* "the logical possibility", a different word, and the English already agrees |
| 25-d | signum (pro signo dato) | *in signo et suo signato*, sign and signified |
| 25-d | inesse (dubium de inesse) | *accidiam oportet … inesse* |

## Notes changed

"(no row)" → "(its row)": 25-d n. 2 (*ignorancia negacionis / affectata*), n. 11 (*peccabilitas*), n. 17 (*iracundia*, *gula*, plus *luxuria spiritualis*); 25-a n. 8 (*flagicium*). The one remaining "(no row)" in these chunks, 25-d n. 9 *incertantes*, is true: GLOSSARY has no row for it.
