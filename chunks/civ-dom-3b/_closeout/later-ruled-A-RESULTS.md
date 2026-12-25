# Later-ruled close-out, list A: results

Source: `later-ruled-A.tsv` (204 candidate rows, 21 chunks). Each candidate was checked against the chunk's `>` Latin, the GLOSSARY row (third column) and the English. No `>` lines were touched. Every touched chunk lints to 0 problems. Nothing is committed.

The TSV's `latin_hits` counts came from the qualifier words (*exequiarum*, *seculi*, *civilis*, *questione* …) as much as from the lemma, so 96 rows had no occurrence of the ruled word at all.

## English-substance changes (row rendering replaces a conflicting one)

| chunk | Latin | old → new |
|---|---|---|
| 19-d | *tales famulos obstinatos* (391) | "retains such obstinate servants" → "retains such obstinate [household servants]{g:famulus}" (famulus row: kept apart from *servus* "servant"; a temporal lord's household) |
| 21-g | *in ecclesie sue famulis* (Toledo canon) | "either to the servants of his church" → "either to the [household servants]{g:famulus} of his church" |
| 22-g | *non culpam prevaricacionis incurrere* | "not to incur the guilt of [transgression]" → "not to incur the [fault]{g:culpa} of [transgression]" (culpa row: fault; the chunk's later *ob culpam inobediencie* already reads "fault") |

No note discussed the old renderings, and no note in these 21 chunks says "(no row)" for any ruled term, so no note needed changing.

## Tag-only changes (rendering already matched; first occurrence tagged)

| chunk | key | old → new |
|---|---|---|
| 19-b | peccatum-veniale | "of venial sin," → "of [venial sin]{g:peccatum-veniale}," |
| 19-b | vetacio | "the forbidding of the forbidden fruit" → "the [forbidding]{g:vetacio} of …" |
| 19-d | crimen | "sharer in the crime of disobedience" → "… the [crime]{g:crimen} of disobedience" |
| 19-d | culpa | "without their fault" → "without their [fault]{g:culpa}" |
| 19-e | testamentum | "in the old testament are called" → "in the old [testament]{g:testamentum} are called" |
| 20-b | civitas | "let us make a city and a tower" → "… a [city]{g:civitas} and a tower" |
| 20-b | perpetuacio | "the perpetuation of the aforesaid evils" → "the [perpetuation]{g:perpetuacio} of …" |
| 20-c | peccatum-veniale | "with venial or mortal sin" → "with [venial or mortal sin]{g:peccatum-veniale}" |
| 20-d | civitas | "in the city of Jerusalem" → "in the [city]{g:civitas} of Jerusalem" |
| 20-d | cecare | "be blinded by this" → "be [blinded]{g:cecare} by this" |
| 20-e | civitas | "to have built a city" → "to have built a [city]{g:civitas}" |
| 20-e | peccatum-veniale | "excused from venial sin" → "excused from [venial sin]{g:peccatum-veniale}" |
| 21-c | culpa | "for the fault." → "for the [fault]{g:culpa}." |
| 21-e | testamentum | "can make no testament" → "can make no [testament]{g:testamentum}" |
| 21-g | testamentum | "in the old testament David" → "in the old [testament]{g:testamentum} David" |
| 21-h | culpa | "usurps without fault" → "usurps without [fault]{g:culpa}" |
| 21-h | testamentum | "of the old testament, which" → "of the old [testament]{g:testamentum}, which" |
| 22-a | originaliter | "the defect is originally in the root" → "… [originally]{g:originaliter} in the root" |
| 22-a | culpa | "through his own fault" → "through his own [fault]{g:culpa}" |
| 22-b | privacio | "charity or its privation" → "charity or its [privation]{g:privacio}" |
| 22-g | testamentum | "since in the old testament" → "since in the old [testament]{g:testamentum}" |

## Skipped as false positives (the ruled word absent, or a sense the row excludes)

- **No occurrence of the ruled word (96 rows).** The hits were qualifiers or other words that share the stem: *civilis/civiliter* for civis/civitas (19-a, 19-b, 19-d, 19-e, 19-g, 20-c); *questione* for questus (all 15 rows); *exequiarum/seculi/gentilis* for pompa (all 20 rows; 20-d's one *pompatice* "pompously" is an adverb, not the funeral or worldly pomp); *communis/communia* for communitas; *simpliciter* for simplicitas; *privat-* for privacio (19-d, 20-d, 20-e, 21-b, 22-h); *electum/electi/electus* for eleccio (ceca); and likewise temporalitas, sensus litteralis, usus spiritualis, acceptacio, posse loycum, constitucio civilis, utilitas, venialitas, perpetuacio (20-c, 21-a), ethimologia, opera media, volicio, felicitati (21-c), decor, demeritorie, regnacio civilis, peccatum veniale (20-d, 22-b).
- **The word is there, in another sense or construction (84 rows):**
  - cultus: always *cultus divinus / dominicus / Dei*, worship (the cultus Dei row), never the clerics' bearing (19-a, 19-b, 19-e, 20-c, 21-d, 21-f).
  - corona, corona/circulus (19-a): the Magi *regaliter coronati*, a royal crown, not the tonsure.
  - militantes (19-a, 21-a): *ecclesia militans*, already tagged by its own row.
  - tenentes (19-a, 19-d): *tenentur*, "are bound".
  - particula (19-a, 19-d): *particularis*, *particulatim*.
  - titulus gracie (19-a): *ex titulo gracie et elemosine dominorum*, the lords' grace and alms, not the just man's title of grace. Borderline; see below.
  - consilium (19-b): the gospel counsels, not Augustine's resolution.
  - coniector (19-b): *coniecturare*.
  - attendere (19-b, 19-e): plain *attendere* + accusative / indirect question, without *ab* and not glossed *caute considerare*. "attend to" already stands.
  - studium (19-b, 19-g, 21-d, 21-f): study / zeal, not *peccare ex studio*.
  - intellectus (19-b, 20-e): the faculty, and the participle "understood [categorematically]".
  - recreacio (19-b): *recreacio naturalis*, recreation as rest, not re-creation.
  - laboricia (19-b): *laboricia mechanica* in the body text, already tagged `laboricium`; the laboricia row is ruled for the table's word.
  - communitas (19-d, 20-b, 21-a): a community of persons excommunicated (19-d); *in sua communitate*, "in its generality" (21-a); 20-b, see below.
  - crimen-related *criminosos* (19-d): the criminosus row, already its own.
  - ecclesiasticus (19-d, 20-c, 21-c, 21-e, 21-f, 21-g, 21-h): always the adjective (*forum ecclesiasticum*, *dignitas*, *causa*, *persone*, *res*), never the noun "an ecclesiastic".
  - signum (19-e, 20-c, 20-d, 21-b, 21-c, 21-e, 21-f, 21-h, 22-b): *in signum quod*, *signa*, *signanter*, *signacio*, *signatis*; never *pro signo dato*.
  - testacio/testari/testator (19-e, 21-g, 21-h, 22-g): *potestatem / potestate*; 20-e *testatur*, "witnesses", outside the ch. 27 wordplay the row was ruled for.
  - utilitas (Hugh) (19-g, 21-b): the dispensation's utility (Bernard), *utilitatem hominum*: not Hugh's usefulness against power.
  - uti/frui (19-g, 22-a): *utendi* alone, not Augustine's pair.
  - tribuere (20-b): *tribue / tribuere*, giving alms (Luke 6:30, 1 Tim. 6), not the Institutes' definition.
  - abieccio (20-d): *abieccius*, "more abject"; the note already cites the row.
  - usus spiritualis/corporalis (20-d, 21-f, 21-h): plain *usus rerum*, *usum ecclesie*, Bernard's *usus bonus*.
  - iusticia creata/increata (20-d, 21-d): uncreated wisdom, uncreated blessedness.
  - satisfactor (20-d): the adverb *satisfactorie*.
  - complacencia (20-e): *Dei complacenciam*, God's good pleasure, not complacency in sin.
  - inperticio (21-a, 21-e), inpertinens (21-e): *inpertinens*, "irrelevant", which is the very sense the (nobis) row sets aside.
  - voluntarium … consequenter (21-a, 21-f, 21-g): the adverb "consequently".
  - fingibile/fundabile (21-b): *fundabiliter requisita*.
  - prohibicio/dissuasio (21-c, 21-e, 21-g, 21-h): plain *prohibitus*, "forbidden", not Grosseteste's pair.
  - felicitati (21-d): *felicitati / felicitatis*, case forms of felicitas.
  - sompnus (21-f): *sompniant / sompnium*, dreaming (the sompnium row).
  - votum (21-f): *ad votum*, "at will".
  - causa deficiens (21-f): *deficiens pre ignorancia*, failing.
  - contemptus (21-g): *contempserint / contemptores* in the Toledo canon, not Bernard's pair.
  - executores (21-g): executors of a civil cause (the death sentence), not of a testament.
  - dimittere (22-h): *regnum dimittere*, leave the kingdom.

## Counts

- Applied, English substance: **3** (19-d famulus, 21-g famulus, 22-g culpa)
- Applied, tag only: **21**
- Skipped as false positive: **180** (96 with no occurrence of the word, 84 with another sense)
- Total: 204

## For the coordinator

1. **20-b *ex communitate excusatur a peccato proprietatis*** ("excused from the sin of ownership by its being in common?"), said of Cain's race and Nimrod's city. This is common holding of a lordship, close to the communitas (bonorum) sense. It was skipped because the row is ruled for the church's goods, and "by community" would read as a body of persons. If the row should cover it, the English becomes "by its community".
2. **21-g *famulis ecclesie*** (Toledo canon) is now "household servants of his church", and 19-d's temporal lord's *famulos* is now "household servants", both by the famulus row (Bede). Please confirm that the row is meant beyond Bede.
3. **22-a *originaliter in radice*** was tagged originaliter, although the passage is a tree simile and not original sin. The rendering was already "originally".
4. **19-a *ex titulo gracie et elemosine dominorum*** was left split-tagged (`titulus` + `gracia`), since the grace here is the lords' favour, not the just man's title of grace.
5. **Outside list A**, these occurrences of ruled words turned up in chunks of the list but have no row in it, so they were not touched: 19-e *temporalitatem terrestrem* and *regnacionem*; 21-f *questus turpior* (Bernard's own phrase); 21-h Hugh's *utilitatem … potestatem*. They are probably the source chunks of their rulings. Check them against list B or the source waves.
