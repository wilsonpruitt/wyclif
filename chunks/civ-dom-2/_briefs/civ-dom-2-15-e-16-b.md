# Translation brief: civ-dom-2 15-e–16-b

You translate these 3 chunk(s) of Wyclif's *Tractatus de civili dominio, liber secundus* in a single pass. Everything you need is in this file:
the working card, the glossary rows these chunks use, and for each chunk its scaffold and the editor's
apparatus for its pages. Work so as to use few tool calls:

1. Read this brief once (it is the only file you need to read, unless the card names one for your chunk).
2. For each chunk, write the COMPLETE chunk file ONCE with the Write tool to its path (given in the chunk's
   header below): the scaffold with `status: translated`, the title, the English after every Latin block,
   headings and side-notes as the card says, Notes, and Transcription notes, in the card's
   layout. Never alter the Latin. Do not make a series of small edits.
3. Use the apparatus given here for variants (the card's rule: a variant that gives the sense is translated
   with a T note citing the siglum; otherwise translate the print and flag it). Open a plate image only if a
   word cannot be construed at all from the print plus the apparatus; otherwise flag it as a Latin doubt.
4. Scripture: quote the Douay-Rheims as you know it. At the END, check every reference you quoted in ONE
   command: `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/bible.py "Ref 1" "Ref 2" ...` and fix any wording
   that differs, in the same chunk file (this is the one allowed round of edits).
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-15-e.md chunks/civ-dom-2/wyc-civ-dom-2-16-a.md chunks/civ-dom-2/wyc-civ-dom-2-16-b.md` once and fix what it reports.
6. Final message: per chunk, the ledger rows (table: id | chunk / note | claim | status | how / next step),
   glossary proposals, Latin doubts, and a one-line note of anything the coordinator must decide.

Standing rules (from the *De ecclesia* briefs, 2026-10-02):
- Do NOT search the Patrologia or other sources; a separate checker verifies them afterwards. Give the
  editor's reference, the modern form in the English, and "to be checked" with a fresh LEDGER id per item
  (never reuse an id).
- Notes open with their bold class codes, `**S/C.**`, never bare letters mid-note. No process words in
  the notes ("the report", "the coordinator", "brief").
- OCR scars (stray English or margin letters, line numbers read as words, glued or broken words,
  numerals read as letters) stay out of the chunk: translate the print's word and list each scar in your
  final message only (page.line, token, likely print reading). The coordinator fixes the Latin.
- Flag every place the established Latin may have LOST a word (it does not construe, especially at a page
  head or foot) or DOUBLED one: page.line and the suspicion. Translate the print as it stands; supply a
  missing word only in brackets with a T note. The editor's print governs; list any departure.


## The working card

# TRANSLATOR CARD — one *De civili dominio* II chunk

This card replaces reading CONVENTIONS, the pilot and Thakkar in full: it is their working core.
Adapted from the reviewed *De civ. dom.* III card (2026-12-29). Read it, then the glossary rows and your scaffolds
(your brief carries all three). Consult CONVENTIONS.md only when the card sends
you there. Work in `~/wyclif`. Wyclif is approached with **daggers drawn**: the most recent English
versions were "worse than useless" because of four error classes (below). Your English must survive
a hostile reader with the Latin open.

## Work lean (cost is per tool call: each call re-sends your whole context)

1. One call reading what you need (the brief, or CARD + GLOSSARY + scaffold).
2. **One** `bible.py` call with every scripture reference you need (it takes many refs).
3. Plates **only** for a Latin doubt the print plus apparatus cannot settle.
4. Write each finished chunk in **one** Write of the whole file (Latin blocks copied unchanged).
5. Lint once; fix; done. Draft in your head, not in the file.

## The volume

*Tractatus de civili dominio, liber secundus*, ed. Johann Loserth (Wyclif Society, 1900; English side-notes by R. L. Poole
and F. D. Matthew). Plates: archive.org `latinworks05wycl` (**leaf = page + 7**: p. 1 = n0008; leaf images in
`text/civ-dom-2/raw/leaves/`). Book II of *De civili dominio* = the **fourth** book of Wyclif's *Summa theologie*: the
manuscript's table of chapters is headed *Incipiunt capitula libri 4ti*. Book I (`chunks/civ-dom-1/`, ledger prefix `L`, site
`/civ-dom-1/`) and the whole of Book III (`chunks/civ-dom-3a/`, `chunks/civ-dom-3b/`, prefix `B`) are translated on this
site. No complete English translation of Book II is known (extracts only).

**Scope: chapters I–XVIII, pp. 1–275, then the manuscript's own table of chapters (pp. 275–283, chunk ids `reg-*`),
translated like the body.** Only `01-a` carries a `## Headnote`; every other chunk opens with its title line only.
Ledger ids are **`M<chunk>-<n>`** (`M01a-1`, `Mrega-1`).

- **The treatise.** Book II defends the conclusion of Book I, chapter 37: churchmen can so offend that temporal lords may
  lawfully and with merit take their temporal goods from them. *Capitulo tricesimo septimo* (1.2) is that chapter
  (`chunks/civ-dom-1/wyc-civ-dom-1-37-*.md`: read its opening before 01-a, and keep its wording of the conclusion). A
  Benedictine of Oxford had attacked it with twelve arguments (2.7), and Wyclif answers them in turn (chs. I–IV), then argues
  from civil, canon and English law (V), from the chronicles (VI), on heresy and correction (VII–IX), on consecrated goods
  (X), on the correction of a pope (XI–XII), on clerics at law (XIII–XVI), and on war and whether clerics may fight
  (XVII–XVIII). This outline is the coordinator's, from the manuscript's table of chapters: check it against the Latin.
  A **reply** in the first person, often in the second- or third-person address of a disputation (*frater meus*, *ut asserit*).

**One manuscript: Vienna, Court (now National) Library cod. 1341**, the same codex as Book I; Book II begins at fol. 153
(Loserth, Introduction, in *De civ. dom.* IV pp. xviii–xix). Loserth worked from Herzberg-Fränkel's transcript. He thought it
probably copied from the copy the Bohemian students Faulfiš and Kněhnice made in England about 1407. It has many mistakes
(miscopied words, omitted words and sentences), and marginal contents notes that are not by Wyclif; the foot gives many of
them (`In marg.: Equus scabiosus.`): ⛔ they are not text and not variants; never note them unless one settles a doubt.

**The editor's text** is Loserth's emended text. **The page foot** (in your brief as "apparatus", by page) is keyed by
**line number**, two tiers: (1) `Cod.: discupulos.` = the manuscript reads so where Loserth prints a correction;
`Cod.: prior deest.` = the MS lacks a word Loserth supplies; `Hic locus corruptus est` = he despaired; (2) his source notes (`13. Cf. De Civili Dominio I, p. 267.`; `24. Joh. XII, 6.`): use those for the LEDGER (`editor`).

**Variants: list, don't note.** A *Cod.* reading that is a mere slip of the copyist goes in the Transcription notes'
variant list only; a **T** note only where Loserth's correction or supply changes the sense (a supplied word, a
corrupt place). Target ≤ 1 note per 70 Latin words.

**The printed line numbers count the chapter heading** (p. 1: heading = line 1, *temporales possent* = 5). A variant keyed to
line N may sit on the line next to it: find it by its words.

**Side-notes: not reproduced.** The margin is Poole and Matthew's short English abstract (*The doctrine is unheard of.*): not translated or shown; the headnote says so once. ⛔ Never cite it as the text; it may be cited as
the editor's construal ("the editor's margin").

**Transcription notes, margin matter:** never copy raw margin OCR. ONE clean line: "**Margin matter not
reproduced:** the editor's English abstract; the folio sigla (153ᵃ, 153ᵇ …) and section letters (A)."
⚠ **Canon-law citations name the chapter by its incipit**: after a title or *capitulo*, two or three words that look
like a clause are usually the canon's opening words: italicise them as a title and say so in the note.
⚠ **Wyclif's own cross-references count the books of the *Summa*:** *De mand. div.* = 1, *De statu innoc.* = 2,
*De civ. dom.* I = 3, II = 4, III = 5 (LEDGER E19a-1, E02f-2). So *duobus ultimis capitulis tercii huius* (1.5, 1.17)
= the last two chapters of the third book, *De civ. dom.* I capp. XLIII–XLIV, as Loserth's foot says (p. 399 = Poole's
page). Book I is translated in `chunks/civ-dom-1/` (chapter N = `wyc-civ-dom-1-NN-x.md`, Poole's pages in the front
matter): cite our chunk in the S note. Check any other *capitulo N* of his own before glossing it.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against two scans' OCR and Fordham's transcription; residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/civ-dom-2/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/civ-dom-2/raw/leaves/nLEAF.jpg`,
  LEAF = page + 7 padded to four digits: p. 1 = `n0008.jpg`). **The editor's printed text governs** (as for the
  Loserth and Poole volumes; the manuscripts-outrank-the-print rule is Harris's volumes only): translate it
  unless it will not construe; then the manuscript reading (`Cod.: …`) at the foot that gives the sense → translate it + **T**
  note; a compelling emendation → translate it + **T** note "(our emendation)"; a needed word → `[supply]` +
  **T** note "our supply" (standing rule, 2026-10-02); neither → translate the print and flag it. Never smooth
  nonsense into sense. Report every such case. ⚠ Where Loserth's correction or supply (foot `Cod.: …`) changes the English
  against the MS, say so in a **T** note; a place he marks corrupt (`Hic locus corruptus`, a printed lacuna `. . . .`)
  is translated as printed with a **T** note, never filled silently.
- **English layout:** `[N]` at the same word as `[p. N]` in the Latin (the chunk's first `[p. N]` is
  implicit). Supplied words in `[brackets]`, sparingly, ⛔ never in italics. **Quotations** (a quotation running on across ¶s or into the next chunk opens each ¶ with a double quote and closes only at its end; quotations inside it take single quotes) in quotation
  marks. Your brief carries the editors' **italic runs** per page where the scan's OCR gives them (rough;
  ⚠ page numbers drift: a run not in your page's Latin belongs to a neighbouring page): they are
  the editor's judgement of where a quotation runs, not the manuscript's: follow them by default, depart
  where the source shows otherwise (say so in a note). Reviews do not check quotation bounds against the
  italics. Italicised scripture inside indirect speech is quoted too; where quoting would garble the
  sentence, leave it unquoted and give the reference in an **S** note.
- **Ordinals:** a degree-sign ordinal can print or OCR like a two-digit number (*30 et 10* = 3° and 1°).
  Read both forms the same way, and check the plate when a citation looks impossible.
- **Formulae of the disputation** (ruled 2026-10-01; fixed renderings, tagged only where GLOSSARY has a
  row): *instatur* "it is objected" · *obicitur* "it is objected" · *arguitur* "it is argued" (with
  *per*: GLOSSARY) · *dicitur* "it is said" (in an answer: "the answer is") · *respondetur* "the reply is"
  · *conclusio* "conclusion" · *antecedens / consequens* "antecedent / consequent" · *consequencia*
  "inference", ⛔ never "consequence" · *patet* "it is clear" · *supponitur* "it is supposed" ·
  *probatur* "proof:" or "it is proved" · *confirmatur* "this is confirmed" · *solvit / dissolvit* (an objection) "resolves", both (never "answers", which belongs to *respondetur / dicitur*).
- **A source note says only what the Latin says about the source** (who narrates, which book, which work)
  and leaves the rest to the ledger: never supply a story the Latin rules out (*narratum a beato Gregorio*:
  Gregory narrates).
- **Citation formulae:** *ubi supra* "in the place cited above" (⛔ never a claim about where a passage
  stands), *ut supra* "as above", *infra* "below". *Utrobique* "on both sides / in both places".

## The four error classes (Thakkar) — check every sentence

1. **Terms:** GLOSSARY.md governs, one term one rendering. Tag the **first occurrence in the chunk** of
   every §A–C term: `[accident]{g:accidens}`; a multi-word key is lower case with hyphens, `{g:corpus-christi}`, `{g:a-simili}` (lint rejects spaces); never nest brackets inside a tag (`[form [sounds] with]{g:k}` breaks the site): tag the bare word. The key must exist in GLOSSARY.md. ⛔ A `(LEDGER …)` reference goes only in a note, never in the English running text. A term that looks
   technical but has no row: render it sensibly, untagged, and propose it in your report.
   **CONTEXTUAL** rows hold two senses English splits: choose by context and write a **C** note at the
   first occurrence in the chunk and wherever it leans to the other sense (the dikaiosune rule,
   CONVENTIONS §6).
   Rows that already exist and bear on this volume (**the volume's own vocabulary**): *dominium*
   **lordship** (never "dominion") · *dominus / dominari* lord / exercise lordship (*lord it* where
   pejorative: note it) · *dominium civile / naturale / evangelicum* civil / natural / evangelical lordship ·
   *civilitas* civil standing · *ius* right / law (⚠ two senses: the note picks one wherever it matters) ·
   *ius poli / ius fori* · *lex Dei / lex Christi / lex evangelica* · *lex gracie* · *gracia gratificans*
   grace that makes pleasing · *caritas* charity (⛔ never "love") · *temporalia* temporal goods · *temporales
   domini* temporal lords (apart from *mundani domini* worldly lords) · *clerus / clericus*; *clerus cesareus*
   · *elemosina* alms and its family (*elemosinarius, elemosinans, elemosinatus*, *elemosina perpetua*) ·
   *decime* tithes, *decimacio, decimantes* · *ius patronatus* · *ecclesia* church (lower-case, tagged at its
   first occurrence in every chunk) · *sentencia* teaching · *concludere* infer · *maneries* kind ·
   *principaliter* · *sancti*.
   **Ruled at the *De civ. dom.* first-chunk review (2026-11-24), standing here:** *iusticia / iniusticia* **justice / injustice** (⛔ never
   "righteousness": the virtue, the state of grace and the title are one thing in this book) · *iustus /
   iniustus* just / unjust, the just man / the unjust man (⛔ not "righteous") · *iuste / iniuste* justly / unjustly (not "rightly") · *occupare / occupacio* occupy /
   occupation (neutral: the adverb says whether justly) · *quoad* with respect to · *ut sic* as such · *ius ad rem
   / in re* right to / in a thing · *ratificacio* ratification (not *confirmacio*) · *bona fortune / nature /
   gracie* goods of fortune / of nature / of grace · *opus extrinsecum* outward work · *intelligere per* mean by ·
   *movere* (an argument) urge, raise · *bonum de genere* good in its kind (*bona de genere* merged into it).
   (earlier volumes) Wave 1 (2026-11-24): *dare / dacio* give / giving · *donare / donacio* bestow / bestowal (*gratuita dacio*;
   the pair is kept apart: *mundo dat, ecclesie donat*) · *prestare / prestarius* lend / borrower (in the
   giving argument; of an abstract object, grant / provide by sense) · *gratus* pleasing (to God), the pair of
   *ingratus* · *tyrannisare* tyrannize · *dotarius* the endowed holder · *pollitici* politic men.
   (never merged) · *possidere / possessio* possess / possession · *pena dampni / sensus* the penalty of loss / of
   sense · *mundani* worldly men · *pedum posicio* the placing of feet (seisin).
   *simulacrum* idol · *prescius* foreknowing (not *prescitus*) · *vendicacio* claim · *conquestus* conquest.
   (earlier volumes) Wave 4: *fama* reputation (*infamis* disreputable, *famatus* reputed) · *diffamare* defame / spread
   abroad, by sense · *condonacio* joint bestowal (not pardon, here) · *esse existere* existing-being ·
   *terminative* terminatively · *burdacio* jesting · *ususfructus* usufruct · *scandalizari* be scandalized.
   (earlier volumes) Wave 6: *servus* servant (not *servitus* / *servicium*) · *minister / ministrare / ministerium* minister /
   minister (to) / ministry · *ballivus* bailiff · *regimentum / regimen* governance / rule · *regulus* kinglet ·
   *virga / baculus* rod / staff · *dives in Deum / in mundum* rich toward God / toward the world.
   (earlier volumes) Wave 7 (the community of goods, chs. 13 ff.): *communicacio / communicare* sharing / share (not
   "communicate") · *proprietas* ownership · *communia* common [things] · *procuracio* stewardship · *amicicia*
   friendship · *benivolencia* benevolence · *usibile* usable thing · *rapina / furtum / latrocinium* robbery /
   theft / brigandage · *servitor / ministrator* server / one who ministers · full list in GLOSSARY.
   ⚑ Stage 9: *communicare / communicacio* CONTEXTUAL — of goods → share; of church communion (excommunication,
   chs. 38–43) → communicate (with) / communion.
   (not injury) · *condicio (caritatis)* condition · *caritas obiectiva / subiectiva* · *sompnus / sompnium* sleep /
   dream · *accidia* sloth · *intelleccio* understanding (not *intellectus*) · full list in GLOSSARY.
   *communicans / incommunicans* sharing / not sharing · *proprietarius* (noun) proprietor · *civiliter / ewangelice*
   civilly / evangelically · *lex caritatis* the law of charity · *ius divinum / canonicum / civile / humanum* ·
   *appreciari* value (not appreciate) · full list in GLOSSARY.
   (Earlier volumes' wave rulings are all in GLOSSARY; the rows your chunks use are in your brief.)
   Wave 0 (standing for this book): *usurarius* may be this MS's form of *usuarius* (user), never usurer unless the sense is usury · canon incipits italicised as titles · chapter-number slips are carried by notes, never by brackets in the English.
   Wave 1: prepostere = back to front · artare = constrain (≠ cogere compel, cohercere coerce) · subtraccio temporalium = withdrawal (≠ ablacio taking-away, spoliacio despoiling) · diripere = strip away · corrigere = correct (≠ corripere reprove) · decime/quindene granted to the king = tenths, fifteenths (not tithes) · manus mortua = the dead hand · zelator = one especially zealous for · mercenarius = hireling · *frater meus* / *socius* = my brother / my fellow (the Benedictine opponent) · chapter numbers cited without a book (ch. 7, 37, 39, 41) are often Book I's: check the editor's foot · an evident one-letter corruption that leaves nonsense may be emended in the English (T note, print given).
   Wave 2: ierarcha = hierarch · stipendia (soldiers', Luke 3:14) = pay, of the clergy = wages · fidelitas to a king = fealty · concutere (clergy) = do grave violence to · exponere (temporalia, vasa) = lay out (≠ expound) · bona minima / maxima = the least / the greatest goods · dominium capitale = chief lordship · obliqua intencio = crooked intention · arbitrium suum = decision · approprietarie = by appropriation, exproprietarie = without property · abdicator = renouncer · *lex nature* = the law of nature (untagged).
   Wave 3: Roman law: curialis = curial, curia = curia (town council), fiscus = treasury, libertus = freedman, patronus = patron · cassare dotacionem = quash · potestas revocativa = power of revoking · English law: breve = writ, in dominico = in demesne, accio = action, estoverium = estover, districcio = distress, arreragium = arrears, dampna = damages, tenementum = tenement, consideracio curie = award · lesa maiestas = lese-majesty · threefold reproof of love, fear, rigour (print *annorum* 43.24 = *amorum*) · the opponent left 'his cloister in Ireland' (33.8).
   Wave 4: rectificare ecclesiam = set right · erarium regis = treasury · apostolicus (pope's title) = pope · regulares = regulars · vicarii chori = vicars · translacio bonorum = transferring · remissio (observance) = laxity · crapula = surfeit · firmarium = infirmary · gula (organ) = gullet · inbrigacio = embroiling · carta caritatis = charter of charity · Higden's book.chapter numerals are often corrupt: keep the print, give Loserth's volume and page in the note.
   Wave 5: racio formalis = formal account · signa (equivoca) = terms · tenuacio, perforacio, spissare (shield of faith) = thinning, piercing-through, thicken · ius omagii = the right of homage · peccatum primarium = primary sin · vindicare agros = claim · reductivus = which leads back · prima veritas = the first truth · institucio Cesaris / Christi = the institution of Caesar / of Christ · Wyclif's long quotations (Bernard, Higden, Gratian) are often damaged in this MS: where the source is in the local PL (grep -l a distinctive phrase in ~/patrologia/sources/pl/tei/*.xml), compare it before calling a place obscure; mend the English from the source with a T note.
   Wave 6: correpcio fraterna = fraternal correction, bare correpcio = reproof (side by side) · modus corripiendi hortative / coactive = by way of exhortation / coactively · accomodatorie = by way of loan · omagiarius = liegeman · contemptus regis = contempt · convenire (at law) = sue, inpetere = implead · castigamen, castigacio = chastisement · ianitor, lector, exorcista, acolitus = doorkeeper, reader, exorcist, acolyte · superstes = now living · purgacio = purgation · degradacio sensibilis = perceptible degradation · iudex secularis = secular judge.
   Wave 7: animalis homo (secular judge) = sensual man · prodere / prodicio (a prelate's sin) = betray, against accusare accuse · devolvi ad iudices = devolve upon · emulacio (Bernard) = jealousy · oleum peccatorum = the oil of sinners · arguere sacerdotes = rebuke · iudices seculi = judges of the age · politici sensus = politic minds · communio sanctorum = the communion of saints · before supplying a lost *non*, try the clause where one word mends it.
   Wave 8: ministeria / vasa (ecclesiastica) = vessels · iniciatus = hallowed · fabrica ecclesie = fabric (building fund) · sartatecta = the upkeep of roofs · insolubilitas scripture = indissolubility (play with dissolvere, undo) · connexio civilis dominii = attachment · perturbativum, turbativus = what disturbs, disturbing · incestus spiritualis = spiritual incest · dandus = one may posit · imitatorie / signative = by imitation / by way of sign.
   Wave 9: deprehendere / deprehensio (canon Si papa) = find / being found out, reprehendere beside it = blame · peccabilitas / correptibilitas = peccability / openness to reproof · patricius = patrician · authonomatice = by antonomasia · defecare fontem = cleanse · gradus heretici = degrees · modificare = modify · protestor = I declare solemnly · 121.31 the MS's *non* is restored: Loserth's deletions of a *non* and his 'corrections' of the MS are to be tested against the argument before they are followed.
   Wave 10: posse discussed as a word stays in Latin with 'to be able' · commoditas posse = convenience · ius commissivum = a right that is committed · opus erogacionis = a work of bounty · forum rei = the court of the defendant · scrinium pectoris = the shrine of his breast · species specialissime = the most special species · verbum abbreviatum = short phrase · iudex deses = idle · modificare negativas = modify · verenda (Noah) = the parts to be revered.
   Wave 11: faccio (peccatoris) = doing, with modus faciendi · incompleta condicio = incomplete condition · ethica = hectic fever · addicit for adicit = adds · sollicitudo laudabilis / tollerabilis / vituperabilis = praiseworthy / tolerable / censurable solicitude · cortex verborum = the bark of the words · bona media = middle goods · pars rea = the party accused · quietus a placito = at rest from the plea · politica = polity · institucio primaria / cesarea = first / caesarean institution · declinare = turn aside from. A print that makes poor sense, with a one-word repair that restores the argument, is mended in the English, the print in the note.
   Wave 12: semper / pro semper = always / for always · deobligare = release from the obligation, obligacior = more bound · interpellacio (for interpol-) = interruption · remissio gracie = remission (slackening) · sabbatismus = sabbath-rest · deessencia = want · excidere = fall away · effectualis retribucio = effectual requital · exemplans conformitas = exemplary conformity · quinarius metricus = the metrical five · mediocres = men of the middling sort.
   Wave 13: iusticie complecio = the fulfilment of justice (complementum = the full measure) · persequens / persecutus at law = the one who pursues / the one pursued · pars activa / adversa = the acting / adverse party · fucus sophisticus = sophistical dye · lex quirina = Quirine law · iudicium speculativum / practicum / seculare / spirituale / mixtim = speculative / practical / secular / spiritual / mixed judgement · retribucio (accidentalis) = (accidental) requital · intrinseci / extrinseci = insiders / outsiders · vacare = the pursuit of leisure (Gregory) · condescendere = condescend · forum litigiosum = litigious court.
   Wave 14: iudex evangelicus = evangelical judge · status divinus = the divine state · renunciacio (triplex) = (threefold) renunciation · alternare = alternate · extrema conclusio = final conclusion · iudicium consilii / secundum = the judgement of counsel / the second judgement · deoneracio = being unburdened · connotare = connote · cassacio laboris = cessation · lex intrinseca = a law of their own within · lex particularis = particular law · ministracio communicativa = sharing ministering · personalis coaccio = personal compulsion · glutinare = cement · tortores = torturers.
   Wave 15: quaternarius legatorum = the four envoys · articuli statue = the joints of the statue · dominancia civilis = a civil lording · racio communitatis / proprietatis = the account of community / of ownership · calix salutaris = chalice of salvation · bonum generis = the good of birth · extensivum / intensissimum = extensive / most intense · persona gravior = a weightier person · numerus circularis = circular number · sanguis intercutaneus = the blood beneath the skin · inferior / superior pars racionis = the lower / higher part of reason · suspendere se in = hang upon.
   ⛔ From the review of wave 1: *quin* after *dicere, docere, credere* = *quod non*, "that … not" (after *non dubium* plain "that"); never emend it first · before any emendation of ours, say what the print would mean and why that fails; if the next clause supports the print, translate the print and put the conjecture in the note · *non debet/debent* = "ought not, must not", never "need not" (that is *non oportet*, *non tenetur*) · indicative *si* + pluperfect subjunctive (*si ignorat …, consuluisset*) = "should have", a reproach · genitive plurals *mundanorum, temporalium, secularium*: test neuter before masculine ("solicitude for worldly things") · a bracketed pronoun needs one clear antecedent.
   Expected and without rows yet (render sensibly, untagged, propose): *possidere / possessio*, *proprietas*
   (ownership), *usus / usufructus*, *communicacio bonorum*, *tyrannus*, *servitus*, *excommunicacio*,
   *dotacio*. The argument turns on **who holds what *iuste simpliciter* and who *civiliter* or
   *naturaliter***: one word each, never merged.
2. **Connectives carry the argument.** ⛔ Never omit one, never turn one into filler.

   | Latin | English | Never |
   |---|---|---|
   | enim, nam | for | "now", "indeed" |
   | ergo, igitur, ideo | therefore, so, then | "now", "and", "indeed" |
   | sed / autem, marking the **minor premiss or next step** | now | (omitted) |
   | sed / autem, adversative | but | (omitted) |
   | autem, continuative | and | (omitted), and **not "now"** |
   | cum (concessive / causal) | although / since | "whenever" |
   | tamen | yet, nevertheless | "therefore" |
   | item | again, also | "now" |
   | vero (continuative) | and; but (adversative) | "now", "truly" |
   | verumtamen | nevertheless | "but truly" |
   | unde | hence, so | "whence" (archaic), "where" |
   | per idem | by the same token | "in the same way" |
   | ymmo | indeed, rather (correcting upward) | (omitted) |
   | patet; constat | it is clear; it is evident | |

   "Now" is reserved for the minor premiss, or the step that brings a new premiss to bear. An *autem*
   that only extends the same step is "and". ⚠ The commonest error in *De ecclesia* (close-out, ~50 of
   69 connective fixes): a *sed* that brings the minor premiss of a syllogism closed by *ergo / ideo /
   igitur* rendered "but". Before writing "but" for a *sed*, look ahead for the *ergo*: if one follows,
   it is "now". In this book the syllogisms are often packed into one sentence (*Peccator solum illo modo quo
   est possidet, sed qualitercunque est iniuste est, ergo …*, 2.21): the rule applies inside a sentence as much
   as across sentences (the first-chunk review's one connective error was exactly this).
3. **Ordinary words with a medieval sense:** GLOSSARY §D; look up any word whose classical and
   Wyclifite senses may differ, and propose additions.
4. **Syntax:** construe before rendering (main verb, subject, what every relative and genitive hangs
   on). Keep quantifier order where it is meaning. Keep Wyclif's long periods where English tolerates
   them. **A doubtful construal is never chosen silently:** translate the likelier reading and write a
   **C** note giving the alternative.
   ⚠ **The qualifiers are the matter here.** *Iniustus non habet dominium simpliciter*: the adverb that
   says in what way a man has (*simpliciter, iuste, civiliter, naturaliter, ewangelice, ficte, de facto*)
   is the thesis, and the opponents' answer is usually that it holds in one way and not another. Keep
   each adverb in its place, one rendering each, never dropped as filler; keep *habere* "have" and
   *occupare* "occupy" apart (*habere* claims the thing; *occupare* is holding in fact, just or unjust as its adverb says: *iustam occupacionem civilem*, p. 7). ⛔ Never resolve "has lordship" into "owns"
   or "rules": *dominium* covers both, and the book is about that breadth.
   **Propositions in indirect speech** whose sense is under discussion: render as the quoted proposition
   ("who say 'a man in sin is a lord civilly'"), not "who say that …", which asserts it.

## Scripture

**Wyclif's internal chapter numbers (coordinator, 2026-12-06, from the W18–W19 ledger checks):** from ch. XIII on, *capitulo II / secundo huius* repeatedly means ch. **XI** of this book (an X lost: 219 → 11-b p. 180; 228.26 → 11-c 183.15–28; 264.16 → ch. XI). The same holds for Book I (242.3 → *De civ. dom.* I ch. 11, p. 75). Before sending a reader to ch. 2, test ch. 11; say in the note which you chose and why. **Book numbers count the *Summa* (W26 check):** *De mand. div.* is book 1, so *III libro* (*huius*) = *De civ. dom.* I, *IV huius* = Book II, *V libro huius* = this book (321.10 → I ch. 5, p. 34). The same loss of an X runs through his FitzRalph *De pauperie* VI numerals (RESULTS-F).

`python3 scripts/w3/bible.py "I Cor 10:16"` (Vulgate + Douay–Rheims; psalms in Vulgate numbering) or
`python3 scripts/w3/bible.py --find "panis quem frangimus"`. Where Wyclif's Latin agrees with the
Clementine Vulgate, use the **Douay–Rheims wording**. Where he departs, translate *his* Latin and write
an **S** note giving the Vulgate. Modern references in the English (1 Cor. 10:16), **modern book names too** (coordinator, 2026-12-06, after a W6 query): 1–2 Sam. and 1–2 Kgs for the Vulgate's 1–4 Kings (Reg.), 1–2 Chr. for 1–2 Par., Ezra / Neh. for 1–2 Esdras; an S note may give the Vulgate name ("1 Sam. 8:11, Vulgate 1 Kings"). Psalms keep the Vulgate numbering (bible.py). The chapter numbers
are Wyclif's (often roman, with a degree sign: *Matth. xvii°*); give the modern chapter and verse, and check with bible.py where Wyclif's chapter looks wrong.

## Notes

- `[^n]` from 1, the marker placed in the same edit as its note, each opening with a type letter **with a
  full stop** (`**C.**`; the site strips only that form): **T** text · **C** construal · **G** glossary
  (passage-specific only; otherwise a tag) · **S** source · **R** reception/context (a reader's marginal note the editor records; never a corrector's reading, which is **T**). A note that does two
  jobs takes the combined code (`**S/T.**`, `**C/S.**`; lint accepts it). The first occurrence of a CONTEXTUAL
  row in each chunk (*sentencia*, *inconveniens*) always gets its **C** note.
- **Density: about one note per 70–100 Latin words**, fewer where the text is plain. Short, factual,
  says what the Latin does and stops. No modern theology, no evaluation, ⛔ no judgement on whether
  Wyclif's doctrine of religion or his judgement of the religious orders is right.
- **Every identification** other than scripture checked with bible.py gets a ledger row in your report
  with a status: `editor` (a source the editors name), `to-verify` (from memory: every
  patristic, scholastic or canon-law identification you did not read in this session), `verified` (you
  read the source text this session: say where; local PL at `~/patrologia/sources/pl/tei/`). ⛔ Never
  pass memory off as verified. Id `M<chunk>-<n>` (`M01a-1`; ⚠ `M` for Book II, since `B` is Book III, `A` is *De apostasia*, `D` the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*, `L` *De civ. dom.* I, `O` *De off. reg.*), cited
  in the note: "(LEDGER M01a-1)". Give canon law in modern form (C. 23 q. 7 c. 1) and say the form is ours.
  Expect above all: Scripture (Matt. 5 and 18, Luke 3 and 14, 1 Cor. 6, Ezek. 46, Dan. 2); Gratian and the Decretals (loci by
  incipit), the Roman law and English statutes; Bernard, Gregory, Ambrose *De officiis*, Augustine; chronicles
  (*Cronica Cystrensis* = Higden's *Polychronicon*); Grosseteste ("Lincolniensis"); FitzRalph ("Armachanus"); Aristotle; and
  Wyclif's own works, first of all Book I. Each is `to-verify` until read. ⭐ The LEDGER already holds rows citing Book II
  (grep `civ. dom.* II` there): reuse them.

## Model of register

`pilots/wyc-ecclesia-01a.md` (De ecclesia pp. 1–5) is a reviewed model of register and note style: read
it for that only (it predates some GLOSSARY rulings; **GLOSSARY governs**). The reviewed model for THIS work is
`chunks/civ-dom-3a/wyc-civ-dom-3a-01-a.md`. **The first chunk, `01-a`**, carries a `## Headnote` (≤ 300 words): what Book II
is and where it stands (between `/civ-dom-1/` and `/civ-dom-3a/`, both on this site); the occasion as the Latin gives it (the
conclusion of Book I ch. 37, the Benedictine's twelve arguments); the move: how the book *builds* its case, from the Latin
and the table of chapters; Loserth 1900, the single Vienna MS, his emended text, the side-notes not reproduced. Each
unverified claim marked `[verify]`. ⛔ Not the card's summary.

## Transcription notes

The variant list is either complete against the page-foot apparatus or headed "selected"; none that affects the
English may be left out. A run the front matter says "stood by rule" is identified here (page.line and the printed words), never "not identified": the coordinator lists them in your brief's header or you find it by the Latin. Plate readings and fixes to the Latin (stray stops that were ink flecks) are recorded
there.

## Side-notes

None: the editor's English margin is not reproduced (see The volume).

## Finish

1. `status: translated` in the front matter (nothing else changes there).
2. `.venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?
- **King and lords:** any passage where Wyclif speaks of the king's or temporal lords' power over the clergy, of England's
  practice, or of his own standing with them: page.line and one line of what he says (coordinator's list; not a note).

## Glossary (the 1726 rows these chunks use; the full file is GLOSSARY.md)

# GLOSSARY — FROZEN 2026-09-28 (Wilson's pilot review)

*One Latin term, one English rendering, every time, across the whole corpus. A reader must be able
to recognise the same word coming back, because Wyclif's arguments turn on it. A rendering changes
only by a dated decision in CONVENTIONS' decision log, never silently in a chunk. Entries may be
*added* by recorded decision as new terms appear. **Tag keys:** a chunk tags a term as
`[English]{g:latin-form}` (CONVENTIONS §11), and the key must match a Latin form in one of the rows
below. These rows are also the source of the site's hover glossary. Where a term has two senses,
the entry says so and each chunk's note picks one. A term marked **CONTEXTUAL** holds together
senses English splits: its English is chosen by context, under the dikaiosune rule (CONVENTIONS §6).*

**Sources of the decisions.** "Pilot" = settled in `pilots/` this session. "T. p. N" = Mark
Thakkar, "Duces caecorum," *Vivarium* 58 (2020), page N (`reference/`), which documents the
errors of the two most recent translations. His corrections are adopted here unless an entry says
otherwise.

**Orthography.** Headwords are given in the Society editions' medieval spelling (*eciam*,
*racio*, *quiditas*, *ymmo*), because that is what the translator will meet on the page.

---

## A. The church

| Latin | English | Note |
|---|---|---|
| ecclesia | church | Lower-case in English except in a proper title. |
| ecclesia militans / triumphans / dormiens | the church militant / triumphant / sleeping | *Dormiens* = the souls in purgatory. Not "dormant". |
| predestinatus, -i | the predestinate (sg. "a predestinate [person]") | Never "the elect", which is *electi* and gets "the elect". |
| prescitus, -i | **the foreknown** | ⭐ Wyclif's technical term for those God foreknows will be damned. It is **not** "the reprobate" (*reprobi* → "the reprobate"). Explain it in a note at its first occurrence in **each work**. The English word misleads on its own and Penn explains it only once (T. p. 361 n. 12). Pilot. |
| presciencia | foreknowledge | |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| corpus Christi misticum | the mystical body of Christ | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| universitas fidelium | the whole body of the faithful | |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | |
| adolescentula | young maiden | Song 1:2, 6:7 (DR "young maidens"). Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. |
| regalia | regality | The king's royal right. *Civ. dom.* I chs. 27–28: kingship as a polity (against the judges); same word (2026-11-24, wave 14). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| exempcio | exemption | |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| cultores accidencium / signorum | worshippers of accidents / of signs | Wyclif's name for the defenders of the accident without a subject. |
| cognacio (Christi cum membris) | kinship | With those who do the Father's will (Matt 12:50; 314.21–22). |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| tegumentum | covering | The sacrament as the body's sign or covering. |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| baptiste signorum | baptizers of the signs | Not "Baptists". |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| dies artificialis | the artificial day | Sunrise to sunset, against the natural day. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| sanctificacio | sanctification | |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
| regnum | kingdom | Every sense: the political state as well as the kingdom of God and scripture's kingdoms. Not "realm". Wilson, |
| dominacio | exercise of lordship | Kept apart from *dominium*. |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| consuetudo | custom | |
| magnates | magnates | Ruled 2026-09-28. |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| vicarius deitatis / vicarius humanitatis Christi | vicar of the Godhead / vicar of Christ's humanity | King and priest respectively (*Dial.* 2.14–16; *Off. reg.* 13, 137). Pilot. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. (2 sites). |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). (3 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| prescripcio | prescription | The legal title by long use. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| commercium; commercari | trade; to trade | |
| conducentes | those who hire them | Ruled 2026-09-28. |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). |
| claustrales | cloisterers | |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| locus a maiori | the topic from the greater | The dialectical topic; for *a simili* see "the topic from likeness" (2026-09-28 row). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). |
| contribules | countrymen | Lev. 25:17 (DR). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| donatorius | donee | The recipient of a *donacio*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| vendicacio | claim | |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. |
| scandalizari | be scandalized | The passive; the active row stands. |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regulus | kinglet | |
| dives in Deum / dives in mundum | rich toward God / rich toward the world | Luke 12:21. |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. |
| nomina transcendencia | transcendent names | |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| esse essenciale | essential being | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| ex equo | on equal terms | Wyclif defines the qualifier at 127.31 ff.; one rendering needed. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| ius divinum creatum | created divine law | against the law eternal in God. |
| lex caritatis | the law of charity | recurring; no row yet. |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| signanter | pointedly | as earlier chunks; no row. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). |
| medium inductivum | a middle term that leads on | |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| locus a simili | the topic from likeness | Wyclif's jibe *a simiali similitudine*: "from apish likeness". (6 sites). |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| triduum (*in triduo*) | the three days | Death to resurrection, body in the tomb (Lombard, *Sent.* III d. 22). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| materia prima | prime matter | |
| minoracio | lowering | |
| humiliacio | humbling | |
| immediate | without intermediary | The scholastic sense, ⛔ not "at once". |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| universitas creaturarum | the totality of creatures | |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. |
| intransitive | intransitively | |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| carneus / carnalis | fleshy / carnal | |
| moderniores loquentes | the more modern speakers | |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| peiorare / peioracio | make worse / worsening | |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). |
| Donum | the Gift | The Holy Spirit. |
| passionatus | subject to passion | |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| passibilis | passible | |
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| universitas creata | the created totality | Beside *universitas creaturarum*. |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| exclusiva | the exclusive [proposition] | |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| reputacio | estimation | |
| habitacio | habitation | |
| conversio (of a proposition) | conversion | |
| humanitacio | humanation | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| materia proxima / remota | proximate / remote matter | |
| personari | be made a person | |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| racio substancialis | substantial account | As *racio individui* "account". |
| doctores signorum | the doctors of signs | The logicians who reason from terms, not things. |
| suppositalis | of a supposit | |
| beatificabilitas | beatifiability | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| substancia | substance | Beside *substancia prima / secunda*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| organisare | form (sounds) with the organs | Of speech. |
| locus a maiori | the topic from the greater | The dialectical topic. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| essencialiter | essentially | A mode adverb, one word. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| qualitas prima | first quality | Hot, cold, wet, dry. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| locus a completa similitudine | the topic from complete likeness | Beside *locus a maiori*. |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| predicatum infinitum / finitum | infinite / finite predicate | |
| qualitas secunda | second quality | Beside *qualitas prima*. |
| immediatus; immediacio | immediate; immediacy | With nothing between; the adjective and noun of *immediate* "without intermediary". |
| infinicies | infinitely many times | |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| vicissitudo | alternation | Of discrete angelic time. |
| argumentum temptativum | tentative argument | Aristotle's *peirastic* argument. |
| quando (the category) | the when | Beside *ubi* "where". |
| quandalitas | whenness | The abstract of *quando*. |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| conducere / conductus | hire / one hired | the hired keeper against the civil lord deputed by God. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| locus ab insufficienti similitudine | the topic from insufficient likeness | the negative of the ruled topic from sufficient likeness. |
| locus ab obliqua similitudine | the topic from oblique likeness | same series. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| mundo dives | rich to the world | the dative pair of the ruled dives in mundum. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. |
| animacio | animation | the giving of animal life in generation. |
| licium | thread | the weaver's thread of the loom figure; kept apart from filum (thread, 182.10) only by context. |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| policia iudicialis / regalis | the judicial polity / the regal polity | the two polities of chs. 26–28, rule by judges against rule by kings; adjective kept literal so the pair reads as one. |
| regalia (as a polity) | regality, with a C note: kingship as a form of rule | the ruled row is the king's royal right (De eccl.); here the kingly polity set against the aristocratica, so a sense line may be wanted. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| reatus (ultimati supplicii) | liability (to the last punishment) | follows the ruled reatus pene, liability to punishment. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. |
| connexio (amoris) | attachment | the bond of the affections, not the ruled logical conditional. |
| stipendia | wages | the pay given to princes, as Luke 3:14. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| expectancia | expectancy | the papal grant of a title to a benefice before it falls vacant; C note at first use. |
| divisio immediata | immediate division | a division without a middle; beside the ruled immediatus. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| addicere / addicio (addictio) | consign / consigning (to servitude) | Poole's adicio for cod. addicio; the assigning of a man to servitude, not addition. |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| filii populi | sons of the people | children born out of wedlock in English law. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| heredes quoad corpus | heirs as to the body | the fee-tail formula, set by Wyclif against inhabiles quoad Deum. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. |
| obliquare (a iusticia) | swerve (from justice) | the work done in mortal sin; no row. |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. |
| locus ab insufficiente similitudine | the topic from insufficient likeness | the negative of the ruled locus a sufficienti similitudine; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| ex certa sciencia | of certain knowledge | papal formula; no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| collacio (Scripturarum) | comparison | the comparing of texts; neither sense of the CONTEXTUAL row (conferral / collection). |
| postilacio (explanativa) | postilling | the act of the postillantes row; set against addicio. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| locus ab auctoritate | the topic from authority | beside the other locus rows; locus alone (441.24, 441.25) the topic. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| quadrimembris | fourfold | after the quintimembris row (fivefold). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| testium deposicio | the deposition of witnesses | ch. 4's first claimed ground of lordship. |
| divitas | riches | the noun of dives in Deum / in mundum (riches toward God / toward the world). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| completivus | completive | the law of Christ completive of all laws. |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| honor vicarius | vicarial honour | after potestas vicaria. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| conneccio (of offices) | conjunction | the joining of clerical and lay office in one man; the rows connexio attachment and conditional do not fit. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| baiulus | agent | the Secretum's officer who bears the king's person and decree (baiularent decretum, 54.27); ballivus is bailiff and minister minister. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| signare (logical) | designate | naming the subject of an argument. |
| claustraliter | in the cloister | adverb of claustrales. |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. |
| manerium | manor | kept apart from maneries kind. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| animus (of a sentence) | intention | the third of ex causa, ex ordine, ex animo; kept apart from mind and will. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| infamia | ill fame | the noun beside the fama row (infamis disreputable); kept apart from diffamacio ill repute. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| facultas (theologica, philosophica) | faculty (of theology, of philosophy) | the university faculty; the third law's term. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| vacacio / vacare (with dative of a study) | spell [of study] / give [time] to | the two-months argument. |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. |
| difformari | be out of form with | a friar differing in observance from his confreres. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| circumpalpitare | flutter about | of seduced seculars. |
| facula | kindling (little torch) | the fuel temporal goods give the flame of greed. |
| carnifex | butcher | the warrior who kills without authority. |
| stipendiarius | hired soldier | the paid soldier who cannot know whether his general is in grace. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| sinistra bona | the left-hand goods | riches (Prov. 3:16). |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| recompensacio | recompense | the condition of a good dispensation in Hugh. |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| binarius | pair | the friars going two by two. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| oracio dominica | the Lord's prayer | fixed phrase. |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside the a simili row (locus a simili). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| evidencie arundinee | reed-like evidences | the devil's three frail proofs. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| binarius | pair | Wyclif's mendax binarius on the doubled signa of Ps. 73:4. |
| locus (physical); locatum | place; located thing | Aristotle's place, kept apart from the topic rows (locus a simili etc.). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| percuntacio | question | Arnulf's five questions. |
| conpalpitare | grope | of Guitmund's uncertain teaching. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. |
| construccio intransitiva | intransitive construction | beside the intransitive row and predicacio ydemptica. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| locus a testimonio | the topic from testimony | beside the locus a sufficienti similitudine row and argumentum topicum. |
| generacio signorum | the generation of signs | the sect of the signs (16-a: generacio signa querencium, the generation of those who seek signs). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. |
| mundo divites (plural) | those rich to the world | plural of the ruled mundo dives. |
| desidia | slackness | kept apart from accidia sloth. |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| connexio virtutum | the connection of the virtues | the scholastic doctrine; neither connexio row (logical conditional; attachment of the affections) fits. |
| oculus proprietarius | the proprietary eye | set against the single eye; by the proprietarius row. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| mundo pauper | poor to the world | the pair of the mundo-dives row. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| volicio (Dei) | volition | kept apart from voluntas will. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| claustralis (singular noun) | cloisterer | beside the claustrales row. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| conducticius (domus) | hired | beside presbiteri conducticii hired presbyters. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| reliccio (omnium) | leaving | the apostles' leaving of all things, kept apart from dimissio and renunciacio. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| dignacio tua | your Worthiness | Jerome's form of address. |
| testificacio (gracie) | testimony | the three signs of grace. |
| parum potens | little able | the sense of pauper admitting degrees. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| paupertas habitualis | habitual poverty | the five degrees. |
| ius utendi (civile) | right of using | kept apart from dominium civile. |
| conduccio | hire | beside prestacio lending (prestare row). |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| directivare | direct | so the MS (editor's foot); rare verb; no row. |
| paupertas vie | the poverty of the way | poverty in the state of wayfaring, against perfect poverty in patria; via/patria rows. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| difformitas (sculpture) | uncomeliness | the plain cut that serves compunction. |
| binarius (infamis) | the number two | numerical sense, with infamis by its row (disreputable). |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| difformior (sacerdos layco) | more difform | under the difformis row; here of the priest unlike the layman, a C note if it recurs. |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. |
| insuffocari | be choked | by the world. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| coronati | the crowned | the tonsured, who wear the clerical crown. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| conductorius | hirer | the tenant who hires a house, owner of its use without civil lordship; beside the conducere / conducticius rows; no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| locare / conducere (pair) | let / hire | the letting and hiring pair; conducere has its row. |
| fide iubere | stand surety | no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| lex politica | the politic law | adjective of the politici row; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| demonstracio potissima | the most perfect demonstration | the schools' strictest demonstration (of a geometrical conclusion); G note; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| erarium (commune) | the common treasury | the disciples' purse; no row. |
| locus a minori | the topic from the lesser | beside the a maiori vel pari row; no row. |
| recompensa | recompense | tagged under the recompensacio row. |
| septenarium | the set of seven | the seven things left in Mark 10:29, beside the octonarius row (set of eight). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| muliebre consorcium | the company of women | the clergy's celibacy. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| donatum | the thing bestowed | the participle of donare; kept apart from donarium gift. |
| donator | bestower | the giver, from donare bestow; beside donatorius donee and dotator endower. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. |
| fama (rumour) | report | fama sinistra in Gregory VII; the row's reputation does not fit a rumour; CONTEXTUAL sense wanted. |
| facultates (ecclesie) | resources | the church's means; the facultas rows are the university faculty. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| recepcio (celestis, evangelica, civilis) | receiving | the pair of dacio. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| placitum | plea, pleading | the noun beside the placitare row. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside locus a minori. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| merces | hire | the wage owed for merit, kept apart from premium (reward). |
| status medius clericalis | the middle clerical state | between innocence and blessedness. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| pro modo | for the present | modo, now; not by measure. |
| abnuere / abnuicio | disown / disowning | renouncing temporal goods held; kept apart from abrenunciare renounce. |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| pars actrix | the plaintiff party | the party suing in the founder's case. |
| merces (merx) | wares | goods for sale; kept apart from the merces row (hire). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. |
| dispensarius | the one dispensed | the person a dispensation releases. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| victularius | victualler | one who deals in food; no row. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| proprietas ministrandi et gubernandi | ownership of ministering and governing | tagged under proprietas; cf. proprietas usus / ministerii. |
| substancia operis viciosi | the substance of a vicious work | the act God approves apart from the sin. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| moles | bulk | lordship not great by bulk nor intensively. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| regaliter | royally | adverb beside the regalia row; the argument claims more than civiliter. |
| civilis gentilitas | civil paganism | the gentilitas row applied; C note: the civil order the gentiles introduced. |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| reatus (consimilis) | liability | the reatus pene row extended to the bare noun (a like liability). |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| pressure (in seculo) | distresses | John 16:33 Douay distress. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| claudicantes | limping | half worldly, half clerics (cf. 1 Kgs 18:21). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| subdominus | under-lord | the pair of capitalis dominus chief lord; beside the subdominans row. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| ius gencium | the law of nations | the canonists' middle law; gencium kept as one word with the Gentiles of Luke 22:25 (21-b n. 6). |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| socius (cuius est socius) | fellow | the socii row is Wyclif's colleagues in the schools. |
| bestialitas | bestiality | the counterpart of heroic virtue in Eth. VII.1; untagged. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| corona (clericalis) | crown | the tonsure; one word through the sign passage. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| vita socialis | the social life | set against the solitary life; no row. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). |
| obliquacio | swerving | deviation of the will from God's rule. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| filius predestinacionis | son of predestination | beside filius adopcionis. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| volitiva potencia | volitive power | the will as power. |
| conneccio (Gregory, of the wicked) | union | the conneccio row (of offices, conjunction) does not fit. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| decor (vindicte, universi) | beauty | the fittingness of just vengeance to the order of things; one word for both phrases. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| donatorie | by way of bestowal | debitor donatorie; the donare family. |
| gratificare (ad denarium) | favour (make pleasing) | the householder does not favour the idlers with the penny; C note. |
| delictum | offence | Douay's word at Rom. 5:18. |
| privacio | privation | scholastic term; carencia stays lack. |
| insuffragabilis | beyond aid | the devil's sin with no tempter; keeps the suffragari family. |
| pena essencialis | essential penalty | beside beatitudo essencialis. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| pes superbie | the foot of pride | Ps. 35:12 Douay, carried into Wyclif's prose. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| contraria immediata | immediate contraries | logic; just and unjust, virtue and vice. |
| locus ab insufficienti similitudine | the topic from insufficient likeness | the negative of the locus a sufficienti similitudine row. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| filius regni / filius dyaboli / filii gehenne / filii amicicie | son of the kingdom / son of the devil / sons of Gehenna / sons of friendship | recurring set beside filius predestinacionis. |
| gracia baptismalis | baptismal grace | set against the grace of predestination. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| pompa (exequiarum, seculi, gentilis) | pomp | the pompa row (boasting) does not fit a funeral's pomp; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| legata / legare | legacies / bequeath | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| mansio (anime) | dwelling | the soul's threefold dwelling; no row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| premium essenciale | essential reward | pair of the premium accidentale row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| mercenarius | hireling | Douay's word (John 10:12). |
| manus mortua | the dead hand | mortmain; the note gives the legal word. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| stipendia (soldiers', Luke 3:14) | pay (Douay), carried into the comment | the row has wages, kept at 21.17 of the clergy. |
| stipendiarius (of the emperors' soldiers) | in the pay of | the row's hired soldier would double soldiers. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| obliqua intencio | crooked intention | against oculus simplex a single eye. |
| arbitrium (suum) | decision | not liberum arbitrium free choice. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| donatarius | donee | beside the ruled donatorius, same English. |
| libertus | freedman | Roman law, then of every creature before God. |
| in dominico | in demesne | held in one's own hands. |
| districcio | distress | goods seizable to compel payment; G note. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| erarium (regis) | treasury | beside the ruled erarium (commune) and fiscus treasury. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| vicarii (chori) | vicars | paid deputies of the canons. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| crapula | surfeit | no row. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| inductivus (in heresim) | leading into | beside seductivus, leading astray into. |
| falsitas ex parte rei | falsity on the side of the thing | against the disposition in the man. |
| signa (equivoca) | terms | neither signum sign nor signa stages. |
| conpaccio (seminea) | compactness | faith without gaps. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| prima veritas | the first truth | of Christ. |
| turbativus | disturbing | paired with infectivus. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| avaricia proditoria | traitorous avarice | with the proditor row. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| inficere (conclusionem) | impugn | play with infert; under the inficiari row, not infect. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| regnicole (sui) | inhabitants of his kingdom | the regnicole row, singular kingdom. |
| politici sensus | politic minds | sensus as mind, not sense or meaning. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| arguere (sacerdotes) | rebuke | Douay at Prov. 9:8; the arguere row has argue against. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| absit hec, nisi | far be these things, unless | C note. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| signative (sanctus) | by way of sign | with subjectively and by way of effect; the row's significatively is of predication. |
| alienata (hec temporalia, before Silvester) | alienated | kept apart from, not taken from; C note. |
| connexio (civilis dominii ad clericum) | attachment | neither the logical conditional nor the affections. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| incestus spiritualis | spiritual incest | sin with one bound by spiritual kinship or vow. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| ius commissivum | a right that is committed | by God's commission. |
| conventualis (ecclesia) | conventual church | of a religious house. |
| species specialissime | the most special species | logicians' term, of faults. |
| remissius (peccare) | less intensely | of the degree of a sin, not the remisse row. |
| privacio activa / passiva | active / passive privation | God's depriving and the sinner's being deprived. |
| ethica (hectica) | hectic fever | the wasting fever, figure of avarice; G note. |
| dyabolica passio | devilish affliction | figure of lechery; passio as affliction. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| addicit (for adicit) | adds | spelling, as 145.35; not the addicere row (consign). |
| sollicitudo laudabilis / tollerabilis / vituperabilis | praiseworthy / tolerable / censurable solicitude | censurable kept apart from culpabilis blameworthy. |
| declinare (forum; a rectitudine) | turn aside from | one word for the play. |
| bona media | middle goods | goods of nature, between the greatest and the least goods. |
| pars rea | the party accused | the defendant. |
| politica (legis Christi) | polity | the constitution of the commonwealth. |
| institucio primaria / cesarea | first / caesarean institution | by the institucio Cesaris row. |
| interpellacio, interpellatus (for interpol-) | interruption, interrupted | spelling of the interpolatus row, of breaks in an act. |
| remissio (gracie) | remission (slackening) | the remitti / intendi family, not forgiveness; C note. |
| obligacior | more bound | comparative of obligatus. |
| lex cesarea (neutral) | caesarean law | the approved law of Caesar; the row calls the term pejorative, C note. |
| clericus cesareus | caesarean cleric | as the prelatus / sacerdos cesarius row; glossed as a half-cleric. |
| iusticie complecio | the fulfilment of justice | kept apart from iusticie complementum, the full measure of justice. |
| persequens, persecutus (at law) | the one who pursues, the one pursued | with the persecucio (lawsuit) row. |
| pars activa / pars adversa | the acting party / the adverse party | the two sides of a suit. |
| affeccio proprietarii | the affection of a proprietor | beside affeccio proprietaria. |
| iudicium speculativum / practicum | speculative / practical judgement | the chapter's division. |
| iudicium seculare / spirituale / mixtim | secular / spiritual / mixed judgement | division of practical judgement. |
| iudicium privatum / publicum | private / public judgement | the keys, and fraternal correction. |
| virtualis (theriac) | powerful | our emendation of ritualis; the virtualiter row does not fit a remedy. |
| contemptibilis (1 Cor. 6:4) | contemptible; most despised inside the verse | the comment turns on the bare word. |
| intrinseci / extrinseci | insiders / outsiders | members of the church and those without. |
| vacare, vacandi studia | the pursuit of leisure | Gregory; being free for God. |
| condescendere, condescensio | condescend, condescension | Gregory; without the modern scorn. |
| status divinus | the divine state | the apostolic state of the church, against dotacio. |
| renunciacio bonorum (triplex) | threefold renunciation | frame of the paragraph; under the renuncciacio row. |
| primus / secundus / summus gradus renunciandi | first, second, highest degree of renouncing | not the gradus of office. |
| alternare (in ministerio) | alternate | Paul's turning from work to work. |
| iudicium consilii / secundum iudicium | the judgement of counsel / the second judgement | counsel and commandment as two sentences of one judge. |
| lex intrinseca | a law of their own within | with intrinseci insiders. |
| lex particularis | particular law | against leges communes, common laws. |
| ministracio communicativa | sharing ministering | with dominium communicativum. |
| affectus privatus | private affection | Augustine's phrase, beside affeccio privata; one English. |
| renuncciacio infima / suprema | lowest / highest renunciation | the degrees; beside the gradus renunciandi row. |
| statue articuli | the joints of the statue | under the articuli (pedum) row. |
| dominancia civilis | a civil lording | beside dominium and dominacio; tag not given. |
| opacitas | opacity | the clay against metal. |
| racio communitatis / proprietatis | the account of community / of ownership | the ground on which the soul is called one's own. |
| bonum generis | the good of birth | lineage; not bonum de genere. |
| martirium quantum ad extrinseca / intrinseca | as to outward / inward things | the frame of the passage. |
| extensivum / intensissimum | extensive / most intense | of suffering. |
| gratitudo (Dei redimentis) | kindness | God's towards his enemy; the gratitudo row. |
| inferior / superior pars racionis | the lower / higher part of reason | scholastic pair. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| cena novissima | the last supper | the marriage supper of Apoc. 19:9, playing on locus novissimus the lowest place; kept apart from the Lord's Supper by a C note. |
| ius vicarium | the vicarial right | beside honor vicarius vicarial honour; the claim of the pope's place. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| inveteracio | inveteracy | the third support of Antichrist's party, the custom's age (vetustas, 9.12). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| artificanda | things to be worked up | the craftsman's materials, bought lawfully, against goods bought to be sold whole. |
| obieccior (deo) | more set against God | comparative of obiectus; sense uncertain. |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| refuga (refuge) | deserter | the runaways from Christ's religion into the orders; kin of apostata, wants keeping apart from it. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| directicare | set straight (our conjecture) | unknown word in the Chrysostom quotation; see the T note. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| obiective (pati) | as the object | suffer as the object of the stoning; A abiective. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| visitacio | visitation | the prelate's visitation of the parishes. |
| consensus sextuplex | the six kinds of consent | beside consensus quintuplex. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| perplexus | perplexed | the moralists' perplexity, caught where either course is a sin; C note. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| facultas (si detur ydoneitas et facultas) | opportunity | not the faculty row; a CONTEXTUAL flag on facultas may be wanted. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| veritas connexionis | truth of connexion | the truth of a conditional law (if he changes his habit, he sins), on which the argument against statutes turns. |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| rector | rector | the beneficed curate, set against the simple priest; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| conciliarius | counsellor | friars as counsellors of the lords; no row. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| sortilegium / sortilegus | sortilege (lot-casting) / lot-caster | fraternities as a lot cast for salvation; no row. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| carnaliter | carnally | a mode adverb beside the ruled substancialiter and corporaliter; one word. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| baiulus (aque benedicte) | bearer | the baiulus row (agent, the Secretum's officer) does not fit; CONTEXTUAL flag wanted. |
| baiulacio | carrying | noun beside baiulus; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| mamona | mammon | Luke 16:9 (Douay); only mammonicus has a row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. |
| falsi fratres | false brethren | beside pseudofratres (false friars) in one list; 2 Cor. 11:26, Douay; G note. |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. |
| organum (dei, Cristi) | instrument | the prophets and apostles through whom God speaks; recurs in ch. 2. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| cruciata | crusade | Despenser's, 1383; no row. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| elemosinans populus | the people who give alms | verbal use, beside the noun elemosinans almsgiver. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| callide / subdole, subdolus | cunningly / craftily, crafty | kept apart. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| dapifer | one who provides the table; provider of the table | the host or great man who feeds the friars; not a steward by office. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| binarius conventuum | pair of convents | the two companies of thirteen vices; the binarius pair row, not the number two. |
| verba adulterina; ordines adulterini | adulterous words; adulterous orders | one word with adulterare in 2 Cor. 2:17 and with the adulterous generation of ch. 4. |
| capitulum infame | disreputable chapter | a chapter of vices, as a convent's assembly; infamis by its row. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| concomitancia mulierum | company of women | not the eucharistic concomitancia concomitance. |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. |
| appetere | crave | kept apart from affectare desire. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| accusacio confusa | indistinct accusation | against a man named. |
| reatus (of the persons rebuked) | guilt | as at 24.13; the reatus rows have liability, so untagged. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| defectus essencialis | essential defect | the thesis; no row for bare defectus. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| condicio essencialis | essential condition | secundum omnem suam condicionem essencialem, according to its every essential condition. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| excellencius (includere) | more eminently | of degree, not praise. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| securissimus (status) | most secure | superlative under the securitas row. |
| claustralis (adjective, status claustralis) | of the cloister | adjective beside the noun rows. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| certa remissio | certain remission | against reputativa remissio reputed remission; plays on certos annos certain years. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| inconsentaneus | who does not consent to | opposite of the consentaneus row. |
| Scarioth | Iscariot | as in De blasphemia 05-b. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| excitare | rouse | kept apart from irritare stir up (575.3). |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| adulterinus (signum) | adulterous | as the verba adulterina row; of the contrived sacraments. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| plenarius, plenarie (potestas absolvendi) | plenary | of power; wave 1 has fully for the adverb. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| clerus intrinsecus / extrinsecus | the clergy within / without | home clergy and that of the curia; the caput intrinsecum row is another sense. |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| magnificencia (inanis) | magnificence | no row. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus misticum | mystical body | of any multitude of spirits; the row has only corpus Christi misticum. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| baptizacio spiritualis | spiritual baptizing | under the baptisacio row. |
| presidencia | presidency | the pope's presiding as head; shares its English with presulatus. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| temptabilis | who can be tempted | of the pope. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| infamis binarius | disreputable pair | a pair of arguments; the binarius (infamis) row has the number two. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| in articulo (capcionis) | at the point of | beside in necessitatis articulo. |
| medicina | medicine | the remedy against the two popes; recurs, no row. |
| leges gencium | the laws of the nations | beside ius gencium the law of nations. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| compassibilis | compatible | of the two religions that can stand together; set against contrarie and repugnat. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| diminutus | diminished | of the founders' religion beside Christ's; no row. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| vicarius (Satan's) | vicar | the pope as vicar of Satan; the vicarius rows are of God and Christ. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| comparere, comparicio | appear, appearance | answering a summons in person. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| iuvenis dyabolus / inveteratus dyabolus | young devil / inveterate devil | Wyclif's pair for the foreknown before and after hardening. |
| spiritus dyabolus | spirit devil | against dyabolus incarnatus. |
| gratitudo (religionis Cristi) | gratitude | the row has kindness received; here the pair of ingratitudo; G note. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. |
| securare | assure | verb beside securus secure; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| placide | pleasingly | so as to please; C note. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| beneplacitum | good pleasure | of God's will; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| securitas hereditaria | hereditary security | of perpetual endowment against the title of alms. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. |
| miraculum | miracle | kept apart from mirabile wonder (251.2). |
| opera viva, vivacia | living works | against dead signs; no row. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| perquirere (sibi) | acquire | of stipends and of the world; not the perquirere purchase row (land). |
| stipendia (for masses) | wages | by the stipendia row, here for celebrating for the dead. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| collacio (ordinum) | conferral | by the collacio row; dacio ordinis is giving of orders. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| reconsiliacio (ecclesie) | reconciling | the rite after pollution; no row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| gentiles consuetudines | pagan customs | by the gentilitas row; Dialogus 26 has heathenism for gentilitas. |
| mundi divites | the rich of the world | beside mundo divites rich to the world. |
| gubernaculum (regni) | government | as Eccl. 12-d, 15-d; Blasph. 17-a has governance. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| manus viva | the living hand | pair of manus mortua the dead hand. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| irritare (votum) | annul | law of vows, Num. 30; no row. |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. |
| carneus (voluptates carneas) | fleshly | the row has fleshy, of flesh as matter; of pleasures fleshy misleads; untagged. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| facula (a dyabolo preparata) | little torch | the counterfeit of the fiery tongues; the row gives kindling (little torch). |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| paulative | little by little | no row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| raciones vivaces | lively reasons | no row. |
| elemosinaria libertas | freedom in almsgiving | liberality possible; C note; no row. |
| lauticie | luxuries | with sumptuous buildings; no row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| gratis (offendere) | wantonly | without cause; C note. |
| in mortis articulo | at the point of death | by the in necessitatis articulo row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| expectacio (beatitudinis) | awaiting | no row. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| perplexus | perplexed | The moral-theology sense: bound to sin whichever way one turns. Ruled 2026-09-28. |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| laude digni | worthy of praise | (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| mulier aliena | strange woman | Proverbs' figure. Pilot |
| conversacio | manner of life | "conversation". |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| ritus | rite | Any usage or observance, not only liturgical. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| subdominans | holding lordship under | Beside *dominari*. |
| redempcio temporalium | redemption of the temporal goods | Chapters buying back seized goods. |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| redempcio (of a sentence) | redemption | Buying off a penalty; kept apart from *redempcio temporalium*. C note at first use. |
| signa (of an argument) | stages | |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| collacio | CONTEXTUAL: conferral / collection | "Collection" in *collacio proprietatum* (the personal properties gathered, *Incarn.* 129.31; coordinator 2026-10-22). Of a gift or endowment "conferral"; paired with *ablacio* "taking-away". |
| amerciare; multacio | amerce; fine | Legal terms. |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| argumentum ad hominem | argument to the man | |
| pars quantitativa | quantitative part | |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| quadriga diaboli | the devil's four-horse chariot | |
| gracia gratificans | grace that makes pleasing | |
| responsalis | the respondent | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". |
| locus evidencie | topic of evidence | *locus* = dialectical topic (cf. *locus a maiori*); not "place". |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| rectiloqui | those who speak correctly | |
| perplexitas | perplexity | The noun beside *perplexus* "perplexed". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| signaculum | seal | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| beatificacio | beatification | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| memoriale | memorial | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| thesaurus ecclesie | treasury of the church | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| copia / habundancia | plenty / abundance | |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| officiarii | officers | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| primogenitura | primogeniture | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| maneries | kind | |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| suppeditacio (temporalium) | treading (temporal goods) underfoot | |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| connexio | conditional (proposition) | Logic: the "if … then" proposition. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| pompare; pompacio; pompa | boast; boasting; boasting | |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| memorativa potencia | memorative power | A faculty of the soul (the "power" sense of *potencia*). |
| media (of an argument) | middle terms | |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| replicatur; replicatum | it is rejoined; rejoinder | A further objection against an answer; kept apart from *respondetur* "the reply is" (so 04-b). |
| potestas vicaria | vicarial power | |
| locus a simili | the topic from likeness | Dialectical topic. |
| ordo cesareus / divinus | the caesarean / divine order | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| preternecessarius | beyond necessity | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| pastor cesareus | caesarean shepherd | The *papa cesareus* family. |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| difformitas; difformis | difformity; difform | Paired against *uniformitas*. |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| sacramentum cesareum | caesarean sacrament | Ironic. |
| interludium | interlude | |
| refuga | deserter | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| est dare | one may posit | |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| postponere | set aside | "put after". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| narrare | relate | |
| cognacio (family) | kindred | Seth's line apart from Cain's; kept apart from *cognacio* "kinship" (with Christ). |
| pius pater | loving father | *pius* of a father: not "pious". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| salubriter | wholesomely | |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| postillantes | those who write postils | |
| scandalizare (the saints) | defame | |
| sensus vicarius | vicarial meaning | |
| melioracio | betterment | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| septipedalis; septipedalitas | seven feet long; seven-foot length | |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. |
| pompaticus | boastful | Beside the *pompare* row. |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). |
| obiectus (noun) | objection | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| delecio | blotting out | Beside *delere* "blot out". |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| anterioracio | putting before | |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. |

---

## Chunk 15-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-15-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-15-e
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "204.35–209.9"
divisions: "cap. 15 (heading 'CAPITULUM DECIMUMQUINTUM.' at 188.0); part 5 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1357 words; 1353 confirmed by Fordham or the vote; 3 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n211–n216 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 15, part 5: [TITLE]

## ¶1 · 204.35–205.9

> [p. 204] Et quantum ad eius doctrinam replicarunt nunc quod fecit contra legem Mosaycam prohibendo libellum repudii Math. XIX, et nunc non precipiendo adulteram lapidari sed contra repellendo testes Joh. VIII et nunc agendo legem cesaream Luc. XXIII, 2: Invenimus eum subvertentem gentem nostram et prohibentem tributa dare Cesari. Et Joh. XIX, 12: [p. 205] Omnis qui se regem facit contradicit Cesari. Et nunc dicta sua sinistre reportando, ut quando ipse dicit Joh. II, 19: Solvite templum hoc et in tribus diebus excitabo illud, venerunt duo falsi testes Math. XXVI, 61 dicentes: Hic dicit: Possum destruere templum Dei et post triduum reedificare illud. Et nunc subdole adulando Math. XXII, 16: Magister scimus quia verax es et viam Domini in veritate doces, et non est sibi cura de aliquo; falsum est, quia humillimo homini fuit cura de omnibus.

[ENGLISH]

## ¶2 · 205.10–205.27

> [p. 205] Et quantum ad irritaciones, tam opere quam sermone, patet quod istas perpetrarunt nunc faciem eius velando nunc reprobarunt eius propheciam Math. XIV: prophetiza nobis quis est qui te percussit; secundo genuflectendo et signa regis ostendendo, ubi irriserunt eius regaliam Math. XXVII, 28, 29: Exeuntes eum clamidem coccineam circumdederunt ei et plectentes coronam de spinis posuerunt super caput eius et arundinem in dextera eius et genuflexo ante cum illudebant ei dicentes: Ave rex Judeorum. Et Luc. XXIII, 35: deriserunt eum principes quoad eius potenciam dicentes: Alios salvos fecit se ipsum salvum faciat, si hic est Christus filius Dei. Et sic a gentibus, a latronibus et a pontificibus derisus opere signo et verbo, ut patet Math. XXVII, 40 blasfemantes capita sua moverunt et dicentes: Wach qui destruis templum Dei, et ubi narrantur gentes, pontifices et latrones taliter irrisisse dicentes: Alios salvos fecit, se ipsum salvum non potest facere.

[ENGLISH]

## ¶3 · 205.28–206.10

> [p. 205] Quantum ad bona anime patet quod non potuerunt infirmare Christi virtutes sed consolaciones quantum suffecerant. Ideo indubie habuit dolorem maximum et specialiter de peccato quod innuit in triplici fletu et Luc. XXIII, 28, ubi conversus ad mulieres que plangebant et lamentabantur eum, dixit: Filie Jerusalem nolite flere super me sed super vos ipsas flete et super filios vestros. Cuius racio est: de quanto aliquid est magis malum est de illo plus dolendum, sed peccatum est infinitum magis malum quam pena vel aliud non peccatum, cum sit primum ex se malum, ideo maxime dolendum et specialiter aput hominem conpacientem qui [p. 206] nulli inordinate affectus ex magna caritate dolet de malis sui generis, ut sunt mala; ideo de passione sua fuit gaudendum et de causa passionis dolendum. Et ex isto didicit Apostolus compassionem de quolibet infirmato vel scandalisato, ut dicit Corinth. XI. Judei ergo fratres Christi carnales ex immanitate peccati prescindendo humanitus sibi solacium maxime tristaverunt. Quoad divinitatem vero et humanitatem similiter consolatus et accessorie ex decore vindicte iuxta illud Ys. I, 24. Heu consolabor in hostibus meis.

[ENGLISH]

## ¶4 · 206.11–206.26

> [p. 206] Quantum ad bona fortune, patet quod passus est nunc furtum eorum per Judam Scarioth, Joh. XIII, nunc extorsione sue paupercule substancie, ut patet Math. XVII solvendo staterem cesari, et nunc passus est rapinam vestimentorum, ut patet Joh. XIX, 23: Milites ergo cum crucifixissent eum, acceperunt vestem eius et fecerunt quatuor partes unicuique militi partem et tunicam sortiti sunt, omne genus ablacionis substancie passus est Christus. Nam si bona fortune iniuste auferuntur, hoc est vel publice vel oculte; si publice, vel pretendendo iusticiam vel manifeste faciendo iniuriam; verumtamen credendum est quod Christus qui non fuit affectus honori mundi neque diviciis, non fuit directe tribulatus propter denigracionem fame sue vel spoliacionem sue substancie sed propter peccatum fratrum suorum ad hoc in vanum innitendum.

[ENGLISH]

## ¶5 · 206.27–206.38

> [p. 206] Quantum ad sensuum passionem, tribulacionem corporis ex ieiunio et labore, patet libro proximo capitulo VII, quomodo fuit in Christo continua. Quoad ieiunium patet Luc. IV quomodo post baptismum agebatur a spiritu in deserto quadraginta diebus et a dyabolo temptabatur et nichil manducavit in diebus illis et consumatis illis esuriit. Quod ieiunium fuit eo maioris martirii quam ieiunium Moysis vel Helie, quia Christus eis tunc iunior fuerit in appetitu vivacior, locus qui (ut dicitur Marc. I) fuit inter bestias erat desolacior et racione temptacionis diaboli erat difficilior.

[ENGLISH]

## ¶6 · 206.39–207.12

> [p. 206] Septimo autem conservata est pena in mortis articulo; in qua tribulacione liberatus est de miseriis huius [p. 207] vite. Et pro istis potest adduci illud Job. V, 19: In sex tribulacionibus liberavit te et in septima non tanget te malum. Triplex autem est causa quare Christus sic passus est, primo ut faceret plenam obedienciam patri suo; Hebr. V, 8 didicit ab hiis que passus est obedienciam; secundo ut requirat regnum suum de manu diaboli per morum contrarietatem ab illo quo fuerit perditum; pro quo adduci potest illud Luc. XV de pastore: Inveniens ovem perditam ponit in humeros suos gaudens. Nam corpus suum misticum quod est ecclesia posuit unam personam cum illo sic quod eadem persona que peccavit in septem circumstanciis:

[ENGLISH]

## ¶7 · 207.13–207.13

> [p. 207] Quis, quid, ubi, quibus auxiliis, cur, quomodo, quando.

[ENGLISH]

## ¶8 · 207.14–207.31

> [p. 207] In aliis septem circumstanciis meriti recompensis: Iste est Elizeus noster qui IV Reg. IV, ingressus clausit hostium super se et puerum vidue mortuum et post oracionem ascendit et incubuit super puerum posuitque os suum super os eius, et oculus super oculos eius, et manus suas super manus eius, et incurvavit se super eum et post calefaccionem carnis pueri deambulavit semel in domo huc atque illuc et iterum incubuit super puerum et oscitavit puer sepcies apperuitque oculos. Vidua hec est natura humana per peccatum viduata, puer est persona magna predestinata Christus istam ingrediens habitabilem nostram clausit Judeam que fuit ut per quod introivit, ne genus humanum perciperet artem sue medele, post oracionem vero in deserto per quadraginta dies et sequenti triennio ascendit in crucem et posuit loquelam humilitatis et sapiencie super ecclesie loquelam; que loquela fuit inobediencie atque stulticie.

[ENGLISH]

## ¶9 · 207.32–208.3

> [p. 207] Oculi eciam quibus ista persona adhesit pavimento, opacitate et pulvere terrestrium cecati per Christi oculos sunt aperti; et sic calefacta est parum natura prius mortua per Christi passionem. Secundo postquam semel deambulavit in infernum, et per quadraginta dies visus est cum suis discipulis, ascendit in celum quod fuit una deambulacio. Iterum per missionem Spiritus Sancti visitavit naturam hominis et post septuplex donum [p. 208] Spiritus Sancti quem in dictum puerum insufflavit revixit spiritualiter et vidit redempcionem commercium ac prius abscondita.

[ENGLISH]

## ¶10 · 208.4–208.20

> [p. 208] Tercia autem causa passionis est ut exemplariter nos doceat pati persecucionem propter iusticiam. Unde I. Petr. II, 21: Christus passus est pro nobis, vobis relinquens exemplum ut sequamini vestigia eius. Aliter enim non erimus Christi discipuli dicentis Luc. XIV, 27: Qui non baiulat crucem suam et venit post me non potest meus esse discipulus, et Act. XIV, 21: Per multas tribulaciones oportet nos intrare regnum celorum. Numquid nos ab hoc exempti sumus? Sicut enim tempore martirum fuit omne genus martirii peiorans ecclesiam et post tempore confessorum quintuplex sequens martirium, sic modo si stabit ecclesia oportet esse ad minus sextum martirium, cavendo a crapula et ebrietate et mundi sollicitudine, ut precipit caput ecclesie Luc. XXI. Oportet ergo totam vitam istam esse in paciencia tribulacionis, quia aliter non possidebimus animam nostram que est vita beata.

[ENGLISH]

## ¶11 · 208.21–209.9

> [p. 208] Et patet responsio ad primum argumentum in principio huius factum, quomodo oportet prelatos precipue tribulare et exhinc spiritualiter consolari, oportet nos ipsos esse maioris caritatis et per consequens plus odire proprietatem et minus amare privatum comodum; et in ista fide instructi apostoli (ut dicitur Act. V) ibant gaudentes a conspectu consilii qui digni habiti sunt pro nomine Jesu contumeliam pati. Sciverunt enim ex sermone Domini in monte Math. V, 10 dictum: Beati qui persecucionem paciuntur propter iusticiam, quoniam ipsorum est regnum celorum: Sciverunt eciam ex prophetia Christi Joh. XVI, 33 et eius consolacione Math. X quod oportet ipsos habere pressuram in mundo sed non tantam ut magistrum et sic tristiciam eorum convertendam in gaudium Ex quibus si non deviaverint a fide, opportuit eos opus sic doctum perficere et indubie sic oportet apostolorum vicarios, quia aliter eadem domus, ymmo oportet lapso inducto omni molestante extrinseco propriam carnem affligere, quia oportet motum a statu vie ad statum beatitudinis esse a contrario in contrarium per medium inductivum quod non [p. 209] est carnalis voluptas, cum ipsa trahit affectum a desiderio celestium et moveri ad beatitudinem non potest animus nisi volens. Ideo oportet quod dolendo istam miseriam gemat beatitudinis tardacionem; quod non fit nisi in fine relinquat omnem affeccionem proprietatum; quod difficillimum est contingere nisi magna disposicio antecedat; ideo declarabo inferius quod oportet clericos observare altissimam paupertatem.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 208: *10* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 204:
11. Omnes in marg.
33. potator in marg.; in textu: vorator.
---
25. Joh. IX, 34, 35.

p. 205:
10. Cod.: irradiacionus. Correxit in marg.
24. Cod.: qui destruis twice.
---
12. Recte: Lucae XXII, 64.

p. 206:
27. In marg.: Passio Christi quoad sensuum passionem et corporis tribulacionem; ib. Cod.: ad sextam passionem.
---

p. 207:
1. Cod.: Joh. V.
9. Cod.: humeris suis.
12. In marg.: Circumstancie peccati
30. loquelam in marg. In textu: loqueum. Hic locus corruptus est.
---
9. Lucae XV, 5.
15. IV. Reg. IV, 32—35.

p. 208:
---

p. 209:
27. In marg.: 3; ib. intercidenda. Sic cod. Hic verbum excidisse apparet.
33. Cod.: in deest.
---
31. Rabani Opp. tom V, 13, 14. (Ed. Migne).
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 204: de blasfemia, quia tu hom.o cum sis facis te ipsum Deum. | Princeps enim sacerdotum scidit vestimenta sua dicens: | femarit. Qiiid adhuc egemus testibus? Ecce nunc au- | distis blasfemiam. | Unde huic sapiencia hec et virtutes? Nonne hic est fabri filius? Nonne mater eius dicitur Maria et fratres Jacobus et Joseph et sorores eius, nonne | omnes aput nos sunt? | Nonne benedicimus nos, quia Samaritanus es tu? | obprobria exprobrancium tibi ceciderunt super me. | de se sed in principe demoniorum eicit demonia | Demonium habes, | apperuit oculos ceci nati | Nos scimus quia iste 20 homo peccator est. Unde quia iste cecus laudavit eum, inquiunt sic: In peccatis natus es totus et proiecerunt eum foras. | Non est hic homo ex Deo qui sabbatum non custodit. | Invenimus eum subvertentemgentem nostram et prohibentem tributa dare Cesari.
p. 205: Omnis qui se regem facit contradicit Cesari. | Sblvite templum hoc ct in tribus dicbus cxcitabo illud, | Hic dicit: Possum dcstrucrc templum Dei et post triduum rccdificare illud. | Magister scimus quia verax es et viam Domini in veritate doces, et non est sibi cura de aliquo; | propheti^a nobis quis est qui te percussit; | Exeuntes eum clamidem coccineam circumdederunt ei et plectentes coronam de spinis posuerunt super caput e : us et arundinem in dextera eius et genuflexo ante cum illudebant ei dicentes: Ave rex Judeorum. | Alios salvos fecit se ip \ sum salvum faciat, si hic est Christus filius Dei. | blasfemantes capita sua moverunt et dicentes: Wach qui destruis templum | Alios salvos fecit, se ipsum salvum non potest facere. | Filie Jerusalem nolite flere super me sed super vos ipsas flete et super filios 3bvestros.
p. 206: Heu consolabor in Iwstibus meis. | Milites ergo cum | crucifix.ssent eum, acceperunt vestem eius et fecerunt quatuor partes unicuique militi partem et tunicam sortiti suntj
p. 207: Iu sex tribulacionibus liberavit te et in septima non tangel te malum. | didicit ab hus que passus est obedien- | Inveniens ovem perditam ponit in humeros suos gaudens. | Quis, quid, ubi, quibus auxiliis, cur, quomodo, quando. | ingressus clausit | hostium super se et puerum vidue mortuum et post ora- | cionem ascendit et incubuit super puerum posuitque os suum super os eius, et oculus super oculos eius, et manus suas super manus eius, et incurvavit se super loeum et post calefaccionem carnis pueri deambulavit semel in domo huc atque illuc et iterum incubuit super puerum et oscitavit puer sepcies apperuitque oculos.
p. 208: Christus passus est pro nobis, vobis relin- | quens exemplum ut sequamini vestigia eius. | Qui non baiulat crucem suam et venit post me non potest meus esse discipulus, | Per multas | tribulaciones oportet nos intrare regnum celorum. | Beati qui persecucionem paciuntur propter iusticiam, quoniam | ipsorum est regnum celorum: | habere pressuram in mundo sed non tantam ut magistrum et sic tristiciam eorum convertendam in gaudium
p. 209: Proch dolor multi inveniuntur huius temporis viri in ecclesiasticis personis qui relicto predicandi officio et spirituali con- | versacione in eo se magnos estimant, si terrenis negociis | Christus noluit nec se nec sw>s apostolos seculariter dominari i. | Jura civilia contraria legi Christi 2.
```

---

## Chunk 16-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-16-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-16-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "209.10–213.7"
divisions: "cap. 16 (heading 'CAPITULUM DECIMUM SEXTUM.' at 209.0); part 1 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1169 words; 1168 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n216–n220 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 16, part 1: [TITLE]

## ¶1 · 209.10–209.20

> [p. 209] Ex istis potest colligi racio quia Christus non se vel suos discipulos ordinavit civiliter iudicare; primo propter promulgacionem necessariam legis proprie quodammodo legi humane contrarie. Nam lex Christi docet suos in tribulacionibus gloriari, famam, prosperitatem et voluptatem mundi contempnere et proprietatem dominandi relinquere: omnium opposita videntur iura civilia precipere; ideo nisi Christus et sui apostoli eminencia sanctitatis vite et miraculorum confirmacione legem mundo tam odibilem promulgassent, nunquam tot gentiles legem istam fide, professione et opere acceptassent.

[ENGLISH]

## ¶2 · 209.21–209.26

> [p. 209] Secundo si Christus et sui apostoli dimissa lege propria iudicassent civiliter; tunc fuissent commissarii regum gencium approbando eorum ritum atque dominium plus quam suum; quod esset inconveniens, cum Christus venit ad destruendum paulatim proprietatem civilem; et patet inferius libro V, capitulo IV.

[ENGLISH]

## ¶3 · 209.27–210.27

> [p. 209] Tercia causa est intercidenda ac perplexitas in humanis legibus; ideo ille qui testimonium non accepit ab homine, tamen sciebat quid esset in homine non decenter iudicasset iuxta humanos ritus secundum allegata et testificata ab homine. Unde Rabanus in quadam epistola ad Hainonem episcopum sic scribit. Proch dolor multi inveniuntur huius temporis viri in ecclesiasticis personis qui relicto predicandi officio et spirituali conversacione in eo se magnos estimant, si terrenis negociis [p. 210] preponantur et disceptacionibus secularium sepe intersint, ita quod in eorum conventibus quasi arbitri presideant et eorum conflictuum iudices fiant, cui tamen nullo modo Apostolus consentit, qui ait: Nemo militans Deo et cetera, ut ei placeat cui se probavit; nam qui certat in agone non coronatur, nisi legittime certaverit. Item alibi ait: Si quos contemptibiles habetis, hos constituite ad iudicandum secularia negocia; multo enim utilius est episcopum laborare in verbi Dei doctrina ad salutem animarum commissarum quam in disponendis et diffidandis civilibus questionibus et vanis hominum contencionibus vacare, qui propter terrenam cupiditatem lites rixasque movent incessanter et unusquisque in hiis alterum superare contendit. Nusquam enim in scripturis sacris legitur ipse Salvator aut discipuli eius hoc egisse aut docuisse. Invenitur tamen in ewangelio scriptum quod quidam homo rogavit ipsum mediatorem nostrum, quod fratri suo iuberet ut divideret secum hereditatem suam; cui ille respondit: O homo, quis me constituit iudicem aut divisorem inter vos? In quo probavit se nolle doctores ewangelii curis ac rixis secularium occupari vel interesse. Non enim idem officium est ewangelium in pulpito ecclesie populo predicare et in placito secularium lites forenses intricantes discernere. Patet autem ambiguitas iuste complecionis legis humane ex indignitate repetentis et dignitate occupantis ac utrobique ex ambiguitate iudicis de recto iudicio.

[ENGLISH]

## ¶4 · 210.28–211.9

> [p. 210] Ex quo videtur quod cessaret inter christianos talis contencio. Non enim licet sine temptacione Dei ambulare viam tam dubiam, secura dimissa. Nam eo ipso quo quis est in mortali est indignus cuiquam dominari et eo ipso quo quis est in gracia debet toti quod occupat dominari, ut patet diffuse sex primis capitulis tercii libri. Sed iudex secularis ambigit de iniusticia partis actricis, de iusticia defendentis, ergo debet racionabiliter ambigere de iusto iudicio; et cum nemo debet sine noticia iusticie sui iudicii iudicare, sequitur quod nulli vel paucissimi christiani debent in isto officio occupari; non potest sine scrupulo consciencie vel peccato. [p. 211] Quomodo ergo excusamus innitentes humanis legibus consilio scripture dimisso? Maior autem argumenti ex tribus evidet; primo quod nemo sine speciali revelacione scit de habitu vel actu animi proximi; cum ergo in illis potissime consistit peccatum mortale, videtur quod nemo scit sine spirituali revelacione an alius sit in peccato vel in gracia. Vix enim cognoscit hoc aliquis de se ipso. Ex quo sequitur quod minus cognosceret de reliquo.

[ENGLISH]

## ¶5 · 211.10–211.19

> [p. 211] Similiter, posito quod quis sit in gracia ante contencionem et dignus bonis que vendicat, si repetat ipsa in iudicio zelo vindicte vel cupiditate proprietarie possidendi postposita utilitate communi peccans decidit a iusticia possidendi. Cum ergo nullus iudex preter supremum scit regulariter de intencione huius repetentis, videtur quod nullus iudex talis scit de sua iusticia in hac parte; et tanta est perplexitas de iusticia partis alterutre defendentis; non ergo est consilium Christi quod christianus ambulet viam tam difficilem.

[ENGLISH]

## ¶6 · 211.20–211.42

> [p. 211] Similiter, posito quod utraque pars sit iusta, adhuc est dubium iudici que pars secundum Dei beneplacitum occuparet civiliter data bona, cum multi possunt esse iusti quos Deus racione sue excellentis iusticie non acceptat ad civiliter dominandum. Vita enim activa est contemplativa inferior. Cum ergo omnis iudex ecclesie militantis cui non fit spiritualis revelacio sit sic dubius, utrobique videtur quod racione perplexitatis cessaret a tali iudicio. Quod videtur Christum innuisse suis discipulis Luc. XII, 13, 14, quando refugit seculare iudicium; dicit enim scriptura: Ait autem ei quidam de turba: Magister, dic fratri meo ut dividat mecum hereditatem. At ille dixit ei. O homo, quis me constituit iudicem aut divisorem super vos? Ubi non dubium quin Christus innuebat quod ad eum non pertinuit seculare iudicium, non solum ex hoc quod occupatus fuit circa predicacionem verbi Dei, quod est excellencius opus ecclesie, sed quia regnum suum non fuit de hoc mundo civiliter dominante. Tunc enim tradidisset eis leges ad gubernacionem regni talis perutiles, et hic vel alibi secundum illas leges civiliter iudicasset; quod iudicium cum fuisset speculum aliis humanis iudiciis, scriptura non diminuta sic penitus preterisset.

[ENGLISH]

## ¶7 · 211.43–212.11

> [p. 211] Unde ad denotandum quod multi persequuntur in civili iudicio pocius propter avariciam quam propter [p. 212] bonum publicum immediate subdit: Videte et cavete ab omni avaricia, quia non in habundancia cuiusquam vita eius est, ex hiis que possidet; et post docet contagionem avari volentis ampliare horrea sua, prohibendo a suis discipulis sollicitudinem circa temporalia, et sic suos discipulos et affectum instruit quod non innitantur proprietati civili zelo avare possidendi sicut verisimiliter fecit iste homo volens habere Christum iudicem ex inflexibilitate a iusticia, postposito omni timore servili ex sciencia discernendi et sanctitate vite; de quibus ewangelium paulo ante meminit.

[ENGLISH]

## ¶8 · 212.12–212.27

> [p. 212] Unde super eodem textu sic scribitur Ambrosio: Bene ergo terrena declinat qui propter celestia descenderat nec iudex dignatur esse licium aut arbiter facultatum vivorum habens ac mortuorum iudicium ac arbitrium meritorum. Et post subdit: Unde et non immerito refutat hic iudex fieri a corruptibilibus occupari qui se dispensatorem celestium ordinabat. Et idem docet beatus Bernhardus libro ad Eugenium papam, Lyncolniensis et alii doctores, ut patet libro V, capitulo VIII. Sic ergo secundum sanctorum sentencias et seriem scripturarum quasi diceret, quis interrogat sentenciam negativam, nullus eum constituit iudicem ut circa vilia terrestria dispensator celestium occupetur. Psalmo scribitur: Quis est homo qui vivet et non videbit mortem? Et sic sepe in scriptura per talem interrogacionem intelligitur negativa.

[ENGLISH]

## ¶9 · 212.28–213.7

> [p. 212] Consideret ergo fidelis postillans scripturam sacram, quomodo Christus paulo ante docet suos discipulos non sollicitari, quomodo respondeant magistratibus et potestatibus secundum leges extra legem ewangelicam, ut patet Luc. XII. Consideret secundo quomodo Christus secundum iudicialia veteris testamenti noluit iudicare adulteram lapidandam sed secundum legem misericordie accusatores impios erubescencia reatus proprie, ut patet Joh. VIII, et videbit quod Christus noluit iudicare secundem leges alienas ab ewangelio. Consideret tercio quod disparia iudicia quantum ad penalia sunt aput homines ordinata, qui ut plurimum sapiunt iniusticiam, ut ostensum est tercio huius, finali capitulo; et videbit [p. 213] quod iudicare secundum leges humanas Christo non competit. Quarto additur hec racio: Omnia iudicia secularia concluduntur ex maiori que est legis maxima, ex minori que est testium deposicio vel alia testificacio humana. Et ambe premisse peccant ut plurimum; ideo non decuit summam veritatem auctorisare hunc ordinem iudicandi.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 209:
27. In marg.: 3; ib. intercidenda. Sic cod. Hic verbum excidisse apparet.
33. Cod.: in deest.
---
31. Rabani Opp. tom V, 13, 14. (Ed. Migne).

p. 210:
24. Cod.: intrixantes.
39. Hic aliquot verba excidisse apparet. In marg.: Via difficilis nimis seculariter iudicare per totum.
---
4. II. Tim. II, 4, 5.
6. I. Cor. VI, 4.
20. Lucae XII, 14.
33. De Civ. Dom. I, p. 1—46.

p. 211:


p. 212:
---
1. Lucae XII, 15.
12. St. Ambrosii, Exp. Evang. sec. Lucam Lib. VII, 122, pag. 965.
25. Ps. LXXXVIII, 49.
40. De Civ. Dominio I, 394—442.

p. 213:
2. Cod.: competit. Sui (sic).
---
16. De Civ. Dom. I, 25.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 209: Proch dolor multi inveniuntur huius temporis viri in ecclesiasticis personis qui relicto predicandi officio et spirituali con- | versacione in eo se magnos estimant, si terrenis negociis | Christus noluit nec se nec sw>s apostolos seculariter dominari i. | Jura civilia contraria legi Christi 2.
p. 210: preponantur et disceptacionibus secularium sepe intersint, ita quod in eorum conventibus quasi arbitri presideant et eorum conflictuum iudices fiant, cui tamen nullo modo Apostolus consentit, qui ait: Nemo militans Deo et cetera, ut ei placeat cui se probavit; nam qui certat in agone | non coronatur, nisi legittime certaverit. Item alibi ait: Si quos contemptibiles habetis, hos constituite ad iudicandum secularia negocia; multo enim utilius est episcopum laborare in verbi Dei doctrina ad salutem animarum commissarum quam in disponendis et diffidandis | civilibus question.bus et vanis hominum contencionibus vacare, qui propter terrenam cupiditatem lites rixasque movent incessanter et unusquisque in hiis alterum superare contendit. Nusquam enim in scripturis sacris legitur ipse Salvator aut discipuli eius hoc egisse aut | docuisse. Invenitur tamen in ewangelio scriptum quod quidam homo rogavit ipsum mediatorem nostrum, quod fratri suo iuberet ut divideret secum hereditatem suam; cui ille respondit: O homo, quis | me constituit iudicem | aut divisorem inter vos? In quo probavit se nolle doc- | tores ewangelii curis ac rixis secularium occupari velinteresse.
p. 211: Ait autem ei quidam de turba: Magister, dic fratri meo ut dividat mecum hereditatem. | At ille dixit ei. O homo, quis me constituit | iudicem aut divisorem super vos?
p. 212: Videte et cavete ab omni avaricia, quia non in habundancia cuiusquam vita eius est, ex hiis que possidet; | Bene ergo terrena declinat qui propter celestia descenderat nec iudex dignatur esse licium aut arbiter facultatum vivorum | habens ac mortuorum iudicium ac arbitrium | JJnde et non immerito refutat hic iudex fieri a corruptibilibus occupari qui se dispensatorem celestium ordinabat. | Quis est homo qui vivet et non videbit mortem?
p. 213: mamis, jpes vel \ oculus tuus scandalisat te, abscide vel erue et proice abs te
```

---

## Chunk 16-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-16-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-16-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "213.8–217.26"
divisions: "cap. 16 (heading 'CAPITULUM DECIMUM SEXTUM.' at 209.0); part 2 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1299 words; 1299 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n220–n224 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 16, part 2: [TITLE]

## ¶1 · 213.8–214.5

> [p. 213] Quantum ad maximas humanarum legum patet quod omnes dicunt universaliter quod pro tali persona a tali patre linealiter descendente vel taliter ex conneccione obtinente vel de anteriori data quoad collacionem pape sit regulariter quoad temporalia iudicandum, non attendendo ad dignitatem persone per graciam quoad Deum. Cum igitur iniuste quicumque occupat, qui deest a gracia, ut XIX De Civitate Dei, XXI capitulo, ut patet quarto capitulo tercii huius, patet quod tales maxime humanarum legum fallunt ut plurimum. Et hinc dixi superius secundo huius quod Deus occulto iudicio revertit humana iudicia, nunc preficiendo primogenitum, nunc postgenitum et nunc transferendo ad populum alienum; et patet infirmitas in maximis legis humane. Docet ergo Christus in lege sua complete ecclesiam, quomodo debet ad temporalia se habere; nam quantum ad querendum ac servandum divicias satis dictum est proximo capitulo quomodo debent talia communiter addici ad ambitum eternarum et ante quamcunque perdicionem aut minoracionem virtutis omnis eorum civilitas pretermitti. Unde avaros et prodigos diviciarum docet occasionem tollere qua sic peccant. Si, inquit, manus, pes vel oculus tuus scandalisat te, abscide vel erue et proice abs te Math. XVIII, 8; quod tantum est dicere: Si operacio, intencio vel affeccio circa temporalia ut divicias, delicias vel honores sit causa, quare precipitatur quis a debito Dei servicio, abscide obiectum renunciative et erue actum, facta contemplacione, quia infinitum est melius reputari in facie ecclesie pauperem, miserabilem et fatuum propter Christum et finaliter intrare vitam perpetuam quam habendo hec organa naturalia cum suis potenciis sive virtutibus ac voluptuosis actibus continue hic in via. [p. 214] Quod notatur in infami binario post statum vie perpetuo condempnari. Quicunque ergo secularis moderaverit operacionem, affeccionem et intencionem se habentes per ordinem circa temporalia habet doctrinam plenam politam ad utendum diviciis.

[ENGLISH]

## ¶2 · 214.6–215.4

> [p. 214] Nec obest fertilitati scripture sed consonat per manum preter potenciam et actum operis intelligere consonum ex equo cooperantem tamquam organum ad iuvandum; per pedem preter volitam potenciam et affectum intelligitur ministerium operis suppositum ad agendum, per oculum preter vim intelligendi vel actum intelligit consiliarium in agibilibus dirigentem. Sic enim signat signa organica in scriptura. Quandocunque ergo socius, minister vel consiliarius scandalisat te, celeriter est amovendus. Et patet quod quicunque viciosus hoc scandalum racione tempore in se senserit, rectificando operacionem, volicionem et intelleccionem secundum hanc regulam fiet iustus. Unde Math. XIX, 21 docebat expressius quomodo oportet adolescentem avarum, ne residuum vite sue inficiat, vendere omnia que habet et dando pauperibus sequi ipsum. Aliter enim oportet inveteratum viciosum rectificari per operaciones vicio suo oppositas et aliter remissius viciosum, ut docet Aristoteles II Ethic. de virge oblique rectificacione. Quod si ultra notamus capita legum quas Christus tradidit Luc. XII de divite volente horrea ampliare, et XVI de divite epulone, indubie leges ille impertiri sufficerent ad rectificacionem cuiuslibet dominantis viciosi. Et cum oppositorum sit eadem disciplina, patet quod eedem leges sufficienter edocent divites virtuosos. Verumtamen Veritas ex superhabundanti superaddidit doctrinam triplicem, primo quod gratis distribuant, nam Luc. XVI, 9 precipiuntur sibi facere amicos de mamona iniquitatis, ut cum defecerint a bonis fortune et nature quod est necessarium in morte thesaurarii, quibus caritative communicaverant hec bona in via, recipiant eos pro tegumentis temporalibus a tribulacionibus in eterna tabernacula condicionis opposite. Victum autem et vestitum non oportet in patria memorari sed thabernacula cum quibus habebit propriam perpetuam mansionem. Et signanter vocat Veritas mundi divicias [p. 215] mamonam iniquitatis, quia secundum peritos linguarum mamon est nomen demonis ad divicias incitantis, racione cuius inter omnia bona divicie nequissime sunt partite.

[ENGLISH]

## ¶3 · 215.5–215.19

> [p. 215] Habito itaque quod mundi divites debent distribuere bona sua, ut docetur tercio huius capitulo, Christus secundo docet quomodo debent dari. Cum, inquit, facis elemosinam, noli ante te tuba canere sicut yppocrite faciunt michi in synagogis et vicis, ut honorificentur ab hominibus. Amen dico vobis, receperunt mercedem suam. Te autem faciente elemosinam nesciat sinistra tua quid faciat dextera tua, ut sit elemosina tua in abscondito; ubi primo patet prohibicio intencionis humane laudis faciendo opera caritatis. Ille (inquam) canit tuba ante se qui propter laudem seculi ante retribucionem finalem ostendit quomodolibet factum suum, in quali ere sonante ante tubam novissimam omnes pompando, omnes confuse concinimus qui quitquam ea intencione facimus, ut hominem ypocrite perquiramus.

[ENGLISH]

## ¶4 · 215.20–215.33

> [p. 215] Sed tercio patet, cum sint proprii ministralli, non relinquitur eis ad premium post tubam novissimam concomitantem finem alium meliorem, nam post laborem expectatur requies, post medicinam sanitas, et sic de quotlibet finibus melioribus medium ad eosdem sed ad hunc finem melodice concinitur, ut delectacio concomitans habeatur. Quanto magis servus faciens bonum in honorem et laudem propriam et non principalissime ad gloriam Domini a quo conducitur sed infideliter ad honorem Deo proprium aspirando laudem eius suppeditat? Talis (inquam) non habet mercedem vel racionem laudis in erario Dei sui reconditam. Nec obest, dicit Crisostomus, appropriacioni elemosine quod videtur sed quia ideo fit ut propter inanem gloriam videatur.

[ENGLISH]

## ¶5 · 215.34–217.7

> [p. 215] Tercio datur salubris doctrina specialiter mundi divitibus annotanda, scilicet quod potencia ministrativa in nomine Domini, que est manus dextra, sit potencie ministrandi in nomine proprio impermixta. Illa enim foret sinistra intencione que totum corpus actuum eciam [p. 216] bonorum de genere, ut dicit Math. VI° capitulo, viciaret. Igitur in nomine Dei absconditi sine fastu seculi declinativo est humiliter ministrandum et tunc pius pater videns vitam tuam in Christo absconditam, reddet tibi. Oportet ergo creaturam in principio operis considerare quod ex natura sua nichil est in comparacione ad superexistenciam Dei sui; ad cuius magnificenciam ostendendam sicut artificem ostendit instrumentum et species, luminosum quicquid fecerit operatur. Talibus enim gratis filiis est merces in eternis legibus reservata, ut dictum est capitulo XIX tercii huius. Sic ergo data lege quod et qualiter divites debent distribuere bona sua, tercio dat legem quibus debeant ministrare. Nam Luc. XIV docet quendam principem phariseorum qui ipsum invitavit ad prandium: Cum, inquit, facis prandium aut cenam, noli vocare amicos tuos neque fratres tuos neque cognatos tuos neque vicinos neque divites, ne forte ipsi reinvitent te et fiat tibi retribucio, sed cum facis convivium, voca pauperes debiles, claudos et cecos, et beatus eris. Si ergo in sociali communicacione bonorum fortune sint iste tres maneries pauperum mundo potentibus preponende, quanto magis in nomine Trinitatis est illis elemosina facienda; quamvis enim isti quinque modi hominum meritorie convivare poterunt propter amiciciam nutriendam, tamen raro aut nunquam hoc evenit nisi peccatur vel in intencione vel in ordine faciendi. Intencione, quando intenditur honor, pompa seculi, lucrum. Sed quis mundo dives non intendit honorem proprium convivando, ut scilicet seculum reputet eum convivam dapiferum, aut quis convivat potentes huius mundi, qui non intendat eis obligacionem ad retribucionem servicii vel alterius comodi temporalis? Et pompam seculi testatur sumptuositas et multiplicitas ferculorum extraneacio lauti ministerii cibariorum et paliata exilaracio ad serviendum seculo in excessu et falsitate verborum, sed non sic Christus (ut patet inferius). Quod si dicis quod mundus hec exigit, dicitur (ut supra) quod ideo, quia inimicus [p. 217] hoc exigit est pocius abnuendum. Ymmo iuxta doctrinam Christi hic omne seculariter dominium possibile foret pocius abstinendum. Sed scio quod Luc. XVI, 14 scribitur: Audientes hec pharisei qui avari erant deriserunt eum. Quanto minus mirandum, si ecclesiastici magis phariseice viscati diviciis audientes nos tenebras viventes difformiter doctrinam magis derideant.

[ENGLISH]

## ¶6 · 217.8–217.16

> [p. 217] Scimus tamen ex fide quod hec doctrina Christi sufficienter instruit singulos christianos quomodo se haberent ad mundi divicias, et cum nullibi docet verbo vel opere ipsas essencialiter acquirendas nec in iudicio repetendas sed propter ipsum distribuendo ipsas pauperibus quoad civile dominium relinquendas, videtur quod nos clerici obligati Christi consiliis non debemus hec temporalia ad taliter dominandum repetere nec in talibus iudiciis active vel passive seculariter occupari.

[ENGLISH]

## ¶7 · 217.17–217.26

> [p. 217] In ista materia est triplex responsio, prima quod nullum mortale peccatum excludit civile dominum, quia aliter heres deficeret a iure hereditario, donatorius a donato, stipendiarius a suo stipendio, legatarius a legato, posito quod sit notorie in mortali; quod leges humanas dissolverit. Ymmo negligencia earum qua non attendunt ad radicem veri dominii que est virtus ipsas argueret et rempublicam nimium perturbaret, cum nemo scit quis iuste possidet quitquam quod occupat nec iudex sciret pro qua parte ferret iustum iudicium.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 213:
2. Cod.: competit. Sui (sic).
---
16. De Civ. Dom. I, 25.

p. 214:
4. Cod.: doctrina plenam poltam.
11. Cod.: intelligitur.
---

p. 215:
18. Cod.: concinibus.
19. Cod.: homini hypocrite.
---
7. Math. VI, 1, 2.
31. Opus Imperfectum. Opp. tom. VI, pag. 816 (ed. Paris. altera).

p. 216:
2. Cod.: sunt fastu.
21, 22. Cod.: pauperum que preponendi.
27. In marg.: Intencione peccatur.
---
11. De Civ. Dom. I, p. 131.
15. Lucae XIV, 12.

p. 217:
6, 7. Hic locus corruptus.
22. Cod.: accedunt.
25, 26. nec—iudicium in marg.
31. Cod.: Armichanus; Corr. sup. lin.
---
31. Ricardi Armachani. De Pauperie Salvatoris lib. IV, cap. III, Wyclif, De Dominio Divino, p. 440 et seqq.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 213: mamis, jpes vel \ oculus tuus scandalisat te, abscide vel erue et proice abs te
p. 214: per manum | per pedem | per oculum | vendere omnia que habet et | dando pauperibus sequi ipsum. | sibi facere amicos de mamona iniquitatis, | cum defecerint | \n eterna tabernacula
p. 215: mamonam iniquitatis, | elemosinam, noh ante te tuba canere sicut yppocrite faciunt michi in synagogis et vicis, ut honorificentur ab | hominibus. Amen dico vobis, receperunt mercedem suam. Te autem faciente elemosinam nesciat sinistra tua quid faciat dextera tua, ut sit elemosina tua in abscondito: | Nec obest, | appropriacioni elemosine quod videtur scd quia ideo fit ut propter inanem gloriam videatur.
p. 216: et tunc piits pater videns vitam tuam | prandium aut | cenam, noli vocare a?nicos tuos neque | fratres tuos neque cognatos tuos neque vicinos neque divites, ne forte ipsi reinvitent le et fiat tibi retribucio, sed cum facis convivium, voca pauperes debiles, claudos | et cecos, et beatus eris.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **15-e** (pp. 204–209): p. 204 *12:*; p. 205 *ipsum*; p. 207 *Job.*
- **16-a** (pp. 209–213): p. 210 *questionibus*
- **16-b** (pp. 213–217): none
