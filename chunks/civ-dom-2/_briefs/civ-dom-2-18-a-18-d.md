# Translation brief: civ-dom-2 18-a–18-d

You translate these 4 chunk(s) of Wyclif's *Tractatus de civili dominio, liber secundus* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-18-a.md chunks/civ-dom-2/wyc-civ-dom-2-18-b.md chunks/civ-dom-2/wyc-civ-dom-2-18-c.md chunks/civ-dom-2/wyc-civ-dom-2-18-d.md` once and fix what it reports.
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
   Wave 16: revelacio = revelation · arbiter = arbiter · scandalum = scandal · prophecia = prophecy · circumstancie peccati = circumstances of sin (the seven) · persona magna predestinata = the great person of the predestinate · forenses lites = forensic suits · conviva dapifer = a host who provides the table · superexistencia Dei = the super-existence of God · hand, foot, eye (Matt. 18) = fellow, minister, counsellor.
   Wave 17: iusticia moralis / moraliter = moral justice, morally · legacio for legatum = legacy · lacio sentencie = the passing of the sentence · error speculativus / practicus = speculative / practical error · probaciones topice = topical proofs · excipere at law = take exception · iurare de calumpnia = the oath concerning calumny · arbitrium superioris = the decision of a superior · iudicium temerarium / discretum = rash / discreet judgement · allegata et probata = what is alleged and proved · conscius sibi = conscious [of wrong] in himself. FitzRalph, De pauperie Salvatoris IV.6-7, is followed closely in ch. 16; expect him again.
   Wave 18: contestacio (duodene) = attestation · ydololatrum = things sacrificed to idols · notoria = notorious matters · homicidium interpretativum = interpretative homicide · irascibilis = the irascible [power] · ira viciosa / virtuosa = vicious / virtuous anger · esse caritativum = charitable being · scandalisacio = scandalization (where the word is explained) · libido dominandi = the lust of lording it · iusta vendicacio / licita auctorisacio / recta intencio = just claim / lawful authorization / right intention · emuli scripture = rivals · expugnare = overcome (oneself, enemies), assail (of sins) · invadere = invade.
   Wave 19: acies belli = line of battle · agens naturale / passum = natural agent / patient · duellum = duel · cerimonialia = ceremonial [precepts] · carnifex (of justice) = executioner · bonum moris = moral good · compendium lucrifacere = win the gain · miles = knight (the estate and its three offices), soldier in scriptural places · milites pacis = knights of peace · obstinatus / tractabilis = obstinate / tractable · traccio, suspensio, decapitacio = drawing, hanging, beheading · in consequenciam duci = be drawn into an inference · feretrum (of a dead man) = bier · portentum = portent · huius IV without a chapter number = of this fourth [book] (this book's place in the Summa).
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

## Glossary (the 1704 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| corpus Christi misticum | the mystical body of Christ | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. |
| suffragari | to aid by intercession | The verb of *suffragia*. Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| universitas fidelium | the whole body of the faithful | |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. |
| regalia | regality | The king's royal right. *Civ. dom.* I chs. 27–28: kingship as a polity (against the judges); same word (2026-11-24, wave 14). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| uxoratus | married | Ruled 2026-10-02. |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| peregrinacio | pilgrimage | The church's way to the *patria*. |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| suscepcio (sacramenti) | receiving | Of the sacrament; kept apart from *accepcio* "reception" and from *suscepcio* of the nature "taking-up". |
| sanctificacio | sanctification | |
| glossa; glossator | gloss; glossator | The ordinary gloss on the canon law and its authors. |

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
| titulus | title | As in title to property. |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. (2 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| dotacio | endowment | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| clerus cesareus | the caesarean clergy | Wyclif's term for clergy in secular office. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| beneficium ecclesiasticum | ecclesiastical benefice | |
| procurator; procuratrix | proctor | Pollard's word. |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| legalitas | legal standing | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| censura | censure | (4 sites). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| conducentes | those who hire them | Ruled 2026-09-28. |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| religiosi | the religious | Members of the orders. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| contribules | countrymen | Lev. 25:17 (DR). |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| privilegiandus | the one to be privileged | |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| autenticus / autenticacio | authentic / authentication | The key term of *Eccl.* 13. Ruled 2026-10-02. |
| leges ecclesie | the laws of the church | |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| vendicacio | claim | |
| conquestus | conquest | |
| diffamare | defame; (of good report) spread abroad | By sense: ch. 8 uses both and the note at first use says so. |
| terminative | terminatively | Paired with *reputative / subiective*. |
| scandalizari | be scandalized | The passive; the active row stands. |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| ballivus / balivus | bailiff | The minister as the Lord's bailiff, bearing the rod. |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| ius divinum creatum | created divine law | against the law eternal in God. |
| lex caritatis | the law of charity | recurring; no row yet. |
| architectorius (potestas) | architectonic (power) | Poole suspects autocraticam. |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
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
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| fallacia | fallacy | Ruled 2026-09-28. |
| sophisticari | to play the sophist | |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| contingens ad utrumlibet | contingent either way | T. p. 364. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| argucie; argucia | stratagems, quibbles; a quibble | T. p. 367. |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| aggregative | aggregatively | The church taken as an aggregate of its members. |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| fucus | disguise; pretence | CONTEXTUAL. "Disguise" of hypocrisy, its recurring use (*Eccl.* 51.23, 53.24). "Pretence" of a specious argument (*ex isto fuco concluditur*, *Pot. pape* 12-f). Ruled 2026-10-02; merged with the *Pot. pape* row 2026-10-12. |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| suffragium sensus | aid of sense | As *suffragium* "aid"; not the church's *suffragia*. |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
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
| sophistice | sophistically | |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| paralogismus | paralogism | |
| protervus | obstinate | |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| humiliacio | humbling | |
| regnacio | reigning | |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| machina (*mundi*) | frame | "The frame of the world". |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| universitas creaturarum | the totality of creatures | |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| denominativum | denominative | |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| ampliativus | ampliative | Beside *ampliacio*. |
| supposibilis | that can be supposited | |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| peiorare / peioracio | make worse / worsening | |
| illacio (*mali*) | bringing-on | The logical *illacio* is a separate row, "illation". |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| accidentatus | subject to accidents | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| universitas creata | the created totality | Beside *universitas creaturarum*. |
| exclusiva | the exclusive [proposition] | |
| reputacio | estimation | |
| accidens | accident | The category; *accidit* "befalls". |
| conversio (of a proposition) | conversion | |
| humanitacio | humanation | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| materia proxima / remota | proximate / remote matter | |
| personari | be made a person | |
| mathematici | mathematicians | The astrologers (configurations of the heavens), C note at first use; not the modern sense. |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| subsistencia | subsistence | |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| beatificabilitas | beatifiability | |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| revera | in truth | Kept apart from *vere* "truly". |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| bonificacio | bettering | Of the bread made better, not destroyed. |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. |
| corpus mathematicum | mathematical body | The three dimensions without matter. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| qualitas prima | first quality | Hot, cold, wet, dry. |
| illacio (logical) | illation | Kept apart from *consequencia* "inference" and from *illacio mali*. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| qualitas secunda | second quality | Beside *qualitas prima*. |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| quando (the category) | the when | Beside *ubi* "where". |
| quandalitas | whenness | The abstract of *quando*. |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| apostema | abscess | A recurring medical figure. |
| vecors; vecorditer; vecordia | faint-hearted; faint-heartedly; faint-heartedness | The medieval sense, not classical "senseless". |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| conducere / conductus | hire / one hired | the hired keeper against the civil lord deputed by God. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| predari / depredacio / predatum | plunder / plundering / what is plundered | kept apart from rapere / rapina (rob / robbery) and predo (robber), all three in one argument. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| diffamacio | ill repute | noun of diffamare; defamation suggests the act of slander. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. |
| animacio | animation | the giving of animal life in generation. |
| ethrogenum / etrogenum / ethromogenia | heterogeneous | Wyclif's spellings of heterogeneus, of a body or people of unlike parts. |
| radius (textoris) | shuttle | the weaver's shuttle, not a ray. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| policia iudicialis / regalis | the judicial polity / the regal polity | the two polities of chs. 26–28, rule by judges against rule by kings; adjective kept literal so the pair reads as one. |
| regalia (as a polity) | regality, with a C note: kingship as a form of rule | the ruled row is the king's royal right (De eccl.); here the kingly polity set against the aristocratica, so a sense line may be wanted. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| stipendia | wages | the pay given to princes, as Luke 3:14. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| filii imitatorii | imitating sons | the adjective beside the ruled filii imitacionis. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| titulus acquirendi | title of acquiring | the title of ch. 21, beside titulus caritatis. |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| filii populi | sons of the people | children born out of wedlock in English law. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. |
| proscripcio | proscription | civil death, the outlawing that answers to excommunication. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| fucus sophisticus | sophistical pretence | the fucus row's pretence sense, three in sequence. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| fucus (sophisticus) | → *fucus sophisticus*, sophistical pretence | One ruling: the wave-23 "disguise" is superseded (coordinator, stage 9, 2026-11-24); chunks so rendered are brought into line in the stage-9 apply. |
| detencio (decimarum, temporalium) | detention | withholding of tithes due; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| obliquare (a iusticia) | swerve (from justice) | the work done in mortal sin; no row. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| deponens (noun, 410.31); deponentes | the deposing; deponents | witnesses' statement in a judgement. |
| occidui (nos) | we westerners | the Latin church against the Greeks. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| deformis (of Christ's conversacio) | not uniform | of unlike parts, the chapter's corpus ethrogenum (179–180); not deformed. |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| honorificencia | honouring | effectual honour. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| prestare (Rom. 13:6, argued) | lend, Latin kept | as the 1 Tim. 6:17 ruling: Douay pay inside the quoted verse, lend where Wyclif argues from the word. |
| fabrica (Dei) | handiwork | God's made world; no row. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| conquestor | conqueror | beside the ruled conquestus. |
| architectonice | architectonically | adverb beside architectorius (potestas). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| fautores | abettors | of the devil's party. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| autentica | the Authentic | the Authenticum inserted in the Code; kept apart from the autenticus row. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| exacciones (plural) | exactions | what is levied, beside census; the exaccio row (exacting) names the act. |
| census | tax | tribute paid to rulers, beside tributum tribute (Matt. 17). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| residencia procuratoria | residence by proctor | under the procurator row. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| presentacio / presentare | presentation / present | to a benefice. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| argucia imperialis | imperial quibble | a quibble in the form of a command (imperium). |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| lex armorum | law of arms | the customs of war; Wyclif's three laws from scripture. |
| rex armorum | king of arms | David as king in war; also the herald's title, so kept literal. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| usurpative | by usurpation | the devil lord by usurpation, beside nuncupative. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| incarceracio | imprisonment | the subject of the chapter's close; no row. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| circumpalpitare | flutter about | of seduced seculars. |
| scola Cristi | the school of Christ | suffering wrongs as Christ's lesson; recurs. |
| carnifex | butcher | the warrior who kills without authority. |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. |
| prelium | battle | kept apart from bellum. |
| stipendiarius | hired soldier | the paid soldier who cannot know whether his general is in grace. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| vaticinium | prophecy | Hildegard's prophecy, set beside fables. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| demonium meridianum; spiritus meridianus | the noonday devil; the noonday spirit | Ps. 90:6 (Douay). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. |
| religio communis | the common religion | Christ's religion against the private religions. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| palliator | cloaker | by the palliacio row. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| denominacio principalissima | the most principal naming | under the denominacio row; the bread remains, named chiefly from the body. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| sanguisuga | horseleech | Douay, Prov. 30:15. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| oracio dominica | the Lord's prayer | fixed phrase. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| fallacia figure diccionis / fallacia accidentis | the fallacy of figure of speech / the fallacy of accident | Aristotle's two fallacies; under the fallacia row. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| evidencie arundinee | reed-like evidences | the devil's three frail proofs. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| plurificacio | plurification | one thing made many. |
| inpeticio (heresis) | impeachment (of heresy) | the commons' accusation. |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. |
| desperatus (desperate substancie) | disparate | of kinds that cannot be one; not despaired. |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| duodena | dozen | the twelve witnesses. |
| percuntacio | question | Arnulf's five questions. |
| suffragium (spirituale) | spiritual suffrage | the church's suffragia, not the aid of the suffragium row. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| paritas | parity | sufficient parity between Paul's collections and alms to the orders. |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. |
| abbas (Christ) | abbot | Christ as first abbot, from Abba (Rom. 8:15). |
| desidia | slackness | kept apart from accidia sloth. |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| oculus simplex / oculo simplici | a single eye / with a single eye | Matt. 6:22 Douay; the condition of a lawful taking-away. |
| oculus proprietarius | the proprietary eye | set against the single eye; by the proprietarius row. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. |
| vecorditer | faint-heartedly | of cloisterers withdrawing from the fight. |
| regimina palliata | cloaked regimens | physician's regimen; regimen keeps its row (rule) elsewhere. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| irregularis (of the professed religious) | irregular | the regular called irregular because his rule stands outside Christ's (as 01-a n. 15). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| debellare | war down | Gregory's word; kept apart from bellare wage war. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| angulus incidencie / reflexionis | angle of incidence / of reflection | the perspectivists' pair. |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. |
| detencio (tributi) | detention | tagged under the existing row; withholding. |
| leccio (the eight lessons) | lesson | beside doctrina doctrine (doctrina tercia, sexta). |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| conducticius (domus) | hired | beside presbiteri conducticii hired presbyters. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| desperati | men past hope | not the logicians' desperatus (disparate). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| conduccio | hire | beside prestacio lending (prestare row). |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| directivare | direct | so the MS (editor's foot); rare verb; no row. |
| adventicius | adventitious | what comes to a man from without, against virtues and vices; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| fallacia consequentis | the fallacy of the consequent | beside fallacia accidentis (its row). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| infringibilis | unbreakable | of scripture; no row. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| argucia | subtlety | the opponents' arguments, slightly pejorative. |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| pure clericus | purely a cleric | the defining adverb of the chapter. |
| officium laycale | lay office | what a cleric in sacred orders may not return to. |
| inmiscacio | entanglement | of clerics with the world. |
| terminus magistralis | a term used in the masters' way | a school term. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| conductorius | hirer | the tenant who hires a house, owner of its use without civil lordship; beside the conducere / conducticius rows; no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| locare / conducere (pair) | let / hire | the letting and hiring pair; conducere has its row. |
| conquirere | acquire | kept apart from conquestus (conquest); no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| prestatarius | borrower (under the prestarius row) | tanquam Dei prestatarius; a longer form of prestarius; tagged prestarius. |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| caristia | dearth | against fertilitas and copia. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| prestacio; prestitor; prestitum | lending; lender; the thing lent | the family of the prestare row. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| turpe lucrum | filthy lucre | Douay's phrase at Titus 1:7 and 1 Tim. 3:8. |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| merces | hire | the wage owed for merit, kept apart from premium (reward). |
| status medius clericalis | the middle clerical state | between innocence and blessedness. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| deponere | deposit | the third of promittere, fide iubere, deponere; not depose (the deponens row). |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| zelus / zelare | zeal / be zealous | Augustine's zelus domus Dei; Douay zeal (Ps. 68:10, John 2:17). |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| pars actrix | the plaintiff party | the party suing in the founder's case. |
| merces (merx) | wares | goods for sale; kept apart from the merces row (hire). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| deponere | CONTEXTUAL depose / deposit | the row has deposit; Wyclif's three senses (degrade or testify; lay up treasure or give gage; the logicians' depositio) need depose beside deposit, C note. |
| suffragium (venale) | vote | Augustine's polity; not the suffrage or aid rows. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. |
| futuricio | being future | the pair of the pretericio row (being past). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. |
| dispensarius | the one dispensed | the person a dispensation releases. |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| victularius | victualler | one who deals in food; no row. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. |
| actus reflexi | reflexive acts | comparing oneself with others. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| bonificare | make good | circumstances make an act good accidentally. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| discipulatus laycalis | lay discipleship | under the discipulatus row. |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| irreligiosus | irreligious (not of an order) | beside religiosi; the editor's foot would add et religiosis. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| regaliter | royally | adverb beside the regalia row; the argument claims more than civiliter. |
| civilis gentilitas | civil paganism | the gentilitas row applied; C note: the civil order the gentiles introduced. |
| libri laycorum | the books of laymen | pictures as laymen's books (Gregory); kept literal. |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| depopulatores | ravagers | the enemies of the papal states. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| tutela | protection | gladius extrinsecus ad tutelam. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| suffragatores | supporters | Augustine; not the suffragium rows. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| titulus gracie | title of grace | the just man's title, against civil title. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| terminus iuris | a term of law | the chapter's question. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| scolasticus | the schoolman | untagged; recurs as a type. |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| predonice | as robbers do | adverb of predo (robber). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| elemosina conglobata | alms heaped together | set against alms distributed particulatim. |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| omogenia | homogeneous things | unmixed foods. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| obliquacio | swerving | deviation of the will from God's rule. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| delictum | offence | Douay's word at Rom. 5:18. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| concupiscibilis | the concupiscible [power] | faculty psychology. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| factibilitas | makeability | beside faccio. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| pure homo | mere man | as pure clericus purely a cleric. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| executores (testamenti) | executors | no row. |
| legata / legare | legacies / bequeath | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| superedificare | build upon | Douay's verb; no row. |
| suffragator | intercessor | the one who aids by intercession (verb row suffragari); the suffragatores row (supporters) is Augustine's political sense. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| decime, quindene (granted to the king) | tenths, fifteenths | royal taxes; the decime row has tithes. |
| confrater (of a king and his subjects, 1 Tim. 6:2) | fellow brother (plural fellow brethren) | the confratres row's confrere is for one order or the schools. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| mercenarius | hireling | Douay's word (John 10:12). |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| stipendia (soldiers', Luke 3:14) | pay (Douay), carried into the comment | the row has wages, kept at 21.17 of the clergy. |
| stipendiarius (of the emperors' soldiers) | in the pay of | the row's hired soldier would double soldiers. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| suspensive | by hanging | or by suspension; C note. |
| concutere (clergy) | do grave violence to | Douay's word at Luke 3:14 turned against kings. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| obliqua intencio | crooked intention | against oculus simplex a single eye. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| libertus | freedman | Roman law, then of every creature before God. |
| potestas revocativa | power of revoking | the lords' reserved power over endowments. |
| in dominico | in demesne | held in one's own hands. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| purgative / invasive | by way of purging / by way of attack | the two defences against a charge of heresy. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| sacerdotes causa conquestus | priests the cause of a conquest | recurring argument from the Chaldeans. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| prima veritas | the first truth | of Christ. |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| turbativus | disturbing | paired with infectivus. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| inpetere (debitores) | implead | at law. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| autenticare (seculares) | authenticate | verb of autenticus. |
| sensibiles (men troubled in logic) | men given to the senses | not perceptible; beside proprietarii sensibiles. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| arguere (sacerdotes) | rebuke | Douay at Prov. 9:8; the arguere row has argue against. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| devolvi (ad iudices) | devolve upon | of a cause; legal sense. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| legalis (conclusio) | legal | grounded in the canons. |
| absit hec, nisi | far be these things, unless | C note. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| fabrica (ecclesie) | fabric | the building fund, fourth portion; not handiwork. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| imitatorie (sanctus) | by imitation | holiness of rational creatures. |
| alienata (hec temporalia, before Silvester) | alienated | kept apart from, not taken from; C note. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| deprehendere / deprehensio | find, find out, being found out | the condition of the canon Si papa. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| instans (particularis ecclesia) | in need | obscure. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| ius commissivum | a right that is committed | by God's commission. |
| opus erogacionis | a work of bounty | such as almsgiving. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| conventualis (ecclesia) | conventual church | of a religious house. |
| species specialissime | the most special species | logicians' term, of faults. |
| pertinenter male | ill to the purpose | ill in the sense the argument needs. |
| remissius (peccare) | less intensely | of the degree of a sin, not the remisse row. |
| resistere contrario | resist one's contrary | natural power, the ground of the lords' power. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| sollicitudo laudabilis / tollerabilis / vituperabilis | praiseworthy / tolerable / censurable solicitude | censurable kept apart from culpabilis blameworthy. |
| declinare (forum; a rectitudine) | turn aside from | one word for the play. |
| bona media | middle goods | goods of nature, between the greatest and the least goods. |
| institucio primaria / cesarea | first / caesarean institution | by the institucio Cesaris row. |
| fucus gentilis | a pagan pretence | by the fucus and gentilitas rows. |
| pro semper / semper (obligare) | for always / always | the row pro semper obligans gives binding always, which loses the distinction made here; C note. |
| interpellacio, interpellatus (for interpol-) | interruption, interrupted | spelling of the interpolatus row, of breaks in an act. |
| remissio (gracie) | remission (slackening) | the remitti / intendi family, not forgiveness; C note. |
| obligacior | more bound | comparative of obligatus. |
| mediocres | men of the middling sort | against eroyci; beside mediocritas the mean. |
| effectualis retribucio | effectual requital | good returned to enemies in deed. |
| exemplans conformitas | exemplary conformity | of deed to word. |
| abbas capitalis | chief abbot | of Christ. |
| lex cesarea (neutral) | caesarean law | the approved law of Caesar; the row calls the term pejorative, C note. |
| clericus cesareus | caesarean cleric | as the prelatus / sacerdos cesarius row; glossed as a half-cleric. |
| iusticie complecio | the fulfilment of justice | kept apart from iusticie complementum, the full measure of justice. |
| persequens, persecutus (at law) | the one who pursues, the one pursued | with the persecucio (lawsuit) row. |
| pars activa / pars adversa | the acting party / the adverse party | the two sides of a suit. |
| affeccio proprietarii | the affection of a proprietor | beside affeccio proprietaria. |
| fucus sophisticus | sophistical dye | a false colouring. |
| iudicium speculativum / practicum | speculative / practical judgement | the chapter's division. |
| iudicium seculare / spirituale / mixtim | secular / spiritual / mixed judgement | division of practical judgement. |
| virtualis (theriac) | powerful | our emendation of ritualis; the virtualiter row does not fit a remedy. |
| retribucio accidentalis | accidental requital | beside premium accidentale, accidental reward. |
| contemptibilis (1 Cor. 6:4) | contemptible; most despised inside the verse | the comment turns on the bare word. |
| intrinseci / extrinseci | insiders / outsiders | members of the church and those without. |
| status divinus | the divine state | the apostolic state of the church, against dotacio. |
| primus / secundus / summus gradus renunciandi | first, second, highest degree of renouncing | not the gradus of office. |
| iudicium consilii / secundum iudicium | the judgement of counsel / the second judgement | counsel and commandment as two sentences of one judge. |
| lex particularis | particular law | against leges communes, common laws. |
| ministracio communicativa | sharing ministering | with dominium communicativum. |
| dominancia civilis | a civil lording | beside dominium and dominacio; tag not given. |
| racio communitatis / proprietatis | the account of community / of ownership | the ground on which the soul is called one's own. |
| martirium quantum ad extrinseca / intrinseca | as to outward / inward things | the frame of the passage. |
| extensivum / intensissimum | extensive / most intense | of suffering. |
| sanguis intercutaneus | the blood beneath the skin | first of the three bloods. |
| inferior / superior pars racionis | the lower / higher part of reason | scholastic pair. |
| scandalum | scandal | noun beside the scandalizare rows. |
| prophecia | prophecy | no row. |
| circumstancie meriti / peccati | circumstances of merit / of sin | the seven of the schoolroom verse. |
| forenses lites | forensic suits | Rabanus's phrase. |
| superexistencia Dei | the super-existence of God | no row. |
| complementum (of a reply) | supplement | the row iusticie complementum does not fit. |
| error speculativus / practicus | speculative / practical error | before and in the passing of sentence. |
| allegata et probata | what is alleged and proved | standing formula, recurs in 16-e and probably 16-f. |
| sentencia (dominii, ad penam) | sentence | judicial sense, C note. |
| contestacio (viginti quatuor virorum) | attestation | of the attaint jury; the contestacio row is of bishops. |
| allegata et approbata | what is alleged and proved | approbata for probata. |
| homicidium interpretativum | interpretative homicide | anger that kills in the heart. |
| ira viciosa / virtuosa | vicious / virtuous anger | the doctors' division. |
| esse caritativum | charitable being | the neighbour as he lives in one's charity. |
| scandalisacio | scandalization | only where the word is explained; scandalizacio row has scandal. |
| fronte (qua) | brow | with what brow, of shamelessness. |
| consentanei | at one with this | as 01-e; the consentaneus row has consenting. |
| bellum iustum: iusta vendicacio / licita auctorisacio / recta intencio | just claim / lawful authorization / right intention | the frame of the chapter. |
| nota (secunda) | mark | for the second condition. |
| expugnare (se, suos) | overcome | of oneself and of enemies; expugnant spiritualiter = assail. |
| invadere (fratrem) | invade | one word for persons and kingdoms. |
| agens naturale / passum | natural agent / patient | the physical pair. |
| carnifex | executioner | who carries out a sentence; the row butcher does not fit here. |
| officium militis (triplex) | the (threefold) office of a knight | miles of the estate; soldier in scripture. |
| milites pacis / belligeri | knights of peace / war-waging knights | two kinds of the estate's work. |
| obstinatus / tractabilis (rebellis) | obstinate / tractable | the division of rebels. |
| traccio / suspensio / decapitacio (penalties) | drawing / hanging / beheading | the English penalties. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| vecorditer | in cowardice | keeping silent about the truth; classically senselessly. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| detinens | the one who withholds | withholder of what the pope claims, beside subtrahens 17.24. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. |
| artificanda | things to be worked up | the craftsman's materials, bought lawfully, against goods bought to be sold whole. |
| electores | electors | the cardinals who elect the pope; recurs through ch. 3. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| inpetracio | impetration | grants obtained by petition at the curia. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| directicare | set straight (our conjecture) | unknown word in the Chrysostom quotation; see the T note. |
| cardinalatus | cardinalate | the office of cardinal; no row. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| archicristiani | arch-Christians | those reputed the chief of Christians. |
| intestabilis | intestable | the canon's penalty, unable to make a will or bear witness. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| abuti | use (a thing not one's own) / misuse | the cleric's use of a wife or of secular lordship; the alms misused by the froward. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| archidiaconus | archdeacon | the fourth torturer; punned on archidiabolus arch-devil. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. |
| expugnatores (crucis expugnatorum elevacio) | assailants (the raising of the cross of assailants, a crusade) | the crusade against the censured. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| protelacio (vite) | prolonging | the accessory cause of Paul's appeal. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| penitencia pecuniaria | money penance | penance commuted for money; taxant plays on the canons' penitencie taxate. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| invalitudo (legis) | invalidity | the result of ch. VIII. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| debellacio | warring down | the wars abroad urged by the clergy; debellare has a row, the noun none. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| predonare | give away beforehand | the clergy surrendering goods before the rising; no row. |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| archidiabolus | arch-devil | pun on archidiaconus (AC so read); no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| confratres | confreres | the brethren of an order sharing suffrages; no row. |
| proselitus | proselyte | Douay Matt. 23:15; no row. |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. |
| religio simplex cristiana | the simple Christian religion | Christ's religion without the orders' additions; beside religio communis and religio primeva. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| persona collecta / globata / conglobata | the collective person / the person massed together | the order as one aggregate person; beside the aggregatus row (aggregate person). |
| sacratores accidencium | hallowers of accidents | Wyclif's name for the priests of Baal; beside consecratores accidentis and the sacrare row. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| proceres | great men | kept apart from the magnates row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| mamona | mammon | Luke 16:9 (Douay); only mammonicus has a row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. |
| infringibiliter | unbreakably | adverb of the infringibilis row. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| exhorbitare a | stray from | as in De blasphemia 73.2; no row. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| elemosinans populus | the people who give alms | verbal use, beside the noun elemosinans almsgiver. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| frontose | brazenly | with sine verecundia without shame. |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. |
| protervire | be stubborn | with protervus stubborn, Douay at 2 Tim. 3:4; the protervus row has obstinate, which is kept here for obstinatus 44.23. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| appetere | crave | kept apart from affectare desire. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| ut est bona | as it is good | the measure of ordered love. |
| irregularis (of a killer) | irregular | the canonical impediment; beside irregularitas; G note. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| increpare in confuso | rebuke in an indistinct way | under confuse / confusus. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| accusacio confusa | indistinct accusation | against a man named. |
| immunis, immunitas (a crimine) | free, freedom | not immunity. |
| scolaris | scholar | apart from scolasticus the schoolman. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| facilitare ad (observanciam) | make things easy for | the facilitare row with ad. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| excellencius (includere) | more eminently | of degree, not praise. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| securissimus (status) | most secure | superlative under the securitas row. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| integer (satisfaccio, sacramentum) | entire | against parcialis partial. |
| a forciori | from the stronger | pair of a pari from the equal. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| communissima religio cristianorum | the most common religion of Christians | beside religio communis. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| Scarioth | Iscariot | as in De blasphemia 05-b. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| equitatura | riding | the prelates' mounted state; no row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| occiduus | western | the church and pope of the West; beside the occidui row (we westerners). |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| plenarius, plenarie (potestas absolvendi) | plenary | of power; wave 1 has fully for the adverb. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| rex pacificus | the peaceful king | taken as Christ; C note. |
| clerus intrinsecus / extrinsecus | the clergy within / without | home clergy and that of the curia; the caput intrinsecum row is another sense. |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| inhiacio | gaping (after) | of the pope and his priests after worldly desires. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus misticum | mystical body | of any multitude of spirits; the row has only corpus Christi misticum. |
| corpus iuris | the body of law | the legists' phrase as a parallel; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| frontosus | brazen | adjective of the frontose row. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| temptabilis | who can be tempted | of the pope. |
| futura contingencia | future contingents | the schools' term, here touching the pope himself; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| sapere (perfeccionem, imperfeccionem) | savour of | recurs; no row. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| suffragari (apostolus sanctis) | aid | not intercession; doubtful, C note. |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| petulancia (carnis) | wantonness | contrary of the counsel of chastity; no row. |
| diminutus | diminished | of the founders' religion beside Christ's; no row. |
| incola | inhabitant | of the friars as residents under the lords' protection; no row. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| incolorate | without colour | without pretext of right; C note. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| machinatus | devised | passive sense of a deponent; C note. |
| licenciare | to license | verb of the licencia row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| fabrica (hominum) | handiwork | as the fabrica (Dei) row, here of idols. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| evacuare (dominacionem) | vacate | the evacuare row (evacuate) is the physician's; echoes 1 Cor. 15:24; C note 07 n. 5. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| cristianismus | Christendom | what the apostles built up; no row. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. |
| securare | assure | verb beside securus secure; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| evacuare | evacuate | the physician's term, of the body and of the sects; C note; no row. |
| ecclesia malignancium | the church of the malignant | already the rendering in nine places of the corpus, against Douay's assembly at Ps. 25:5; no row found. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| exteri | outsiders | those outside the order who defend it; T note. |
| impossibilire | make impossible | rare verb. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| prioratus | priorate | the office of prior; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| terminari (ad) | have its term in | of intention and devotion; no row. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| censura machinata | engineered censure | no row. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| anticristivus | antichristian | adjective of the anticristus row. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| monachus | monk | the second sect; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| miraculum | miracle | kept apart from mirabile wonder (251.2). |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| stipendia (for masses) | wages | by the stipendia row, here for celebrating for the dead. |
| irregularitates (plural) | irregularities | canonical bars from orders, by the irregularitas row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| communis opinio | the common opinion | set against the faith; by the opinio row. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| clerus sophisticus | sophistical clergy | with predicatores sophistici sophistical preachers (263.21). |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| secures armorum | axes of war | no row. |
| expugnacio (infidelium) | overcoming | not the expugnatores assailants row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| gentiles consuetudines | pagan customs | by the gentilitas row; Dialogus 26 has heathenism for gentilitas. |
| conglobatim; conglobatus (of young men) | in a mass; massed together | by the conglobata row. |
| terminare (an institution) | end | as at 249.3; no row. |
| electi | the elect | beside predestinati; no row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| status innaturalis | unnatural state | of the superior's office; no row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| elemosinaria libertas | freedom in almsgiving | liberality possible; C note; no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| occisor | killer | agent noun of the ruled occisio (killing); interemptor is slayer. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| integrare; integritas (ecclesie) | make whole; wholeness | the three-part church. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| conversacio | manner of life | "conversation". |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| irreligiositas | irreligion | Ruled 2026-10-02. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| amerciare; multacio | amerce; fine | Legal terms. |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| denominacio; denominare | naming; to name | The argument turns on it. |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| pars quantitativa | quantitative part | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| species specialissima | most special species | |
| persona successiva | successive person | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| rectiloqui | those who speak correctly | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| pars integralis | integral part | |
| res sacramenti | reality of the sacrament | |
| beatificacio | beatification | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| exequie | exequies | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| copia / habundancia | plenty / abundance | |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| palliacio; palliare | cloaking; to cloak | |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| archivicarius | archvicar | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| decretiste | decretists | The commentators on Gratian. |
| officiarii | officers | |
| religiositas | religiousness | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| primogenitura | primogeniture | |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". |
| criminosus | criminous man | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| dileccio | love | Kept apart from *caritas* "charity". |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| irregularitas | irregularity | Canonical impediment to orders or office. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| media (of an argument) | middle terms | |
| policia | polity | |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| demereri | to demerit | |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| bonificare | make good | |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". |
| vita suffraganea | the suffragan life | |
| pallium privilegii | cloak of privilege | Kept apart from *palliacio* "cloaking". |
| sacramentum cesareum | caesarean sacrament | Ironic. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| procuratorium | proctor's mandate | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| provisio (papal) | provision | |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| specularis prudencia | the prudence of a watchman | |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| est dare | one may posit | |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| fingere (a miracle) | feign | "imagine". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". |
| salubriter | wholesomely | |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| scandalizare (the saints) | defame | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| signum materiale | material sign | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 18-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-18-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-18-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "258.32–261.35"
divisions: "cap. 18 (heading 'CAPITULUM DECIMUM OCTAVUM.' at 258.0); part 1 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "911 words; 911 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n265–n268 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 18, part 1: [TITLE]

## ¶1 · 258.32–260.13

> [p. 258] Sed tercio mundialiter contra dicta arguitur, primo ex hoc quod bella tam crebro in scriptura sacra exemplata et per sanctos doctores approbata sunt ecclesie tam utilia quod sine illis non posset servari in sua iusticia, secundo predones et consequenter regna ex invasione gentis extere communiter sunt ditata, tercio pars militaris regnorum plurimum est ex armorum [p. 259] exercicio in strenuitate et aliis excellenciis diffamata et quarto cessantibus bellorum exerciciis incole regnorum nedum irruerent reciproce in se ipsis quod est periculosissimum, cum tamen omne regnum in se divisum specialiter per bella intestina desolabitur sed hostes forinseci insultibus non preventi caperent audaciam ad vecordes et desides invadendum. Aliter enim quinto non liceret pugnare pro presenti vel vim vi repellere, cum Deus precipit nedum invadere inimicos, sed per insidias ac decepciones ipsos opprimere, ut patet Josue VIII; et concordat Veritas Math. X, 34: Non veni, inquit, mittere pacem in terram sed gladium. Ex talibus evidenciis, ut predicit Veritas Math. XXIV, 6: Audituri estis prelia et opiniones bellorum. Quantum ad istud, certum est quod causa omnium istorum malorum est irreligiositas ex inordinata affeccione temporalium, quod Salvator exprimit Math. XXIV, 12: Et quoniam, inquit, habundavit iniquitas, refrigescet caritas multorum. Temporalia quidem nedum naturaliter sed mistice sunt frigida in effectu, quia illorum inordinata affeccio infrigidat spiritualiter mentem, que ipsis constringitur iudicium, si simplex fuerit, racione inmortalitatis ut antiquatur, fit forcior oculus. Oculus vero corporalis ac eius iudicium fit ex senectute debilior. Unde Apostolus II. Cor. IV, 16, licet is qui deforis est homo noster corrumpatur, tamen is qui intus est renovatur de die in diem. Sed oportet iuxta sentenciam Salvatoris Math. VI, 21 quod oculus sit simplex; vocant enim naturales corpora omogenia ut elementa simplicia, et geometri vocant lineam cuius quelibet pars est eiusdem denominacionis rectam. Quando ergo intencio interioris directe in Deum reflectitur, tunc est simplex, quando autem refrangitur aut reflectitur a creatura ad quam principaliter terminatur et hinc remisse reverberatur in lucem primam, tunc est etrogenia diversarum naturarum, secundum rectum et obliquum, et sic more visionis specularis quoad situm, distanciam et cetera accidencia plena erroribus; et cum oportet per radium visualem interioris hominis penetrantem irrefracte lumen refundi a prima regula que summe diligit equitatem, patet quod ad eius simplicitatem totum corpus activum [p. 260] lucidum erit, et ad eius declinacionem a perpendiculari erit totum iudicium tenebrosum. Hec racio quare minima bona erronee iudicamus maxima bona et econtra. Scribimus enim nomina nostra in terris et non in racionibus semper vivis et sic ad sensibilia solum attendimus, que indubie sunt minime bonitatis. Sic ergo abalienati sumus retrorsum a regula fidei Christiane. Videntes quod ex presumptuosa invasione succedit nobis semel prospere quoad mundum, aliud autem bonum propter defectum fidei non videmus sed condicionales impossibiles de futuro nobis incognito fabricamus, dicentes quod nisi sic fecerimus quitquid regula Christi dixerit deprimemur.

[ENGLISH]

## ¶2 · 260.14–260.22

> [p. 260] Sed quererem aliter arguentem utrum ista depressio foret dampnifera vel comodifera. Si secundo modo, foret racionabiliter amplectenda. Si primo modo, tunc lex Christi inutilis duceret suos observatores in precipicium; quod foret infidele dicere et blasfemum, ymmo desperacio de Christi subsidio observantibus legem suam. Et tamen in lege veteri scriptum est: Nullus speravit in Domino et confusus est, permansit in mandatis eius et derelictus est, Eccles. II, 11.

[ENGLISH]

## ¶3 · 260.23–260.35

> [p. 260] Quoad quintum quomodo licitum est vim vi repellere et specialiter non invadendo sed defendendo pugnando pro patria, dicunt decretiste concorditer quod hoc licet in continenti, cum moderamine inculpate tutele in continenti, quia insultante absente non licet postmodum machinari, quomodo retribuendo malum pro malo sibi nocebitur; lapsa enim est illacio iniurie in patriam et non superest remedium invasivum, sed in continenti dum inimicus est invadendo licet pro comodo utriusque partis insultum repellere, sed non quacunque repulsione, ymmo cum tanto moderamine quod tutela invasi exigat tantam repulsam, tunc enim non est culpabilis ab homine vel a Deo.

[ENGLISH]

## ¶4 · 260.36–261.35

> [p. 260] Et sub isto fuco palliant ecclesiastici per locum a simili, quod licet eis pugnare pro patria. Si, inquiunt, licitum est sic pugnare, ergo nobis. Sed utinam nos [p. 261] ecclesiastici cognosceremus fallaciam consequentis et acceptaremus pari medio quod licet nobis negociari, uxorari et omne genus; igitur non concludimus pari medio quod licet nobis negociari, opera facere quod licet laicis et per consequens debemus omnes penas civiles subire, supposito delicto ut laici. Non enim consonat equitati quod gaudeamus privilegio laycorum et tamen delinquendo horribilius ipsis laicis non faciamus emendam; hoc enim destrueret policiam et legem ewangelicam, cum devoluto toto regimine seculari ad clericos non foret qui subiret penam civilem vel ipsum infringeret. Erubescat igitur sacerdos Christi de ista argucia: Pugnandum est pro patria cum rectis circumstanciis, ergo pugnandum est sic clerico; licet fugere invadentem, ymmo detinere et defendere opprimendo, ergo invadere mutilando. Nam quodlibet horum priorum est vim vi repellere. Sed credo quod clerici obligati Christi consiliis non debent pugnare. Sed contra illud arguitur: Nam XV, questione V, 5 capitulo Auctoritatem sic scribit Nicolaus papa episcopis Gallie: Prefato fratri nostro filiisque Treverensis ecclesie illiusque defensoribus hec in mandatis damus, ut spirituale simul et materiali gladio tam diu malignos illos eorumque fautores insequantur, quousque cum integritate possessiones vel quecunque res ecclesie hoc pacto vel quocunque pacto distracte sunt seu direpte revocentur. Unde XXIII questione VIII sub auctoritate beati Gregorii idem consulitur, ut patet capitulo Et quidem; et capitulo Si in morte. Et confirmatur ex dicto Crisostomi super Matheum Omelia XVII, posito in eadem questione VIII, sub hiis verbis: Occidit Finees hominem et reputatum est ei ad iusticiam. Abraham vero non solum homicida, verum eciam parricida Deo magis placuit. Multa sunt talia dicta ex quibus concluditur quod licet clericis eciam Romano pontifici pugnare pro iure ecclesie.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 258:
3. post. Rectius: propter.
7. Cod.: et.
20. Cod.: spiritu sancto forti.
21. Cod.: auretenus.
35. Cod.: possent.
---

p. 259:
5. Cod.: desolabuntur.
9. Cod.: cum twice.
35. Cod.: etromogenia.
---

p. 260:
2, 3. quare - iudicamus in marg.
14. Cod.: arguente.
19, 20. Cod.: Et cum.
23. Quoad quintum in marg.; ib. in marg.: vim vi repellere.
29, 30. Cod.: in preteritum. In marg.: correxit: In patriam
33, 34. tanto — invasi in marg. In marg.: Clericus non debet pugnare in propria persona in nulla causa.
---

p. 261:
14. Rectius: fugare.
21. Cod.: Crevensis ecclesie.
24. Cod.: possessos.
29. Cod.: morte.
30. Cod.: Danielis XVII. Correxit in marg. Omelia.
33. Cod.: primicida. Correxit in marg.
---
19. Decreti Secunda Pars, Causa XV, Quaestio IV, Cap. II.
28. Non capitulo Et quidem, sed Ut pridem. Cap. XVII.
29. Cap. XX.
30. Ibidem Cap. XIV.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 258: nec in spiritu forti nec in commocione nec in igne | Dominus, sed in s.bilo aure tenuis, et ibidem Dominus.
p. 259: omne regnum in se di- '? visum | Non veni, | mittere pacem in terram sed gladium. | Audituri estis prelia et opiniones bellorum. | habundavit iniquitas, refrigescet caritas multorum. | licet is qui deforis est homo noster corrumpatur, tamen is qui intus est renovatur de die in diem. | quod oculus sit simplex;
p. 260: Nullus speravit in | Domino et confusus est, permansit in mandatis eius et derelictus est, | Scribimus nomina nostra in terris. | Quesiio acuta ad pugnantes. | vim vi repellere. 00. | in preteritum.
p. 261: Prefato fratri nostro filiisque Treverensis ecclesie illiusque defensoribus hec in mandatis damus, ut spirituale simul et materiali gladio tam diu malignos illos eorumque fautores insequantur, quousque cum integritate possessiones | vel quecunque res ecclesie hoc pacto vel quocunque pacto distracte sunt seu direpte revocentur. | Si in morte. | Occidit Finees | hominem et reputatum est ei ad iusticiam. Abraham vero non solum homicida, verum eciam parricida Deo magis placuit.
```

---

## Chunk 18-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-18-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-18-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "261.36–265.31"
divisions: "cap. 18 (heading 'CAPITULUM DECIMUM OCTAVUM.' at 258.0); part 2 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1100 words; 1100 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n268–n272 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 18, part 2: [TITLE]

## ¶1 · 261.36–263.7

> [p. 261] Sed notandum quod aliud est pugnare et aliud consulere ad pugnandum, aliud clericum pugnare et aliud [p. 262] laycum, aliud sacerdotem pugnare in veteri testamento et aliud in novo testamento, aliud in causa Dei et aliud in causa et auctoritate propria. Ideo subdit decretum capitulo Occidit: Non sola igitur respiciamus ad opera sed ad tempus et ad causam, ad voluntatem personarum quoque, differenciam et quantacunque alia ipsis operibus accidunt diligentissime requiremus. Non enim possumus ad veritatem aliter pervenire. Videtur ergo michi quod illicitum est cuicunque sacerdoti Christi pugnare in persona propria in quacunque causa, licet posset ad pugnam prudenter consulere et pugnis spirituali suffragio interesse. Patet prima pars XXIII questione VIII de episcopis et sex capitulis sequentibus. Et idem tenet Archidyaconus in Rosario allegans ad hoc leges multiplices. Racio autem scripture in hoc stat, quod sacerdotes Christi debent imitari magistrum suum in vita quantum sufficit; Christus autem quando potuit se defendere et vindicari de hostibus pertulit et adversariis benefecit. Ideo sacerdotes Christi debent facere similiter, et in ista leccione instructi sunt omnes Christi apostoli, martires et sancti confessores equanimiter pacientes iniurias. Unde Luc. IX legitur quod cum discipuli paterentur repulsam a Samaritanis eciam quantum ad victum eo quod erant peregrinantes in Jerusalem quod fuit Samaritanis odibilis, eo quod posuerunt in monte Garisim sit orandum (ut patet Joh. IV): Cum vidissent, inquit, discipuli eius Jacobus et Johannes, dixerunt: Domine vis ut ignis descendat de celo et consumat eos, sicut Elias fecit, et patet hystoria IV. Reg. I capitulo. Et conversus increpavit eos dicens: Nescitis cuius spiritus estis; filius enim hominis non venit animas hominum perdere sed salvare. Omnes enim sacerdotes Christi debent esse unus spiritus per eius adhesionem et facere quantum sufficit conformiter factis suis et specialiter paciendo iniurias. Unde Math. XII, 18 de ipso scribitur secundum vaticinium Ysai XLII, 1: Ecce puer meus electus quem elegi, dilectus meus, in quo bene complacuit anime mee, ponam spiritum meum super eum et iudicium gentibus invitabit; non contendet, clamabit [p. 263] neque aliquis in plateis audiet vocem eius, arundinem conquassatam non confringet et linum fumigans non extinguet donec eiciet ad victoriam iudicium: Ecce scola Christi non volens vel canem percutere, sed vindictam ad honorem Dei usque ad finale iudicium reservare iuxta illud Rom. XII, 19: Michi vindicta et ego retribuam.

[ENGLISH]

## ¶2 · 263.8–264.6

> [p. 263] Unde Math. XXVI, 52—53 postquam docuit Petrum ponere gladium suum in locum suum, innuit quod ad hoc passus est ut exemplaret suis pacienciam usque ad mortem, cum tamen si voluisset posset facillime restitisse; ideo subditur: An putas quia non possum rogare patrem et exhiberet michi modo plusquam duodecim legiones angelorum? Et super isto precepto Christi Joh. XVIII, 11 dicto Petro: Mitte gladium tuum in vaginam tuam, fundantur dicta Bernhardi, Lyncolniensis et aliorum, quod illicitum est clerico et specialiter domino pape pugnare. Dicit Bernhardus libro IV ad Eugenium quod papa nedum debet oves pascere sed dracones et scorpiones aggredi, sed verbo non ferro. Quid, inquit, tu denuo gladium usurpare temptas quem semel iussus es reponere in vaginam? Et sequitur: Ymmo vero arripere gladium, qui tibi ad feriendum creditus est, scilicet verbum, et vulnera ad salutem. Et super istis fundatur religiositas legum elaboratarum humanitus de non bellando clericis, ymmo quod incurrunt irregularitatem, dum de bellis seculariter se intromittunt. Nam III Decretalium capitulo Ne clerici vel monachi sic scribitur: Sentenciam sanguinis nullus clericus dictet aut proferat sive sanguinis vindictam exerceat aut ubi exerceatur intersit. Si quis autem huiusmodi occasione statuti ecclesiis vel ecclesiasticis personis aliquod presumpserit deferre dispendium, per censuras ecclesiasticas compescatur. Nec quisquam clericus litteras dictet aut scribat pro vindicta sanguinis destinandas. Unde post prohibetur ne clericus infra sacros ordines bellatoribus preponatur, vel [p. 264] artem chirurgie aut alias a bellatoribus affectatas exerceat. Et pena additur eodem titulo capitulo Clericis: Prohibemus, inquit, consilium ne clerici in sacris ordinibus constituti aut per se truncaciones membrorum faciant aut iudicent inferendas. Quod si quis tale fecerit, honore privetur et loco.

[ENGLISH]

## ¶3 · 264.7–264.10

> [p. 264] Posterius aut invalescente dotacione ecclesie et crescente cupiditate clericorum ex accumulacione temporalium zelus vindicandi incanduit, cum incendium ex apposicione combustibilium maioratur.

[ENGLISH]

## ¶4 · 264.11–264.23

> [p. 264] Unde in VI Decretalium sub auctoritate Bonifacii sic scribitur: Prelatis vel clericis quibuscunque qui de laycis suis malefactoribus querelam penes secularem iudicem deponentes petunt emendam sibi fieri et provideri, ne contra eos de cetero talia presumantur protestando expresse quod ad vindictam seu penam sanguinis non intenderent, imputari non debet quamvis vel in tali casu de iure debet pena sanguinis erogari, si iudex illis mortem inferat iusticia exigente. Alioquin si prelati vel clerici propter metum huiusmodi, quia iudex ad penam sanguinis posset procedere, de suis malefactoribus conqueri taliter non auderent, daretur plerisque materia trucidandi eosdem et ipsorum bona libere depredandi.

[ENGLISH]

## ¶5 · 264.24–265.5

> [p. 264] Ecce quomodo si in primitiva ecclesia sancti libenter martirium sustulerunt et rapinam bonorum cum gaudiis susceperunt, secundo refrigescente fide, spe et caritate ex affeccione temporalium introducta temptavit clerus contra sic iniuriantes per censuras procedere, sed tercio cum nec sic pacifici sunt clerici de mamona eis innaturaliter conglobata ordinatum est quod possunt pro iniuriis personalibus et pecuniariis et in causa sanguinis inpetuosissime inpetere adversarios in effectu. Numquid non sophisma est? Ego ago ad hoc instantissime per media infringibilia, ut hostis meus suspendatur, occidatur vel mutiletur, sed excusatus sum, quia non manu propria vel meo iudicio iusticia est completa. Revera nec sic facit rex, miles vel alius dominus [p. 265] secularis, quia cum ex persecucione in causa sanguinis efficitur irregularis. Hoc enim est irregularius quam si nude scribat litteram, legat vel consenciat vel intersit, cum sit causa originaliter movens, ut proximus taliter puniatur.

[ENGLISH]

## ¶6 · 265.6–265.31

> [p. 265] Nec valet secundum sophisma quod intenditur non vindicta persone iniuriantis sed iusticie complementum. Nam cum scitur mortem aut mutilacionem ad talem accusacionem legaliter consequi, manifestum est quod intendens antecedens implicite intendit et consequens. Aliter enim posset peccator sophisticare cum Deo, quod nunquam vult vel intendit peccare sed vult actum vel ommissionem placentem quod nec vellet esse peccatum nec peccatum aliquod implicare; ideo attendendum est ad istam maximam in Sexto De Regulis Juris cum quid prohibetur omnia que sequuntur ex isto; cuius racio est secundum glossam: Si quis exclusus est a toto, et a qualibet parte et quolibet sequente, ymmo prohibito aliquo et ea prohibentur per que pervenitur ad illud; quod patet ex per se notis. Si enim michi non licet facere suum antecedens vel quodcunque convertibile cum eodem, cum ergo non licet sacerdoti Christi auctorisare in persona propria facere vel opere civili consentire mutilacioni, vel morti quotlibet antecedens hoc inferens est illicitum. Quid ergo valet fingere (ut audivi de quibusdam episcopis) quod non sunt rei sanguinis, quia non dicunt vel faciunt in persona propria explicite quod reus criminis occidatur, sed ipsis consultis in causa propria benedicunt servis suis in hoc, dantes eis signum aliunde expositum, ut accusatus de crimine occidatur. Hoc enim est autenticatum iudicium.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 261:
14. Rectius: fugare.
21. Cod.: Crevensis ecclesie.
24. Cod.: possessos.
29. Cod.: morte.
30. Cod.: Danielis XVII. Correxit in marg. Omelia.
33. Cod.: primicida. Correxit in marg.
---
19. Decreti Secunda Pars, Causa XV, Quaestio IV, Cap. II.
28. Non capitulo Et quidem, sed Ut pridem. Cap. XVII.
29. Cap. XX.
30. Ibidem Cap. XIV.

p. 262:
4. Cod.: solum.
16. Cod.: imitare.
26. Cod.: Gaisini.
---
4. l. c.
13. Quaestio VIII Gratianus cap. I—VI.
26. Recte Lucae IX, 54—56.

p. 263:
1. Cod.: arudinem.
4. Cod.: non violente.
3. ciciet. Rectius: educet.
11. Cod.: mortem tum cum voluisset.
24. ad salutem et in marg.; ib.: In marg.: Gladium materialem papa non debet usurpare.
32. Cod.: aliquid. corr. in marg. aliud; sed in decretali: aliquod.
34. Cod : literam.
---
18. Sti Bernardi De Consideratione liber IV pag. 1036 (Ed. Basil. 1566).
28. Decret. Greg. IX tit. L, cap. IX.

p. 264:
1. Cod.: cicurgie.
9. Cod.: cum incendium quod.
33. Cod.: sophista.
---
2. Ibid. cap. V.
11. Sexti Decret. lib. V. tit. IV. De Homicidio, cap. II.

p. 265:
7. Excusacio clericorum qua protestantur quandoque.
19. Cod.: aut quo.
32, 33. Cod.: quodlibet.
34. Cod : clericandis.
---
15. In Regulis Juris Sexti haec regula non habetur.
18. Regula LXXX: In toto partem non est dubium contineri.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 261: Prefato fratri nostro filiisque Treverensis ecclesie illiusque defensoribus hec in mandatis damus, ut spirituale simul et materiali gladio tam diu malignos illos eorumque fautores insequantur, quousque cum integritate possessiones | vel quecunque res ecclesie hoc pacto vel quocunque pacto distracte sunt seu direpte revocentur. | Si in morte. | Occidit Finees | hominem et reputatum est ei ad iusticiam. Abraham vero non solum homicida, verum eciam parricida Deo magis placuit.
p. 262: Occidit: Non sota igitur respiciamus ad opera sed ad tempus et ad causam, ad voluntatem personarum | quoque, dijfferenciam et quantacunque alia ipsis operibus accidunt diligentissime requiremus. Non enim possumus ad veritatem aliter pervenire. | Cum vidissent, | discipuli eius Jacobus et Johannes, dixerunt: Domine vis ut ignis descendat de celo et consumat eos, sicut Elias fecit, | Et conversus increpavit eos dicens: NescitisZo cuius spiritus estis; filius enim hominis non venit animas hominum perdere sed salvare. | Ecce puer meus electus quem elegi, dilectus meus, in quo bene complacuit anime mee, ponam spiritum meum super eum et iudicium gentibus invitabit; non contendet, clamabit
p. 263: neque aliqu.s in plateis audiet vocem eius } arundinem conquassatam non confringet et linum fumigans non extinguet donec eiciet ad victoriaw iudicium: | Michi vindicta et ego retribuam. | ponere gladium suum in \ locum suum, | An putas quia non possum rogare patrem et exhiberet michi modo plusquam duodecim legiones angelorum? | Mitte gladium tuum in vaginam tuam, | quod papa nedum debet oves pascere sed dracones et scorpiones | aggredi, sed verbo non ferro. Qitid, | tu denuo gladium usurpare temptas qitem semel iussus es reponere in vaginam? | Ymmo vero arripere gladium, qui tibi ad feriendum creditus est, scilicet verbum, et vulnera ad salutem. | Ne clerici vel monachi | Sentenciam sanguinis nullus clericus dictet aut proferat | sive sanguinis vindictam exerceat aut ubi exerceatur intersit. Si quis autem huitismodi occasione statuti ecclesiis vel ecclesiasticis personis aliquod presumpserit deferre dispendium, per censuras ecclesiasticas compescatur, Nec quisquam clericus litteras dictet aut scribat pro vindicta | sanguinis destinandas. | clericus infra sacros ordines bellatoribus preponatur, vel
p. 264: artem chirurgie aut alias a bellatoribus affectatas exerceat. | Clericis: Prohibemus, | consilium ne clerici in sacris ordinibus constituti aut per se truncaciones membrorum faciant aut iudicent inferendas. Quod si quis tale fecerit, honore | privetur et loco. | Prelatis vel clericis quibuscunque qui de laycis suis malefactoribus querelam penes secularem iudicem deponentes petunt emendam sibi fieri et provideri, ne contra eos de cetero talia presumantur protestando | expresse quod ad vindictam seu penam sanguinis non intenderent, imputari non debet quamvis vel in tali casu de iure debet pena sanguinis erogari, si iudex illis mortem inferat iusticia exigente. Alioquin st prelati vcl clerici propter metum huiusmodi, quia iudex ad penam sanguinis | posset procedere, de suis malefactoribus conqueri taliter non auderent, daretur plerisque materia trucidandi eosdem et ipsorum bona libere depredandi. | Zelus vindicandi non incdnduit in clericis; | (Uerici in causa sanguinis non agant.
p. 265: cum quid prohibetur omnia que sequuntur ex isto; | Excusacio clericorum qua protest.tntur qudndoque. | aut quo.
```

---

## Chunk 18-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-18-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-18-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "265.32–269.35"
divisions: "cap. 18 (heading 'CAPITULUM DECIMUM OCTAVUM.' at 258.0); part 3 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1142 words; 1141 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n272–n276 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 18, part 3: [TITLE]

## ¶1 · 265.32–266.8

> [p. 265] Nec valet tercius fucus sophisticus quo dicitur quod licet iam factis episcopis in causa ecclesie, que non licet clericis in causa propria, cum multa que non impediunt contracta diminuunt contrahenda. Nam multa sunt laicis licita in causa ecclesie, que clericis forent illicita. Ideo non videtur: Si licet episcopis taliter [p. 266] auctorisare homicidia, quin licet eis pugnare in persona propria et per consequens exercere quoscunque actus civiles licitos in laycis personis. Nam pocius episcopi cum re ceperunt ampliora carismata sunt obligaciores ad opera irregularia quam sunt inferiori ordine clericatus. Ideo episcopis interdicunt leges actus in causa sanguinis, ad denotandum quod ipsis principaliter pertinet in paciencia iniurie sequi Christum.

[ENGLISH]

## ¶2 · 266.9–267.13

> [p. 266] Non enim licet Christiano exercere iudicium vel opus aliquod nisi in causa ecclesie, quia omnis causa extrinseca est prophana. Ymmo si attendimus, nostri clerici tam in proprio quam in communi habentes iurisdiciones huiusmodi seculares, tam seculariter in effectu occupant possessiones ut proprias sicut domini temporales. Si ergo decretales sancte prohibent, ne clerici vel monachi secularibus officiis sive negociis se inmisceant, ut patet III decretalium de quindecim negociis secularibus prohibitis omnibus ministris altaris domini nostri Jesu Christi, cum pugnare per se vel procuratore pro civili dominio, suspendere homines auctoritative sit actus summe civilis imperatorius vel regalis, videtur quod dedecet omnem clericum eciam Romanum pontificem, quia enim iuxta veram diffinicionem decretalis quitquid plus iusto appetit homo, dum ipsum occupat turpe lucrum est, patet quod omnes divicie quibus clericus abutitur vel quibus non prodest ad edificandum ecclesiam in virtutibus, sunt sibi ut sic turpe lucrum. Ex quibus forte inferri poterit quod omnis civilis dominacio in clerico saperet turpe lucrum. Cum ergo turpe lucrum sit precio conducere contendentes pro temporalibus preternecessariis, quomodo non foret bellandum membris ecclesie pro domino seculari? Non enim licet pugnare pro bonis alicuius persone sine auctoritate eiusdem persone, cui primo conveniunt, quia hoc foret accipere gladium, ut exponitur in decretis XXIII, questione IV, Ille. Cum ergo papa non [p. 267] habet auctoritatem Cristi nec universalis ecclesie ad sic pugnandum, ymmo pars ecclesie occupans illa bona a probabili est plurior et iustior quam pars actrix, videtur quod illicite ad magnam perturbacionem ecclesie sunt bella huiusmodi procurata. Et patet consideranti successus temporum quod invaluerunt prelia secundum Christi vaticinium et specialiter in clero disponente ad Antichristum qui erit quarto demonium meridianum. Tollamus ergo fastum et avariciam a clero et iudicamus humilitatem et caritatem, et pacificabitur ecclesia. Unde Jacob. IV, 1: Unde bella et lites in vobis, nonne ex concupiscenciis vestris, que militant in mentibus vestris, concupiscencias dico temporalium et honorum.

[ENGLISH]

## ¶3 · 267.14–267.22

> [p. 267] Ex istis videtur michi quod consulere ad bella et in causa propria vel causa domini secularis principaliter pro seculari dominio dedecet sacerdotem. Patet ex hoc quod infert irregularitatem, dicente decretali in Sexto De homicidio: Is qui mandat aliquem verberari, licet expresse inhibeat ne occidatur vel membro aliquo mutiletur, irregularis efficiatur, si mandatorius fines mandati excedens mutilet vel occidat, cum mandando in culpa fuerit et hoc invenire posse debuerat cogitare.

[ENGLISH]

## ¶4 · 267.23–267.25

> [p. 267] Pro declaracione illius oportet notare declarandum libro proximo quod illicitum est cuicunque clerico civiliter dominari.

[ENGLISH]

## ¶5 · 267.26–269.35

> [p. 267] Secundo notandum quod quicunque plus temporale dominium quam proximum eciam inimicum diligit ex hoc peccat. Ex hoc quidem mandator est sic culpabilis propter defectum caritatis quod deficit a iure dominii vendicati et per consequens inhiat turpi lucro. In causa autem fidei potest sacerdos consulere bellare contra barbaros obstinatos, ut patet capitulo proximo. Et sic intelliguntur leges in oppositum allegande. Non autem licet pro temporalibus pure sic pugnare et sic forte si quis auderet dicere, credi posset quod dominus papa et cardinales nec non et domini episcopi Anglie propter cecam eorum exhortacionem et consilium ad bellandum sunt nimium innaturales, ideo forte tantum [p. 268] turbatur ecclesia; nam consilium ad multas iniurias contra consilium Christi. Quod si obicitur dominum papam, episcopum et abbates habere iurisdicionem temporalem ad suspendendum et quomodolibet occidendum homines secundum iura civilia, videtur michi quod domini seculares penes quos residet capitale dominium auctoritative hec faciunt et clerici ministrant in nomine dominorum suorum personis laicis hoc exequentibus stipendia de elemosinis dominorum quas occupant. De hoc in XXV capitulo Vᵗⁱ libri. Et forte iste est sensus decretalis in VI. Ne clerici vel monachi negociis secularibus se inmisceant, capitulo, Episcopus sub auctoritate Bonifacii octavi: Episcopus, inquit, seu quicunque prelatus alius vel clericus iurisdicionem obtinens temporalem, si homicidio aut alio malefacto ab aliquibus in sua iurisdicione commisso balivo suo aut alio cuicunque iniungat ut super hoc veritatem inquirens iusticie debitum exequatur, irregularis censeri non debet, quamvis ipse balivus vel alius contra malefactores ad penam sanguinis processit iusticia mediante. Nam licet clericis causas sanguinis agitare non liceat, eas tamen cum iurisdicionem obtinent temporalem, debent et possunt irregularitatis metu cessante aliis delegare. Ubi glossa distinguit de clero procedente in causa qua devenitur ad penam sanguinis. Nam vel facit hoc ut pars et tunc fit irregularis, aut ut superior layco committendo ut hic tunc excusatur ab irregularitate. Absit, inquit, ut ea que propter bonum et licitum facimus ut debemus si quid propter hoc preter nostram voluntatem venerit, quitquid mali acciderit, illud nobis inputetur XXIII questione V. De occidendo. Et veritas est Augustinus diffuse declarat, quod nemo faceret artificium aliquod, si eo ipso quo aliquis ex ullo opere capit occasionem delinquendi, foret sibi delictum inputandum. Sed secus est in proposito, quando quis in nomine proprio facit prosequi ad penam sanguinis, cum secundum regulam iuris quod alicui homini non licet suo nomine, [p. 269] nec alieno licebit. Ideo videtur michi quod clericus prosequeretur nec per se nec per procuratorem in causa propria de bonis fortune vel iniuriacione in bonis nature sicut in bonis gracie licet prosequi in nomine Dei. Et sic oportet fundare quod nos clerici debemus sic facere, scilicet prosequi in causa sanguinis ad hanc penam. Et istud credo nunquam fundabitur ex sacra scriptura. Palliatum est tamen post dotacionem ecclesie per magna dominia secularia quod auctoritate domini secularis ut imperatoris vel regis clericus potest permittere sumptibus elemosine quam occupat secundum iura humana ministros laycos pro illo dominio exequi penam iuris; papa tamen non consentiret isti sentencie ne videretur in temporalibus inferior imperatore. Et ex hoc contingit irregularis contencio in ecclesia que est tanta vel peior quam si clerici in persona propria huiusmodi irregularitatem adimplerent. Nec credo quod ista irregularitas umquam evacuabitur ab ecclesia, antequam ab onere temporalium sit exuta. Unde Johannes Andree super illa decretali Episcopis inquit: Dicit Hostiensis super capitulo episcopis, quod sibi placeret aut quod daretur clericis licencia tales causas iudicandi per se ipsos aut talium causarum potestas ipsis clericis tolleretur, cum commissio sit contra ius de officio eius, cui mandata est iurisdicio lege prima; videtur enim quod clericis possunt competere talia iudicia et opere executa; cum sint tam iusta quam meritoria sicut fingitur. Unde non occurrit michi quare clerici incurrerent irregularitatem ex infliccione pene sanguinis, nisi vel propter peccatum concomitans vel maiorem inferioritatem irreligiositatis quam deceat sacerdotem. Sic enim David prohibitus est edificare templum Domino, quia vir sanguinum fuit, ut patet I. Paralip. XXII, sed Salomon filius eius rex pacificus fuit ad illud officium reservatus.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 265:
7. Excusacio clericorum qua protestantur quandoque.
19. Cod.: aut quo.
32, 33. Cod.: quodlibet.
34. Cod : clericandis.
---
15. In Regulis Juris Sexti haec regula non habetur.
18. Regula LXXX: In toto partem non est dubium contineri.

p. 266:
3. Cod.: post episcopum.
17. Rectius (ut videtur) III Decretalium Cap. XV; vide infra.
21. In marg.: Turpe lucrum.
---
17. Cf. Decret. Cregor. IX Lib. III. Tit. II, De Vita et Honestate Clericorum cap. XV.
36. Cap. XXXVI.

p. 267:
2. Cod.: ecclesia.
3 pluralior(?).
7. Cod.: vaticinum
8. quarto; sic. cod. In marg.: Demonium meridianum.
12. In marg.: In membris.
21. Cod.: mandato.
---
18. titul. IV, cap. III.

p. 268:
10. Cod.: est deest.
13. In marg.: 8ᵐⁱ.
15. Cod.: sed homicidio.
21. Cod.: causas. Corr. in marg.
23. Cod.: metu instantis aliis.
24. Cod.: protestante. Corr. in marg.
25. Cod.: sanguis.
---
10. Tit. XXIV, Cap. III.
31. Quam decretalem istius quaestionis auctor putaverit haud facile cognoscitur.

p. 269:
1. Cod: aliquo modo; correxit in marg.
22. Cod.: per se iudicandi per se ipsos.
---
20. Johannes Andreae Cf. Schulte, Geschichte der Quellen und Literatur des canonischen Rechtes II, 205—229.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 265: cum quid prohibetur omnia que sequuntur ex isto; | Excusacio clericorum qua protest.tntur qudndoque. | aut quo.
p. 266: quitquid plus iusto appetit homo, dum ipsum occupat turpe lucrum est, | Negocia secularia prohibita clericis. | Omnis civitis dominacio turpe lucrum.
p. 267: Unde bella et lites in vobis, nonne ex concupiscenciis vestris, que militant in mentibus vestris, | Is qui mandat aliquem verberari, licet expresse inhibeat ne occidatur vel membro aliquo muti- | letur, irregularis efficiatur, si mandatorius fines mandati excedens mutilet vel occidat, cum mandando in culpa fuerit et hoc invenire posse debuerat cogitare. | Ecclesia perturbacio in clero, unde originatur. | Demonium meridianum. | ln membris. 91.
p. 268: Ne clerici vel monachi negociis secularibus se inmisceant, | seu quicunque prelatus alius vel clericus iurisdicionem obtinens temporalem, si homicidio aut alio malefacto ab aliquibus in | sua iurisdicione commisso balivo suo aut alio cuicunque in:ungat ut super hoc veritatem inquirens iusticie debitum exequatur y irregularis censeri non debet, quamvis ipse balivus vel alius contra malefactores ad penam sanguinis processit iusticia mediante. Nam licet cleri- | cis causas sanguinis agitare non liceat, eas tamen cum iurisdicionem obtinent temporalem^ debent et possunt irregularitatis metu cessante aliis delegare. | De occidendo.
p. 269: Dicit Hostiensis super capitulo episcopis, quod sibi placeret aut quod daretur clericis licencia tales causas iudicandi per se ipsos aut talium causarum potestas ipsis clericis tolleretur, cum commissio sit contra ius de officio eius, cui 2d mandata est iurisdicio lege prima; videtur enim quod clericis possunt competere talia iudicia et opere executa; cum sint tam iusta quam meritoria sicut fingitur.
```

---

## Chunk 18-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-18-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-18-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "269.36–272.9"
divisions: "cap. 18 (heading 'CAPITULUM DECIMUM OCTAVUM.' at 258.0); part 4 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "663 words; 663 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n276–n279 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 18, part 4: [TITLE]

## ¶1 · 269.36–271.2

> [p. 269] Si ergo edificacio templi materialis fuit prohibita viro sanguinum, quanto magis sacerdoti qui debet quotidie preparare templum Christo quem conficit; dedecet [p. 270] tale carnificium, nec est magna religiositas sic furem occidere, cum pena excommunicacionis, proscripcionis, incarceracionis vel abhominacionis foret ewangelio Christi conformior, ut patet supra capitulo huius IV° in exponendo illud Math. XVIII, 15. Si peccaverit in te frater tuus. Modica, inquam, religiositas videtur abbatem suspendere penitentem pro duobus solidis furatis, cuius furti forte idem abbas per iniustam detencionem elemosine est in causa. Et tamen audivi de quodam qui suspendi fecit immunem pro possessione iurisdicionis huiusmodi acquirenda; racio igitur irregularitatis stat in illo: Omnia bona sacerdotum Christi debent esse communia, sed occidere homines pro usu temporalium que debent esse occisis communia est actus civilis maxime severitatis. Ideo dedecet sacerdotem obligatum ad consilia Christi cum contrariatur eis, ut patet capitulo XIII huius 4ᵗⁱ et duobus sequentibus. Si enim sacerdos Christi debet laborare ut omnia bona ecclesie sint cuicunque indigenti communia, quomodo licenter acceptat proprietatem civilem, que vix potest salvari in layca persona? Nonne omne huiusmodi est turpe lucrum, cum sit preternecessarium ad sacerdotis officium? Quod patet ex hoc, quod beati pape, episcopi et abbates sine tali dominio vel exaccione subditorum compleverunt sacerdotis officium; quod moderni nedum omittunt propter affeccionem temporalium dominiorum. Igitur iuxta dicta est lucrum turpissimum. Nec valet sophisma quo solicite committitur aliis potestas procuratoria que in persona propria non habetur, quia non videtur nisi ypocritica dominacio palliata. Sicut enim consencientes et agentes in facinore sunt pariter puniendi, ita videtur quod auctoritates et exequentes opus irregulare, sive sit meritorium sive demeritorium, par ticipant et mercede. Unde non inveni quod Christus vel aliquis eius apostolus auctorisavit humanitus in causa propria penam talem, ut patet de Juda Scarioth et Judeis ipsum occidentibus, quos permisit ut homo et auctorisavit ut Deus per se ipsos vel laicos laniari. Sed in causa Dei voluit induratos occidi, ut patet de [p. 271] Anania et Saphira Act. IV, non manu Petri episcopi, sed Dei miraculo.

[ENGLISH]

## ¶2 · 271.3–271.23

> [p. 271] Et sic licet inquisitoribus heretice pravitatis ferre sentenciam, licet sciant hereticum statim occidendum; nec incurrunt inde irregularitatem, quia pure causa Dei est et non propria pro temporalibus vel iniuria personali; hoc tamen limitatur secundum leges humanas laicis exequendum. Nec incurrunt inde irregularitatem, ut estimo sicut incurrerent, si causa hominis sit commixta. Scio tamen quod cupiditas clericorum ita invaluit, quod pro omni iniuria eciam pretensa volunt exequi usque ad mortem sub pallio cause Dei. Cuius triplex est medium, primo inponere homini hereticam pravitatem et post sentenciam iudicum corruptorum vel ignarorum quantumcunque Christianum comburere. Secundo excommunicare hominem et post duos menses ipsum incarcerare ut vel sic finaliter sit extinctus, et tercio inponere homini quod sit hostis ecclesie, eo ipso quod secundum legem nature impedit cursum sue petulancie et sic procurare ipsum occidere in tantum quod nisi gracia Dei ordinet de remedio appellando cum Paulo ad Cesarem per processum temporis extinguentur fideles ecclesie, ypocrisi ecclesie malignancium prevalente.

[ENGLISH]

## ¶3 · 271.24–272.9

> [p. 271] Redeundo ergo ad propositum videtur michi quod ecclesia nullo modo pugnaret, excommunicaret vel contenderet principaliter pro temporalibus nec pro iure ab ipsa sequente; sed cum sint elemosine secularium humiliter cum oracione pro persequentibus, sinerent ipsa rapi, iuxta illud Rom. XII, 19: Non vosmet ipsos defendentes karissimi, sed date locum ire, scriptum est enim: Michi vindicta et ego retribuam, dicit Dominus. Si esurierit inimicus tuus, ciba illum. Et sic videtur michi: adveniente depopulacione patrie per barbaros via securior foret iniurias pati humiliter quam resistere vel debellare viriliter, quia iuxta primam viam occisus subiret gloriosum martirium; quod foret sibi prestancius quam omnia bona fortune vel nature caduca; sed resistendo vel expugnando exponeret se periculo multiplici. Nam ex uno latere ignorat si regnum vel populus [p. 272] suus iniuste occupat bona Dei, sic quod meretur iusto Dei iudicio taliter spoliari. Ex alio latere nescit si repugnando perdet bonum virtutis vel scandalisabit inimicos quod non faceret pro omnibus bonis mundi, et facta tota resistencia secundum humanam prudenciam, non adveniret ad tantum bonum sicut consequeretur martirium. Qua ergo fronte inniteremur humano consilio tam ambiguo, dimittendo tam salubre et securum divinum consilium?

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 269:
1. Cod: aliquo modo; correxit in marg.
22. Cod.: per se iudicandi per se ipsos.
---
20. Johannes Andreae Cf. Schulte, Geschichte der Quellen und Literatur des canonischen Rechtes II, 205—229.

p. 270:
8. furti in marg.; in textu: facti.
14. Cod.: esse deest.
[?27]. In marg.: lucrum turpissimum.
30. Cod.: dominata.
---
17. Vid. supra p. 145—209.

p. 271:
1. In textu: de Anania et Azaria. Correxit in marg. Act. V.
11. Cod.: protensa. In marg.: In causa Dei quid liceat.
37. bona in marg.
---

p. 272:
6. Cod.: veniretur. Corr. in marg.
10. Cod.: Joh. XII. Corr. in marg.
16. Cod.: in sanctis.
18. Cod : quid deest. Addidi.
21. Cod.: marteriores. In marg.: Fugere licet quandoque.
27. Cod.: in possibilitate.
28. In marg.: Triplex medium.
31. tenere in marg.; in textu tuere extinct.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 269: Dicit Hostiensis super capitulo episcopis, quod sibi placeret aut quod daretur clericis licencia tales causas iudicandi per se ipsos aut talium causarum potestas ipsis clericis tolleretur, cum commissio sit contra ius de officio eius, cui 2d mandata est iurisdicio lege prima; videtur enim quod clericis possunt competere talia iudicia et opere executa; cum sint tam iusta quam meritoria sicut fingitur.
p. 270: Si peccaverit in teb frater tuus. | Proprietas civilis quam gravis. | lucruni turpissimum.
p. 271: Non vosmet ipsos | defendentes karissimi, sed date locum ire, scriptum est enim: Michi vindicta et ego retribuajn, dicit Dominus. Si esurierit inimicus tuus, ciba illum.
p. 272: esse prudentes aput vosmet ipsos, nulli | ma \ um p r0 ma \o reddentes. | Malum pro malo quomndo convincimur reddere. 16.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **18-a** (pp. 258–261): none
- **18-b** (pp. 261–265): none
- **18-c** (pp. 265–269): p. 267 *homicidio:*
- **18-d** (pp. 269–272): none
