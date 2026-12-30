# Translation brief: civ-dom-2 15-b–15-d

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-15-b.md chunks/civ-dom-2/wyc-civ-dom-2-15-c.md chunks/civ-dom-2/wyc-civ-dom-2-15-d.md` once and fix what it reports.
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

## Glossary (the 1609 rows these chunks use; the full file is GLOSSARY.md)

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
| pars peregrinans; peregrinari | the pilgrim part; to be a pilgrim | Augustine's *peregrinatio* (Ench. 56). Pilot. |
| predestinatus, -i | the predestinate (sg. "a predestinate [person]") | Never "the elect", which is *electi* and gets "the elect". |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| matrix ecclesia | mother church | The local mother church (cathedral or metropolitan); a **C** note at the first occurrence in each chunk, to keep it apart from the church as *mater nostra*. |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | |
| adolescentula | young maiden | Song 1:2, 6:7 (DR "young maidens"). Ruled 2026-10-02. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| exempcio | exemption | |
| expropriacio | renunciation of property | Never "expropriation" (seizure). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| hostia; hostia consecrata | host; consecrated host | |
| calix | chalice | The Douay word (1 Cor. 10:16). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| cognacio (Christi cum membris) | kinship | With those who do the Father's will (Matt 12:50; 314.21–22). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| peregrinacio | pilgrimage | The church's way to the *patria*. |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| provecciores doctores | more advanced doctors | Beside *moderni doctores*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| sanctificacio | sanctification | |
| immolacio | immolation | |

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
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). (3 sites). |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| brachium seculare | the secular arm | (7 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| beneficium ecclesiasticum | ecclesiastical benefice | |
| procurator; procuratrix | proctor | Pollard's word. |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| commercium; commercari | trade; to trade | |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). |
| religiosi | the religious | Members of the orders. |
| claustrales | cloisterers | |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| contribules | countrymen | Lev. 25:17 (DR). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. |
| tyrannisare | tyrannize; play the tyrant | |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| tyrannus | tyrant | |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| conquestus | conquest | |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| rebellio penalis | penal rebellion | The flesh's rebellion as the penalty of sin (Rom 7); a C note at first use. |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| benivolencia / malivolencia | benevolence / ill-will | |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. |
| nomina transcendencia | transcendent names | |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| abdicare / abdicabilis / abdicacio | abdicate / abdicable / abdication | the mark of civil lordship against natural; keep apart from alienare and extraneare (ruled "estrange"). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| ius divinum creatum | created divine law | against the law eternal in God. |
| lex caritatis | the law of charity | recurring; no row yet. |
| appreciari / appreciacio | value / valuing | setting a price on laws; not "appreciate". |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| signanter | pointedly | as earlier chunks; no row. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| respectus; respectivus | relation; relational | |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| fallacia | fallacy | Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| propositio copulativa / disiunctiva | conjunction / disjunction | Not "copulative proposition" (T. p. 365). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| metaphisica | metaphysics | *Inter omnes metaphisicas* → "among all the metaphysics": he counts the doctrine of the church as one (T. p. 368). Pilot. |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. |
| exproprietarii / exproprietarie | the propertyless / without property | The friars who profess to own nothing.; the adverb 2026-10-02 (*Eccl.* 169.6); the adjective (*status exproprietarius*) "propertyless", 2026-10-08 (*Pot. pape* 146.25). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| aggregative | aggregatively | The church taken as an aggregate of its members. |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. |
| ingratitudo | ingratitude | Toward a person. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| compossibilis | compossible | |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| copulative (adv.) | conjunctively | |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. |
| materia prima | prime matter | |
| exinanicio / exinanire / inanicio | emptying / empty | Phil. 2:7 (Douay "emptied himself"); *inanicio* (*Incarn.* 33) the same. |
| minoracio | lowering | |
| regnacio | reigning | |
| humanitus | humanly | |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| universitas creaturarum | the totality of creatures | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| Doctor Subtilis | the Subtle Doctor | Scotus. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| carneus / carnalis | fleshy / carnal | |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| supposibilis | that can be supposited | |
| peiorare / peioracio | make worse / worsening | |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. |
| passionatus | subject to passion | |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| accidentatus | subject to accidents | |
| passibilis | passible | |
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| universitas creata | the created totality | Beside *universitas creaturarum*. |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| exclusiva | the exclusive [proposition] | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| reputacio | estimation | |
| accidens | accident | The category; *accidit* "befalls". |
| habitacio | habitation | |
| figura / figuratum | figure / thing figured | |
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
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| mixtim (bare) | in a mixed way | Beside *predicacio mixtim*. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| epilogus / epilogare | recapitulation / recapitulate | |
| infirmitas (of Christ's flesh) | weakness | |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| figurare | figure | Both senses: to prefigure (the lamb figured Christ) and to shape (*figurare Deum nostrum*), which Wyclif plays on; one English word keeps the pun. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| inprecative | by way of imprecation | The third mode beside *laudative / effective*. |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. |
| mixtum; mixta | mixed body; mixed bodies | The compounds of the elements. |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| extense loquendo | speaking in an extended sense | Cf. *large / stricte loquendo*. |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| figuracio | figuration | Beside *figura / figurare*. |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". |
| inpastare | knead | The grains kneaded into one bread. |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| predicatum infinitum / finitum | infinite / finite predicate | |
| infinicies | infinitely many times | |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| quando (the category) | the when | Beside *ubi* "where". |
| quandalitas | whenness | The abstract of *quando*. |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| ingratus | displeasing (to God) | *Ingratus deo*: unpleasing to God. "Ungrateful" only where a person is ungrateful to someone. |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| mixtim dominantes | those exercising lordship in a mixed way | the greater part of the church, civil and evangelical at once; the mixtim (bare) row covers the adverb. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| predari / depredacio / predatum | plunder / plundering / what is plundered | kept apart from rapere / rapina (rob / robbery) and predo (robber), all three in one argument. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| tyrannis | tyranny | the noun beside the ruled tyrannus and tyrannisare. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| portancitas | burden-bearing | non-classical; the ass and camel figure. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| inpertinens | irrelevant | recurring in the argument on succession and dignity. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. |
| animacio | animation | the giving of animal life in generation. |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| accidens respectivum | relative accident | right, merit, sin as relative accidents identical in number by time, matter, or both; beside the ruled accidens absolutum. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| nobilitas / ignobilitas / nobilis / ignobilis | nobility / ignobility / noble / ignoble | the chapter's key pair; ignobility kept as a noun for the argument. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| filii populi | sons of the people | children born out of wedlock in English law. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| heredes quoad corpus | heirs as to the body | the fee-tail formula, set by Wyclif against inhabiles quoad Deum. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| malediccio / maledicere | curse / to curse | Wyclif's second sense of excommunication (precans malediccionem); Ps. 108:28 Douay curse. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| proscripcio | proscription | civil death, the outlawing that answers to excommunication. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| domestici | those of the household | taken as the parish clergy among their own people, against the friars; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| nobilis / marca (coins) | noble / mark | a mark is two nobles; C note 43-c n. 3; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| ternarius | threesome | beside quaternarius (the four). |
| ex certa sciencia | of certain knowledge | papal formula; no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| theologus | theologian | recurs as the denominated title; no row. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| ficticie | by a fiction | second-hand marginal adverb, sense uncertain. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| putative (papa) | putatively | beside nominetenus, pope in name only. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| divitas | riches | the noun of dives in Deum / in mundum (riches toward God / toward the world). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| prestare (Rom. 13:6, argued) | lend, Latin kept | as the 1 Tim. 6:17 ruling: Douay pay inside the quoted verse, lend where Wyclif argues from the word. |
| fabrica (Dei) | handiwork | God's made world; no row. |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| baiulus | agent | the Secretum's officer who bears the king's person and decree (baiularent decretum, 54.27); ballivus is bailiff and minister minister. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| exproprietare (exproprietati) | take out of ownership | revenues taken out of the clergy's ownership; beside exproprietarie. |
| conquestor | conqueror | beside the ruled conquestus. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| signare (logical) | designate | naming the subject of an argument. |
| claustraliter | in the cloister | adverb of claustrales. |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| manerium | manor | kept apart from maneries kind. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| facultas (theologica, philosophica) | faculty (of theology, of philosophy) | the university faculty; the third law's term. |
| presentacio / presentare | presentation / present | to a benefice. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| usurpative | by usurpation | the devil lord by usurpation, beside nuncupative. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| luciferinus | luciferine | pattern of Lucifer's pride. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| deus mixtus | a mixed god | the curialists' claim for the pope, turned by Wyclif. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| incarceracio | imprisonment | the subject of the chapter's close; no row. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| in neutris | in neutral things | things neither commanded nor forbidden by God. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. |
| dotator | endower | the agent of dotacio endowment. |
| circumpalpitare | flutter about | of seduced seculars. |
| facula | kindling (little torch) | the fuel temporal goods give the flame of greed. |
| carnifex | butcher | the warrior who kills without authority. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| precepta neutra | neutral precepts | under the in neutris row. |
| sinistra bona | the left-hand goods | riches (Prov. 3:16). |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| subtilizacio | refinement | beside variacio, the added rites. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| comitiva | company | the honest company an alleged apostate keeps. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| vitulamina | slips | Wis. 4:3 (Douay bastard slips), the orders as grafts on the holy root. |
| plantaria | plantings | recurring figure of growth. |
| libertas merendi | liberty of meriting | what the vow of obedience takes away. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| palliator | cloaker | by the palliacio row. |
| binarius | pair | the friars going two by two. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| figuracio | figuration | Augustine's per figuracionem, beside figura. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| sanguisuga | horseleech | Douay, Prov. 30:15. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| assimilacio | assimilation | Christ every kind of men in his members by assimilation. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| incarcerati in claustro | imprisoned in the cloister | beside claustrales, of doctors bound by human traditions. |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| respectus (genera respectuum) | respects (kinds of respects) | the seven categories beside substance, quantity and quality. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| oracio dominica | the Lord's prayer | fixed phrase. |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. |
| status exproprietarius | the propertyless state | under the exproprietarii row. |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| fallacia figure diccionis / fallacia accidentis | the fallacy of figure of speech / the fallacy of accident | Aristotle's two fallacies; under the fallacia row. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| figurancia | figuring | the act of figuring, kept apart from figura (its row) and figuracio (its row). |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| rima (rime doctorum) | chinks | the doctors' weak places, palliantur; rhymes possible (C note). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| binarius | pair | Wyclif's mendax binarius on the doubled signa of Ps. 73:4. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| quinarium | the five | the five signings of the cross over hostiam puram … in the canon. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| desperatus (desperate substancie) | disparate | of kinds that cannot be one; not despaired. |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| percuntacio | question | Arnulf's five questions. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| signum patens | open seal | sub signo patente sui capitanei: the head of the order's sealed answer, as letters patent; kept apart from the signum row (sign). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. |
| mundo divites (plural) | those rich to the world | plural of the ruled mundo dives. |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| oculus simplex / oculo simplici | a single eye / with a single eye | Matt. 6:22 Douay; the condition of a lawful taking-away. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| mors vie | the death of the way | bodily death, by the via row. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| status innocencie | the state of innocence | recurring; untagged. |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| mundo pauper | poor to the world | the pair of the mundo-dives row. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| figulus | potter | the pun with fingere. |
| natus in utero | born in the womb | Wyclif's phrase for Christ before his birth. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| conregnacio / conregnans | co-reigning / one reigning with | no row. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| claustralis (singular noun) | cloisterer | beside the claustrales row. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| desperati | men past hope | not the logicians' desperatus (disparate). |
| testificacio (gracie) | testimony | the three signs of grace. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| mixtim (of rich and poor, *Civ. dom.* III) | mixedly | the third way of saying rich and poor. Elsewhere the mixtim (bare) row, "in a mixed way". |
| paupertas habitualis | habitual poverty | the five degrees. |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| paupertas vie | the poverty of the way | poverty in the state of wayfaring, against perfect poverty in patria; via/patria rows. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| fallacia consequentis | the fallacy of the consequent | beside fallacia accidentis (its row). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| binarius (infamis) | the number two | numerical sense, with infamis by its row (disreputable). |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| inpressiones | impressions | the meteorological impressions of Aristotle's Meteorology. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| summus modus | the supreme mode | Augustine; the pun with ad modum respicit wants one word. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| pure clericus | purely a cleric | the defining adverb of the chapter. |
| coronati | the crowned | the tonsured, who wear the clerical crown. |
| inmiscacio | entanglement | of clerics with the world. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| conquirere | acquire | kept apart from conquestus (conquest); no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| abdicacio civilitatis | abdication of civil standing | by the abdicacio and civilitas rows, beside renuncciacio civilitatis; untagged as a phrase. |
| coniuges (in Clement's letter) | spouses | the community of spouses in the canon Dilectissimis; no row. |
| ingratus (of God) | ungracious | Deus ingratus et inprovidus; the ingratus row (displeasing to God) cannot stand with God as subject; G note. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| expropriare (expropriata) | expropriated | quoad civilitatem expropriata, beside the expropriacio row (renunciation of property); no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| septenarium | the set of seven | the seven things left in Mark 10:29, beside the octonarius row (set of eight). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| prestatarius | borrower (under the prestarius row) | tanquam Dei prestatarius; a longer form of prestarius; tagged prestarius. |
| voluntas exproprietaria | propertyless will | Augustine's will to give up the church's estates; tagged under exproprietarii. |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| muliebre consorcium | the company of women | the clergy's celibacy. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| facultates (ecclesie) | resources | the church's means; the facultas rows are the university faculty. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| prestacio; prestitor; prestitum | lending; lender; the thing lent | the family of the prestare row. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| placitum | plea, pleading | the noun beside the placitare row. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| status medius clericalis | the middle clerical state | between innocence and blessedness. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| locacio | letting | the noun of the locare row. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| moles | bulk | lordship not great by bulk nor intensively. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| exproprietas (civilis) | civil propertylessness | the noun beside the exproprietarii row; set against proprietas civilis. |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| luxuria | lechery | set against avaricia throughout ¶¶6–9. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| duplices legiste | double legists | after vir duplex a double man. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| inpossessionatus | possessioned (in- intensive, put in possession) | the second fox is the endowed clergy; not privative, cf. the inpropriare row. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| scolasticus | the schoolman | untagged; recurs as a type. |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| mors civilis (as execution) | civil death | the row's civil death, here death inflicted by the civil power; flag whether the row should be CONTEXTUAL. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| deteriorare | worsen | kept apart from peiorare make worse, beside the deterioracio row. |
| ydoneus | fit | the pair of the inydoneus row (unfit). |
| inpertinens (nobis) | does not belong to us | the irrelevant row does not fit forgiveness that is God's. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| milites sive comites | knights or companions | Bede's thegns and gesiths; milites by its row. |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| expropriacio | expropriation | giving up ownership; beside propriacio and the canonists' appropriacio. |
| corona (clericalis) | crown | the tonsure; one word through the sign passage. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| votum providum / improvidum | provident / improvident vow | Wyclif's division. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| inperticio / inpertiri | imparting / impart | the distribution of goods. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| filius predestinacionis | son of predestination | beside filius adopcionis. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| racio venie | the ground of forgiveness | by the racio meriti row. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| gravedo (peccati) | gravity | of hearts and bodies, weight tending down, "heaviness" (*Sept. don.* 219.4, C note); with gravis graver; of a person (24-m 558.37) weightier, C note. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| ydoneitas | suitability | kept apart from habilitas fitness (its row). |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| gratificare (ad denarium) | favour (make pleasing) | the householder does not favour the idlers with the penny; C note. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| privacio | privation | scholastic term; carencia stays lack. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| peccabilitas | peccability | beside the pronitas row. |
| gula | gluttony | capital sin; castrimargia keeps gluttony of the belly. |
| luxuria spiritualis | spiritual lechery | the soul's fornication with the devil; under the luxuria row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| concupiscibilis | the concupiscible [power] | faculty psychology. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| recreacio | re-creation | redemption as a second creation, beside creacio. |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| pure homo | mere man | as pure clericus purely a cleric. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| filius regni / filius dyaboli / filii gehenne / filii amicicie | son of the kingdom / son of the devil / sons of Gehenna / sons of friendship | recurring set beside filius predestinacionis. |
| pura creatura | a mere creature | beside purus homo mere man. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| ira | anger | the iracundia row (wrath) says kept apart from ira; ira has no row. |
| legata / legare | legacies / bequeath | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| carnalis copula (clericorum) | carnal union | the marriage of clerics (19-b); no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| manus mortua | the dead hand | mortmain; the note gives the legal word. |
| abdicator | renouncer | agent noun of abdicare; abdicator is not natural English. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| suspensive | by hanging | or by suspension; C note. |
| concutere (clergy) | do grave violence to | Douay's word at Luke 3:14 turned against kings. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| arbitrium (suum) | decision | not liberum arbitrium free choice. |
| supple | supply | the commentator's direction to add words. |
| libertus | freedman | Roman law, then of every creature before God. |
| potestas revocativa | power of revoking | the lords' reserved power over endowments. |
| in dominico | in demesne | held in one's own hands. |
| accio (competit accio) | action (an action lies) | legal sense; not accio the category. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| sacerdotes causa conquestus | priests the cause of a conquest | recurring argument from the Chaldeans. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| gula (the organ) | gullet | not the capital sin; C note. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| dissimulare (servire) | make a pretence of | beside dissimulacio (peccati) overlooking; C note n. 12. |
| signa (equivoca) | terms | neither signum sign nor signa stages. |
| tenuacio, perforacio, spissare (fidei) | thinning, piercing-through, thicken | the shield figure. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| reductivus (ecclesie ad statum) | which leads back | adjective of the lords' and preachers' work of reform. |
| prima veritas | the first truth | of Christ. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| conministratorius | that ministers together | of the taking-away; T note n. 18. |
| clerici duplices | double clerics | beside duplices legiste. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| sensibiles (men troubled in logic) | men given to the senses | not perceptible; beside proprietarii sensibiles. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| regnicole (sui) | inhabitants of his kingdom | the regnicole row, singular kingdom. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| absit hec, nisi | far be these things, unless | C note. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| fabrica (ecclesie) | fabric | the building fund, fourth portion; not handiwork. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| signative (sanctus) | by way of sign | with subjectively and by way of effect; the row's significatively is of predication. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| incestus spiritualis | spiritual incest | sin with one bound by spiritual kinship or vow. |
| deprehendere / deprehensio | find, find out, being found out | the condition of the canon Si papa. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| instans (particularis ecclesia) | in need | obscure. |
| gradus (heretici) | degrees | stages in heresy. |
| ius commissivum | a right that is committed | by God's commission. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| conventualis (ecclesia) | conventual church | of a religious house. |
| species specialissime | the most special species | logicians' term, of faults. |
| privacio activa / passiva | active / passive privation | God's depriving and the sinner's being deprived. |
| resistere contrario | resist one's contrary | natural power, the ground of the lords' power. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| sollicitudo laudabilis / tollerabilis / vituperabilis | praiseworthy / tolerable / censurable solicitude | censurable kept apart from culpabilis blameworthy. |
| declinare (forum; a rectitudine) | turn aside from | one word for the play. |
| institucio primaria / cesarea | first / caesarean institution | by the institucio Cesaris row. |
| interpellacio, interpellatus (for interpol-) | interruption, interrupted | spelling of the interpolatus row, of breaks in an act. |
| sabbatismus | sabbath-rest | Douay a day of rest, given in the note. |
| mediocres | men of the middling sort | against eroyci; beside mediocritas the mean. |
| effectualis retribucio | effectual requital | good returned to enemies in deed. |
| exemplans conformitas | exemplary conformity | of deed to word. |
| duplicitas (vestium) | doubleness | the two coats and the double life; the duplicitas doctrine row extended. |
| composiciones ordinum | compositions of orders | the putting together of orders. |
| lex cesarea (neutral) | caesarean law | the approved law of Caesar; the row calls the term pejorative, C note. |
| clericus cesareus | caesarean cleric | as the prelatus / sacerdos cesarius row; glossed as a half-cleric. |
| iusticie complecio | the fulfilment of justice | kept apart from iusticie complementum, the full measure of justice. |
| persequens, persecutus (at law) | the one who pursues, the one pursued | with the persecucio (lawsuit) row. |
| pars activa / pars adversa | the acting party / the adverse party | the two sides of a suit. |
| affeccio proprietarii | the affection of a proprietor | beside affeccio proprietaria. |
| iudicium seculare / spirituale / mixtim | secular / spiritual / mixed judgement | division of practical judgement. |
| iudicium privatum / publicum | private / public judgement | the keys, and fraternal correction. |
| virtualis (theriac) | powerful | our emendation of ritualis; the virtualiter row does not fit a remedy. |
| retribucio accidentalis | accidental requital | beside premium accidentale, accidental reward. |
| contemptibilis (1 Cor. 6:4) | contemptible; most despised inside the verse | the comment turns on the bare word. |
| intrinseci / extrinseci | insiders / outsiders | members of the church and those without. |
| status divinus | the divine state | the apostolic state of the church, against dotacio. |
| primus / secundus / summus gradus renunciandi | first, second, highest degree of renouncing | not the gradus of office. |
| alternare (in ministerio) | alternate | Paul's turning from work to work. |
| iudicium consilii / secundum iudicium | the judgement of counsel / the second judgement | counsel and commandment as two sentences of one judge. |
| lex intrinseca | a law of their own within | with intrinseci insiders. |
| ministracio communicativa | sharing ministering | with dominium communicativum. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| coniuracio | conspiracy | the third of the devil's meanders, in malo sub apparencia boni coniuracio. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| coniugacio | coupling | the pairing of the horseleech's daughters; the earthly marriage to perpetual temporal goods, beside dotari and dotes. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| solempnisare | solemnize | the disciples of Antichrist make a solemn thing of the blasphemers' teaching. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| patencia | plainness | the plainness of the danger; A potenciam. |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. |
| facultas (si detur ydoneitas et facultas) | opportunity | not the faculty row; a CONTEXTUAL flag on facultas may be wanted. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| conciliarius | counsellor | friars as counsellors of the lords; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| societas | fellowship | of king, lords and people once the patrimony is in lay hands; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| persona collecta / globata / conglobata | the collective person / the person massed together | the order as one aggregate person; beside the aggregatus row (aggregate person). |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| carnaliter | carnally | a mode adverb beside the ruled substancialiter and corporaliter; one word. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| inprecari (inprecandum) | pray for | the verb of the seven inprecaciones at p. 270; one rendering wanted before ch. 18. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| aqua benedicta | holy water | recurs through ch. 17; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| baiulus (aque benedicte) | bearer | the baiulus row (agent, the Secretum's officer) does not fit; CONTEXTUAL flag wanted. |
| baiulacio | carrying | noun beside baiulus; no row. |
| inprecacio | petition | the seven petitions for the realm (the card's word); not imprecation. |
| proceres | great men | kept apart from the magnates row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| lapsus cesareus | the caesarean fall | the church's fall by the caesarean endowment, beside tradicio cesarea; no row. |
| mamona | mammon | Luke 16:9 (Douay); only mammonicus has a row. |
| iudaysmus / saracismus | Judaism / Saracenism | beside the Christianismus row; no row. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| falsi fratres | false brethren | beside pseudofratres (false friars) in one list; 2 Cor. 11:26, Douay; G note. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| cruciata | crusade | Despenser's, 1383; no row. |
| coniurator | conjurer | one who conjures by holy names; not coniuracio conspiracy. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| figura (of a habit or the host) | shape | not figure, the thing prefigured. |
| illator | bringer-in | one who brings something in upon others; echoes introducti. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| binarius conventuum | pair of convents | the two companies of thirteen vices; the binarius pair row, not the number two. |
| pietas (against Douay godliness) | piety | the comment turns on what is owed to a mother; G note. |
| societas fraterna | friarly fellowship | pun on frater; G note. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| signum claustrale | sign of the cloister | feigned perceptible sign beside the dress. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| concomitancia mulierum | company of women | not the eucharistic concomitancia concomitance. |
| appetere | crave | kept apart from affectare desire. |
| propinare | give to drink | the poisoned cup. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| exprobratorius | reproachful | Jude's eight words. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| increpare in confuso | rebuke in an indistinct way | under confuse / confusus. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| accusacio confusa | indistinct accusation | against a man named. |
| immunis, immunitas (a crimine) | free, freedom | not immunity. |
| scolaris | scholar | apart from scolasticus the schoolman. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| mensura (of a rule) | measure | the word the ten arguments turn on; the row is only Wis. 11:21. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| partes extensive | extensive parts | pair of the partes intensive row. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| claustralis (adjective, status claustralis) | of the cloister | adjective beside the noun rows. |
| promotiva, retractiva | things that move forward, things that draw back | of helps to good and from evil; no row. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| neutri (homines) | men of neither side | belonging to neither pope; not the neutra row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| excitare | rouse | kept apart from irritare stir up (575.3). |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| renuere | reject | as renuendus rejected in De dissensione paparum 573.3. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| magnificencia (inanis) | magnificence | no row. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| domesticus (adjective, of Christ) | familiar | at home with his own; the domestici row (those of the household) does not fit; C note. |
| domesticitas | familiarity | noun of the same; shares its English with familiaritas. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| pars numeralis | numerical part | an aliquot part in ch. 3, any countable part in ch. 4; C note. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| philomanticus | philomantic | adjective of the philomancia row. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| odium philomanticum | philomantic hatred | no row. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| nunciative | by way of announcement | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| putativus (pater) | putative | beside the putative row; the play with reputari. |
| in articulo (capcionis) | at the point of | beside in necessitatis articulo. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| mendaciter | lyingly | no row. |
| plantacio | planting | Douay plant inside Matt. 15:13; plantaria has plantings. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| pater mendacii | father of lies | John 8:44; no row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| fabrica (hominum) | handiwork | as the fabrica (Dei) row, here of idols. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| modus et medium | manner and means | the pair the answer turns on; medium is means throughout ch. 7, not the middle term or the mean. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| specificacio | specification | no row. |
| domesticari | be tamed | beside domestici, of the household (370.28); no row. |
| gratitudo (religionis Cristi) | gratitude | the row has kindness received; here the pair of ingratitudo; G note. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| coniurare (tales dyabolicos) | conjure | verb of the coniurator row. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| quaternarius mendax | this lying four | the four sects as one; the quaternarius row extended from number exegesis. |
| gravedo (pene) | heaviness | of penalty, not of sin; the row allows both. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| exteri | outsiders | those outside the order who defend it; T note. |
| placide | pleasingly | so as to please; C note. |
| impossibilire | make impossible | rare verb. |
| obediencia resistiva | resistive obedience | obeying God by withstanding a superior; the card's rendering, no row; tagged on "obedience" only. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| sub non gradu | below any degree | literally under no degree; C note. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| coniuracio (dyaboli, armorum) | conjuration | with coniurator conjurer, against the coniuracio conspiracy row; untagged; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| virtutes theologicas | the theological virtues | faith, hope and charity; no row. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. |
| miraculum | miracle | kept apart from mirabile wonder (251.2). |
| opera viva, vivacia | living works | against dead signs; no row. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| communis opinio | the common opinion | set against the faith; by the opinio row. |
| superaltare | portable altar | no row. |
| coniuracio (with the holy name) | conjuring | beside the coniurator conjurer row; not the coniuracio conspiracy row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| nostrates | our countrymen | no row. |
| ingratus (Christ's soul, to God) | ungrateful | by the exception in the ingratus row; note 6. |
| seminarium (dissensionis) | seed-bed | no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| mundi divites | the rich of the world | beside mundo divites rich to the world. |
| conglobatim; conglobatus (of young men) | in a mass; massed together | by the conglobata row. |
| brachium militare | the military arm | beside brachium seculare. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| coniunccio (planetarum) | conjunction | astronomical; no row; C note, not eclipse. |
| manus viva | the living hand | pair of manus mortua the dead hand. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| irritare (votum) | annul | law of vows, Num. 30; no row. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| facula (a dyabolo preparata) | little torch | the counterfeit of the fiery tongues; the row gives kindling (little torch). |
| figuralis (dogma) | figural | adjective beside the figuraliter row. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| philomancia | philomancy | love-magic (*De contrarietate duorum dominorum* ch. 2, *Pol. Works* II, 700); beside nigromancia necromancy. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| extremum (relacionis) | extreme | either of the two terms of the espousal. |
| natura terna | threefold nature | memory, reason, will; beside terna generacio. |
| cognatorum coniugacio, coniugium | marrying, marriage of kindred | the coniugacio row has coupling, for the horseleech's daughters. |
| legittimus (heres) | legitimate | no row. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| sinceritas, sincere (obligacionis) | sincerity, sincerely | unmixed with any other bond; no row. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| raciones vivaces | lively reasons | no row. |
| clamosa vox, clamor (egencie) | clamorous voice, outcry | beside declamativus by outcry; no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| gratis (offendere) | wantonly | without cause; C note. |
| in mortis articulo | at the point of death | by the in necessitatis articulo row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| suscitator (bellorum) | stirrer up | no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| subtiliare (partes, fideles) | refine | third shade of the CONTEXTUAL row: make fine by dividing; C note. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| conversacio | manner of life | "conversation". |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| redempcio temporalium | redemption of the temporal goods | Chapters buying back seized goods. |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| redempcio (of a sentence) | redemption | Buying off a penalty; kept apart from *redempcio temporalium*. C note at first use. |
| signa (of an argument) | stages | |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| habitus fidei | habit of faith | |
| pars quantitativa | quantitative part | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| falsarius | falsifier | The opponent's epithet. |
| species specialissima | most special species | |
| unum per accidens | one by accident | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| rectiloqui | those who speak correctly | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| signaculum | seal | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| copia / habundancia | plenty / abundance | |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| palliacio; palliare | cloaking; to cloak | |
| potestas iudiciaria | judicial power | |
| premium accidentale | accidental reward | |
| venia | forgiveness | Kept apart from *condonacio* "pardon". |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| religiositas | religiousness | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| primogenitura | primogeniture | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| maneries | kind | |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| suppeditacio (temporalium) | treading (temporal goods) underfoot | |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| neutra | neutral things | Things neither commanded nor forbidden (obedience *in neutris*). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". |
| preternecessarius | beyond necessity | |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| episcopus Nullatensis | a bishop "of Nowhere" | |
| demereri | to demerit | |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| interludium | interlude | |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| procuratorium | proctor's mandate | |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| provisio (papal) | provision | |
| proventus | proceeds | Kept apart from *redditus* "revenues". |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| gravandi | those to be charged | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| postponere | set aside | "put after". |
| recitare | recite | To report, rehearse. |
| feria | day of the week | *feria septima* "the seventh day of the week". |
| cognacio (family) | kindred | Seth's line apart from Cain's; kept apart from *cognacio* "kinship" (with Christ). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". |
| rima | chink | Wyclif's figure for a loophole. |
| sollempnior (of doctors) | more eminent | The medieval sense of *sollempnis*; not "more solemn". |
| sollempnius (of teaching) | more eminently / more eminent | Extends the *sollempnior* row; not "more solemnly". |
| salubriter | wholesomely | |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| melioracio | betterment | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| septipedalis; septipedalitas | seven feet long; seven-foot length | |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| indignificare | make unworthy | |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| signum materiale | material sign | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 15-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-15-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-15-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "192.6–196.28"
divisions: "cap. 15 (heading 'CAPITULUM DECIMUMQUINTUM.' at 188.0); part 2 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1388 words; 1387 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n199–n203 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 15, part 2: [TITLE]

## ¶1 · 192.6–193.2

> [p. 192] Sed quia potest esse ambiguum ad quem sensum renunciacio debet capi, cum renunciare idem sit quod renuere vel iterum nunciare exponit egregie Augustinus illud verbum: Omnia, inquit, hec septem que christianus odire precipitur eius propria sunt que plurimum implicant et impediunt ad obtinenda non ista propria temporaliter transitura, sed in eternum mansura communia. Est ergo sentencia huius sancti quod ille renunciat istis bonis qui postponit esse civilis proprietarius eorundem, plus amando quod sint communia quam quod sint sibi propria. Quo, inquit, tibi nunc quedam mulier mater est, hoc ipso utique non est michi. Quapropter hoc temporale et transitorium est. Jam vides quod te concepit in utero, quod te gestavit, quod peperit. Quod autem soror in Christo est et tibi et michi et omnibus quibus una celestis hereditas, et pater et deus et frater Christus communiter in eadem caritatis societate promittitur: Hec eterna sunt et nulla labe temporis deterguntur; hec, inquit, tanto firmius tenenda sperantur, quanto minus privato sed communi pocius iure obtinenda predicantur. Et valet multum ad intelligenciam dictorum huius sancti notare sentenciam dictam superius capitulo... tercii huius, quomodo bona communi sunt bonis privatis pociora et per consequens amplius diligenda. Quod, inquit Augustinus, mater tua soror est omnium, quorum pater est Deus, mater ecclesia nullum impedit, quia omnibus in domo Domini sit commune, dum private et temporales neccessitates non sunt amande nisi in ordine ad communia pocius diligenda. Et talis postposicio in ordine diligendi est eorum renuncciacio. In anima sua, inquit Augustinus, oportet quod homo privatum affectum oderit, ut quod valde animet corpus suum, quia indubie temporale est, ideo diligat in ea communem societatem, quia illam qua dictum est Act. IV, 32: Erat illis cor unum et anima una. Sic, inquit, anima tua non est propria, sed omnium fratrum, quorum et omnes anime tue sunt, vel pocius [p. 193] quorum anime cum tua non sunt anime, sed anima una Christi unica, quam Psalmista de manu canis orat eripere.

[ENGLISH]

## ¶2 · 193.3–193.27

> [p. 193] Et patet ex dictis XLIII capitulo huius tercii quomodo verum est de virtute sermonis, quod credencium in Christum est hec anima, quecunque demonstretur, cum omnium illorum sunt omnia bona mundi communia. Quod autem mater ecclesia sit prestancior tam matre privata quam reliquis, ad sensum expositum propter Christum, probat Augustinus subtiliter ex scriptura: Mater, inquit, ecclesia mater est eciam matris tue, hec nos de Christo concepit. Hec nos martirum sanguine parturivit, hec in sempiternam lucem peperit, hec lacte fidei nutrivit cibosque maiores preparans quos adhuc parvuli et sine dentibus vagientes gustare non prevalentes, in celestem patriam preservavit, hec operibus manuum suarum negocians omnes eius domesticos investivit, et cum hec mater toto orbe diffusa tam variis multiplicibusque errorum infestacionibus agitatur, ut abortivi iam filii eius adversus eam infrenes armis belligerare non dubitent. Et hec Augustini intelligenti metaphysicam scripture et ordinem matris carnalis secundum septem gradus quibus alludit matri ecclesie sunt de virtute sermonis vera et pio theologo annotanda; per hec enim patere potest quomodo relinquens hec temporalia propter Christum acceperit centuplum in hoc mundo, ut exponitur capitulo VII huius tercii, et tangitur V huius fine capituli.

[ENGLISH]

## ¶3 · 193.28–194.4

> [p. 193] Patet eciam quomodo tota pena quam hec mater patitur est ex ignavia et torpore membrorum principalium que gremio continet, que ex affeccione privata vocata civili ad temporalia refrigescent, pro fovendis parvulis sunt minus ydonea. Non enim si renuncciarent temporalibus propter Christum, plecterent filios infirmos morte carnali propter civilem libidinem dominandi. Sed heu superiores in facie ecclesie non concipiunt vel pariunt spirituali semine verbi Dei, nec calore caritatis non querentis propria accenduntur sed incestuosa copula carnaliter procreantes liberis suis et amicis carnalibus provident secundum tradiciones proprias dimissis veri [p. 194] domini sermonibus et exemplis ab inferioribus membris Christi rapiunt eciam vite necessaria, ubi prelati primitive solebant pro subditis ex caritatis magnitudine se ipsos impendere.

[ENGLISH]

## ¶4 · 194.5–194.14

> [p. 194] Unde in confirmacione predicte sentencie notat Augustinus quomodo imperator ac magister celestis dominus Jesus Christus, cum nunciaretur ei de matre carnali agenti celestia materno nomine quod ei privatum propriumque fuerat postponendo renuncciaverat, quia terrenum erat ac transitorium respectu cognacionis celestis perpetue, patet Matth. XII, 48: Extendens manus super discipulos ait: Quicunque fecerit voluntatem patris mei qui in celis est, ipse meus frater, soror et mater est; nam ordinata caritas proponit maiora minoribus.

[ENGLISH]

## ¶5 · 194.15–195.7

> [p. 194] Et patet ultimo per modum epilogi quod renuncciacio temporalium non requirit sed pocius inpugnat eorum carenciam quin pocius excludit eorum proprietariam ac civilem custodiam. Unde non oportet quod renunccians ewangelice istis bonis sit religiosus habitu et actu hominum reputatus sed oportet quod sit contemplativus de religione Christi ad minimum non acceptans temporalia nisi de quanto promovent ad eius ministeria. Unde Augustinus in De Questionibus veteris et nove legis capitulo LXXIX: Quicunque hic habet facultates suas ut spem in illis non habeat procul dubio Christum sequitur. In istis tamen sequelis sunt in religione christiana gradus multiplices. Ille autem gradum superiorem occupat sive claustralis sive conversans in seculo qui maiori rutilat caritate. Ille eciam renuncciat temporalibus, licet civiliter conversetur in seculo, qui plus amat quod sint bona ecclesie communicanda indigentibus in necessitatis tempore quam quod sint sibi propria. Sed ab ista renuncciacione infima oportet quod transeat saltem in fine vite ad istam et supremam; ideo quod multi vivunt seculariter excedentes regulas caritatis in vita sensibili et inperfecta plus amantes bonum privatum quam bonum publicum non reddit eos laudabiles. Sed si post hanc vitam miseram vel inperfectam activam consumaret in vita contemplativa spretis hiis temporalibus renuncciando iuri humano [p. 195] et proprietati temporalium non coacte sed sponte cum proposito non inmiscendi se cum mundo, licet facultas suppeteret: ex hoc, inquam, sunt laudandi, quia finaliter premiandi. Et per istum modum oportet christianum facere si debeat esse Christi discipulus, quia sine illo non potest conregnare cum ipso; cum aliter decidit plus affectus temporalibus quam Deo suo.

[ENGLISH]

## ¶6 · 195.8–195.29

> [p. 195] Ex istis colligitur cum vix ullum secularem reperies qui nichil credit istam sentenciam; patet cum dictis capitulo... tercii huius, quam periculosum est civiliter dominari, qui enim nutritus est in falsis mundi principiis, ut patet de quatuor legibus diabolicis... capitulo recitatis, et preter hec continuat in spe sollicita temporalium, circa que tota conversacio occupatur, raro vel nunquam ad Christum convertitur in extremis. Ideo necessarium et salubre consilium foret non tardare converti ad Dominum, ut dicitur Ecclesiastici V, 8, quia Proverb. XXII, 6: Adolescens iuxta viam suam graditur et cum senuerit, non recedet ab ea. Verumtamen possibile est mundo divitem ascendere ad renunciacionem ewangelicam sed tunc oportet secundum exposicionem Gregorii rege veniente ad iudicium cum viginti millibus adhuc agente in mortem et iudicium propter penitenciam deferente legacionem pretermittere scilicet habundanciam interne contricionis, externe operacionis, sincere intencionis et devote oracionis. Iste quidem quaternarius legatorum optime placat Deum, et tunc rogat pacem, quando dimissa cura seculi caritatem in Dei confidencia simpliciter se suspendit.

[ENGLISH]

## ¶7 · 195.30–196.28

> [p. 195] Ulterius conceditur quod episcopi habent leges sufficientes ex scriptura quantum ad temporalia, et sic sane tripliciter potest intelligi legem vocatam civilem esse legi Dei contrariam; primo in hoc quod revocat ad sui studium eciam clericos qui legi Dei intenderent, secundo in hoc quod excitat ad cupidinem temporalium eciam eos qui civilitatem temporalium abdicarent, et tercio in hoc quod dimittendo caritatis principium nutriat ecclesiam ex fallacibus mundi principiis eciam eos qui pure secundum legem Domini iudicarent. Et propter istam contrarietatem Dan. II, 34 dicitur quod [p. 196] lapis abscisus de monte sine manibus percussit statuam in pedibus eius ferreis et fictilibus et comminuit eos. Et post ille lapis crevit in montem magnum et implevit universam terram. Quod doctores exponunt concorditer ex sentencia Danielis de quarta monarchia Romanorum: Regnum quartum, inquit Daniel, erit velud ferrum, quomodo ferrum comminuit omnia et domat, sic comminuet et conteret omnia hec. Porro quia vidisti pedum et digitorum testeam partem figuli et partem ferream: regnum divisum erit, quod tamen et de plantario ferri orietur. Istud autem secundum doctores plane figurat divisionem Romani imperii quam inpresenciarum cernimus. Pars testea est civilitas quam ecclesia in multis regnis Romani imperii tamquam in statutis articulis est dotata. Et sicut pars testea de planta ferri orta est, sic civilitas ecclesie a Constantino imperatore pape concessa est. Et sicut prima monarchia fuit aurea, secunda argentee, tercia erea et quarta ferrea, sic processu temporis declinatum est a puritate innocencie ad ritum seculi ampliorem. Et in omnibus istis quatuor monarchiis Babiloniorum, Medorum, Grecorum et Romanorum habuit brachium aliqualiter perfectam et stabilem mixtionem per se sufficientem resistere et invadere adversantes. Quinta vero pars lutea minime constancie non imperfectam specie signat opacitatem maxime fragilem et fetulentam ecclesie, qua fingitur sub pallio caritatis dominancia civilis, sicut figulus opere ignis non ad sonum vel constanciam metallicam fingit lutum.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference Danger of (195.8).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 192:
36. affectum in marg.: In textu: officium.
---

p. 193:
19. Cod.: in servi armis.
20. Cod.: Augustino.
25. Cod.: et hoc mundo.
35. Cod.: feriores.
39. Cod.: verbi. Correxit in marg.
---
3. Ps. XXI, 21.
10. l. c. pag. 870.

p. 194:
2—3. primitive. Adde: ecclesie.
15. Cod.: ultro.
---
23. Aug. Opp. tom. III. App. 75.

p. 195:
---

p. 196:
31. Cod.: lacerat. In marg.: Duplex dominium in clero; ferrum et lutum.
---
6. Dan. II, 40.
36. Dan. II, 43.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 192: et sumptus ad turrim edijicandam et valenciam decem millium adversus regem viginti millium nichil aliud est nisi ut renuncciet unusquisque omnibus que sunt eius. Prelocutio, | superior cum extrema conclusione concordat. | hec septem que christianus odire precipitur eius propria sunt que plurimum impli- | cant et impediunt ad obtinenda non ista propria temporaliter transitura, sed in eternum mansura communia. | tibi nunc quedam mulier mater est, hoc ipso utique non est michi. Quapropter hoc temporale et transitorium est. Jam vides quod te concepit in utero, quod te gestavit, quod peperit. Quod autem soror in Christo est et tibi et michi et omnibus | quibus una celestis hereditas, et pater et deus et frater Christus communiter in eadem caritatis societate pro mittitur: Hec eterna sunt et nulla labe temporis deterguntur; hec, | tanto firmius tenenda sperantur, quanto minus privato sed communi pocius iure obtinenda ib predicantur. | mater tua soror est omnium, quorum | pater est Deus, mater ecclesia nullum impedit, quia omnibus in domo Domini sit commune, dum private et temporales neccessitates non sunt amande nisi in ordine ad commuma pocius | In anima sua, | oportet quod homo privatum affectum oderit, ut quod valde animet corpus suum, quia indubie temporale est, ideo diligat in ea communem societatem, quia illam qua dictum est Act. IV, J2: Erat illis cor unum et anima una. Sic, | anima tua non est propria, sed omnium | fratrum, quorum et omnes anime tue sunt, vel pocius
p. 193: quorum anime cum tua non sunt anime, sed anima una Christi unica, | de manu canis orat eripere. | ecclesia mater est eciam matris tue, hec nos de Christo concepit. Hec nos martirum sanguine parturivit, hec in sempiternam lucem peperit, hec lacte fidei nutrivit cibosque maiores preparans quos adhuc parvuli et sine dentibus vagientes gustare non prevalentes, | et cum hec mater toto orbe diffusa tam variis multipli- | cibusque errorum infestacionibus | agitatur, ut abortivi iam filii eius adversus eam infrenes armis belligerare non
p. 194: materno nomine quod ei privatnm propriumque fuerat postponendo renuncciaverat y quia terrenum erat ac transitorium respectu cognacionis celestis | Extendens manus super discipulos ait: Qiiicunque fecerit voluntatem patris mei qui in celis est, ipse meus frater, soror et mater est; nam ordinata caritas proponit maiora minoribus. | Qiiicunque hic habet facultates suas ut spem in illis non habeat procul dubio Christum
p. 195: non tardare converti ad Dominum, | Adolescens iuxta viam suam | et cum senuerit, non recedet ab ea.
p. 196: lapis abscisus de monte sine manibus percussit statuam in pedibus eius ferreis et fictilibus et comminuit eos. Et | Regnum quartum, | Daniel, erit velud ferrum, quomodo ferrum comminuit omnia et domat, sic comminuet et conteret omnia hec. Porro quia vidisti pedum et digim d torum testeam partem figuli et partem ferream: regnum divisum erit, quod tamenet de plantario ferri orietur. | quod autem vidisti ferrum mixtum teste ex luto, commiscebuntur quidem humano semine;
```

---

## Chunk 15-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-15-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-15-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "196.29–200.39"
divisions: "cap. 15 (heading 'CAPITULUM DECIMUMQUINTUM.' at 188.0); part 3 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1299 words; 1298 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n203–n207 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 15, part 3: [TITLE]

## ¶1 · 196.29–197.3

> [p. 196] Unde composicio duplicis dominii in clericis se ipsos amantibus et questum esse pietatem simulantibus perturbat ecclesiam et pacem lacerat. Nam quanto repugnat humani seminis et divini commixtio tantum repugnat in clerico caritatis et civilitatis dominium; hoc ergo regnum quartum et infimum est debile pedibus propter commixtionem tam dissonam. Ideo sequitur in textu Danielis, quod autem vidisti ferrum mixtum teste ex luto, commiscebuntur quidem humano semine; quod dicit, ex carnalitate istud quartum regnum conmixtum [p. 197] est de vocato clero et laico, sed neutri sunt illi qui non ex sanguinibus neque ex voluntate carnis neque ex voluntate viri sed ex Deo nati sunt.

[ENGLISH]

## ¶2 · 197.4–197.27

> [p. 197] Ex quibus constat regnum Christi, ut patet Joh. I et XVIII. Ideo sequitur in textu Danielis: Sed non adherebunt sibi, sicuti ferrum non potest misceri teste. Nam utraque pars confundit ignoranter et peiorat reliquam. Unde sequitur in textu Danielis: In diebus autem regnorum illorum suscitabit Deus celi regnum, quod in eternum non dissipabitur, et regnum eius alteri populo non tradetur; comminuet et consumet omnia regna hec, et ipsum stabit in eternum. Secundum quod vidisti, quod de monte abscisus est lapis sine manibus et comminuit testam et ferrum et es et argentum et aurum. Istud regnum videtur michi regnum Christi abscisi de patriarchis sine opere propagacionis, de quo regno ipsemet dicit: Johannis XVIII, 36: Regnum meum non est de hoc mundo. Istud regnum fundatur pro statu vie in ewangelica paupertate et concurrebat continue cum istis quatuor regnis. Sed ante diem iudicii lex Christi comminuet ista quinque, incipiendo a clero qui ex conglobata civilitate est fragilis, et in die iudicii cum tradiderit iste lapis patri regnum (de quo I Corinth. XV) stabit in eternum. Ad regem ergo et conversacionem eius, qui regulat illud regnum, debent clerici specialiter attendere, quia secundum propheciam Danielis alteri populo nisi qui illum sequitur non tradetur.

[ENGLISH]

## ¶3 · 197.28–198.15

> [p. 197] Quoad ultimum tactum de tribulacione et penalitate prelatorum ecclesie patet ex dictis IV capitulo huius; per hoc medium oportet regnum ipsum conquirere. Aliter enim non diceret quod qui non baiulat crucem suam et venit post eum, non potest esse eius discipulus, ut expositum est iam proximo ex Luc. XIV capitulo. Unde alias ostendi quod racione peccati originalis est omnis homo necessitatus mori corporaliter, et cum nemo certat legittime in causa Dei cuius vita non sit brevior pro defensione iusticie, nemo est pro certamine premiandus nisi qui patitur mortem propter [p. 198] iusticiam. Et sic quilibet predestinatus potest communiter loquendo dici martyr, et sic oportet omnem salvandum odire animam suam que est vita corporalis propter primam vitam qui est caput martyrum. Ille, inquit, odit animam suam qui postponit amorem racionis secundum quam ipsa anima est sua, hoc est sibi propria, amori racionis communis secundum quam est pars ecclesie et sic de patre suo et quocunque proprio, hoc enim debet fieri cum racio communitatis sit prestancior racione proprietatis; dicit Augustinus, sicut proximo capitulo allegatur. Si autem illud odium ewangelicum assit, tunc non propter affeccionem privatam ad aliquam creaturam consentit odiens opposito legis Christi, cum plus vult quod ecclesia proficiat quam quod ipse habeat privatum bonum non tantum redundans ad utilitatem ecclesie.

[ENGLISH]

## ¶4 · 198.16–198.24

> [p. 198] Ex quo patet quod oportet omnem hominem post lapsum pati tribulacionem. Nam aliter non amaret laborando ad eius emendacionem; quod si per impossibile omnes homines viantes observarent continue caritatem, adhuc oportet observantem caritatem tribulare se ipsum dolore peccati preteriti. Oportet ergo servum Dei aliquid Deo reddere pro beneficiis multipliciter post lapsum quod in statu innocencie non sibi tribueret. Sed non superest quid foret nisi calix voluntarie passionis.

[ENGLISH]

## ¶5 · 198.26–199.8

> [p. 198] Et iste videtur sensus esse Psalm. CXV, 12, 13: Quid retribuam Domino pro omnibus que retribuit michi? Calicem salutaris accipiam et nomen Domini invocabo. Constat quod est calix tribulacionis iuxta illud Matth. XX, 22: Potestis bibere calicem quem ego bibiturus sum? Et dicitur calix metaphorice pro contento quod est placita passio interioris hominis, et secundum mensuram fidei bibitur, ut loquitur Apostolus Rom. XII. Dicitur autem passio calix salutaris, quia in spe salutis eterne propinatur et Messie (qui est salutare supremum) est dictus calix proprius. Unde periti linguarum dicunt quod communiter ubi nos habemus hoc nomen salutare in scriptura, veritas Hebrea habet Christi vel Messie. Ideo signaliter promittit filiis Zebedei Matth. XX, 23: Calicem, [p. 199] inquit, meum bibetis. Ipse enim amator et doctor passus est omni genere passionis. Unde universitas martiriorum, persecucionum vie vel tribulacionum reducta est ad senarium. Vel enim homo est tribulatus in bono naturali corporis vel in bono generis vel in bono fame nominis vel laudis operis vel quarto in bono consolacionis vel quinto in bono mamonis vel sexto in affliccione voluntaria proprie carnis.

[ENGLISH]

## ¶6 · 199.9–199.15

> [p. 199] Primo modo potest homo esse persequutus dupliciter: vel usque ad mortem, in qua persecucione si assint tres condiciones explanate capitulo tercii huius rectificantes martirium, tunc est gloriosum et proprium martyrium. Quod si homo fuerit in corpore persecutus, paratus ad sufferendum mortem cum condicionibus rectificantibus est alius modus martirii.

[ENGLISH]

## ¶7 · 199.16–199.25

> [p. 199] Aliter enim mentiretur Veritas de filiis Zebedei, asserendo quod calicem suum biberent, cum Johannes ewangelista licet fuerit multiplicitur persequutus bibendo poculum letiferum positus in ferventis olei dolium et proscriptus in durum exilium, tamen mortuus est liber a dolore corporis, sicut fuit liber a corrupcione carnis. Quod innuit Veritas. Joh. ultimo dicens Petro: Sic eum volo manere donec veniam; quid ad te? tu me se quere. Non enim dicit Jesus quod Johannes non moritur, cum tempore suo moritur omnis homo.

[ENGLISH]

## ¶8 · 199.26–199.33

> [p. 199] Istis autem duobus modis martirii passus est Christus usque ad summum eius, cum factus obediens usque ad mortem ex summa caritate posuit animam suam pro amicis suis. Que mors fuit eo gravior quo persona immunis nobilior et mors ex propriis fratribus illata gravior in loco patenti et die sollemni in comitiva vili et ignominiosissimo genere martirii. Et ista sex quantum ad intrinseca gravant martirium.

[ENGLISH]

## ¶9 · 199.34–200.9

> [p. 199] Quantum ad intrinseca patet quod fuit extensivum quoad molem, quia per totum corpus continuissimum ac longissimum; quoad tempus, quia ab instanti incarnacionis usque ad instans mortis; et intensissima, quia omnes sensus in vivaci etate et specialiter tactum preoccupavit dolor, cui non est similis ut dicitur Tren. I, 12: Quantum ad gravitatem et immunitatem persone, patet I Pe. 2, [p. 200] quod peccatum non fecit nec inventus est dolus in ore eius, et Hebr. I, 4: Tanto melior angelis effectus, quanto differencius pre illis nomen hereditavit. Ideo dicit consequenter quinto capitulo quod exauditus est pro sua reverencia. Cum ergo ex principiis philosophorum peccatum commissum in graviorem personam est eo gravius et Christus gravedinem pecati molestissime sustinuit, manifestum est quod passio sua racione gravedinis peccati inferencium fuit gravior.

[ENGLISH]

## ¶10 · 200.10–200.22

> [p. 200] Unde quando ter flevit hoc fecit principaliter pro peccato, primo in suscitacione Lazari et dolendo penam mortis in quam homo incidit per peccatum. Joh. XI, 35 scribitur: Et lacrimatus est Jesus; secundo videns civitatem Jerusalem peccati maximi puniendam flevit super eam, ut testatur ewangelium, Luce XIX, 41; et tercio in diebus carnis sue preces supplices fudit ad Deum quo posset eum salvum facere a morte, cum clamore valido et lacrimis offerens exauditus est pro sua reverencia, ut dicit apostolus Heb. V. Prima lacrimacio fuit propter personam, secundus fletus propter civitatem et tercia lacrimacio propter communitatem, sicut et utrobique passus est propter matrem ecclesiam.

[ENGLISH]

## ¶11 · 200.23–200.28

> [p. 200] Ex isto patet gravedo mortis Christi racione ingratitudinis sui generis, cui adeo benefecit. Exhinc enim est peccatum gravius et per consequens dolor maior propter malum amplius. Unde Ps. LXVIII, 9 dicitur: Extraneus factus sum fratribus meis, et Psalm. LIX, 13: Si inimicus meus maledixisset michi, sustinuissem utique.

[ENGLISH]

## ¶12 · 200.29–200.39

> [p. 200] Quantum ad locum et tempus patet quod extra portam in monte Calvarie passus est, ut patet Luc. XXIII, ubi creditur fetorem fuisse cadaverum, sicut fuit introeuntibus patens spectaculum. Tempus autem fuit penale, cum fuit vigilia sancti sabbati in quo fuit maior concursus populi Judayci propter solempnitatem precipuam festi Pasche; fuit autem passio feria sexta, die et hora qua Adam peccavit in medio temporis peregrinacionis ecclesie, sicut Adam peccavit in medio diei et temporis status innocencie, quod fuit tempus stacionis in paradiso, et ideo Christus continue tenuit medium.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 196:
31. Cod.: lacerat. In marg.: Duplex dominium in clero; ferrum et lutum.
---
6. Dan. II, 40.
36. Dan. II, 43.

p. 197:
17. Johannis in marg.
29. Cod.: ex dicendis.
34. In marg.: Pati oportet.
---
1. Joh. I, 13.
8. Ibid. 44, 45.
33. Lucae XIV, 27.

p. 198:
14. Cod.: quam ecclesia.
---
5. Cf. Augustini ad Laetum Ep. CCXLIII (loosely quoted).

p. 199:
16. Cod.: Aller.
---
22. Joh. XXI, 21.

p. 200:
23. Creditur in marg. In textu: scribitur.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 196: lapis abscisus de monte sine manibus percussit statuam in pedibus eius ferreis et fictilibus et comminuit eos. Et | Regnum quartum, | Daniel, erit velud ferrum, quomodo ferrum comminuit omnia et domat, sic comminuet et conteret omnia hec. Porro quia vidisti pedum et digim d torum testeam partem figuli et partem ferream: regnum divisum erit, quod tamenet de plantario ferri orietur. | quod autem vidisti ferrum mixtum teste ex luto, commiscebuntur quidem humano semine;
p. 197: qui non ex sangyhtibus neque ex voluntate camis neque ex voluntate viri sed ex Deo nati sunt. | Sed non ad- | herebunt sibi, sicuti ferrum non potest misceri teste. | In diebus autem regnorum illorum suscitabit Deus celi regnum. quod in eter- | num non diss ; pabitur, et regnum eius alteri populo non tradetur; comminuet et consumet omnia regna hec, et ipsum stabit in eternum. Secundum quod vidisti, quod de monte abscisus est lapis sine manibus et comminuit testam et ferrum et es et argentum et aurum. | Regnum meum non est de hoc mundo. | qui non baiulat crucem suam et venit post eum, non potest esse eius discipulus, | Regnum quintum est Cliristi regnum et cnmmiunet alia sed quando.
p. 198: odit animam | suam qui postponit amorem racionis : secundum quam ipsa anima est sua, hoc est sibi propria, amori racionis communis secundum quam est pars ecclesie et sic de patre suo et quocunque proprio, hoc enim dehet fieri cum racio communitatis sit prestancior racione proprietatis: | retribuam Domino pro omnibus que retribuit michi? Cali- | cem sa lutaris accipiam et nomen Domini invocabo. | Potestis bibere calicem quem ego bibiturus sum ?
p. 199: meiun bibetis. | Sic eum rolo manere donec veniam; quid ad te? tu me se quere. | obediens usque ad | cui non est similis
p. 200: quod peccatum non fecit nec inventus est dolus in ore eius, | Tanto melior angelis effectus, quanto differencius pre illis nomen hereditavit. | Et lacrimatus est Jesus; | flevit super eam, | Extraneus factus sum fratribus meis, | Si inimicus meus maledixisset michi, sustinuissem utique.
```

---

## Chunk 15-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-15-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-15-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "200.40–204.34"
divisions: "cap. 15 (heading 'CAPITULUM DECIMUMQUINTUM.' at 188.0); part 4 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1151 words; 1148 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 3 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n207–n211 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 15, part 4: [TITLE]

## ¶1 · 200.40–201.21

> [p. 200] Despectus eciam fuit maior ex hoc quod in medio suspensus est Jesus, ut patet Johannes XIX. Crucis autem [p. 201] patibulum fuit in veteri testamento ignominiosissimum; in cuius signum dicitur Gal. III, 13: Maledictus homo qui pendet in ligno. Oportet autem Christum taliter pati pro redempcione humani generis, sic quod pena ex gravitate et obediencia persone punite sit quodammodo infinita, sicut culpa primi Ade et sua inobediencia fuit proporcionaliter infinita. Et hoc est racio secundum Anshelmum quare pura creatura non potuit genus humanum redimere. Et ad istum sensum dicit Apostolus Phil. II, 7 quod Christus semetipsum exinanivit formam servi accipiens, ut alibi diffuse exposui. Preterea sicut genus hnmanum fuit ex suo supposito viciatum et frater fratri nocuit, sic oportet quod illud genus ex suo supposito sit redemptum, quia aliter non eadem persona aggregata, que secundum partem peccavit, secundum partem prestanciorem satisfecit. Et ideo dicit Apostolus Heb. II 17, quod debuit per omnia fratribus assimilari. Opposita eciam fuit contra maximam ingratitudinem maxima gratitudo, quia sicut homo despexit Deum tantum sibi benevolum, sic Deus redimens dilexit inimicum sibi tantum malivolum.

[ENGLISH]

## ¶2 · 201.22–201.33

> [p. 201] Quantum ad locum patet quod fuit quasi mons, in quo Abraham immolavit Ysaac filium suum, Gen. XXII; nam super illum edificatum est templum. Et illi coniuncti sunt unus mons. Sicut ergo primus Adam peccavit in ligno sciencie boni et mali in medio paradisi, ut dicitur Gen. II, secundus Adam didicit obedienciam merendo in ligno crucis posito in medio habitabili Et sicut lucifer, Ewa et primus Adam in equinoccio vernali qui fuit dies solempnis perpetrarunt demeritum, sic Gabriel, Maria et Christus in equinoccio vernali fecerunt redempcionis commercium; qui fuit dies solempnis ex mundi recreacione.

[ENGLISH]

## ¶3 · 201.34–201.37

> [p. 201] Et iterum, quam despecta est crucis pena quoad passionem, tam despecta est ligni cibacio quoad accionem; utrobique enim est proporcionalis correspondencia secundum condiciones oppositas.

[ENGLISH]

## ¶4 · 201.38–202.19

> [p. 201] Quantum ad gravedinem pene Christi ab intrinseco patet quod ipsam gravat generalis sanguinis effusio [p. 202] qui est amicatissimus humor nature quia sedes anime. Unde legitur Christum sepcies sanguinem effudisse, primo in circumcisione contra luxuriam in membro quo apparuit primo rebellis et erubescencia Gen. III. Nam Luce II, 21 scribitur: Die octavo venerunt circumcidere puerum. Secundo in sudacione contra accidiam. Luc. XXII, 44 scribitur: Factus est sudor eius sicut gutte sanguinis decurrentis in terram. Tercio in flagellacione regionis nutritivorum contra gulam, Joh. XIX, 1: Tunc apprehendit Pylatus Jesum et flagellavit eum. Quarto in coronacione cum corona spinea contra superbiam Joh. XIX, 5. Exivit Jesus portans spineam coronam. Quinto in pedum infixione contra avariciam Luc. XXIII, 33: Postquam venerunt in locum qui vocatur Calvarie, ibi crucifixerunt eum. Sexto in manuum perforacione contra iram Psalm. 10: Foderunt manus meas et pedes meos. Septimo et ultimo in lateris confossione contra invidiam, Joh. XIX, 34 scribitur: Unus militum lancea latus eius apperuit, et continuo exivit sanguis et aqua.

[ENGLISH]

## ¶5 · 202.20–203.10

> [p. 202] Et conformiter ista sanguinis effusio potest reduci ad quemcumque alium numerum correspondenter ad divisionem ad numerum peccatorum. Septenarius enim rerum numeratorum est binarius, ternarius, quaternarius et sic de quolibet alio numero supputando. Unde sicut tria sunt genera peccatorum, scilicet concupiscencia carnis, concupiscencia oculorum et superbia vite, ut patet I. Joh. II, sic a tribus nervis sanguis Christi effunditur, primo sanguis intercutaneus flagellacione contra concupiscenciam carnis, secundo sanguis venarum contra concupiscenciam oculorum, quinarius enim est numerus circularis et superbus. Qui ergo appetit temporalia propter fastum, habet sanguinem capitis redimentem. Qui autem propter voluptatem habet sanguinem pedum et qui propter proximorum depressionem habet sanguinem manuum, sive hoc fecit publice, sive hypocritice tamquam dextra sive occulte sive tyrannice ut sinistra. Et tercio sanguis in cordis foveis instagnatus contra superbiam vite, et sic Judei qui querebant animam pueri ipsam in venis, in cerebro et in corde [p. 203] rimati sunt; sicut enim tripartite sunt opiniones de locacione anime. Ista autem sanguinis effusio est figurata per sanguinem hostiarum veteris testamenti tamquam redempcionis peccatorum ultimum complementum, dicente Apostolo Hebr. IX, 13: Si sanguis hyrcorum et thaurorum et cinis vitule aspersus inquinatos sanctificat ad emundacionem carnis, quanto magis sanguis Christi qui per Spiritum Sanctum semetipsum obtulit inmaculatum Deo emundabit conscienciam nostram ab operibus mortuis ad serviendum Deo viventi?

[ENGLISH]

## ¶6 · 203.11–203.19

> [p. 203] Ex istis colligitur, quod non est dolor vel passio in gradu consimilis in membris ecclesie, sicut dolor capitis martirum. Sicut enim deitas et humanitas coniuncte sunt in eodem supposito, et humanitate sic paciente deitas inpassibilis permanebat, sic in humanitate sensualitas et inferior pars racionis sic doluit superiori parte racionis interioris hominis gaudio permanente; et indubie hoc fuit grande miraculum, cuius tractatus scolasticus patet alibi.

[ENGLISH]

## ¶7 · 203.20–203.31

> [p. 203] Viso de tribulacione boni corporis, videndum est de tribulacione boni generis. Sustinuit enim Christus omne genus obprobrii tam opere quam sermone. Quando enim Christus mortuus et Pylatus fecit causam mortis infigi cruci: Jhesus Nazarenus rex Judeorum, procuraverunt aput Pilatum quod non scriberet rex Judeorum, sed quod dixit: rex sum Judeorum; voluerunt enim in accusacionem Christi et excusacionem sui quod scriberetur Christum ex falsa et superba presumpcione usurpasse sibi nomen regis contra dominium Cesaris et non fuisse verum regem ex genere sed usurpative false aut putative; patet historia Joh. XIX.

[ENGLISH]

## ¶8 · 203.32–204.6

> [p. 203] Item, quando dixit se esse filium Dei naturalem, quod tamen sapiencia increata que non potest falli arbitrata est, patet quod non fuit rapina, sed eternaliter naturale, ut dicit Apostolus Phil. II; et tamen exhinc inposuerunt sibi blasfemiam, ut patet Joh. X, 30, ubi postquam dixit: Ego et pater unum sumus, sustulerunt lapides ut lapidarent eum in opere; et addiderunt verbis mendacibus, non de bono opere lapidamus te sed [p. 204] de blasfemia, quia tu homo cum sis facis te ipsum Deum. Et istam blasfemiam imposuerunt sibi Math. XXVI, 65 quando dixit se venturum in nubibus celi. Princeps enim sacerdotum scidit vestimenta sua dicens: Blasfemavit. Quid adhuc egemus testibus? Ecce nunc audistis blasfemiam.

[ENGLISH]

## ¶9 · 204.7–204.18

> [p. 204] Sed quoad humanitatem audivit Math. XIII, 54 a suis fratribus: Unde huic sapiencia hec et virtutes? Nonne hic est fabri filius? Nonne mater eius dicitur Maria et fratres Jacobus et Joseph et sorores eius, nonne omnes aput nos sunt? Alias voluerunt inponere sibi quod non esset vere liber, quia non de semine Abrahe et per consequens non filius David ex origine patrie. Joh. VIII scribitur: Nonne benedicimus nos, quia Samaritanus es tu? Talis autem exprobracio contra probitatem generis vocatur obprobrium, pro quo Psalm. LXVIII, 10 alloquitur Deum patrem, obprobria exprobrancium tibi ceciderunt super me.

[ENGLISH]

## ¶10 · 204.19–204.34

> [p. 204] Tercio quoad bonum fame vel nominis patet quod passus est improbraciones, conviciaciones et irritaciones tam opere quam sermone, nam omne opus suum interpretati sunt ad malum, nunc quod non de se sed in principe demoniorum eicit demonia Math. XI, Joh. VIII, 48: Demonium habes, et Joh. IX, 14: Quando apperuit oculos ceci nati dixerunt pharisei: Nos scimus quia iste homo peccator est. Unde quia iste cecus laudavit eum, inquiunt sic: In peccatis natus es totus et proiecerunt eum foras. Unde ad viciandum miraculum, quia factum est in sabbato, dixerunt ibidem: Non est hic homo ex Deo qui sabbatum non custodit. Nunc ad eius conversacionem inposuerunt sibi quod cum publicanis et peccatoribus manducavit et bibit Math. IX; nunc quod potator vini est, quia secundum communem vitam manducavit et bibit Math. XI.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 201: *taliter* (print = bt (broken t)) [SUB]
  - 201: *hnmanum* (print = bt: misprint for humanum) [AGREE]
  - 202: *1:* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 200:
23. Creditur in marg. In textu: scribitur.
---

p. 201:
24. Cod.: est templum. Et Philipp. III.
32. Cod.: facerent.
39. cibacio: ita cod. [word stands at l. 35]
---
11. Cf. Sermon. III, 187, IV, 342.

p. 202:
2. et seqq. in marg.: 1. 2. 3. 4. 5. 6. 7.
9. Cod.: Joh. XVII.
28. In marg.: 1.
29. In marg.: 2.
37. In marg.: 3.
---
4. Gen. II, 25.
13. Lucae I, 51.
16. Ps. XXI, 17.

p. 203:
17. Cod.: gaudioᵐᵃ.
---
39. Joh. X, 33.

p. 204:
11. Omnes in marg.
33. potator in marg.; in textu: vorator.
---
25. Joh. IX, 34, 35.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 200: quod peccatum non fecit nec inventus est dolus in ore eius, | Tanto melior angelis effectus, quanto differencius pre illis nomen hereditavit. | Et lacrimatus est Jesus; | flevit super eam, | Extraneus factus sum fratribus meis, | Si inimicus meus maledixisset michi, sustinuissem utique.
p. 201: Maledictus homo qui pendet in ligno. | Christus semetipsum exinanivit formam serri accipiens, | debuit per omnia fratribus assimilari.
p. 202: Die octavo venerunt circumcidere | Factus est sudor eius sicut gutte sanguinis decurrentis in terram. | Tunc apprehendit Pylatus Jesum et flagellarit eum. | Exirit Jesus portans spineam coronam. | Postquam venerunt in locum qui vocatur Calvarie. ibi crucifixerunt eum. | Foderunt manus meas etpedes meos. | Unus militum lancea latus eius apperuit, et continuo exivit sanguis et aqua. | Christns sepcies sanguinem suum effudit.
p. 203: Si sanguis hyrcorum et thaurorum et cinis vitule aspersus inquinatos sanctificat ad emundacionem carnis, quanto magis sanguis Christi qui per Spiritum Sanctum semetipsum obtulit inmaculatum Deo emundabit conscienciam nostram ab npe- 10 ribus mortuis ad serviendum Deo viventi? | Jhesus Na^arenus rex Judeorum. | rex Judeorum, | quod dixit: rex sum Judeorum; | Ego et pater unum sumus, | non de bono opere lapidamus te sed | treneris. in bono generis
p. 204: de blasfemia, quia tu hom.o cum sis facis te ipsum Deum. | Princeps enim sacerdotum scidit vestimenta sua dicens: | femarit. Qiiid adhuc egemus testibus? Ecce nunc au- | distis blasfemiam. | Unde huic sapiencia hec et virtutes? Nonne hic est fabri filius? Nonne mater eius dicitur Maria et fratres Jacobus et Joseph et sorores eius, nonne | omnes aput nos sunt? | Nonne benedicimus nos, quia Samaritanus es tu? | obprobria exprobrancium tibi ceciderunt super me. | de se sed in principe demoniorum eicit demonia | Demonium habes, | apperuit oculos ceci nati | Nos scimus quia iste 20 homo peccator est. Unde quia iste cecus laudavit eum, inquiunt sic: In peccatis natus es totus et proiecerunt eum foras. | Non est hic homo ex Deo qui sabbatum non custodit. | Invenimus eum subvertentemgentem nostram et prohibentem tributa dare Cesari.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **15-b** (pp. 192–196): p. 192 *promittitur:*
- **15-c** (pp. 196–200): p. 200 *exauditus*
- **15-d** (pp. 200–204): p. 200 *exauditus*; p. 204 *12:*
