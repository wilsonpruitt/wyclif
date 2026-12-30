# Translation brief: civ-dom-2 12-d–13-b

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-12-d.md chunks/civ-dom-2/wyc-civ-dom-2-12-e.md chunks/civ-dom-2/wyc-civ-dom-2-13-a.md chunks/civ-dom-2/wyc-civ-dom-2-13-b.md` once and fix what it reports.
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

## Glossary (the 1582 rows these chunks use; the full file is GLOSSARY.md)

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
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| universitas fidelium | the whole body of the faithful | |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | |
| prepositura | office of superior | The abstract beside *prepositi*. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| uxoratus | married | Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| missantes | mass-priests | Priests hired to say masses; pejorative. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| pena talionis | penalty of retaliation | The accuser's penalty in canon law. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. |
| suscepcio (sacramenti) | receiving | Of the sacrament; kept apart from *accepcio* "reception" and from *suscepcio* of the nature "taking-up". |
| sanctificacio | sanctification | |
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
| autorizare | authorize | |
| magnates | magnates | Ruled 2026-09-28. |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| laboratores | labourers | The third estate. |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| prescripcio | prescription | The legal title by long use. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| beneficium ecclesiasticum | ecclesiastical benefice | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| commercium; commercari | trade; to trade | |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| contribules | countrymen | Lev. 25:17 (DR). |
| privilegiandus | the one to be privileged | |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | |
| donatorius | donee | The recipient of a *donacio*. |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| vendicacio | claim | |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. |
| scandalizari | be scandalized | The passive; the active row stands. |
| donarium | gift | As *donum*; no separate word. |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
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
| accidia | sloth | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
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
| assumptum | the assumption | The premiss taken for the argument. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| sophisticari | to play the sophist | |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| sumitur pro | is taken for | Supposition language. Pilot. |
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
| redarguere | to refute | T. p. 365. |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| citra fidem | short of faith | The contrast with *ex fide*: held on evidence, not as faith teaches. |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| citra Christum | short of Christ | As *citra fidem*. |
| fucus | disguise; pretence | CONTEXTUAL. "Disguise" of hypocrisy, its recurring use (*Eccl.* 51.23, 53.24). "Pretence" of a specious argument (*ex isto fuco concluditur*, *Pot. pape* 12-f). Ruled 2026-10-02; merged with the *Pot. pape* row 2026-10-12. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| tyriaca | theriac | The medieval antidote to poison; a recurring medical figure, with *apostema*. |
| ingratitudo | ingratitude | Toward a person. |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| distribucio accomoda | accommodated distribution | The logicians' term. |
| compossibilis | compossible | |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| incommunicans / incommunicantes (*nature*) | that do not communicate (with one another) | None predicated of, or shared with, another (Godhead, body, soul). Not "incommunicable": keep the participle. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| misterium | mystery | |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). |
| sophistice | sophistically | |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. |
| humanitus | humanly | |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| universitas creaturarum | the totality of creatures | |
| animare | animate | The argument turns on it (45.30–46.4). |
| denominativum | denominative | |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| carneus / carnalis | fleshy / carnal | |
| moderniores loquentes | the more modern speakers | |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| supposibilis | that can be supposited | |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| peccabilis | able to sin | |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). |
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
| faccio | making | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| universitas creata | the created totality | Beside *universitas creaturarum*. |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| forma substancialis | substantial form | |
| exclusiva | the exclusive [proposition] | |
| redarguere / redargucio | refute / refutation | |
| concepcio (figure) | conception | The grammatical figure. |
| accidens | accident | The category; *accidit* "befalls". |
| habicio | holding | |
| conversio (of a proposition) | conversion | |
| humanitacio | humanation | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| racio substancialis | substantial account | As *racio individui* "account". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| accidens absolutum | absolute accident | Quantity and quality, against relative accidents. |
| beatificabilitas | beatifiability | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| incommunicabilis existencia | incommunicable existence | Richard of St Victor's definition of person. |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| accidens sine subiecto | accident without a subject | |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| substancia | substance | Beside *substancia prima / secunda*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| incompetens; incompetencia | unfitting; unfittingness | Not "incompetent". |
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
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| extense loquendo | speaking in an extended sense | Cf. *large / stricte loquendo*. |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| essencialiter | essentially | A mode adverb, one word. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| qualitas prima | first quality | Hot, cold, wet, dry. |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| verba adiectiva | adjectival verbs | Grammar: set against the substantive verb *est*. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| predicatum infinitum / finitum | infinite / finite predicate | |
| qualitas secunda | second quality | Beside *qualitas prima*. |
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
| sensibilis | perceptible | "sensible" (T. p. 362) |
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| ingratus | displeasing (to God) | *Ingratus deo*: unpleasing to God. "Ungrateful" only where a person is ungrateful to someone. |
| vinculum (civile / ewangelicum) | bond | the third of Wyclif's marks distinguishing civil from evangelical lordship (title, office, bond). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. |
| practica / praxis | practice | against contemplacio / speculacio. |
| animacio | animation | the giving of animal life in generation. |
| licium | thread | the weaver's thread of the loom figure; kept apart from filum (thread, 182.10) only by context. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| reatus (ultimati supplicii) | liability (to the last punishment) | follows the ruled reatus pene, liability to punishment. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. |
| addicere / addicio (addictio) | consign / consigning (to servitude) | Poole's adicio for cod. addicio; the assigning of a man to servitude, not addition. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| filii populi | sons of the people | children born out of wedlock in English law. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| accomodarius | loanee | beside prestarius (borrower) and balivus (bailiff); the one lent to for use (acomodare). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| malediccio / maledicere | curse / to curse | Wyclif's second sense of excommunication (precans malediccionem); Ps. 108:28 Douay curse. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. |
| excipere (bona fortune) | take out | the lord takes the goods off the ecclesiastic; not except or receive. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| fucus sophisticus | sophistical pretence | the fucus row's pretence sense, three in sequence. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| forum contenciosum | the contentious court | beside forum penitencie / consciencie; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| fucus (sophisticus) | → *fucus sophisticus*, sophistical pretence | One ruling: the wave-23 "disguise" is superseded (coordinator, stage 9, 2026-11-24); chunks so rendered are brought into line in the stage-9 apply. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| redarguere (of persons) | rebuke | the row gives refute (of arguments); Grosseteste rebuking the friars is not a refutation. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| divitas | riches | the noun of dives in Deum / in mundum (riches toward God / toward the world). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| pene addicio | consignment to a penalty | the addicio row (consignment) extended from servitude to penalty; C note. |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| inhonorare / dehonorare | dishonour (both) | Wyclif uses them as one verb; Douay dishonoured for inhonorastis (John 8:49). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tyriaca | treacle (theriac) | the medieval antidote. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| previndicare | forestall | lay claim beforehand against (the royal majesty); B preiudicare. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| parvipensio | slighting | making little of (the dignity of the order). |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| exonerare / exoneracio | unburden / unburdening | the clergy's release from temporal goods. |
| signare (logical) | designate | naming the subject of an argument. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| presentacio / presentare | presentation / present | to a benefice. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| primi fructus | first fruits | annates. |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. |
| luciferinus | luciferine | pattern of Lucifer's pride. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| donarium (of a person) | the one given to | donarium donanti obligatum cannot be the gift; beside the ruled donarium gift. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| excomunicacio passiva | passive excommunication | excommunication as undergone, against the excommunicator's act. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| circumpalpitare | flutter about | of seduced seculars. |
| incomunicabilis (of the excommunicate) | one not to be communicated with | Matt. 18:17; communion sense, not the unshareable row. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| sinistra bona | the left-hand goods | riches (Prov. 3:16). |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| palliator | cloaker | by the palliacio row. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| denominacio principalissima | the most principal naming | under the denominacio row; the bread remains, named chiefly from the body. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| glossa extraordinaria | the extraordinary gloss | Wyclif's jibe at the glossa ordinaria. |
| opponere (ordinandis) | examine | to put questions to ordinands. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| sopire (quidditas sopita) | lull to sleep | as already in De eucharistia (the quiddity lulled to sleep); a row would fix it. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| modus sacramentalis essendi | the sacramental mode of being | Damascene's inexplicable mode. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| modus essendi (extensivus, multiplicatus, materialis) | mode of being | the second way's argument turns on separable modes. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| rima (rime doctorum) | chinks | the doctors' weak places, palliantur; rhymes possible (C note). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| accomodacio (earum) | lending | beside acomodare (loan, lend for use). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| oppositum in adiecto | an opposite in the adjunct | the qualifier contradicting what it qualifies. |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| sopire (quidditas sopita) | lull asleep | of the bread's quiddity as to the faithful's consideration. |
| percuntacio | question | Arnulf's five questions. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| donare (iniuriam) | forgive (a wrong) | the classical sense remit; kept apart from the donare bestow row. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| celebritas | renown | the temple's renown (fuit celebre) against the renown of the virtues. |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. |
| incomposite | incompositely | the sacrament without composition, pure nothing. |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| accomodatarius | borrower | beside the ruled acomodare (lend for use). |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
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
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| regimina palliata | cloaked regimens | physician's regimen; regimen keeps its row (rule) elsewhere. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| status innocencie | the state of innocence | recurring; untagged. |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| debellare | war down | Gregory's word; kept apart from bellare wage war. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| directivare | direct | so the MS (editor's foot); rare verb; no row. |
| adventicius | adventitious | what comes to a man from without, against virtues and vices; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| incomposibilis | incompossible | the consummate happiness cannot stand with riches. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| instinctus | instinct | special promptings of those who hold primacy. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| pure clericus | purely a cleric | the defining adverb of the chapter. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| lex politica | the politic law | adjective of the politici row; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| cassacio | quashing | cassacio elacionis, the quashing of the disciples' elation; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| ingratus (of God) | ungracious | Deus ingratus et inprovidus; the ingratus row (displeasing to God) cannot stand with God as subject; G note. |
| pena talionis | pain of retaliation | the pledge in a disputed proof; no row. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| donatum | the thing bestowed | the participle of donare; kept apart from donarium gift. |
| donator | bestower | the giver, from donare bestow; beside donatorius donee and dotator endower. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| litigare; litigiosa negocia | go to law; litigious business | the litigation of clerics. |
| placitum | plea, pleading | the noun beside the placitare row. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| calumpnia | false charge | the gloss's feigned contradiction. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| pro modo | for the present | modo, now; not by measure. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. |
| futuricio | being future | the pair of the pretericio row (being past). |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| victularius | victualler | one who deals in food; no row. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| actus neuter (between eating and drinking) | neutral act | a part of eating or drinking that is neither; tag under neutra if the actus neutri row is to cover it. |
| negociator evangelicus | evangelical dealer | under negociatores; the cleric's trade. |
| substancia operis viciosi | the substance of a vicious work | the act God approves apart from the sin. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| moles | bulk | lordship not great by bulk nor intensively. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| irreligiosus | irreligious (not of an order) | beside religiosi; the editor's foot would add et religiosis. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| civilis gentilitas | civil paganism | the gentilitas row applied; C note: the civil order the gentiles introduced. |
| libri laycorum | the books of laymen | pictures as laymen's books (Gregory); kept literal. |
| reatus (consimilis) | liability | the reatus pene row extended to the bare noun (a like liability). |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| luxuria | lechery | set against avaricia throughout ¶¶6–9. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| duplices legiste | double legists | after vir duplex a double man. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| primi fructus | first fruits | annates; the payment refused for an undue end. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| inpossessionatus | possessioned (in- intensive, put in possession) | the second fox is the endowed clergy; not privative, cf. the inpropriare row. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| obicere (sensum) / cointelligere | put forward / understand along with | the doctors' verbal dissension; not the objection formula obicitur. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| deteriorare | worsen | kept apart from peiorare make worse, beside the deterioracio row. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| attinere | keep back | beside detinere (detain) in the same argument. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| donatorie | by way of bestowal | debitor donatorie; the donare family. |
| gratificare (ad denarium) | favour (make pleasing) | the householder does not favour the idlers with the penny; C note. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| delictum | offence | Douay's word at Rom. 5:18. |
| vicium | vice | the habit, set apart from peccatum the act. |
| privacio | privation | scholastic term; carencia stays lack. |
| subiectari | have its subject (in) | the verb of subiectum. |
| pena essencialis | essential penalty | beside beatitudo essencialis. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| luxuria spiritualis | spiritual lechery | the soul's fornication with the devil; under the luxuria row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| mereri | merit | no row beside demereri. |
| faccio simpliciter / faccio incompleta | making without qualification / incomplete making | under the faccio row. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
| difficultacio | making-difficult | noun of the difficultare row. |
| radix contingencie | root of contingency | on our emendation of print continencie. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| pure homo | mere man | as pure clericus purely a cleric. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| citra condignum | short of the condign | the schoolmen's formula for God's punishing. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| ira | anger | the iracundia row (wrath) says kept apart from ira; ira has no row. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| premium essenciale | essential reward | pair of the premium accidentale row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| inesse (dubium de inesse) | as to the fact | the doubt whether it is so, left open on the virgin (26-f). |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| calumpnia (Luke 3:14) | calumny in the comment beside Douay calumniate | the row's false charge would break the tie with the verse; G note. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| dominium capitale fructiferum | a fruitful chief lordship | the king's reserved title that still yields. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| donatarius | donee | beside the ruled donatorius, same English. |
| cassare (dotacionem) | quash | verb of the ruled cassacio. |
| in dominico | in demesne | held in one's own hands. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| signa (equivoca) | terms | neither signum sign nor signa stages. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| prima veritas | the first truth | of Christ. |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| turbativus | disturbing | paired with infectivus. |
| institucio Cesaris | the institution of Caesar | the endowment, against Christ's institution. |
| accomodatorie (auctoritas communicata) | by way of loan | Christ's authority lent to his member; beside accomodacio, lending. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| de sorte Dei (clerici) | of God's portion | clerus from the Greek for lot. |
| modus corripiendi (hortative, coactive) | manner of reproving (by way of exhortation, coactively) | the chapter's division. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| ordines celebrare | celebrate orders | of ordaining; keeps the word of the mass. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| clerici duplices | double clerics | beside duplices legiste. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| inficere (conclusionem) | impugn | play with infert; under the inficiari row, not infect. |
| sensibiles (men troubled in logic) | men given to the senses | not perceptible; beside proprietarii sensibiles. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| politici sensus | politic minds | sensus as mind, not sense or meaning. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| devolvi (ad iudices) | devolve upon | of a cause; legal sense. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| absit hec, nisi | far be these things, unless | C note. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| signative (sanctus) | by way of sign | with subjectively and by way of effect; the row's significatively is of predication. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| patricius | patrician | the Roman title of Crescentius. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| instans (particularis ecclesia) | in need | obscure. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| ius commissivum | a right that is committed | by God's commission. |
| commoditas (posse) | convenience | beside honestas, decency. |
| posse | to be able, can | Latin kept where the word itself is discussed. |
| conventualis (ecclesia) | conventual church | of a religious house. |
| forum rei | the court of the defendant | the maxim actor sequitur forum rei. |
| species specialissime | the most special species | logicians' term, of faults. |
| citra excommunicacionis sentenciam | short of the sentence | by the citra rows. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| posicio (at table) | position | the place taken at the wedding and a position held; the logic row's English fits both, untagged here. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| practisare | reckon with | literally put into practice; C note. |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| obieccior (deo) | more set against God | comparative of obiectus; sense uncertain. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| ineptare | make unfit | of the clergy made unfit by endowment. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| directicare | set straight (our conjecture) | unknown word in the Chrysostom quotation; see the T note. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| lex talionis | the law of retaliation | beside the pena talionis row. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| abuti | use (a thing not one's own) / misuse | the cleric's use of a wife or of secular lordship; the alms misused by the froward. |
| obiective (pati) | as the object | suffer as the object of the stoning; A abiective. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| confitibile | what is confessable | beside detegendum; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| debellacio | warring down | the wars abroad urged by the clergy; debellare has a row, the noun none. |
| conciliarius | counsellor | friars as counsellors of the lords; no row. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| ymaginacio | imagining | Wyclif's proposal, rendered literally; plan or proposal possible; no row. |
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
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| sacratores accidencium | hallowers of accidents | Wyclif's name for the priests of Baal; beside consecratores accidentis and the sacrare row. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| carnaliter | carnally | a mode adverb beside the ruled substancialiter and corporaliter; one word. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| aqua benedicta | holy water | recurs through ch. 17; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| mamona | mammon | Luke 16:9 (Douay); only mammonicus has a row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| lupi rapaces; meridiani lupi | ravening wolves; noonday wolves | Douay at Acts 20:29, joined with Ps. 90:6. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. |
| illator | bringer-in | one who brings something in upon others; echoes introducti. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. |
| volucio | volition | a spelling of volicio, as in De officio regis and De civili dominio. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| appetere | crave | kept apart from affectare desire. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| reatus (of the persons rebuked) | guilt | as at 24.13; the reatus rows have liability, so untagged. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| defectus essencialis | essential defect | the thesis; no row for bare defectus. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| condicio essencialis | essential condition | secundum omnem suam condicionem essencialem, according to its every essential condition. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| partes extensive | extensive parts | pair of the partes intensive row. |
| promotiva, retractiva | things that move forward, things that draw back | of helps to good and from evil; no row. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| inconsentaneus | who does not consent to | opposite of the consentaneus row. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| citra deum | short of God | below God; beside the citra condignum row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| absolutoria potestas | the absolving power | beside absolucio; no row. |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| patulus (anticristus, condicio) | open | extends the error patulus row. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| temptabilis | who can be tempted | of the pope. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| futura contingencia | future contingents | the schools' term, here touching the pope himself; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| operarius | workman | beside laborator, labourer. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| sortes | Socrates | the logicians' stock individual; G note. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| inclusio (religiosorum) | shutting-up | with includi, be shut up; kept apart from inclaustracio. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| diminutus | diminished | of the founders' religion beside Christ's; no row. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| scrutinium (veritatis) | scrutiny | no row. |
| spiritus dyabolus | spirit devil | against dyabolus incarnatus. |
| gratitudo (religionis Cristi) | gratitude | the row has kindness received; here the pair of ingratitudo; G note. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| opus apponere (apposito) | set beside | C note. |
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
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| parvipendere | slight | verb of the parvipensio row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| prioratus | priorate | the office of prior; no row. |
| beneplacitum | good pleasure | of God's will; no row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| onerosus, onerare, onustacio | burdensome, burden, burdening | beside the onustas and onus ecclesie rows. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| ingratus (Christ's soul, to God) | ungrateful | by the exception in the ingratus row; note 6. |
| principium calumpniatum | the principle that was challenged | by the calumpnia (challenge) row. |
| seminarium (dissensionis) | seed-bed | no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| gentiles consuetudines | pagan customs | by the gentilitas row; Dialogus 26 has heathenism for gentilitas. |
| mundi divites | the rich of the world | beside mundo divites rich to the world. |
| evidencia quietans | evidence that gives rest | no row. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| donare iniuriam | forgive a wrong | 2 Cor. 12:13, Douay pardon me this injury; iniuria keeps its row. |
| satisfaccionem restituere | restore satisfaction | to king and kingdom; by the satisfaccio row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| virtutes morales | the moral virtues | the cardinal virtues. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| facere fidem | produce faith | carry conviction; C note. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| oneracio, onerosus | burdening, burdensome (Douay chargeable, burthensome inside 2 Cor. 11:9) | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| producere (a syllable) | lengthen | prosody; no row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| moraliter | morally | no row but the pair iuste moraliter; untagged. |
| gratis (offendere) | wantonly | without cause; C note. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| citra honorem dei | short of God's honour | beside the citra fidem row; C note. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| forum (indulgenciarum) | market | not the court of the forum rows; C note. |
| inveccio; invehere | invective; inveigh | the critics' speech against the orders; keeps the pair of noun and verb. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| frivolus | frivolous | the standing epithet of the friars' rule. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| vinculatus | bound | of the married man, 1 Cor. 7:27 alligatus; C note. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| conversacio | manner of life | "conversation". |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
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
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| ablatarius | the one from whom it is taken | Beside *ablacio* "taking-away". |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| signa (of an argument) | stages | |
| calumpnia (ponere / capere) | challenge (to lay a challenge against / to be open to challenge) | The disputant's formal objection to a premiss. |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| potencia absoluta | absolute power | |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| amerciare; multacio | amerce; fine | Legal terms. |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| denominacio; denominare | naming; to name | The argument turns on it. |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| species specialissima | most special species | |
| unum per accidens | one by accident | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| summi pontifices | highest pontiffs (of popes); high priests (of the Jewish priesthood) | Split by referent. |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| gracia gratificans | grace that makes pleasing | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| precaria | precarial grant | Wyclif defines it (*Eccl.* 453.21). |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| rectiloqui | those who speak correctly | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| signaculum | seal | |
| laicatus | the lay state | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| incompossibilis | incompossible | Beside *compossibilis*. |
| beatificacio | beatification | |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| reatus pene | liability to punishment | |
| copia / habundancia | plenty / abundance | |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| palliacio; palliare | cloaking; to cloak | |
| potestas iudiciaria | judicial power | |
| premium accidentale | accidental reward | |
| venia | forgiveness | Kept apart from *condonacio* "pardon". |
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
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". |
| criminosus | criminous man | |
| Lincolniensis | Lincoln | Robert Grosseteste, bishop of Lincoln (S note at first occurrence), as in *De ecclesia*. |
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
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| media (of an argument) | middle terms | |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| eleccio passiva / activa | passive / active election | |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| cultus Dei | worship of God | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| pastor cesareus | caesarean shepherd | The *papa cesareus* family. |
| episcopus Nullatensis | a bishop "of Nowhere" | |
| demereri | to demerit | |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| calumpniator | challenger | Under *calumpnia* "challenge". |
| pallium privilegii | cloak of privilege | Kept apart from *palliacio* "cloaking". |
| sacramentum cesareum | caesarean sacrament | Ironic. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| dominativa forma | lordly form | After *potestas dominativa*. |
| provisio (papal) | provision | |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| est dare | one may posit | |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| fingere (a miracle) | feign | "imagine". |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| ineptus | inept | Kept apart from *indispositus* "unfit". |
| rima | chink | Wyclif's figure for a loophole. |
| precavicio | precaution | |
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
| morosus amor | lingering love | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| affectus | affection | Set against *intellectus*. |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| copia sacerdotis | access (to a priest) | The availability of a person; apart from *copia* "plenty". |
| absolvere; absolucio | absolve; absolution | |
| obiectus (noun) | objection | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 12-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-12-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-12-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "139.37–143.36"
divisions: "cap. 12 (heading 'CAPITULUM DUODECIMUM.' at 127.0); part 4 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1211 words; 1211 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n146–n150 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 12, part 4: [TITLE]

## ¶1 · 139.37–140.12

> [p. 139] Qua supposicione admissa suppono quod Petrus prescitus existens in peccato mortali celebret missam, ministret [p. 140] ex debito subditis sacramenta vel distribuat bona sua pauperibus, eciam ad finem ut resurgat postmodum a peccato; tunc Petrus faciat bonum male, ut patet ex secunda parte supposicionis, et non pertinenter male, si non male moraliter, et pro quocunque tali modo faciendi, dampnabitur; ergo Petrus pro illo bono sic male facto dampnabitur, et per idem pro quacunque occupacione temporalium dum remanet in mortali, et cum non dampnabitur pro occupacione temporalium nisi iniusta, sequitur quod omnis talis occupacio temporalium sit iniusta et per consequens sic occupans caret vero dominio.

[ENGLISH]

## ¶2 · 140.13–140.20

> [p. 140] Confirmatur: Petrus debet sub pena peccati mortalis distribuere in caritate, sed ad hoc deficit distribuens in peccato, ergo modus suus distribuendi est viciosus; et cum idem sit viciose et vicioso modo distribuere, sicut patet ex grammatica de adverbiis qualitatis, sequitur quod Petrus viciose distribuit et per consequens peccat in sic distribuendo; mereretur enim vitam eternam in distribuendo hec bona, et ad hoc deficit.

[ENGLISH]

## ¶3 · 140.21–141.8

> [p. 140] Similiter, iste modus faciendi contractus a peccato inficiente est culpandus mortaliter, nec restat venia pro isto citra dampnacionem, ergo pro illo modo faciendi est Petrus dampnabilis; et cum iste modus faciendi essencialiter fundatur in huiusmodi semine, sequitur quod pro ista faccione est Petrus dampnabilis. Si enim modus sit causa dampnacionis, tunc quitquid per se causat illum modum, est causa eiusdem dampnacionis. Sed constat quod iste modus faciendi dependet essencialiter a faccione, cum non potuit fuisse sine ista faccione, sed ista faccio potuit fuisse sine illo; ideo plane sequitur quod ista faccio erit causa sue dampnacionis. Si enim Petrus fecisset hoc opus precise eodem tempore secundum singulas eius partes, precise cum eisdem ministris et eisdem obiectis, tunc fuisset eadem operacio; et hoc potuit fuisse sine concomitancia peccati, ideo eadem potuit fuisse vel intelligi fuisse sine illa faccione; modus enim rei non potest sic variari ut nunc uni insit formaliter et nunc alteri. Ideo (ut alias declaravi) peccatum, ut inficit naturam faciendo totum hominem [p. 141] viciosum, sic et inficit quodlibet opus concomitans, ut Petrus non per se, quia facit illud opus, dampnabitur sed quia taliter facit illud, et illud exprimitur quarto Sentenciarum distinccione XXXIX, capitulo VIII sub hiis verbis: in omni eo quod infidelis agit peccat, non quia illud facit sed quia non eo modo facit illud quo debet, et cum quilibet existens in mortali peccato sit ex dictis VII capitulo infidelis, sequitur conclusio.

[ENGLISH]

## ¶4 · 141.9–141.35

> [p. 141] Confirmatur tercio ex hoc quod tale bonum opus de genere deficit a morali iusticia, et cum omnis defectus a morali iusticia in illo cui nata est inesse sit iniusticia, sequitur quod illi bono de genere inest iniusticia et per consequens illud opus est iniustum et per consequens homo in sic operando peccat mortaliter. Assumptum patet eo quod impossibile est moralem iusticiam et iniusticiam esse simul. Sed Petrus peccans mortaliter et faciens opus bonum signatum habet iniusticiam moralem, ergo deest sibi et per consequens cuicunque eius operi moralis iusticia, et iste defectus cum sit peccatum privans fructum operis, qui foret meritum vite eterne, denominat opus huiusmodi viciosum. Sicut enim homo deficit a iusticia, et iste defectus est vicium vel peccatum, sic quodlibet opus suum deficit a iusticia quodammodo, defectus cum tantum inficit quodlibet opus suum quod facit ipsum non esse meritorium vite eterne, palam sequitur quod facit quodlibet tale opus esse malum mortaliter, ut signato uno aliquo opere in gracia, patet quod illud opus deficit a bonitate illius operis infinite, cum illud non fit meritorium beatitudinis, et illud meretur beatitudinem, et per consequens defectus illius operis excludens racione virtutis unitatem includit viciositatem apud Deum penes quem non potest aliquis actus hominis esse neuter; omnem ergo talem defectum suppono esse viciositatem; et patet per modum epylogi conclusio quam premisi.

[ENGLISH]

## ¶5 · 141.36–142.19

> [p. 141] Unde alias dixi quod Petrus in casu continue peccat peccato commissionis, et sic peccat multiplicius sed remissius quam omittendo talia bona opera de genere, ut peccatum Luciferi est simplicissimum et tamen gravissimum. [p. 142] Unde omne opus bonum quod Petrus vel huiusmodi peccator facit debet facere, sed non debet facere illud illo modo. Illi autem qui concedunt quod peccatum sit opus huiusmodi, concedunt quod pro peccato mortali homo potest salvari et pro merito vite eterne dampnari, quia opus bonum vel malum de genere propter circumstanciam potest qualificari ut sit peccatum mortale vel premium vite eterne, et sic sollicitant se sophistice ad querendum, si Christus quem Apostolus vocat peccatum, id est sacrificium pro peccato, fuit peccatum veniale vel mortale; et ita de multis vanis conclusionibus quas loquentes de peccato formaliter, ut sonat defectum iusticie, parvipendunt; peccatum enim dictum formaliter non est privacio iusticie activa vel passiva, quia utraque istarum est iusta, a Deo auctorisata, et per idem non est reatus, quia quilibet eorum trium est iustum passionatis consequens peccatum, sed est defectus non privacio; qui quidem defectus originatur a prima creata substancia defectiva.

[ENGLISH]

## ¶6 · 142.20–143.21

> [p. 142] Ex istis colligitur, quod nec Deus nec homo potest donare quitquam homini nisi sub condicione qua serviat Deo in caritate preservando se a mortali. Nam ista condicio consequitur de natura rei, cum Deus non potest servare verum dominium eciam donorum Spiritus Sancti in homine nisi sub ista condicione; habet autem simpliciter multa bona habicione naturali quibus non simpliciter dominatur. Et patet quam frivola foret condicio dacionis quod non liceat alicui auferre a te dictum dominium, quidquid feceris; Deus enim non potest continere se, ne ipsum auferat dum incidis in mortale, et per consequens nullus mortalis potest pretermissa ista condicione donare aliquod. Sed sicut Deus permittit hominem ad tempus abuti donato sine eius vero dominio, sic ille cuius interest auferre dominium debet instar Dei permittere abusum, quousque peccatum sibi fuerit patule induratum; et tunc ex lege dominica ac humana tenetur abusum dirrumpere, cum debet iuste facere iusticie complementum. Sicut enim Deus concessit laicis [p. 143] potestatem dotandi ecclesiam ad eius edificacionem, ita concessit eisdem potestatem ad exonerandum ecclesiam temporalibus in casu ad eandem edificacionem. Et sicut in naturalibus eadem est potencia producendi suum simile et resistendi suo contrario, sic in moralibus eadem est potestas populi temporalia addendi, et utrobique ad profectum ecclesie sufficit eversum destruendo fideles resistere, ut patet tam de potestate sacerdotali quam laicali. Nec potest esse potestas ad unum, nisi esset potestas ad reliquum, ut est in potencia naturali in qua est maior composicio; et ista est sentencia iurium predictorum. Si enim secundum leges humanas in contractibus quantumcunque absolutis defraudatus ultra quartam partem veri valoris debet restitui, quanto magis in contractu, qui est inter Deum principaliter donantem et accomodantem ut suum accomodatarium, ubi pro toto tempore abusus temporalium fraudatur Deo et homini in condicione quam oportet intelligi debet ecclesie restitui; nec video quomodo ecclesiastici ex post vendicarent hec temporalia nisi ex gracia et vita morigera, cum condicio quoad homines sit dirupta.

[ENGLISH]

## ¶7 · 143.22–143.36

> [p. 143] Alie autem condiciones sunt adiecte instabiles, inutiles, inhoneste, ut do tibi hoc, sic tamen quod in perpetuum des michi et heredibus meis quocumque vixerimus tantum redditum annuatim. Talis enim condicio cum sit irracionabilis, non est efficax; sed incompleta et sophistica est multorum condicio donancium temporalia ecclesie ut salventur; quamvis enim talis donacio iuvare poterit, tamen non sufficit cum oportet salvandum preter talem donanciam peccata cavere et usque ad finem vivere virtuose. Ideo oportet volentem tractare de condicionibus huiusmodi cognoscere naturas et racionabilitates earum, et tunc videret quod nulli ecclesiastico donata sunt temporalia, nisi de quanto sunt media sibi neccessaria ad officium a Christo qui est caput ecclesie limitatum.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 139:
8. Cod.: ex perdere.
35. Cod.: in sentencia.
---
25. In decretali supra laudata hic locus non extat. De Bernhardo glossatore cf. Schulte, l. c. pag. 175—182.
26. Cf. Op. Ev. II, cap. XXVIII, p. 346.

p. 140:
3. Cod.: facit.
34. ministris; in marg.: in sanctis.
---
39. De Civ. Dom. I, cap. I, p. 2.

p. 141:
---
4. The Master of the Sentences, P. Lombard l. c.
36. De Civ. Dominio I, cap. I, pp. 4, 5.

p. 142:
7. clarificari in textu; correxit in marg.
---
9. II. Cor. V, 21.

p. 143:
25. Cod.: imminati pro annuatim. In marg.: condiciones quedam irracionales.
31, 32. Cod.: condonibus.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 139: non est remunerator nomimun sed adverbiorum, | tantum dicere: non remunerat Deus bonum quod fit, sed quod bene fit. | Si quid invenisti; | ex perdere. | Bonum de genere potest malc tieri, malum de genere potest bene fieri, declaratur. | in scntencia.
p. 141: in omni eo quod injidelis agit peccat, non quia illud facit sed quia non eo modo facit illud quo debet,
p. 142: Sine condicione r
```

---

## Chunk 12-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-12-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-12-e
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "143.37–145.15"
divisions: "cap. 12 (heading 'CAPITULUM DUODECIMUM.' at 127.0); part 5 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "391 words; 391 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n150–n152 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 12, part 5: [TITLE]

## ¶1 · 143.37–145.3

> [p. 143] Unde inter alios tractatus creaturarum videtur michi quod tractatus de potestate secularium dominorum, in quantum sonat ad edificacionem ecclesie, est utilis ad [p. 144] ruminandum, ut eius doctrina sit ex uno latere antidotum, ne domini presumant clericos iniuste supprimere et ex alio latere tyriaca contra sophismata sacerdotum subvertencium ecclesiam ex sua irreligiositate quam palliant per privilegium dignitatis. Sed illud est longe periculosius quam precedens, cum paciencia nostra possidebimus animas nostras. Et qui in affluencia voluptuosa temporalium amat animam suam, perdet eam. Unde LXXXIII distinccione sub autoritate Gregorii I Pastoralium secundo capitulo sic scribitur: Nemo quippe in ecclesia nocet amplius quam qui perverse agens nomen vel ordinem sanctitatis et sacerdotis habet. Delinquentem namque hunc redarguere nullus presumit et in exemplum culpa vehementer extenditur, quando pro reverencia ordinis peccator honoratur. Episcopus itaque, qui talia crimina non corripit, magis dicendus est canis impudicus quam episcopus. Unde XXIV, questione III Transfuerunt, sic scribitur: Veteres scrutantes historias invenire non possunt hereses scidisse ecclesiam et de domo Dei populos seduxisse, preter eos qui sacerdotes a Deo positi et prophete et speculatores. Isti vero vertuntur in laqueum tortuosum, in omnibus locis ponentes scandalum, ut declaravi superius. Et patet conclusio expressa de heresi: opposita est heretica. Et patet quod confirmacio secundum leges humanas facta sub quantumcunque forte iuramento vel vinculo obligacionis non impedit quin licet activos ecclesie ut dominos seculares ab ecclesiasticis notorie peccantibus bona ministrata subtrahere, ut obligatus ad ministrandum proximo incurrenti ethicam, ydropisim vel dyabolicam passionem non daret sibi tantum de aqua, ut expetit, sed ab invito subtraheret, sicut servus gladium a domino suo frenetico invito exciperet, sic seculares debent ministrare clericis ethicam avaricie, ydropisim gule, dyabolica passione luxurie laborantibus vel ex temporali potestate furia invectis cum Paulo ad demoliendum ecclesiam. Non enim amant clericos, quos sciunt ad sui [p. 145] deterioracionem abuti diviciis, dum eis gratis ministrant sufficienter sine maiori dampno perturbacionis subtrahere temporalia quibus peccant.

[ENGLISH]

## ¶2 · 145.4–145.15

> [p. 145] Et patet similitudo XL et XLI capitulis, ubi ostenditur quod ex lege caritatis et correpcionis fraterne seculares tenentur clericis ministrare in temporalibus et clericis excommunicandis post correpcionem terciam extraneari debent ab eis ut ethnicis, nec ministrando nec defendendo nec favendo sed bona ecclesie debita repetendo. Confirmacio vero secundum legem caritatis que est supra omnes leges humanas addicit universale et perfectum dominium, ut patet IX capitulo prime partis. Ideo dixi in conclusione tercia VII capituli quod auferri iuste possunt divicie quantumcunque humanis legibus fuerint confirmate.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 143:
25. Cod.: imminati pro annuatim. In marg.: condiciones quedam irracionales.
31, 32. Cod.: condonibus.
---

p. 144:
11. Cod.: amplius deest.
18. Cod.: Veteres sciscitantes.
19. dixisse in textu correxit in marg. In marg.: In ecclesia quis magis (noceat) apud Gregorium.
---
6. Lucae XXI, 19; Marci VIII, 35.
10. Decreti Prima Pars, Dist. LXXXIII, cap. II.
18. Ibid. Sec. Pars, Causa XXIV, Quaest. III, cap. XXXIII.

p. 145:
31. Cod.: Servituti.
---
4. De civili dominio I, pag. 300—307, 334.
10. Vide supra pag. 67.
12. De Civili Dominio I, pag. 60 et seqq.
25. Matth. VIII, 20.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 144: cum paciencia nostra possidebimus animas nostras. Et qui | amat animam suaiti, perdet eam. | Nemo quippe in | ecclesia nocet amplius quam qui perverse agens nomen vel ordinem sanctitatis et sacerdotis habet. Delinquentem namque hunc redarguere nullus presumit et in exemplum culpa vehementer extenditur, quando pro reverencia ordinis peccator honoratur. Episcopus itaque, qui talia crimina | non corripit, magis dicendus est canis impudicus quam episcopus. | Veteres scrutantes historias invenire non possunt hereses scidisse ecclesiam et de domo Dei populos seduxisse, preter eos qui sacerdotes a Deo positi et prophete et | Isti vero vertuntur in laqueum tortuosum. | in omnibus locis ponentes scandalum, | Veteres sciscitantes. | In ecclesia quis mapis (noceat) apud Gre^orium. 3-2. | Ethica ydropica sacerdotum curanda quomodo.
p. 145: serviendi Deo et mamone | deficit volucribus aut terre nascentibus neque potest
```

---

## Chunk 13-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-13-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-13-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "145.17–149.9"
divisions: "cap. 13 (heading 'CAPITULUM DECIMUM TERCIUM.' at 145.0); part 1 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1116 words; 1116 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n152–n156 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 13, part 1: [TITLE]

## ¶1 · 145.17–146.36

> [p. 145] Ad maiorem evidenciam dictorum et dicendorum restat superaddendo videre, si licet clerico bona sua in foro contencioso repetere vel pro temporalibus debellare. Contra primum arguitur: Vir ecclesiasticus et specialiter superiores ecclesie debent omnem solicitudinem mundanam abicere; sed taliter contendere pro temporalibus est solicitudo maxima secularis, ergo superiores ecclesie debent ipsam abicere. Maior patet ex doctrina Christi Math. VI, 26, ubi priusquam declaravit inpossibilitatem serviendi Deo et mamone prohibet sollicitudinem victus et vestitus tamquam a Dei servicio retractivam et tamquam superfluam, ex hoc quod Deus non potest continue servitori suo deficere, quod probavit ex hoc quod non deficit volucribus aut terre nascentibus neque potest; multo magis ergo non deficit creature racionali debite serviture. Tunc enim incurreret ingratitudinem vel excusaretur inpotencia vel ignorancia. Nec potest dici quod regimen corporis non cadit sub divina providencia sed humana, cum nemo ad staturam suam cubitum unum addicere potest. Sed secundum quantitatem, formam ac alia [p. 146] accidencia naturalia que natura et per consequens Deus instituit, oportet ipsam omnimode acceptare. Et patet quod blasfemum est dicere quod Deus ex ipsa ignorancia vel desidia deest servitori, tunc enim non esset Trinitas infinita, ideo concludit Math. VI, 34: Nolite, inquit, solliciti esse dicentes: Quid manducabimus aut quid bibemus aut quo operiemur? Si ergo non sit sollicitandum circa, a maiori nec circa media minus neccessaria, cuiusmodi sunt placita circa superhabundanciam. Dicunt tamen doctores communiter quod est dare solicitudinem triplicem, scilicet laudabilem, tollerabilem et vituperabilem: laudabilis in observancia mandatorum, ut Deo placeatur; de qua Ephes. IV, 3: Solliciti servare unitatem in vinculo pacis. Et de illa loquitur scriptura I. Petr. V, 7: Omnem sollicitudinem vestram in ipsum proicientes. Et talem sollicitudinem necesse est omnem salvandum habere et specialiter prelatos, qui secundum Apostolum Rom. XII, 8 presunt in sollicitudine, ac viros contemplativos; de quibus I. Cor. VII, 32: Qui sine uxore est sollicitus est que sunt domini, qui cum uxore est sollicitus est que sunt mundi, quomodo placeat uxori, et divisus est. Si ergo non licet clerico uxorari et secundum Apostolum sollicitudo mundi est causa uxoracionis illicite, multo magis non licet esse clericum sollicitum circa mundum. Ideo docet Apostolus: Qui habent uxores, sint tamquam non habentes; cuius causam subdit: Volo, inquit, vos sine solicitudine esse; unde (si non fallor) minus malum foret clericum uxorari quam circa mundum esse sollicitum. Utrumque enim posset bene fieri sed mundi sollicitudo est clericis magis prohibita. Unde clericus sollicitans se circa mundum, quod foret in laico licitum, degenerat ut sic a nomine clericali, ut patet inferius. Prima igitur sollicitudo precipitur cuilibet, qui tempus discrecionis attingit sub pena dampnacionis, cum omne instrumentum summi domini oportet esse in servicio suo sollicitum.

[ENGLISH]

## ¶2 · 146.37–147.8

> [p. 146] Secunda autem sollicitudo est laudabilis in activo, casu quo oculus mentis presupponat primam finaliter, sic videlicet quod omnem occupacionem circa temporalia proiciat in Deum principaliter faciens in nomine eius [p. 147] finaliter quitquid facit, unde Luc. X, 41: Martha Martha, sollicita es et turbaris erga plurima. Et sequitur sollicitudinis vite active commendacio, cum subditur: Maria optimam partem elegit. Ista autem sollicitudo est activorum, sicut prior contemplativorum et de difficillimo observatur sine peccato, quia oportet ad eius laudabilitatem quod honor Dei sit utrobique principaliter intentus et amor Dei omniquaque preponderans.

[ENGLISH]

## ¶3 · 147.9–147.33

> [p. 147] Tercia vero sollicitudo mundi divitum, qui temporalia pro quibus laborant honori ac amori Dei preponderant, et est avarorum ac quorumque negociis secularibus inplicatorum, qui Deum velantes ab oculis servicium suum iniuste detrahunt et iniuriantes Deo et homini omnia que videntur habere iniuste occupant. Et ista sollicitudine sub pena dampnacionis prohibita inficiuntur hodie clerici nimis multi; de qua Ecclesiast. II, 26 peccatori dedit Deus affluenciam; et addit, ut congreget. Et hec vanitas et cassa sollicitudo mentis. Hanc autem prohibet Christus, Math. VI° et Luc. VI°. Quamvis enim ista sollicitudo superflua sit in omnibus christianis dampnabilis, specialiter tamen in clericis quorum interest mundialibus minus intendere, sollicitudinem suam complecius in Deum proicere, cum de paucis contenti habent a Deo officium tali sollicitudini contrarium limitatum. Nec oportet eos timere, cum habent Deum et laycos in temporalibus eis providentes, qui non possunt ipsis non demerentibus in temporalibus deficere. Quamvis enim Deus dilectis suis subtrahit quandoque temporalia et infert eis multa penalia, ex spe tamen istius principii confortati quod Deus non potest eis deficere, conferendo quod eis est utilius nisi ipsimet ponant obicem peccando, gratanter sufferunt et in iugi Dei servicio perseverant, abicientes sollicitudinem mundi superfluam.

[ENGLISH]

## ¶4 · 147.34–147.41

> [p. 147] Si autem vis destruere sollicitudinem talem superfluam, vide omnem ymaginacionem vel precaucionem querendi et omnem occupacionem circa temporalia ante tempus, que non prodest sollicito cum tempus advenerit, et indubie ista est sollicitudo superflua quam Christus prohibet. Et potest duobus modis contingere: vel superhabundancia temporalium cumulata vel sollicitudine previa ad moderanciam temporalium minus proficua.

[ENGLISH]

## ¶5 · 148.1–148.17

> [p. 148] Et ista doctrina Christi de abiciendo omnem sollicitudinem superfluam foret per se sufficiens ad regimen universalis ecclesie militantis. Bene ergo foret sibi qui talem sollicitudinem sciret excludere. Satis quidem est de sollicitudine neccessaria circa temporalia in presenciarum utilia, etsi nulla previa sollicitudo superflua sit adiecta. Et hoc intendit Salvator Math. VI, 34, cum dicit: Nolite solliciti esse in crastinum; crastinus enim dies sollicitus erit sibi ipsi, sufficit enim diei malicia sua, hoc est secundum glossam: tempus futurum dabit occasione peccati sollicitudinem anxiam satis magnam, etsi homo non superflue sollicitans se afflixerit ante tempus. Si enim non fuisset peccatum, non fuissent dies sic mali neccessitantes ad sollicitudines sic penales. Superfluit ergo addere preveniendo affliccionem inutilem sic afflicto. Non negatur sagax providencia sed sollicitudo inutilis sive superflua.

[ENGLISH]

## ¶6 · 148.18–148.23

> [p. 148] Cum ergo in omni tali foro contencioso fit declinacio a rectitudine intencionis, ut patet inferius, videtur quod clerici precipue declinare debeant istud forum, cum viri ecclesiastici obligantur maxime ad consilia evangelica; sed in illis prohibetur in iudicio contendere pro temporalibus, ergo viri ecclesiastici hoc non debent.

[ENGLISH]

## ¶7 · 148.24–149.9

> [p. 148] Assumptum patet Math. V, 29: Si quis te percusserit in dexteram maxillam, prebe ei alteram; et ei qui vult tecum in iudicio contendere et tunicam tollere, da ei et pallium. Ubi patet quod in primo consilio secundum exposicionem beati Augustini epistola V ad Marcellinum docemur non reddere malum pro malo, ut docet Petrus I. Petrus III, 9 sed vincere in bono malum, ut docet Apostolus Rom. XII, 21. Ostendit autem Augustinus tripliciter quod non debet intelligi literaliter maxilla dextera faciei. Primo quia ex communi posicione hominum patet quod dextera manu percuciens sibi directe oppositum percuteret in sinistro; secundo ex hoc quod Christus Joh. XVIII, 23 a servo pontificis allapatus non prebuit maxillam alteram sed ex iniusticia ipsum redarguit: Si, inquit, [p. 149] bene locutus cum, cur me cedis? Tercio ex hoc quod Paulus percussus a principe sacerdotum non reliquam genam exposuit sed penam peccati ypocrisis atque iniurie nominetenus principi prophetando predixit. Percuciet, inquit, te dominus, paries dealbate Act. XXIII, 3. Cum ergo ipsi non possunt contraire doctrine proprie, patet quod sensus alius est rimandus infra verborum corticem qua dicitur: Si quis te percusserit in dexteram maxillam.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 145:
31. Cod.: Servituti.
---
4. De civili dominio I, pag. 300—307, 334.
10. Vide supra pag. 67.
12. De Civili Dominio I, pag. 60 et seqq.
25. Matth. VIII, 20.

p. 146:
8. media necessaria; in cod.: a marⁱ = a maiori.
11. Cod.: placita°.
28. In marg.: Coniugari.
31. In marg.: Sollicitudo triplex.
33. Cod. attingit ut; ib. In marg.: 1.
37. In marg.: 2.
---

p. 147:
2, 3. Cod.: solicitu est.
9. In marg.: 3.
11 Cod.: ac quorum.
37. Cod.: solliciti.
---

p. 148:
3. Cod.: Unde ergo.
5, 6. Cod.: impensarum.
11 Peccati in marg. In marg.: Si quis te percusserit per maxillam dexteram, prebe ei alteram (quomodo intelligitur). Aliquot verba in marg. abscisa sunt.
---
26. St. Augustini ad Marcellinum Epistola CXXXVIII, Op. tom. II, pag. 414—415.
28. Ibidem.

p. 149:
30. Cod.: regine.
36. Cod.: non enim.
---
28. St. Gregorii Opp. tom. IV, pag. 297, Cf. et Reg. Pastor. part. III, cap. XXVI, Admon. XXVII.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 145: serviendi Deo et mamone | deficit volucribus aut terre nascentibus neque potest
p. 146: solliciti esse dicentes: Quid manducabimus aut quid bibemus aut quo operiemur? | Solhciti servare unitatem in vinculo pacis. | Omnem sollicitudinem vestram in ipsuni | presunt in sollicitudine, | Qui sine uxorc est sollicitus est que sunt domini, qui cum uxore est | sollicitus est que sunt mundi y quomodo placeat uxori y et divisus est. | Qui habent uxores, sint ib tamquam non habentes; | vos sine solicitudine esse;
p. 147: Martha Martha, sollicita es et turbaris erga plurima. | Maria optimam partem elegit. | peccatori dedit Deus affluenciam; | ut congreget. Et hec vanitas et cassa sollicitudo mentis.
p. 148: Nolite solliciti esse in crastinum ; crastinus enim dies sollicitus erit sibi ipsi, sufficit enim diei malicia sua, | Si quis te percusserit | in dexteram maxillam, prebe ei alteram; et ei \ qui vult | tecum in iudicio contendere et tunicam tollere, da ei et pallium. | non reddere malum pro malo, | sed vincere in bono malum, | Si quis te percusscrtt per maxillam dextcram. prebc ei alteram (quomodo inlclligttur).
p. 149: bene locutus cum, cur me cedis? | Perb cuciet, | te dominus, paries dealbate | Si quis te percusserit in dexteram maxillam. | dexteram ad maxillam; | Dixit Dominus domino meo: Sede a dextris meis. | Leva eius sub capite meo et dextera illius amplexabitur me;
```

---

## Chunk 13-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-13-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-13-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "149.10–153.16"
divisions: "cap. 13 (heading 'CAPITULUM DECIMUM TERCIUM.' at 145.0); part 2 of 6, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1268 words; 1267 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n156–n160 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 13, part 2: [TITLE]

## ¶1 · 149.10–150.6

> [p. 149] Aliud ergo notandum misterii nobis suprema veritas per hoc addit dexteram ad maxillam; primo ergo dat nobis concipere quod racione ineptitudinis probacionis non intelligamus corporaliter genam dexteram faciei; secundo cum homo interior secundum Avicenam VI. Naturalium habet duplicem faciem, unam ad temporalia et corporalia citra ipsum et aliam ad eterna spiritualia supra ipsum, docemur in ista doctrina Salvatoris sicut in aliis referre sensum verborum suorum ad interiorem hominem, quia per dexteram bona spiritualia pociora et per sinistram temporalia minus bona recte ex verbis veritatis elicitur iste sensus: Si quis in te meliora fuerit persecutus, et inferiora ei prebe, ne vindicte pocius quam paciencie studens contempnas eterna pro temporalibus Per dexteram quidem Dei intelliguntur bona eius pociora, ut Psalm. CIX, 1: Dixit Dominus domino meo: Sede a dextris meis. Per sinistram temporalia minus bona vel eorum ydee; et isto modo intelligit beatus Gregorius illud Cant. II: Leva eius sub capite meo et dextera illius amplexabitur me; dat enim Deus bona fortune, ut expedit sustentacioni ecclesie hic in via, regimine perpetuo amplexato in patriam. Est ergo doctrina Christi quod si quis dat occasionem pro affeccione temporalium infirmando bona virtutis aut gracie, prebe ei illa temporalia, antequam ista bona gracie elabantur. Et ista doctrina per se sufficeret regimini cuiuslibet viatoris; cum enim omnes lites ac iurgia sunt pro temporalibus hic in via, videtur quod eorum parvipensio ac bonorum virtutis ut paciencie et caritatis preponderacio solliciter et debite practisata sopiret contenciones perturbantes [p. 150] ecclesiam. Unde prima Cor. XI, 16: Si quis contenciosus videtur esse inter vos, nos talem consuetudinem non habemus nec ecclesia Dei. Et fundatur ex illo Math. XII, 19 allegato de Christo ad literam: non contendet neque clamabit neque aliquis in plateis audiet vocem eius, et sumitur ab Ys. XLII capitulo.

[ENGLISH]

## ¶2 · 150.7–150.18

> [p. 150] Clerici ergo relinquentes mundum et sortem domini profitentes debent occupacionem talem dimittere, eciam remittendo iniurias in mediis, quociens sunt illate, ut patet Math. XVIII, et per consequens magis in bonis minimis. Si ergo contencio verbalis eciam circa fidem sit ecclesie doctoribus interdicta, ut II. Thym. II, 14 hec, inquit, commone: verbis contendere noli; quanto contencio onerosior, sollicicior et distraccior circa temporalia, illa ergo est morosior, plus distrahit a cultu Dei et accendendo avariciam extinguit vel diminuit caritatem iuxta illud Apostoli I. Thym. VI, 9: Qui volunt divites fieri incidunt in temptaciones diaboli.

[ENGLISH]

## ¶3 · 150.19–151.4

> [p. 150] Unde I. Cor. VI, 7: Jam quidem omnino delictum est in vobis quod iudicia habetis in vobis; quare non magis iniuriam accipitis? quare non magis fraudem patimini? Ideo commendat eos Apostolus, Hebr. XI, qui rapinam bonorum cum gaudio susceperunt. Unde Lincolniensis dicto CVIII: Ire, inquit, proprium est ob molestias et iniurias illatas libidinosus appetitus vindicte, cui opponitur sua maxime iniuriose ablata nec sub iudice cum litis contencione velle repetere. Hic tamen sunt duo fuci sophistici palliati, quorum primus dicit quod caritative prosequitur pro defensione iusticie et emendacione partis ree. Et fateor sedule contendentes prorumpunt pluries in iram atque invidiam contra suos adversarios, zelo vindicte et libidine dominandi pocius accensi quam caritative corripiendi vel ecclesie proficiendi; et sic omittendo officium eis debitum ex ira dicunt contra doctrinam Christi, Math. V, fratribus plus quam racha, et quod sic dicens falsum dicat, palliant. Ex hoc liquet, quod non tantum visum vel diligenciam apponit quietus a placito ad emendandum proximum vel se ipsum, sicut facit ad temporalia repetendum, sed causa quare pocius [p. 151] est negligens in officio sibi a Christo iniuncto et per consequens incurrit utrobique malediccionem Domini, quia Jerem. XLVIII, 40 scribitur: Maledictus qui facit opus Domini negligenter.

[ENGLISH]

## ¶4 · 151.5–151.39

> [p. 151] Unde quia tales pastores conversi in lupos rapaces fingere possent innocenciam ovinam in taliter strangulando subiectos, ideo secundum doctrinam Christi Math. VII, 16: A fructibus eorum cognoscetis eos. Possumus igitur intenciones eorum iudicare per opera, ut quod non inordinate diligunt bonum subditorum sed caritative ipsos subditos ad bonum glorie si sint in capitulo Apostoli Act. XX, 33: Argentum, inquit, et aurum aut vestem nullius cupivi sicut ipsi scitis. Et si obmittunt spiritualiter lucrifacere filiis principaliter questui intendentes et decidentes a caritate fiunt lupi rapaces. Et quomodocunque videtur quod taliter prosequentes temptantes Deum dimittentes tutam viam paciencie eligunt ambiguam ex qua de sibi dubio corruent a caritate et gracia que est infinitum peius quam omnium bonorum fortune perdicio. Unde quidquid dixerimus, videtur quod temporalium ceca cupiditas sit in causa, et illa indubie sapit negocium seculare a clero prohibitum; II. Thym. II scribitur: Nemo militans Deo implicat se negociis secularibus. Ex modo ergo conversacionis sensibilis iudicari potest probabiliter intencio conversantis, ut si circa questus temporalium imponit sollicitudinem laborum et finem licium, signum est evidens, quod est precipua causa eorum. Finis ergo vel fructus post nactum dominium aut possessionem docet quod huiusmodi non gracia correpcionis et profectus ecclesie sed propter zelum vindicte aut libidinem dominandi tam sedule prosequitur. Si enim propter bonum ecclesie, tunc defenderet possessiones nactas ad maiorem utilitatem ecclesie quam adversarius quem prosequitur. Aliter enim zelo proprietatis exponunt se periculo, ubi ex sibi dubio foret utilius ecclesie quod bona dicta forent per adversarium occupata. Non ergo est Christi discipuli et specialiter clerici secundum racionem proprietarii in causa tam ambigua litigare.

[ENGLISH]

## ¶5 · 151.40–153.7

> [p. 151] Similiter, dato quod temporalium repeticio in foro contensioso foret licita, non ex hoc sequitur quod clerico. [p. 152] Nullus enim talis debet habere quitquam civiliter sed pure ex gracia, non oneratus ad possidendum aliquid pro distribucione facienda pauperibus sed contemplative, vivendo de vite neccessariis contentus, ut dicit Apostolus I. Thym. VI. Sicut ergo non sequitur: Procreacio carnalis est licita, ergo clerico; sic non sequitur: Talis secularis occupacio est licita, ergo clerico; et patet destruccio huius fuci. Et per hoc tollitur secundus fucus gentilis quo dicitur quod nisi ecclesiastici pro iure suo sic animose contenderent, periret regimen et ius ecclesie, sic Romani ex paciencia iniurie quam Christus docet Math. V increpant legem Christi, ut diffuse prosequitur Augustinus epistola V ad Marcellinum. Sed quantum ad istud, certum est ex fide quod secundum legem Christi optime regeretur respublica, quia maxime ad Dei beneplacitum, ut patet in fine libri tercii, cum utrobique servaretur implecio mandatorum et per consequens maxime ad rei publice comodum. Et patet quod falsum assumitur, quia exclusa proprietate temporalium a clericis ut in primitiva ecclesia, et tota civilitate devoluta ad laicos, foret (si non fallor) maior virtutum ubertas et maior in republica temporalium copia quam est modo, quia innumerabiles lites talionis, leges ac occupaciones superiorum ad faciendum eis iusticie complementum humanitus excecant prelatos ecclesie ad seculariter faciendum, dum exasperant laicos ad inutiliter contendendum et constituunt prepositos non ad divinum officium sed seculi negocia peragendum. Et sic utrobique tam clerici quam laici forent in virtutibus copiosiores et populi in temporalibus habundanciores; tunc enim exclusa foret radix peccati de domo Domini et laici multiplicantes temporalia qui eis oportunius possent intendere, ut tangitur capitulo... huius libri, et per consequens in omni genere bonorum foret tota ecclesia undique fertilior, et sic politica legis Christi ducens ad hunc finem foret optima, quia pro bono communi utilior. Consideret ergo fictor huius fuci quomodo pretergrediens mandatum Domini cadit in hoc a iure, si quod habuerit; [p. 153] consideret secundo quomodo utilius foret ecclesie regi secundum institucionem primariam quam Christus docuit quam secundum institucionem cesaream, et videbit quod inconveniens visum sequi ex doctrina Christi non foret nisi restitucio ecclesie ad statum quem Christus docuit, quem oportet de fide concedere esse edificacionem ecclesie.

[ENGLISH]

## ¶6 · 153.8–153.16

> [p. 153] Legamus ergo doctrinam Christi Luc. VI, 27: Diligite inimicos vestros, benefacite hiis qui oderunt vos, benedicite maledicentibus vobis, orate pro calumpniantibus vos et qui te percusserit in unam maxillam, prebe ei et alteram. et ab eo qui aufert tibi vestimentum et tunicam, noli prohibere, omnia te petenti tribue, et qui aufert que tua sunt non repetes. Hec est lex in qua stat edificacio ecclesie, ut patet de eius cremento primevo; et defectus fidei notat eius practicam.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference Pastors are to (151.5).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 149:
30. Cod.: regine.
36. Cod.: non enim.
---
28. St. Gregorii Opp. tom. IV, pag. 297, Cf. et Reg. Pastor. part. III, cap. XXVI, Admon. XXVII.

p. 150:
13. Cod.: noli deest.
---
6. Is. XLII, 2.

p. 151:
12. Cod.: 24.
21. Cod.: fit. In marg.: Temporalium ceca cupiditas.
---

p. 152:
33. Numerus capituli deest.
---
13. See above pag. 148.
16. De Civili Dominio I, cap. XLIV, pp. 394 seqq.

p. 153:
33. Cod.: ipsum ecclesie.
---
17. De Civili Dominio I, cap. XLIV, p. 394 seqq.
35. Vide supra.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 149: bene locutus cum, cur me cedis? | Perb cuciet, | te dominus, paries dealbate | Si quis te percusserit in dexteram maxillam. | dexteram ad maxillam; | Dixit Dominus domino meo: Sede a dextris meis. | Leva eius sub capite meo et dextera illius amplexabitur me;
p. 150: Si quis contenciosus videtur esse inter vos, nos talem consuetudinem non habemus nec ecclesia Dei. | non contendet neque clamabit neque aliquis in plateis audiet vocem eius, | commone: verbis contendere noli; | Qui volunt divites fieri incidunt in temptaciones diaboli. | Jam quidem omnino delictum est | vobis quod iudicia habetis in vobis; quare non magis | iniuriam accipitis? quare non magis fraudem patimini? | qui rapinam bonorum cum gaudio susceperunt. | proprium est ob molestias et iniurias illatas libidinosus appetitus vindicte, cui opponitur 10 sua maxime iniuriose ablata nec sub iudice cum litis contencione velle repetere.
p. 151: Maledictus qui facit opus Domini negligenter. | fructibus eorum cognoscetis eos. | et aurum aut vestem nullius cupivi sicut ipsi scitis. | Nemo militans Deo implicat se negociis secularibus.
p. 153: Diligite inimicos vestros, benefacite hiis qui oderunt vos, benedicite | maledicentibus vobis, orate pro calumpniantibus vos et qui te percusserit in unam maxillam, prebe ei et alteram. et ab eo qui aufert tibi vestimentum et tunicam, noli prohibere, omnia te petenti tribue, et qui aufert que tua sunt non repetes. | Deum super omnia esse diligendum et proximum sicut se ipsum. | In hiis, | duobus mandatis universa lex dependet | et prophete, | plenitudo legis sit dileccio | Dotati quid legere debeant. | ipsam ecclesie.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **12-d** (pp. 139–143): none
- **12-e** (pp. 143–145): none
- **13-a** (pp. 145–149): none
- **13-b** (pp. 149–153): p. 150 *fundatur*
