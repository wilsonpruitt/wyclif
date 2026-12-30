# Translation brief: civ-dom-2 14-a–14-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-14-a.md chunks/civ-dom-2/wyc-civ-dom-2-14-b.md chunks/civ-dom-2/wyc-civ-dom-2-14-c.md` once and fix what it reports.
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

## Glossary (the 1534 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| corpus Christi misticum | the mystical body of Christ | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. |
| suffragari | to aid by intercession | The verb of *suffragia*. Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| matrix ecclesia | mother church | The local mother church (cathedral or metropolitan); a **C** note at the first occurrence in each chunk, to keep it apart from the church as *mater nostra*. |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | |
| prepositura | office of superior | The abstract beside *prepositi*. |
| forisfacere | commit forfeiture | With an object, "make forfeit" (*Quatt. sect.* 249.7, 249.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| exempcio | exemption | |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| hostia; hostia consecrata | host; consecrated host | |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| canoniste | canonists | Beside *decretiste* "decretists". |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| pseudofrater; pseudofratres | false friar; false friars | Kept apart from *pseudomonachus* "false monk". |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. |
| usus (ecclesie) | use | A church's customary practice or way of speaking, and by play its liturgical Use. |
| sanctificacio | sanctification | |
| proditorius seductor | traitorous seducer | |
| glossa; glossator | gloss; glossator | The ordinary gloss on the canon law and its authors. |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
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
| legalitas | legal standing | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| censura | censure | (4 sites). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| religiosi | the religious | Members of the orders. |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| plenitudo potestatis | plenitude of power | The canonists' term for papal power. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| insolubilia | insolubles | The logicians' paradoxes of self-reference. |
| contribules | countrymen | Lev. 25:17 (DR). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| tyrannisare | tyrannize; play the tyrant | |
| pollitici | politic men | Poole's 'statesmen' at need in a G note; the Latin's class of worldly judges who see the substance of a deed only. |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| tyrannus | tyrant | |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| vendicacio | claim | |
| conquestus | conquest | |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| lex caritatis | the law of charity | recurring; no row yet. |
| architectorius (potestas) | architectonic (power) | Poole suspects autocraticam. |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| assumptum | the assumption | The premiss taken for the argument. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| sophisticari | to play the sophist | |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| famosior | best-known [sense] | Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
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
| respondetur | the reply is | |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| suffragium sensus | aid of sense | As *suffragium* "aid"; not the church's *suffragia*. |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| tyriaca | theriac | The medieval antidote to poison; a recurring medical figure, with *apostema*. |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| impetrare | obtain (by request) | Ruled 2026-10-02. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| compossibilis | compossible | |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| misterium | mystery | |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). |
| sophistice | sophistically | |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| minoracio | lowering | |
| humiliacio | humbling | |
| humanitus | humanly | |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| pars discretiva | discrete part | |
| intransitive | intransitively | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| pretericio | being past | |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). |
| libere contradictorie | freely, as between contradictories | |
| insolubilitas | inextricability | As *insolubiliter*. |
| passionatus | subject to passion | |
| capitales doctores | the chief doctors | |
| intricaciones sophistice | sophistical entanglements | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| accidentatus | subject to accidents | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| passibilis | passible | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| concepcio (figure) | conception | The grammatical figure. |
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
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| peticio (principii) / petitur | begging [of the question] / is begged | |
| perspectivi | the perspectivists | The writers on optics (*perspectiva*). |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| communioritas | greater commonness | |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| mixtim (bare) | in a mixed way | Beside *predicacio mixtim*. |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| sentire (an opinion: sensit quod) | hold | Of a doctor's or church's opinion; the "perceive" row is the sacrament sensed. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| famosius | as best known | The adverb of *famosior*. |
| organisare | form (sounds) with the organs | Of speech. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. |
| insolidus | unsolid | Of the modern doctors' fantasy. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| yronice | ironically | |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| predicatum infinitum / finitum | infinite / finite predicate | |
| infinicies | infinitely many times | |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| mixtim dominantes | those exercising lordship in a mixed way | the greater part of the church, civil and evangelical at once; the mixtim (bare) row covers the adverb. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| predari / depredacio / predatum | plunder / plundering / what is plundered | kept apart from rapere / rapina (rob / robbery) and predo (robber), all three in one argument. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| tyrannis | tyranny | the noun beside the ruled tyrannus and tyrannisare. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| assessor (iudex) | assessor judge | the saints sitting with Christ in judgment. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. |
| practica / praxis | practice | against contemplacio / speculacio. |
| animacio | animation | the giving of animal life in generation. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| iustificacio impii pro munere | the justifying of the wicked for a gift | Isa. 5:23; iustificare here is to declare the guilty just, against the ruled bring to justice. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| nobilitas / ignobilitas / nobilis / ignobilis | nobility / ignobility / noble / ignoble | the chapter's key pair; ignobility kept as a noun for the argument. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| heredes quoad corpus | heirs as to the body | the fee-tail formula, set by Wyclif against inhabiles quoad Deum. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| forum contenciosum | the contentious court | beside forum penitencie / consciencie; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| nobilis / marca (coins) | noble / mark | a mark is two nobles; C note 43-c n. 3; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| theologus | theologian | recurs as the denominated title; no row. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| deponens (noun, 410.31); deponentes | the deposing; deponents | witnesses' statement in a judgement. |
| pseudosentencia | false teaching | pairs with sentencia (teaching). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tyriaca | treacle (theriac) | the medieval antidote. |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| conquestor | conqueror | beside the ruled conquestus. |
| architectonice | architectonically | adverb beside architectorius (potestas). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| abieccio (persone) | abjection | the fourth view's measure of obedience; recurring. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| exacciones (plural) | exactions | what is levied, beside census; the exaccio row (exacting) names the act. |
| census | tax | tribute paid to rulers, beside tributum tribute (Matt. 17). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| autonomastice | by antonomasia | lord as the proper name of God. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| indagator | searcher | one who searches scripture for the law. |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. |
| foris factura | forfeiture | a crime that forfeits life or goods. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| lex papalis | the papal law | set against the law of Christ as a third law. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| incarceracio | imprisonment | the subject of the chapter's close; no row. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| excomunicacio passiva | passive excommunication | excommunication as undergone, against the excommunicator's act. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| circumpalpitare | flutter about | of seduced seculars. |
| pseudocristiani | false Christians | the print's word, kept apart from pseudochristus false christ. |
| carnifex | butcher | the warrior who kills without authority. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| professio | profession | the vow of an order, recurring through the book. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| insolubile (singular) | an insoluble | tagged under the insolubilia row; the row could list the singular. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| pater spiritualis | spiritual father | ACD pater familias. |
| pseudopropheta | false prophet | Douay, 2 Pet. 2:1. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. |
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
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. |
| novitas (privata) | novelty | the founders' and Peter's private novelties. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| mendicancia | mendicancy | the beggar's condition, kept apart from mendicacio begging and mendicitas beggary. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| correccio ab extrinseco | correction from outside | kept apart from correpcio (reproof) under the corripere row. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| oculus proprietarius | the proprietary eye | set against the single eye; by the proprietarius row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| agencia (agencie iniuste) | doing(s) | Wyclif's noun for acts commanded, set against passiones (sufferings); "agency" would mislead. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| irregularis (of the professed religious) | irregular | the regular called irregular because his rule stands outside Christ's (as 01-a n. 15). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| mundo pauper | poor to the world | the pair of the mundo-dives row. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| pseudosatellites | pseudo-satellites | Antichrist's false henchmen; untagged. |
| pseudoapostoli | pseudo-apostles | against veri Christi apostoli. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. |
| assessor (in die iudicii) | assessor | the apostles beside Christ as judges; no row. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| testificacio (gracie) | testimony | the three signs of grace. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| mixtim (of rich and poor, *Civ. dom.* III) | mixedly | the third way of saying rich and poor. Elsewhere the mixtim (bare) row, "in a mixed way". |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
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
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| autonomatice | by antonomasia | the name David standing for Christ; rhetorical term, untagged. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| instinctus | instinct | special promptings of those who hold primacy. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. |
| insuffocari | be choked | by the world. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| pure clericus | purely a cleric | the defining adverb of the chapter. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| conquirere | acquire | kept apart from conquestus (conquest); no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| subministratorie | as under-ministers | beside the ministratorie / administratorie rows; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| erarium (commune) | the common treasury | the disciples' purse; no row. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| semiclerici | half-clerics | nos semiclerici; Wyclif's coinage, beside semiviri half-men. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| litera impetrata (ab ordinato) | a letter obtained (by an ordained man) | impetrare has its row; the letter itself (a papal letter of provision) has none. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| litigare; litigiosa negocia | go to law; litigious business | the litigation of clerics. |
| placitum | plea, pleading | the noun beside the placitare row. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| mercacio / mercandia / mercancia | trading | the activity, kept apart from commercium (trade) and negociacio (dealing). |
| mercator | trader | kept apart from institor (merchant) and negociator (dealer). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| merces | hire | the wage owed for merit, kept apart from premium (reward). |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. |
| deponere | deposit | the third of promittere, fide iubere, deponere; not depose (the deponens row). |
| pro modo | for the present | modo, now; not by measure. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| merces (merx) | wares | goods for sale; kept apart from the merces row (hire). |
| deponere | CONTEXTUAL depose / deposit | the row has deposit; Wyclif's three senses (degrade or testify; lay up treasure or give gage; the logicians' depositio) need depose beside deposit, C note. |
| suffragium (venale) | vote | Augustine's polity; not the suffrage or aid rows. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| dispensarius | the one dispensed | the person a dispensation releases. |
| columba (the church) | the dove | Song 6:8; the editor glosses columbe i.e. ecclesie. |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| negociator evangelicus | evangelical dealer | under negociatores; the cleric's trade. |
| usus iuris / usus facti | use of right / use of fact | John's pair; beside simplex usus facti. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas usus ac ministerii | ownership of use and of ministry | Wyclif's sense of the apostles' ownership, under the proprietas row. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| civilis gentilitas | civil paganism | the gentilitas row applied; C note: the civil order the gentiles introduced. |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| duplices legiste | double legists | after vir duplex a double man. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| tutela | protection | gladius extrinsecus ad tutelam. |
| columpne ecclesie | pillars of the church | Peter and Paul (Gal. 2:9). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| suffragatores | supporters | Augustine; not the suffragium rows. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| titulus gracie | title of grace | the just man's title, against civil title. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| mendicitas (Dei mendicus) | beggary; God's beggar | the mendicitas row holds; Dei mendicus untagged as a phrase. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| bestialitas | bestiality | the counterpart of heroic virtue in Eth. VII.1; untagged. |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| scolasticus | the schoolman | untagged; recurs as a type. |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| induicio / hospitacio | clothing / lodging | the corporal works of covering. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| deteriorare | worsen | kept apart from peiorare make worse, beside the deterioracio row. |
| ydoneus | fit | the pair of the inydoneus row (unfit). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| discoliter | frowardly | adverb beside the discolisare row (turn froward). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| abieccio (temporalium) | casting away | the abieccio row (abjection of persons) would misread it. |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| pseudodoctor | pseudo-doctor | beside pseudopropheta; doctor kept as doctor. |
| pseudoantichristi | pseudo-antichrists | so printed. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| venialitas | veniality | abstract beside peccatum veniale. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| oculus nequam | the evil eye | Douay evil in Matt. 6:23; the pair of oculus simplex. |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| ydoneitas | suitability | kept apart from habilitas fitness (its row). |
| gratificare (ad denarium) | favour (make pleasing) | the householder does not favour the idlers with the penny; C note. |
| delictum | offence | Douay's word at Rom. 5:18. |
| privacio | privation | scholastic term; carencia stays lack. |
| insuffragabilis | beyond aid | the devil's sin with no tempter; keeps the suffragari family. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| liber carcer | free prison | the fallen state, in which the will stays free. |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| factibilitas | makeability | beside faccio. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| difficultacio | making-difficult | noun of the difficultare row. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| mitigacio pene (perpetua) | (perpetual) mitigation of penalty | recurring in the redemption passage. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| executores (testamenti) | executors | no row. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| suffragator | intercessor | the one who aids by intercession (verb row suffragari); the suffragatores row (supporters) is Augustine's political sense. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| mercenarius | hireling | Douay's word (John 10:12). |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| supple | supply | the commentator's direction to add words. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| libertus | freedman | Roman law, then of every creature before God. |
| in dominico | in demesne | held in one's own hands. |
| accio (competit accio) | action (an action lies) | legal sense; not accio the category. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| sacerdotes causa conquestus | priests the cause of a conquest | recurring argument from the Chaldeans. |
| erarium (regis) | treasury | beside the ruled erarium (commune) and fiscus treasury. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| inductivus (in heresim) | leading into | beside seductivus, leading astray into. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| turbativus | disturbing | paired with infectivus. |
| institucio Cesaris | the institution of Caesar | the endowment, against Christ's institution. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| modus corripiendi (hortative, coactive) | manner of reproving (by way of exhortation, coactively) | the chapter's division. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| clerici duplices | double clerics | beside duplices legiste. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| arguere (sacerdotes) | rebuke | Douay at Prov. 9:8; the arguere row has argue against. |
| emulacio (Bernard) | jealousy | zeal for God's honour, beside zelus. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| legalis (conclusio) | legal | grounded in the canons. |
| absit hec, nisi | far be these things, unless | C note. |
| insolubilitas (scripture sacre) | indissolubility | the row's inextricability misses the play with dissolvere (undo) and John 10:35. |
| insolubilis (conneccio) | insoluble | a bond that cannot be loosed; insolubile argumentum 106.12 the same word. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| alienata (hec temporalia, before Silvester) | alienated | kept apart from, not taken from; C note. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| deprehendere / deprehensio | find, find out, being found out | the condition of the canon Si papa. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| ius commissivum | a right that is committed | by God's commission. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| conventualis (ecclesia) | conventual church | of a religious house. |
| species specialissime | the most special species | logicians' term, of faults. |
| pertinenter male | ill to the purpose | ill in the sense the argument needs. |
| privacio activa / passiva | active / passive privation | God's depriving and the sinner's being deprived. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| sollicitudo laudabilis / tollerabilis / vituperabilis | praiseworthy / tolerable / censurable solicitude | censurable kept apart from culpabilis blameworthy. |
| declinare (forum; a rectitudine) | turn aside from | one word for the play. |
| institucio primaria / cesarea | first / caesarean institution | by the institucio Cesaris row. |
| interpellacio, interpellatus (for interpol-) | interruption, interrupted | spelling of the interpolatus row, of breaks in an act. |
| mediocres | men of the middling sort | against eroyci; beside mediocritas the mean. |
| exemplans conformitas | exemplary conformity | of deed to word. |
| duplicitas (vestium) | doubleness | the two coats and the double life; the duplicitas doctrine row extended. |
| composiciones ordinum | compositions of orders | the putting together of orders. |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. |
| famosus (modus loquendi famosus sanctorum) | well-known | adjective beside the ruled famose / famosior; untagged here. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| practisare | reckon with | literally put into practice; C note. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| obieccior (deo) | more set against God | comparative of obiectus; sense uncertain. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| directicare | set straight (our conjecture) | unknown word in the Chrysostom quotation; see the T note. |
| cardinalatus | cardinalate | the office of cardinal; no row. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| archicristiani | arch-Christians | those reputed the chief of Christians. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| tortor | torturer | Wyclif's name for the ranks of the clergy as the church's torturers (the third, the bishops); C's margin Tortor tercius. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| solempnisare | solemnize | the disciples of Antichrist make a solemn thing of the blasphemers' teaching. |
| obiective (pati) | as the object | suffer as the object of the stoning; A abiective. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| archidiaconus | archdeacon | the fourth torturer; punned on archidiabolus arch-devil. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| discolus | froward | beside the ruled discolisare (turn froward); Douay 1 Pet. 2:18. |
| pseudo-episcopi | pseudo-bishops | beside the ruled pseudocardinales (pseudo-cardinals). |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| rector | rector | the beneficed curate, set against the simple priest; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| archidiabolus | arch-devil | pun on archidiaconus (AC so read); no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| proselitus | proselyte | Douay Matt. 23:15; no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| pseudo-officiarius | pseudo-officer | beside the officiarius row; no row. |
| proceres | great men | kept apart from the magnates row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| falsi fratres | false brethren | beside pseudofratres (false friars) in one list; 2 Cor. 11:26, Douay; G note. |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. |
| organum (dei, Cristi) | instrument | the prophets and apostles through whom God speaks; recurs in ch. 2. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. |
| illator | bringer-in | one who brings something in upon others; echoes introducti. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. |
| appetere | crave | kept apart from affectare desire. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| ut est bona | as it is good | the measure of ordered love. |
| irregularis (of a killer) | irregular | the canonical impediment; beside irregularitas; G note. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| solvere Iesum | dissolve Jesus | Douay at 1 John 4:3, kept in the comment; the union row has loose. |
| valencia | worth | of the sects' claims. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| accusacio confusa | indistinct accusation | against a man named. |
| scolaris | scholar | apart from scolasticus the schoolman. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| securissimus (status) | most secure | superlative under the securitas row. |
| promotiva, retractiva | things that move forward, things that draw back | of helps to good and from evil; no row. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| illegius | not a liege | of friars who own another lord; C/T note. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| renuere | reject | as renuendus rejected in De dissensione paparum 573.3. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| clerus intrinsecus / extrinsecus | the clergy within / without | home clergy and that of the curia; the caput intrinsecum row is another sense. |
| canes extrinseci | the dogs without | the curia's agents. |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| profectus (militancium) | progress | what torments Satan; no row. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| pseudodiscipulus | false disciple | beside pseudoclerici. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| pars numeralis | numerical part | an aliquot part in ch. 3, any countable part in ch. 4; C note. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus misticum | mystical body | of any multitude of spirits; the row has only corpus Christi misticum. |
| corpus iuris | the body of law | the legists' phrase as a parallel; no row. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| seductivus (error) | which seduced | adjective of seducere, as fallacias seductivas at 682.5. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| pseudopredicantes | false preachers | no row. |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| nunciative | by way of announcement | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| suffragari (apostolus sanctis) | aid | not intercession; doubtful, C note. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| seductivus | seductive (of the monster); one who leads astray (of the friar) | no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| insolencia, insolens | insolence, insolent | of sins and of mind; no row. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| extollere se, extolli | exalt himself, be lifted up | Douay's lifted up (2 Thess. 2:4, 2 Cor. 11:20) for the passive; beside the extollencia row. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| evacuare (dominacionem) | vacate | the evacuare row (evacuate) is the physician's; echoes 1 Cor. 15:24; C note 07 n. 5. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| gratitudo (religionis Cristi) | gratitude | the row has kindness received; here the pair of ingratitudo; G note. |
| sathan / sathanas | Satan | the adversary, set apart from dyabolus; no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| adiutores (dei) | coadjutors, after 1 Cor. 3:9 (Douay); helpers elsewhere | no row. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| securare | assure | verb beside securus secure; no row. |
| evacuare | evacuate | the physician's term, of the body and of the sects; C note; no row. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| exteri | outsiders | those outside the order who defend it; T note. |
| placide | pleasingly | so as to please; C note. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| virtutes theologicas | the theological virtues | faith, hope and charity; no row. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| anticristivus | antichristian | adjective of the anticristus row. |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| securitas hereditaria | hereditary security | of perpetual endowment against the title of alms. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| monachus | monk | the second sect; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| forisfacere (transitive) | make forfeit | with an object and a dative of the lord; the row has commit forfeiture. |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. |
| seduccio | seduction | of the secular lords; the rows have only seductor and meridiana seduccio. |
| hospicium (of friars) | lodging | the friars' house as seen by those who flock to it; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| irregularitates (plural) | irregularities | canonical bars from orders, by the irregularitas row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| superaltare | portable altar | no row. |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| Hospitalaria (nomen) | the name of the Hospital | the abstract, with a hint of hospitality; note. |
| seminarium (dissensionis) | seed-bed | no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| gentiles consuetudines | pagan customs | by the gentilitas row; Dialogus 26 has heathenism for gentilitas. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| satisfaccionem restituere | restore satisfaction | to king and kingdom; by the satisfaccio row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| virtutes morales | the moral virtues | the cardinal virtues. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| seducere (seduxisti) | seduce | parody of redemisti, Ps. 30:6; no row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| mendicare quod | beg that (a premiss) | pun on begging the question and begging bread; peticio principii has its row. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| elemosinaria libertas | freedom in almsgiving | liberality possible; C note; no row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| iuratores | swearers | those who take God's name superfluously; no row. |
| moraliter | morally | no row but the pair iuste moraliter; untagged. |
| mitigare (love, intellect) | slacken | the mitigacio pene row (mitigation) does not fit a love that grows less; untagged. |
| gratis (offendere) | wantonly | without cause; C note. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| suscitator (bellorum) | stirrer up | no row. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| forum (indulgenciarum) | market | not the court of the forum rows; C note. |
| mercandia (plural) | tradings | by the mercandia row (trading). |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| altrinsecus | on both sides | both the old order and the new are lost; C note. |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| autonomatice / antonomastice | by antonomasia (pre-eminently) | Pilot (*Eccl.* 1.16) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| conversacio | manner of life | "conversation". |
| mendicacio; mendicare; mendicitas | begging; to beg; beggary | Kept apart; *mendicitas* is DR's "beggary" (Prov. 30:8). Ruled 2026-09-28. |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| pseudomonachus | false monk | Kept apart from *pseudofrater* if it appears. |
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
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| pseudoprepositi | false superiors | |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| amerciare; multacio | amerce; fine | Legal terms. |
| monstracio | muster | |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| argumentum ad hominem | argument to the man | |
| pars quantitativa | quantitative part | |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| persona successiva | successive person | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| pseudocardinales | pseudo-cardinals | |
| gracia gratificans | grace that makes pleasing | |
| deputacio | deputation | |
| responsalis | the respondent | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| rectiloqui | those who speak correctly | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| pseudoclerici | false clerics | Cf. *pseudomonachus*. |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| exequie | exequies | |
| liga | league | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| copia / habundancia | plenty / abundance | |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| premium accidentale | accidental reward | |
| venia | forgiveness | Kept apart from *condonacio* "pardon". |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". |
| pseudochristus | false christ | Matt. 24:24 (DR "false Christs"). |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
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
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| Pseudo (as a noun) | the Pseudo | Wyclif's name for the false pope of the eleven conditions (ch. 6). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). |
| pseudopapa | pseudo-pope | Cf. *pseudocardinales*. |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| irregularitas | irregularity | Canonical impediment to orders or office. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| extollencia | exaltation | Self-exaltation of the proud. |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| cultus Dei | worship of God | |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| pastor cesareus | caesarean shepherd | The *papa cesareus* family. |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| vita suffraganea | the suffragan life | |
| interludium | interlude | |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| pseudopontifices | false pontiffs | Cf. *pseudoclerici*. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| dominativa forma | lordly form | After *potestas dominativa*. |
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
| insolubiliter | inextricably | Kept apart from *insolubilia* "insolubles". |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| sentire (the sacrament, the body) | perceive | "sense". As *sensibilis* "perceptible". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| fingere (a miracle) | feign | "imagine". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| evangelisacio | preaching of the gospel | |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). |
| obiectus (noun) | objection | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| mercari | trade | Beside *commercium*. |
| infideliter | faithlessly | |
| famose | in the well-known way | The positive beside *famosius*. |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. |

---

## Chunk 14-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-14-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-14-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "166.36–170.20"
divisions: "cap. 14 (heading 'CAPITULUM DECIMUM QUARTUM.' at 166.0); part 1 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1055 words; 1054 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n173–n177 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 14, part 1: [TITLE]

## ¶1 · 166.36–167.29

> [p. 166] Ut supradicta magis appareant, obicitur tripliciter contra ipsa; nam omnis iusticie complecio potest licite [p. 167] exerceri per clericum; iura civilia et alia humana iura sunt iusta: ergo eorum complecio potest esse iuste executa per clericos, specialiter cum stat clericum habere quantamlibet hereditatem temporalem cum patrimonio Christi. Minor patet ex hoc quod Christus Math. XXII, precepit censum dari Cesari, sed in persona propria solvit didragma ministris Cesaris Math. XVII, 23. Et tercio submisit se gratis Pylato seculari iudici Romani imperii iudicandum Math. XXVI. Unde et ista lege usus est Paulus Act. XVI, 36 nolens exire de carcere, antequam magistratus ipsos iniuste incarcerantes legittime liberassent. Nunciavit, inquit scriba, carceris custos verba hec Paulo, quia miserunt magistratus ut dimittamini. Nunc ergo exeuntes ite in pace. Paulus autem dixit eis: Cesos nos publice, indempnatos, homines Romanos miserunt in carcerem et nunc occulte nos eiciunt. Non ita, sed veniant, et ipsi nos eiciant. Unde cum tutela huius legis vendicavit libertatem civium Romanorum. Nam Act. XXII, 25, postquam Paulus astrictus est loris, dixit centurioni: Si hominem Romanum et indempnatum licet vobis flagellare? et racione huius legis, quia civis Romanus fuit, liberatus est. Unde Act. XXV, 10 secundum iura civilia appellavit: Ad tribunal, inquit, Cesaris sto, ubi oportet me iudicari. Judeis non nocui, sicut tu melius nosti; si enim nocui aut dignum morte aliquid feci, non recuso mori. Si vero nichil est horum, qui hii accusant me, nemo potest me illis dare. Cesarem appello. Cui Festus cum consilio locutus respondit: Cesarem appellasti, ad Cesarem ibis.

[ENGLISH]

## ¶2 · 167.30–167.37

> [p. 167] Unde et approbacionem huius legis cesaree ostendit illud Apostoli Romanorum XIII, 1, dicentis quod principes seculares habent a Deo potestatem, cui obediendum est, sicut docet Petrus, I, Petri II. Unde et Sapiencie VI, 4 alloquitur sapientes reges dominus, quoniam data est vobis potestas a Domino et virtus ab altissimo. Modus vero practisandi hanc potestatem, habetur Deuter. XXI et I Cor. VII, ut patet primo libro, XXIII capitulo

[ENGLISH]

## ¶3 · 167.39–168.14

> [p. 167] Quantum ad istud argumentum patet quod non directe militat contra difficultatem. Nam aliquis est pure [p. 168] clericus et aliquis semiclericus, ut clericus cesareus qui mixtim habet officium clerici et laici cuiusmodi sunt clerici possessionati civiliter. Dicit ergo responsio supradicta quod repugnat legi pure clericum cum isto officio contendere pro temporalibus suis in foro litigioso. Ad quem sensum compositum patet quod falsum assumitur, cum mercari, filios procreare et actus inducentes irregularitatem facere repugnat clerico, que sunt val de licita in laico; nec negandum est sed concedendum, ut patet capitulo tercio partis... habundanciam esse licitam; et sic licet Christiano secundum leges illas bona sua repetere sed licet operi edificare hanc repeticionem, ut dictum est de conquestu, de excommunicacione atque iuratorio.

[ENGLISH]

## ¶4 · 168.15–168.37

> [p. 168] Sunt autem tres condiciones requisite ad iustificacionem persecucionis in temporalibus secundum leges humanas; primo quod persequens observet undique regulas caritatis, et huiusmodi primo oportet quod habeat secundum humanas leges iusticiam ad petitum, et secunda pars adversa tunc deficiat a iure humano quoad dominium vendicati. Preterea condicio maxime neccessaria habet, si est, quatuor condiciones inseparabiliter consequentes: primo retrahit omnem rancorem vel invidiam persecuti; secundo preponit amorem fratris, quem ista persequuntur, sic quod infinitum plus amet correpcionem et vitam virtuosam illius quam totum temporale pro quo sic placitat. Aliter enim non servaret caritatem fraternam. Tercio disponit hominem in se ipso deponendo omnem zelum vel appetitum vindicte et tollendo omnem turbacionem mentis que a cultu divino distraheret vel animam anxiaret; quarto rectificat intencionem persequentis quoad Deum quod principaliter intendat honorem Dei, utilitatem ecclesie, et dimissa affeccione proprietarii intendat et appetat quidlibet appetibile in suo ordine. Possunt autem iste condiciones ex fide demonstrari esse necessarie, quibus debite servatis cessarent, ut estimo, contenciones tam ecclesie quam civiles.

[ENGLISH]

## ¶5 · 168.38–169.14

> [p. 168] Secunda condicio ex hoc evidet quod lex humana nemini suffragatur adiudicando sibi dominium nisi qui secundum titulum illius legis vendicat sibi illud. Si enim [p. 169] non secundum leges humanas haberet placitans iusticiam ad quesitum, quid ad iudicem civilem in causa aliena cognoscere? Si enim quis pure ex titulo iusticie naturalis vel pure ex elemosina condicionata ad debitum Dei servicium, quis quitquam possideat? Nichil autem ad civilem iudicem quoad hoc de isto discutere. Unde clerici seculares vel religiosi possessionati non dominarentur civiliter, non contenderent legittime pro suis possessionibus plus quam fratres; lex enim humana discutit quod sui defensi habent iusticiam civilem, cum de iure nature vel elemosine non statuit Quirinus leges, quod si polliticus oppressum iuvat quoad istos titulos, hoc facit in quantum theologus vel nudus adiutor auctoris nature.

[ENGLISH]

## ¶6 · 169.15–169.27

> [p. 169] Tercia vero condicio ex hoc patet quod regulat racione proprietatis multas partes, secundum singulos simul tempore super eodem civiliter dominari; ergo si pars activa habeat iusticiam civilem ad suum dominabile vendicatum, tunc pars adversa deficit a tali iusticia; et hinc non licet clericis communicantibus eodem dominabili tunc circa idem contendere; ex adverso una communitas contendit contra aliam communitatem racione proprietatis, que est seminarium tocius contencionis civilis. Ideo Hostiensis in principio lecture sue dicit quod iura civilia per Caym introducta sunt et post continuata sunt per generaciones gentilium, ut declaravi III huius, 18 capitulo.

[ENGLISH]

## ¶7 · 169.28–169.37

> [p. 169] His visis conceditur minor argumenti primi, scilicet quod iura civilia sunt iusta, licet sunt a malo. Verumtamen multa sunt vocata iura humana que sunt iniusta, ut ostenditur epistola XXXVII; et specialiter practice talium iurium sunt iniuste; ideo Christus et sui discipuli, quia renuerunt esse proprietarii renuerunt communiter secundum iura humana contendere. Quod autem semiclerici contendunt, hoc est post possessionem proprietatis in ecclesiam introductam et non secundum racionem qua clerici.

[ENGLISH]

## ¶8 · 169.38–170.20

> [p. 169] Quantum ad triplicem confirmacionem a Christo assumptam patet quod concludit duo vera: primum quod [p. 170] stat civiles dominos facere auctoritate Dei iusticie complementum; secundum quod Christus et sui discipuli obedire debent nedum secularibus dominis sed eciam discolis et tyrannis. Sed absit fidelem ignoranter deceptum credere, si Christus et sui discipuli debent iniurias pati a discolis, ergo per idem debent inferre iniurias. Christus et sui discipuli debent sustinere, si quis eos in servitutem redigit, si quis sua devorat, si quis extollitur vendicans tyrannice principatum et si accipit eorum bona ad suscipiendum suam tyrannidem, ymmo si quis eos in faciem cedit; ergo per idem debent fratribus suis inique agendo ministrare conformiter. Nam iuxta Apostolum II. Cor. XI, in paciencia illa est sapiencia et in agencia est pura insipiencia. Et idem non sequitur: Christus et sui discipuli pati debent practicam iuris humani; ergo per idem debent ipsum ius discendo et docendo active practisare. Ille qui novit distinccionem inter accionem et passionem quomodo omnis passio est iusta eciam illata ab racione iniusta, non foret deceptus isto fuco sophistico.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 167: *1,* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 166:
31. sunt twice.
---

p. 167:
21. Cod.: indampnabilem.
24. Cod.: me twice.
30. Cod. appropriacionem. Corr. in margine.
39. Cod.: quod twice.
---
23. Act. XXV, 10—12.

p. 168:
10—11. In cod. perperam: habundacione (limitacione?) esse licite (sic).
14. Cod.: iuratorii.
---

p. 169:
13. Cod.: auctorum.
31. Adde: Augustini (?).
---
24. De Hostiensi, Cf. De Ecclesia pag. 517—519. Serm. I, 257.
27. De Civ. Dom. 1. 18, p. 127.

p. 170:
32. quirine in cod.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 14-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-14-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-14-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "170.21–174.31"
divisions: "cap. 14 (heading 'CAPITULUM DECIMUM QUARTUM.' at 166.0); part 2 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1314 words; 1313 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n177–n181 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 14, part 2: [TITLE]

## ¶1 · 170.21–171.8

> [p. 170] Quantum ad confirmacionem captam ex factis Apostoli vellem quod arguentes per locum a simili attenderent ad causam, ad modum et ad intencionem Apostoli. Nam Act. XVI noluit exire carcerem ex mandato lictorum pro causa triplici: primo quia remansisset in taliter exeuntes accusacio propter exitum illegalem, secundo quia presupposuissent fatue se maiori discrimini quia a minus legalibus hominibus capcioni, et tercio quia magistratus non sic penituissent recognoscentes suam iniuriam. Et conformiter ad secundum actum Apostoli patet quod secundum partem iustam legis quirine mitigavit caritative tortorum iniuriam, quod valde convenit Christi discipulo, cum Christus sepe Judeos ex lege propria confutavit. Ad tercium factum Apostoli appellantis Cesarem patet quod appellacio ab iniuriante ad superiorem iudicem est de lege nature; ideo licet viro ecclesiastico servato modo hanc exequi. Ideo notarent hoc allegantes quod Apostolus hoc non fecit pro lucro temporali vel zelo vindicandi suam iniuriam (ut postea pa tuit in effectu) sed ut prolongaret vitam [p. 171] suam ad honorem Dei et utilitatem ecclesie, non ad evacuandum impetuosas iniurias persequencium; et sic faciendo hoc utique ex caritate creditur in illo opere per instigacionem Sancti Spiritus esse doctus. Sed que similitudo concludendi a simili: ergo per idem licet clerico pro beneficio ecclesiastico vel bono temporali contendere? pensa causam Apostoli et circumstancias sue appellacionis et fac secure similiter.

[ENGLISH]

## ¶2 · 171.9–171.20

> [p. 171] Quantum ad ultimum allegatum de approbacione divina secularium potestatum, quis dubitat quin pro statu vie ad direccionem sponse Christi sit utilis et eius practisacio in rebelles Christi legibus legalis ac meritoria? Ymmo (ut sepe ostendi) secularis potestas est tyriaca specialiter ritualis ad mitigandum superhabundantem insolenciam clericorum. Cognoscat igitur arguens ex iusto opere ad iniustum, per locum ab insufficienti similitudine quomodo Deus principaliter attendit ad modum operis, et tunc pudebit arguere: Si sanctus fecerit istud opus, ergo per idem licet nobis facere opus nature consimilis sine observancia boni modi.

[ENGLISH]

## ¶3 · 171.21–172.15

> [p. 171] Secundo principaliter ad idem arguitur per hoc quod tempore apostolorum ante dotacionem ecclesie commisse sunt multe iniurie intra ecclesiam, quas opportet esse correctas intra ecclesiam et per consequens aput clericos altrinsecus executos. Aliter enim cessaret contra doctrinam Christi, Matth. XVIII, fraterna correpcio et contra doctrinam Apostoli I. Cor. V, 13: Auferte malum de medio vestri. Et I. Thess. V, 14: Rogamus vos fratres, corripite inquietos. Quod autem tempore apostolorum erant huiusmodi pseudoapostoli, patet ex cronicis hystorie scolastice, ymmo et Johannes meminit I. Joh. II, 18: Sicut, inquit, audistis quia antichristus venit, nunc antichristi facti sunt multi. Unde scimus quia novissima hora est. Ex nobis prodierunt set ex nobis non sunt. Tales autem erant heretici tempore Johannis Evangeliste Ebyon et Cheriptus et tempore Apostoli Alexander. Unde I. Joh. IV, 3: Omnis spiritus qui solvit Jesum, ex Deo non est, et hic est antichristus de quo audistis quoniam venit. Et II. Joh. 7: Multi seductores exierunt qui [p. 172] non confitentur Jesum Christum. Sentencia enim apostolorum fuit quod omnes nomine Christiani qui non confitentur regulam quam Christus in evangelio docuit non esse ad literam observandam sunt pseudoapostoli et antichristi, de quibus nimis multi hodie sunt in mundo. De illis loquitur Apostolus II. Cor. XI, 26: Periculum, inquit, in falsis fratribus; de quorum numero fuit Alexander erarius qui multa mala ostendit Apostolo, ut II. Thim. IV, 14: Reddet, inquit Apostolus, ei secundum opera eius quem tu devita, valde enim restitit verbis meis. Oportet ergo in ecclesia fratres constitui, ut proporcionaliter iudicent ad delictum fratres suos, sicut ostendit Apostolus I. Corinth. V, 12. Nunc, inquit, de hiis qui intus sunt iudicatis; nam eos qui foris sunt Deus iudicabit.

[ENGLISH]

## ¶4 · 172.16–173.17

> [p. 172] Pro responsione ad istam racionem oportet notare tria; primo quod ecclesia habet intra se ex lege scripture ius per se sufficiens ad sedandum omnem defectum intra ecclesiam, ut patet ex sufficiencia legis Christi XLI et XLIV capitulis tercii libri declarata. Secundo notandum est quod iudex vel iudicium quoddam est speculativum, quoddam practicum. Speculativum non est nisi actus racionis, qui est sentenciam speculantem discernere. Iudicium vero practicum est sentenciam practizabilem in ordine ad opus discernere; et fit utrumque tam bene quam male. Unde I. Corinth. II, 15: Spiritualis iudicat omnia; et male, ut I. Corinth. IV, 3: Michi autem pro minimo est ut a vobis iudicer. Bene autem fit iudicium practicum, ut I. Cor. V, 3—5: Jam iudicavi prius eum qui sic operatus est in virtute domini nostri Jesu Christi tradere huiusmodi hominem Sathane in interitum carnis, ut spiritus salvus fiat. Omne autem tale iudicium fuit auctoritate ecclesie, quia Joh. V, 22 dicit Christus quod pater omne iudicium dedit filio; et variantur talia iudicia secundum varietates legum ipsa exemplancium: Male autem fit tale iudicium, ut patet Act. XXIII 2 de principe sacerdotum Anania precipiente astantibus os Pauli percutere. Et [p. 173] sequitur: Tu sedens iudicas me secundum legem et contra legem iubes me percuti. Sed iudiciorum practicorum aliquod est seculare, aliquod spirituale et aliquod mixtim. Seculare quo primo iudicatur de iusto vel iniusto circa bonum temporale, cuiusmodi sunt bona fortune vel nature. Spirituale vero iudicium est, quo primo iudicatur de vicio vel virtute private vel publice, de quo I. Cor. V. Et mixtim Tit. I, 5: Reliqui te Crete ut ea que desunt corrigas et constituas per civitates presbiteros; sicut et ego disposui tibi. Cum autem oportet esse episcopos hospitales (ut ibi dicit Apostolus), patet quod adiudicat eos recipere temporalia a subditis ad divinum ministerium peragendum. I. ad Thym. V, 17 scribitur: Qui bene presunt presbiteri duplici honore digni habeantur, maxime qui laborant in verbo et doctrina. Dicit enim scriptura: Non infrenabis os bovi trituranti, et: Dignus est mercenarius mercede sua.

[ENGLISH]

## ¶5 · 173.18–173.32

> [p. 173] Istis premissis dico tercio cum Apostolo I. Corinth. VI, 19 quod necesse est esse in corpore Christi mistico membra sufficiencia ad eius regimen secundum iudiciariam potestatem iuxta legem scripture. Aliter enim corpus Christi foret imperfeccius quoad istud quam corpus bestie cui deputate sunt leges et organa ad regendum se ipsum sine iuvamine inferioris bestie. Quantum vero ad privatum iudicium spirituale dicit Christus generaliter suis discipulis: Quecunque ligaveritis super terra, erunt ligata et in celis et queque solveritis super terram erunt soluta et in celis Math. XVIII, 18. Et quantum ad publicum spirituale iudicium, patet ex lege correpcionis fraterne quomodo est sufficiens intra ecclesiam, ut patet Matth. XVIII, et tangitur, tercio huius IV et XLIV capitulis.

[ENGLISH]

## ¶6 · 173.33–174.31

> [p. 173] Quoad iudicium seculare patet quod ecclesia infra se ipsam est sufficiens quoad illud. Unde tempore Apostoli exorbitarunt Corinthi querentes iudicium in talibus ab infidelibus, in quibus habundarunt gentiliter iura civilia l. Corinth. VI, 5 scribitur: Ad verecundiam vestram dico: sic non est inter vos sapiens quisquam qui possit iudicare inter fratrem et fratrem suum? sed frater cum fratre in iudicio contendit et hoc aput infideles. Secundo probat irracionabilitatem talis vage exaccionis [p. 174] ex hoc quod cecitas est audere iudicari aput iniquos et non aput sanctos, cum primi cicius declinarent ad iniusticiam, deprimendo pauperes pro munere, et deficiente eis in lege inculpabili tardabunt facere iusticie complementum; quorum omnium opposita contingerent aput sanctos. Nec valet dicere quod sancti non sunt digni iudicare de talibus ex hoc quod gentiles qui foris sunt in facie sunt solempnes. An, inquit, nescitis quoniam sancti de hoc mundo iudicabunt, quomodo ergo indigni estis, ut de bonis fortune minime iudicetis. Sancti enim erunt supremi iudicis assessores in die iudicii, patet Math. XIX: Amen dico vobis quod vos qui secuti estis me in regeneracione, cum sederit filius hominis in sede maiestatis sue sedebitis super sedes iudicantes duodecim tribus Israel. Perfeccius ergo est iudicare tam solempniter iteratam generacionem infidelium finali iudicio quam iudicare caduca temporalia iudicio temporali. Ymmo (si bene perspicimus) exemplo fidei sanctorum et testimonio carencie operum misericordie Christianis prescitis tam gentes perfide quam Christiani impii in finali iudicio dampnabuntur. Patet Math. XXV. Secunda racio Apostoli sic formatur: Nescitis quoniam angelos iudicabimus, quanto magis secularia? Sponsa enim Christi approbabit sentenciam sponse sue, contestando diligenciam bonorum angelorum et nequiciam malorum, tam quoad insultacionem invidam quam quoad eorum victoriam, et sic utrobique quantum ad restribucionem accidentalem iudicabit sponsa Christi utrosque angelos. Sed, rogo, considera per quam legem? indubie pure per legem scripture que si sit sufficiens ad ardua multo evidencius sufficit ad minima.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 170:
32. quirine in cod.
---

p. 171:
31. Cod.: historiace; ib. Cod.: ymmo te Johannis.
36. Cod.: Alexandri.
41. Cod.: Joh. III.
---
31. Petri Comestoris Historia Ecclesiastica. In Act. Apost. Cap. XIII, LXVI.

p. 172:
3. Cod.: continentur.
8. Cod.: multa mala di apostolo.
22. In marg.: Speculativum. Practicum.
24. In marg.: Iudicium multiplex.
---
20. De Civ. Dom. I, pp. 323 seqq., 394 seqq.

p. 173:
20. Cod.: iudiciaria.
---
1. Act. XXIII, 3.

p. 174:
14. Cod.: Perfectus. Corr. in marg.
---
9. The passage is not strictly a quotation.
22. I. Cor. VI, 3.
40. I. Cor. VI, 4.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 171: malum de medio vestri. | Rogamus vos fratres, corripite inquietos. | audistis quia antichristus venit, nunc antichristi facti sunt multi. Unde scimus quio novissima hora est. Ex nobis prodierunt set ex nobis non | Omnis spiritus qui solvit Jesum, ex Deo non est, et hic est antichristus de quo audistis quoniam venit. | Multi seductores exierunt qui
p. 172: in falsis fratribus; | ei secundum opera eius quem tu devita, valde enim restitit | verbis meis. | de hiis qui intus sunt iudicatis; nam eos qui foris sunt Deus iudicabit. lD | Spiritualis iudicat omnia; | Michi autem pro minimo est ut a vobis iudicer. | Jam iudicavi prius eum qui sic operatus est in virtute do- | mini nostri Jesu Christi tradere huiusmodi hominem Sathane in interitum carnis, ut spiritus salvus fiat. | pater omne iudicium dedit filio;
p. 173: Tu sedens iudicas me secundum legem et contra legem iubes me percuti. | Reliqui te Crete ut ea que desunt corrigas et constituas per civitates presbiteros; | sicut et ego disposui tibi. | Qiii bene presunt presbiteri duplici honore digni | habeantur, maxime qui laborant in verbo et doctrina. Dicit enim scriptura: Non infrenabis os bovi trituranti, et: Dignus est mercenarius mercede sua. | Qiiecunque ligaveritis super terra, erunt ligata et in celis et queque solveritis super terram erunt soluta et in celis | Ad verecundiam vestram dico: sic non est inter vos sapiens quisquam qui possit iudicare inter fratrem et fratrem suum ? sed frater | cum fratre in iudicio contendit et hoc aput infideles.
p. 174: nescitis quoniam sancti de hoc mundo iudicabunt, quomodo ergo indigni estis, ut de bonis fortune minime iudicetis. | Amen dico vobis quod vos qui secuti estis me in regeneracione, cum sederit Jilius hominis in sede maiestatis sue sedebitis super sedes iudicantes duodecim tribus Israel. | Nescitis quoniam angelos iudicabimus, quanto magis secularia? | iudicia, secularia si habueritis, contemptibiles qui sunt in ecclesia, illos4°
```

---

## Chunk 14-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-14-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-14-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "174.32–178.34"
divisions: "cap. 14 (heading 'CAPITULUM DECIMUM QUARTUM.' at 166.0); part 3 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1147 words; 1147 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n181–n185 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 14, part 3: [TITLE]

## ¶1 · 174.32–175.14

> [p. 174] Ex istis formetur hec racio: Stultum est ecclesiam iudicari per exteros, cum iudicandus possit melius iudicari per intrinsecos sed membra ecclesie possunt apcius iudicari seculariter per suos intrinsecos quam suos extrinsecos; ideo per istos sunt taliter iudicanda. Sed cum ecclesia habet membra disparia, ideo determinat Apostolus que membra ecclesie debent occupari circa talia iudicia. Secularia, inquit, iudicia, secularia si habueritis, contemptibiles qui sunt in ecclesia, illos [p. 175] constituite ad iudicandum; contemptibiles, id est, inferiores active vite deditos, non contemplacioni et predicacioni verbi Dei. Sed quia glossa communis dat inter alios sensum yronicum, quasi intenderet Apostolus non constituendum tales ad iudicandum, ideo videndum est de illo sensu. Scribit enim Augustinus in libello De Opere Monachorum VIII capitulo: Sapientes qui in locis consistebant fideles et sanctos non qui hac atque hac propter evangelium discurrebant talium negociorum examinatores esse voluit. Unde nusquam de illo scriptum est quod aliquando talibus vacaverit a quibus nos excusare non possimus, etsi contemptibiles simus, quia et hos collocari voluit, si sapientes defuissent pocius quam ut negocia Christianorum differentur in forum.

[ENGLISH]

## ¶2 · 175.15–176.31

> [p. 175] Ecce iste sanctus vult quod abiectissimi iudices ecclesie iudicarent secundum legem Christi de talibus antequam ad humanum litigium. Unde Gregorius I. Pastoralium XVIII capitulo ecclesie rectoribus et vacandi studia precipit et consulendi remedia ostendit dicens: Secularia negocia et cetera, ut illi videlicet dispensacionibus terrenis inserviant quos dona spiritualia non exornant, ac si apercius dicat quia penetrare intima nequeunt saltem necessaria foris operentur. Item, XIX Moralium super primo Job: Causam quam nesciebam diligentissime investigabam scribit Gregorius; sic Apostolus dicit contemptibiles qui sunt in ecclesia intus constituite ad iudicandum; auditores etenim suos ad veritatem sapiencie ad linguarum genera, ad prophecie quoque indaganda misteria succendebat, dicens: Emulamini spiritualia magis ut prophetetis. Sed quia spiritualia dona omnino non caperent, si eos terrena negocia depressissent, longe ante premisit, dicens contemptibiles ecclesie constituite ad iudicandum negocia secularia, ac si aperte dicat: Qui minoris meriti sunt in ecclesia et nullis magnorum donorum virtutibus pollent illi de terrenis negociis iudicent, quatenus per quos magna nequeunt bona minora suppleantur. Quos et contemptibiles nominat et [p. 176] tamen sapientes vocat cum dicit: Sic non est sapiens quisquam inter vos qui possit iudicare inter fratrem suum? Qua ex re colligitur nisi ut hii terrenas causas examinent qui exterarum rerum sapienciam perceperunt. Qui autem spiritualibus bonis ditati sunt, profecto non debent terrenis negociis implicari, ut dum coguntur inferiora bona disponere, exercitati valent bonis superioribus deservire. Sed curandum magnopere ut hii qui donis spiritualibus emicant nequaquam proximorum infirmancium negocia funditus deserant, sed hec aliis quibus dignum est tractanda committant. Et quia posset contingere quod desint activi qui fideliter prosequantur iusticiam, ideo sequitur in textu Gregorii: Sciendum, inquit, est quod cum desint qui proximorum causis exterioribus deserviant, debent hii quoque qui spiritualibus donis sunt pleni eorum infirmitati condescendere terrenisque eorum neccessitatibus, in quantum decenter valent, caritatis condescencioni servire. Ex ista sentencia huius pape sanctissimi et doctoris patet si diligenter attendimus quod nullius clerici vel speculativi est seculares causas discutere, nisi deficiente activo iudice qui fideliter istis causis attenderet. Et patet quam monstruosum et detestabile est in ecclesia Dei superiores ut papas, cardinales, episcopos et archidiaconos colligere sibi titulo iurisdiccionis dominative omnes causas seculares suorum subditorum gracia questus et libidinis dominandi, pretermissa contemplacione que eis directe competeret cum ministerio seminis verbi Dei; hoc enim nichil aliud videtur quam convertendo pastores in lupos, speculatores in mendicos cecos et canes non latrantes in violosos pre cibi pinguedine vincientes ad subversionem ecclesie sancte Dei.

[ENGLISH]

## ¶3 · 176.32–177.8

> [p. 176] Redeundo ergo ad textum Apostoli patet quod non yronice sed pertinenti assercione directe docet quomodo inferiores, quos more suo vocat vasa contemptibilia in domo Domini, debent pro discussione causarum secularium materiam deservire. Nec video quid moveret ad intelligendum istud yronice ad sensum contrarium nisi per idem quelibet pars scripture subverti poterit fingendo quod sentit sentenciam contrariam secundum quem [p. 177] littera sonat, specialiter cum processus Apostoli et alie scripture et vite sanctorum cum scriptis eorum que nobis reliquerant sonant directe in istam sentenciam. Nam Christus reliquit tale iudicium sicut omnes sui apostoli. Ymmo Act. VI, 2 crescente numero discipulorum dixerunt quod non est equum eos ministrare mensis et delinquere verbum Dei; quod tamen ministerium conversacioni apostolice est plus consonum.

[ENGLISH]

## ¶4 · 177.9–177.18

> [p. 177] Sed triplex evidencia potest fingi: primo quod Apostolus vocat eos sapientes, quod non competit activis mundi prudentibus. Sed ad istud respondit beatus Gregorius, ubi supra, dicens quod scriptura vocat activos sapientes qui bonis exterioribus sic Deum sapiunt quod non pro muneribus vel bonis possibilibus subverterent iudicium iniusticiam perpetrando. Ego autem reor quod Apostolus ideo vocat tales iudices sapientes, quia intendit quod secundum legem scripture, que est sapiencia et non secundum honorem, que est stulticia aput Deum, debeant iudicare.

[ENGLISH]

## ¶5 · 177.19–177.33

> [p. 177] Secunda evidencia est quod videmus seculares iudices maxime habundantes bonis maxime splendidos et famosos; quomodo ergo forent contemptibiles? Sed ista est ceca obieccio, cum mundo gloriosissimi sunt Deo odibiles et qui videntur esse maximi in facie ecclesie, sunt aput Deum inferiores, ut membra contemptibilia humani corporis sumptuosius, copiosius et diligencius teguntur quam facies vel oculus que sunt membra nobilia. Unde apostoli qui sunt oculi columbini ecclesie, ut patet Cant. I, 14, fuerunt a temporalibus maxime denudati. Apostolus ergo loquitur de iudicio divino: qui humiliores et ministrativiores matris ecclesie vocat maiores; nec forent huiusmodi iudices in tanto precio propter cecam preponderanciam temporalium super spiritualia, ut patet I. Corinth. XII.

[ENGLISH]

## ¶6 · 177.34–177.37

> [p. 177] Secundo obicitur per hoc quod solum illius est causas discernere qui habet potestatem ad hoc, cuiusmodi sunt solum superiores habentes iurisdicionem in subditis. Sapienciores enim melius iudicarent.

[ENGLISH]

## ¶7 · 178.1–178.8

> [p. 178] Ad istud dicitur quod omnis iurisdicio est iurisdicio ecclesie et per consequens Christi qui est caput ecclesie. Unde superiores ecclesie abutuntur sua potestate nisi committant causas tales inferioribus si sint ydonei, ipsis superioribus ministeriis occupatis. Quod si propter questum vel libidinem dominandi hec faciunt, meruerunt dampnacionem, decidentes a potestate iuridica et ab ordine christiano, et patet sicut ad secundum.

[ENGLISH]

## ¶8 · 178.9–178.19

> [p. 178] Tercio principaliter arguitur per hoc, quod post dotacionem ecclesie seminate sunt multe iniurie reciproce de possessionibus clericorum, sed sponsus ecclesie non permittit in membris sponse sue iniurias nisi quas vult ad intra pacificari intra ecclesiam. Cum ergo non licet nisi clericis iudicare clericos, videtur quod necesse est clericos iura concedere ad regulandum clericos et per consequens licet clericis in foro ecclesiastico secundum iura papalia sua repetere; quod forum cum sit satis contenciosum ac seculare, sequitur oppositum sentencie supradicte.

[ENGLISH]

## ¶9 · 178.20–178.34

> [p. 178] Ad istud tercium argumentum de iure canonico quod videtur quasi autonomatice ius ecclesie, dicitur primo quod ipsum et specialiter post dotacionem ecclesie est licitum, ymmo necessarium. Sed ut patet ex ultimo capitulo huius tercii libri non valet nisi fundet ius evangelicum. Unde si quodcunque ius humanum fundatur et elicitur ex scriptura, si docet et ampliat legem caritatis fraterne et tercio si promovet ad doctrinam, disciplinam et practicam legis Christi, tunc est lex laudabilis; et si ab aliquo istorum defuerit, declinans ad oppositum, est iniqua. Et sic ecclesiastici reccius dicunt ius canonicum ex evangelio explicantes quam ius novum fundantes, sicut sunt evangelice multe leges laudabiles in decretis et decretalibus, ut patet decem primis capitulis huius libri.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference 10. 1. Cor. VI, 5. (177.37).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 174:
14. Cod.: Perfectus. Corr. in marg.
---
9. The passage is not strictly a quotation.
22. I. Cor. VI, 3.
40. I. Cor. VI, 4.

p. 175:
8. Cod.: sancti; ib. Cod.: non communi.
---
7. St. Augustini Opp. tom. VI. Non cap. VIII sed. XXIX, pag. 409.
17. St. Gregorii Regulae Pastoralis sec. pars, cap. VII, p. 26.
24. Moralium lib. XIX, cap. XLVI, pap. 626. I. Cor. VI, 4.
29. I. Cor. XIV, 1.

p. 176:
---
3. I. Cor. VI, 5.
13. Mor. XIX, cap. XLV, p. 627.

p. 177:
19. Secunda. In Cod.: altera. Corr. in marg.
20. Cod.: splendidis et famosis.
---
10. 1. Cor. VI, 5.

p. 178:
1. In marg.: Jus humanum de quanto valet. Nota diligenter.
---
24. De civ. Dom. I, cap. XLIV, pp. 394—399.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 174: nescitis quoniam sancti de hoc mundo iudicabunt, quomodo ergo indigni estis, ut de bonis fortune minime iudicetis. | Amen dico vobis quod vos qui secuti estis me in regeneracione, cum sederit Jilius hominis in sede maiestatis sue sedebitis super sedes iudicantes duodecim tribus Israel. | Nescitis quoniam angelos iudicabimus, quanto magis secularia? | iudicia, secularia si habueritis, contemptibiles qui sunt in ecclesia, illos4°
p. 175: constituite ad iudicandum; | Sapientes qui in locis con- | sistebant fideles et sanctos non qui hac atque hac propter evangelium discurrebant talium negociorum examinatores \oesse voluit. Unde nusquam de illo scriptum est quod aliquando talibus vacaverit a quibus nos excusare non possimus, etsi contemptibiles simus, quia et hos collocari voluit } si sapientes defuissent pocius quam ut negocia Christianorum differentur in forum. | Secularia negocia | Causam quam nesciei^bam diligentissime investigabam | sic Apostolus | contemptibiles qui sunt in ecclesia intus constituite ad iudicandum | etenim suos ad veritatem sapiencie ad linguarum genera, ad prophecie quoque indaganda misteria succendebat, dicens: Emula- 3o mini spiritualia magis ut prophetetis. Sed quia spiritualia dona omnino non caperent, si eos terrena negocia depressissent, longe ante premisit, dicens contemptibiles ecclesie constituite ad iudicandum negocia secularia, ac si aperte | dicat: Qiii minoris | meriti sunt in ecclesia et nullis | magnorum donorum virtutibus pollent illi de terrenis negociis iudicent, quatenus per quos magna nequeunt bona minora suppleantur. Qiios et contemptibiles nominat et
p. 176: tamen sapientes vocat cum dicit: Sic non est sapiens quisquam inter vos qui possit iudicare inter fratrem suum? Qiia ex re colligitur nisi ut hii terrenas causas examinent qui exterarum rerum sapienciam perceperunt. Qui autem spiritualibus bonis ditati sunt, profecto non debent ter- | renis negociis implicari, ut dum coguntur inferiora bona disponere, exercitati valent bonis superioribus deservire. Sed curandum magnopere ut hii qui donis spiritualibus emicant nequaquam proximorum infirmancium negocia funditus deserant, sed hec aliis quibus dignum est trac- | tanda committant. | est quod cum desint qui proximorum causis exterioribus deserviant, debent hii quoque qui spiritualibus donis sunt pleni eorum infirmi- | tati condescendere terrenisque eorum neccessitatibus, in quantum decenter valent, caritatis condescencioni servire. | vasa contemptibilia
p. 177: quod non est equum eos ministrare mensis et delinquere verbum Dei; | scriptura vocal activos sapientes qui bonis exterioribus sic Deum sapiunt quod non pro muneribus vel bonis possibilibus subverterent iudicium | iniusticiam perpetrando. | oculi columbini
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **14-a** (pp. 166–170): none
- **14-b** (pp. 170–174): p. 173 *l.*
- **14-c** (pp. 174–178): none
