# Translation brief: civ-dom-2 13-c–13-f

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-13-c.md chunks/civ-dom-2/wyc-civ-dom-2-13-d.md chunks/civ-dom-2/wyc-civ-dom-2-13-e.md chunks/civ-dom-2/wyc-civ-dom-2-13-f.md` once and fix what it reports.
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

## Glossary (the 1502 rows these chunks use; the full file is GLOSSARY.md)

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
| viator | wayfarer | One still on the road, not yet in the homeland. Loserth: "a traveller on earth". Pilot. |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | |
| prepositura | office of superior | The abstract beside *prepositi*. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| exempcio | exemption | |
| uxoratus | married | Ruled 2026-10-02. |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| tegumentum | covering | The sacrament as the body's sign or covering. |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| canoniste | canonists | Beside *decretiste* "decretists". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| in circulo (of the host) | in a round | The round form of the host. |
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
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| beneficium ecclesiasticum | ecclesiastical benefice | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| commercium; commercari | trade; to trade | |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). |
| religiosi | the religious | Members of the orders. |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| plenitudo potestatis | plenitude of power | The canonists' term for papal power. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| contribules | countrymen | Lev. 25:17 (DR). |
| franchisia | franchise | |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| epikeya | epikeia | Equity in applying a law to place and time; kept as the term. |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. |
| scandalizari | be scandalized | The passive; the active row stands. |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| dives in Deum / dives in mundum | rich toward God / rich toward the world | Luke 12:21. |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| sompnus / sompnium | sleep / dream | Kept apart. |
| trabea | robe of state | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| abdicare / abdicabilis / abdicacio | abdicate / abdicable / abdication | the mark of civil lordship against natural; keep apart from alienare and extraneare (ruled "estrange"). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| lex caritatis | the law of charity | recurring; no row yet. |
| appreciari / appreciacio | value / valuing | setting a price on laws; not "appreciate". |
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
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| redarguere | to refute | T. p. 365. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| aggregative | aggregatively | The church taken as an aggregate of its members. |
| citra Christum | short of Christ | As *citra fidem*. |
| color (*non est color*) | colour (a plausible ground) | The period sense, as in "colour of title"; never "pretext". A **C** note at the first occurrence in each chunk. |
| fucus | disguise; pretence | CONTEXTUAL. "Disguise" of hypocrisy, its recurring use (*Eccl.* 51.23, 53.24). "Pretence" of a specious argument (*ex isto fuco concluditur*, *Pot. pape* 12-f). Ruled 2026-10-02; merged with the *Pot. pape* row 2026-10-12. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| ingratitudo | ingratitude | Toward a person. |
| colorare | give colour to | The verb beside *color*. |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| laureola | aureole | The theologians' special crown (of virgins, martyrs, doctors). Ruled 2026-10-02. |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| compossibilis | compossible | |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. |
| sancti | the saints | The fathers. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| humiliacio | humbling | |
| regnacio | reigning | |
| humanitus | humanly | |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| pars discretiva | discrete part | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| Doctor Subtilis | the Subtle Doctor | Scotus. |
| quantus | quantified | The adjective beside *quantitas*. |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). |
| peccabilis | able to sin | |
| passionatus | subject to passion | |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| accidentatus | subject to accidents | |
| passibilis | passible | |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| redarguere / redargucio | refute / refutation | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| accidens | accident | The category; *accidit* "befalls". |
| habitacio | habitation | |
| figura / figuratum | figure / thing figured | |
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
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| beatificabilitas | beatifiability | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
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
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| mixtim (bare) | in a mixed way | Beside *predicacio mixtim*. |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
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
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| organisare | form (sounds) with the organs | Of speech. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| figuracio | figuration | Beside *figura / figurare*. |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| actuacio | actuation | Of a form actuating matter. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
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

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| ingratus | displeasing (to God) | *Ingratus deo*: unpleasing to God. "Ungrateful" only where a person is ungrateful to someone. |
| vinculum (civile / ewangelicum) | bond | the third of Wyclif's marks distinguishing civil from evangelical lordship (title, office, bond). |
| mixtim dominantes | those exercising lordship in a mixed way | the greater part of the church, civil and evangelical at once; the mixtim (bare) row covers the adverb. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| thezaurizare | lay up in store; lay up treasure | Douay–Rheims in 1 Tim. 6:19 and Matt. 6:20. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| thezaurarius | treasurer | beside the ruled custos custodian. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| inpertinens | irrelevant | recurring in the argument on succession and dignity. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. |
| animacio | animation | the giving of animal life in generation. |
| Beghardi | Beghards | the heretical sect named by Poole's note; proper name, not translated. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| legifer | lawgiver | Christ as lawgiver; recurs in the law-of-Christ argument. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| primi gradus fructus | first degrees of fruits (first-fruits) | the annates; C note, print possibly corrupt. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| addicere / addicio (addictio) | consign / consigning (to servitude) | Poole's adicio for cod. addicio; the assigning of a man to servitude, not addition. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| fucus (sophisticus) | → *fucus sophisticus*, sophistical pretence | One ruling: the wave-23 "disguise" is superseded (coordinator, stage 9, 2026-11-24); chunks so rendered are brought into line in the stage-9 apply. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| deobligare | release from the obligation | the creature cannot be released from the duty to serve God; no row. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| adinvenciones hominum | the contrivances of men | human additions profiting per accidens; beside the ruled adinvencio Quirina. |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| inpeccabilitas | impeccability | noun of inpeccabilis (unable to sin); no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| obtemperare | comply with | kept apart from obedire (obey). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| redarguere (of persons) | rebuke | the row gives refute (of arguments); Grosseteste rebuking the friars is not a refutation. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| ficticie | by a fiction | second-hand marginal adverb, sense uncertain. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| occidui (nos) | we westerners | the Latin church against the Greeks. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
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
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| parvipensio | slighting | making little of (the dignity of the order). |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| infamia | ill fame | the noun beside the fama row (infamis disreputable); kept apart from diffamacio ill repute. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| presentacio / presentare | presentation / present | to a benefice. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| primi fructus | first fruits | annates. |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| castrum spirituale | spiritual castle | the parish in the kingdom's defence. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| in neutris | in neutral things | things neither commanded nor forbidden by God. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. |
| dotator | endower | the agent of dotacio endowment. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| circumpalpitare | flutter about | of seduced seculars. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| precepta neutra | neutral precepts | under the in neutris row. |
| distencio atque intencio | extent and intent | the play on two nouns of tendere. |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| strictitudo | strictness | the founders' particular austerities. |
| subtilizacio | refinement | beside variacio, the added rites. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| mendici validi | sturdy beggars | the able-bodied beggars of the statutes; untagged. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| palliator | cloaker | by the palliacio row. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| figuracio | figuration | Augustine's per figuracionem, beside figura. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| sanguisuga | horseleech | Douay, Prov. 30:15. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| figurancia | figuring | the act of figuring, kept apart from figura (its row) and figuracio (its row). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| vacuum | void | the physics term; plenum kept for plenum. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| inopinabilis | unthinkable | with hereticum, of a consequence. |
| quinarium | the five | the five signings of the cross over hostiam puram … in the canon. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| solucio declarativa | declarative solution | beside the solucio row (resolution). |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| duodena | dozen | the twelve witnesses. |
| percuntacio | question | Arnulf's five questions. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| sculptile (printed sculptite) | graven thing | the idol, C's reading. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| novitas (privata) | novelty | the founders' and Peter's private novelties. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| mendicancia | mendicancy | the beggar's condition, kept apart from mendicacio begging and mendicitas beggary. |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| oculus simplex / oculo simplici | a single eye / with a single eye | Matt. 6:22 Douay; the condition of a lawful taking-away. |
| oculus proprietarius | the proprietary eye | set against the single eye; by the proprietarius row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| regimina palliata | cloaked regimens | physician's regimen; regimen keeps its row (rule) elsewhere. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| actus neutri | neutral acts | under the neutra / in neutris rows; tagged neutra. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| status innocencie | the state of innocence | recurring; untagged. |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| status viandi | the state of wayfaring | beside status vie and viantes; the state of those on the way. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| mixtim (of rich and poor, *Civ. dom.* III) | mixedly | the third way of saying rich and poor. Elsewhere the mixtim (bare) row, "in a mixed way". |
| paupertas habitualis | habitual poverty | the five degrees. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| inopia | destitution | the noun of inops (destitute, its row); no row. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| paupertas vie | the poverty of the way | poverty in the state of wayfaring, against perfect poverty in patria; via/patria rows. |
| renunciacio evangelica | evangelical renunciation | beside abdicacio; no row. |
| strictitudo (penalis) | strictness | already ruled as strictitudo usus strictness of use; extend to strictitudo alone. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| sculptura / sculpcio (vestium) | cut | the fashioning of a garment (the editor's margin: strangeness of cut); never sculpture. |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| curiositas superflua | superfluous curiosity | the civil lord's venial sin. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| satagere | busy oneself | toward evangelical poverty. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| subministratorie | as under-ministers | beside the ministratorie / administratorie rows; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| cassacio | quashing | cassacio elacionis, the quashing of the disciples' elation; no row. |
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
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| caristia | dearth | against fertilitas and copia. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| philosophi morales | the moral philosophers | here the civil jurists. |
| fama (rumour) | report | fama sinistra in Gregory VII; the row's reputation does not fit a rumour; CONTEXTUAL sense wanted. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| litigare; litigiosa negocia | go to law; litigious business | the litigation of clerics. |
| placitum | plea, pleading | the noun beside the placitare row. |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| castrimargia | gluttony of the belly | Greek gastrimargia, kept apart from gula (gluttony) in the same sentence. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| mendicus validus | sturdy beggar | the able-bodied beggar; the possessioner cleric set beside him. |
| abnuere / abnuicio | disown / disowning | renouncing temporal goods held; kept apart from abrenunciare renounce. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| futuricio | being future | the pair of the pretericio row (being past). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. |
| dispensarius | the one dispensed | the person a dispensation releases. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| victularius | victualler | one who deals in food; no row. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| egencia | need | the noun of egenus needy (Egenus dicit in actu egenciam). |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| libri laycorum | the books of laymen | pictures as laymen's books (Gregory); kept literal. |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| laboricium mechanicum | mechanical labour | beside the laboricium row. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| duplices legiste | double legists | after vir duplex a double man. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| iurisdiccio civiliter coactiva | civilly coactive jurisdiction | beside the potestas civiliter coactiva row. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| primi fructus | first fruits | annates; the payment refused for an undue end. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| inpossessionatus | possessioned (in- intensive, put in possession) | the second fox is the endowed clergy; not privative, cf. the inpropriare row. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| cum paribus | other things being equal | the cum istis paribus row without istis. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| mendicitas (Dei mendicus) | beggary; God's beggar | the mendicitas row holds; Dei mendicus untagged as a phrase. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| eroycus | heroic | Aristotle's heroic virtue (Eth. VII.1); the clergy's mark, recurs; untagged. |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). |
| ceteris paribus | other things being equal | the rows hold cum paribus / cum istis paribus only. |
| inpertinens (nobis) | does not belong to us | the irrelevant row does not fit forgiveness that is God's. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| predonice | as robbers do | adverb of predo (robber). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| potencia indebilitabilis | a power that cannot be weakened | Aristotle, De anima III. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| inperticio / inpertiri | imparting / impart | the distribution of goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| verbum ociosum / ocium | idle word / idleness | Matt. 12:36 and Bernard's play on ocium. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| volitiva potencia | volitive power | the will as power. |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| ociositas | idling | kept apart from ocium idleness (its row) in the same sentence. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| delictum | offence | Douay's word at Rom. 5:18. |
| privacio | privation | scholastic term; carencia stays lack. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| deesse (peccati) | lacking-being | Grosseteste's first being of sin, against esse primum / secundum; Latin given once in brackets. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| pes superbie | the foot of pride | Ps. 35:12 Douay, carried into Wyclif's prose. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| recreacio | re-creation | redemption as a second creation, beside creacio. |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| factibilitas | makeability | beside faccio. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| citra condignum | short of the condign | the schoolmen's formula for God's punishing. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| pompa (exequiarum, seculi, gentilis) | pomp | the pompa row (boasting) does not fit a funeral's pomp; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| purgatorium | purgatory | no row. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| thezaurus ecclesie | the treasury of the church | the merit of the church as a common treasury; no row. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| vulpecula | little fox | Song 2:15, as 15-a and 20-a render it; no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| abdicator | renouncer | agent noun of abdicare; abdicator is not natural English. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| dominium capitale fructiferum | a fruitful chief lordship | the king's reserved title that still yields. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| arbitrium (suum) | decision | not liberum arbitrium free choice. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| cassare (dotacionem) | quash | verb of the ruled cassacio. |
| in dominico | in demesne | held in one's own hands. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| purgative / invasive | by way of purging / by way of attack | the two defences against a charge of heresy. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| inductivus (in heresim) | leading into | beside seductivus, leading astray into. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| prima veritas | the first truth | of Christ. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| castigamen | chastisement | with castigacio. |
| clerici duplices | double clerics | beside duplices legiste. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| purgacio (in capitulo, sinodo) | purgation | canonical purgation. |
| fortificacio (racionis) | strengthening | of an argument. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| emulacio (Bernard) | jealousy | zeal for God's honour, beside zelus. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| inclinari (archa, Salvator) | be inclined, incline oneself | one verb for ark and Saviour. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| absit hec, nisi | far be these things, unless | C note. |
| iniciatus (vasa iniciata) | hallowed | Ambrose's word for vessels dedicated to the mysteries. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| instans (particularis ecclesia) | in need | obscure. |
| gradus (heretici) | degrees | stages in heresy. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| ius commissivum | a right that is committed | by God's commission. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| species specialissime | the most special species | logicians' term, of faults. |
| remissius (peccare) | less intensely | of the degree of a sin, not the remisse row. |
| privacio activa / passiva | active / passive privation | God's depriving and the sinner's being deprived. |
| resistere contrario | resist one's contrary | natural power, the ground of the lords' power. |
| sufficientes (subtrahere) | able to | our emendation of sufficienter. |
| addicit (for adicit) | adds | spelling, as 145.35; not the addicere row (consign). |
| sollicitudo laudabilis / tollerabilis / vituperabilis | praiseworthy / tolerable / censurable solicitude | censurable kept apart from culpabilis blameworthy. |
| declinare (forum; a rectitudine) | turn aside from | one word for the play. |
| quietus a placito | at rest from the plea | when no suit is running. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| coniuracio | conspiracy | the third of the devil's meanders, in malo sub apparencia boni coniuracio. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| ineptare | make unfit | of the clergy made unfit by endowment. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| coniugacio | coupling | the pairing of the horseleech's daughters; the earthly marriage to perpetual temporal goods, beside dotari and dotes. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| inopinabilis | unthinkable | the consequent rejected. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| predonare | give away beforehand | the clergy surrendering goods before the rising; no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| strictitas | strictness | BC strictitudinem both times; render as the strictitudo row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| cerimonia | ceremony | only cerimonialia (precepts) has a row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. |
| organum (dei, Cristi) | instrument | the prophets and apostles through whom God speaks; recurs in ch. 2. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| persona sectaliter sequens | follow after the manner of a sect | adverb of secta; keeps the word visible. |
| coniurator | conjurer | one who conjures by holy names; not coniuracio conspiracy. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| figura (of a habit or the host) | shape | not figure, the thing prefigured. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| capitulum infame | disreputable chapter | a chapter of vices, as a convent's assembly; infamis by its row. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| appetere | crave | kept apart from affectare desire. |
| propinare | give to drink | the poisoned cup. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| ut est bona | as it is good | the measure of ordered love. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| excellencius (includere) | more eminently | of degree, not praise. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| securissimus (status) | most secure | superlative under the securitas row. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| integer (satisfaccio, sacramentum) | entire | against parcialis partial. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| neutri (homines) | men of neither side | belonging to neither pope; not the neutra row. |
| citra deum | short of God | below God; beside the citra condignum row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| occiduus | western | the church and pope of the West; beside the occidui row (we westerners). |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| regularitas | regularity | opposite of irregularitas; no row. |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| pars numeralis | numerical part | an aliquot part in ch. 3, any countable part in ch. 4; C note. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| seductivus (error) | which seduced | adjective of seducere, as fallacias seductivas at 682.5. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| eligere (of Christ, and of a good) | choose | elect kept for the cardinals; one Latin word, C note 09 n. 1. |
| temptabilis | who can be tempted | of the pope. |
| futura contingencia | future contingents | the schools' term, here touching the pope himself; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| philomanticus | philomantic | adjective of the philomancia row. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omissio (Christi) | omission | a way of teaching, not the sin. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| medicina | medicine | the remedy against the two popes; recurs, no row. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| eligibilis (bonum) | worthy of choice | no row. |
| seductivus | seductive (of the monster); one who leads astray (of the friar) | no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| legifer (of a human tradition) | lawgiver | the founder of an order, as the legifer (the pope) row. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| solucio, resolucio (ordinum) | dissolving, resolution | of the orders into the one Christian order; not the resolving of an argument. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| compassibilis | compatible | of the two religions that can stand together; set against contrarie and repugnat. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| diminutus | diminished | of the founders' religion beside Christ's; no row. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| dissensio (paparum) | dissension | the title says Schism; the word stays dissension beside contencio and discordia. |
| contencio | contention | no row. |
| thezaurus ficticie | the treasury of [his] fiction | mock of the thezaurus ecclesie row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| adinventus | contrived | participle beside the adinvenciones row. |
| iniciative | by way of beginning | adverb of iniciare; J imitative; C note. |
| licenciare | to license | verb of the licencia row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| comparere, comparicio | appear, appearance | answering a summons in person. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| legifer (the pope) | lawgiver | Christ's name in the legifer row, here claimed by the pope in Antichrist's own person; C note 08 n. 4. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| fides (dare fidem suam) | give one's faith | belief and pledge at once; C note. |
| coniurare (tales dyabolicos) | conjure | verb of the coniurator row. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. |
| securare | assure | verb beside securus secure; no row. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| fides militans | the faith militant | after the church militant; C note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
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
| parvipendere | slight | verb of the parvipensio row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| sub non gradu | below any degree | literally under no degree; C note. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| coniuracio (dyaboli, armorum) | conjuration | with coniurator conjurer, against the coniuracio conspiracy row; untagged; C note. |
| distemperancia | ill-tempering | subject of discrasiat, so kept apart from discrasia distemper. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| monachus | monk | the second sect; no row. |
| citra sectam | short of a sect | by the citra fidem row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| seduccio | seduction | of the secular lords; the rows have only seductor and meridiana seduccio. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| superaltare | portable altar | no row. |
| coniuracio (with the holy name) | conjuring | beside the coniurator conjurer row; not the coniuracio conspiracy row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| nostrates | our countrymen | no row. |
| ingratus (Christ's soul, to God) | ungrateful | by the exception in the ingratus row; note 6. |
| purgacio, expurgare | purging, purge | of a sect; no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| coniunccio (planetarum) | conjunction | astronomical; no row; C note, not eclipse. |
| satisfaccionem restituere | restore satisfaction | to king and kingdom; by the satisfaccio row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| fortitudo (the gift, the cardinal virtue) | fortitude | card ruling; fortis stays strong. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| curiositas (sciencie) | curiosity | beside the curiositas superflua row; no bare row. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| figuralis (dogma) | figural | adjective beside the figuraliter row. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| philomancia | philomancy | love-magic (*De contrarietate duorum dominorum* ch. 2, *Pol. Works* II, 700); beside nigromancia necromancy. |
| virtutes morales | the moral virtues | the cardinal virtues. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| cognatorum coniugacio, coniugium | marrying, marriage of kindred | the coniugacio row has coupling, for the horseleech's daughters. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| subintrare | enter in | of statutes and of the sects; one word for the echo. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| seducere (seduxisti) | seduce | parody of redemisti, Ps. 30:6; no row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| mendicare quod | beg that (a premiss) | pun on begging the question and begging bread; peticio principii has its row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| decalogus | decalogue | the tract's subject; no row. |
| metricus | versifier | the maker of the mnemonic verses; no row. |
| moraliter | morally | no row but the pair iuste moraliter; untagged. |
| mitigare (love, intellect) | slacken | the mitigacio pene row (mitigation) does not fit a love that grows less; untagged. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| suscitator (bellorum) | stirrer up | no row. |
| citra honorem dei | short of God's honour | beside the citra fidem row; C note. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| mechari; mechia | commit adultery; adultery | beside fornicacio spiritualis (spiritual fornication); no row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| integrare; integritas (ecclesie) | make whole; wholeness | the three-part church. |
| subtiliare (partes, fideles) | refine | third shade of the CONTEXTUAL row: make fine by dividing; C note. |
| vinculatus | bound | of the married man, 1 Cor. 7:27 alligatus; C note. |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. |
| indebitare se | to make oneself a debtor | Sense doubtful; C note (*Dial.* 85.15). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| mendicacio; mendicare; mendicitas | begging; to beg; beggary | Kept apart; *mendicitas* is DR's "beggary" (Prov. 30:8). Ruled 2026-09-28. |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| ritus | rite | Any usage or observance, not only liturgical. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| redempcio temporalium | redemption of the temporal goods | Chapters buying back seized goods. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| redempcio (of a sentence) | redemption | Buying off a penalty; kept apart from *redempcio temporalium*. C note at first use. |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| amerciare; multacio | amerce; fine | Legal terms. |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| habitus fidei | habit of faith | |
| pars quantitativa | quantitative part | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| species specialissima | most special species | |
| unum per accidens | one by accident | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| pars integralis | integral part | |
| beatificacio | beatification | |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| thesaurus ecclesie | treasury of the church | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| copia / habundancia | plenty / abundance | |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| palliacio; palliare | cloaking; to cloak | |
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
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| officiarii | officers | |
| religiositas | religiousness | |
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
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| pompare; pompacio; pompa | boast; boasting; boasting | |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| replicatur; replicatum | it is rejoined; rejoinder | A further objection against an answer; kept apart from *respondetur* "the reply is" (so 04-b). |
| ordo cesareus / divinus | the caesarean / divine order | |
| neutra | neutral things | Things neither commanded nor forbidden (obedience *in neutris*). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| dominativa forma | lordly form | After *potestas dominativa*. |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| coloracior | more colourable | Comparative, with the *color* / *colorabilis* rows. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| postponere | set aside | "put after". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| fingere (a miracle) | feign | "imagine". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| ineptus | inept | Kept apart from *indispositus* "unfit". |
| inpeccabilis | unable to sin | The pair of *peccabilis*. |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". |
| salubriter | wholesomely | |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| scandalizare (the saints) | defame | |
| melioracio | betterment | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| evangelisacio | preaching of the gospel | |
| pompaticus | boastful | Beside the *pompare* row. |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 13-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-13-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-13-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "153.17–157.32"
divisions: "cap. 13 (heading 'CAPITULUM DECIMUM TERCIUM.' at 145.0); part 3 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1328 words; 1328 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n160–n164 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 13, part 3: [TITLE]

## ¶1 · 153.17–154.15

> [p. 153] Ex istis formetur tercio talis racio, ut patet ex XLIII capitulo tercii libri. Legifer noster dominus Jesus Christus legem per se sufficientem dedit ad regimen universalis ecclesie militantis et non dedit legem ad communicandum vel distribuendum temporalia nisi duntaxat legem caritatis et ad defendendum temporalia virtutem paciendi iniurias, ergo illa per se sufficit eciam melius ad utilitatem ecclesie quam leges humanitus adinvente. Lex enim caritatis est istius perfeccionis quod non est possibile ipsam servantem deficere, faciendo quitquid secundum aliquam legem debet, quia da quod Petrus secundum legem humanam debet facere quod lex caritatis deficiendo non precipit contra, vel concederet hoc ad honorem Dei et utilitatem ecclesie vel contra ista, cum neutrum esse non poterit; si sic, tunc continetur sub lege caritatis, que precipit Deum super omnia esse diligendum et proximum sicut se ipsum. Vel contra ista: In hiis, inquit, duobus mandatis universa lex dependet et prophete, Math. XXIII. Et docet Augustinus epistola III quod in ipsa docetur omnis philosophia sermocinalis prehabita vel moralis. Si autem quod humana lege precipitur sit contra honorem Dei, lex illud precipiens est iniqua, ergo cum plenitudo legis sit dileccio Joh. XII, et lex in hoc complete manifeste perficitur, diliges [p. 154] proximum ut te ipsum, patet quod in illa maxima est tota legis sentencia: Omnia quecunque vultis ut faciant vobis homines ita et vos facite illis; hec enim lex et prophete, Math. VII. Et patet quod omnis lex laudabilis sit lex caritatis, quia da quod Petrus publicus iuste iudicet secundum legem contrariam pro Paulo placitantem secundum sentenciam in lege ewangelica non preceptam. Contra: Petrus cum iudicat conformaliter racioni, debet racionabiliter velle pro se ipso conformiter in casu consimili iudicari, et cum omnia illa precipiuntur in dicta maxima, patet quod omne iustum iudicium humanum precipitur in lege ewangelica. Cum ergo Christus docet primum acquirere regnum Dei et hec omnia temporalia addicientur, Math. VI, patet quod hoc sufficit ad christiani dominium acquirendum.

[ENGLISH]

## ¶2 · 154.16–154.26

> [p. 154] Et quantum ad retencionem vel defensionem patet Math. V quod docet tollerare eciam ablaciones iniustas temporalium, intelligens per tunicam bona virtutis et per pallium bona fortune exteriora. Ymmo Math. XVIII, ut exponitur supra, docet tollerare personales iniurias quocienscunque contigerit nec amplius docet alicubi temporalia bona defendere; cum ergo non tradit legem ewangelicam diminuto, videtur quod de sensu et factis Christi sit discipulum suum pro nullis bonis fortune contendere debere. De doctrina distribuendi temporalia patet tercio huius capitulo.

[ENGLISH]

## ¶3 · 154.27–155.25

> [p. 154] Similiter, de quanto aliqua lex ducit propinquius ad conformitatem legis nature in que omnia debent sine civili proprietate esse communia, est ipsa perfeccior; sed lex dicta Christi paciendi iniurias et non suscitandi lites pro temporalium proprietate propinquius ducit ad statum legis nature, in quo omnia debent esse communia, quam civilis, ergo ista cum suis regulis est legi civili perfeccior. Sic enim in clericis cessaret proprietas et ex habundancia temporalium quibus sacerdotes renuncciarent et exemplo renunciacionis virtuose cleri mitigaretur avara appropriacio et induceretur caritativa communicacio laycorum. Unde non video quomodo servata lege Christi generaliter sicut debet oportet inniti [p. 155] humanis legibus, sed facta contencione utraque pars submitteret se humiliter arbitrio proximi secundum epikeiam iudicantis, et antequam excideret a minimo gradu virtutis, dimitteret omne dominium civile possibile et pateretur quantascunque iniurias. Et si ista lex Christi foret universaliter debite observata, non video quin lex per se sufficeret et lex humana superflueret. Quod ergo lex humana sit utilis, hoc est occasione defectus paciencie et caritatis in parte alterutra contendente. Ideo dicit Apostolus quod omnino delictum est quod iudicia secularia occupant christianos; quod autem secundum doctrinam Christi iniuria sit taliter tolleranda propter observanciam virtutis, demonstratur ex hoc quod omnis virtus vel gradus virtutis est infinitum melior homini quam foret aliquod dominium civile possibile (ex capitulo primi huius); cum ergo iuxta primum principium moralis sciencie magis bonum sit magis eligibile, sequitur quod bonum virtutis sit eligendum postposito bono fortune. Et per idem sequitur quod premium passionis iniurie proximo sit infinitum melius quam bonum vindicte proprie, ut testatur Salvator Math. V et alias diffuse disserui. Ista igitur lex Christi pacificaret et prosperaret rempublicam plus quam alique leges humane possibiles. Et patet quod utilius est pati pro iure ecclesie quam civiliter litigare.

[ENGLISH]

## ¶4 · 155.26–156.8

> [p. 155] Hic sunt duo fuci (ut supra I): Primus dicit quod sic paciendo periclitaret inopia, cum tanta sit multitudo predonum, sed (ut replicavi superius) defectus fidei et diligendi tepiditas est in causa huius ficticie. Ille enim qui non vult pati proximo instar sui et suorum discipulorum corporalem penuriam, quomodo pateretur sanguinis effusionem vel ablacionem bonorum fortune pro defensione iusticie? Nam lex Christi precipiens pati iniurias est pura iusticia; ille ergo qui non vult proximo abdicare seculare dominium et pompam seculi, quomodo constaret usque martirium in causa Dei? Patet eciam in sic dicente fidei blasfema modicitas, nec incipit mergi cum Petro nec laborari scenofactorie cum Paulo nec [p. 156] mendicare cum Francisco; sed hoc inquietat quod non regnat seculariter cum Augusto. Ubi ergo est fides nostra de hoc? Nec dum credimus quod diabolus et membra eius forent Christo cum suis membris racione observancie legis sue plus valida? Ista ergo non est fides per quam sancti pauci in numero vicerunt regna, circumeuntes in melotis et pellibus caprinis, quibus dignus non erat mundus, ut dicit Apostolus, ubi supra.

[ENGLISH]

## ¶5 · 156.9–156.31

> [p. 156] Secundus fucus hoc dicit quod sic pati iniurias, cum sit consilium, non obligat nisi eroycos, cuiusmodi sunt sancti ab ecclesia canonisati; ideo cum satis sit servare communem caritatem et securius quam gradum altum ascendere, ubi lapsus foret gravior; talia consilia non obligant mediocres; et ista vulpecula extingueret religionem Christi, cum iuxta hoc cuncta consilia forent cassa, quia quilibet abnuendo diceret quod ipsum non obligant, cum sit infirmus. Si (inquam) Christus consulit christiano in aliquo, cum non possit esse consiliarius inprudens, inutilis aut deceptorius, ut patet Ysaie IX, eo quod consiliarius Deus fortis, patet quod quicunque suus consultus non minus propter reverenciam consulentis, quam propter utilitatem consilii non debet ipsam parvipendere sed satagere ad eius implecionem, et per consequens omne consilium Christi obligat quemcunque ipsam consultum, cum debet ipsam acceptare et accepta diligencia apposita ad eius implecionem satagere. Aliter enim sic frustrans Dei consilium incurreret indignacionem consulentis et penam dampni quod ex defectu eius implecionis contingeret. Aliter enim foret in capitulo negligencie accidiosorum, qui in vacuum graciam Dei accipiunt et qui resistunt Spiritui Sancto, de quibus Act. IX.

[ENGLISH]

## ¶6 · 156.32–157.16

> [p. 156] Item, omnis christianus viando debet amplius Deo servire atque perfeccius quam facit de facto, cum nemo usque ad unum servit Deo in omnibus, sicut debet. Nam I. Joh. I, 8 dicitur: Si dixerimus quoniam peccatum non habemus, ipsi nos seducimus, et veritas in nobis non est. Et Jac. III, 2 vere dicitur: quantum in multis offendimus omnes. Sed consiliarius predictus non potest excidere [p. 157] consulendo amplius et perfeccius Dei servicium quam debemus, ergo non potest consulere ad servicium nisi quod obmittendo saltem venialiter peccaremus. Si enim consuleret ad nobis simpliciter impossibile, consilium foret frustra. Si eciam consuleret ad amplius servicium quam debitum sed nobis possibile, irracionabilis foret eius complecio et per consequens irracionabilis consiliacio, cum Deus avare exigeret sibi debitum; patet ergo quod inpossibile est Deum consulere ad amplius servicium suum quam debitum, quia debemus Deum diligere ex toto corde et ex tota mente et ex omnibus viribus propter amplius beneficium preacceptum. Quia ergo vero Deus non potest consulere ad sui servicium nisi ipsum et amplius foret sibi debitum, patet quod non potest consulere nos quitquam facere, nisi debeamus consilio suo obtemperare.

[ENGLISH]

## ¶7 · 157.17–157.32

> [p. 157] Item, ponatur quod Deus consulat Petro communem vitam in caritate degenti ad aliquod de duodecim consiliis evangelicis peragendum, et ponatur quod dictus Petrus qui nunc non tenetur ad implecionem dicti consilii per adversarium crescat in caritate quousque ex emulacione ampliorum carismatum obligetur ad dictum consilium, et videtur quod sicut Petrus pro hoc b instanti tenetur ad dictum consilium, sic et in principio. Nam in principio scivit eius implecionem esse de voluntate Domini. Sed in hiis que concernunt salutem hominis quoad sibi cognita debet conformare voluntatem suam voluntati divine, ergo in principio debet consilium predictum tempore suo perficere. Aliter enim vane rogaret: Fiat voluntas tua. Et confirmatur ex hoc quod Luc. XII, 47 scribitur: Servus sciens voluntatem domini sui et non faciens plagis vapulabit multis.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 153:
33. Cod.: ipsum ecclesie.
---
17. De Civili Dominio I, cap. XLIV, p. 394 seqq.
35. Vide supra.

p. 154:
6. Cod.: legem quirinam.
34. Cod.: in clericis quibus.
39. Cod.: omitti correxit in marg.
---
20. V. supra pag. 150.

p. 155:
5. Cod.: ista leccio.
29. In marg.: Inopia.
38. Cod.: blasfemia.
---
6. Cf. lib. I, cap. XVII.
10. I. Cor. VI, 4 loosely quoted.
38. Matth. XIV, 30.
39. Act. XVIII, 3.

p. 156:
25. Cod.: ipsa.
---
6. Hebr. XI, 37, 38.
31. Act. VII, 51.

p. 157:
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 153: Diligite inimicos vestros, benefacite hiis qui oderunt vos, benedicite | maledicentibus vobis, orate pro calumpniantibus vos et qui te percusserit in unam maxillam, prebe ei et alteram. et ab eo qui aufert tibi vestimentum et tunicam, noli prohibere, omnia te petenti tribue, et qui aufert que tua sunt non repetes. | Deum super omnia esse diligendum et proximum sicut se ipsum. | In hiis, | duobus mandatis universa lex dependet | et prophete, | plenitudo legis sit dileccio | Dotati quid legere debeant. | ipsam ecclesie.
p. 154: proximum ut te ipsum, | Omnia quecunque vultis ut faciant vobis homines ita et vos facite illis; hec enim lex et prophete, | acquirere regnum Dei et hec omnia temporalia addicientur, | Omnis lex laudabilis est lex caritatis. 6. | legem quirinam. | Iniuriatur perpetuitas propinquior statui innocencie.
p. 155: omnino delictum est quod iudicia secularia occupant christianos;
p. 156: quibus dignus non erat mundus, | Si dixerimus quoniam peccatum | non habemus, ipsi nos seducimus, et veritas in nobis non est. | quantum in multis offendimus omnes. | vulpecula extinguens Christi religionem. | consilia Christi obligant consultos sub dampnacione.
p. 157: debemus Deum diligere ex toto corde et ex tota mentc et ex omnibus viribus | Fiat voluntas tua. | Servus sciens voluntatem domini sui et non faciens plagis vapulabit multis.
```

---

## Chunk 13-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-13-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-13-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "157.33–161.12"
divisions: "cap. 13 (heading 'CAPITULUM DECIMUM TERCIUM.' at 145.0); part 4 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1061 words; 1060 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n164–n168 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 13, part 4: [TITLE]

## ¶1 · 157.33–158.31

> [p. 157] Similiter, quilibet debet se disponere ad salutem ampliorem, et cum non sit standum citra gradum sanctitatis in quo obligaretur ad observanciam dicti consilii, sequitur, quod debet disponere ad hunc gradum, et per consequens debet habere illum gradum; et ultra sequitur, quod debet facere quitquid cum paribus, sequitur ad hunc gradum, sed talis est obligacio ad dictum consilium, ergo conclusio. Nam peccatum non obligat quin homo debet servire inculpate, quia aliter viator non peccaret [p. 158] ergo a pari remissio gracie non deobligat quin homo debet habere graciam ampliorem. Aliter enim fucus peccatorum haberet colorem quod non sit bonum magis ac magis habundare in gracia, ne sic crescens sit Deo deobligacior, sed debitum potest in via ad tantam complecionem Deo solvi, ut fingunt Beghardi quod minister Dei non teneatur sibi in debito ampliori, quod est contra Apostolum Rom. XIII, 8: Nemini, inquit, quitquam debeatis nisi ut illum diligatis, innuens debitum Dei dileccionis et proximi debere esse tempore infinitum et continue debere crescere usque ad statum V. capitulo. Potest autem istud confirmari tripliciter: primo quod superiores ecclesie tenentur maxime ad observanciam consiliorum, cuiusmodi debent esse clerici. In hoc enim sunt superiores vel maiores quod observant striccius legem Christi. Secundo in hoc quod religiosi de ordine beati Benedicti obedire debent abbatibus precipientibus eis inpossibile, ut patet in sua regula; ergo multo magis obedire debemus Christi consiliis. Sic enim omnis religiosus obedit consiliis sui prepositi. Tercio in hoc quod causa non obediendi Deo in consiliis possibilibus renitenti foret vel accidia vel preponderans amor alterius in quo quiescit et utrobique sapit peccatum. Ideo indubie quicunque diligit plus quietem vel ocium quam Dei servicium supererrogandum sibi possibile ut sic peccat; et hinc sancti videntes quod non perfecte serviunt Deo in via, ut debent in statu innocencie, confitentur se peccare quotidie vel continue. Ideo caveat sic fingens sub pena peccati mortalis quod non diligat aliud plus quam Deum. Quod contingit si preeligit ocium ante augendum Dei servicium.

[ENGLISH]

## ¶2 · 158.32–158.38

> [p. 158] Ex istis videtur quod quodlibet Christi consilium obligat quemlibet viatorem sub pena peccati mortalis aut venialis vel sub debito carencie premii, quod ex huius consilii observancia sequeretur. Concedatur quod virtuosior est Deo obligacior et propter opus minus malum de genere peccat gravius, quia maiorem ingratitudinem incurrit et a gracia maiori decidit.

[ENGLISH]

## ¶3 · 159.1–159.34

> [p. 159] Unde pro planiori declaracione illius materie notandum quod preceptum et consilium potest sumi pro veritate quam Deus mandat aut consulit, ut Joh. XV, 12: Hoc est preceptum meum ut diligatis invicem; secundo accipitur pro actu precipientis aut consulentis, ut I. Corinth. VII, 25: Consilium autem do tamquam misericordiam consecutus; sic ergo audiuntur mandata et consilia que iurisconsulti faciunt. Sed tercio intelligitur aggregative sive simpliciter pro veritatibus, ut mandata fuerint vel consulta. Et sic beatus Johannes vocat mandatum Veritatis ex novitate sue promulgacionis mandatum novum, Joh. II°. Secundo notandum, quod aliqua semper obligant non pro semper; ut omnia mandata affirmativa, que semper teneor servare pro tempore suo sed non teneor ad actualem observanciam suam semper, sed satis est quod observem illa actualiter pro loco et tempore oportunis: interpellaciones multas facio de actuali diligencia Dei et observancia sabbati et de veneracione parentum, cum teneor semper habere dum fuero habitum fidei, spei, caritatis ad observanciam omnium mandatorum; precepta autem negativa semper teneor servare, scilicet pro meo sempiterno. Et sic prevaricator vie post beatus in celo tenetur non occidere vel mechari, que quia non sua integritate conservat, ideo tempore peccat, licet autem non observat in celo quod non mechatur, tamen observat in celo quodlibet mandatum negativum, ut puta quod non nunc mechatur; et quoad preteritum est dispensacio per remissionis graciam sibi datam. Unde solus ille qui potest peccatum remittere potest secundum partem cum peccato huiusmodi dispensare, licet autem Deus non potest licenciare hominem ad mechandum, potest tamen dispensare cum homine quod nolens amplius peccare sed observans mandatum de cetero simpliciter non dampnetur.

[ENGLISH]

## ¶4 · 159.35–160.9

> [p. 159] Et sic videtur quod cum mandatis negativis potencia infinita dispensare poterit non simpliciter, sicut nec cum affirmativis, sed secundum quid; ut sicut homo non tenetur semper sabbatisare, sic potest Deus facere quod [p. 160] petimus, non semper debeat non mechari; videtur enim si semper, ideo quelibet restitucio lapsi ad graciam attestatur potenciam infinitam. Est enim unum de mirabilibus concernentibus misericordiam et potenciam infinitam facere quod peccator predestinatus non debeat semper mechari, cum virginem debere non mechari sit mandatum eternum ante omne tempus, sola ergo potencia ante omne tempus potest facere quod David non semper debebat non mechari.

[ENGLISH]

## ¶5 · 160.10–161.12

> [p. 160] Videtur enim si semper debebat non mechari, nedum quod hoc sit iustum a deo volitum, verum quod in celo ab isto deficiens peccat mortaliter, quod cum non consonat, concedendum videtur quod pro instanti remissionis mechie Deus remittit sibi quod non tenetur non mechari simpliciter pro tempore sibi preterito, sed tenetur non mechari pro tempore futuro perpetuo, verum tamen concedatur, quod quilibet peccator pro statu vie sicut deest sibi plene legis observancia que est sibi satis possibilis, sic deest sibi premium quod pro legis plene observancia possideret; nec est talis carencia plus penalis quam carencia laureole, scilicet ex deessencia doctoratus, martyrii aut virginitatis, non ergo peccant sancti pro statu beatitudinis, quia nichil tunc obmittunt quod debent tunc facere, sed carent dato premio, licet ocasione peccati dotati fuerint ampliori. Nam ante remissionem debeo non peccare, que obligacio non est irracionalis, eo quod inpeccacio est satis possibilis cum tempore suo sive inicio vite mee. Ideo lapsus temporis nullum per se deobligat, licet ponat homo in statu circumstancie, cum qua non potest debitum suum perficere, sicut et facit quodlibet peccatum; et ideo non posset remitti nisi interveniente infinite misericordia redemptoris; licet autem semper teneor sabbatum servare, non tamen semper teneor solvere debitum uxorate, quia nec teneor in patria habere habitum ad solucionem istius debiti inclinantem, nec tunc sempiterne habere actum istius operis, ad quem actus interpellati vie antecedenter disponerent, sicut errando sompniant Sarraceni. Habent enim beati perpetuum sabbatismum, de quo Heb. IV, sicut et perpetuo [p. 161] actualiter colunt Deum et parentes aliquos perpetuo venerantur. Et quoad precepta negativa servant illa perpetuo post et ante, nisi in via mechiam in vita sua posuerunt, et hinc in patria ad sui gloriam, sicut est de cicatrice triumphantis militis, relinquitur vestigium quod peccarunt. Supervenit enim gracia finalis perseverancie tegens culpam. Aliquando vero dixi quod Petrus, David et omnes beati qui peccaverunt tenentur semper ad integra mandata negativa, non sub pena sed sub carencia premii, quod inde perciperent, et sic omnis beatus debet semper non mechari; non tamen est penale Magdalene in patria sed in via quod sic prevaricatur.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 157:
---

p. 158:
11. Cod.: capitulis. In marg.: Crescere in caritate superiores debent quare.
19. In marg.: Benedicti fratres.
---

p. 159:
4. In marg.: preceptum.
11. In marg.: caritatis.
---
12. I. Joh. II, 7.

p. 160:
7. tempus. Cod.: opus.
---
39. Hebr. IV, 9: Itaque relinquitur sabbatismus populo Dei.

p. 161:
7. Cod.: tegeres.
28. Cod.: occasionis.
30. divini. Cod.: domini. Correxit in marg.
32. In marg.: voluntaria paupertas.
38. In marg.: castitatis servancia; ib. Cod.: reluctantem.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 157: debemus Deum diligere ex toto corde et ex tota mentc et ex omnibus viribus | Fiat voluntas tua. | Servus sciens voluntatem domini sui et non faciens plagis vapulabit multis.
p. 158: quitquam debeatis nisi ut illum diligatis,
p. 159: ^ece^&nd | counsei, Hoc est preceptum meum ut diligatis invicem; | Consilium autem do tamquam misericordiam consecutus; | mandatum novum, | preceptum ' consitium caritatis. | preceptum. er. semper. | obligant <}uedam^ s *^P er „
p. 161: generaliter et | Si vis perfectus esse y vade et | vende omnia que habes; | Si quis vult venire post me, | tamquam discipulus meus carissimus abneget semet ipsum; | Sunt eunuchi qui se castraverunt propter regmnn
```

---

## Chunk 13-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-13-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-13-e
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "161.13–165.19"
divisions: "cap. 13 (heading 'CAPITULUM DECIMUM TERCIUM.' at 145.0); part 5 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1212 words; 1212 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n168–n172 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 13, part 5: [TITLE]

## ¶1 · 161.13–162.28

> [p. 161] Tercio notanda est differencia inter preceptum et consilium evangelicum, prout ex opposito distinguuntur: preceptum enim est doctrina Dei generalis, omnem hominem semper obligans sub pena peccati mortalis, eo ipso quo unquam ab eo lapsus fuit. Unde beati quia pro tempore vie prevaricati sunt, pro eodem tempore peccant mortaliter, sicut dampnati ex prevaricacione continua peccant continue in inferno. Consilium autem est doctrina Dei specialis, solum obligans sub pena venialis pro tempore huius vie. Ideo dicunt doctores quod preceptum est imperfectorum eos obligans sub racione qua servi; consilium autem est perfectorum quod eos supra obligat, subintellige generaliter et semper, sub pena peccati mortalis, sed ad declinandum occasionem peccati eis consulit ut amicis. Unde si sanctus ex ingratitudine Dei occasione consilii inciderit in mortale, hoc est, ex prevaricacione primi mandati et non ex non observancia divini consilii. In patria vero ubi non est periculum vel occasio peccandi, non est consilium ita dictum. Nam in patria non est voluntaria paupertas, ut sapit egenciam quam Christus consulit Math. XIX, 21: Si vis perfectus esse, vade et vende omnia que habes; nec obediencia preposito coactivo, de qua Luc. IX, 25: Si quis vult venire post me, semper tamquam discipulus meus carissimus abneget semet ipsum; nec reluctacio castitatis, de qua Math. XIX, 12: Sunt eunuchi qui se castraverunt propter regnum [p. 162] celorum. Nec effectualis retribucio adversantibus, de qua Math. V, 39: Si quis te percusserit in dexteram maxillam, prebe ei et alteram. Nec supererrogacio operum misericordie, de qua Luc. VI, 30: Omni petenti te tribue; nec verborum aut iuramenti conpescencia, de qua: Ex omni verbo ocioso quod locuti fuerint homines reddent racionem Deo in die iudicii. Et Math. V, 34: Dico vobis omnino non iurare. Nec occasio peccandi: Si oculus tuus vel pes tuus vel manus scandalisat te, erue eum et proice ab te. Nec moderacio operacionis, ne ex defectu simplicis intencionis incidamus in ypocrisim, de qua Math. VI, 1: Attendite ne iusticiam vestram faciatis coram hominibus, nec exemplans conformitas operis ad sermonem, de qua Math. XXIII, 3 dicitur quod pharisei dicunt et non faciunt. Ideo consulit ypocrite primo eicere trabem de oculo suo; nec secularis sollicitudo suffocans verum, de qua ut in principio huius exponitur. Nec fraterna correpcio, de qua Math. XVIII, ut exponitur tercio huius capitulo. Omnia ista duodecim consilia in forma sua primaria non habebunt effectum in patria sed in fructu et sensu secundario observabuntur, sicut mandata eterna. Sed in via sunt ad litteram saluberrima; et utinam nostri religiosi tantum appreciantes consilia hominum et nostri magnates ineuntes humana consilia ad ista consilia medici celestis attenderent, quia indubie sunt a peccatis possibilibus preservativa peccatorum, in quibus lapsum est, purgativa et sanitatis adepte conservativa.

[ENGLISH]

## ¶2 · 162.29–163.3

> [p. 162] Ideo omnes viantes obligantur ad ista consilia vel eorum aliqua ad minimum sub pena peccati venialis; ad quod iudicandum erit discretus sibi ipsi iudex optimus, videndo quando ex defectu observancie alicuius istorum inciditur in peccatum quod non facit de possibili nisi ex contemptu divini consilii. Iudicetque statum innocencie quam perfecte viator in illo domino servavisset et iudicet quantum post lapsum viator [p. 163] ex negligencia consiliorum Christi declinat ab illo servicio, et videbit quomodo desidia observandi dicta consilia sit peccatum.

[ENGLISH]

## ¶3 · 163.4–163.32

> [p. 163] Consideret insuper quomodo omnis ociositas a cremento continuo in merito secundum ultimum date potencie est inductiva in temptacionem et per consequens in mortale; que ociositas ex hoc inducitur quod consilium Christi contempnitur; et videbit quod omne Christi consilium sub pena gravi obligat, cum communiter ex omissione talis consilii inciditur in mortale. Licet ergo viatores carentes discrecione et discreti quibus alia predicta non pertinent non teneantur ad eorum observanciam, sicut nec aliquis semper tenetur ad alicuius eorum observanciam litteralem, tamen omnis homo in casu positus quod eorum foret sibi utilius, quod est quandocunque peccat mortaliter ac personaliter hic in via, tenetur dicta consilia vel eorum aliquid observare. Et consideret miram subtilitatem verborum Christi in pandendo sua consilia quomodo sub pena mortalis obligat in casu ad eius observanciam propter prevaricacionem mandati annexi que alias sequeretur, et quomodo in quolibet Christi consilio sub sensu litterali tegitur mandatum eternum ad quod omnes homines de necessitate salutis perpetuo obligantur. Et tercio quomodo doctrina Christi in preceptis et consiliis sub illo gradu tegumenti et palliacionis in evangelio suo ostenditur; quod nullum obicit, quin aliquid sapit quod sibi proficeret quantumcunque rudis fuerit vel in moribus variatus, nulli deest subtilissimis ministeriis quantumcunque humanitus sit edoctus, et (quod maxime miror) nullas particulares cerimonias humanas exprimit quibus eis universalis observancia vetaretur.

[ENGLISH]

## ¶4 · 163.33–164.3

> [p. 163] Ideo regula ac religio christiana secundum formam in evangelio traditam est omnium perfectissima et sola pro se bona. Unde vota et religiones humanitus adinvente sapiunt quandam inperfeccionem; ideo in quantum sunt plures in ecclesia talis ordinis, foret ecclesie universali utilius, ut non expedit quod omnes sint monachi nec quod omnes sint fratres quantumcunque servaverint perfecte regulam humanam sub qua [p. 164] militant, et expedit quod omnes sint Christiani et de quanto striccius servaverint christianam regulam secundum maiorem multitudinem, de tanto plus prodest ecclesie.

[ENGLISH]

## ¶5 · 164.4–164.17

> [p. 164] Unde Christus non descendit specialiter ad colores vel ad figuras vestium sed earum superfluitatem redarguit Luc. IX, 3: Neque, inquit, duas tunicas habeatis, non negando quin possunt habere quotlibet vestimenta sibi utilia. Sed infamem duplicitatem et excessum ab unitate ecclesie prohibet in hiis verbis. Unus quidem finis vestimentorum laudabilis est ad tegendum corporis et anime bonum; et consistit principaliter in istis tribus: primo in prohibicione aure distemperantis quoad caumam, frigus et pluviam cum sibi similibus, secundo quoad tegumentum membrorum pudendorum et aliorum racione peccati vilescencium quoad penitenter recolendum peccatum nature, racione cuius necessitati sumus post lapsum a statu innocencie uti talibus.

[ENGLISH]

## ¶6 · 164.18–164.36

> [p. 164] Secundus finis abusus illiciti stat in tribus, primo in vestium superflua multitudine, Math. VI, 20: Thezaurisate vobis thesauros in celo, ubi nec errugo nec tinea demolitur; secundo in vestium preciositate Luc. XVI, 19. Homo quidam erat dives et induebatur purpura et bisso; et tercio in sculpture mollicie aut suavitatis curiositate ut Ys. III, 18: In die ista aufert dominus ornamentum calciamentorum et cetera, et Math. XI, 8: Quid ex istis videre? hominem mollibus vestitum? ecce qui mollibus vestiuntur in domibus regum sunt et per consequens non in deserto tunc agentes penitenciam cum Johanne. Unde talibus abutuntur, aliquis propter famam hominibus ostendendam, ut quod sit dives inclitus vel aliter in virtutibus graduatus, aliquis propter apparenciam valitudinis corporalis, ut quod sit elegantis sculpture in corpore et sic fortis; et aliquis propter appetitum honoris questus vel finem alium nocivum anime. Vestimentorum ergo asperitas, vilitas et deformitas commendatur et superaddita duplicitas increpatur.

[ENGLISH]

## ¶7 · 164.37–165.19

> [p. 164] Similiter, quoad victum Christus suos instruit in communi, quod sint edentes et bibentes que aput eos [p. 165] sunt. Ex quo Apostolus instructus I. Corinth. X, 25 suos instruit omne quod in macellum venit nichil interrogantes propter conscienciam manducare. Sic quod si Christus in minimo descendisset particularius quoad ritus hominum limitandos, fuisset regula religionis sue in aliquo defectiva. Nunc autem laicus et clericus, coniugatus et contemplativus, servus et dominus, et breviter cuiuscunque viantis condicio potest in eadem vera servitute sub Christi regula militare. Cum omni quidem statu laudabili stat observancia religionis christiane variande, quin oportet ritus et observancias quas Christianus obedienter vovit et capitaliter soli Christo. Sicut enim manus sunt organa organorum, quibus homo nunc assumit et nunc dimittit arma et tegumenta corporis secundum exigenciam racionis, ut patet 12 de animalibus, sic regula evangelica est regula regularum secundum quam religiosissimi nunc ritus et cerimonias observare et nunc istos dimittere secundum quod expedit volentibus in religione tamen sequi Christum.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 161:
7. Cod.: tegeres.
28. Cod.: occasionis.
30. divini. Cod.: domini. Correxit in marg.
32. In marg.: voluntaria paupertas.
38. In marg.: castitatis servancia; ib. Cod.: reluctantem.
---

p. 162:
1. Cod.: retribucionis; ib. In marg.: incuriarium perpessio.
3. Cod.: superogacione.
4. In marg.: supererogacio misericordie.
10. In marg.: intencionis moderacio.
12. Cod.: Matth. V.
17. In marg.: sollicitudo suffocans.
18. In marg.: fraterna correpcio.
---
6. Matth. XII, 36.
8. Matth. V, 29.
16. Matth. VII, 5.
19. Recte cap. II. Supra pag. 11.

p. 163:
---

p. 164:
6. In marg.: due tunice.
---
38. Luc. X, 7.

p. 165:
2. Cod.: esse quod.
18. dimittere. Adde: debent.
---
24. I Cor. III, 4.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 161: generaliter et | Si vis perfectus esse y vade et | vende omnia que habes; | Si quis vult venire post me, | tamquam discipulus meus carissimus abneget semet ipsum; | Sunt eunuchi qui se castraverunt propter regmnn
p. 162: Si quis te percusserit in dexteram maxillam, prebe ei et alteram. | Omni petenti te tribue; | Ex omni verbo ocioso quod locuti fuerint homines reddent racionem Deo in die iudicii. | Dico vobis omnino non iurare. | Si oculus tuus vel pes tuus vel manus scandalisat te, erue eum et proice ab te. | Attendite ne iusticiam vestram faciatis coram hominibus, | pharisei dicunt et non faciunt. | primo eicere trabem de oculo suo; | supererogacio misericordie. | intencionis moderacio. | conformacio operis sermoni.
```

---

## Chunk 13-f: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-13-f.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-13-f
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "165.20–166.34"
divisions: "cap. 13 (heading 'CAPITULUM DECIMUM TERCIUM.' at 145.0); part 6 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "386 words; 386 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n172–n173 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 13, part 6: [TITLE]

## ¶1 · 165.20–166.5

> [p. 165] Unde (si non fallor) expedicius foret ecclesie, in una fide et religione sequi Christum omnes Christicolas, non faciendo divisiones et composiciones ordinum secundum varietates condicionum hominum distinctarum, ut unus dicat: Ego sum Paulus, alius Cephe vel Apollo discipulus. Unde si in aliqua religione religiosus opus fecerit laude dignum, hoc est, in quantum Christi discipulus, et si commiserit quicquam culpabile, hoc est, in quantum singulari proprietate affectus deserit legem Christi. Unde licet de monachis fuerint viri plurimi gloriosi, nullum tamen perversum plus recolui quam Sergium monachum Machometi declarari dydascalum, qui totam gentem Sarracenicam cum multis aliis fecit ad supersticiosam sectam Machometi dampnabiliter declinare. Sic eciam Julianus apostata, Pelagius hereticus et multi alii perversi monachi mixti sunt cum monachis gloriosis ut vel sic discamus quod non ex observancia privati ordinis fit homo aput Deum laudabilis sed ex observancia mandatorum. Si ergo omnes [p. 166] Christiani observantes assidue legem Christi solum ipsum recognoscentes pro abbate capitali sui ordinis, et sine differencia personalis consideracionis indebite comparate laborarent ad bonum commune ecclesie, fallor si non foret melior in ecclesia quam est modo?

[ENGLISH]

## ¶2 · 166.6–166.19

> [p. 166] Nunc vero invidia ex comparacione huiusmodi personalis avaricia ex sustentacione istius private excellencie et ocium a Christi servicio utrobique est dissolucio ordinis christiani. Si enim solum Christum pre oculis haberemus, sibi continue ministrantes in suo officio secundum iustum quinarium metricum circulantes: Discas aut ores, doceas recreesve labores, essemus omnes fratres, sorores et matres et per consequens discipuli domini nostri Jesu Christi. Quod si privata obediencia facta homini citra Christum limitat ad maiorem obedienciam factam Christo, ad maiorem utilitatem ecclesie, ad maiorem caritatem persone, ad talem obedienciam prepositi obligati expedit religioni huiusmodi private astringi ex voto.

[ENGLISH]

## ¶3 · 166.20–166.34

> [p. 166] Et econtra, si vivendo extra religionem privatam plus obediretur mandatis decalogi, plus operabitur ad edificacionem ecclesie aut plus servabitur de vinculo caritatis, indubie perfeccior est ista religio christiana, sine qua nemo salvatur, quam religio hic privata. Nec dubium quia istud potest contingere cum ineptus prepositus potest esse subditis suis in scandalum. Obediencia enim facta preposito non est meritoria, nisi de quanto coincidit cum obediencia facta Christo. De ista materia diffusus sermo est inferius. Sed redeun do ad propositum videtur quod servando consilia Christi et specialiter istud Luc. VI, 30: Qui aufert que tua sunt ne repetas, sed de alimento et tegumento contentus omne debitum fratri suo instar Christi dimittere, ut docet Veritas Math. XVIII eius discipulum.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 165:
2. Cod.: esse quod.
18. dimittere. Adde: debent.
---
24. I Cor. III, 4.

p. 166:
31. sunt twice.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **13-c** (pp. 153–157): none
- **13-d** (pp. 157–161): p. 159 *declaracione*
- **13-e** (pp. 161–165): none
- **13-f** (pp. 165–166): none
