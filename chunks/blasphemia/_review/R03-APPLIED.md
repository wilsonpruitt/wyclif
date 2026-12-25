# R03 verify-and-apply: *De blasphemia*, chunks 14-a, 12-b, 17-c, 16-a, 08-a, 18-a

Stage 9 close-out, 2026-12-25 (Opus), on the pattern of tome 2's V2 (`chunks/civ-dom-3b/_closeout/later-ruled-V2-RESULTS.md`). For each row of `REVIEW-R03.md` I read the `>` Latin and the English myself and checked the GLOSSARY row. The connective rulings in the Coordinator sections of `_connectives/RESULTS-16, -17, -21, -22` stand and were not re-opened. One plate was read (n0306, 263.21 *sufferunt*). No `>` line, note number or marker was touched. No new note was added: where a row asked for a note, the clause went into the chunk's existing note. `lint.py` on the six chunks: 0 problems. Split-tag check (`grep -o '\]{g:[^}]*}[A-Za-z]'`): no hits. Nothing committed.

**Tally:** 20 rows: **14 applied, 5 adjusted, 1 rejected.** Later-ruled V2: 10 rows, giving **6 tags, 0 English changes, 1 already tagged, 3 false positives.**

## Review rows

| # | chunk | decision | what was done / reason |
|---|---|---|---|
| 1 | 14-a ¶2 | **rejected** | "For a man, then, to put himself … is greater folly": this "For" belongs to the English for-to-infinitive subject ("For X to do Y is folly"). It is not a connective and does not stand for *enim*. *Igitur* is rendered by "then", which the card allows. The reviewer misparsed the English. Unchanged. |
| 2 | 14-a ¶4 | applied | "rests in [temporal goods]{g:temporalia}" (first occurrence; row "temporal goods"). |
| 3 | 14-a ¶6 | applied | "sin [mortally]{g:peccatum-mortale}" (first occurrence; key as in other chunks). |
| 4 | 14-a ¶6 | adjusted | "in the common sense of the word" → "in its commonness". This renders *sua* and drops the unbracketed "of the word". No new note: the C clause was appended to n. 16 (*In sua comunitate*, 207.18: the word *frater* as common to good and bad, not the *comunitas* "community" of 203.5). |
| 5 | 12-b ¶1 | applied | "(as withdrawing …)" → "(withdrawing the occasion of lewdness)". |
| 6 | 12-b ¶1 | applied | "to a greater adulterer like himself" → "to a greater adulterer in like manner". The adverb now goes with *dat*. n. 3 gets the clause: *Consimiliter*, the adverb, with *dat*, not *mecho*; C's *consimili* would agree with *mecho*. |
| 7 | 12-b ¶2 | applied | "altogether" → "[without qualification]{g:simpliciter}". The row forbids "wholly" and its kin. |
| 8 | 12-b ¶3 | adjusted | The bracket was not really a supply: *primo incoluit* governs both *celum* and *terram*. The English now gives the verb once for both: "nor did he first dwell in heaven itself, but on the earth, in which the sheep had strayed". So no "our supply" note is needed, and the doubled "first" is gone. |
| 9 | 12-b ¶6 | applied | "than unfelt vengeance" → "than the unfelt [avenging]{g:vindicacio}". The wave-14 row was ruled on this very line. n. 19 now reads "God's avenging … (the noun of *vindicare*, its row)". |
| 10 | 17-c ¶1 | adjusted | On the plate (n0306, 263.21) the print reads *sufferunt*, and the foot has no entry. The present tense now stands, as printed: "For they are not able, without the sin of omission, purely to serve …". The clause went into n. 1: *sufferunt* taken as the present of *sufferre*, "bear, be able to", said of the apostles; "did not suffice" would need *sufficiebant*. |
| 11 | 17-c ¶1 | applied | "serves the world [venially]{g:peccatum-veniale}". |
| 12 | 17-c ¶2 | applied | "servants" → "[servers]{g:servitor}". The *servitor* row is kept apart from *servus*. |
| 13 | 17-c ¶5 | adjusted | "and the clergy above all" → "and the clergy wholly". *Omnino* does not rank the three parts. I used "wholly" rather than "altogether", because "the clergy altogether" reads as "the whole clergy". |
| 14 | 17-c ¶5 | adjusted | The print *racione est quod* construes as *racione quod*, "by reason that", so C was not adopted. The English now reads "And it is because, as regards both the contrary [parties], they prefer their temporal goods to salvation and mutual peace". This puts the cause the right way round (their preferring is why they exhort little) and gives *prediligunt* "prefer". n. 18 was rewritten in place: the print taken as *racione quod*; compare *Cuius racio videtur, quia* (267.26); C's *racio est* gives the same sense; *De ambobus contrariis* goes with the parties' salvation and peace. |
| 15 | 16-a ¶7 | applied | "[damage]{g:dampnificare} them" → "[damage]{g:dampnificare} [the people]". The referent of *ipsos* is now bracketed, so it can no longer be read as the friars. |
| 16 | 08-a ¶4 | applied | "entering the [church]{g:ecclesia}" (first occurrence in the chunk). |
| 17 | 08-a ¶9 | applied | "from [mortal]{g:peccatum-mortale} [sin]". |
| 18 | 08-a ¶6 | applied | "an all too blasphemous" → "an [exceedingly]{g:nimis} blasphemous". Tagged here: the chunk's earlier *nimis est* (113.24, "more than enough") is the excess sense, which the row exempts. |
| 19 | 18-a ¶5 | applied | "too slack" → "[exceedingly]{g:nimis} slack". This is the only *nimis* in the chunk, so it is tagged. |
| 20 | 18-a ¶6 | applied | "[convict]{g:convincere}" → "[prove conclusively]{g:convincere}". The object is a wrong, not a person; this matches 08-a ¶5. The reviewer's "[conclusively]" in brackets was not followed, because the word is the row's own rendering, not a supply. |

## Later-ruled candidates (`_closeout/later-ruled-V2.tsv`, 10 rows)

| chunk | row (wave) | result |
|---|---|---|
| 08-a | confessio specialis (10) | **already tagged**: "[general or special]{g:confessio-generalis}" (113.22), as the row directs |
| 08-a | coaccio / cogere (11) | tag: "who would [compel]{g:cogere} him" (115.16); English agrees |
| 08-a | displicencia (11) | tag: "now for [displeasure]{g:displicencia} of mind at sin" (111.21); English agrees |
| 08-a | officiarius (12) | tag: "the other [officers]{g:officiarii}" (111.5). The plural *officiariis*, so tagged with the plural row's key, which other chunks use; English agrees |
| 08-a | propositi (12) | **false positive**: *propositi / proposito / propositum* are "purpose" (111.23, 113.33, 114.3), not provosts |
| 08-a | confessor (15) | **false positive**: no *confessor* in the Latin. The hits are *confessio* and *confessus* (both tagged under their own rows) |
| 12-b | rector (15) | tag: "how [rectors]{g:rector} and their presbyters" (177.32); English agrees |
| 12-b | prepositus, royal officer (15) | **false positive**: the hit is *anticristi prepositos*, the church's superiors, already tagged `prepositi` |
| 12-b | curator (21) | tag: "the [title]{g:titulus} of [curator]{g:curator}" (178.9, *curatoris titulo*); English agrees. The other hits are *curatus* (tagged) |
| 14-a | graduare (18) | tag: "to [take degrees]{g:graduare} in the faculties" (205.36, passive *graduari*). This agrees with the row's "confer degrees" and with card wave 18's "take a degree"; n. 12 already glosses it |

**Not on the list, seen in passing (outside the R03 rows, left alone):** 17-c is the wave that ruled *curator* (wave 21), but its *curatoris officium* and *curator domorum* (263.38, 264.3) are untagged; n. 3 already explains the rendering. The core rows that R03 left to the coordinator's sweep (*dominium*, *lex dei* in 14-a and 17-c) are also untouched.
