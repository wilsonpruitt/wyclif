# Translation brief: civ-dom-2 16-c–16-e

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-16-c.md chunks/civ-dom-2/wyc-civ-dom-2-16-d.md chunks/civ-dom-2/wyc-civ-dom-2-16-e.md` once and fix what it reports.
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

## Glossary (the 1450 rows these chunks use; the full file is GLOSSARY.md)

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
| prescitus, -i | **the foreknown** | ⭐ Wyclif's technical term for those God foreknows will be damned. It is **not** "the reprobate" (*reprobi* → "the reprobate"). Explain it in a note at its first occurrence in **each work**. The English word misleads on its own and Penn explains it only once (T. p. 361 n. 12). Pilot. |
| presciencia | foreknowledge | |
| viator | wayfarer | One still on the road, not yet in the homeland. Loserth: "a traveller on earth". Pilot. |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| articulus fidei | article of faith | |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | |
| prepositura | office of superior | The abstract beside *prepositi*. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| exempcio | exemption | |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| in circulo (of the host) | in a round | The round form of the host. |
| sanctificacio | sanctification | |
| invinacio | invination | Beside *inpanacio* "impanation". |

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
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. (2 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| prescripcio | prescription | The legal title by long use. |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| beneficium ecclesiasticum | ecclesiastical benefice | |
| procurator; procuratrix | proctor | Pollard's word. |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| legalitas | legal standing | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| religiosi | the religious | Members of the orders. |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| possessionati | the possessioners | Endowed religious. |
| satrapa | satrap | CONTEXTUAL: derogatory of church-court officials wielding delegated power (T. p. 378 n. 58); neutral of the king's great men and counsellors (*Off. reg.* 03-b/c, ruled 2026-11-28). Keep the word; note it at first occurrence per work. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). |
| contribules | countrymen | Lev. 25:17 (DR). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| donatorius | donee | The recipient of a *donacio*. |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| diffamare | defame; (of good report) spread abroad | By sense: ch. 8 uses both and the note at first use says so. |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. |
| scandalizari | be scandalized | The passive; the active row stands. |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| usibile | usable thing | |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| raptor | robber | With *predo*. |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| lex caritatis | the law of charity | recurring; no row yet. |
| architectorius (potestas) | architectonic (power) | Poole suspects autocraticam. |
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
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). |
| argumentum topicum | topical argument | Merely probable, not demonstrative. |
| assumptum | the assumption | The premiss taken for the argument. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| sophisticari | to play the sophist | |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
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
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| formido (*sine / cum formidine*) | misgiving | The scholastic "fear of the opposite" that qualifies assent; "fear" only where it is plainly the emotion. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| fucus | disguise; pretence | CONTEXTUAL. "Disguise" of hypocrisy, its recurring use (*Eccl.* 51.23, 53.24). "Pretence" of a specious argument (*ex isto fuco concluditur*, *Pot. pape* 12-f). Ruled 2026-10-02; merged with the *Pot. pape* row 2026-10-12. |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| novelli | the newer [doctors] | |
| sophistice | sophistically | |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| paralogismus | paralogism | |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| minoracio | lowering | |
| humiliacio | humbling | |
| humanitus | humanly | |
| suppositum | supposit | |
| pars discretiva | discrete part | |
| intransitive | intransitively | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| supposibilis | that can be supposited | |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). |
| capitales doctores | the chief doctors | |
| intricaciones sophistice | sophistical entanglements | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| illusor | deceiver | |
| signum / signatum | sign / thing signified | |
| illusivus | deceptive | Beside *illusor*. |
| humidum infantile / radicale | the moisture of infancy / radical moisture | |
| esse intelligibile | intelligible being | |
| faccio | making | |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| significatum | significate | Kept apart from *signatum* "thing signified". |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| forma substancialis | substantial form | |
| exclusiva | the exclusive [proposition] | |
| concepcio (figure) | conception | The grammatical figure. |
| reputacio | estimation | |
| humanitacio | humanation | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| materia proxima / remota | proximate / remote matter | |
| personari | be made a person | |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| racio substancialis | substantial account | As *racio individui* "account". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| substancia | substance | Beside *substancia prima / secunda*. |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| inprecative | by way of imprecation | The third mode beside *laudative / effective*. |
| illusio | illusion | Kept apart from *decepcio* "deception". |
| aliquitas | somethingness | Being a something (*aliquid*). |
| informacio; informare | informing; inform | Of a form in its subject; not "information". |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| ponderacio | weighing | Beside *ponderositas* "heaviness". |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". |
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
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| diffamacio | ill repute | noun of diffamare; defamation suggests the act of slander. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. |
| practica / praxis | practice | against contemplacio / speculacio. |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| excipere (bona fortune) | take out | the lord takes the goods off the ecclesiastic; not except or receive. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. |
| prefeccio | appointment (to office) | kept apart from prepositura and provisio. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| fucus sophisticus | sophistical pretence | the fucus row's pretence sense, three in sequence. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| fucus (sophisticus) | → *fucus sophisticus*, sophistical pretence | One ruling: the wave-23 "disguise" is superseded (coordinator, stage 9, 2026-11-24); chunks so rendered are brought into line in the stage-9 apply. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| obliquare (a iusticia) | swerve (from justice) | the work done in mortal sin; no row. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| theologus | theologian | recurs as the denominated title; no row. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| deponens (noun, 410.31); deponentes | the deposing; deponents | witnesses' statement in a judgement. |
| fides media inter opinionem et scienciam | a faith midway between opinion and knowledge | the schools' definition; should be stable across volumes. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| testium deposicio | the deposition of witnesses | ch. 4's first claimed ground of lordship. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| prestare (Rom. 13:6, argued) | lend, Latin kept | as the 1 Tim. 6:17 ruling: Douay pay inside the quoted verse, lend where Wyclif argues from the word. |
| prefectura | command (the office of one set over others) | no row; paired with natura as a ground of love. |
| potestas informis | unformed power | after fides informis; power without lordship. |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| parvipensio | slighting | making little of (the dignity of the order). |
| prefectus (of an assembly) | the one in charge | he who assigns seats; kept apart from the ruled prefectura command. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| architectonice | architectonically | adverb beside architectorius (potestas). |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| satrapa (of the king's counsellors) | satrap | without the row's reproach: bishops as counsellors, the king's great men; a CONTEXTUAL flag may be wanted. |
| prefeccio (spiritual / secular) | headship, or keep appointment with a C note | the row's appointment fits awkwardly where two kinds of rule are contrasted. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| signare (logical) | designate | naming the subject of an argument. |
| abieccio (persone) | abjection | the fourth view's measure of obedience; recurring. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| obviare sibi ipsi | run against itself | self-contradiction of a position, not the logical meet of the obviare row. |
| inpropriare (improperare) | reproach | the abbot's reproach of seculars' ignorance. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| consilium reputacionis cum formidine | a counsel of estimation with misgiving | counsel resting on opinion, built from the reputacio and formido rows. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. |
| circumpalpitare | flutter about | of seduced seculars. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| veridicus | truth-teller | Wyclif's side in the closing summary. |
| professio | profession | the vow of an order, recurring through the book. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| inhabilitare | disqualify | inhabilitantes ad merendum. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| sanguisuga | horseleech | Douay, Prov. 30:15. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| separabilitas | separability | of an accident from its subject. |
| meditullium (temporis) | middle span | the time after Christ's millennium. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| materiatum | what is made of matter | the effect of the material cause. |
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| significancia (panis et vini) | signifying | beside signancia (its row). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| status innocencie | the state of innocence | recurring; untagged. |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| volicio (Dei) | volition | kept apart from voluntas will. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| testificacio (gracie) | testimony | the three signs of grace. |
| parum potens | little able | the sense of pauper admitting degrees. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| inpressiones | impressions | the meteorological impressions of Aristotle's Meteorology. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| insuffocari | be choked | by the world. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| lex politica | the politic law | adjective of the politici row; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| prestatarius | borrower (under the prestarius row) | tanquam Dei prestatarius; a longer form of prestarius; tagged prestarius. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| donatum | the thing bestowed | the participle of donare; kept apart from donarium gift. |
| donator | bestower | the giver, from donare bestow; beside donatorius donee and dotator endower. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| opinio veridica | a truthful opinion | veridicus has the row truth-teller (a person); of an opinion, truthful. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| pluraliter (verbo dandi uti) | in the plural | the lords' charter style; C note gives for the most part as the alternative. |
| prestacio; prestitor; prestitum | lending; lender; the thing lent | the family of the prestare row. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| placitum | plea, pleading | the noun beside the placitare row. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| calumpnia | false charge | the gloss's feigned contradiction. |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| merces | hire | the wage owed for merit, kept apart from premium (reward). |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. |
| deponere | deposit | the third of promittere, fide iubere, deponere; not depose (the deponens row). |
| pro modo | for the present | modo, now; not by measure. |
| abnuere / abnuicio | disown / disowning | renouncing temporal goods held; kept apart from abrenunciare renounce. |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| pars actrix | the plaintiff party | the party suing in the founder's case. |
| merces (merx) | wares | goods for sale; kept apart from the merces row (hire). |
| scrutator regis | the king's scrutineer | the officer who would examine clerical purchases. |
| deponere | CONTEXTUAL depose / deposit | the row has deposit; Wyclif's three senses (degrade or testify; lay up treasure or give gage; the logicians' depositio) need depose beside deposit, C note. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| prefeccio (God's setting man over things; the pair of utilitatis accepcio) | setting-over | neither the appointment nor the headship row fits; it answers to prefecerit at 340.42. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| datum (divinum) | gift | God's gift against the potentate's approval. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| separabilia | separable things | goods that can be parted from their holder. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| titulus gracie | title of grace | the just man's title, against civil title. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| ethimologia / derivacio | etymology / derivation | the grammarians' method the chapter rejects. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| mors civilis (as execution) | civil death | the row's civil death, here death inflicted by the civil power; flag whether the row should be CONTEXTUAL. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| ydoneus | fit | the pair of the inydoneus row (unfit). |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| discoliter | frowardly | adverb beside the discolisare row (turn froward). |
| attinere | keep back | beside detinere (detain) in the same argument. |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| abieccio (temporalium) | casting away | the abieccio row (abjection of persons) would misread it. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). |
| obliquacio | swerving | deviation of the will from God's rule. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| volitiva potencia | volitive power | the will as power. |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| ydoneitas | suitability | kept apart from habilitas fitness (its row). |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| donatorie | by way of bestowal | debitor donatorie; the donare family. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| privacio | privation | scholastic term; carencia stays lack. |
| subiectari | have its subject (in) | the verb of subiectum. |
| insuffragabilis | beyond aid | the devil's sin with no tempter; keeps the suffragari family. |
| morula | little while | the time of the temptation. |
| comminatorie | by way of threat | the precept as a threat only. |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| pes superbie | the foot of pride | Ps. 35:12 Douay, carried into Wyclif's prose. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| faccio simpliciter / faccio incompleta | making without qualification / incomplete making | under the faccio row. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| gracia baptismalis | baptismal grace | set against the grace of predestination. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| voluntas signi | the will of sign | the schools' term against the will of good pleasure; no row. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| baptismus sanguinis | baptism of blood | third of the triad; the flaminis / fluminis rows exist. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| christicola | worshipper of Christ | no row. |
| ira | anger | the iracundia row (wrath) says kept apart from ira; ira has no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| mercenarius | hireling | Douay's word (John 10:12). |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| calumpnia (Luke 3:14) | calumny in the comment beside Douay calumniate | the row's false charge would break the tie with the verse; G note. |
| suspensive | by hanging | or by suspension; C note. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| obliqua intencio | crooked intention | against oculus simplex a single eye. |
| arbitrium (suum) | decision | not liberum arbitrium free choice. |
| donatarius | donee | beside the ruled donatorius, same English. |
| libertus | freedman | Roman law, then of every creature before God. |
| potestas revocativa | power of revoking | the lords' reserved power over endowments. |
| in dominico | in demesne | held in one's own hands. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| fornicaria | fornicatress | a cleric's concubine, in the decretal. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| invincibilis (iniuria) | invincible | keeps the word of the ruled ignorancia invincibilis. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| inprovide | without forethought | of his own conclusion; C note. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| inductivus (in heresim) | leading into | beside seductivus, leading astray into. |
| falsitas ex parte rei | falsity on the side of the thing | against the disposition in the man. |
| signa (equivoca) | terms | neither signum sign nor signa stages. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| prima veritas | the first truth | of Christ. |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| modus corripiendi (hortative, coactive) | manner of reproving (by way of exhortation, coactively) | the chapter's division. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| sensibiles (men troubled in logic) | men given to the senses | not perceptible; beside proprietarii sensibiles. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| legalis (conclusio) | legal | grounded in the canons. |
| absit hec, nisi | far be these things, unless | C note. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| signative (sanctus) | by way of sign | with subjectively and by way of effect; the row's significatively is of predication. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| instans (particularis ecclesia) | in need | obscure. |
| gradus (heretici) | degrees | stages in heresy. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| ius commissivum | a right that is committed | by God's commission. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| species specialissime | the most special species | logicians' term, of faults. |
| faccio (peccatoris) | doing | one word with modus faciendi; the row's making misreads it; G note. |
| pertinenter male | ill to the purpose | ill in the sense the argument needs. |
| remissius (peccare) | less intensely | of the degree of a sin, not the remisse row. |
| privacio activa / passiva | active / passive privation | God's depriving and the sinner's being deprived. |
| resistere contrario | resist one's contrary | natural power, the ground of the lords' power. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| bona media | middle goods | goods of nature, between the greatest and the least goods. |
| quietus a placito | at rest from the plea | when no suit is running. |
| politica (legis Christi) | polity | the constitution of the commonwealth. |
| interpellacio, interpellatus (for interpol-) | interruption, interrupted | spelling of the interpolatus row, of breaks in an act. |
| remissio (gracie) | remission (slackening) | the remitti / intendi family, not forgiveness; C note. |
| exemplans conformitas | exemplary conformity | of deed to word. |
| iusticie complecio | the fulfilment of justice | kept apart from iusticie complementum, the full measure of justice. |
| persequens, persecutus (at law) | the one who pursues, the one pursued | with the persecucio (lawsuit) row. |
| pars activa / pars adversa | the acting party / the adverse party | the two sides of a suit. |
| affeccio proprietarii | the affection of a proprietor | beside affeccio proprietaria. |
| fucus sophisticus | sophistical dye | a false colouring. |
| iudicium speculativum / practicum | speculative / practical judgement | the chapter's division. |
| iudicium seculare / spirituale / mixtim | secular / spiritual / mixed judgement | division of practical judgement. |
| iudicium privatum / publicum | private / public judgement | the keys, and fraternal correction. |
| virtualis (theriac) | powerful | our emendation of ritualis; the virtualiter row does not fit a remedy. |
| contemptibilis (1 Cor. 6:4) | contemptible; most despised inside the verse | the comment turns on the bare word. |
| intrinseci / extrinseci | insiders / outsiders | members of the church and those without. |
| vacare, vacandi studia | the pursuit of leisure | Gregory; being free for God. |
| status divinus | the divine state | the apostolic state of the church, against dotacio. |
| primus / secundus / summus gradus renunciandi | first, second, highest degree of renouncing | not the gradus of office. |
| alternare (in ministerio) | alternate | Paul's turning from work to work. |
| iudicium consilii / secundum iudicium | the judgement of counsel / the second judgement | counsel and commandment as two sentences of one judge. |
| lex intrinseca | a law of their own within | with intrinseci insiders. |
| lex particularis | particular law | against leges communes, common laws. |
| ministracio communicativa | sharing ministering | with dominium communicativum. |
| iterum nunciare / renuere | announce again / refuse | the two etymological senses of renunciare. |
| affectus privatus | private affection | Augustine's phrase, beside affeccio privata; one English. |
| renuncciacio infima / suprema | lowest / highest renunciation | the degrees; beside the gradus renunciandi row. |
| statue articuli | the joints of the statue | under the articuli (pedum) row. |
| dominancia civilis | a civil lording | beside dominium and dominacio; tag not given. |
| racio communitatis / proprietatis | the account of community / of ownership | the ground on which the soul is called one's own. |
| bonum generis | the good of birth | lineage; not bonum de genere. |
| martirium quantum ad extrinseca / intrinseca | as to outward / inward things | the frame of the passage. |
| extensivum / intensissimum | extensive / most intense | of suffering. |
| persona gravior | a weightier person | of dignity; with gravedo gravity and heaviness. |
| sanguis intercutaneus | the blood beneath the skin | first of the three bloods. |
| inferior / superior pars racionis | the lower / higher part of reason | scholastic pair. |
| revelacio (specialis, spiritualis) | revelation | no row; what alone lets a judge know another's state. |
| arbiter | arbiter | no row; Ambrose's word beside iudex. |
| scandalum | scandal | noun beside the scandalizare rows. |
| prophecia | prophecy | no row. |
| circumstancie meriti / peccati | circumstances of merit / of sin | the seven of the schoolroom verse. |
| forenses lites | forensic suits | Rabanus's phrase. |
| volitiva potencia (print volita) | volitive power | by the existing row. |
| superexistencia Dei | the super-existence of God | no row. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| practisare | reckon with | literally put into practice; C note. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| archicristiani | arch-Christians | those reputed the chief of Christians. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| fornicacio spiritualis | spiritual fornication | the love of temporal goods brought in above Christ. |
| archidiaconus | archdeacon | the fourth torturer; punned on archidiabolus arch-devil. |
| visitacio | visitation | the prelate's visitation of the parishes. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| perplexus | perplexed | the moralists' perplexity, caught where either course is a sin; C note. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| discolus | froward | beside the ruled discolisare (turn froward); Douay 1 Pet. 2:18. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| invalitudo (legis) | invalidity | the result of ch. VIII. |
| displicencia (de vita mala) | displeasure | the definition of penance; displicere be displeased. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| indictare | indict | the lay people indicting the dean before the king's justice; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| archidiabolus | arch-devil | pun on archidiaconus (AC so read); no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| iudicium topicum / infallibile | topical / infallible judgement | beside argumentum topicum and signum topicum; untagged. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| inprecari (inprecandum) | pray for | the verb of the seven inprecaciones at p. 270; one rendering wanted before ch. 18. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| inprecacio | petition | the seven petitions for the realm (the card's word); not imprecation. |
| proceres | great men | kept apart from the magnates row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| cruciata | crusade | Despenser's, 1383; no row. |
| elemosinans populus | the people who give alms | verbal use, beside the noun elemosinans almsgiver. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. |
| obsequium (deo) | service | John 16:2, Douay; a third English beside duty and obeisance, G note. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. |
| verba adulterina; ordines adulterini | adulterous words; adulterous orders | one word with adulterare in 2 Cor. 2:17 and with the adulterous generation of ch. 4. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. |
| propinare | give to drink | the poisoned cup. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| mera religio | unmixed religion | the religion of Christ without the orders. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| illusor (Jude 18) | deceiver in the comment, mockers inside Douay | the row's deceiver fits the comment's decipiunt; G note. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| immunis, immunitas (a crimine) | free, freedom | not immunity. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| securissimus (status) | most secure | superlative under the securitas row. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| informis (argucia) | formless | an argument without valid form; the rows' unformed is of faith and power. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| inconsentaneus | who does not consent to | opposite of the consentaneus row. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| illegius | not a liege | of friars who own another lord; C/T note. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| renuere | reject | as renuendus rejected in De dissensione paparum 573.3. |
| adulterinus (signum) | adulterous | as the verba adulterina row; of the contrived sacraments. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| absolutoria potestas | the absolving power | beside absolucio; no row. |
| regularitas | regularity | opposite of irregularitas; no row. |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| magnificencia (inanis) | magnificence | no row. |
| profectus (militancium) | progress | what torments Satan; no row. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| baptizacio spiritualis | spiritual baptizing | under the baptisacio row. |
| presidencia | presidency | the pope's presiding as head; shares its English with presulatus. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| eligere (of Christ, and of a good) | choose | elect kept for the cardinals; one Latin word, C note 09 n. 1. |
| adversancia (singular) | opposition | the row has only the plural. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| fides elemosinaria | faith given in alms | the donors' pledge; C note. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| in articulo (capcionis) | at the point of | beside in necessitatis articulo. |
| medicina | medicine | the remedy against the two popes; recurs, no row. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| racionabilitas | reasonableness | no row. |
| dissensio (paparum) | dissension | the title says Schism; the word stays dissension beside contencio and discordia. |
| contencio | contention | no row. |
| mendaciter | lyingly | no row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| pater mendacii | father of lies | John 8:44; no row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| formido (ad peccandum) | fear | the plain emotion, not the misgiving of the formido row; C note 07 n. 1. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| fides (dare fidem suam) | give one's faith | belief and pledge at once; C note. |
| scrutinium (veritatis) | scrutiny | no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| securare | assure | verb beside securus secure; no row. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| fides militans | the faith militant | after the church militant; C note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| placide | pleasingly | so as to please; C note. |
| impossibilire | make impossible | rare verb. |
| obediencia resistiva | resistive obedience | obeying God by withstanding a superior; the card's rendering, no row; tagged on "obedience" only. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| parvipendere | slight | verb of the parvipensio row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| beneplacitum | good pleasure | of God's will; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| sub non gradu | below any degree | literally under no degree; C note. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| virtutes theologicas | the theological virtues | faith, hope and charity; no row. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| securitas hereditaria | hereditary security | of perpetual endowment against the title of alms. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| perquirere (sibi) | acquire | of stipends and of the world; not the perquirere purchase row (land). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| communis opinio | the common opinion | set against the faith; by the opinio row. |
| superaltare | portable altar | no row. |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| principium calumpniatum | the principle that was challenged | by the calumpnia (challenge) row. |
| purgacio, expurgare | purging, purge | of a sect; no row. |
| seminarium (dissensionis) | seed-bed | no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| evidencia quietans | evidence that gives rest | no row. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| habilior, inhabilior | better qualified, less qualified | by the habilis and inhabilis rows. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. |
| derivare (humano generi) | pass down | our emendation dirivatum for divinatum; T note. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| virtutes morales | the moral virtues | the cardinal virtues. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| subintrare | enter in | of statutes and of the sects; one word for the echo. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| facere fidem | produce faith | carry conviction; C note. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| topice (fundari) | topically | adverb beside evidencia topica. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| elemosinaria libertas | freedom in almsgiving | liberality possible; C note; no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| producere (a syllable) | lengthen | prosody; no row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| iuratores | swearers | those who take God's name superfluously; no row. |
| moraliter | morally | no row but the pair iuste moraliter; untagged. |
| in mortis articulo | at the point of death | by the in necessitatis articulo row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| perplexus | perplexed | The moral-theology sense: bound to sin whichever way one turns. Ruled 2026-09-28. |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| inhabilis | unqualified (to hold office) | "unwieldy" (T. p. 366) |
| detegere | to expose | "wipe away" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| habere conscienciam super | to be troubled in conscience over | |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| cognoscere super | take cognizance of | Legal sense. |
| ablatarius | the one from whom it is taken | Beside *ablacio* "taking-away". |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| signa (of an argument) | stages | |
| calumpnia (ponere / capere) | challenge (to lay a challenge against / to be open to challenge) | The disputant's formal objection to a premiss. |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| potencia absoluta | absolute power | |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| monstracio | muster | |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| argumentum ad hominem | argument to the man | |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| deputacio | deputation | |
| responsalis | the respondent | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| evidencia topica | topical evidence | Pairs with *argumentum topicum*. |
| rectiloqui | those who speak correctly | |
| perplexitas | perplexity | The noun beside *perplexus* "perplexed". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| sophista | sophist | Kept apart from *sophisma*. |
| signaculum | seal | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| baptismus flaminis | baptism of the Spirit | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| exequie | exequies | |
| obsequium | CONTEXTUAL: duty / obeisance | "Obeisance" where it is homage paid to a lord (*Incarn.* 35.2, beside *omagium*), with a **C** note; ruled 2026-10-22 (coordinator, delegated). For the dead, "duty": Kept apart from *servicium* "service", *officium* "office". |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| venia | forgiveness | Kept apart from *condonacio* "pardon". |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| archivicarius | archvicar | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| officiarii | officers | |
| religiositas | religiousness | |
| primogenitura | primogeniture | |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| media (of an argument) | middle terms | |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| preponderancia; dispensacio | preponderance; dispensation | |
| preternecessarius | beyond necessity | |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| inhabilitas | lack of qualification | Beside *inhabilis* "unqualified". |
| calumpniator | challenger | Under *calumpnia* "challenge". |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| raciones topice | topical arguments | With *evidencia topica*. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| procuratorium | proctor's mandate | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| provisio (papal) | provision | |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| inhabilitare | disqualify | Beside *inhabilis* "unqualified", *inhabilitas*. |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| obviare; obvia (logical) | meet; meeting | Of a case or argument. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| suadere | make the case | To persuade, not to prove. |
| est dare | one may posit | |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| postponere | set aside | "put after". |
| recitare | recite | To report, rehearse. |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). |
| scandalizare (the saints) | defame | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| septipedalis; septipedalitas | seven feet long; seven-foot length | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| absolvere; absolucio | absolve; absolution | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. |

---

## Chunk 16-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-16-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-16-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "217.27–221.10"
divisions: "cap. 16 (heading 'CAPITULUM DECIMUM SEXTUM.' at 209.0); part 3 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1063 words; 1062 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n224–n228 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 16, part 3: [TITLE]

## ¶1 · 217.27–218.21

> [p. 217] Supposita vero parte affirmativa assumpto opposita ex sepe dictis, et iterum cum nemo habet mortalem iusticiam nisi deficiat a peccato nec iuste possidet mortaliter sine mortali iusticia, patet sentencia quam eciam egregie declarat dominus Armacanus libro IV. De Pauperie Salvatoris; patet quod quatuor primas conclusiones oportet concedere, cum natus in originali peccato deficit a quocunque iure, vero quia simpliciter a iusticia, et ceteris licet resurgentes ad graciam resurgunt ad novum titulum et rectificatur titulus ex sanguinis propinquitate, ex donacione, ex mercenario labore et legacione, et per idem existens in mortali illegittime [p. 218] derivat ius hereditarium, dat elemosinam, mercedem vel condit testamentum, verum tamen stat recipientes iuste habere si sint rectificati quoad Deum, quia homo non est nisi minister Dei cuius sunt bona et Deus donat digno, licet per indignum non donantem. Sed tres sequentes conclusiones habent calumpniam, cum hec sentencia theologica leges humanas rectificat et defectus earum secundum sentenciam architectonicam decenter expurgat. Quis queso catholicus negaret quin parvipendens virtutem et per consequens dignitatem illius pro quo sentenciat ac cum quo communicat vel quomodocunque intromittit, procedit inprovide, quia iudicat solum secundum faciem id ad quod maxime attenderet dimittendo. Ideo (ut dixi alias) oportet theologum omnes actus humanos principaliter regulare. Tunc enim staret respublica ex XIX De Civitate Dei XXI capitulo, cum virtuosi iuste possideant bona sua et sopiatur contencio secundum ambiguum humanum iudicium. Lex quidem humana non dat ius neque dominium ut dicunt Augustinus epistola XXXVII et dominus Armachanus.

[ENGLISH]

## ¶2 · 218.22–218.30

> [p. 218] Sed supponendo quot sit concors capitali dominio in facie ecclesie secundum probaciones topicas, tunc solummodo ius declarat. Unde secunda responsio dicit quod leges et iudicia secularium sunt iusta, sentenciando pro persona cui probacio legis consonat, cum debet supponere ipsos esse iustos, eo quod debent esse iusti; nec est probatum contrarium; aliter enim non possunt procedere, cum scire quis sit dignus sit simpliciter proprium renium et cordium scrutatoris.

[ENGLISH]

## ¶3 · 218.31–218.34

> [p. 218] Et ista videtur legalis responsio domini Armachani VI° capitulo libro IV De Pauperie asserentis septimo capitulo quod ignorancia non vincibilis sed invincibilis excusat iudicem.

[ENGLISH]

## ¶4 · 218.35–219.23

> [p. 218] Contra istam responsionem sic arguo: Impossibile est duo iudicia contradictoria esse iusta; sed hoc contingeret de possibili, si ignorancia invincibilis excusaret iudicem secularem; ergo dicta responsio minus vera. [p. 219] Assumptum patet eo quod si unum contradictorium est iustum, reliquum est iniustum, ut si iustum est quod Petrus possideat datum dominium, non est iustum quod non possideat illud dominium et econtra, quia aliter duo contradictoria forent simul vera, quia iusta et bona. Sicut ergo non sequitur quod Petrus dominatur quoad humanum iudicium, ergo simpliciter dominatur, sic non sequitur: iudicium Petri est iustum secundum humanum arbitrium, ergo est iustum simpliciter. Minor argumenti videtur in casu quo Petrus iudex sentenciet pro Paulo prescito qui ignorante tota ecclesia nunquam fuerit ab originali baptismo flaminis emendatus, sic quod Petrus iudex habeat invincibilem ignoranciam quoad illud quod videtur de possibili satis contingere. Tunc Deus iudicat quod Paulus non dominetur, dato usibili, ut patet ex sentencia catholica hic supposita quod iniustus caret vero dominio cuiuscunque, ymmo populus christianus de sagana hoc approbat, cuiusmodi foret Paulus, et cum Deus iustus iudex non potest facere iniustum iudicium, sed eo ipso quod aliquid iuste attinet alicui Deus sibi illud adiudicat, sequitur quod Petri iudicium iudicio Dei oppositum sit iniustum. Nam omne obliquans a divino beneplacito est iniustum.

[ENGLISH]

## ¶5 · 219.24–219.33

> [p. 219] Nec valet dicere quod iudicium acceptum pro actu iudicantis sit iustum, licet sentencia sit iniusta, ut iustus iuste facit malum opus de genere, sic iniustus iniuste. Complementum illud videtur falsum, cum sentencia sit legalis et eque iusta, sicut iudicium. Preterea, cum iudicium sit iniustum, non debet fieri, quia nemo debet presumere in tam ambiguis contra consilium Christi et eius abnuicionem exponere se ad iudicandum, ubi verisimiliter debet hesitare utrum facit utrique parti iniuriam.

[ENGLISH]

## ¶6 · 219.34–220.2

> [p. 219] Si enim pars actrix, pro qua sentenciat, tunc fuerit in mortali et pars defendens tunc fuerit in gracia et sic habens ad usibile ius quod pars actrix ex iudicio iniuste occupat, certum videtur quod iudex licet ignorans facit iniuriam utrique parti. Quare ergo non caveret ab hoc sicut ab aliis sibi dubio malis? Non enim sequeretur ex hoc universaliter observando nisi quod cessaret civile iudicium et consequenter civile dominium; [p. 220] quod non discreparet sed pocius consonum foret legi Christi.

[ENGLISH]

## ¶7 · 220.3–220.13

> [p. 220] Videtur enim tercio quod Petrus facit Paulo iniuriam, quia sibi fit iniuria et non solum per testes, cum iniuria completur per lacionem sentencie. Ideo relinquitur quod iudex facit iniuriam. Si enim essemus in morula inter deposicionem et lacionem sentencie, tunc foret verum quod Paulo fit iniuria, quia adhuc non caret suo dominabili a quo privabitur per lacionem sentencie. Ideo videtur quod error testium inducit errorem iudicii et non solum errorem speculativum quo inducitur ex falso testimonio, antequam ferat sentenciam errore practico sed errorem practicum inferendo sentenciam.

[ENGLISH]

## ¶8 · 220.14–220.23

> [p. 220] Nam si Petrus cum Daniele rectificaret testes vel cum Christo fugaret eos iudicando ex revelacione oppositum isti sentencie sive innocencie vel perdicione iuris contendencium, tunc recte iudicaret. Cum ergo illud iudicium foret isti oppositum, videtur quod illud iudicium precise super eadem materia foret iniustum. Nec dubium quin iniuriatur ecclesie per complecionem huius iudicii et per consequens ipsum est malum de genere et per idem ex presumpcione iniurie indubie malum mortis.

[ENGLISH]

## ¶9 · 220.24–220.37

> [p. 220] Confirmatur tripliciter: primo per hoc quod pars iusta contra quam false iudicatur debet racionabiliter velle Petrum iudicem non ferre talem sentenciam, sicut Petrus debet racionabiliter velle in casu quo foret in casu simillimo. Cum ergo de lege nature sit quod quilibet faciat alteri, sicut racionabiliter debet velle fieri sibi ipsi, consequens est ut quod Petrus sic sentenciando faciat legem nature a Christo Math. XXVII expressatam. Quis enim sciens se esse indignum et ex sentencia lata peccare gravius non affectaret iudicem supersedere a tali sentencia? aut quis sciens debere sibi dominabile pro quo placitat et adversario non debere, non deberet irracionabiliter velle in casu tali non ferri sentenciam contra illum?

[ENGLISH]

## ¶10 · 220.38–221.10

> [p. 220] Similiter, Petrus iudex in proferendo sentenciam falsum asserit iudicando sine evidenti necessitate, ergo male; consequencia patet, eo quod in iudiciis talibus ex utroque testamento est veritas maxime ponderanda. [p. 221] Et antecedens patet eo quod Petrus scit plane quod nec testificacio nec alia evidencia probat sibi quod pars actrix pro qua iudicat, nunc sit in gracia; et bene scit quod aliter sibi deest iusticia, ergo bene scit quod non probatur legittime sua sentencia. Nulla ergo lex artat eum in talibus ad ferendum sentenciam et specialiter non lex quam scit non esse validam in suis probacionibus. Si enim testes scire debent suum depositum, multo magis iudices debent scire suum iudicium esse iustum, cum sit plus arduum.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 217:
6, 7. Hic locus corruptus.
22. Cod.: accedunt.
25, 26. nec—iudicium in marg.
31. Cod.: Armichanus; Corr. sup. lin.
---
31. Ricardi Armachani. De Pauperie Salvatoris lib. IV, cap. III, Wyclif, De Dominio Divino, p. 440 et seqq.

p. 218:
8. Cod.: architetonicam.
14. Cod.: ditendo ibid. alias in marg.
29. procedere in marg. In textu: concedere.
30. Cod.: scrutator.
37. simpliciter in marg.
---
31. l. c. p. 444.

p. 219:
18. Rectius: de paganis.
---

p. 220:
11. errore practico in marg.
22, 23. Cod.: dubie malum moris.
26—27. Petrum—casu in marg.
30. ut in marg.
35. Cod.: debere.
---

p. 221:
7. Cod.: quam fecit. Correxit in marg.
17. Cod.: nancendum.
21. hunc in marg.
24. scit in marg. In textu sit.
31. Cod : ecclesie sentencie. Corr. in marg.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 221: sil. senrencie.
```

---

## Chunk 16-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-16-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-16-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "221.11–225.9"
divisions: "cap. 16 (heading 'CAPITULUM DECIMUM SEXTUM.' at 209.0); part 4 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1135 words; 1135 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n228–n232 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 16, part 4: [TITLE]

## ¶1 · 221.11–222.16

> [p. 221] Similiter, Petrus scit sequi formaliter Paulum esse in gracia, sed habet simpliciter iusticiam ad dato usibili dominandum, et non est conscius de antecedente sed capit ipsum tamquam probatum legittime, ergo nec debet esse conscius de consequente, ymmo si testes renuerint iurare de isto necessario antecedente ad probandum dominium et nanciscendum debet ipsos respuere tamquam ad probandum insufficientes. Si ergo Daniel testes adulterii Susanne seorsum examinans quesivit de circumstanciis plus remotis, ad instar cuius politici usque hodie observant ordinem hunc in examine testium productorum, multo magis ad radicale iuris fundamentum debet examen procedere. Sic enim pars adversa excipiens contra partem quam scit notabili regimine irretitam resistit sibi tamquam inhabili. Et idem videtur iudicium de quolibet mortali, cum peccata que videntur graviora aput ecclesiam sunt aput Deum minus gravia, et econtra propter tales evidencias dicit tercia responsio (cum qua ego) quod iudex debet exponere parti pro qua iudicat quomodo ad sui iusticiam et sentencie rectitudinem necessaria est observancia caritatis. Et cum solius persone sit in consciencia sua Deum consulere super illo, debet sibi dicere quod conscienciam suam diligenter examinet in hac parte, et tunc ferre sentenciam secundum evidenciam adductorum vel exprimendo vel subintelligendo condicionem naturaliter consequentem, dominium scilicet quod persona pro qua fertur sentencia sit in gracia et sic capax. Nec credo quod aliqua lex legi Christi subiecta contempneret istum modum, cum utrobique proficeret et eius [p. 222] negligencia unquam afficeret. Nam sedaret lites, abusus iniustos excluderet et consciencias avarorum ad internum iudicium revocaret. Sic enim in litis principio iuratur de calumpnia quam utraque pars habeat ut repetat iustam causam una repetendo et alia defendendo; et sic necesse est alteram partem esse periuram, si non iuris ignorancia excusaret. Sed non dubium christiano quin noticia huius iuris sit pernecessaria cuilibet viatori; sic eciam medicus visitando egrotum consulit sibi ut disponat se primo et principaliter quoad Deum, ut post expedicius adhibeat artem suam et generaliter in omni humano opere est hoc necessario premittendum. Et videtur michi quod quilibet christianus et specialiter iudex, qui super isto fundaret rectitudinem sue sentencie potest esse theologus in hac parte.

[ENGLISH]

## ¶2 · 222.17–222.19

> [p. 222] Sed contra istud instatur per hoc quod tunc secundum iudicii sentenciam et conscienciam iudicis cessarent placita et per consequens iusticie complementa.

[ENGLISH]

## ¶3 · 222.20–223.7

> [p. 222] Similiter, tam in veteri quam in novo testamento sunt huiusmodi iudicia approbata; similiter, per idem nemo crederet testibus, cum eorum attestacio non dat maiorem fidem, quam partis attestacio, eo quod non est conscia sibi ipsi. Sic enim iura supponunt quod nemo inmemor salutis proprie sicut lex debet supponere quemlibet esse bonum quousque probetur contrarium. Ad primum patet quod non concluditur inconveniens, cum tunc ecclesia plus conformaretur legi Christi, sed tunc indubie foret iusticia copiosius seminata, quia occasione contencionum rarescit iusticia; ymmo si omnes activi forent tam humiles, tam modice ad temporalia anhelantes, quod in quacunque causa contenciosa ponant se in arbitrio superiorum vel prepositi, secundum epykeiam vel ewangelium iudicantis, cessarent iurgia; non enim est persona ecclesie quin habeat superiorem, quia tam in ordine seculari, quam clericali est devenire ad supremam personam simplicem intra ecclesiam, ut patet de imperatore et papa; utraque autem illarum habet personam sue communitatis [p. 223] sibi superiorem et sic gradatim quoadusque deveniatur ad universalem ecclesiam sponsam Christi que subiecta est capiti viro suo; ipse autem subiectus est trinitati; inferior igitur debet virtute obediencie se ponere in superioris sui arbitrio et sive pro una parte sive pro alia iudicet quoad temporalia sine appellacione vel murmure contentari.

[ENGLISH]

## ¶4 · 223.8–223.20

> [p. 223] Et ista videtur sentencia sancti Apostoli I. Cor. VI°, ubi declarat ipsos sufficere sine recursu ad infideles politicos eciam in causis secularibus iudicare; et Hebr. ultimo: Obedite prepositis vestris et subiacete eis: videtur itaque parum ipsum separare a religione christiana qui in minimis bonis et paciendo iniuriam non libenter ac obedienter se subicit suo preposito. Sic enim Christus in bonis nature procuratori Romani principis se subiecit. Defectus igitur obediencie religionem christianam dilacerat, lites disseminans in mortales. Et moveret ad hoc quod ecclesia in suo novello incremento fuit taliter regulata; tunc enim maxime appropinquabit regnum Christi, quod debet nobis esse exemplar vivendi.

[ENGLISH]

## ¶5 · 223.21–223.26

> [p. 223] Secundo moveret quod illud regimen extingueret lites et iurgia et sedaret ex parte iudicis et iudicandi inconveniencia et per consequens, cum frustra sit regimen per plura media quod bene eque fieri potest per pauciora, videtur monstruosum inniti mediis in forma humani iuris.

[ENGLISH]

## ¶6 · 223.27–223.36

> [p. 223] Tercio moveret quod iste modus regendi ministraret opportunitatem vacandi in studio et practica legi Christi et daret occasionem excludendi christicolas a solicitudine mundi. Sed scio quod ista sciencia repugnat opinionibus et legibus satraparum; cuius causa est fastus cum avaricia; hoc tamen non excusat sacerdotes qui tenentur tantum intendere legi Christi, sicut Aaronite tenentur intendere veteri testamento, qui debent meditari die ac nocte, sicut indubie debemus nos exclusa cupiditate.

[ENGLISH]

## ¶7 · 223.37–224.20

> [p. 223] Ad secundum patet quod non obviat responsioni approbanti iudicia cum scriptura; sed notandum quod [p. 224] alia sunt iudicia de occultis Deo specialiter reservata, et alia de sensibus, de quibus homines dicunt tranquillitatem ecclesie iudicare, unde quando factum inordinate est notorium, debet communitas ipsum superiori iudici propallare, et ipse secundum eorum gestacionem probabilem ad correpcionem vel attestacionem persone defamate et utilitatem ecclesie iudicare. Et licet culpa interim remissa fuerit quoad Deum, nichilominus debet obedienter subici pene legis; unde quotquot sunt dicta scripture que videntur vitare iudicium, ut Math. VII, 1: Nolite iudicare, ut non iudicemini. Et Apostolus I Cor. IV, V: Nolite ante tempus iudicare quousque veniat Dominus, cum quotlibet dictis similibus que omnia secundum Augustinum intelligenda sunt de iudicio temerario non discreto; quod potest fieri tribus modis, primo quoad materiam iudicii, quando scilicet est occulta, ut iudicando quod proximus sit in mortali et ipso existenti in gracia sine signis valde evidentibus est mera stulticia; et sic de quacunque materia iudicii antequam cognoscatur.

[ENGLISH]

## ¶8 · 224.21–224.33

> [p. 224] Secundo quando modus operis cogniti est occultus, ut videndo proximum facere bonum opus vel malum de genere, quod cum circumstanciis bene posset fieri, sine probabili evidencia est temerarium discernere quod sit male. Isto modo iudicant loquaces et invidi quod proximi sui sint ypocrite vel homines pessimi pro operibus que possunt bene fieri, ut notat Apostolus, non considerantes provide statum proprium; tales esset melius dimittere iudicium temerarium quia inutile quoad correpcionem proximi, superbum quoad exaltacionem sui et invidum quoad bonum proximi. Sed senciendo humiliter debent reputative de se ipsis sollicitare principaliter se ipsos corrigere.

[ENGLISH]

## ¶9 · 224.34–225.2

> [p. 224] Sic enim sancti ex humilitate sine mendacio dicunt reputative subintelligendo quod sint abiectissimi peccatores. Quis enim scit, si peccatum quod committit pro suo tempore et exitus quem habet post tanta Dei beneficia non sint in ipso quocunque peccato alterius graviora, cum ignorat gradum gracie in persona proximi contricionem intrinsecam et dignitatem quam [p. 225] habet in patria? Ideo cum reputare sit cum formidine arbitrari, quod talis reputacio est humilitatis indicium.

[ENGLISH]

## ¶10 · 225.4–225.9

> [p. 225] Tercio est iudicium temerarium, nedum quando materia iudicii vel eius modus est incognitus sed tercio quando modus iudicandi est temerarius, ut iudicando ubi nec est auctoritas nec utilitas, postponendo ordinem caritative proficiendo primitus sibi ipsi, aut non iudicando intencione simplici, ut Christus docet Math. VII°.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 221:
7. Cod.: quam fecit. Correxit in marg.
17. Cod.: nancendum.
21. hunc in marg.
24. scit in marg. In textu sit.
31. Cod : ecclesie sentencie. Corr. in marg.
---

p. 222:
4. quam; in marg.: quod.
18. Cod.: sui dicti sentenciam conscienciam.
21. Recte: approbrata.
33. Cod.: vel deest.
---
34. epikeya = ἐπιείκεια = equity.

p. 223:
4. Cod.: inferior vero. Corr. in marg.
4. se deest.
6—7. Cod.: vel minamine. Corr. in marg.
11. Cod.: subicite.
13. Cod.: bonis est.
29. In marg.: excluti.
---
8. I. Cor. VI, 1.
10. Hebr. XIII, 17.

p. 224:
29. Cod.: melius melius dimittere officium. Corr. in marg.
---

p. 225:
1—2. Cod.: fortitudine. Corr. in marg.
13. Cod.: deposicioni.
27—29. non—testibus in marg.
35. Cod.: et scandalo.
38 In marg.: disponunt.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 221: sil. senrencie.
p. 223: Obedite prepositis vestris et subiacete eis:
p. 224: Nolite iudicare, ut non iudicemini. | Nolite ante tempus iudicare quousque veniat Dominus, | melius melius dimittere officium.
p. 225: Testibus creditur quandoque et discreditur. | non — testibus
```

---

## Chunk 16-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-16-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-16-e
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "225.10–229.30"
divisions: "cap. 16 (heading 'CAPITULUM DECIMUM SEXTUM.' at 209.0); part 5 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1356 words; 1355 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n232–n236 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 16, part 5: [TITLE]

## ¶1 · 225.10–226.15

> [p. 225] Ad tercium patet quod credi debet testibus nisi sint evidenter suspecti, sicut necesse est adhibere fidem proximo subtracta materia discredendi. Sed notari debent circumstancie ut deposiciones testium quod quis alius sit in peccato mortali vel gracia non est fides propter ignoranciam materie adhibenda. Ideo cum sentencia Domini requirit huiusmodi noticiam, sicut non requirit sentencia ad penam vel premium temporale pro bono vel pro malo sensibili, ideo securius potest iudex in tali casu ex informacione testium adhibere vel discernere absolute quam quod sit dominus date rei. Hoc enim oportet prius saltem naturaliter fieri a Deo per graciam et discrepando a Deo fit pretensa dominacio iniusta atque sophistica sed quod quis paciatur penam, non potest infligi homini nisi iuste, et per consequens nisi Deus hoc approbet. Ideo in tali iudicio non est tanta perplexitas sicut iudicando dominium alicuius; verumtamen plus credendum est duobus testibus non suspectis quam eidem persone diffamate in propria causa, quia super duobus testibus cadit interrogacio circumstanciarum; ex quorum concordancia vel discordancia patere potest topice si loquuntur uno spiritu veritatis. In una autem persona et specialiter in causa propria non cadit talis discrecio vel probabilitas veritatem profitendi, cum induratus non habens consilium vel auxilium sublevandi ipsum ex scandalo non detegeret proprium peccatum. Jura autem supponunt quod multi sunt proprie salutis inmemores et sic mali, de nullo tamen pertinaciter hoc supponunt, sed eius oppositum nisi evidencia illud suadeat. Nec est articulus fidei nec debeo credere de ignoto preposito quod sit bonus [p. 226] moraliter, sed pie dubitare nisi moveat me evidencia; non tamen debeo ipsum a testificacione reicere nisi probabilis racio assignetur. Et cum in omnibus hiis evidenciis sit probacio duntaxat topica, securum videtur vel probacionem compleciorem querere vel condicionaliter iudicare vel officium illud dimittere. Nec video quin radicatis in ecclesia signis humilitatis et obediencie iudicaretur quilibet a suo ordinario sive preposito utraque parte promittente in ipso, sic quod non vexarent testes aut iudicem in hiis que facerent conscienciam scrupulosam; sed in prefeccione prepositi per prelatum credo quod quicunque prefecerit scienter minus ydoneum quoad Deum propter sanguinem amiciciamque sive lucrum, peccat mortaliter, quia amorem rei temporalis preponderat zelo Dei.

[ENGLISH]

## ¶2 · 226.16–226.31

> [p. 226] Ex omnibus istis colligitur quod modus vivendi Christi et eius doctrina servata pacificarent ecclesiam, specialiter non innitendo proprietati vel excessui temporalium; quod expediret in omni gradu ecclesie ut dominis secularibus et religiosis et generaliter in clericis et laycis observari. Tunc enim lex Dei foret in precio et lex hominum qua temporalia perquirunt civiliter parvipensa; et antequam ista religio invalescat, nunquam stabit ecclesia inturbata. Ad tantum magnificant quidam leges humanas quod dicunt iudicem civilem sciendo testes false deponere, debere eciam contra conscienciam bona veri domini sentenciando secundum allegata et probata alteri non domino applicare, quia aliter, ut dicunt, lex deficeret, cum tamen oporteat quod habeat cursum suum. Et illa videtur sentencia sancti Thome secunda secunde, questione LX.

[ENGLISH]

## ¶3 · 226.32–227.5

> [p. 226] Contra istud arguit dominus Armachanus IV De Pauperie VII capitulo sic: Quitquid quis fecerit contra conscienciam ut sic peccat, omne tale iudicium facit huiusmodi iudex contra conscienciam vel debet habere super hoc conscienciam, ergo ut sic peccat. Maior patet per Apostolum Rom. XIV, 23, ubi dicit, quod qui iuxta ceremonias legis antique reputat cibos aliquos esse [p. 227] immundos, et discernendo mundum ab inmundo manducat contra conscienciam de inmundo, peccat mortaliter. Omne, inquit, quod non est ex fide, id est contra conscienciam, peccatum est. Et minor patet ex sex evidenciis supradictis de faccione iniurie.

[ENGLISH]

## ¶4 · 227.6–227.29

> [p. 227] Sed hic dicitur quod iudex non est sibi conscius vel saltem non debet sic iudicando, cum procedit legittime; iste fucus excusaret omnes iniquos, quia sicut persequentes apostolos putaverunt se Deo prestare obsequium, ut prophetat eis Joh. XVI, sic raptores, homicide et quasi omnes malefici sine consciencia reputant se bene agere. Cum ergo racio vel potencia racionandi, quam quidam vocant liberum arbitrium, ad hoc data est homini, ut sciat discernere bonum a malo, et malo vitato bonum eligere in effectu, videtur quod iudex in casu posito non est excusabilis de hoc quod non habet conscienciam, cum sic debet; ad hoc enim Deus dedit sibi istam sentenciam vel scienciam, ut volitiva sua per illustracionem intellective eligat conformiter voluntati divine, quia Luc. XII, 47 dicitur: Ille autem servus qui cognovit voluntatem domini, et non se preparaverit nec fecit secundum voluntatem eius, plagis vapulabit multis. Et pro argumento huius argumenti scribitur Eccli. XV, 18: Ante hominem, inquit, vita et mors, bonum et malum quod placuerit et dabitur illi. Cum ergo iudex signatus scit quod ille pro quo sentenciat iniuste, et per consequens contra voluntatem Dei, exponit data bona, videtur quod faciendo iniuriam tamquam servus infidelis scienter domino suo adversatur.

[ENGLISH]

## ¶5 · 227.30–228.11

> [p. 227] Item, omnis voluntarius consensus ad peccatum cognitum esse huiusmodi est peccatum; sed iudex datus voluntarie consentit parti iniuste in casu posito, ergo peccat; vult enim quod habeat datum bonum et scit quod hoc est iniustum. Non enim valet hoc sophisma quod iudex vult ipsum occupare solummodo illud iuste, quia displicet sibi quod deest sibi iusticia. Sic enim inprecantur peccatores notorii; inquiunt: utinam actus quem facimus non esset peccatum, quia indubie peccant graviter sic volendo cum volicione illa impleta perversa foret iusticia; et pro assumpto concordant omnes [p. 228] sancti doctores quod consensus ad peccatum notorium est peccatum, dicente Apostolo Rom. I, 32 post enumeracionem fornicacionis, doli et aliorum peccatorum: quoniam, inquit, qui talia agunt, digni sunt morte, non solum qui faciunt ea, sed qui consenciunt facientibus; ymmo iudex in casu posito preberet parti inique auxilium, videtur esse in casu Josaphat regis qui Achab regi prebebat auxilium, ut recitatur II. Paralip. XIX, 2 quem Yeu propheta filius Hanani sic alloquitur: Impio prebes auxilium et hiis qui oderunt Dominum amicicia iungeris et idcirco iram quidem Domini merebaris.

[ENGLISH]

## ¶6 · 228.12–229.14

> [p. 228] Item, videtur manifestum, quod omnis iudex sic iudicans contravenit mandato domini Exod. XX, 16 et Deuteron. V, 20: Non loqueris contra proximum tuum falsum testimonium Sed omnis divino mandato contravencio est mortalis, ergo iudex debet taliter iudicare. Assumptum patet ex hoc quod iudex huiusmodi sentenciando falsum asserit scienter, quia contra partem cui iniuriatum est contestatur, quod non ista sed pars adversa habet iusticiam, quod manifestum est loqui contra proximum falsum testimonium. Et eo est testimonium tale iudicis periculosius testimonio testium qui inducunt, quo statu iudicis est eis alcior, testificacio sua ad exequendum iniusticiam est expedicior et contra scienciam suam attestacio falsidica concludens finem nequicie ac pluribus malis consenciens est manifestior. Ymmo videtur esse contra legem nature Math. VII, 12. Hoc facias alii quod tibi vis fieri. Ideo videtur esse de tribus peccatis ad Deum clamantibus Jac. V. Ymmo iuxta diffinicionem mendacii quam dat Augustinus in libro suo De Mendacio et contra mendacium videtur esse manifestum mendacium. Cum ergo nullum mendacium potest esse nisi peccatum quod nemo pro salvacione tocius mundi committeret, videtur quod nullus iudex secundum sic allegata et probata daret iudicium quod non pocius foret verum aut rectum quam probatum, tum quia falsum nichil probat, sed argumentum [p. 229] iudicis deficit in materia, tum eciam quia unus iuxta testes veridicos pro eodem tempore sentencians oppositum iuste iudicaret, sicut patet reverso iudicio per falsificacionem testium vel alium defectum iudicii opertum, ergo etc. Confirmatur ex hoc, quod Pylatus iudicavit Christum ad mortem civiliter secundum allegata et probata, ut hic loquimur et tamen iniuste, ergo tale iudicium non excusatur ab iniusticia. Assumptum patet Johannis XIX, 13: Sedens pro tribunali qui dicitur Lithostrotos tradidit eis Jesum ut crucifigeretur. Ex quo textu Augustinus obicit, Omelia CXVI super Johannem, quod Christus crucifixus est iudicio atque potestate presidis per hoc quod dicit, non ut crucifigerent, sed ut crucifigeretur; et hinc notat Johannes quod milites hec fecerunt.

[ENGLISH]

## ¶7 · 229.15–229.30

> [p. 229] Quod autem civiliter iudicavit, patet quod non secundum legem Dei vel veterem, sed reprobavit causas quas ipsi offerebant contra Jesum. Ideo non superest secundum quam legem si non secundum Romanam cuius ipse fuit substitutus, deputatus ad cognoscendum in causa mortis ablata per Romanos ista potestate a Judeis dicentibus: Nobis non licet interficere quemquam. Quod autem secundum allegata et probata, ex hoc videtur, quod Pilatus habuit magnam diligenciam ad salvandum Christum. Ideo tantum distulit iudicium, nunc flagellans eum, ut vel sic quietarentur de ipso sic aput eos emendato et dimisso, ut loquitur scriptura Luc. XXIII, 16, nunc lavans manus et dicens: Innocens ego sum a sanguine iusti huius Math. XXVII, 24, et nunc repellens eorum accusacionem dicens: Ego non invenio in eo causam Joh. XIX, 6.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 225:
1—2. Cod.: fortitudine. Corr. in marg.
13. Cod.: deposicioni.
27—29. non—testibus in marg.
35. Cod.: et scandalo.
38 In marg.: disponunt.
---

p. 226:
25. Cod.: quedam leges quedam.
33. Cod.: bona veri domini bona. In marg.: Judex contra conscienciam non debet iudicare. [word stands at l. 27]
32. Cod.: Armichanus.
---
31. Sti. Thomae Opp. (Ed. Ven. 1774) tom. III, 257 et seqq.
32. De Dom. div. p. 444.
33. l. c. pag. 444.

p. 227:
1—2. manducet— inmundo in marg.
7. debet sic. Adde: esse. [word stands at l. 17]
16. posito in marg.
21, 22. preparaverit; pre in marg.
40. Cod.: forent.
---

p. 228:
9. Yeu (= Yehu); in textu Jesu; Corr. in marg.; ib. Cod.: filius Manti.
10. amicicia in marg; ib. In marg.: Impio non prebere auxilium.
---
8. Cf. De Pauperie Salvatoris l. c. p. 445. [word stands at l. 12]
31. Sti. Augustini Opp. tom. VI, p. 419.

p. 229:
4—5. In cod.: operatum; corr. in marg.
24. Nunc; in marg.: modo.
27. Cod.: ergo; corr. in marg.
---
11. Sti. Augustini Opp. tom. III, pars II, pag. 796.
21. Joh. XVIII, 31.
26. Lucae XXIII, 16.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 225: Testibus creditur quandoque et discreditur. | non — testibus
p. 226: Quitquid quis fecerit contra conscienciam ut sic peccat, omne tale iudicium facit huiusmodi iudex contra conscienciam vel debet haberelb super hoc conscienciam, ergo ut sic peccat. Maior patet per Apostolum Rom. XIV, 23, ubi dicit, quod qui iuxta ceremonias legis antique reputat cibos aliquos esse
p. 227: immundos, et discernendo mundum ab inmundo manducat contra conscienciam de inmundo, peccat mortaliter. Omne f | quod non est ex fide y id est contra con- | scienciam, peccatum est. | Ille autem servus qui cognovit voluntatem domini, et non se preparaverit nec fecit secundum voluntatem eius, plagis vapulabit multis. | Ante hominem, | vita et mors, | bonum et malum quod placuerit et dabitur illi.
p. 228: qui talia agunt, digni sunt morte, non solum qui faciunt ea> sed qui consenciunt facientibus; | Impio prebes auxilium et hiis qui oderunt Dominum amicicia | iungeris et idcirco iram quidem Domini merebaris. | Non loqueris contra proxirnum tuum falsum testimonium | Hoc facias alii quod tibi vis fieri. | Impio non prebere auxilium.
p. 229: Sedens pro tribunali qui Jicitur Litho- | strotos tradidit eis Jesum ut crucifigeretur. | Christus crucifixus est iudicio atque potestate presidis per hoc quod dicit, non ut crucifigerent, sed ut crucifigeretur; | Nobis non licet interficere quemquam. | ipso sic aput eos emendato et dimisso, | Innocens ego sum a sanguine iusti huius | Ego non invenio in eo
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **16-c** (pp. 217–221): p. 219 *observando*
- **16-d** (pp. 221–225): none
- **16-e** (pp. 225–229): p. 226 *ydoneum*
