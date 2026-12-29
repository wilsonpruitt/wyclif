# *Polemical Works* II: volume log (agent tokens; coordinator not counted). Cap 11.5M: stop and ask before it.

| Step | Tokens (k) | Running total |
|---|---|---|
| Transcription, whole volume (231 pp.), 25 Sonnet (≈13.4k a page) | 3,095 | 3,095 |
| Citationibus frivolis 01–05, translation | 275 | 3,370 |
| Six short pieces (XIII, XIV, XVI, XVII, XXII, XXVI), translation | 295 | 3,665 |
| Religione privata II, translation | 298 | 3,963 |
| Perfectione statuum 01–03, translation | 250 | 4,213 |
| Contrarietate dominorum 01–08, translation | 322 | 4,535 |
| Christo 11–15, translation | 276 | 4,811 |
| Citationibus frivolis 06–09, translation | 226 | 5,037 |
| Solutione Satanae and Daemonio meridiano, translation | 303 | 5,340 |
| Christo 01–05, translation | 322 | 5,662 |
| Cruciata 05–07, translation | 247 | 5,909 |
| Cruciata 01–04, translation | 293 | 6,202 |
| Christo 06–10, translation | 276 | 6,478 |
| Cruciata 08–10, translation | 315 | 6,793 |
| Perf. stat. 04–06, translation | 350 | 7,143 |
| Connectives, eleven tracts (Sonnet) | 172 | 7,315 |
| Rel. priv. I 01–04, translation | 286 | 7,601 |
| Connectives, Cruciata and Perf. stat. (Sonnet) | 159 | 7,760 |
| Ledger check, Cruciata | 281 | 8,041 |
| Ledger check, Perf. stat. | 350 | 8,391 |
| Ledger check, Christo | 282 | 8,673 |
| Ledger check, tracts XII, XIII, XV, XVI, XVII, XX | 123 | 8,796 |
| Rel. priv. I 05–08, translation | 284 | 9,080 |
| Ledger check, tracts XXI, XXII, XXV, XXVI | 121 | 9,201 |
| Ledger check, Rel. priv. I | 158 | 9,359 |

- Order: XIX (*De religione privata* I, authorship doubted) last; its headnote says so.
- Witnesses: six scans; the column width must be measured on leaves 30–330 only (`witness.py polemical-2 --measure 30-330`), or the two-column index halves it.
- Shared files: brief `BT-VOLUME.md` here; cards written from the scratchpad, now in each `chunks/<slug>/CARD.md`; `scripts/w3/mergebrief.py` merges short tracts.

## Print oddities reported by the readers (owed in Transcription notes, or to be checked)
- **cruciata:** 616 *dampnabiles operacio*; 617 foot headed CAP. VII for VIII; 618 note letter after *eisdem.* looks like b, taken as c; 620 *suppore*, blotted first c of *ecclesie*; 628 *pugnar.*; 629 stray note letter m after *dixit* (removed; its note is on 630); 632 colophon *Exciplit taciacru etc.*
- **cruciata, more:** 594 note i has no letter in the text (keyed to *ablatum* by inference); 600 foot *Scipt.*; 603 *domini Iesum Cristum*, foot "3" for 31; 605 fig. 4 twice; 609 fig. 8 twice; 613 note a has no letter in the text; 614 fig. 87 for 37.
- **christo-et-adversario:** 655 foot "82" for 28; 656 fig. 6 twice; 659 fig. 16 twice, *principum*; 662 foot *editati AB*, unclosed bracket at 20; note 33 runs from 662 on to 663.
  667 foot *aposotli*, fig. 21 stands before *Prius*; 668 foot *ep.* for cp.; 669 *aprte*; 670 foot *in A mar.*
  678 fig. 33 printed for 32 (33 again on 679); 679 *taquam*; 680 foot *byt he*; 682 foot *ADCD*.
  683 foot "61" for 51; 685 fig. 35 twice (36 omitted); 686 foot letter e for c; 690 fig. 2 where note a belongs; 691 fig. 3 twice; 692 foot "2" for 42.
- **religione-privata-1:** 498 foot *von β²*, *but in in brackets*; 505 two notes g at the foot (the first, on *Eudoxium*, has no letter in the text); 508 *non sit* and 509.8 *satisfaccione* in damaged type.
  511 *constitum*; 516 foot "52" for 25, note c without a letter in the text; 518 fig. 55 twice, foot *it is de ninth book*.

## Second witness for *De religione privata* II, and the volume's own corrections

- The whole of XX stands in *Sermones* III, no. 29 (Loserth, pp. 230–239). Where Buddensieg's text halts and the sermon gives sense, the English follows the sermon with a T note; the Latin stays Buddensieg's. Found by the ledger checker, corrected by the coordinator 2026-12-29. Lesson: before a tract is translated, search the *Sermones* and *Opera minora* for its opening words.
- The volume has a *Corrigenda* leaf (n11) and an English slip (n12). All entries that touch the text were compared with our chapters: the two transposed lines at p. 561 and every misprint had already been translated rightly; the notes now cite the leaf.
