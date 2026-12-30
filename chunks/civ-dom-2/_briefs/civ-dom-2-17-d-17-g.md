# Translation brief: civ-dom-2 17-d–17-g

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-17-d.md chunks/civ-dom-2/wyc-civ-dom-2-17-e.md chunks/civ-dom-2/wyc-civ-dom-2-17-f.md chunks/civ-dom-2/wyc-civ-dom-2-17-g.md` once and fix what it reports.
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

## Glossary (the 1816 rows these chunks use; the full file is GLOSSARY.md)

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
| prescitus, -i | **the foreknown** | ⭐ Wyclif's technical term for those God foreknows will be damned. It is **not** "the reprobate" (*reprobi* → "the reprobate"). Explain it in a note at its first occurrence in **each work**. The English word misleads on its own and Penn explains it only once (T. p. 361 n. 12). Pilot. |
| presciencia | foreknowledge | |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| corpus Christi misticum | the mystical body of Christ | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| matrix ecclesia | mother church | The local mother church (cathedral or metropolitan); a **C** note at the first occurrence in each chunk, to keep it apart from the church as *mater nostra*. |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| iuvencula | young girl | The church militant as Christ's young bride; kept apart from the Song's *adolescentula* "young maiden" (DR). |
| prepositura | office of superior | The abstract beside *prepositi*. |
| forisfacere | commit forfeiture | With an object, "make forfeit" (*Quatt. sect.* 249.7, 249.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| panis / vinum | bread / wine | |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| cultores accidencium / signorum | worshippers of accidents / of signs | Wyclif's name for the defenders of the accident without a subject. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| peregrinacio | pilgrimage | The church's way to the *patria*. |
| canoniste | canonists | Beside *decretiste* "decretists". |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| baptiste signorum | baptizers of the signs | Not "Baptists". |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| provecciores doctores | more advanced doctors | Beside *moderni doctores*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. |
| suscepcio (sacramenti) | receiving | Of the sacrament; kept apart from *accepcio* "reception" and from *suscepcio* of the nature "taking-up". |
| sanctificacio | sanctification | |
| secta signorum | the sect of the signs | Wyclif's name for the *moderni*. |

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
| potencia regulata racione | power regulated by reason | Pilot. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). (3 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| dotacio | endowment | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| clerus cesareus | the caesarean clergy | Wyclif's term for clergy in secular office. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| brachium seculare | the secular arm | (7 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| ius patronatus | right of patronage | |
| prescripcio | prescription | The legal title by long use. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| simonia | simony | (3 sites). |
| beneficium ecclesiasticum | ecclesiastical benefice | |
| patronus | patron | Of a benefice. (13 sites). |
| procurator; procuratrix | proctor | Pollard's word. |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| censura | censure | (4 sites). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| commercium; commercari | trade; to trade | |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). |
| religiosi | the religious | Members of the orders. |
| claustrales | cloisterers | |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| possessionati | the possessioners | Endowed religious. |
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| locus a maiori | the topic from the greater | The dialectical topic; for *a simili* see "the topic from likeness" (2026-09-28 row). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| contribules | countrymen | Lev. 25:17 (DR). |
| franchisia | franchise | |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| privilegiandus | the one to be privileged | |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| scandalizari | be scandalized | The passive; the active row stands. |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| nomina transcendencia | transcendent names | |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| raptor | robber | With *predo*. |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| ius divinum creatum | created divine law | against the law eternal in God. |
| lex caritatis | the law of charity | recurring; no row yet. |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| dux (exercitus) | general | the pope as general of the church militant. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). |
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). |
| credulitas | credence | With *credere*, believe (*Dial.* 23.17–24.4). Ruled 2026-09-28. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| locus a simili | the topic from likeness | Wyclif's jibe *a simiali similitudine*: "from apish likeness". (6 sites). |
| sophisticari | to play the sophist | |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| descripcio | definition | Not "description" (T. p. 363). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| aggregative | aggregatively | The church taken as an aggregate of its members. |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| color (*non est color*) | colour (a plausible ground) | The period sense, as in "colour of title"; never "pretext". A **C** note at the first occurrence in each chunk. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| colorare | give colour to | The verb beside *color*. |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| sancti | the saints | The fathers. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| sophistice | sophistically | |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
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
| intransitive | intransitively | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| Doctor Subtilis | the Subtle Doctor | Scotus. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| carneus / carnalis | fleshy / carnal | |
| ampliativus | ampliative | Beside *ampliacio*. |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| illacio (*mali*) | bringing-on | The logical *illacio* is a separate row, "illation". |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). |
| capitales doctores | the chief doctors | |
| intricaciones sophistice | sophistical entanglements | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| illusor | deceiver | |
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| illusivus | deceptive | Beside *illusor*. |
| conversari | live one's life (among men) | Beside *conversacio*. |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| significatum | significate | Kept apart from *signatum* "thing signified". |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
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
| colorate | with colour enough | With a plausible ground (cf. *color*). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| filiacio | sonship | |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| doctores signorum | the doctors of signs | The logicians who reason from terms, not things. |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| beatificabilitas | beatifiability | |
| posicio anime | the laying-down of the soul | John 10:17–18; not the logical *posicio* "position", C note. |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | |
| secta signorum | the sect of the signs | Beside *doctores signorum*. |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| figurare | figure | Both senses: to prefigure (the lamb figured Christ) and to shape (*figurare Deum nostrum*), which Wyclif plays on; one English word keeps the pun. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. |
| describere | define | The verb of *descripcio* "definition". |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. |
| illusio | illusion | Kept apart from *decepcio* "deception". |
| aliquitas | somethingness | Being a something (*aliquid*). |
| cedere (in) | give way (into) | Of the bread passing into the body. |
| informacio; informare | informing; inform | Of a form in its subject; not "information". |
| revera | in truth | Kept apart from *vere* "truly". |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| armatura | armament | Both weapon and armour. |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| locus a maiori | the topic from the greater | The dialectical topic. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| bonificacio | bettering | Of the bread made better, not destroyed. |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. |
| figuracio | figuration | Beside *figura / figurare*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". |
| generancia | begetting | |
| illacio (logical) | illation | Kept apart from *consequencia* "inference" and from *illacio mali*. |
| locus a completa similitudine | the topic from complete likeness | Beside *locus a maiori*. |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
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
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| locus ab insufficienti similitudine | the topic from insufficient likeness | the negative of the ruled topic from sufficient likeness. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| portancitas | burden-bearing | non-classical; the ass and camel figure. |
| assessor (iudex) | assessor judge | the saints sitting with Christ in judgment. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. |
| animacio | animation | the giving of animal life in generation. |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| legifer | lawgiver | Christ as lawgiver; recurs in the law-of-Christ argument. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| stipendia | wages | the pay given to princes, as Luke 3:14. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| mancipium / mancipare | bondman / consign as a bondman | the civil servant as property, kept apart from the ruled servus (servant) and servitus (servitude). |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| ingenuitas / ingenuus | freeborn dignity / freeborn | the dignity of free birth, kept apart from nobilitas (nobility) and generositas (high birth). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| filii populi | sons of the people | children born out of wedlock in English law. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| mancipacio | consignment as bondmen | the noun of the ruled mancipare; Christ's law as bondage. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| domestici | those of the household | taken as the parish clergy among their own people, against the friars; no row. |
| oblacio / oblaciones | oblation(s) | paired with decime throughout; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| descriptive | by definition | adverb of descripcio (row: definition); tagged with descripcio. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| locus ab insufficiente similitudine | the topic from insufficient likeness | the negative of the ruled locus a sufficienti similitudine; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| ex certa sciencia | of certain knowledge | papal formula; no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| occidui (nos) | we westerners | the Latin church against the Greeks. |
| fides media inter opinionem et scienciam | a faith midway between opinion and knowledge | the schools' definition; should be stable across volumes. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| locus ab auctoritate | the topic from authority | beside the other locus rows; locus alone (441.24, 441.25) the topic. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| hortacio (prudens) | exhortation | registrum's name for the chapter's prudens fraterna correccio. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| potestas informis | unformed power | after fides informis; power without lordship. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| previndicare | forestall | lay claim beforehand against (the royal majesty); B preiudicare. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| cultores (legis divine) | cultivators | those who tend the law; the cultor row (worshipper) belongs to the sacrament. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| sciencie lucrative | the lucrative sciences | the two laws against theology; recurs in Wyclif. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| claustraliter | in the cloister | adverb of claustrales. |
| inydoneus | unfit | of a man provided to a cure. |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| obviare sibi ipsi | run against itself | self-contradiction of a position, not the logical meet of the obviare row. |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| census | tax | tribute paid to rulers, beside tributum tribute (Matt. 17). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| ordo (of a sentence) | order | the judicial order of the canon's triad; not the clerical order. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| patronatus | patronage | the thing held, beside ius patronatus (right of patronage). |
| presentacio / presentare | presentation / present | to a benefice. |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| lex armorum | law of arms | the customs of war; Wyclif's three laws from scripture. |
| rex armorum | king of arms | David as king in war; also the herald's title, so kept literal. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| foris factura | forfeiture | a crime that forfeits life or goods. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| circumpalpitare | flutter about | of seduced seculars. |
| carnifex | butcher | the warrior who kills without authority. |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. |
| stipendiarius | hired soldier | the paid soldier who cannot know whether his general is in grace. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| sinistra bona | the left-hand goods | riches (Prov. 3:16). |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| subtilizacio | refinement | beside variacio, the added rites. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| vitulamina | slips | Wis. 4:3 (Douay bastard slips), the orders as grafts on the holy root. |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| inhabilitare | disqualify | inhabilitantes ad merendum. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| binarius | pair | the friars going two by two. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| figuracio | figuration | Augustine's per figuracionem, beside figura. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| figura levitatis | figure of smoothness | levitas from smooth, the clean break at Emmaus. |
| opponere (ordinandis) | examine | to put questions to ordinands. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| pulsio / traccio / veccio / vertigo | pushing / pulling / carrying / whirling | Aristotle's four kinds of motion by another. |
| sanguisuga | horseleech | Douay, Prov. 30:15. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| casualiter | by chance | Wyclif's reading of Lincoln's forte: not of necessity. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| vocabulum (rerum) | name (of things) | the canon's vocabula; kept apart from nomen only if a ruling wants it. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside the a simili row (locus a simili). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| figurancia | figuring | the act of figuring, kept apart from figura (its row) and figuracio (its row). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| binarius | pair | Wyclif's mendax binarius on the doubled signa of Ps. 73:4. |
| significancia (panis et vini) | signifying | beside signancia (its row). |
| locus (physical); locatum | place; located thing | Aristotle's place, kept apart from the topic rows (locus a simili etc.). |
| assistere (sacramentaliter) | be present (sacramentally) to | Christ's presence to the earthly substance, which remains. |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| iudaisare | judaize | of those who carry the old law's priestly judgment into the law of grace. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| panis sacramentalis | sacramental bread | Wyclif's defined term (quid nominis, 180.17–20). |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. |
| duodena | dozen | the twelve witnesses. |
| percuntacio | question | Arnulf's five questions. |
| conpalpitare | grope | of Guitmund's uncertain teaching. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| assistencia / assistere (Christi, to the pope) | standing by / stand by | Christ's aid to the pope, kept apart from the assistere (sacramentaliter) row. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| construccio intransitiva | intransitive construction | beside the intransitive row and predicacio ydemptica. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| locus a testimonio | the topic from testimony | beside the locus a sufficienti similitudine row and argumentum topicum. |
| generacio signorum | the generation of signs | the sect of the signs (16-a: generacio signa querencium, the generation of those who seek signs). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| adorare condicionaliter | adore conditionally | the religious adore the host on the condition that it is consecrated. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| signum patens | open seal | sub signo patente sui capitanei: the head of the order's sealed answer, as letters patent; kept apart from the signum row (sign). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. |
| iudaisantes | judaizers | under the iudaisare row; those who argue from Solomon's temple. |
| paritas | parity | sufficient parity between Paul's collections and alms to the orders. |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. |
| ordo (a religious order, or the order of the church) | order | the existing ordo rows are the order of a sentence, ordo generalis / privatus, per accidens, cesareus; the plain religious sense recurs through Book III and has no row. |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| correccio ab extrinseco | correction from outside | kept apart from correpcio (reproof) under the corripere row. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| irregularis (of the professed religious) | irregular | the regular called irregular because his rule stands outside Christ's (as 01-a n. 15). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| status innocencie | the state of innocence | recurring; untagged. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| ducatus | generalship | beside dux (exercitus) general. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| debellare | war down | Gregory's word; kept apart from bellare wage war. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| claustralis (singular noun) | cloisterer | beside the claustrales row. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| assessor (in die iudicii) | assessor | the apostles beside Christ as judges; no row. |
| reliccio (omnium) | leaving | the apostles' leaving of all things, kept apart from dimissio and renunciacio. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| testificacio (gracie) | testimony | the three signs of grace. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| paupertas habitualis | habitual poverty | the five degrees. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| status ingenuus | the freeborn state | tagged under ingenuus. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| adventicius | adventitious | what comes to a man from without, against virtues and vices; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| infringibilis | unbreakable | of scripture; no row. |
| binarius (infamis) | the number two | numerical sense, with infamis by its row (disreputable). |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| felicitas | happiness | beside the ruled felicitas vie; kept apart from beatitudo blessedness, which alternates with it in the same sentences. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| instinctus | instinct | special promptings of those who hold primacy. |
| summus modus | the supreme mode | Augustine; the pun with ad modum respicit wants one word. |
| insuffocari | be choked | by the world. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| villa | estate | Augustine's hec villa mea est and Peter's purchase; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| decertacio | contest | no row. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| fatuari | play the fool | cum enim non fatuaremur istis arguciis; no row. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| coniuges (in Clement's letter) | spouses | the community of spouses in the canon Dilectissimis; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| septenarium | the set of seven | the seven things left in Mark 10:29, beside the octonarius row (set of eight). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| ficcio | fiction | a fictive ground of title. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| astucia | piece of craft | the little foxes' arguments taken up in turn through chapter 15. |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside locus a minori. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| mercacio / mercandia / mercancia | trading | the activity, kept apart from commercium (trade) and negociacio (dealing). |
| mercator | trader | kept apart from institor (merchant) and negociator (dealer). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| merces | hire | the wage owed for merit, kept apart from premium (reward). |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| status medius clericalis | the middle clerical state | between innocence and blessedness. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| merces (merx) | wares | goods for sale; kept apart from the merces row (hire). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| bonificare | make good | circumstances make an act good accidentally. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. |
| natura infecta | infected nature | fallen nature, from which polity is brought in. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| irreligiosus | irreligious (not of an order) | beside religiosi; the editor's foot would add et religiosis. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| indisponere | indispose | civil lordship unfits the cleric for the offices of Jer. 1:10. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| baro / comes | baron / earl | civil dignities; comes is earl here, not count or companion. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| bestialitas | bestiality | the counterpart of heroic virtue in Eth. VII.1; untagged. |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| coniector (iurium) | conjecturer (of the laws) | pun on coniector, dream-interpreter, with sompniant. |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| patrocinium | protection | Hugh's protection owed by the royal power in return for service. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| induicio / hospitacio | clothing / lodging | the corporal works of covering. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| preconisare | proclaim | founders proclaimed as heads. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). |
| synodus / synodica auctoritas | synod / synodal authority | no row. |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| potencie assensitive | the powers of assent | print confirmed on the plate; editor's margin inward assent. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| filius predestinacionis | son of predestination | beside filius adopcionis. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| verbum ociosum / ocium | idle word / idleness | Matt. 12:36 and Bernard's play on ocium. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| ociositas | idling | kept apart from ocium idleness (its row) in the same sentence. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| delictum | offence | Douay's word at Rom. 5:18. |
| insuffragabilis | beyond aid | the devil's sin with no tempter; keeps the suffragari family. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| locus ab insufficienti similitudine | the topic from insufficient likeness | the negative of the locus a sufficienti similitudine row. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| factibilitas | makeability | beside faccio. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| adopcio (to sonship) | adoption | the adopcio row has choice (another sense). |
| filius regni / filius dyaboli / filii gehenne / filii amicicie | son of the kingdom / son of the devil / sons of Gehenna / sons of friendship | recurring set beside filius predestinacionis. |
| gracia baptismalis | baptismal grace | set against the grace of predestination. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| adopcio (duorum bonorum) | choosing (between two goods) | not the W49 filial adoption row. |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| baptismus sanguinis | baptism of blood | third of the triad; the flaminis / fluminis rows exist. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| ira | anger | the iracundia row (wrath) says kept apart from ira; ira has no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| felicitati | those made happy | the souls in purgatory assured of blessedness; beside the felicitas row. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| vulpecula | little fox | Song 2:15, as 15-a and 20-a render it; no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| mercenarius | hireling | Douay's word (John 10:12). |
| manus mortua | the dead hand | mortmain; the note gives the legal word. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| stipendia (soldiers', Luke 3:14) | pay (Douay), carried into the comment | the row has wages, kept at 21.17 of the clergy. |
| stipendiarius (of the emperors' soldiers) | in the pay of | the row's hired soldier would double soldiers. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| suspensive | by hanging | or by suspension; C note. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| messis aliena | another's harvest | proverbial, meddling in another's right. |
| supple | supply | the commentator's direction to add words. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| libertus | freedman | Roman law, then of every creature before God. |
| patronus (of a freedman) | patron | the former master; fourth sense of the row; G note. |
| potestas revocativa | power of revoking | the lords' reserved power over endowments. |
| in dominico | in demesne | held in one's own hands. |
| accio (competit accio) | action (an action lies) | legal sense; not accio the category. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| purgative / invasive | by way of purging / by way of attack | the two defences against a charge of heresy. |
| fornicaria | fornicatress | a cleric's concubine, in the decretal. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| feretrum | shrine | the reliquary in the church, not a bier. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| dissimulare (servire) | make a pretence of | beside dissimulacio (peccati) overlooking; C note n. 12. |
| conpaccio (seminea) | compactness | faith without gaps. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| prima veritas | the first truth | of Christ. |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| turbativus | disturbing | paired with infectivus. |
| institucio Cesaris | the institution of Caesar | the endowment, against Christ's institution. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| avaricia proditoria | traitorous avarice | with the proditor row. |
| modus corripiendi (hortative, coactive) | manner of reproving (by way of exhortation, coactively) | the chapter's division. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| castigamen | chastisement | with castigacio. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| conministratorius | that ministers together | of the taking-away; T note n. 18. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| fortificacio (racionis) | strengthening | of an argument. |
| sensibiles (men troubled in logic) | men given to the senses | not perceptible; beside proprietarii sensibiles. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| regnicole (sui) | inhabitants of his kingdom | the regnicole row, singular kingdom. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| obnoxius (recto iudicio) | hurtful to | subject to is possible; C note. |
| arguere (sacerdotes) | rebuke | Douay at Prov. 9:8; the arguere row has argue against. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| absit hec, nisi | far be these things, unless | C note. |
| dandus (sanctus) | any saint one may posit | dare, to posit an instance, beside the est dare row. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| alienata (hec temporalia, before Silvester) | alienated | kept apart from, not taken from; C note. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| instans (particularis ecclesia) | in need | obscure. |
| gradus (heretici) | degrees | stages in heresy. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| capit ingenium (oracio) | catches the wit | of a sentence that takes a man in. |
| ius commissivum | a right that is committed | by God's commission. |
| commoditas (posse) | convenience | beside honestas, decency. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| conventualis (ecclesia) | conventual church | of a religious house. |
| species specialissime | the most special species | logicians' term, of faults. |
| pertinenter male | ill to the purpose | ill in the sense the argument needs. |
| remissius (peccare) | less intensely | of the degree of a sin, not the remisse row. |
| resistere contrario | resist one's contrary | natural power, the ground of the lords' power. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| sollicitudo laudabilis / tollerabilis / vituperabilis | praiseworthy / tolerable / censurable solicitude | censurable kept apart from culpabilis blameworthy. |
| sollicitudo previa | previous solicitude | care that runs ahead of the need. |
| bona media | middle goods | goods of nature, between the greatest and the least goods. |
| institucio primaria / cesarea | first / caesarean institution | by the institucio Cesaris row. |
| pro semper / semper (obligare) | for always / always | the row pro semper obligans gives binding always, which loses the distinction made here; C note. |
| interpellacio, interpellatus (for interpol-) | interruption, interrupted | spelling of the interpolatus row, of breaks in an act. |
| remissio (gracie) | remission (slackening) | the remitti / intendi family, not forgiveness; C note. |
| obligacior | more bound | comparative of obligatus. |
| mediocres | men of the middling sort | against eroyci; beside mediocritas the mean. |
| effectualis retribucio | effectual requital | good returned to enemies in deed. |
| exemplans conformitas | exemplary conformity | of deed to word. |
| lex cesarea (neutral) | caesarean law | the approved law of Caesar; the row calls the term pejorative, C note. |
| clericus cesareus | caesarean cleric | as the prelatus / sacerdos cesarius row; glossed as a half-cleric. |
| iusticie complecio | the fulfilment of justice | kept apart from iusticie complementum, the full measure of justice. |
| persequens, persecutus (at law) | the one who pursues, the one pursued | with the persecucio (lawsuit) row. |
| pars activa / pars adversa | the acting party / the adverse party | the two sides of a suit. |
| affeccio proprietarii | the affection of a proprietor | beside affeccio proprietaria. |
| iudicium seculare / spirituale / mixtim | secular / spiritual / mixed judgement | division of practical judgement. |
| virtualis (theriac) | powerful | our emendation of ritualis; the virtualiter row does not fit a remedy. |
| contemptibilis (1 Cor. 6:4) | contemptible; most despised inside the verse | the comment turns on the bare word. |
| intrinseci / extrinseci | insiders / outsiders | members of the church and those without. |
| condescendere, condescensio | condescend, condescension | Gregory; without the modern scorn. |
| status divinus | the divine state | the apostolic state of the church, against dotacio. |
| primus / secundus / summus gradus renunciandi | first, second, highest degree of renouncing | not the gradus of office. |
| alternare (in ministerio) | alternate | Paul's turning from work to work. |
| iudicium consilii / secundum iudicium | the judgement of counsel / the second judgement | counsel and commandment as two sentences of one judge. |
| lex intrinseca | a law of their own within | with intrinseci insiders. |
| lex particularis | particular law | against leges communes, common laws. |
| ministracio communicativa | sharing ministering | with dominium communicativum. |
| personalis coaccio | personal compulsion | mark of civil lordship. |
| iterum nunciare / renuere | announce again / refuse | the two etymological senses of renunciare. |
| dominancia civilis | a civil lording | beside dominium and dominacio; tag not given. |
| racio communitatis / proprietatis | the account of community / of ownership | the ground on which the soul is called one's own. |
| bonum generis | the good of birth | lineage; not bonum de genere. |
| martirium quantum ad extrinseca / intrinseca | as to outward / inward things | the frame of the passage. |
| extensivum / intensissimum | extensive / most intense | of suffering. |
| sanguis intercutaneus | the blood beneath the skin | first of the three bloods. |
| inferior / superior pars racionis | the lower / higher part of reason | scholastic pair. |
| revelacio (specialis, spiritualis) | revelation | no row; what alone lets a judge know another's state. |
| scandalum | scandal | noun beside the scandalizare rows. |
| prophecia | prophecy | no row. |
| incertitudo (our conjecture for intercidenda) | uncertainty | paired with perplexitas. |
| circumstancie meriti / peccati | circumstances of merit / of sin | the seven of the schoolroom verse. |
| convivare / conviva dapifer | feast / a host who provides the table | conviva here the giver, not the guest. |
| superexistencia Dei | the super-existence of God | no row. |
| complementum (of a reply) | supplement | the row iusticie complementum does not fit. |
| malum moris | moral evil | MS reading restored; pair of malum de genere. |
| iudicium temerarium / discretum | rash / discreet judgement | three ways in which it is rash. |
| sentencia (dominii, ad penam) | sentence | judicial sense, C note. |
| sentencia vel sciencia (Dei dono) | judgement or knowledge | the power of judging; C note. |
| conscius sibi | conscious [of wrong] in himself | in 16-d conscius de is aware of. |
| contestacio (viginti quatuor virorum) | attestation | of the attaint jury; the contestacio row is of bishops. |
| allegata et approbata | what is alleged and proved | approbata for probata. |
| homicidium interpretativum | interpretative homicide | anger that kills in the heart. |
| irascibilis | the irascible [power] | pair of concupiscibilis. |
| ira viciosa / virtuosa | vicious / virtuous anger | the doctors' division. |
| esse caritativum | charitable being | the neighbour as he lives in one's charity. |
| scandalisacio | scandalization | only where the word is explained; scandalizacio row has scandal. |
| consentanei | at one with this | as 01-e; the consentaneus row has consenting. |
| bellum iustum: iusta vendicacio / licita auctorisacio / recta intencio | just claim / lawful authorization / right intention | the frame of the chapter. |
| nota (secunda) | mark | for the second condition. |
| expugnare (se, suos) | overcome | of oneself and of enemies; expugnant spiritualiter = assail. |
| invadere (fratrem) | invade | one word for persons and kingdoms. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| posicio (at table) | position | the place taken at the wedding and a position held; the logic row's English fits both, untagged here. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| coniuracio | conspiracy | the third of the devil's meanders, in malo sub apparencia boni coniuracio. |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| ineptare | make unfit | of the clergy made unfit by endowment. |
| indisponere (se) | make oneself unfit | the vicar of Christ limed in the devil's net. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| coniugacio | coupling | the pairing of the horseleech's daughters; the earthly marriage to perpetual temporal goods, beside dotari and dotes. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. |
| fornicacio spiritualis | spiritual fornication | the love of temporal goods brought in above Christ. |
| consensus sextuplex | the six kinds of consent | beside consensus quintuplex. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| expugnatores (crucis expugnatorum elevacio) | assailants (the raising of the cross of assailants, a crusade) | the crusade against the censured. |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| protelacio (vite) | prolonging | the accessory cause of Paul's appeal. |
| patencia | plainness | the plainness of the danger; A potenciam. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| penitencia pecuniaria | money penance | penance commuted for money; taxant plays on the canons' penitencie taxate. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| ficcio | fiction | the second evasion; beside the ficticia row (fiction). |
| coaccio / cogere | compulsion / compel | the second objection and its answer turn on what compulsion can fall on. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| invalitudo (legis) | invalidity | the result of ch. VIII. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| descriptibilis | definable | beside descripcio definition and describere define. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| debellacio | warring down | the wars abroad urged by the clergy; debellare has a row, the noun none. |
| conciliarius | counsellor | friars as counsellors of the lords; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| decapicio / decolacio | beheading | of the archbishop and of a deposed rector; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| proselitus | proselyte | Douay Matt. 23:15; no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| iudicium topicum / infallibile | topical / infallible judgement | beside argumentum topicum and signum topicum; untagged. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| carnaliter | carnally | a mode adverb beside the ruled substancialiter and corporaliter; one word. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| doctores recentes | the recent doctors | beside moderni doctores; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| cerimonia | ceremony | only cerimonialia (precepts) has a row. |
| proceres | great men | kept apart from the magnates row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| affabilitas | affability | Grosseteste's term for Christ's bearing; no row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. |
| infringibiliter | unbreakably | adverb of the infringibilis row. |
| exhorbitare a | stray from | as in De blasphemia 73.2; no row. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| cruciata | crusade | Despenser's, 1383; no row. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| patronus (of an order) | patron | the founder whom the order follows; third sense beside the benefice and the saint. |
| coniurator | conjurer | one who conjures by holy names; not coniuracio conspiracy. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| figura (of a habit or the host) | shape | not figure, the thing prefigured. |
| illator | bringer-in | one who brings something in upon others; echoes introducti. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| binarius conventuum | pair of convents | the two companies of thirteen vices; the binarius pair row, not the number two. |
| verba adulterina; ordines adulterini | adulterous words; adulterous orders | one word with adulterare in 2 Cor. 2:17 and with the adulterous generation of ch. 4. |
| protervire | be stubborn | with protervus stubborn, Douay at 2 Tim. 3:4; the protervus row has obstinate, which is kept here for obstinatus 44.23. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| signum claustrale | sign of the cloister | feigned perceptible sign beside the dress. |
| aufugium | shunning | the fourth step of Matt. 18:17. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. |
| propinare | give to drink | the poisoned cup. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| cultor (of a sect) | devotee | neither worshipper nor cultivator fits. |
| ut est bona | as it is good | the measure of ordered love. |
| irregularis (of a killer) | irregular | the canonical impediment; beside irregularitas; G note. |
| colere (a founder) | revere | neither worship nor cultivate. |
| illusor (Jude 18) | deceiver in the comment, mockers inside Douay | the row's deceiver fits the comment's decipiunt; G note. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| macula, maculose | spot, as spots | Douay at Jude 12, carried into the comment. |
| infra aerem | within the air | medieval infra for intra; C note. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| increpare in confuso | rebuke in an indistinct way | under confuse / confusus. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| immunis, immunitas (a crimine) | free, freedom | not immunity. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| mensura (of a rule) | measure | the word the ten arguments turn on; the row is only Wis. 11:21. |
| facilitare ad (observanciam) | make things easy for | the facilitare row with ad. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| securissimus (status) | most secure | superlative under the securitas row. |
| claustralis (adjective, status claustralis) | of the cloister | adjective beside the noun rows. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| a forciori | from the stronger | pair of a pari from the equal. |
| certa remissio | certain remission | against reputativa remissio reputed remission; plays on certos annos certain years. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| informis (argucia) | formless | an argument without valid form; the rows' unformed is of faith and power. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| inconsentaneus | who does not consent to | opposite of the consentaneus row. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| asinare | ride an ass | no row; T note. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| satelles | satellite | after the pseudosatellites row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| excitare | rouse | kept apart from irritare stir up (575.3). |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| occiduus | western | the church and pope of the West; beside the occidui row (we westerners). |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| renuere | reject | as renuendus rejected in De dissensione paparum 573.3. |
| satellites (pape) | satellites | follows ch. 7 of this tract; other volumes also have henchmen; no row. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| adulterinus (signum) | adulterous | as the verba adulterina row; of the contrived sacraments. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| rex pacificus | the peaceful king | taken as Christ; C note. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| clerus intrinsecus / extrinsecus | the clergy within / without | home clergy and that of the curia; the caput intrinsecum row is another sense. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| domesticus (adjective, of Christ) | familiar | at home with his own; the domestici row (those of the household) does not fit; C note. |
| domesticitas | familiarity | noun of the same; shares its English with familiaritas. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| inhiacio | gaping (after) | of the pope and his priests after worldly desires. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| villa (parva) | village | beside castrum; the estate row does not fit. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| corpus misticum | mystical body | of any multitude of spirits; the row has only corpus Christi misticum. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| patronus instabilis | unstable patron | the pope; no row. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| baptizacio spiritualis | spiritual baptizing | under the baptisacio row. |
| presidencia | presidency | the pope's presiding as head; shares its English with presulatus. |
| fides historiaca | faith of the history | the narrative of Gal. 2 as a thing believed; C note. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| eligere (of Christ, and of a good) | choose | elect kept for the cardinals; one Latin word, C note 09 n. 1. |
| temptabilis | who can be tempted | of the pope. |
| adversancia (singular) | opposition | the row has only the plural. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. |
| operarius | workman | beside laborator, labourer. |
| cultores (of the soil) | tillers | neither worshipper, devotee nor cultivator. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| eligibilis (bonum) | worthy of choice | no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| legifer (of a human tradition) | lawgiver | the founder of an order, as the legifer (the pope) row. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| inclusio (religiosorum) | shutting-up | with includi, be shut up; kept apart from inclaustracio. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| crucis elevacio; crucis ereccio | the raising of the cross | the crusade; one English for both; cf. the expugnatores row. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| simoniacus; symoniace | simoniac; by simony | beside simonia and symoniace hereticus. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| machinatus | devised | passive sense of a deponent; C note. |
| licenciare | to license | verb of the licencia row. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| eleccio (summi pontificis) | choice | the choosing of Christ, playing on papal election; C note 04 n. 3. |
| summus pontifex (Christ, in play with the pope) | highest pontiff | the row has high priest; one English keeps the play with 555.1 and 555.6; C note 04 n. 3. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| modus et medium | manner and means | the pair the answer turns on; medium is means throughout ch. 7, not the middle term or the mean. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| legifer (the pope) | lawgiver | Christ's name in the legifer row, here claimed by the pope in Antichrist's own person; C note 08 n. 4. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| specificacio | specification | no row. |
| fides (dare fidem suam) | give one's faith | belief and pledge at once; C note. |
| iuvenis dyabolus / inveteratus dyabolus | young devil / inveterate devil | Wyclif's pair for the foreknown before and after hardening. |
| spiritus dyabolus | spirit devil | against dyabolus incarnatus. |
| domesticari | be tamed | beside domestici, of the household (370.28); no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| coniurare (tales dyabolicos) | conjure | verb of the coniurator row. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| adiutores (dei) | coadjutors, after 1 Cor. 3:9 (Douay); helpers elsewhere | no row. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| securare | assure | verb beside securus secure; no row. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| maturiacio (apostematum) | ripening | of an abscess coming to a head; no row. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| fides militans | the faith militant | after the church militant; C note. |
| petere (assumptum) | beg | after the peticio / petitur row, begging of the question. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| scelus; sceleratissimus | villainy; most wicked | kept apart from crimen crime and facinus misdeed. |
| exteri | outsiders | those outside the order who defend it; T note. |
| obediencia resistiva | resistive obedience | obeying God by withstanding a superior; the card's rendering, no row; tagged on "obedience" only. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| censura machinata | engineered censure | no row. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| sub non gradu | below any degree | literally under no degree; C note. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| coniuracio (dyaboli, armorum) | conjuration | with coniurator conjurer, against the coniuracio conspiracy row; untagged; C note. |
| anticristivus | antichristian | adjective of the anticristus row. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| forisfacere (transitive) | make forfeit | with an object and a dative of the lord; the row has commit forfeiture. |
| miraculum | miracle | kept apart from mirabile wonder (251.2). |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| stipendia (for masses) | wages | by the stipendia row, here for celebrating for the dead. |
| irregularitates (plural) | irregularities | canonical bars from orders, by the irregularitas row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| communis opinio | the common opinion | set against the faith; by the opinio row. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| coniuracio (with the holy name) | conjuring | beside the coniurator conjurer row; not the coniuracio conspiracy row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| clerus sophisticus | sophistical clergy | with predicatores sophistici sophistical preachers (263.21). |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| nostrates | our countrymen | no row. |
| secures armorum | axes of war | no row. |
| expugnacio (infidelium) | overcoming | not the expugnatores assailants row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| patronissa | patroness | no row. |
| brachium militare | the military arm | beside brachium seculare. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| coniunccio (planetarum) | conjunction | astronomical; no row; C note, not eclipse. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| habilior, inhabilior | better qualified, less qualified | by the habilis and inhabilis rows. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| infectivus | which infect | by the inficere family. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| fortitudo (the gift, the cardinal virtue) | fortitude | card ruling; fortis stays strong. |
| documentum (trinitatis) | teaching | shares its English with sentencia; doctrine is doctrina. |
| carneus (voluptates carneas) | fleshly | the row has fleshy, of flesh as matter; of pleasures fleshy misleads; untagged. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| figuralis (dogma) | figural | adjective beside the figuraliter row. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| funiculus | cord | the bonds under Eccles. 4:12. |
| cognatorum coniugacio, coniugium | marrying, marriage of kindred | the coniugacio row has coupling, for the horseleech's daughters. |
| subintrare | enter in | of statutes and of the sects; one word for the echo. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| facere fidem | produce faith | carry conviction; C note. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| eleccio (presumpta) | presumptuous choice | under the eleccio (ceca) row; C note. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| occisor | killer | agent noun of the ruled occisio (killing); interemptor is slayer. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| suscitator (bellorum) | stirrer up | no row. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| mercandia (plural) | tradings | by the mercandia row (trading). |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| subtiliare (partes, fideles) | refine | third shade of the CONTEXTUAL row: make fine by dividing; C note. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| inhabilis | unqualified (to hold office) | "unwieldy" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| recencius | more freshly | Pilot (*Dial.* 2.10) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| conversacio | manner of life | "conversation". |
| habere conscienciam super | to be troubled in conscience over | |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| irreligiositas | irreligion | Ruled 2026-10-02. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| ficcio | fiction | As *ficticia*; Wyclif numbers six *ficciones*. |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| habitus fidei | habit of faith | |
| pars quantitativa | quantitative part | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| deputacio | deputation | |
| responsalis | the respondent | |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". |
| indisposicio | unfitness | Noun of *indispositus*. |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| rectiloqui | those who speak correctly | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| preconium | commendation | |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| beatificacio | beatification | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| copia / habundancia | plenty / abundance | |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| venia | forgiveness | Kept apart from *condonacio* "pardon". |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| colorabilis | colourable | Beside *color*, *colorare*. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| decretiste | decretists | The commentators on Gratian. |
| officiarii | officers | |
| religiositas | religiousness | |
| primogenitura | primogeniture | |
| preco (Dei) | herald (of God) | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| dileccio | love | Kept apart from *caritas* "charity". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| irregularitas | irregularity | Canonical impediment to orders or office. |
| Cestrensis | the Chester [chronicler] | Ranulf Higden, *Polychronicon* (S note at first occurrence in a chunk). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| media (of an argument) | middle terms | |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| locus a simili | the topic from likeness | Dialectical topic. |
| ordo cesareus / divinus | the caesarean / divine order | |
| eleccio passiva / activa | passive / active election | |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". |
| preponderancia; dispensacio | preponderance; dispensation | |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". |
| preternecessarius | beyond necessity | |
| cultus Dei | worship of God | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| bonificare | make good | |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| inhabilitas | lack of qualification | Beside *inhabilis* "unqualified". |
| sacramentum cesareum | caesarean sacrament | Ironic. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| procuratorium | proctor's mandate | |
| patronus (a saint) | patron | A second sense beside the benefice row; untagged. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| capitalis eleccio | the chapter's election | |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| provisio (papal) | provision | |
| proventus | proceeds | Kept apart from *redditus* "revenues". |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| inhabilitare | disqualify | Beside *inhabilis* "unqualified", *inhabilitas*. |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| coloracior | more colourable | Comparative, with the *color* / *colorabilis* rows. |
| obviare; obvia (logical) | meet; meeting | Of a case or argument. |
| ingeniacio | wit | |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| est dare | one may posit | |
| postponere | set aside | "put after". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| recitare | recite | To report, rehearse. |
| narrare | relate | |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". |
| adopcio (positus in adopcione) | choice | The root sense *adoptare* "choose"; not "adoption". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| ineptus | inept | Kept apart from *indispositus* "unfit". |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". |
| scandalizare (the saints) | defame | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| evangelisacio | preaching of the gospel | |
| decapuciacio | doffing of hoods | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| mercari | trade | Beside *commercium*. |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| signum materiale | material sign | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| infecte (loquendo) | imperfectly | C *logice* in another hand. |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |

---

## Chunk 17-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-17-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-17-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "244.17–248.18"
divisions: "cap. 17 (heading 'CAPITULUM DECIMUM SEPTIMUM.' at 233.0); part 4 of 7, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1109 words; 1109 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n251–n255 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 17, part 4: [TITLE]

## ¶1 · 244.17–245.33

> [p. 244] Racio prima est quod rex ad beneficienciam sui et suorum est obligacior, secunda quia inpugnacio eorum de quibus rex habet curam specialem est periculosior, tercia quia ex conmixtione inimicorum tardancium qui iuvarent frustrabitur a meritoria victoria exterorum, quarta quia processus foret facilior et ordo nature exigit per breviora et faciliora tam in humano opere quam doctrina ingredi difficiliora. Facilius enim foret clericos et religiosos possessionatos condicionem ministerii pro temporalibus infringentes humanis legibus cohercere quam extera regna invadere et tantum ius habet ad bona ex prevaricacione ordinis forisfacta quantum ad regna extera; exemplum autem istius veritatis est multiplex. Quilibet enim dux exercitus prius et plus necessitatur expugnare primam aciem belli quam mediam vel postremam; omne quidem agens naturale agit in passum propinquum forcius quam remotum, sicut bestie secundum posicionem irascibilem ex ingenio accionis nature prius et plus resistunt et destruunt illud quod de propius magis nocet. Sed et exemplum domesticum idem docet. Nam si civitas quecunque, Oxoniensis exempli gracia, invasa fuerit per hostes multiplices quorum aliqui ingressi civitatem commixti [p. 245] civibus expugnarent, aliqui per muros civitatis ascenderent et aliqui Londoniis in civitate forciori inclusi ex coniectura referencium illicita proponerent iniuriari Oxonie, nonne foret patens stulticia cives Oxonienses cum inimicis conmixtis egredi villam istam et dimissis hostibus domesticis Oxoniensibus hostes Londonienses expugnare? Patet applicacio parabole, unde in veteri testamento docemur creberrime istam sentenciam. Sic enim Moyses noluit accipere ducatum populi per hostes extrinsecos, antequam post adoracionem vituli occidisset de propriis viginti tria milia hominum, ut sic vindicando placaret Dominum et haberet populum humilem ad bellandum. Patet hystoria Exod. XXXII: Et sic Josue videns ex furacione regule auree iratum dominum noluit procedere ad bellum priusquam illud peccatum in Achan filio Charmi punitum est, ut patet Josue VII, 24. Samuel eciam rogatus in ducem populi precepit ut prius auferrent deos alienos de medio sui I. Reg. VII. Ex quotlibet talibus exemplis docemur procedendo ad bella istum ordinem observare; quo facto cessarent nedum bella inter regna sed concertaciones vel pugne que sunt actus bellici et duella pro temporalibus duorum agonisancium ac tumultus civium. Omnia enim ista bella accendit mater irreligiositatis cupiditas, quam oportet ducem primo extinguere in se et in suis domesticis, quia aliter milites sunt inydonei. Nam si de iniuria vindicari debeat, ut per pacem principalissimam Dei ad homines veniatur ad pacem hominum ad se ipsos, oportet principalissime vindictam inferri in proximos domesticos Dei proditores. Sic enim rex pacificus Salomon de militibus sacerdotibus et mercatoribus suis iniustis intrinsecis primo extinxerat, ut patet III Reg. II capitulo, et hinc pacifice stetit regnum.

[ENGLISH]

## ¶2 · 245.34–246.37

> [p. 245] Et ista videtur michi sentencia beati Gregorii in Registro, nam libro VII capitulo XXIX regine Francorum sic scribit: Cum scriptum sit: Justicia elevat gentem, [p. 246] miseros autem facit populos peccatum, tunc regnum stabile creditur, cum culpa que cognoscitur, cicius emendatur. Ideo cum causa ruine populi sint sacerdotes mali, quis enim pro peccatis populi intercessor se obiciat, si sacerdos qui exorare debuerit gra viora committat ac in vestris partibus sacerdotes inpudice et nequiter conversantur? Ad hec ulciscenda debemus ardenter consurgere, ne paucorum facinus sit multorum perdicio. Et sequitur modus corripiendi personam, si precipitur: Cum vestre auctoritatis assensu transmittimus una cum aliis sacerdotibus hec ut subtiliter querere et secundum Deum debeat emendare: Nec enim sunt dissimulande que diximus, quia qui emendare potest et negligit, participem se procul dubio delicti constituit. Providete ergo anime vestre, providete nepotibus vestris quos cupitis regnare feliciter, providete provinciis; et priusquam creator noster manum suam ad feriendum excuciat, de correccione huius sceleris studiosissime cogitate. Et proximo capitulo sic scribit regi Francorum: Quitquid ad Dei nostri cultum, quitquid ad ecclesiarum reverenciam, quitquid ad honorem cognoscitis pertinere sacerdotum et studiose statui et velitis in omnibus custodiri. Unde iterum vos pulsamus, ut congregari synodum iubeatis, et sicut dudum scripsimus corporalia in sacerdotibus vicia et simoniace hereseos pravitatem omnium episcoporum diffinicione dampnari atque a regni vestri amputari finibus faciatis nec plus illic pecuniam obtinere quam precepta dominica permittatis. Et sequitur: Sicut ergo contra exteriores hostes, ita quoque contra interiores animarum adversarios studete esse solliciti, ut per hoc Dei nostri inimicis fideliter repugnetis et hic feliciter ipsius proteccione regnetis et ad eterna postmodum gaudia duce eius gracia veniatis. Non enim negavit iste sanctus quin domini temporales possunt corripere clerum apostatam, non contendens circa dignitatem et privilegium tamquam clericorum eorum, qui expresse sunt apostate pacem reipublice principaliter perturbantes.

[ENGLISH]

## ¶3 · 247.1–247.12

> [p. 247] Per hoc patet responsio ad fucos sophisticos quos mundiales satellites dyaboli ad colorandum actus bellicos machinantur. Si (inquiunt) secundum religionem christianam non sit alteri resistendum, videtur christianos incidere in opinionem fatuam Judeorum I. Machab. dicencium: Moriamur omnes in simplicitate nostra. Sed econtra fecerunt Abraham, duodecim patriarcharum genera, Moyses, Josue, iudices, David, Machabei et ceteri patriarche, iudices, prophete, reges et sacerdotes qui bellandum laudabiliter peregerunt, ut patet Eccles. XLIV et infra, qui omnes exhinc in cathalogo sanctorum gloriosius inseruntur.

[ENGLISH]

## ¶4 · 247.13–248.18

> [p. 247] Sed utinam sic arguentes per locum ab insufficiente similitudine scirent distinguere circumstancias temporum, addentes sufficiens similitudinis supplementum; aliter enim debent vivere patres veteris testamenti et in iuvenili etate mundi affecti bonis temporalibus figurantibus bona patrie tempore legis gracie expressata, et aliter provecciores filii mundi senescentis qui debent sequi Messiam qui temporalia respuens totus ad celestia inhiabat. Erant enim bella patrum veteris testamenti figura bellorum spiritualium in novo extincta infidelium volencium religionem Christi destruere, que solum ad mandatum Domini sunt aggressa. Que circumstancie cum in novo testamento deficiunt, patet quod et locus a similitudine. Debemus enim primo querere regnum Dei et iusticiam eius, ut Christus precipit Math. VI, 33 capitulo et proporcionaliter ad hunc finem hostes spirituales invadere. Unde I. Cor. IX, 26 scribitur: Sic pugno non quasi in incertum aerem verberans, sed castigo corpus meum et in servitutem redigo. Arma autem huius milicie exprimit II. Cor. X, 4: Arma, inquit, nostre milicie non carnalia sunt, sed sunt arma iusticie diligendo amicos a dextris et inimicos a sinistris, II. Cor. VI, 7. Virtutes ergo sunt arma lucis, que Apostolus Rom. XIII, 12 precipit indui christianos. Et istam sentenciam beatus Gregorius exprimit positam in decretis [p. 248] XXIII questione I: Nisi, inquit, bella ista carnalia figuram bellorum spiritualium gererent, nunquam ut opinor Judaicarum historiarum libri discipulis Christi qui venit pacem dare legendi in ecclesiis fuissent ab apostolis traditi. Quomodo enim bellorum proficeret eis ista descripcio, quibus a Jesu dicitur: Pacem meam do vobis, pacem relinquo vobis, et quibus ab apostolis iubetur: Non vosmet defendentes karissimi, sed magis iniuriam patimini et magis fraudem percipite; denique sciens Apostolus nobis iam bella non esse ultra carnaliter peragenda, sed anime certamina contra spirituales adversarios confutandos ut magister milicie preceptum dat Christi militibus, dicens: Induite vos armaturam Dei ut possitis stare adversus astucias dyaboli, Eph. VI, 13. Hec doctor. Debet enim christiana religio proporcionaliter ad legem Christi esse spiritualior et per consequens facta carnalia veteris testamenti spiritualiter accipere ad edificacionem morum.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 244:
7. Cod.: asse
26. Cod.: infugentes. Ita cod.
28. forisfacta. Cod.: [?fornita].
34. ingenia in cod.
---

p. 245:
3. Cod.: proponenerent. In marg.: Invadendi sunt prius domestici inimici.
9. In marg.: Moises.
---
35. Non libro VII, cap. XXIX, sed libro XI, cap. LXIX Opp. tom. II, 1170/1.
36. Prov. XIV, 34.

p. 246:
9. Cod.: per su.
19. Cod: ad Dei nostrum.
25, 26. Cod.: difficilime dampnari.
29. Cod.: contra deest.
---
9. In textu Gregorii: personam si precipitis.
19. Lib. IX. Epistola LIX Ad Theodericum Francorum regem Opp. tom. II, pag. 1145.

p. 247:
2. Cod.: satallites; ib. Cod.: acolorandum.
16—17. Cod.: iuvineli.
23. Cod.: mollencium.
---
6. I. Macc. II, 37.
37. Decreti Sec. Pars, Causa XXIII. Quaest. I, cap. I.

p. 248:
2. Cod.: ut deest.
32. Cod.: qui Dei graciam.
---
6. Joh. XIV, 27.
7. I. Cor. VI, 7.
19. Sti. Gregorii in Evangelia Lib. II, Hom. XXXVIII Op. tom. I, p. 1636.
21. Matth. V, 43, 44.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 245: Cum scriptum sit: Justicia elevat gen-
p. 246: tem, miseros autem facit populos peccatum, tunc regnum stabile creditur, cum culpa que cognoscitur, cicius emendatur. Ideo cum causa ruine populi sint sacerdotes mali, quis enim pro peccatis populi intercessor se obiciat, si sacerdos qui exorare debuerit gra | viora committat ac | in vestris partibus sacerdotes inpudice et nequiter conversantur? Ad hec ulciscenda debemus ardenter consurgere, ne paucorum facinus sit multorum perdicio. | personam, si precipitur: Cum vestre auctoritatis assensu transmittimus una cum aliis | sacerdotibus hec ut subtiliter querere et secundum Deum debeat emendare: Nec enim sunt dissimulande que diximus, quia qui emendare potest et negligit, participem se procul dubio delicti constituit. Providete ergo anime vestre, providete nepotibus vestris quos cupitis regnare | feliciter, providete provinciis; et priusquam creator noster manum suam ad feriendum excuciat, de correccione huius sceleris studiosissime cogitate. | Qititquid ad Dei nostri cultum, quitquid ad ecclesiarum reverenciam, quitquid ad hono- | rem cognoscitis pertinere sacerdotum et studiose statui et velitis in omnibus custodirf. Unde iterum vos pulsamus, ut congregari synodum iubeatis, et sicut dudum scripsimus corporalia in sacerdotibus vicia et simoniace hereseos pravitatem omnium episcoporum diffinicione 20 dampnari atque a regni vestri amputari finibus faciatis nec plus illic pecuniam obtinere quam precepta dominica permittatis. | Sicut ergo contra exteriores | hostes, ita quoque contra interiores animarum adversarios studete esse solliciti, ut per hoc Dei nostri ini- | micis fdeliter repugnetis et hic feliciter ipsius proteccione regnetis et ad eterna postmodum gaudia duce eius gracia veniatis.
p. 247: Moriamur ornnes in simplicitate nostra. | primo querere regninn Dei et iusticiam eius, | pugno non quasi in incertum aerem verberans, sed castigo corpus meum et in servitutem redigo. | nostre milicie non carnalia sunt, sed sunt arma iusticie diligendo amicos a dextris et inimicos a sinistris, | arma lucis, | indui christianos.
p. 248: bella ista carnalia figuram bellorum spiritualium gererent, nunquam ut opinor Judaicarum historiarum libri discipulis Christi qui venit pacem dare legendi in ecclesiis fuissent ab apostolis traditi. Quomodo enim bellorum proficeret eis ista descripcio,\ | quibus a Jesu dicitur: Pacem meam do vobis, pacem | relinquo vobis, et quibus ab apostolis iubetur: Non vosmet defendentes karissimi, sed magis iniuriam patimini et magis fraudem percipite; denique sciens Apostolus nobis iam bella non esse ultra carnaliter peragenda, sed | anime certamina contra spirituales adversarios confutandos ut magister milicie preceptum dat Christi militibus, dicens: Induite vos armaturam Dei ut possitis stare adversus astucias dyaboli, Eph. VI, 13. | Thauri mei et altilia occisa sunt, | Cum in | lege scriptum sit: Diliges amicum tuum et odio habebis inimicum tuum: accepta tunc licencia iustis pertinuit, ut Dei suosque adversarios quanta possent virtute conprimerent eosque iure gladii ferirent. Qiiod indubie in novo testamento compescitur, cum per semetipsam Veritasib Math. V, 44 predicat: Diligite inimicos vestros. Quid vero per thauros nisi patres veteris testamenti significantur? Nam dum ex permissione legis acceperant quatenus adversarios suos odii retribucione percuterent, ut ita dicam, quid aliud quam thauri erant qui inimicos | cornu virtutis corporee feriebant? Qiiid vero per altilia\ nisi patres novi testamenti figurantur qui dum graciam | interne pinguedinis recipiunt a terrenis desideriis innitentes quasi contemplacionis penna ad sublimia se sublevant?
```

---

## Chunk 17-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-17-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-17-e
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "248.19–252.32"
divisions: "cap. 17 (heading 'CAPITULUM DECIMUM SEPTIMUM.' at 233.0); part 5 of 7, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1233 words; 1231 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n255–n259 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 17, part 5: [TITLE]

## ¶1 · 248.19–249.29

> [p. 248] Unde beatus Gregorius exponens illud Math. XXII, 4: Thauri mei et altilia occisa sunt, sic loquitur: Cum in lege scriptum sit: Diliges amicum tuum et odio habebis inimicum tuum: accepta tunc licencia iustis pertinuit, ut Dei suosque adversarios quanta possent virtute conprimerent eosque iure gladii ferirent. Quod indubie in novo testamento compescitur, cum per semetipsam Veritas Math. V, 44 predicat: Diligite inimicos vestros. Quid vero per thauros nisi patres veteris testamenti significantur? Nam dum ex permissione legis acceperant quatenus adversarios suos odii retribucione percuterent, ut ita dicam, quid aliud quam thauri erant qui inimicos cornu virtutis corporee feriebant? Quid vero per altilia nisi patres novi testamenti figurantur qui dum graciam interne pinguedinis recipiunt a terrenis desideriis innitentes quasi contemplacionis penna ad sublimia se sublevant? Rex quidem regum facit nupcias legifero domino Jesu Christi, cui sunt cuncta presencia sed ad pascendum [p. 249] eius membra que sunt corpus Christi misticum, habet thauros veteris testamenti et altilia novi, quibus exemplo spirituali pasceret christianos vocatos ad nupcias. Ad hoc enim occisi sunt, sed in novo prope finem nupciarum de secundo ferculo laucius debent refici propter maturitatem senectutis altilibus. Consideret ergo sophista qui per istam vulpem parvulam deludit ecclesiam si cetera sint paria huic et Jude. Et videat quare per idem non sequitur quod cerimonialia et iudicialia veteris testamenti debent hodie observari. Consideret secundo quod patres veteris testamenti secundum legem singulariter eis datam in funiculo distribucionis conversantes habuerint infideles undique circumseptos, quos auctoritate Dei tamquam eius adversarios precepti sunt aggredi. In novo vero testamento cum preceptum est evangelium predicari cuilibet creature et omnes homines diligi remittenda est iniuria cuilibet instar Christi, cum per hoc medium omnes gentes debent converti. Consideret tercio: Si more patrum veteris testamenti non aggreditur nisi infideles, principaliter ad vindicandum Dei iniuriam domino preconsulto. Sic enim fecerunt patres antiqui, ut patet Exod. XVII, pugnando contra Amalech, Num. XXV; post occisionem fornicariorum precepit Dominus occidere Madianitas ponentes eis scandalum. Et I. Reg. III consuluit David. Et idem patet generaliter quandocunque plures patres veteris testamenti bellarunt legittime. Quando autem Domino inconsulto processerant, defecerunt, ut patet Josue XVII et Judic. IX et I. Reg. ultimo.

[ENGLISH]

## ¶2 · 249.30–250.9

> [p. 249] In novo vero testamento oportet consulere scripturam sacram que est dominus veteris testamenti, et ipsa precipiente ad vindicandum Dei iniuriam contra inimicos crucis Christi, oportet caritative procedere. Ex istis videtur sequi quod nedum est illicitum expugnare eciam infideles principaliter pro temporalibus, sed christiano non licet pro aliquo invadere christianum. Prima pars patet eo quod christiani debent pugnare cum infidelibus pro defensione fidei, ut convertant eos eciam coaccione previa ad christianismum, prius tamen [p. 250] rectificando se ipsos, ergo non principaliter pro temporalibus, ymmo, si bene prospicimus, non licet christiano principaliter pro temporalibus quitquam facere, ut mercenarius; debet primo honorem Dei et salutem anime sue intendere et consequenter mercedem temporalium ut sibi medium ad serviendum Deo meritorie pro statu presentis miserie. Et in isto debent omnes christiani informari, ut intencione et affeccione ostendant sine ficcione istam sentenciam in effectu.

[ENGLISH]

## ¶3 · 250.10–251.16

> [p. 250] Secunda pars conclusionis patet tripliciter, primo ex hoc quod nemo est vere christianus, nisi dum est in gracia, ut patet alibi, ymmo secundum Crisostomum in Imperfecto, Omelia XXII, solum predestinatus est christianus; licet, inquit, humilietur ecclesia propter temptacionem, perire non potest propter fidem Christi. Nec est contrarium quod quidam de ecclesia cadunt, illi enim nunquam christiani fuerunt. Sicut enim non omnes qui sunt ex Israel sunt Israelite, sic non omnes qui dicuntur Christi sunt christiani, christianorum enim opera sunt aspicienda non nomina. Cum ergo omnis licita invasio debet esse ad destruendum peccatum invasi, patet quod non licet scienter invadere christianum, quia tunc iniuriaretur iusto. Nec video quomodo licet irruere in condempnatum ad mortem, occidendo eum, scito quod sit vere christianus, nisi hoc fuerit divinitus preceptum. Unde carnifices ignorant si occidendi sui sint vere christiani, sicut et eorum occisio non est invasio. Secundo sic: Nemo debet iniuriari fratri suo quem debet care diligere, cum debet benefacere et diligere inimicum; non ergo est opus beneficiencie invadere immunem proximum. Et confirmacio est quod christianus tenetur supportare proximum paciendo iniurias illatas et ad maximum caritative corripere. Sed cum lex per se sufficiens nusquam precipit invadere, videtur quod hoc non condecet christianos. Debet enim omnis christianus plus diligere quemlibet christianum quoad spiritum quam vitam propriam carnalem, ut patet I. capitulo huius, et per consequens, posita adopcione [p. 251] vel necessitate, debet pocius perdere vitam propriam quam bonum moris in spiritu fratris sui, sed omnis homo debet infinitum plus diligere vitam propriam quam civiles divicias, ergo infinitum plus debet diligere bonum moris in spiritu cuiuscunque proximi quam civiles divicias. Quando ergo contencio circa civilitatem? Ille nunquam impenderet animam pro proximo, qui non vult sibi dare divicias pro quibus contenderent vel pugnarent vel aliter cedere iuri suo; et tamen Joh. capitulo XIII, 34 scribitur: Hoc est preceptum meum ut diligatis invicem sicut dilexi vos. Et illum modum diligendi exprimit, cum subiungit: maiorem hac dileccionem nemo habet ut animam suam ponat quis pro amicis suis. Nec aliter: diligit Deum ex toto corde, sicut precipitur Math. XIX, quia dileccio Dei consistit ex IV° capitulo IIIⁱⁱ libri, in observancia mandatorum.

[ENGLISH]

## ¶4 · 251.17–251.26

> [p. 251] Item, quandocunque sunt duo in adopcione eque libera posita et unum scienter preeligitur est infallibile quod postposito plus amatur. Sed in tali pugna pro temporalibus sunt multi binarii in adopcione positi; in quibus utrobique eligitur civilitas, ergo ista utrobique magis diligitur propter divicias. Possunt enim certantes vel acquirere meritum, paciendo iniurias propter Christum vel anxie et incerte acquirere civile dominium. Quomodo stant fides, spes et caritas in fatua eleccione secunda?

[ENGLISH]

## ¶5 · 251.27–251.39

> [p. 251] Item, sic pugnanti aliorum duorum datur adopcio vel infringere Dei mandatum sive consilium de non repugnando contra invadentem nec eciam defendendo vel secundo carere civilitate casualiter acquiribili per pugnam talem contra divinum consilium. Si ergo eligat primum dimisso secundo, quomodo non preponderat excitans eum ad ipsum eligendum postposito Deo suo, ymmo relicta via Domini secura et utili eligat civilitatem contagiosam et inutilem quam Dominus dissuadet, quomodo ergo non convincitur ex stulticia peccati quam aluit in consilio impiorum? Et cum amor respicit consiliantes sicut sua consilia, videtur quod preponit alliciens ad temporalia Deo suo.

[ENGLISH]

## ¶6 · 252.1–252.25

> [p. 252] Item tercio datur sibi adopcio vel scandalisare fratrem P. suum contra evangelium et utriusque utilitatem, vel plene compendium lucrifacere utrobique: qui autem preeligit primum, quomodo caritas Dei manet in illo? cum Veritas dicit Math. XVIII: Qui scandalisaverit unum de istis minimis, qui in me credunt, expedit ei ut suspendatur mola asinaria etc. Et Apostolus dicit quod si sciret fratrem suum scandalisari per esum carnium, non manducaret carnes in eternum, multo magis non dominaretur civiliter. Examinent ergo contendentes et conpugnantes suam conscienciam et videant si vere prosequuntur propter amorem prosequuti et non pocius propter amorem commodi personalis, quod si dixerint, temptent viam plus facilem paciendo vel remittendo iniurias et invenient quod ista via sit apcior ad lucrandum proximum et vincendum. Ergo si omnes certantes intra ecclesiam reciproce sic facerent, habentes omnia in communi, quis dubitat quin foret melius matri ecclesie quam est modo? Ideo ob reverenciam Dei et matris ecclesie nec non et commodum personale debent contenciones pro temporalibus iam cessare. Et patet ex primo quod cupiditas extinguens vel minuens caritatem est causa omnium istorum, sicut patet notanti racionem, quare in istis sunt decertaciones huiusmodi pocius quam in illis.

[ENGLISH]

## ¶7 · 252.26–252.32

> [p. 252] Secundo principaliter arguitur per illud Luc. III, 14 capitulo, expositum capitulo huius IVʲ, ubi videtur sanctum Baptistam approbare officium militare, quando dicit: Contenti estote stipendiis vestris. Et idem videtur Salvator docere in dando didragma in persona propria Math. XVII, in approbando censum dandum Cesari pro stipendio militari Math. XXII.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 248:
2. Cod.: ut deest.
32. Cod.: qui Dei graciam.
---
6. Joh. XIV, 27.
7. I. Cor. VI, 7.
19. Sti. Gregorii in Evangelia Lib. II, Hom. XXXVIII Op. tom. I, p. 1636.
21. Matth. V, 43, 44.

p. 249:
---

p. 250:
---
13. Opus Imperfectum in Matth. Opp. tom. VI, pag. 837. Cf. et Homiliam XIX, pag. 831/2.

p. 251:
12. Cod.: Maiorem hanc.
18. ineffabile in textu. Corr. in marg.
37. Cod.: abiit.
---
12. Joh. XV, 13. Lucae X, 27. Math. XXII, 37.
16. De Civili Dominio I, cap. IV.

p. 252:
3. Cod.: compedium.
19. Cod.: quam est mota.
35. Cod.: hoc post.
---
34. Decreti Secunda Pars, Causa XXIII, Quaest. I, cap. II.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 248: bella ista carnalia figuram bellorum spiritualium gererent, nunquam ut opinor Judaicarum historiarum libri discipulis Christi qui venit pacem dare legendi in ecclesiis fuissent ab apostolis traditi. Quomodo enim bellorum proficeret eis ista descripcio,\ | quibus a Jesu dicitur: Pacem meam do vobis, pacem | relinquo vobis, et quibus ab apostolis iubetur: Non vosmet defendentes karissimi, sed magis iniuriam patimini et magis fraudem percipite; denique sciens Apostolus nobis iam bella non esse ultra carnaliter peragenda, sed | anime certamina contra spirituales adversarios confutandos ut magister milicie preceptum dat Christi militibus, dicens: Induite vos armaturam Dei ut possitis stare adversus astucias dyaboli, Eph. VI, 13. | Thauri mei et altilia occisa sunt, | Cum in | lege scriptum sit: Diliges amicum tuum et odio habebis inimicum tuum: accepta tunc licencia iustis pertinuit, ut Dei suosque adversarios quanta possent virtute conprimerent eosque iure gladii ferirent. Qiiod indubie in novo testamento compescitur, cum per semetipsam Veritasib Math. V, 44 predicat: Diligite inimicos vestros. Quid vero per thauros nisi patres veteris testamenti significantur? Nam dum ex permissione legis acceperant quatenus adversarios suos odii retribucione percuterent, ut ita dicam, quid aliud quam thauri erant qui inimicos | cornu virtutis corporee feriebant? Qiiid vero per altilia\ nisi patres novi testamenti figurantur qui dum graciam | interne pinguedinis recipiunt a terrenis desideriis innitentes quasi contemplacionis penna ad sublimia se sublevant?
p. 249: Vulpes parvula, quo(modo) ex bellis legis fingitur bellandum. | Evangelium docet remittere iniuriam.
p. 250: solum predestinatus est christianus; licct, | humilietur ecclesia propter temptacionem, perire non potest propter fidem Christi. | Nec est contrarium quod quidam de ecclesia cadunt, illi enim nunquam christiani fuerunt. Sicut enim non omnes qui sunt ex Israel sunt Israelite, sic non omnes qui dicuntur Christi sunt christiani, christianorum enim opera sunt aspicienda non nomina.
p. 251: Hoc est preceptum meum ut diligath invicem sicut dilexi vos. | maiorem hac dileccionem nemo habet ut animam suam ponat quis pro amicis suis. | diligit Deum ex toto corde,
p. 252: Qiti scandalisaverit unum | de istis minimis, qui in me credunt, expedit ei ut suspendatur mola asinaria etc. | Contenti estote stipendiis vestris. | Paratus: Si christiana disciplina omnia bella culparet, hoc pocius | consilium salutis petentibus in evangelio diceretur ut abicerent arma quod se milicie omnino subtraherent.
```

---

## Chunk 17-f: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-17-f.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-17-f
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "252.33–254.37"
divisions: "cap. 17 (heading 'CAPITULUM DECIMUM SEPTIMUM.' at 233.0); part 6 of 7, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "564 words; 564 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n259–n261 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 17, part 6: [TITLE]

## ¶1 · 252.33–253.13

> [p. 252] Unde Augustinus in sermone de puero centurionis et ponitur in decretis XXIII questione I. Paratus: Si christiana disciplina omnia bella culparet, hoc pocius consilium salutis petentibus in evangelio diceretur ut abicerent arma quod se milicie omnino subtraherent. Ymmo videtur quod licet eciam Romano pontifici [p. 253] bellare, cum Cestrensis libro VI capitulo XXIX narrat quod Gregorius sextus, cum oblaciones beati Petri violenter asportarentur nec non et peregrini spoliarentur, huiusmodi raptores, ut desisterent, primo ammonuit, secundo contemptores excommunicavit et tercio manum armatam apposuit, qua malefactores aut fugabantur aut trucidabantur. Qui cum homicidio macularetur, dixit, ut vere pateat me rectum zelum pro domo Domini habuisse, cum mortuus fuero, corpus meum ante ecclesiam ianuis clausis statuite et si divinitus porte non fuerint patefacte, de corpore meo quod vultis facite. Cumque ita factum fuisset turbo repente adveniens portas ecclesie dirrupit et funus usque ad parietem intus impulit.

[ENGLISH]

## ¶2 · 253.14–254.7

> [p. 253] Quantum ad istud non dubium quin milicia et pugna debite circumstancionata sit laudanda. Ideo quotquot dicta sanctorum commendaverint pugnas vel bella increpant, subintelligendum est de pugnis circumstancionatis modo opposito, scilicet factis, non primo et principaliter pro defensione iusticie. Unde non quodlibet militis officium est bellare. Unum quidem eius officium est bona fortune Dei cultoribus per potenciam coactivam defendere ab iniustis eciam renitentibus, licet sint religiosi vel clerici, Christum colentibus ad mensuram restituendo, ut dictum est de regibus veteris testamenti quoad sacerdotes et Levitas et de militibus in novo testamento, quorum aliqui ut Titus et Vespasianus XLII anno post ascensionem Domini Judeos destruxerant restituendo eorum temporalia christianis. Et post dotacionem ecclesie a multis principibus Romani pontifices, Templarii et alii sub auctoritate ecclesie sunt correpti per subtraccionem temporalium, que est pena mitissima, quia secundum Augustinum in sermone de puero centurionis: Nichil est infelicius felicitate peccancium; opulencia quidem plurimos eciam religiosos nomine scandalisat, dicente propheta Ezech. XVI, 49: Hec fuit [p. 254] iniquitas Sodome sororis tue superbia, saturitas panis et habundancia, et ocium ipsius et filiarum eius, manum egeno et pauperi non porrigebant. Cum igitur possibile sit eciam religiosos nostros peccare conformiter istis quinque generibus peccatorum, patet quod lex Dei potest exigere quod domini temporales in defectu aliorum ponant in istis remedium.

[ENGLISH]

## ¶3 · 254.8–254.17

> [p. 254] Secundum officium militis est iniuste oppressos quoad bona nature per potenciam coactivam defendere, unde Act. XXIII, 14 legitur quod Judeis iurantibus se non comesturos panem nisi Paulum prius interficerent, peciit milites a pretore quorum presidio illesus servaretur ab iniuria Judeorum. Unde Augustinus epistola XXIII ad Bonifacium: Neque, inquit, Paulus vite sue transitorie sed ecclesie Dei consuluit, quando contra illos qui eum occidere conspiraverant consilium istorum, ut tribuno proderetur, effecit.

[ENGLISH]

## ¶4 · 254.18–254.37

> [p. 254] Tercium autem officium militis est pro bono virtutis defendendo debite debellare. Et sic omne militis vel cuiuscunque christiani est officium legem Christi defendere vel implere, cum aliter non potest Deum diligere ex capitulo huius IVⁱ. Ideo (ut Augustinus dicit de regibus) aliud tenetur miles facere in quantum christianus et aliud in quantum miles. In quantum christianus, tenetur Deum colere et proximum diligere, in quantum miles tenetur secundum coactivam potenciam corporaliter ad rectificandum ecclesiam militare, que rectificacio stat in bonis fortune, nature et gracie. Ideo cum omnis rebellis ecclesie sit tractabilis vel obstinatus, relicta correccione tractabilium peccatorum exhortacionibus sacerdotum obstinati sunt per brachium seculare active conversans rigide mancipandi. Quod si nolunt parere legibus tunc sunt legitime per pacis milites castigandi, et si fuerint legi obnoxii, tunc sive intra ecclesiam sive foris tunc sunt per milites belligeros revocandi. Ideo ubi sacerdotes ecclesie in obediencia rebellancium deficiunt, milites supplent vices.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 252:
3. Cod.: compedium.
19. Cod.: quam est mota.
35. Cod.: hoc post.
---
34. Decreti Secunda Pars, Causa XXIII, Quaest. I, cap. II.

p. 253:
6. Cod.: apposuit contra malefactores qui autem.
7. Cod.: homicidia.
15. Cod.: circumstantᵃ.
35. In marg.: 3.
---
1. Non capitulo XXIX, sed XXII; vide Polychron. tom. VII, pag. 150. See note 5. of this page.
7. Recte: Qui cum homicida acclamaretur.
33. Decreti Secunda Pars, Causa XXIII, Quaest. cap. II in fine.

p. 254:
8. In marg.: 2ᵐ.
18. In marg.: 3ᵐ.
25, 26. Cod.: in quantum tenetur miles.
27. Cod.: ad rectificendum ecclesiam militarem.
35. Cod.: sive forum.
---
14. Ep. CLXXXV, De correctione Donatistarum. Liber ad Bonifacium. Opp. tom. II, pag. 655.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 252: Qiti scandalisaverit unum | de istis minimis, qui in me credunt, expedit ei ut suspendatur mola asinaria etc. | Contenti estote stipendiis vestris. | Paratus: Si christiana disciplina omnia bella culparet, hoc pocius | consilium salutis petentibus in evangelio diceretur ut abicerent arma quod se milicie omnino subtraherent.
p. 253: cum oblaciones beati Petri violenter asportarentur nec non et peregrini spoliarentur, huiusmodi raptores, ut desisterent, primo ammonuit, | secundo contemptores excommunicavit et tercio manum armatam apposuit, qua malefactores aut fugabantur aut | Qiii cum homicidio macularetur, dixit, ut vere pateat me rectum ~elum pro domo Domini habuisse, cum mortuus fuero, corpus meum ante ecclesiam \oianuis clausis statuite et si divinitus porte non fuerint patefacte, de corpore meo quod vultis facite. Cumque ita factum fuisset turbo repente adveniens portas ecclesie dirrupit et funus usque ad parietem intus impu/it. | Nichil est infelicius felicitate peccancium; | Hec fuit
p. 254: iniquitas Sodome sororis tue superbia, saturitas panis et habundancia, et ocium ipsius et filiarum eius, manum egeno et pauperi non porrigebant. | Paulus vite sue transitorie sed ecclesie Dei consuluit } quando contra illos x | qui eum occidere conspiraverant consilium istorum, ut tribuno proderetur, effecit. | Miles in quantum christianus et in quantum miles aliud tenetur facere. | in quantum tenetur miles.
```

---

## Chunk 17-g: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-17-g.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-17-g
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "255.1–258.30"
divisions: "cap. 17 (heading 'CAPITULUM DECIMUM SEPTIMUM.' at 233.0); part 7 of 7, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1073 words; 1071 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n262–n265 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 17, part 7: [TITLE]

## ¶1 · 255.1–257.37

> [p. 255] Et patet necessitas et sufficiencia officii militaris; patet eciam quod oportet eos cognoscere legem Christi, pro qua tenentur principaliter militari. Et patet tercio quod oportet eos per legem Christi (ut est expositum capitulo) cogitative verbo et opere regulari. Licet ergo militantibus pugnare contra ferales qui nolunt exhortacionibus vel Christi legibus conparere, eciam contra infideles sectas, supposito quod sacerdotibus ecclesie revelatum sit quod eorum exhortacione neglecta sint per corporalem gladium castigandi. Non enim videtur quod iuribus humanis rebelles sint in casu tamquam membra ecclesie infectiva traccione, suspensione, decapitacione vel alia morte corporali plectendi quin per idem infideles forinseci, posito quod devastent ecclesiam vel occasione peccati revelatum sit ecclesie ipsos esse mortis supplicio puniendos. Sed causa huius est ociositas ac avaricia sacerdotum. Quoad illud tactum de bellis corporalibus sacerdotum Christi, Deum contestor, non video quomodo facta sunt licite, tum quia illud officium militibus specialiter est limitatum, quorum auxilium in necessitatis tempore est petendum, tum eciam, quia a Christo verbo et exemplo est illud prohibitum et documentum illud sacris canonibus confirmatum. Christus enim cum ab Herode quereretur ad interficiendum, non patrocinium sibi quesivit armorum, cum tamen occulto instinctu posset facillime in eum convertisse manus Judeorum, sed fugiens in Egiptum latuit ibi per septennium, ut patet Math. II, sic eciam cum a Judeis lapidari peteretur, abscondit se et exivit de templo Joh. VIII. Si tamen apostoli pecierunt ignem de celo descendere ad rebellem populum devorandum, immitis respondit: Nescitis cuius spiritus estis; filius hominis non venit animas perdere sed salvare Luc. IX, 55. Quid, queso, sonat illud nisi quod lex evangelica sit lex paciencie et amoris, lex vero vetus sit lex carnalis exemplacionis et rigoris. Ignis enim de celo descendit et devoravit duos quinquagenarios ad instanciam Helisei IV Reg. I capitulo 13. Hic summus propheta renuit hoc facere Samaritanis plus delinquentibus a Judeis alienis et semper capitalibus [p. 256] inimicis. Ideo docet suos discipulos non arma armis sed fugam persequentibus prudenter opponere: Si vos, inquit, persecuti fuerint in una civitate, fugite in aliam Math. V, 12, quia, ut Lucas testatur, in paciencia vestra possidebitis animas vestras. Sic eciam cum duceretur ad crucem, noluit commovere contra seniores turbam Judeorum, que nuper obviam ei processerat, et cum psalmis ac laudibus eum susceperunt Joh. XII, sed Petrum percucientem in capcione sua servum pontificis mandavit mittere gladium in vaginam suam Joh. XVIII, 11. Ab istis doctrinis instructi apostoli in primitiva ecclesia ibant gaudentes, quoniam digni habiti sunt pro nomine Jesu contumeliam pati Act. V, 41. Sic Andreas et ceteri apostoli potentes ex populi adiutorio mortem aufugere renuerunt. Si ergo Christus cum suis discipulis pro bono nature non pugnavit, nec auxilium secularis brachii postulavit, quanto magis pro bonis fortune que preter auctoritatem Christi sacerdotes Christi sibi civiliter suscipiunt non pugnarent? Si enim David qui vir sanguinum fuit, non fuit dignus edificare templum materiale Domino in veteri testamento, ut patet I. Paralip. XXII, 8, quanto magis vir sanguinum est ineptus tempore legis gracie ut sit spirituale templum eidem domino offerendo sacramentaliter quotidianas hostias pro peccatis. Si enim irregularitas ex solo consensu in homicidium incurritur, vide primo decretalium De Officio Delegati, quanto magis et consensu et opere perpetrato redditur sacerdos inhabilis post suscepcionem dignitatis et obligacionem ampliorem ad Christi regulam. Ideo dicit Apostolus I. Thim. III, 3: Oportet episcopum esse non percussorem. Quot autem sunt leges humane que idem sentenciant, patet iura ista studentibus. Nam in decretis distinccione L sic scribitur: Innocencius Rothomagensi episcopo: Si quis post remissionem peccatorum cingulum secularis milicie habuerit, ad clericatum admitti omnino non debet nec pugnare corporaliter. Sic scribitur ex auctoritate [p. 257] concilii Meldensis: Quicumque ex clero videntur esse, arma militaria non sumant, nec armati incedant, sed professionis sue vocabulum religiosis moribus et religioso habitu prebeant. Quodsi contempserint, tamquam sacrorum canonum contemptores et ecclesie auctoritatis prophanatores proprii gradus amissione multentur, quia non possunt Deo simul et seculo militare. Cui superaddit Gracianus: Sacerdotes, inquit, propria manu arma arripere non debent, sed alios ad arripiendum ad oppressorum defensionem atque inimicorum Dei inpugnacionem eis licet hortari. Et infra ex concilio Toletano sic scribitur: Hiis a quibus Domini sacramenta tractanda sunt, iudicium sanguinis agitare non licet. Et ideo eciam magnopere talibus excessibus prohibendum est, ne indiscrete presumpcionis motibus agitati aut quod morte plectendum est sentencia propria iudicare presumant aut truncaciones quibuslibet personis aut per se inferant aut inferendas precipiant. Unde recenciores decretales testantur quod assessor affabilis, testis, notarius sentenciam scribens vel proferens, ymmo scribens attestaciones vel leges in examinacione cause sanguinis fit irregularis, non quia illud est malum sed quia illud sicut coniugium est statui sacerdotis incongruum et specialiter quoad superiorem prelatum. Sunt enim alii officiarii non ad officium sacerdotis sed ad hoc specialiter deputati. Quantum ad cronicam allegatam supposita eius veritate est triplex responsio: primo quod iste papa non pugnavit in persona propria sed auctorisavit, habens ad hoc revelacionem ut tam rebelles ecclesie assistendo per potenciam corporalem deprimeret; nec debent talia taliter in consequenciam nisi assit completa paritas duci. Et tunc ille ecclesiasticus cui facta est revelacio potest ad pugnam secure procedere et specialiter contra infideles excommunicatos et induratos non aliunde corrigibiles. Et videtur istam responsionem roborari ex hoc quod videtur papam habuisse spiritum propheticum de illacione sui feretri intra ecclesiam.

[ENGLISH]

## ¶2 · 258.1–258.11

> [p. 258] Secunda responsio dicit quod iste papa habuit in principio magnum et iustum zelum ad profectum ecclesie et vindicandum Dei iniuriam et post presumpcionem temerariam aggressus est bellum in persona propria; de quo post penitendo valde doluit. Et signum tale remissionis peccati pro merito. Sic enim David primo peccator post valde penituit, ut patet Psalm. L. Sic Petrus, sic Magdalena commendantur ex penitencia et conversacione sancta et intencione meritoria et non ex peccato quod commiserant. Nec repugnat isti responsioni textus hystorie.

[ENGLISH]

## ¶3 · 258.12–258.30

> [p. 258] Tercia responsio dicit quod portentum fuit opus dyaboli, et sive papa prescitus fuerit sive predestinatus, translacio corporis sui intra ecclesiam facta est per malum angelum, cum populus meruit sic illudi. In cuius signum non dicitur quod delatum est intra ecclesiam per hostium ianuis clausis, sicut Christus introivit ad suos discipulos Joh. ultimo sed dicitur quod turbo portas dirupit. Et revera III Reg. XIX, 11, 12, dicitur quod nec in spiritu forti nec in commocione nec in igne Dominus, sed in sibilo aure tenuis, et ibidem Dominus. Generacio itaque prava adeo adultera merito decipitur per sensibilia in quibus peccat, ut credat illusiones tamquam miracula. Et talis sensibilium illusio usque ad Antichristi tempora invalescit, quando erit summus gradus illusionis signorum; ad cuius adventum est disposicio per ambicionem temporalium et specialiter in Romano pontifice qui debet maxime sequi Christum. Et sic non infirmatur sentencia evangelica per cronicam recitatam.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 256: *11.* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 255:
9. Cod.: fuit.
19. Cod.: illum.
38. Cod.: summe.
---

p. 256:
34. Cod.: Innorochomabili episcopo.
35. Cod.: cinculum.
37. nec deest. Addidi.
---
4. Lucae XXI, 19.
27. Rectius, De Officio legali. Decret. Greg. IX, Lib. I titul. XXX vel potius in Sexto Lib. I tit. XIV, cap. II.

p. 257:
11. Cod.: consilio; ib. Cod.: Coletano.
15. Cod.: agitari aut quid.
---
1. Decreti Prima Pars Dist. L, Cap. LXI.
1. Ibid. Sec. Pars, Causa XXIII, Quaest VIII, cap. VI.
11. Decr. Sec. Pars, Caus. XXIII, Quaestio VIII, Cap. XXX.
26. See p. 253.

p. 258:
3. post. Rectius: propter.
7. Cod.: et.
20. Cod.: spiritu sancto forti.
21. Cod.: auretenus.
35. Cod.: possent.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 255: Nescitis cuius spiritus estis; filius hominis non venit animas perdere sed salvare | Ignis enim de celo descendit et devoravit duos quinquagenarios | Contestatur aulor Deutn in causa bellorum sacerdotum. | A Chrixto non exemplalur bellum sacerdotum.
p. 256: Si vos, | persecuti fuerint in una civitate, fugite in aliam | in paciencia vestra possidebitis animas vestras. | mittere gladium in vaginam suam | ibant gaudentes, quoniam digni habiti sunt pro nomine Jesu contumeliam pati | Oportet episcopum esse non percussorem. | Si quis post remissionem peccatorum cingulum secularisZb milicie habuerit, ad clericatum admitti omnino non debet nec pugnare corporaliter.
p. 257: Quicumque ex clero videnlur esse y arma militaria non sumant, nec armati incedant, sed professionis sue vocabulum religiosis moribus et religioso | habitu prebeant. \ Quodsi contempserint, tamquam sacro- | rum canonum contemptores et ecclesie auctoritatis prophanatores proprii gradus amissione multentur y quia non possunt Deo simul et seculo militare. | propria manu arma arripere non debent, sed alios ad arripiendum ad oppressorum | defensionem atque inimicorum Dei inpugnacionem eis licet hortari. | Hiis a quibus Domini sacramenta tractanda sunt, iudicium sanguinis agitare non Iicet. Et ideo eciam magnopere talibus excessibus prohibendum est, ne indiscrete pre- | sumpcionis motibus agitati aut quod morte plectendum est sentencia propria iudicare presumant aut truncaciones quibuslibet personis aut per se inferant aut inferendas precipiant.
p. 258: nec in spiritu forti nec in commocione nec in igne | Dominus, sed in s.bilo aure tenuis, et ibidem Dominus.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **17-d** (pp. 244–248): none
- **17-e** (pp. 248–252): p. 249 *antiqui,*; p. 252 *certantes*
- **17-f** (pp. 252–254): p. 252 *certantes*
- **17-g** (pp. 255–258): p. 255 *sacerdotibus*
