# Review R02: *De civili dominio* III, tome 2, chunks 25-h, 19-c, 19-f, 22-d, 25-b, 27-d

Four-class reading (Sonnet), 2026-12-24. Method as tome 1's REVIEW-R01: sentence by sentence, Latin (the `>` lines) against English, with CARD.md read whole and GLOSSARY.md grepped per term; every `{g:key}` tag was also checked against its GLOSSARY row. Not re-verified: sources (ledger closed), quotation bounds, italics, Latin doubts and emendations already flagged in a note, print misprints kept by rule. Result: **two errors** (rows 9 and 21, both silent emendations of the print, unflagged by any note); all other rows are **weak** (a defensible but doubtful choice made silently, a tag pointing at the wrong row, or a connective that the card's "now" rule does not support).

**Locations.** The chunk files carry no line numbers, so page.line gives the printed page and the paragraph's line range as the chunk states it (¶ range in brackets). "Current" strings are copied exactly and each was grep-checked to occur once in its chunk (a few strings are chosen to avoid the same words recurring in a note). Connectives were accounted for in every paragraph. The *sed/autem* places where "now" rests on the card's syllogism rule and the rule is met (*ergo/igitur/ideo* follows) were left: 22-d ¶1 *sed omnis peccator … ergo*; 22-d ¶3 *sed omnis nocumenti … ergo*; 25-b ¶2 *In se autem … ideo*; 25-h ¶5 *sed infinitum maior … igitur*; 19-f ¶2 *Christus autem … ideo*; 19-f ¶1 *Pena autem … ergo*. Rows 5, 12 and 24 are *autem/sed* "now" places where no *ergo/igitur/ideo* follows the clause.

| # | chunk · page.line | Latin | current English | class | severity | proposed English | reason |
|---|---|---|---|---|---|---|---|
| 1 | 19-c · 385 (¶2, 385.8–385.22) | *quod actus carnalis coniugii … plus distrahunt, quam civilis dominacio … a spirituali sacerdotis ministerio* | [draw]{g:distrahere} away | 1 | weak | draw away | The tag points at the only row, *distrahere (divicias)* "sell off" (the third of acquiring, keeping, disposing), a different sense; here the verb is "draw away from". Untag. |
| 2 | 19-c · 385 (¶2) | *Et Jeronimus et sancti doctores dicunt* | Jerome and the holy [doctors]{g:doctores} say | 1 | weak | Jerome and the holy doctors say | The only row for `doctores` is *doctores signorum* "the doctors of signs" (the logicians); no row covers the fathers. Untag (same at 19-f row 8). |
| 3 | 19-c · 385 (¶2) | *penes proprietatem et exproprietatem civilem* | and civil propertylessness that | 1 | weak | and civil [propertylessness]{g:exproprietas} that | First occurrence in the chunk of a ruled term (row *exproprietas (civilis)* "civil propertylessness", W31, "set against proprietas civilis") is untagged, though *proprietas* beside it is tagged. |
| 4 | 19-c · 385 (¶2) | *cum fuissent in statu innocencie* | [the state of innocence]{g:status-innocencie} | 1 | weak | the state of innocence | The row *status innocencie* says "recurring; untagged". Same at 25-b row 26. |
| 5 | 19-c · 387 (¶10, 387.36–388.19) | *Idem autem est Christum diligere et diligere sponsam suam* | Now it is the same to love Christ | 2 | weak | And it is the same to love Christ | Not a minor premiss: no *ergo/igitur/ideo* concludes from this clause (the next *ergo*, after *Avaricia quidem … Eph. V, 5*, closes the Ephesians argument, and *Si igitur fideles* is a fresh inference). *Autem* continues the same step: "and", the card's rule. Note 15 ("'now'") would change with it. |
| 6 | 19-c · 387 (¶10) | *amorem temporalium parentum ymmo vite proprie* | the love of temporal goods, of parents, indeed of his own life | 4 | weak | the love of temporal goods, of parents, indeed of his own life [C note: no comma in the print after *temporalium*; "of earthly parents" is the other construal] | The English silently supplies "goods" and a comma; *temporalium parentum* is also a plain genitive pair ("of earthly parents"), the same fourfold of Luke 14:26. Not flagged by any note. Note only; English may stand. |
| 7 | 19-f · 398 (¶1, 397.14–399.7) | *Et idem dicit Augustinus super Johanne Omelia VI, et quotlibet leges tam canonice quam civiles* | homily 6, and [399] any number of laws, canonical as well as civil | 4 | weak | homily 6, and [399] [so say] any number of laws, canonical as well as civil | *Leges* is the subject of an understood *dicunt*; as written the English can be read as Augustine saying "any number of laws". |
| 8 | 19-f · 400 (¶3, 399.22–400.22) | *Scriptura sacra … per sanctos doctores ad illum sensum exposita* | by the holy [doctors]{g:doctores} | 1 | weak | by the holy doctors | Wrong row: see row 2 (only *doctores signorum* exists). |
| 9 | 19-f · 400 (¶4, 400.23–401.39) | *nullum ordinare clericum nisi qui mecum vellet manere aut si vellet a proposito discedere, recte illi tollerem clericatum* | except one who would stay with me, so that, if he wished to depart from the purpose | 2 | **error** | except one who would stay with me, or if he wished to depart from the purpose [T note: print *aut*; Augustine and Gratian read *ut*, which "so that" translates] | The print has *aut* ("or"); the English renders Augustine's *ut* ("so that") without a note (n. 17 records *mitto/muto* but not this). Translate the print, or keep "so that" with a T note naming the emendation; as it stands the English says something the Latin does not. |
| 10 | 19-f · 401 (¶4) | *est de racione clerici habere omnia in communi* | it is of the nature of a cleric to have all things in common | 3 | weak | it belongs to the very notion of a cleric to have all things in common | *De racione* is "of the notion / definition" (the whole argument is about the *descripcio clerici*); "nature" is no row and blurs it. |
| 11 | 22-d · 468 (¶3, 467.34–469.13) | *ad tantum siquidem bonum prosunt, quia ad totale bonum domus Domini* | namely to the total good of the house of the Lord | 2 | weak | because [they profit] to the total good of the house of the Lord | *Quia* is "because": the sentence gives the reason they profit "to so great a good"; "namely" drops a causal link the Latin states. |
| 12 | 22-d · 470 (¶4, 469.14–470.31) | *est autem peccator et specialiter qui ex alciori dignitate magis proficeret maximus inimicus eciam sibi ipsi* | now the sinner, and especially one who from a higher dignity would profit more | 2 | weak | and the sinner, and especially one who from a higher dignity would profit more | The minor of the fool-and-enemy comparison has no *ergo/igitur/ideo* after it (the later *ideo* answers *quod autem non sentit*, its own clause). By the card's rule it is "and". Note 22 ("the minor, 'now'") would change with it. |
| 13 | 22-d · 468 (¶3) | *in genere nocent in quantum peccant et prosunt in quantum bonos exercitant* | in kind they harm insofar as they sin | 1 | weak | in kind they harm [insofar as]{g:in-quantum} they sin | First occurrence in the chunk of a ruled term (row *in quantum (reduplicative)*), tagged at 19-c ¶2, is untagged here. |
| 14 | 25-b · 566 (¶1, 566.15–567.33) | *Dimitto autem cecas instancias* | And I pass over the blind instances | 1 | weak | And I pass over the blind objections | Row *instancia* = "objection", ⛔ not "instance" (T. p. 373). Where a counter-case is meant (W50) a C note is required; n. 1 describes the puppy case but does not say it is a counter-case. |
| 15 | 25-b · 566 (¶1) | *in ministerio sanguinis vel sanctis* | in the ministering of the blood or holy | 1 | weak | in the ministry of the blood or holy | *Ministerium* is the row "ministry"; "ministering" is the row of *ministracio*. (Latin doubt on *sanctis* already noted.) |
| 16 | 25-b · 567 (¶1) | *Videtur tamen quod parentes lapsi generare possent innocentem simpliciter ut Mariam virginem* | of the [absolute power]{g:potencia-absoluta} of God, beget one simply innocent | 1 | weak | of the [absolute power]{g:potencia-absoluta} of God, beget one innocent without qualification | Row *simpliciter*: ⛔ never "simply". Note 7's "simply innocent" changes with it. |
| 17 | 25-b · 568 (¶6, 568.36–568.42) | *pater forisfacit in regem … forisfaciens in regem regum* | a father forfeits against the king | 1 | weak | a father commits forfeiture against the king | Row *forisfacere* = "commit forfeiture"; "forfeits against" is not English law-French sense (one forfeits *to* the king, offends *against* him). Same fix at "much more [one] forfeiting against the King of kings"; note 12's "forfeits" with it. |
| 18 | 25-b · 570 (¶9, 570.8–570.23) | *quando est simpliciter convertibilitas* | when there is, simply, convertibility | 1 | weak | when there is, without qualification, convertibility | Row *simpliciter*: ⛔ never "simply" (the pair is *simpliciter / secundum quid*). |
| 19 | 25-h · 590 (¶1, 589.4–590.22) | *secundum faciem et signa sensibilia temeritate phariseica iudicando* | and sensible signs with pharisaic rashness | 1 | weak | and perceptible signs with pharisaic rashness | Row *sensibilis* = "perceptible"; "sensible" is the rendering Thakkar (p. 362) condemns. |
| 20 | 25-h · 593 (¶5, 592.8–593.16) | *per accidens ac indirecte ut peccatum et alia mala moris* | sin and other evils of morals | 3 | weak | sin and other moral evils | *Mala moris* is "moral evils" (evil in conduct); "evils of morals" is a calque. |
| 21 | 27-d · 639 (¶3, 638.33–640.15) | *cum quilibet debet esse memor et sollicitus circa salutem anime que consistit causaliter in suo proposito qui debet esse fidelis procurator* | which consists causally in his superior | 4 | **error** | which consists causally in his [superior] | The print and chunk read *proposito* ("purpose"); the English says "superior" (*preposito*) with no bracket and no T note, though *qui … fidelis procurator* shows that *preposito* is meant (and *peccatore preposito* just above). Bracket it and add a T note ("our emendation: *preposito* for *proposito*"), or, if the plate reads *preposito*, repair the Latin. |
| 22 | 27-d · 641 (¶4, 640.16–641.35) | *fecerint occasionaliter bona de genere* | have not occasionally done things good in their kind | 1 | weak | have not by occasion done things good in their kind | Row *occasionaliter* = "by occasion" ("Occasion, not cause"); "occasionally" means "from time to time", which the Latin does not say. |
| 23 | 27-d · 641 (¶4) | *quem reportant beati occasionaliter ex dampnatis* | the profit which the blessed occasionally take from the damned | 1 | weak | the profit which the blessed take by occasion from the damned | As row 22. |
| 24 | 27-d · 641 (¶4) | *Sed consequens videtur erroneum propter multa* | Now the consequent seems erroneous for many reasons | 2 | weak | But the consequent seems erroneous for many reasons | No *ergo/igitur/ideo* concludes from it (the next *ergo* is not there; *primo quia* begins the proof of its falsity); it is the adversative "but". Note 14 ("the *sed* brings the minor premiss … 'now'") would change with it. |
| 25 | 27-d · 641 (¶4) | *Ideo dicit sanctus Thomas quod valent merentibus ad beatitudinem accidentalem acquirendam* | Saint Thomas says that they avail those meriting | 4 | weak | Saint Thomas says that [suffrages] avail those meriting | *Valent* has no subject in the English: the antecedent (*suffragia*, the merit of the church, the *Compendium* VII.5) is two sentences back. |
| 26 | 25-b · 567 (¶1) | *ut continue minus quam in statu innocencie serviat Deo suo* | in the [state of innocence]{g:status-innocencie} | 1 | weak | in the state of innocence | The row *status innocencie* says "recurring; untagged" (as row 4). |

## 25-h (589.4–593.40)

No error. Connectives all accounted for: *Sed* ×4 "But" (adversative), *autem* continuative "and"/"but" by sense, *ergo/igitur* "therefore/then", *Verum tamen* "Nevertheless", *Similiter* "Likewise"; the one inferential *sed* (¶5, *Sed infinitum maior … igitur*) is "now" as note 16 says. The Latin gaps (589.37 lacuna) and the emendations *premietur* (591.14) are in notes. Counts: class 1 ×1 (row 19), class 3 ×1 (row 20); weak ×2, error ×0.

## 19-c (385.1–389.38)

No error. All the *sed/autem* places checked; *Ideo*, *igitur*, *ergo*, *unde* accounted for. Counts: class 1 ×4 (rows 1–4), class 2 ×1 (row 5), class 4 ×1 (row 6); weak ×6, error ×0.

## 19-f (397.14–401.39)

Counts: class 1 ×1 (row 8), class 2 ×1 (row 9, error), class 3 ×1 (row 10), class 4 ×1 (row 7); weak ×3, **error ×1** (row 9). *Sed similiter* (397.19, our emendation *simpliciter*) is accepted per W32 and not re-opened.

## 22-d (466.22–470.39)

No error. The Gregory quotations, *Registrum* VII, and the *sompnum* summoner (n. 24) stand; *insons/in sanis* (n. 23) is flagged. Counts: class 1 ×1 (row 13), class 2 ×2 (rows 11, 12); weak ×3, error ×0.

## 25-b (566.15–570.23)

No error. *Per idem* "by the same token", *cum quia … tum eciam* "both … and also", *In se autem … ideo* "now", *igitur* "therefore" all accounted for; Rom. 5:18 and the corrupt places (n. 6) are noted. Counts: class 1 ×6 (rows 14–18, 26); weak ×6, error ×0.

## 27-d (637.23–641.35)

Counts: class 1 ×2 (rows 22, 23), class 2 ×1 (row 24), class 4 ×2 (rows 21 error, 25); weak ×4, **error ×1** (row 21).


## Disposition

Verified and applied 2026-12-24 (Opus, stage 9). Each row read against the Latin and the English in the chunk; edits by exact replacement; `>` Latin untouched. Lint after: the 6 chunks, 0 problems. **26 rows: 22 applied, 3 adjusted, 1 rejected.**

1. 19-c — **applied**: untagged.
2. 19-c — **applied**: untagged.
3. 19-c — **applied**: "civil [propertylessness]{g:exproprietas}".
4. 19-c — **applied**: untagged.
5. 19-c — **applied**: "And it is the same to love Christ". n. 15 changed to match.
6. 19-c — **applied** (note only): n. 15 (now S/C) records that the print has no comma and gives "of earthly parents" as the other construal. The English stands.
7. 19-f — **applied**: "[so say] any number of laws".
8. 19-f — **applied**: untagged.
9. 19-f (error) — **adjusted**: the reviewer's premise is wrong. Gratian, C. 12 q. 1 c. 18 (PL 187, read this session), reads *aut si vellet recedere a proposito*, the same as the print, so no source on disk supports "so that". The English now translates the print: "or, if he wished to depart from the purpose, [that] I would rightly take the clerical state from him". n. 17 (now S/C/T) records this.
10. 19-f — **adjusted**: "it belongs to the notion of a cleric" (the proposal without "very").
11. 22-d — **applied**: "because [they profit] to the total good".
12. 22-d — **applied**: "and the sinner". The later *Quis igitur* concludes the messenger point, not this comparison. n. 22 changed to match.
13. 22-d — **applied**: "[insofar as]{g:in-quantum}".
14. 25-b — **applied**: "the blind [objections]{g:instancia}". n. 1 now says that the objection here is a counter-case (the W50 C note).
15. 25-b — **applied**: "the ministry of the blood".
16. 25-b — **applied**: "innocent [without qualification]{g:simpliciter}". n. 7 changed to match.
17. 25-b — **applied**: "[commits forfeiture]{g:forisfacere}" and "committing forfeiture". n. 12 changed to match.
18. 25-b — **applied**: "without qualification, convertibility".
19. 25-h — **applied**: "[perceptible]{g:sensibilis} signs".
20. 25-h — **applied**: "other moral evils".
21. 27-d (error) — **adjusted**: the plate is n0284 (leaf = 639 − 355; not n0283). At 639.6 it reads *in suo proposito*, which the masculine *qui … procurator* does not allow. The English is now "[superior]", in brackets, and n. 6 (now S/C/G/T) records the reading *preposito* as our emendation.
22. 27-d — **applied**: "[by occasion]{g:occasionaliter}".
23. 27-d — **applied**: "take by occasion".
24. 27-d — **rejected** by coordinator ruling: *Sed consequens videtur erroneum* is the minor premiss of a modus tollens whose conclusion is unstated. "Now" and n. 14 stand.
25. 27-d — **applied**: "that [suffrages] avail".
26. 25-b — **applied**: untagged.
