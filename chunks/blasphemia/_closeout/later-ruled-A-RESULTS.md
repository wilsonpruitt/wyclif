# Later-ruled close-out, list A: results

Source: `later-ruled-A.tsv` (113 candidate rows, 27 chunks, 01-a to 07-b). I checked each candidate against the chunk's `>` Latin, the GLOSSARY row and the English. No `>` line, note number or marker was touched. All 17 touched chunks lint to 0 problems, and the split-tag check (`\]{g:[^}]*}[A-Za-z]`) finds nothing. Nothing is committed.

As in *De civ. dom.* III, most hits come from the stem. *naturaliter* is counted for naturales, *questus* (gain) for questor, *sacramentaliter / sacramenta* for sacramentare, *confusio / confundere* for in confuso, and *prepositi* (superiors) for the royal-officer prepositus.

**Keys.** Where a Blasph. chunk already tags the row (versucia, sciolus, ficcio, vocatus, archidiaconus, officialis, rector, preponderanter, cristicola), that key is used. Twelve rows had never been tagged in any chunk. For those the key is the row's own headword, the form lint and `site/build.py` derive from the GLOSSARY cell: castitas, consentaneus, sanctitas, profunditas, accidentaliter, inprecari, inviscare, commenta, episcopus-animarum, societas, archidiabolus, mamona. Each resolves to its Blasph. row as an exact key. *commenta* is also the first word of the *commenta scripture* row, but site/build.py gives exact keys first.

## English-substance changes (row rendering replaces a conflicting one)

| chunk | Latin | old → new |
|---|---|---|
| 01-b | *ad destruccionem huius versucie anticristi* | "this cunning of Antichrist" → "this [trick]{g:versucia} of Antichrist" |
| 01-c | *si multi sancti et scioli processerunt* | "many saints and learned men" → "many saints and [knowing]{g:sciolus} men" (row: instructed, not the smatterer) |
| 01-e | *cum subditi sunt ei consentanei ex consensu* | "subjects are at one with him by consent" → "subjects are [consenting]{g:consentaneus} to him by consent" (the row names this very passage: "01-e rendered consentanei at one with") |
| 05-b | *hinc ficcione sinceri amoris quo fingunt* | "by the feigning of a sincere love" → "by the [fiction]{g:ficcio} of a sincere love" (*fingunt* stays "feign") |
| 05-b | *exemplatur ex commentis diaboli* | "the devil's figments" → "the devil's [fabrications]{g:commenta}"; note [^9] glosses the phrase, so its "the devil's figments" → "the devil's fabrications" (text only, numbering untouched) |
| 06-a | *in quo fides et affeccio … preponderanter infigitur* | "is fixed with preponderance" → "is fixed [preponderantly]{g:preponderanter}" |
| 06-c | *tangente homine communiter eorum versucias* | "touches their craft in common" → "touches their [tricks]{g:versucia} in common" |
| 07-a | *excluduntur a societate sanctorum* | "excluded from the society of the [saints]" → "excluded from the [fellowship]{g:societas} of the [saints]" (the same paragraph's *societatem* already reads "fellowship") |

## Tag-only changes (rendering already matched; first occurrence tagged)

| chunk | key | old → new |
|---|---|---|
| 01-c | ficcio | "in keeping with this fiction" → "… this [fiction]{g:ficcio}" |
| 01-d | castitas | "only chastity, obedience and [poverty]" → "only [chastity]{g:castitas}, …" |
| 02-a | sanctitas | "hypocritical feigning of holiness" → "… of [holiness]{g:sanctitas}" |
| 02-b | profunditas | "length, breadth and depth" → "… and [depth]{g:profunditas}" (a dimension of quantity, the row's sense) |
| 02-c | accidentaliter | "and accidentally infinitely more perfect" → "and [accidentally]{g:accidentaliter} …" (set against *in natura sua*) |
| 02-e | vocatus | "the so-called [church]" → "the [so-called]{g:vocatus} [church]{g:ecclesia}" (*vocata ecclesia*) |
| 02-e | ficcio | "led astray by lying fiction" → "… lying [fiction]{g:ficcio}" |
| 02-e | sanctitas | "by holiness of life" → "by [holiness]{g:sanctitas} of life" |
| 03-a | sanctitas | "irrelevant to holiness" → "… to [holiness]{g:sanctitas}" |
| 04-a | archidiaconus | "archdeacons" → "[archdeacons]{g:archidiaconus}" (the horseleech's daughters) |
| 04-a | officialis | "officials" → "[officials]{g:officialis}" |
| 04-a | rector | "rectors" → "[rectors]{g:rector}" |
| 04-a | inprecari | "and prayed that there should be none" → "and [prayed]{g:inprecari} …" (*inprecatus fuit non fore*) |
| 04-a | inviscare | "more limed with temporal goods" → "more [limed]{g:inviscare} …" |
| 04-b | inviscare | "by being limed in the devil's net" → "… [limed]{g:inviscare} …" |
| 04-c | inviscare | "many limed [birds] of the devil" → "many [limed]{g:inviscare} [birds] …" |
| 05-b | sanctitas | "the holiness of the cause" → "the [holiness]{g:sanctitas} of the cause" |
| 05-c | episcopus-animarum | "the bishop of souls, Christ" → "the [bishop of souls]{g:episcopus-animarum}, Christ" |
| 06-c | sanctitas | "difference of holiness of life" → "… of [holiness]{g:sanctitas} of life" |
| 07-a | cristicola | "because a worshipper of Christ will not obey" → "because a [worshipper of Christ]{g:cristicola} …" (singular; the plural above is already tagged, see 2 below) |
| 07-a | archidiabolus | "is an arch-devil" → "is an [arch-devil]{g:archidiabolus}" |
| 07-a | mamona | "contend for mammon" → "contend for [mammon]{g:mamona}" |

## Skipped (the ruled word absent, a sense the row excludes, or already conforming)

- **No occurrence of the ruled word (another word on the stem):**
  - a pari: 01-b, 01-c (*parificari*, *pariter*)
  - electores: 01-b, 02-a (*electorum*, the elect)
  - in confuso: 01-b, 01-e, 02-c, 03-a, 03-c, 04-c, 05-c (*confusio*, *confugere*, *confundat*; in 02-c, *confuse sine ordine*)
  - confessor: 01-b (*confessione*)
  - honoracio: 01-b (*honoracior*, Luke 14:8)
  - naturales: 01-c, 02-a, 02-c, 02-d, 04-a, 04-c, 06-a, 07-b (*naturaliter*, *naturalis*)
  - questor: 01-d (*questione*); 02-a, 04-b, 04-c, 05-a, 05-b, 07-a (*questus*, gain)
  - prepositus (royal officer): 01-a, 01-d, 03-a, 03-c (*prepositi*, the church's superiors, the prepositi row); 02-e (*prepositure*)
  - perplexus: 02-a (*perplexitas*, its own row)
  - sacramentare: 02-a, 02-b, 02-c, 02-e, 04-a, 07-b (*sacramentaliter*, *sacramenta*, *sacramentalis*)
  - regularius: 02-b (*regulariter*)
  - multiplicacior: 02-c, 03-c (*multiplicacio*)
  - servicior: 02-d (*servicium*)
  - de bene esse: 02-d (*bene esset ecclesie*)
  - patencia: 02-e (*patencius*, adverb)
  - supererrogacio: 04-a (*opus supererrogacionis*, the supererogacio row)
  - officiare: 05-a (*officia*)
  - curator: 04-a (*curatur*), 05-c (*curat*)
  - graduare: 03-c, 05-a, 05-b (*graduacio*, its own row)
  - strictitas: 04-c (*strictitudinem anguli*, the strictitudo row, the narrowness of an angle)
  - persecutor: 05-b (*persecutus*, the verb)
  - pseudo-episcopi: 05-c (*talis pseudo … episcopatus*)
  - preponderanter: 04-b (*preponderantem affeccionem*, the participle)
  - candens: 07-a (*candelis*)
  - commenta: 07-b (*commendandi*)
  - officiarius: 04-a (only the plural *officiarii*, already tagged `officiarii`)
  - discolus: 02-d, 04-a, 06-a (only the plural *discoli*, already tagged `discoli` "froward"); 06-c (*discolia*)
- **The word is there, in another sense or construction:**
  - fratres (01-a): Christ's brethren (*suis fratribus ministrando*; John 20:17 *fratres suos*), not the friars.
  - vocatus (01-a, 01-b, 02-d): plain "is called / called" (*quod vocatur psalterium*; Luke 14:8 and Matt. 22:14 *vocatus / vocati*; *Petrus vocatus ad militem*), not the ironic participle.
  - consulere (01-c, 02-a): counselling (*ad consulendum*, *consulendi gracia*; *consentaneus … vel consulens*), with no dative "care for".
  - elacio (02-e, 03-c): pride (*tradiciones elacionis humane*, already "human elation"; *contencionis elacio*), not raising to office.
  - maioritas (03-b): *legem maioritatis cesaree*, the maioritas (cesarea) row, not mundana / sophistica.
  - officiare (04-a): *multum in particulari officiant*, "do much harm" (*officere*, the row's own C caution).
  - substernere (04-c): *si tamquam rex substerneret mercandia ecclesie*, "lay low the merchandise of the church". "Prop up" would reverse it.
  - archidiaconus (05-a): *dicit archidiaconus*, the canonist's byname, already "the Archdeacon". See 3 below.
  - confratres (05-c): *episcopi confratris tui*, "the bishop your brother", a fellow bishop, not confreres of an order.
  - ymaginacio (06-a): Augustine's *falsa ymaginacione temporalium* (phantasy), not Wyclif's proposal. It already reads "imagining".
  - carnaliter (06-a): *sustentabatur Jesus Cristus carnaliter*, Christ sustained "in the flesh" in his earthly life, not a mode of eucharistic presence. See 4 below.
- **Already conforming / already tagged by another row:**
  - iudicium infallibile (05-b): already "the infallible judgement". The row says untagged.
  - cristicola and cristicole (05-b), cristicole (07-a): the plurals are already tagged `[worshippers of Christ]{g:christicole}` by the frozen row *Christicole* (2026-09-28). See 2 below.

## Counts

- Applied, English substance: **8** rows (01-b versucia, 01-c sciolus, 01-e consentaneus, 05-b ficcio, 05-b commenta, 06-a preponderanter, 06-c versucia, 07-a societas)
- Applied, tag only: **22** rows
- Skipped: **83** rows
- Total: 113

## For the coordinator

1. **The generator misses rows by key prefix.** `later_ruled.py` treats a chunk as already tagged when `{g:key` occurs in it, so `{g:questor` matches `{g:questores}`. As a result, **04-a's *et questores*** (the horseleech's daughters, beside friar and doorkeeper), which reads "[questors]{g:questores}" under the *Eccl.* questores row ("kept apart from *perdoniste*"), never reached list A. The Blasph. wave-15 questor row reads "pardoner" for exactly this seller of indulgences. I left it alone because the row was not in my list. Should 04-a become "[pardoners]{g:questor}"? The same prefix test can hide other rows too.
2. **The cristicole rows conflict.** GLOSSARY has *Christicole* "worshippers of Christ" (frozen, 2026-09-28), *cristicola* "worshipper of Christ" (Blasph. wave 9) and *cristicole* "Christians" (Blasph. wave 15). The CARD's wave-15 line says "*cristicole* Christ-worshippers". 05-b and 07-a carry the plural as "[worshippers of Christ]{g:christicole}" and were left that way. Please settle which reading the wave-15 row means.
3. **05-a *dicit archidiaconus*** is the canonist (Guido de Baysio) by his byname. It reads "the Archdeacon" and is untagged, like "the Philosopher". If the archidiaconus row should hover there too, the change is a tag only.
4. **06-a *carnaliter*** reads "in the flesh", for Christ's earthly bodily life, and is untagged. The row is ruled for a mode adverb beside *substancialiter / corporaliter*. If "carnally" is meant everywhere, the English becomes "was sustained carnally".
5. **04-a *inprecatus fuit non fore*** was tagged inprecari ("prayed that there should be none"). This is Augustine praying against the endowment, close to an imprecation. The row's "pray for" English was already there in the form "prayed".
