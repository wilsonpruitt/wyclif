# Translation brief: civ-dom-2 16-f–17-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-16-f.md chunks/civ-dom-2/wyc-civ-dom-2-17-a.md chunks/civ-dom-2/wyc-civ-dom-2-17-b.md chunks/civ-dom-2/wyc-civ-dom-2-17-c.md` once and fix what it reports.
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

## Glossary (the 1719 rows these chunks use; the full file is GLOSSARY.md)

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
| sponsa / sponsus | bride / bridegroom | |
| corpus Christi misticum | the mystical body of Christ | |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. |
| suffragari | to aid by intercession | The verb of *suffragia*. Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| universitas fidelium | the whole body of the faithful | |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| exempcio | exemption | |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| hostia; hostia consecrata | host; consecrated host | |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| cultores accidencium / signorum | worshippers of accidents / of signs | Wyclif's name for the defenders of the accident without a subject. |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| ydolatrare | idolatrize | Beside *ydolatria*. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. |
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
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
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
| conducentes | those who hire them | Ruled 2026-09-28. |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). |
| religiosi | the religious | Members of the orders. |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). |
| contribules | countrymen | Lev. 25:17 (DR). |
| franchisia | franchise | |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| vendicacio | claim | |
| conquestus | conquest | |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. |
| scandalizari | be scandalized | The passive; the active row stands. |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| benivolencia / malivolencia | benevolence / ill-will | |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| adiacencia (civilis) | attachment; *adiacens sibi civiliter* attached to him civilly | Goods lying beside a man by civil title, outside him. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| abdicare / abdicabilis / abdicacio | abdicate / abdicable / abdication | the mark of civil lordship against natural; keep apart from alienare and extraneare (ruled "estrange"). |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| lex caritatis | the law of charity | recurring; no row yet. |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| signanter | pointedly | as earlier chunks; no row. |
| dux (exercitus) | general | the pope as general of the church militant. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| credulitas | credence | With *credere*, believe (*Dial.* 23.17–24.4). Ruled 2026-09-28. |
| assumptum | the assumption | The premiss taken for the argument. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| fallacia | fallacy | Ruled 2026-09-28. |
| sophisticari | to play the sophist | |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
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
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| aggregative | aggregatively | The church taken as an aggregate of its members. |
| color (*non est color*) | colour (a plausible ground) | The period sense, as in "colour of title"; never "pretext". A **C** note at the first occurrence in each chunk. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| suffragium sensus | aid of sense | As *suffragium* "aid"; not the church's *suffragia*. |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. |
| colorare | give colour to | The verb beside *color*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| impetrare | obtain (by request) | Ruled 2026-10-02. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| compossibilis | compossible | |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| verificari (de) | be true (of) | The logicians' sense; not "verified" (modern "checked"). |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| sophistice | sophistically | |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| minoracio | lowering | |
| humiliacio | humbling | |
| regnacio | reigning | |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| intransitive | intransitively | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| carneus / carnalis | fleshy / carnal | |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| passionatus | subject to passion | |
| capitales doctores | the chief doctors | |
| intricaciones sophistice | sophistical entanglements | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| accidentatus | subject to accidents | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| passibilis | passible | |
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| res racionis | thing of reason | |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| reputacio | estimation | |
| accidens | accident | The category; *accidit* "befalls". |
| habitacio | habitation | |
| conversio (of a proposition) | conversion | |
| humanitacio | humanation | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| personari | be made a person | |
| colorate | with colour enough | With a plausible ground (cf. *color*). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| filiacio | sonship | |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| suppositalis | of a supposit | |
| beatificabilitas | beatifiability | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| mocio / motus (paired) | motion (*mocio*) / movement (*motus*) | Only where Wyclif pairs them; otherwise "motion". |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| accidens sine subiecto | accident without a subject | |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| informacio; informare | informing; inform | Of a form in its subject; not "information". |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| bonificacio | bettering | Of the bread made better, not destroyed. |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| predicatum infinitum / finitum | infinite / finite predicate | |
| infinicies | infinitely many times | |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". |
| quando (the category) | the when | Beside *ubi* "where". |
| quandalitas | whenness | The abstract of *quando*. |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| cautela | wile (CONTEXTUAL: "safeguard" where it is a defence against evil, *Blasph.* 173.6 *triplex cautela contra istud demonium*) | Not "caution"; *cautela diaboli*, the devil's wile.; CONTEXTUAL added 2026-12-25 (coordinator). |
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| conducere / conductus | hire / one hired | the hired keeper against the civil lord deputed by God. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| portancitas | burden-bearing | non-classical; the ass and camel figure. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. |
| animacio | animation | the giving of animal life in generation. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| policia iudicialis / regalis | the judicial polity / the regal polity | the two polities of chs. 26–28, rule by judges against rule by kings; adjective kept literal so the pair reads as one. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| expectancia | expectancy | the papal grant of a title to a benefice before it falls vacant; C note at first use. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| ex traduce | by descent | transmission from parent to child. |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| accomodarius | loanee | beside prestarius (borrower) and balivus (bailiff); the one lent to for use (acomodare). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| malediccio / maledicere | curse / to curse | Wyclif's second sense of excommunication (precans malediccionem); Ps. 108:28 Douay curse. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. |
| prefeccio | appointment (to office) | kept apart from prepositura and provisio. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| domestici | those of the household | taken as the parish clergy among their own people, against the friars; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| ydolatra | idolater | agent noun beside the ruled ydolatria / ydolatrare; no row. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| theologus | theologian | recurs as the denominated title; no row. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| deponens (noun, 410.31); deponentes | the deposing; deponents | witnesses' statement in a judgement. |
| putative (papa) | putatively | beside nominetenus, pope in name only. |
| occidui (nos) | we westerners | the Latin church against the Greeks. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| testium deposicio | the deposition of witnesses | ch. 4's first claimed ground of lordship. |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| hortacio (prudens) | exhortation | registrum's name for the chapter's prudens fraterna correccio. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| prestare (Rom. 13:6, argued) | lend, Latin kept | as the 1 Tim. 6:17 ruling: Douay pay inside the quoted verse, lend where Wyclif argues from the word. |
| prefectura | command (the office of one set over others) | no row; paired with natura as a ground of love. |
| fabrica (Dei) | handiwork | God's made world; no row. |
| potestas informis | unformed power | after fides informis; power without lordship. |
| bone fidei possessor | possessor in good faith | the lawyers' term; kept apart from possessio as such. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| vir duplex | a double man | the prelate with order and without virtue; kept literal for the play on dupliciter. |
| parvipensio | slighting | making little of (the dignity of the order). |
| prefectus (of an assembly) | the one in charge | he who assigns seats; kept apart from the ruled prefectura command. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| cultores (legis divine) | cultivators | those who tend the law; the cultor row (worshipper) belongs to the sacrament. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. |
| conquestor | conqueror | beside the ruled conquestus. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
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
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| taciturnitas | silence | silence as a species of consent, the canonists' maxim. |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| residencia procuratoria | residence by proctor | under the procurator row. |
| ordo (of a sentence) | order | the judicial order of the canon's triad; not the clerical order. |
| cauterium / cauterisare | cautery / cauterize | excommunication as the last medicine. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| facultas (theologica, philosophica) | faculty (of theology, of philosophy) | the university faculty; the third law's term. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. |
| tenere in capite | hold in chief | tenure in chief; the king as the pope's tenant. |
| ymolaticius | sacrificial | of beasts fit for sacrifice. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| circumpalpitare | flutter about | of seduced seculars. |
| facula | kindling (little torch) | the fuel temporal goods give the flame of greed. |
| carnifex | butcher | the warrior who kills without authority. |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. |
| prelium | battle | kept apart from bellum. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| veridicus | truth-teller | Wyclif's side in the closing summary. |
| sinistra bona | the left-hand goods | riches (Prov. 3:16). |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| libertas merendi | liberty of meriting | what the vow of obedience takes away. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| vaticinium | prophecy | Hildegard's prophecy, set beside fables. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| parcitas | sparingness | parce vescatur, parcitas limitata. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| ydolatra (adjective, avaricia ydolatra) | idolatrous | the noun row (idolater) does not fit the adjective. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| oracio dominica | the Lord's prayer | fixed phrase. |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| fallacia figure diccionis / fallacia accidentis | the fallacy of figure of speech / the fallacy of accident | Aristotle's two fallacies; under the fallacia row. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| accomodacio (earum) | lending | beside acomodare (loan, lend for use). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| verificacio | being true | the noun beside verificari be true (of). |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| duodena | dozen | the twelve witnesses. |
| percuntacio | question | Arnulf's five questions. |
| suffragium (spirituale) | spiritual suffrage | the church's suffragia, not the aid of the suffragium row. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| construccio intransitiva | intransitive construction | beside the intransitive row and predicacio ydemptica. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| onus ecclesie | burden of the church | the added rites and offices; beside the onustas row. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. |
| paritas | parity | sufficient parity between Paul's collections and alms to the orders. |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. |
| obediencia ficta | feigned obedience | the obediences vowed in the orders. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. |
| ordo (a religious order, or the order of the church) | order | the existing ordo rows are the order of a sentence, ordo generalis / privatus, per accidens, cesareus; the plain religious sense recurs through Book III and has no row. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| accomodatarius | borrower | beside the ruled acomodare (lend for use). |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| correccio ab extrinseco | correction from outside | kept apart from correpcio (reproof) under the corripere row. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| oculus simplex / oculo simplici | a single eye / with a single eye | Matt. 6:22 Douay; the condition of a lawful taking-away. |
| oculus proprietarius | the proprietary eye | set against the single eye; by the proprietarius row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| status innocencie | the state of innocence | recurring; untagged. |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| ducatus | generalship | beside dux (exercitus) general. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| debellare | war down | Gregory's word; kept apart from bellare wage war. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| elongari / elongacio | be removed / removal | distance from the state of innocence and from the heavenly life. |
| volicio (Dei) | volition | kept apart from voluntas will. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| parcitas (usibilium, alimentorum) | scantiness | the measure of evangelical poverty. |
| reclinatorium (capitis) | resting-place | the gloss on Matt. 8:20. |
| conducticius (domus) | hired | beside presbiteri conducticii hired presbyters. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. |
| reliccio (omnium) | leaving | the apostles' leaving of all things, kept apart from dimissio and renunciacio. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| testificacio (gracie) | testimony | the three signs of grace. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| conduccio | hire | beside prestacio lending (prestare row). |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| renunciacio evangelica | evangelical renunciation | beside abdicacio; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| fallacia consequentis | the fallacy of the consequent | beside fallacia accidentis (its row). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| instinctus | instinct | special promptings of those who hold primacy. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| coronati | the crowned | the tonsured, who wear the clerical crown. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| conductorius | hirer | the tenant who hires a house, owner of its use without civil lordship; beside the conducere / conducticius rows; no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| locare / conducere (pair) | let / hire | the letting and hiring pair; conducere has its row. |
| conquirere | acquire | kept apart from conquestus (conquest); no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| subministratorie | as under-ministers | beside the ministratorie / administratorie rows; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| fatuari | play the fool | cum enim non fatuaremur istis arguciis; no row. |
| abdicacio civilitatis | abdication of civil standing | by the abdicacio and civilitas rows, beside renuncciacio civilitatis; untagged as a phrase. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| elongacio (equivoca) | removal | tagged under elongari / elongacio; the Trinity removed from the created totality. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| prestatarius | borrower (under the prestarius row) | tanquam Dei prestatarius; a longer form of prestarius; tagged prestarius. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| caristia | dearth | against fertilitas and copia. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| philosophi morales | the moral philosophers | here the civil jurists. |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. |
| facultates (ecclesie) | resources | the church's means; the facultas rows are the university faculty. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| prestacio; prestitor; prestitum | lending; lender; the thing lent | the family of the prestare row. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| calumpnia | false charge | the gloss's feigned contradiction. |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| locacio | letting | the noun of the locare row. |
| deponere | deposit | the third of promittere, fide iubere, deponere; not depose (the deponens row). |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| deponere | CONTEXTUAL depose / deposit | the row has deposit; Wyclif's three senses (degrade or testify; lay up treasure or give gage; the logicians' depositio) need depose beside deposit, C note. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| suffragium (venale) | vote | Augustine's polity; not the suffrage or aid rows. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. |
| futuricio | being future | the pair of the pretericio row (being past). |
| prefeccio (God's setting man over things; the pair of utilitatis accepcio) | setting-over | neither the appointment nor the headship row fits; it answers to prefecerit at 340.42. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| negociator evangelicus | evangelical dealer | under negociatores; the cleric's trade. |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. |
| carcer profundus | a deep prison | FitzRalph's image; beside incarceracio. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| bonificare | make good | circumstances make an act good accidentally. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. |
| datum (divinum) | gift | God's gift against the potentate's approval. |
| moles | bulk | lordship not great by bulk nor intensively. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| tradicio sathane | delivering to Satan | 1 Cor. 5:5; kept apart from the tradicio rows (appointment, handing-on, traditions). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| civilis gentilitas | civil paganism | the gentilitas row applied; C note: the civil order the gentiles introduced. |
| ydola mortuorum | images of the dead | tomb effigies; ydolum otherwise idol. |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| duplices legiste | double legists | after vir duplex a double man. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| suffragatores | supporters | Augustine; not the suffragium rows. |
| inpossessionatus | possessioned (in- intensive, put in possession) | the second fox is the endowed clergy; not privative, cf. the inpropriare row. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| gens sine capite / magna comitiva | a nation without a head / the great company | the routier bands; comitiva has its row. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| persona parcialis | partial person | a member of the aggregate convent, against the convent taken categorematically. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| scolasticus | the schoolman | untagged; recurs as a type. |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| induicio / hospitacio | clothing / lodging | the corporal works of covering. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| famulus / famula | household servant / serving-woman | Bede; kept apart from servus (servant) and ancilla (maidservant). |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| abieccio (temporalium) | casting away | the abieccio row (abjection of persons) would misread it. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| corona (clericalis) | crown | the tonsure; one word through the sign passage. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| inpenitencia finalis | final impenitence | the first and fifth opinions turn on it. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| gratificare (ad denarium) | favour (make pleasing) | the householder does not favour the idlers with the penny; C note. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| vicium | vice | the habit, set apart from peccatum the act. |
| subiectari | have its subject (in) | the verb of subiectum. |
| ex traduce / traducere | by transmission / transmit | the passing of justice or sin from the parent. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| concupiscibilis | the concupiscible [power] | faculty psychology. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| liber carcer | free prison | the fallen state, in which the will stays free. |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| mitigacio pene (perpetua) | (perpetual) mitigation of penalty | recurring in the redemption passage. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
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
| executores (testamenti) | executors | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| purgatorium | purgatory | no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| suffragator | intercessor | the one who aids by intercession (verb row suffragari); the suffragatores row (supporters) is Augustine's political sense. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| abdicator | renouncer | agent noun of abdicare; abdicator is not natural English. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| calumpnia (Luke 3:14) | calumny in the comment beside Douay calumniate | the row's false charge would break the tie with the verse; G note. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| suspensive | by hanging | or by suspension; C note. |
| dominium capitale fructiferum | a fruitful chief lordship | the king's reserved title that still yields. |
| concutere (clergy) | do grave violence to | Douay's word at Luke 3:14 turned against kings. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| messis aliena | another's harvest | proverbial, meddling in another's right. |
| arbitrium (suum) | decision | not liberum arbitrium free choice. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| libertus | freedman | Roman law, then of every creature before God. |
| in dominico | in demesne | held in one's own hands. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| purgative / invasive | by way of purging / by way of attack | the two defences against a charge of heresy. |
| fornicaria | fornicatress | a cleric's concubine, in the decretal. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| falsitas ex parte rei | falsity on the side of the thing | against the disposition in the man. |
| signa (equivoca) | terms | neither signum sign nor signa stages. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| prima veritas | the first truth | of Christ. |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| accomodatorie (auctoritas communicata) | by way of loan | Christ's authority lent to his member; beside accomodacio, lending. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| avaricia proditoria | traitorous avarice | with the proditor row. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| castigamen | chastisement | with castigacio. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| clerici duplices | double clerics | beside duplices legiste. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| purgacio (in capitulo, sinodo) | purgation | canonical purgation. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| regnicole (sui) | inhabitants of his kingdom | the regnicole row, singular kingdom. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| inclinari (archa, Salvator) | be inclined, incline oneself | one verb for ark and Saviour. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| legalis (conclusio) | legal | grounded in the canons. |
| absit hec, nisi | far be these things, unless | C note. |
| fabrica (ecclesie) | fabric | the building fund, fourth portion; not handiwork. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| imitatorie (sanctus) | by imitation | holiness of rational creatures. |
| signative (sanctus) | by way of sign | with subjectively and by way of effect; the row's significatively is of predication. |
| alienata (hec temporalia, before Silvester) | alienated | kept apart from, not taken from; C note. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| incestus spiritualis | spiritual incest | sin with one bound by spiritual kinship or vow. |
| patricius | patrician | the Roman title of Crescentius. |
| patule tenere | hold openly | of the gloss. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| instans (particularis ecclesia) | in need | obscure. |
| gradus (heretici) | degrees | stages in heresy. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| ius commissivum | a right that is committed | by God's commission. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| conventualis (ecclesia) | conventual church | of a religious house. |
| species specialissime | the most special species | logicians' term, of faults. |
| privacio activa / passiva | active / passive privation | God's depriving and the sinner's being deprived. |
| resistere contrario | resist one's contrary | natural power, the ground of the lords' power. |
| ethica (hectica) | hectic fever | the wasting fever, figure of avarice; G note. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| declinare (forum; a rectitudine) | turn aside from | one word for the play. |
| duplex facies (hominis interioris) | double face | Avicenna's figure. |
| bona media | middle goods | goods of nature, between the greatest and the least goods. |
| institucio primaria / cesarea | first / caesarean institution | by the institucio Cesaris row. |
| interpellacio, interpellatus (for interpol-) | interruption, interrupted | spelling of the interpolatus row, of breaks in an act. |
| obligacior | more bound | comparative of obligatus. |
| sabbatismus | sabbath-rest | Douay a day of rest, given in the note. |
| mediocres | men of the middling sort | against eroyci; beside mediocritas the mean. |
| excidere | fall away | of virtue; at 156.38 emended to excedere, exceed. |
| effectualis retribucio | effectual requital | good returned to enemies in deed. |
| exemplans conformitas | exemplary conformity | of deed to word. |
| duplicitas (vestium) | doubleness | the two coats and the double life; the duplicitas doctrine row extended. |
| composiciones ordinum | compositions of orders | the putting together of orders. |
| iusticie complecio | the fulfilment of justice | kept apart from iusticie complementum, the full measure of justice. |
| persequens, persecutus (at law) | the one who pursues, the one pursued | with the persecucio (lawsuit) row. |
| pars activa / pars adversa | the acting party / the adverse party | the two sides of a suit. |
| affeccio proprietarii | the affection of a proprietor | beside affeccio proprietaria. |
| iudicium seculare / spirituale / mixtim | secular / spiritual / mixed judgement | division of practical judgement. |
| virtualis (theriac) | powerful | our emendation of ritualis; the virtualiter row does not fit a remedy. |
| retribucio accidentalis | accidental requital | beside premium accidentale, accidental reward. |
| contemptibilis (1 Cor. 6:4) | contemptible; most despised inside the verse | the comment turns on the bare word. |
| intrinseci / extrinseci | insiders / outsiders | members of the church and those without. |
| condescendere, condescensio | condescend, condescension | Gregory; without the modern scorn. |
| iudex evangelicus | evangelical judge | one who judges by Christ's counsel; beside pauper evangelicus. |
| status divinus | the divine state | the apostolic state of the church, against dotacio. |
| renunciacio bonorum (triplex) | threefold renunciation | frame of the paragraph; under the renuncciacio row. |
| primus / secundus / summus gradus renunciandi | first, second, highest degree of renouncing | not the gradus of office. |
| alternare (in ministerio) | alternate | Paul's turning from work to work. |
| iudicium consilii / secundum iudicium | the judgement of counsel / the second judgement | counsel and commandment as two sentences of one judge. |
| lex intrinseca | a law of their own within | with intrinseci insiders. |
| lex particularis | particular law | against leges communes, common laws. |
| accomodotarius | borrower | spelling of accomodatarius, tagged there. |
| dominancia civilis | a civil lording | beside dominium and dominacio; tag not given. |
| racio communitatis / proprietatis | the account of community / of ownership | the ground on which the soul is called one's own. |
| bonum generis | the good of birth | lineage; not bonum de genere. |
| martirium quantum ad extrinseca / intrinseca | as to outward / inward things | the frame of the passage. |
| extensivum / intensissimum | extensive / most intense | of suffering. |
| persona gravior | a weightier person | of dignity; with gravedo gravity and heaviness. |
| gratitudo (Dei redimentis) | kindness | God's towards his enemy; the gratitudo row. |
| numerus circularis | circular number | five, whose powers end in five. |
| inferior / superior pars racionis | the lower / higher part of reason | scholastic pair. |
| revelacio (specialis, spiritualis) | revelation | no row; what alone lets a judge know another's state. |
| arbiter | arbiter | no row; Ambrose's word beside iudex. |
| scandalum | scandal | noun beside the scandalizare rows. |
| prophecia | prophecy | no row. |
| circumstancie meriti / peccati | circumstances of merit / of sin | the seven of the schoolroom verse. |
| convivare / conviva dapifer | feast / a host who provides the table | conviva here the giver, not the guest. |
| extraneacio (ministerii ciborum) | strangeness | the row estrangement does not fit. |
| superexistencia Dei | the super-existence of God | no row. |
| iusticia moralis (print mortalis) | moral justice | our emendation; beside the row iuste moraliter. |
| complementum (of a reply) | supplement | the row iusticie complementum does not fit. |
| iuratur de calumpnia | an oath is taken concerning calumny | the oath of calumny; neither challenge nor false charge. |
| arbitrium superioris | the decision of a superior | by the row arbitrium (suum); recurs at 223.5. |
| allegata et probata | what is alleged and proved | standing formula, recurs in 16-e and probably 16-f. |
| sentencia (dominii, ad penam) | sentence | judicial sense, C note. |
| sentencia vel sciencia (Dei dono) | judgement or knowledge | the power of judging; C note. |
| prefeccio (prepositi per prelatum) | setting of a superior over others | appointment by a prelate; rows give appointment, headship, setting-over. |
| conscius sibi | conscious [of wrong] in himself | in 16-d conscius de is aware of. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| appendiculum | arm (of a balance) | the steelyard figure, short arm and long arm. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| ineptare | make unfit | of the clergy made unfit by endowment. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| solempnisare | solemnize | the disciples of Antichrist make a solemn thing of the blasphemers' teaching. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. |
| fornicacio spiritualis | spiritual fornication | the love of temporal goods brought in above Christ. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| expugnatores (crucis expugnatorum elevacio) | assailants (the raising of the cross of assailants, a crusade) | the crusade against the censured. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| circumstancie aggravantes | aggravating circumstances | the editor's note keys on the phrase. |
| perplexus | perplexed | the moralists' perplexity, caught where either course is a sin; C note. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| facultas (si detur ydoneitas et facultas) | opportunity | not the faculty row; a CONTEXTUAL flag on facultas may be wanted. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| rector | rector | the beneficed curate, set against the simple priest; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| debellacio | warring down | the wars abroad urged by the clergy; debellare has a row, the noun none. |
| conciliarius | counsellor | friars as counsellors of the lords; no row. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| decapicio / decolacio | beheading | of the archbishop and of a deposed rector; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| proselitus | proselyte | Douay Matt. 23:15; no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. |
| subdefalcare | dock underhand | the friars' hidden draining of the kingdom; the defalcare row (dock) with sub-, untagged. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| profunditas | depth | the third dimension of the bread, a body by Aristotle's quantity; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| proceres | great men | kept apart from the magnates row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| falsi fratres | false brethren | beside pseudofratres (false friars) in one list; 2 Cor. 11:26, Douay; G note. |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| illator | bringer-in | one who brings something in upon others; echoes introducti. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| callide / subdole, subdolus | cunningly / craftily, crafty | kept apart. |
| cauteriata consciencia | seared conscience | Douay at 1 Tim. 4:2; arsa burnt is kept apart as its gloss. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| frontose | brazenly | with sine verecundia without shame. |
| calliditas | cunning device | noun beside callide cunningly. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. |
| appetere | crave | kept apart from affectare desire. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| cultor (of a sect) | devotee | neither worshipper nor cultivator fits. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| scolaris | scholar | apart from scolasticus the schoolman. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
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
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| integer (satisfaccio, sacramentum) | entire | against parcialis partial. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| informis (argucia) | formless | an argument without valid form; the rows' unformed is of faith and power. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| asinare | ride an ass | no row; T note. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| occiduus | western | the church and pope of the West; beside the occidui row (we westerners). |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| clerus intrinsecus / extrinsecus | the clergy within / without | home clergy and that of the curia; the caput intrinsecum row is another sense. |
| magnificencia (inanis) | magnificence | no row. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| domesticus (adjective, of Christ) | familiar | at home with his own; the domestici row (those of the household) does not fit; C note. |
| domesticitas | familiarity | noun of the same; shares its English with familiaritas. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| patulus (anticristus, condicio) | open | extends the error patulus row. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| pars numeralis | numerical part | an aliquot part in ch. 3, any countable part in ch. 4; C note. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus misticum | mystical body | of any multitude of spirits; the row has only corpus Christi misticum. |
| corpus iuris | the body of law | the legists' phrase as a parallel; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| frontosus | brazen | adjective of the frontose row. |
| motus (ewangelii) | movement | the impulse to preach, beside sensus; C note. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| temptabilis | who can be tempted | of the pope. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| futura contingencia | future contingents | the schools' term, here touching the pope himself; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| philomanticus | philomantic | adjective of the philomancia row. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| odium philomanticum | philomantic hatred | no row. |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| cultores (of the soil) | tillers | neither worshipper, devotee nor cultivator. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omissio (Christi) | omission | a way of teaching, not the sin. |
| omnisciencia | omniscience | no row. |
| secunda pax, tercia pax | second peace, third peace | of man with himself, with God (Civ. dom. I, 436–437). |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| suffragari (apostolus sanctis) | aid | not intercession; doubtful, C note. |
| putativus (pater) | putative | beside the putative row; the play with reputari. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| compassibilis | compatible | of the two religions that can stand together; set against contrarie and repugnat. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| patulus anticristus | an open antichrist | lower case, a common noun as the plural row. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| comparere, comparicio | appear, appearance | answering a summons in person. |
| insania | insanity | kept apart from vesania madness (548.8). |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| fabrica (hominum) | handiwork | as the fabrica (Dei) row, here of idols. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| domesticari | be tamed | beside domestici, of the household (370.28); no row. |
| gratitudo (religionis Cristi) | gratitude | the row has kindness received; here the pair of ingratitudo; G note. |
| sathan / sathanas | Satan | the adversary, set apart from dyabolus; no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. |
| securare | assure | verb beside securus secure; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| ecclesia malignancium | the church of the malignant | already the rendering in nine places of the corpus, against Douay's assembly at Ps. 25:5; no row found. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| elongancius | at a further remove | adverb beside elongari / elongacio. |
| scelus; sceleratissimus | villainy; most wicked | kept apart from crimen crime and facinus misdeed. |
| exteri | outsiders | those outside the order who defend it; T note. |
| obediencia resistiva | resistive obedience | obeying God by withstanding a superior; the card's rendering, no row; tagged on "obedience" only. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| parvipendere | slight | verb of the parvipensio row. |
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
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| sub non gradu | below any degree | literally under no degree; C note. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| appendicia | appendages | what hangs on the sects; not appendiculum arm. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| virtutes theologicas | the theological virtues | faith, hope and charity; no row. |
| anticristivus | antichristian | adjective of the anticristus row. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| perquirere (sibi) | acquire | of stipends and of the world; not the perquirere purchase row (land). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| subducere (tradiciones) | withhold | except from a submission; no row. |
| superaltare | portable altar | no row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| nostrates | our countrymen | no row. |
| principium calumpniatum | the principle that was challenged | by the calumpnia (challenge) row. |
| purgacio, expurgare | purging, purge | of a sect; no row. |
| expugnacio (infidelium) | overcoming | not the expugnatores assailants row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| gentiles consuetudines | pagan customs | by the gentilitas row; Dialogus 26 has heathenism for gentilitas. |
| gubernaculum (regni) | government | as Eccl. 12-d, 15-d; Blasph. 17-a has governance. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| irritare (votum) | annul | law of vows, Num. 30; no row. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| clemencia (trinitatis, sancti spiritus) | clemency | kept apart from misericordia mercy and pietas piety. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| carneus (voluptates carneas) | fleshly | the row has fleshy, of flesh as matter; of pleasures fleshy misleads; untagged. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| miticia | mildness | the dove's quality; mitissimi 219.15 the mildest of men, kept in one family. |
| facula (a dyabolo preparata) | little torch | the counterfeit of the fiery tongues; the row gives kindling (little torch). |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| philomancia | philomancy | love-magic (*De contrarietate duorum dominorum* ch. 2, *Pol. Works* II, 700); beside nigromancia necromancy. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| virtutes morales | the moral virtues | the cardinal virtues. |
| artes confederate; gilde | confederate crafts; gilds | lay associations; no row. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| subintrare | enter in | of statutes and of the sects; one word for the echo. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| facere fidem | produce faith | carry conviction; C note. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| decalogus | decalogue | the tract's subject; no row. |
| iuratores | swearers | those who take God's name superfluously; no row. |
| servitus ydolorum (Eph. 5:5) | servitude of idols | its row kept outside a quotation; Douay "a serving of idols" in the note. |
| moraliter | morally | no row but the pair iuste moraliter; untagged. |
| occisor | killer | agent noun of the ruled occisio (killing); interemptor is slayer. |
| mitigare (love, intellect) | slacken | the mitigacio pene row (mitigation) does not fit a love that grows less; untagged. |
| gratis (offendere) | wantonly | without cause; C note. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| suscitator (bellorum) | stirrer up | no row. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| expectacio (beatitudinis) | awaiting | no row. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| altrinsecus | on both sides | both the old order and the new are lost; C note. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| integrare; integritas (ecclesie) | make whole; wholeness | the three-part church. |
| perplexus | perplexed | The moral-theology sense: bound to sin whichever way one turns. Ruled 2026-09-28. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| conversacio | manner of life | "conversation". |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| signa (of an argument) | stages | |
| calumpnia (ponere / capere) | challenge (to lay a challenge against / to be open to challenge) | The disputant's formal objection to a premiss. |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| presbiteri conducticii | hired presbyters | |
| amerciare; multacio | amerce; fine | Legal terms. |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| habitus fidei | habit of faith | |
| pars quantitativa | quantitative part | |
| falsarius | falsifier | The opponent's epithet. |
| species specialissima | most special species | |
| unum per accidens | one by accident | |
| legiste | legists | Civil lawyers. |
| persona successiva | successive person | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| gracia gratificans | grace that makes pleasing | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| rectiloqui | those who speak correctly | |
| perplexitas | perplexity | The noun beside *perplexus* "perplexed". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| signaculum | seal | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| pars integralis | integral part | |
| ordo per accidens | order by accident | |
| beatificacio | beatification | |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| participative / iuvative | participatively / helpingly | |
| potestas iudiciaria | judicial power | |
| premium accidentale | accidental reward | |
| venia | forgiveness | Kept apart from *condonacio* "pardon". |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| colorabilis | colourable | Beside *color*, *colorare*. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| auctoritas | authority | |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| officiarii | officers | |
| religiositas | religiousness | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| primogenitura | primogeniture | |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| dileccio | love | Kept apart from *caritas* "charity". |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| media (of an argument) | middle terms | |
| policia | polity | |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| demereri | to demerit | |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| bonificare | make good | |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| vita suffraganea | the suffragan life | |
| calumpniator | challenger | Under *calumpnia* "challenge". |
| interludium | interlude | |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| procuratorium | proctor's mandate | |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| provisio (papal) | provision | |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| gravandi | those to be charged | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| coloracior | more colourable | Comparative, with the *color* / *colorabilis* rows. |
| servitus ydolorum | servitude of idols | Beside *servitus laboris*. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| postponere | set aside | "put after". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| narrare | relate | |
| ineptus | inept | Kept apart from *indispositus* "unfit". |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| scandalizare (the saints) | defame | |
| melioracio | betterment | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| ydolatria | idolatry | Beside *ydolatrare*. |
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
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. |

---

## Chunk 16-f: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-16-f.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-16-f
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "229.31–233.23"
divisions: "cap. 16 (heading 'CAPITULUM DECIMUM SEXTUM.' at 209.0); part 6 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1054 words; 1051 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 3 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n236–n240 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 16, part 6: [TITLE]

## ¶1 · 229.31–230.6

> [p. 229] Ideo verisimile est quod talis iudex ex uno latere benivolus iudicando et ex alio latere volens colorare factum imperatori Romano et tercio latere habens testes falsidicos quomodocunque libuerit Judeis testificare de illo, habuit testes qui secundum leges Romanas licet false accusantes quod si examinacio testium sit omissa, [p. 230] sicut videtur Crisostomus dicere super Johannem Omelia LXXXIV, ponamus istam affuisse et queramus si sentencia fuit ista. Nec licet Pylatum excusare a culpa, tum quia Christus dicit, quod qui tradidit eum Pylato maius peccatum habet. Et 1. Petr. magis timuit hominem quam Deum iudicando contra conscienciam.

[ENGLISH]

## ¶2 · 230.7–231.4

> [p. 230] Ex istis sexto colligitur, quantum ad legis implecionem quod nulla lex iusta potest docere iudicem sic ferre sentenciam, sed iuxta vocem prophete Isai. X, 1: Ve qui condunt leges iniquas, manifestum est quod duplex ve est illis qui approbando abutuntur istis legibus in effectu; quod tamen dicitur oportere iudicare secundum allegata et approbata conceditur. Sed ex dictis libro proximo capitulo deposicio falsorum testium nichil probat; falsum enim secundum philosophos, licet verum inferat, hoc non probat; sequitur enim secundum loycos, si homo est asinus, homo est animal, sed hominem esse asinum, cum non sit, non probat aliquam veritatem. Correspondenter certum est, quod voces deponencium non probant sed testantur in casu quo sunt veridici iusticiam partis vere. Nam quia prius ex opere Dei pars ista habet iusticiam, ideo sic testantur. Per idem enim alii falsi testes probarent veritatem negativam de preterito priori veritati affirmative testificanti oppositam. Et sic testes alternando in suis probacionibus sibi mutuo adversantes probarent duo contradictoria simul esse vera, ut posito quod in lege Anglicana una duodena probet per deposicionem falsum, quod Petrus fuit Pauli domini verus heres et post succedat viginti quatuor virorum graviorum contestacio veridica falsificans priores testificando, quod Petrus non fuerat talis heres. Tunc concedi oportet quod ista duo contradictoria sunt probata, quod insanum est dicere, cum secunda parte attestacio probat quod prima duodena non probaverat partem suam. Et eadem est racio de omni testificante falsidica. Iudex ergo obligans se ad sentenciandum solum secundum allegata et probata, cum scit [p. 231] quod de potencia falsorum testium nichil probat, sentenciando secundum eorum falsitatem precipitanter offendit in legem, cum cece ex ducatu falsorum cadit in foveam falsitatis.

[ENGLISH]

## ¶3 · 231.5–232.8

> [p. 231] Et absit ab ore iurisperiti dicere, quod oportet de aliqua lege credere vel simulare credere aut conformari iudici non falso scito. Sed si iudex sit sibi concius de falsa deposicione testium, falsa fabricacione instrumentorum, vel quacunque fraude processus circumveniencium debet omnino cessare a ferenda sentencia, eciamsi iuratus fuerit solempniter ad has leges, quia in omni iuramento intelligitur tacita condicio si iuramenti implecio non contravenit legi Christi. Unde nec Yepte ex voto non oportuit filiam occidisse, Judic. XI capitulo, nec Herodem ex iuramento decapitasse Johannem in carcere Marc. VI°. Obedire quidem oportet veritati que Deus est plus quam homini, Act V 29. Sed iudex in tali casu debet testes scitos falsificos diligenter examinare ad partem et hortando corripere prudenter. Sic enim fecit Daniel in condempnacione Susanne per falsos presbiteros Daniel. XIII; sic finxit Salomon IV Reg. se velle dividere puerum vivum, ut sic meretricis ree calumpniam falsam erueret; sic narratur de quodam prudente rege qui tres suspectos testes subordinatos sic reduxit, primum seorsum vocatum fecit solum dicere oracionem dominicam, secundo vero vocato fidenter asseruit quod primus dixit sibi in omnibus veritatem et nisi iste fecerit isto modo, iuravit per coronam quod ante prandium capitalem sibi subiceret sentenciam. Ac iste timens convinci de falso dixit regi claram veritatem de negocio quod tractarent. Et tercius eadem comminacione perterritus concordaverat in omnibus cum secundo. Quod si in casu posito non sufficit alia cautela huiusmodi, debet iudex omnino differe iudicium subeundo mortem et omnem perdicionem bonorum nature vel fortune possibilem si oportet antequam secundum [p. 232] deposicionem talium testium iudicaret. Dilacio autem talis potest esse ex causa multiplici vel expectando ulteriorem informacionem vel partis vere probacionem aut defensionem uberiorem vel parte instante in casu quo non licet testium falsitatem prodere, renunciando officio et remittendo causam superiori iudici, quem debet ex consciencia informare de veritate negocii et animare ex maiori sufficiencia resistere falsitati.

[ENGLISH]

## ¶4 · 232.9–232.20

> [p. 232] Et si obicitur quod si omnes iudices haberent talem conscienciam theologorum, cum iam sit mundus positus in maligno tam quoad testes quam partes circumvenientes in negociis contenciosis, communiter callide fratres suos, cessarent secularia iudicia stulta et per consequens periret regimen reipublice atque leges, cum unus homo habendo conscienciam peccat contraveniendo et alius subtracta consciencia licite facit actum consimilem non peccatum, ut patet de comedentibus ydololatris quibus Apostolus precipit I. Cor. X, 27: Nichil interrogare propter conscienciam; videtur quod iudices informati debent deponere conscienciam talem fictam.

[ENGLISH]

## ¶5 · 232.21–232.39

> [p. 232] Ad istud dicitur (ut supra), quod expediens foret omnes iudices secundum talem esse regulatos, quia tunc necessitaretur respublica redire ad policiam ewangelicam habens omnia in communi. Unde inter ceteras artes sive officia non occurrit michi aliud, cui adiacet maius periculum, cum mundo declinante ad infidelitatem et avariciam vix inveniet quis unum in talibus negociis cui credet et cum in ambiguis specialiter tangentibus conscienciam pars securior sit tenenda, quis dubitat quin securum sit christianum quemlibet declinare ab illo officio, cum deficiente probacione falsorum testium negligenter iudicans iudicat contra legem? Est enim sensus legis quod in ore duorum vel trium peribit, qui interficiatur Deuter. XVII, 6 secundum testimonium Veritatis. Aliter enim non verificaretur minor conclusionis sillogistice iudicando, unde paulo ante premittitur cum audiens inquisieris diligenter et verum esse repereris. Unde omnium testium deposicionem oportet condicionaliter subintelligere, si veritas subest dicto.

[ENGLISH]

## ¶6 · 233.1–233.23

> [p. 233] Et patet quod lex eciam civilis cum Christus eam approbat sit iusta, sed sophistice defraudans legem iudex, testis vel pars contendens est iniustus lege undique inculpata. Ideo false fingitur quod ex lege acquiritur iniuste possessio, cum ex vulpinis fraudibus acquiritur contra legem; recte simile de christianis comedentibus carnes ydolis ymolatas quorum aliqui habentes conscienciam ipsas abiciunt et alii licite convescuntur, quia comedere scienter de talibus carnibus secundum scienciam Apostoli scitur vel sciri debet subducto voto licere omnibus christianis. Non sic autem de falso iudicio, quia ipsum datum pro Dei proditoribus et contra suos famulos inpugnaret legem et per consequens pacem populi et virtutes. Ideo debent iudices in hoc habere conscienciam ut iudicent conformiter legi; quod fieri potest secure in iudicando condicionaliter si sit veritas in testatis, vel secundo utraque parte submittente se superioris arbitrio vel tercio iudicando de notoriis, in quibus non est periculum secundum legem Dei vel eius consilium inspiratum. Sic enim consuluit Moyses de punicione colligentis ligna in sabbato. Et patet perplexitas legis humane.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 230: *1.* (print = bt) [AGREE]
  - 230: *1:* (print = bt) [AGREE]
  - 231: *secundum* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 229:
4—5. In cod.: operatum; corr. in marg.
24. Nunc; in marg.: modo.
27. Cod.: ergo; corr. in marg.
---
11. Sti. Augustini Opp. tom. III, pars II, pag. 796.
21. Joh. XVIII, 31.
26. Lucae XXIII, 16.

p. 230:
5. Cod.: Petri; sequitur lacuna.
10. Cod.: est in marg. [word stands at l. 11]
18. Cod.: non in marg.
23. Cod.: [?negaᵗᵃ] ( = negandam).
24. Cod.: testificante.
29. fuit . . domini in marg.
---
5. I. Petr. III, 14: Timorem autem eorum ne timueritis.

p. 231:
6. Cod.: vel simulare crede. In marg.: J (sic).
---
20. Haec exempla e Richardi Armachani, De Pauperie Salvatoris libro IV, cap. VIII (pag. 446), deprompta sunt.
21. III. Reg. III, 16—27.

p. 232:
1. Cod.: delacio.
17. Cod.: comedentibus ydololatra. Cf. p. 233 l. 7.
19. Cod.: propter conscienciam talem fictam.
31. quin. In marg.: cum. [word stands at l. 30]
---

p. 233:
39. sed — approbata in marg.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 229: Sedens pro tribunali qui Jicitur Litho- | strotos tradidit eis Jesum ut crucifigeretur. | Christus crucifixus est iudicio atque potestate presidis per hoc quod dicit, non ut crucifigerent, sed ut crucifigeretur; | Nobis non licet interficere quemquam. | ipso sic aput eos emendato et dimisso, | Innocens ego sum a sanguine iusti huius | Ego non invenio in eo
p. 230: Ve qui condunt leges iniquas, | Falsum infert sed non probat quid.
p. 231: oportet veritati que Deus est plus quam homini, | vel simulare crede. | Judex eciam iuratus non debet falsc deposicioni testium stare. 26. | Quomodo se iudex habere debeat. cum testium noverit falsitatem.
p. 232: Nichil interrogare propter conscienciam; | in ore duorum vel trium peribit, qui interficiatur | cum audiens inquisieris diligenter et verum esse repereris. | si veritas subest dicto. | p> opter conscienciam talem Jictam. | Periculum magnum in iudiciis | Veritatem oportet subesse testimonio.
```

---

## Chunk 17-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-17-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-17-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "233.24–237.36"
divisions: "cap. 17 (heading 'CAPITULUM DECIMUM SEPTIMUM.' at 233.0); part 1 of 7, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1292 words; 1289 confirmed by Fordham or the vote; 3 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n240–n244 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 17, part 1: [TITLE]

## ¶1 · 233.24–233.32

> [p. 233] Restat videre si licet christiano pugnare cum christiano pro temporalibus civiliter perquirendis. Et videtur quod non; primo eo quod vix licet christiano bona sua in iudicio repetere, sed longe plus distat a lege Christi pro temporalibus sic pugnare, ergo hoc non licet simpliciter. Confirmatur ex hoc quod utraque pars contendencium debet se submittere iudici superiori ad iudicandum de talibus, ut iam dictum est, ergo non pugnare.

[ENGLISH]

## ¶2 · 233.33–233.37

> [p. 233] Similiter, cum omnia bona christianorum debent esse communia, et esse proprietarium sit onus atque abieccio, videtur quod non licet christiano propter proprietatem pugnare cum altero, cum sufficit quod ecclesia bona illa possideat.

[ENGLISH]

## ¶3 · 233.38–234.30

> [p. 233] Similiter, in lege Christi foret pugna huiusmodi, si esset licita approbata, sed in toto novo testamento non [p. 234] videtur pugna huiusmodi approbata sed pocius reprobata. Nam Luc. XVI 27 precipitur: Diligite inimicos vestros, benefacite hiis qui oderunt vos, benedicite maledicentibus vobis; orate pro calumpniantibus vos, et qui percusserit te in unam maxillam, prebe ei alteram, et ab eo qui aufert tibi vestimenta eciam tunicam noli prohibere. Ista sunt verba magni consilii angeli non ad pugnam hortancia sed ipsam prohibencia, ut videtur. Unde tempore huius Messie prophetavit divinus Ysai. II, 4 capitulo: Conflabunt gladios suos in vomeres et lanceas suas in falces, non quod oportet professorem scripture; verisimiliter hoc factum diversimode pro scripture verificacione sed per verba de futuro more penthateuci propheta intelligit quod deberent. Nam Exod. XX, 3, ubi tradunt mandata decalogi, precipitur sub hac forma: Non habebis deos alienos coram me; et ita de mandatis ceteris que communiter exprimuntur per verba de futuro subintelligendo modo Anglico quod non debes. Idem enim est Anglicum istorum duorum: Non occides et non debes occidere. Aliter enim foret scriptura falsissima, cum I. Reg. VII, 3 precipit Samuel eidem nacioni cui lex predicta data fuerat: Auferte deos alienos de medio vestri Baalim et Astaroth. Et patet quod oportet negativas huiusmodi intelligere de futuro tam in libris legalibus quam propheticis quod non debent. Et patet intelligenti quod contra scripturam que dicit quod non levabit gens contra gentem gladium, nec exercebuntur ultra ad prelium et dicta similia non oportet timere instancias sophisticas de christianis oppositum facientibus quod non debent.

[ENGLISH]

## ¶4 · 234.31–235.7

> [p. 234] Item, de lege nature est supposita malicia proximi pati iniurias. Sed omnis christianus tenetur ad legem nature et amplius, ergo supposita malicia proximi debet christianus sibi compati. Assumptum videtur primo ex hoc quod de lege nature debes diligere quodlibet tibi simile in natura; et sic esse in caritate ad omnem proximum eciam inimicum, quod non perficeres nisi volendo adversario tuo bonum. Si enim sic predestinatus [p. 235] est, caritas tua proficit ut a malicia convertatur, et si prescitus est, caritas tua mitigat eius penam. Unde Eccli. XIII, 19: Omne animal diligit sibi simile sed quomodo diligis cui non vis condescendere in fallaci dominio, racione cuius imminet sibi maius periculum quam necessitas corporalis? Nam periculum anime imminens conpugnantibus est maius quam fames corporalis.

[ENGLISH]

## ¶5 · 235.8–235.30

> [p. 235] Similiter, de lege nature est quod omne totum naturale innitatur secundum singulas suas partes ad sustinendum sui ipsius conservanciam ac eciam bene esse. Sed sponsa Christi est unum bonum naturale fulcitum racione super instinctum habitum naturalem, ergo quelibet eius pars debet de racione naturali intendere tocius corporis mistici bene esse. Ad hoc enim ordinatur integras habere partes, ut preter proprium appetitum proficiant suo toti. Unde naturali instinctu partes gravis descendentis appetunt sine reclinacione totum suum locari naturaliter, ubi ipsis non continuatis alium incessum et appetitum locacionis naturaliter obtineret. Ideo dicit philosophus quod idem est appetitus tocius et partis, sic eciam inpugnatus ab hostibus naturaliter exponit manum pro capite vel meliori membro tenero defendendo. Cum ergo omne totum sicut et eius bonum sit melius bono partis, videtur quod omnis pars naturaliter preappeteret illud bonum, et cum illud stat in salvacione et bene esse singularum parcium, videtur quod omnis pars ecclesie illud appeteret. Quomodo ergo diligunt partes ecclesie conpugnantes pro temporalibus matrem suam, cum melius foret dimissa civilitate bona ista esse communia, ut patet inferius.

[ENGLISH]

## ¶6 · 235.31–236.31

> [p. 235] Similiter, omne melius hominum est de lege nature racionabiliter preferendum, sed similiter est homini melius humiliter paciendo benefacere inimico quam vindicando propriam iniuriam repugnare, ergo naturaliter illud debet. Minor patet, tum quia bonum virtutis est omni bono fortune vel nature prestancius, tum eciam quia paciens (si pro Christo) iniurias habet omnia bona in patria ex inde fertilius cumulata, ex hinc dicit Apostolus Rom. XV, 1, 2, 3. Debemus autem nos firmiores inbecillitatem infirmorum sustinere et non nobis placere; unusquisque proximo suo placeat in bonum, [p. 236] ad edificacionem. Etenim non Christus sibi placuit. Si ergo debemus conformari humanitati ac divinitati qui secundum divinitatem plus amat integrum et generaliter omne melius minus bono, videtur quod nos debemus facere taliter. Sed quis fidelis dubitat quin sit melius toti ecclesie ac eciam parti posse pati humiliter iniurias, acquirendo de inimico amicum et pro bono vie infinitum bonum melius in patria quam rebellando inobedienter divino mandato perdere quodlibet bonum suum? Et ad istum sensum videtur Apostolus dicere Rom. XII, 18: Si fieri potest, quod ex vobis est, cum omnibus hominibus pacem habentes, non vosmet ipsos defendentes carissimi, sed congerentes ignem dileccionis super arbitrium sevientis, ut notatur Prov. XXV, 22. Ex istis capi potest contra insipientes, quod lex Christi, eciam in illis que reputantur mundo plus fatua sit racionabilis, utilis, ymmo legi nature consona; probatum quidem est alibi quod omnis homo debet Deum summe diligere, dileccionem suam dileccioni divine in omnibus conformare; Deum autem cognoscimus inimicos nostros diligere, tam quia confert eis bona nature et gracie, quam quod conservat eos in esse. Quomodo ergo non diligeremus nobis proximos in natura quos scimus Deum nostrum summe racionabiliter diligere, cum simus omnes servi eiusdem domini? Diligamus ergo naturas et odiamus nequicias et tunc voliciones nostras voluntati Dei conformamus. Est ergo stulticia ubi possemus habere originale dominium perfeccius, ex tensius et facilius quam civile dimittere ipsum propter dominium civile condicionis opposite. Ista habent colorem notatis dicendis V libro De religione christiana.

[ENGLISH]

## ¶7 · 236.32–237.36

> [p. 236] Item, non licet catholicum dubitare, quin debet sub pena peccati mortalis servare mandata Domini nunquam persequendo fratrem per se vel per alium, nisi propter caritatem fraternam, diligendo ipsum plus quam omne bonum fortune pro quo prosequitur. Sed in bellis inpossibile est hoc servare, ergo in bellis inpossibile est [p. 237] non peccare et per consequens non licet catholico sic bellare. Minor patet primo per illud Math. V, 21, 22: Audistis quia dictum est antiquis: Non occides, qui autem occiderit reus erit iudicio; qui autem dixerit fratri suo Racha reus erit concilio, qui autem dixerit fatue, reus erit iehenne ignis, ubi patet quod ira mentis, verbum derisorium et omne irracionabile vel obprobriosum, contumeliosum vel aliter irritativum sunt prohibita, non sub quacunque pena dampnacionis perpetue, cum caritas ut sic perditur, que nunquam, ut patet libro III capitulo XV irritatur. Sunt autem iste tres pene comminate proporcionabiliter ad tres gradus interpretativi homicidii aggravate. Quando quidem intrinsecus quis perturbatur illicite, sic quod excidit a caritate fratris contra quem irascitur committit spirituale vel interpretativum homicidium, quia se ipsum occidit spiritualiter et esse caritativum proximi in mente sua ac quantum in ipso est existenciam proximi ad extra. Unde distinguunt doctores communiter de duplici ira, in genere scilicet viciosa et virtuosa; virtuosa quando quis secundum irascibilem perturbatur contra peccatorem propter zelum iusticie et utilitatem ecclesie, sicut Finees contra fornicantem Num. XXV et Matathias contra ydolatrantes I. Mach. II. meritorie sunt irati. Et de ista Ps. IV, 5 dicitur: Irascimini et nolite peccare. Talis autem ira non expetit ad vindictam propter propriam iniuriam vel malum persone cuius vicium est oditum, sed propter amorem persone cuius correccio procuratur; sicut enim Christus eiecit vendentes de templo Math. XXI, vocavit Petrum sathanam Math. XVI. 23 et duos discipulos stultos et tardos ad credendum Luc. ultimo. Ira autem que est motus illicitus, irascibilis ad vindictam contingit secundum gradum duplicem, vel quod fiat subito ex passione et non ex deliberacione vel vicio inclinante; et talis non procedens ad iniuriam in effectu dicitur veniale.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference so docs Isaiah. (234.10).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 233:
39. sed — approbata in marg.
---

p. 234:
5. Cod.: te deest.
9. Cod.: Unde tempore; rectius: de tempore. In marg.: Negative in theologia (theoᵃ) eciam per futurum expresse quomodo intelligende.
---
27. Is. II, 14. [word stands at ll. 26-27]

p. 235:
32. Cod.: prefendum.
---

p. 236:
7—8. Infinitum bonum in marg.
22. Cod.: eas in esse. In marg.: Deus inimicos diligit igitur et nos. Diligere naturas et odire culpas.
---
30. De religione Christiana, i. e. De Civili Dominio III. (Cap. I: Ut supradicta de lege Christi in genere plus lucescant, oportet ordiri secundum aliam formam, tractando de religione vel ordine etc.).

p. 237:
15. In marg.: homicidium interpretativum.
---
10. De Civili Dominio I, cap. XV.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 234: Diligite inimicos vestros, benefacite hiis qui oderunt vos, benedicite maledi | centibus vobis; orate pro cahnnpniantibus vos, et qui | percusserit te in unam maxillam, prebe ei alteram, et ab | eo qui aujert tibi vestimenta eciam tumcam noh prohibere. | Conjlabunt gladios suos in vomeres et lanceas | suas in falces, | Non habebis deos alienos coram me; | non debes occidere. | Auferte deos alienos de medio vestri Baalim et Astaroth. | non levabit gens contra | gentem gladium, nec exercebuntur | ultra ad prelium
p. 235: Onine animal diligit sibi simile | Debemus autem | nos firmiores inbecillitatem infirmorum sustinere et non nobis placere; unusquisque proximo suo placeat in bonum.
p. 236: ad edificacionem. Etenim non Christus sibi placuit. | Si fieri potest, quod ex vobis est, cum omnibus hominibus pacem habentes, non vosynet ipsos defendentes carissimi, | Injinitum bonum | eas in esse. | Deus inimicos diligit igitur et nos. Diligere naturas et odirc culpas.
p. 237: 21, 22: Audistis quia dictum est antiquis: Non occides, qui autem occiderit reus erit iudicio: qui autem dixerit fratri suo | Racha reus erit concilio, qui autem dixerit fatue, reus erit iehenne ignis, | Irascimini et nolite peccare. | Tres gradus ire: Ira mentis, ve r bum derisorium, opprobriosum.
```

---

## Chunk 17-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-17-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-17-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "237.37–240.31"
divisions: "cap. 17 (heading 'CAPITULUM DECIMUM SEPTIMUM.' at 233.0); part 2 of 7, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "826 words; 825 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n244–n247 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 17, part 2: [TITLE]

## ¶1 · 237.37–238.10

> [p. 237] Tres autem gradus de quibus Christus hic loquitur cum procedunt ab extinguente graciam sunt mortales. [p. 238] Verumtamen in mortalibus sunt tres gradus correspondenter ad tres mortuos infra domum, in porta et sepulcro per dominum suscitatos. Quando enim quis viciose irascitur sine prorupcione in malum extrinsecum moritur infra domum; quando autem peccato in animo addit verba, tunc est mortuus infra portam; sed quando post motum animi et verba venitur ad verbera, tunc iacet fetens mortuus in sepulcro. Et in omnibus istis tribus astat iudex eternus, cuius condempnacionis iudicium oportet intrare.

[ENGLISH]

## ¶2 · 238.11–239.18

> [p. 238] Unde secundum beatum Gregorium per iudicium intelligitur condempnacionis discussio et per consilium persone vocate manifesta diffinicio ad iudicium et per iehennam ignis condempnacionis execucio. Talia tria sunt gravancia hic in via contra taliter irascentes. Sed quis in communibus bellis non incidit in hec tria? eo quod aut duces exercitus capitanei et consiliarii peccant gravius, quo auctorisantes totum facinus toti peccato populi sui consenciunt. Unde Augustinus IV De Civitate Dei, VI° capitulo: Inferre, inquit, bella finitimis, eciam inde in scelera procedere ac populos sibi non molestos sola regni cupiditate conterere et subdere, quid aliud quam grande latrocinium nominandum est? Secundo probatur minor predicta per illud Math. XVIII, 6: Qui scandalizaverit unum de pusillis istis minimis qui in me credunt, expedit ei ut suspendatur mola asinaria in collo eius et demergatur in profundum maris; ve mundo a scandalis. Cum ergo generaliter dux belli scandalisat plurimos per se vel suos, cum facit eos a gracia ruere in mortale, videtur quod bellum tale vel questus non potest debite exerceri. Scandalisacio quid grece est? Offendiculum, offensio, ruina vel pedum inpaccio; et fit spiritualiter quandocunque quis precipitatur in vicium; intelligiturque dupliciter, active et passive. Ille autem active scandalisat qui dat occasionem alteri ut sic ruat. Sed quot credimus innocentes simplices iusti occisi sunt altrinsecus in bellis huiusmodi, quot eciam superstites cadunt a gracia, cum racione bellorum huiusmodi [p. 239] sic parvi odium induratum. Et videtur quod sit data ruine occasio, cum quilibet debet plus diligere caritatem proximi quam omne dominium civile possibile et quilibet debet scire quod peccando mortaliter cadit a iure civiliter dominandi. Cum ergo quilibet princeps, cui non fit specialis revelacio, debet ambigere, utrum Deus approbet quod dominetur civiliter dato regno, videtur quod non debet se exponere tanto spirituali periculo propter mundum. Si enim principaliter faceret ad correpcionem iniuste occupancium bona sua posset facilius eos corripere ac bonum spirituale infinitum eos acquirere, si cesserit iuri suo. Nec dubium quin altrinsecus spoliantes et spoliati, invadentes et invasi nunc fastu, nunc ira et nunc avaricia se reciproce scandalisant. Talia multa et specialiter quando princeps non corrigit se et suos testantur patule quod non precipue propter amorem corripiendorum hec temptat sed propter libidinem dominandi.

[ENGLISH]

## ¶3 · 239.19–240.23

> [p. 239] Unde frequenter mirabar qua fronte prelati nostri qui debent esse theologi consulunt regi nostro clementissimo invadere regnum Francie, cum tot mortibus sunt digni consentanei iuvantes consiliarii quot presciti utrumlibet sunt occisi, consencientes quidem et agentes pariter sunt puniendi. Non dubium quin taliter scandalisanti contumeliis fratres suos foret expediens quod lapis molaris collo suo appensus ipsum in mari prius demergat eciam, quam dominia regnorum per conquestus huiusmodi obtineret. Asinina quidem stulticia est tantum temporalium pondus gubernandorum accipere, ubi longe minus civile dominium propter defectum regiminis et fastum, avariciam ac voluptatem annexam facit multos in mare huius seculi, hoc est in peccatorum voraginem, in preceps cadere. Nec obiciat michi aliquis quod surget gens contra gentem et regnum adversus regnum secundum vaticinium Salvatoris Luc. XXI, 10 capitulo, et sic necesse est hec fieri. Conceditur conclusio Salvatore dicente Math. XVIII, 7: Necesse est ut veniant scandala; mundo quidem relicta Christi lege declinante secundum tradiciones humanas [p. 240] ad cupiditatem temporalium necesse est ut contumelie et scandala oriantur. Verumtamen cum sit in potestate discipulorum eciam Antichristi hec temporalia abdicare, quia non est necessarium nisi ex supposicione, ideo signanter dicit Veritas, ubi supra: Verum tamen ve homini illi per quem scandalum venit. Unde videtur michi quod nunquam ab origine mundi foret plus necessarium quod theologi et ecclesiastici sint vigiles renuncciantes temporalibus in personis propriis et hortantes seculares, ne propter nimiam affeccionem ad temporalia amittant eterna, quam est tempus instans, cum hodie (quod et dolendum est) dicitur quod ecclesia Romana pro civili dominio conturbat contumeliis pauculas oves Christi quas Spiritus Sanctus ex fide residente in laycis providebat. Non sic autem Christus et sui apostoli, cum I. Cor. X, 32, 33 dicat Apostolus: Sine offensione estote Judeis et gentibus et ecclesie Dei sicut et ego per omnia omnibus placeo, non querens quod michi est utile, sed multis ut salvi fiant. Et sequitur capitulo III: Imitatores mei estote, sicut et ego Christi. Conversacionem autem Christi que debet esse exemplaris instruccio, explanat beatus Petrus I. Petr. II, 19: Christus passus est pro nobis, ut declaratur inferius.

[ENGLISH]

## ¶4 · 240.24–240.31

> [p. 240] In istis non dubium quin raciones huiusmodi moverent quemcunque fidelem Christicolam convenientem in rudimentis fidei de resurreccione mortuorum, de retribucione beatorum et pena dampnatorum, correspondenter ad meritum, doctrinam Christi et predicacionem, eciam ad constanciorem fidem quam demontracio doctrinalis, cum pro istis veritatibus ad mortes corporales horribilissimas se gaudenter exponerent

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 237:
15. In marg.: homicidium interpretativum.
---
10. De Civili Dominio I, cap. XV.

p. 238:
9. Cod.: ternus eternus.
18. Cod.: auctoritates.
26. Cod.: expedit ei. In marg.: Duces bellorum bene notarent.
---
11. Cf. Moralia, lib. IX, cap. LXVI.
20. Opp. tom. VII, 92.

p. 239:
1. Cod.: sic parvi sive sic per in. Rectius ut videtur: sic per(veniunt) in odium induratum
12. eos; et hic locus corruptus est. Rectius: infinitum melius eo. In marg.: Revelacio necessaria.
17. Cod.: temptant.
23. utrumlibet sunt occisi in marg.
29. In marg.: Asinina stulticia.
---

p. 240:
27. et deest Addidi.
28. et deest.
---
24. I. Cor. XI, 1.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 237: 21, 22: Audistis quia dictum est antiquis: Non occides, qui autem occiderit reus erit iudicio: qui autem dixerit fratri suo | Racha reus erit concilio, qui autem dixerit fatue, reus erit iehenne ignis, | Irascimini et nolite peccare. | Tres gradus ire: Ira mentis, ve r bum derisorium, opprobriosum.
p. 238: bella fnitimis, | eciam inde in scelera procedere ac populos sibi non molestos sola regni cupiditate conterere et subdere, quid aliud quam grande latrocinium nominandum est? | Qiti scandali^averit unum de pusillis istis minimis qui in me | credunt, expedit ei ut suspendatur mola asinaria in collo eius et demergatur in profundum maris; ve mundo a
p. 239: surget gens contra gentem et reg- | num adversus regnum | Necesse est ut veniant scandala; | sic per(veniunt) in odium induratum | injinitum melius eo.
p. 240: Verum tamen ve homini | illi per quem scan | dalum venit. | Sine offensione estote Judeis et gentibus et ecclesie Dei sicut et ego per omnia omnibus placeo, non querens quod michi est utile, sed multis ut salvi fiant. | Imitatores mei estote, sicut et ego Christi. | Christus passus est pro nobis, | Qu.ire nunc aierum plus necessarium abdicare temporalibus.
```

---

## Chunk 17-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-17-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-17-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "240.32–244.16"
divisions: "cap. 17 (heading 'CAPITULUM DECIMUM SEPTIMUM.' at 233.0); part 3 of 7, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1050 words; 1046 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n247–n251 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 17, part 3: [TITLE]

## ¶1 · 240.32–242.2

> [p. 240] Supposito ergo ex alibi declaratis quod tres condiciones necessarie rectificant iustum bellum, scilicet iusta vendicacio, licita auctorisacio et recta intencio, patet quod nonnisi cum illis licet cuiquam proximum debellare. Oportet enim iuxta primam condicionem bellantem esse in gracia et habere iusticiam ad dominium vel iniuriam vindicandam eciam secundum iura [p. 241] humana vel saltem divina, quia aliter iniuste facit quitquid facit, ut patet proximo capitulo precedente. Et testatur Veritas Math. VII, 17: Non potest arbor bona fructus malos facere neque arbor mala fructus bonos facere. Quod dictum intellectum simpliciter vel aggregative pro subiecto et accidente in sensu composito et intellecto per fructus bonos ac malos opera meritoria ac demeritoria non capit aput emulos scripture calumpniam. Ideo cum debemus omnia in caritate facere et per consequens in Christi iusticia, patet prima condicio. Ex quo patet quod causa pro qua quis pugnare debeat, oportet esse Dei iusticia, non civile dominium. Nemo namque debet se bello quod est periculum mortis exponere nisi in causa qua mortuus foret martir; huiusmodi non sunt secularia dominia, sed Dei iusticia ex XXXVIII capitulo libri III, ergo conclusio. Aliter enim gratis temptando Deum bellator se exponeret periculo dampnacionis perpetue. Et quoad secundam conclusionem patet quod non licet cuilibet persone de populo bella suscitare, ymmo nulli cui adest facultas secundum legem humanam vel divinam habere aliunde iusticie complementum. Quando enim deficit iuris suffragium, tunc ex auctoritate principis consulto domino est bellandum. Ideo dicit Augustinus epistola ad Bonifacium quod bellum debet esse necessitas ut Deus liberet ab iniuriacione et reservet in pace; non pax queritur ut bellum exerceatur, sed bellum geritur ut pax acquiratur; vult enim dicere quod bellum non est per se bonum, sed mediare debet ad pacem, sicut incisio vel amara pocio ad corporis sanitatem; et sic lex Christi que facillime, securissime et brevissime mediat ad pacem oportunam lex est in isto actu maxime attendenda. Rectores igitur reipublice consulendo presbiteros et scripturam possunt cum istis circumstanciis debellare. Unde Augustinus libro contra Faustum: Ordo naturalis moralium paci accomodari poscit, ut suscitandi belli auctoritas atque consilium penes principes sit; de illis [p. 242] enim loquitur Apostolus Rom. XIII 1: Potestatibus sublimioribus subdita sit etc.

[ENGLISH]

## ¶2 · 242.3–243.15

> [p. 242] Tercia condicio principaliter et finaliter rectificat bellum sicut quodlibet opus iustum, ut patet Math VI, 22: Si oculus tuus fuerit simplex, totum corpus tuum lucidum erit. Oportet ergo intencionem cuiuscunque bellantis purgari a putredine vane fame a libidine dominandi et zelo propriam iniuriam vindicandi et ira postposita a cupiditate temporalium perquirendi et indui intencionem divini honoris, intendendo ex utraque parte bonum virtutis vindicacionem divine iniurie et cum inturbata miticia habere intencionem merendi bona patrie. Nam de talibus conquestoribus testatur Veritas Math. V, 2. Beati mites, quoniam ipsi possidebunt terram. Unde Ysidorus X Ethic: Bonum est bellum quod ex dicto legali geritur de rebus repetendis ac propulsanda hominum malicia. Et Augustinus in De verbis Domini: Aput veros Dei cultores eciam illa bella iusta putati sunt que non cupiditate ac crudelitate, sed pacis studio geruntur, ut mali coherceantur et boni subleventur. Viciant ergo intencionem bellancium secundum Augustinum contra Faustum nocendi cupido, dominandi et similia que in bellis iure culpantur. Unde inter omnes artes videtur michi quod cum ista stat de difficillimo observancia caritatis; quam tamen oportet omnem hominem habere de necessitate salutis. Ex istis videtur sequi quod nullus debet fratrem suum invadere nisi propter amorem et comodum sic invasi; patet ex tercia condicione premissa, nam si desit illa intencio, deest caritas et peccatur homicidio ac concupiscencia alieni. Sed quis scit utrum invasus quem bellator intendit occidere exhinc decidet a caritate et morietur et dampnabitur peccato finalis inpenitencie? Et quis vellet racionabiliter se ipsum taliter castigari? Ideo videtur esse contra legem nature, in cuius signum fratricidium Abel Genes. III° est primum peccatum quod clamat ad [p. 243] Deum. Inter alias siquidem correcciones fraternas ista videtur a scola Christi maxime elongata occidere fratrem propter temporalia. Ideo quitquid diximus, istarum castigacio non procedit ex fraterno amore sed ex prava intencione. Et cum occisor debet ex caritate diligere proximum, quem occidit tam corpore quam anima ut se ipsum, quis dubitat quin offendat in legem, cum nemo racionabiliter debet velle vitam et omne bonum corporis sui tolli propter bonum fortune vel aliud inplicitum in sinistra intencione? Secundo videtur probabile quod non licet pro statu gracie invadere fratrem, nisi mandatum sibi de invasione fuerit specialiter revelatum. Patet primo ex hoc quod in veteri testamento hoc non licuit, ergo multo magis in nova, in quo fraterna caritas debet universalius et intensius retineri.

[ENGLISH]

## ¶3 · 243.16–243.23

> [p. 243] Similiter, ex secunda nota non licet sic bellare nisi ex auctoritate sufficienti, sed nulla sufficit nisi auctoritas Christi qui est caput ecclesie. Cum ergo Christus in lege non auctorisat ad bella huiusmodi sed ad pacem, relinquitur quod ad bellum licitum aliunde per revelacionem abditam auctoriset. Quis fidelis dubitat quin nullius partis ecclesie auctoritas sufficit vel debet admitti, nisi de quanto emanat ab auctoritate capitis qui est Christus?

[ENGLISH]

## ¶4 · 243.24–243.31

> [p. 243] Similiter, omnis belli per se finis est pax, sed pro pace vera querenda non sunt bella corporalia sed consilia evangelica media maxime opportuna, ut tangitur in condicione secunda: ergo post promulgacionem illorum non est cuiquam sic bellandum. Consequencia patet eo quod finis per se mensurat quecunque media ad eundem; sic quod nunquam debent capi media inepta medio aptissimo pretermisso.

[ENGLISH]

## ¶5 · 243.32–244.8

> [p. 243] Quoad minorem non dubium quin humilis ex caritate fraterna remittens propriam iniuriam et cedens iuri suo civili (ut Christus consulit), habet penes se veriorem pacem quam volens pro temporalibus fratrem suum impetere, quia Luc. II, 14 promittit angelus pacem hominibus bone voluntatis. Et quoad pugnatum ac utrumque populum foret pax verior utrobique. Racio ergo bellandi est inordinata affeccio civiliter dominandi et defectus renunciacionis temporalium pro bono virtutis, ut precipitur lege Christi. Ipsa igitur regularet [p. 244] rempublicam desinere ad finem quem omnis christianus debet appetere. Tercio videtur quod invadens legitime forinsecos hostes debet primo se et suos intrinsecos supposita iniusticia expugnare. Patet ex prima condicione, cum nemo debet alium expugnare nisi ex fraterna caritate; sed omnis caritas incipit a se ipsa, ergo primo debet incipere a se et a suis domesticis quam exteris a regno quibus non adeo obligatur.

[ENGLISH]

## ¶6 · 244.9–244.16

> [p. 244] Rex igitur invadens regna extera, si corpus rebellat anime, debet primo corpus suum subicere, cum sit hostis periculosissimus dampni maximi de proximo verisimiliter illaturus. Vel si regnicole eciam clerici ac religiosi habitualiter peccando expugnant spiritualiter regnum suum, debet secundum numeralem ordinem ab illis incipere, quia aliter foret ordo nimis preposterus, ut patet tam racionibus quam exemplis.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 242: *1:* (print = bt) [AGREE]
  - 242: *III°* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 240:
27. et deest Addidi.
28. et deest.
---
24. I. Cor. XI, 1.

p. 241:
12. In Cod.: iusticiam.
---
16. De Civili Dominio I, cap. XXXVIII.
24, 25. Ep. CLXXXIX ad. Bonifacium, Opp. tom. II, p. 699.
35. Opp. tom. VIII, pag. 405.

p. 242:
10. Cod.: domini honoris.
15. In marg.: Bellum bonum.
18. In marg.: Bellum bonum.
8. Cod.: illi bella iusta pactati. [word stands at l. 18]
19. Cod.: qui.
---
17. Sermones De verbis Domini Opp. tom. V. Cf. III. 1, p. 584.
20. Vide supra, p. 241.

p. 243:
6. anima omitted after quam.
19, 20. Cod.: reliquitur.
[?29]. Cod.: persone mensurat.
---

p. 244:
7. Cod.: asse
26. Cod.: infugentes. Ita cod.
28. forisfacta. Cod.: [?fornita].
34. ingenia in cod.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 240: Verum tamen ve homini | illi per quem scan | dalum venit. | Sine offensione estote Judeis et gentibus et ecclesie Dei sicut et ego per omnia omnibus placeo, non querens quod michi est utile, sed multis ut salvi fiant. | Imitatores mei estote, sicut et ego Christi. | Christus passus est pro nobis, | Qu.ire nunc aierum plus necessarium abdicare temporalibus.
p. 241: Non potest arbor bona fructus malos facere neque arbor mala fructus bonos | bellum debet esse necessitas ut Deus liberet ab iniuriacione et reservet in pace; non pax queritur ut bellum exerceatur, sed bellum geritur ut pax acquiratur; | Ordo naturulis moralium paci accomodari poscit, ut suscitandi belli auctoritas atque consilium penes principes sit;
p. 242: Potestatibus sublimioribus subdita sit etc. | Si oculus tuus fuerit simplex, totum corpus tuum luci- ^ | ^ um er j t | Beati mites, quoniam ipsi possidebunt terram. | Bonum est bellum quod ex 10 dicto legali geritur de rebus repetendis ac propulsanda hominum malicia. | Aput veros Dei cultores eciam illa bella iusta putati sunt que non cupiditate ac crudelitate, sed pacis studio geruntur, ut mali coherceantur et boni subleventur. | nocendi cupido, dominandi et similia | Intencio bellanciwn utra sit. | domini lionoris. | Bellantis cnndiciones succincte tanguntut.
p. 243: pacem homhribus bone voluntatis.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **16-f** (pp. 229–233): none
- **17-a** (pp. 233–237): p. 234 *maledicentibus*; p. 234 *predestinatus*; p. 236 *18:*
- **17-b** (pp. 237–240): p. 240 *scandalum*
- **17-c** (pp. 240–244): p. 240 *scandalum*; p. 242 *intendit*; p. 243 *auctoriset.*
