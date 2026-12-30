# Translation brief: civ-dom-2 10-d–11-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-10-d.md chunks/civ-dom-2/wyc-civ-dom-2-11-a.md chunks/civ-dom-2/wyc-civ-dom-2-11-b.md chunks/civ-dom-2/wyc-civ-dom-2-11-c.md` once and fix what it reports.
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

## Glossary (the 1732 rows these chunks use; the full file is GLOSSARY.md)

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
| viator | wayfarer | One still on the road, not yet in the homeland. Loserth: "a traveller on earth". Pilot. |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| canoniste | canonists | Beside *decretiste* "decretists". |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| provecciores doctores | more advanced doctors | Beside *moderni doctores*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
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
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. (2 sites). |
| affeccio proprietaria | proprietary affection | |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| prescripcio | prescription | The legal title by long use. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| procurator; procuratrix | proctor | Pollard's word. |
| legalitas | legal standing | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| censura | censure | (4 sites). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| commercium; commercari | trade; to trade | |
| conducentes | those who hire them | Ruled 2026-09-28. |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| redditus elemosinarii | revenues of alms | As *redditus* "revenues" (§C *proventus* row). |
| religiosi | the religious | Members of the orders. |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| curia romana | the Roman curia | |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| insolubilia | insolubles | The logicians' paradoxes of self-reference. |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). |
| contribules | countrymen | Lev. 25:17 (DR). |
| franchisia | franchise | |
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
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| vendicacio | claim | |
| diffamare | defame; (of good report) spread abroad | By sense: ch. 8 uses both and the note at first use says so. |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. |
| terminative | terminatively | Paired with *reputative / subiective*. |
| scandalizari | be scandalized | The passive; the active row stands. |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regulus | kinglet | |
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
| caritas obiectiva / subiectiva | objective / subjective charity | |
| esse essenciale | essential being | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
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
| signanter | pointedly | as earlier chunks; no row. |
| dux (exercitus) | general | the pope as general of the church militant. |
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
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| sumitur pro | is taken for | Supposition language. Pilot. |
| famosior | best-known [sense] | Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| contingens ad utrumlibet | contingent either way | T. p. 364. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| redarguere | to refute | T. p. 365. |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| glosare | to gloss | Interpret so as to remove the difficulty (T. p. 366). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| citra fidem | short of faith | The contrast with *ex fide*: held on evidence, not as faith teaches. |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| citra Christum | short of Christ | As *citra fidem*. |
| glosa | gloss | The noun beside *glosare*. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| laureola | aureole | The theologians' special crown (of virgins, martyrs, doctors). Ruled 2026-10-02. |
| impetrare | obtain (by request) | Ruled 2026-10-02. |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| compossibilis | compossible | |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| incommunicans / incommunicantes (*nature*) | that do not communicate (with one another) | None predicated of, or shared with, another (Godhead, body, soul). Not "incommunicable": keep the participle. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| novelli | the newer [doctors] | |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| protervus | obstinate | |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| minoracio | lowering | |
| humiliacio | humbling | |
| regnacio | reigning | |
| immediate | without intermediary | The scholastic sense, ⛔ not "at once". |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suppositum | supposit | |
| omagium | homage | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. |
| pars discretiva | discrete part | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| moderniores loquentes | the more modern speakers | |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| supposibilis | that can be supposited | |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| peiorare / peioracio | make worse / worsening | |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| comprehensor | comprehensor | The blessed, against *viator*. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| insolubilitas | inextricability | As *insolubiliter*. |
| peccabilis | able to sin | |
| passionatus | subject to passion | |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| mobilis / mobilitas | movable / movability | Of Christ's humanity (ch. 7). |
| passibilis | passible | |
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. |
| immobilis / immobilitas | immovable / immovability | |
| res racionis | thing of reason | |
| significatum | significate | Kept apart from *signatum* "thing signified". |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| forma substancialis | substantial form | |
| exclusiva | the exclusive [proposition] | |
| redarguere / redargucio | refute / refutation | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| reputacio | estimation | |
| habitacio | habitation | |
| exceptiva | exceptive [proposition] | Beside *exclusiva*. |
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
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| negacio (constituent of the person) | negation | The moderns' account: a person = nature + negation of dependence. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| racio substancialis | substantial account | As *racio individui* "account". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| incommunicabilis existencia | incommunicable existence | Richard of St Victor's definition of person. |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| negacio preposita toti | a negation placed before the whole | The negation governing a whole proposition. |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| substancia | substance | Beside *substancia prima / secunda*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| incompetens; incompetencia | unfitting; unfittingness | Not "incompetent". |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| cedere (in) | give way (into) | Of the bread passing into the body. |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| famosius | as best known | The adverb of *famosior*. |
| quintimembris | fivefold | Cf. *trimembris*. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| essencialiter | essentially | A mode adverb, one word. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| dogmatisare | teach as dogma | Of the *moderni*. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| bonificacio | bettering | Of the bread made better, not destroyed. |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. |
| insolidus | unsolid | Of the modern doctors' fantasy. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. |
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
| predicatum infinitum / finitum | infinite / finite predicate | |
| qualitas secunda | second quality | Beside *qualitas prima*. |
| immediatus; immediacio | immediate; immediacy | With nothing between; the adjective and noun of *immediate* "without intermediary". |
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
| zizania | cockle | Douay–Rheims (Matt. 13:25). Ruled 2026-09-28. |
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| conducere / conductus | hire / one hired | the hired keeper against the civil lord deputed by God. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| provocacio | provocation (appeal) | the canonists' synonym for appeal, set beside attestaciones and appellaciones. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| predari / depredacio / predatum | plunder / plundering / what is plundered | kept apart from rapere / rapina (rob / robbery) and predo (robber), all three in one argument. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| intrusor / intrusio | intruder / intrusion | the third condition of just conquest; intrusion follows sin as civil lordship follows grace. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| diffamacio | ill repute | noun of diffamare; defamation suggests the act of slander. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| inpertinens | irrelevant | recurring in the argument on succession and dignity. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| practica / praxis | practice | against contemplacio / speculacio. |
| animacio | animation | the giving of animal life in generation. |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| policia iudicialis / regalis | the judicial polity / the regal polity | the two polities of chs. 26–28, rule by judges against rule by kings; adjective kept literal so the pair reads as one. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| divisio immediata | immediate division | a division without a middle; beside the ruled immediatus. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| nobilitas / ignobilitas / nobilis / ignobilis | nobility / ignobility / noble / ignoble | the chapter's key pair; ignobility kept as a noun for the argument. |
| catheticus (noun) | cathetus | Witelo's perpendicular from the thing seen; Poole notes the original's perpendicularis. |
| ancilla | maidservant | Douay's word in Jer. 34:9, kept outside scripture. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| domestici | those of the household | taken as the parish clergy among their own people, against the friars; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| anathema / anathematisari | anathema / be anathematized | the exclusion from the mystical body, set against excommunicacio (exclusion from the sacraments); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| nobilis / marca (coins) | noble / mark | a mark is two nobles; C note 43-c n. 3; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| redarguere (of persons) | rebuke | the row gives refute (of arguments); Grosseteste rebuking the friars is not a refutation. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| deponens (noun, 410.31); deponentes | the deposing; deponents | witnesses' statement in a judgement. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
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
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| inhonorare / dehonorare | dishonour (both) | Wyclif uses them as one verb; Douay dishonoured for inhonorastis (John 8:49). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| antistes | bishop | Ambrosiaster's word; as presul, kept apart from episcopus only by a note if needed. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| glosatores | glossators | the canonists who gloss the decretal. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. |
| architectonice | architectonically | adverb beside architectorius (potestas). |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| sarcina (temporalium) | load | paired with onerare burden. |
| signare (logical) | designate | naming the subject of an argument. |
| inydoneus | unfit | of a man provided to a cure. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| ancillari | serve as a maidservant | the verb of ancilla (its row); the church as handmaid to the world. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| apostasia monastica | monastic apostasy | founded on the monk's vow, Wyclif's charge. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| autentica | the Authentic | the Authenticum inserted in the Code; kept apart from the autenticus row. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| census | tax | tribute paid to rulers, beside tributum tribute (Matt. 17). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| residencia procuratoria | residence by proctor | under the procurator row. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| denunciacio (sacerdotis) | denunciation | the public announcement of an excommunication; not a sacrament (174.20). |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| intoxicare | poison | of the church infected by the excommunicate. |
| presentacio / presentare | presentation / present | to a benefice. |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| tenere in capite | hold in chief | tenure in chief; the king as the pope's tenant. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| lex papalis | the papal law | set against the law of Christ as a third law. |
| incarceracio | imprisonment | the subject of the chapter's close; no row. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| excomunicacio passiva | passive excommunication | excommunication as undergone, against the excommunicator's act. |
| in neutris | in neutral things | things neither commanded nor forbidden by God. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. |
| dotator | endower | the agent of dotacio endowment. |
| circumpalpitare | flutter about | of seduced seculars. |
| incomunicabilis (of the excommunicate) | one not to be communicated with | Matt. 18:17; communion sense, not the unshareable row. |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| precepta neutra | neutral precepts | under the in neutris row. |
| recompensacio | recompense | the condition of a good dispensation in Hugh. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| strictitudo | strictness | the founders' particular austerities. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| plantaria | plantings | recurring figure of growth. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| insolubile (singular) | an insoluble | tagged under the insolubilia row; the row could list the singular. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| glossa extraordinaria | the extraordinary gloss | Wyclif's jibe at the glossa ordinaria. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| modus sacramentalis essendi | the sacramental mode of being | Damascene's inexplicable mode. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. |
| modus essendi (extensivus, multiplicatus, materialis) | mode of being | the second way's argument turns on separable modes. |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| symoniace hereticus | simoniacal heretic | the adverb renders as the adjective; under the simonia row. |
| anathematicus / anathematizatus | anathematized | under the anathema row. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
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
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| cathechizacio | catechizing | the teaching the priest owes the secular before alms. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. |
| significancia (panis et vini) | signifying | beside signancia (its row). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| inpeticio (heresis) | impeachment (of heresy) | the commons' accusation. |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. |
| desperatus (desperate substancie) | disparate | of kinds that cannot be one; not despaired. |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| percuntacio | question | Arnulf's five questions. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| signum patens | open seal | sub signo patente sui capitanei: the head of the order's sealed answer, as letters patent; kept apart from the signum row (sign). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| celebritas | renown | the temple's renown (fuit celebre) against the renown of the virtues. |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. |
| incomposite | incompositely | the sacrament without composition, pure nothing. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| cathegorice / sincathegorice | categorematically / syncategorematically | the logicians' pair, beside the sinkategoremata row. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| curiales | courtiers | the pope's household in Bernard; no row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| actus neutri | neutral acts | under the neutra / in neutris rows; tagged neutra. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). |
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
| elongari / elongacio | be removed / removal | distance from the state of innocence and from the heavenly life. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. |
| conducticius (domus) | hired | beside presbiteri conducticii hired presbyters. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| desperati | men past hope | not the logicians' desperatus (disparate). |
| testificacio (gracie) | testimony | the three signs of grace. |
| parum potens | little able | the sense of pauper admitting degrees. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| paupertas habitualis | habitual poverty | the five degrees. |
| conduccio | hire | beside prestacio lending (prestare row). |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| renunciacio evangelica | evangelical renunciation | beside abdicacio; no row. |
| strictitudo (penalis) | strictness | already ruled as strictitudo usus strictness of use; extend to strictitudo alone. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| felicitas | happiness | beside the ruled felicitas vie; kept apart from beatitudo blessedness, which alternates with it in the same sentences. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| incomposibilis | incompossible | the consummate happiness cannot stand with riches. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| instinctus | instinct | special promptings of those who hold primacy. |
| excepcio (dominati) | exception | the reserving of part of what is held. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| coronati | the crowned | the tonsured, who wear the clerical crown. |
| terminus magistralis | a term used in the masters' way | a school term. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| conductorius | hirer | the tenant who hires a house, owner of its use without civil lordship; beside the conducere / conducticius rows; no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| locare / conducere (pair) | let / hire | the letting and hiring pair; conducere has its row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| subministratorie | as under-ministers | beside the ministratorie / administratorie rows; no row. |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| vesania | madness | vivendo in vesania, of the cleric who deserts poverty; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| recompensa | recompense | tagged under the recompensacio row. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| elongacio (equivoca) | removal | tagged under elongari / elongacio; the Trinity removed from the created totality. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. |
| deponere | deposit | the third of promittere, fide iubere, deponere; not depose (the deponens row). |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| pro modo | for the present | modo, now; not by measure. |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| deponere | CONTEXTUAL depose / deposit | the row has deposit; Wyclif's three senses (degrade or testify; lay up treasure or give gage; the logicians' depositio) need depose beside deposit, C note. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. |
| columba (the church) | the dove | Song 6:8; the editor glosses columbe i.e. ecclesie. |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| negociator evangelicus | evangelical dealer | under negociatores; the cleric's trade. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| bonificare | make good | circumstances make an act good accidentally. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. |
| natura infecta | infected nature | fallen nature, from which polity is brought in. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| potestas exortativa | exhortative power | against coactive power. |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| irreligiosus | irreligious (not of an order) | beside religiosi; the editor's foot would add et religiosis. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| frenofactivus (artifex) | bridle-making (craftsman) | Aristotle's bridle-maker under horsemanship. |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| iurisdiccio civiliter coactiva | civilly coactive jurisdiction | beside the potestas civiliter coactiva row. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| indisponere | indispose | civil lordship unfits the cleric for the offices of Jer. 1:10. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| columpne ecclesie | pillars of the church | Peter and Paul (Gal. 2:9). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| inpossessionatus | possessioned (in- intensive, put in possession) | the second fox is the endowed clergy; not privative, cf. the inpropriare row. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| cum paribus | other things being equal | the cum istis paribus row without istis. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| largitor | giver of largesse | kept apart from dator giver and donator bestower. |
| subdominus | under-lord | the pair of capitalis dominus chief lord; beside the subdominans row. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| terminus iuris | a term of law | the chapter's question. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| deteriorare | worsen | kept apart from peiorare make worse, beside the deterioracio row. |
| ceteris paribus | other things being equal | the rows hold cum paribus / cum istis paribus only. |
| inpertinens (nobis) | does not belong to us | the irrelevant row does not fit forgiveness that is God's. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| potencia indebilitabilis | a power that cannot be weakened | Aristotle, De anima III. |
| corona (clericalis) | crown | the tonsure; one word through the sign passage. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| solitudo | solitude (inside Hos. 2:14 and Job 39:6 too, against Douay wilderness) | the argument turns on the word; G note. |
| conventuales | conventuals | against exclaustrales. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| inperticio / inpertiri | imparting / impart | the distribution of goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| filius predestinacionis | son of predestination | beside filius adopcionis. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| inercia (Bernard, languor inercie) | inertness | the inercia row (ineptitude, want of skill) misreads Bernard; accidia (sloth) and pigricia (idleness) hold the nearer words. |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| racio venie | the ground of forgiveness | by the racio meriti row. |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| gratificare (ad denarium) | favour (make pleasing) | the householder does not favour the idlers with the penny; C note. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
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
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| indisposicio quintuplex | fivefold unfitness | under the indisposicio row. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| contraria immediata | immediate contraries | logic; just and unjust, virtue and vice. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| citra condignum | short of the condign | the schoolmen's formula for God's punishing. |
| filius regni / filius dyaboli / filii gehenne / filii amicicie | son of the kingdom / son of the devil / sons of Gehenna / sons of friendship | recurring set beside filius predestinacionis. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| salus (eterna) | salvation | untagged; beside the salvacio row, to be ruled whether one English serves both. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| purgatorium | purgatory | no row. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| felicitati | those made happy | the souls in purgatory assured of blessedness; beside the felicitas row. |
| incorrigibiliter | unerringly | of Christ the head intending suffrage; not incorrigibly. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| vulpecula | little fox | Song 2:15, as 15-a and 20-a render it; no row. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| decime, quindene (granted to the king) | tenths, fifteenths | royal taxes; the decime row has tithes. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| suspensive | by hanging | or by suspension; C note. |
| dominium capitale fructiferum | a fruitful chief lordship | the king's reserved title that still yields. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| curialis (Roman law) | curial | member of a town council bound to its burdens; the curiales row (courtiers) does not fit; G note. |
| curia (Roman law, with fiscus) | curia (the town council) | neither the Roman curia nor a law court; G note. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| potestas revocativa | power of revoking | the lords' reserved power over endowments. |
| in dominico | in demesne | held in one's own hands. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| purgative / invasive | by way of purging / by way of attack | the two defences against a charge of heresy. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| dissimulare (servire) | make a pretence of | beside dissimulacio (peccati) overlooking; C note n. 12. |
| signa (equivoca) | terms | neither signum sign nor signa stages. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| ius omagii | the right of homage | the vassal's obligation, from baptism. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| prima veritas | the first truth | of Christ. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| modus corripiendi (hortative, coactive) | manner of reproving (by way of exhortation, coactively) | the chapter's division. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| ordines celebrare | celebrate orders | of ordaining; keeps the word of the mass. |
| omagiarius | liegeman | one who has done homage; beside omagium. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| inpetere (debitores) | implead | at law. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| autenticare (seculares) | authenticate | verb of autenticus. |
| purgacio (in capitulo, sinodo) | purgation | canonical purgation. |
| fortificacio (racionis) | strengthening | of an argument. |
| inficere (conclusionem) | impugn | play with infert; under the inficiari row, not infect. |
| sensibiles (men troubled in logic) | men given to the senses | not perceptible; beside proprietarii sensibiles. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| regnicole (sui) | inhabitants of his kingdom | the regnicole row, singular kingdom. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| legalis (conclusio) | legal | grounded in the canons. |
| absit hec, nisi | far be these things, unless | C note. |
| insolubilitas (scripture sacre) | indissolubility | the row's inextricability misses the play with dissolvere (undo) and John 10:35. |
| insolubilis (conneccio) | insoluble | a bond that cannot be loosed; insolubile argumentum 106.12 the same word. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| casus (in casu) | case, in a case | the exceptional case assigned in law. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| signative (sanctus) | by way of sign | with subjectively and by way of effect; the row's significatively is of predication. |
| alienata (hec temporalia, before Silvester) | alienated | kept apart from, not taken from; C note. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| famosus (modus loquendi famosus sanctorum) | well-known | adjective beside the ruled famose / famosior; untagged here. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| inveteracio | inveteracy | the third support of Antichrist's party, the custom's age (vetustas, 9.12). |
| practisare | reckon with | literally put into practice; C note. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| minera (blasfemie) | the mine (of blasphemy) | the vein where blasphemy lies, answering radix 2.28. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| logica baptiste / logica divina | the logic of the Baptist / the divine logic | Wyclif's name for tropical predication: John denies he is Elias in person, Christ grants he is Elias in figure. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| obieccior (deo) | more set against God | comparative of obiectus; sense uncertain. |
| electores | electors | the cardinals who elect the pope; recurs through ch. 3. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| indisponere (se) | make oneself unfit | the vicar of Christ limed in the devil's net. |
| inpetracio | impetration | grants obtained by petition at the curia. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| cardinalatus | cardinalate | the office of cardinal; no row. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| archicristiani | arch-Christians | those reputed the chief of Christians. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| obiective (pati) | as the object | suffer as the object of the stoning; A abiective. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| archidiaconus | archdeacon | the fourth torturer; punned on archidiabolus arch-devil. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| protelacio (vite) | prolonging | the accessory cause of Paul's appeal. |
| patencia | plainness | the plainness of the danger; A potenciam. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| perplexus | perplexed | the moralists' perplexity, caught where either course is a sin; C note. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| displicencia (de vita mala) | displeasure | the definition of penance; displicere be displeased. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| rector | rector | the beneficed curate, set against the simple priest; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| archidiabolus | arch-devil | pun on archidiaconus (AC so read); no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| strictitas | strictness | BC strictitudinem both times; render as the strictitudo row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| profunditas | depth | the third dimension of the bread, a body by Aristotle's quantity; no row. |
| aqua benedicta | holy water | recurs through ch. 17; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| proceres | great men | kept apart from the magnates row. |
| silvestricare | run wild | of the part of England least obedient; no row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| elemosinans populus | the people who give alms | verbal use, beside the noun elemosinans almsgiver. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| callide / subdole, subdolus | cunningly / craftily, crafty | kept apart. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| dogma (novum) | dogma | beside dogmatisare teach as dogma. |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. |
| protervire | be stubborn | with protervus stubborn, Douay at 2 Tim. 3:4; the protervus row has obstinate, which is kept here for obstinatus 44.23. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| lubricitas | proneness to slip | noun beside lubricus prone to slip. |
| appetere | crave | kept apart from affectare desire. |
| propinare | give to drink | the poisoned cup. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| valencia | worth | of the sects' claims. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus essencialis | essential defect | the thesis; no row for bare defectus. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| condicio essencialis | essential condition | secundum omnem suam condicionem essencialem, according to its every essential condition. |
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
| denunciare, denunciacio (absolucionis) | announce, announcement | the priest declares God's absolution; the denunciacio row is of excommunication; declare not used because declarare is make clear. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| neutri (homines) | men of neither side | belonging to neither pope; not the neutra row. |
| incorrigibilis (of a prelate) | beyond correction | ironic; the incorrigibiliter row's unerringly does not fit. |
| citra deum | short of God | below God; beside the citra condignum row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| illegius | not a liege | of friars who own another lord; C/T note. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| obstare principiis | withstand the beginnings | a tag from Ovid. |
| capitale crimen | capital crime | the crime of the head; capitalis has several rows. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| cetus (cardinalium) | assembly | kept apart from collegium college. |
| modificacio, modificare (confessionis) | modification, modify | Innocent III's change to confession; no row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| crimen omissionis | the crime of omission | beside peccatum omissionis the sin of omission. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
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
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| eligere (of Christ, and of a good) | choose | elect kept for the cardinals; one Latin word, C note 09 n. 1. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omissio (Christi) | omission | a way of teaching, not the sin. |
| omnisciencia | omniscience | no row. |
| zizanicus | of cockle | adjective of the zizania row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| sapere (perfeccionem, imperfeccionem) | savour of | recurs; no row. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| in articulo (capcionis) | at the point of | beside in necessitatis articulo. |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. |
| medicina | medicine | the remedy against the two popes; recurs, no row. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| petulancia (carnis) | wantonness | contrary of the counsel of chastity; no row. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| insolencia, insolens | insolence, insolent | of sins and of mind; no row. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| incola | inhabitant | of the friars as residents under the lords' protection; no row. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| dissensio (paparum) | dissension | the title says Schism; the word stays dissension beside contencio and discordia. |
| contencio | contention | no row. |
| incolorate | without colour | without pretext of right; C note. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| plantacio | planting | Douay plant inside Matt. 15:13; plantaria has plantings. |
| schisma; scismaticus | schism; schismatic | no row. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| simoniacus; symoniace | simoniac; by simony | beside simonia and symoniace hereticus. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| eleccio (summi pontificis) | choice | the choosing of Christ, playing on papal election; C note 04 n. 3. |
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
| domesticari | be tamed | beside domestici, of the household (370.28); no row. |
| gratitudo (religionis Cristi) | gratitude | the row has kindness received; here the pair of ingratitudo; G note. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| stercora temporalium | the dung of temporal goods | Phil. 3:8; as in Fund. sect. and Apost. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| securare | assure | verb beside securus secure; no row. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| maturiacio (apostematum) | ripening | of an abscess coming to a head; no row. |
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
| reprehendere | rebuke | sixth kind of consent; redarguere varies between rebuke and refute in the rows. |
| exteri | outsiders | those outside the order who defend it; T note. |
| impossibilire | make impossible | rare verb. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| devium (noun) | byway | a way off the road, against sequela; no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| terminari (ad) | have its term in | of intention and devotion; no row. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| sub non gradu | below any degree | literally under no degree; C note. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| monachus | monk | the second sect; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| catheclismus fidei | cataclysm of faith | the overwhelming of trust in hired witnesses; C note. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| perquirere (sibi) | acquire | of stipends and of the world; not the perquirere purchase row (land). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| error patulus | open error | no row. |
| communis opinio | the common opinion | set against the faith; by the opinio row. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| dyaconatus; dyaconus | diaconate; deacon | no row. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| purgacio, expurgare | purging, purge | of a sect; no row. |
| seminarium (dissensionis) | seed-bed | no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| terminare (an institution) | end | as at 249.3; no row. |
| electi | the elect | beside predestinati; no row. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| capacitas (hominum) | capacity | all that a man can do for God; no row. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| infectivus | which infect | by the inficere family. |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| fortitudo (the gift, the cardinal virtue) | fortitude | card ruling; fortis stays strong. |
| clemencia (trinitatis, sancti spiritus) | clemency | kept apart from misericordia mercy and pietas piety. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| devium | byway | kept apart from exhorbitare stray from. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| extremum (relacionis) | extreme | either of the two terms of the espousal. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| facere fidem | produce faith | carry conviction; C note. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| eleccio (presumpta) | presumptuous choice | under the eleccio (ceca) row; C note. |
| dyabolus incarnatus | a devil incarnate | of a bad superior; no row. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| gratis (offendere) | wantonly | without cause; C note. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| citra honorem dei | short of God's honour | beside the citra fidem row; C note. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| inercia | ineptitude | Want of skill (*in-ars*), of an argument (*patet inercia … concludere*, "it is plainly inept to conclude"); not *accidia* "sloth". |
| perplexus | perplexed | The moral-theology sense: bound to sin whichever way one turns. Ruled 2026-09-28. |
| monita | admonitions | |
| indebitare se | to make oneself a debtor | Sense doubtful; C note (*Dial.* 85.15). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| conversacio | manner of life | "conversation". |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| irreligiositas | irreligion | Ruled 2026-10-02. |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| subdominans | holding lordship under | Beside *dominari*. |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| signa (of an argument) | stages | |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| presbiteri conducticii | hired presbyters | |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| monstracio | muster | |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| argumentum ad hominem | argument to the man | |
| habitus fidei | habit of faith | |
| pars quantitativa | quantitative part | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| persona successiva | successive person | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| gracia gratificans | grace that makes pleasing | |
| deputacio | deputation | |
| responsalis | the respondent | |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| indisposicio | unfitness | Noun of *indispositus*. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| perplexitas | perplexity | The noun beside *perplexus* "perplexed". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| signaculum | seal | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| incompossibilis | incompossible | Beside *compossibilis*. |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| exequie | exequies | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| auctoritas | authority | |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| archivicarius | archvicar | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| decretiste | decretists | The commentators on Gratian. |
| officiarii | officers | |
| religiositas | religiousness | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| primogenitura | primogeniture | |
| criminosus | criminous man | |
| Lincolniensis | Lincoln | Robert Grosseteste, bishop of Lincoln (S note at first occurrence), as in *De ecclesia*. |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| preeminencia | preeminence | Kept apart from *primatus* "primacy". |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| Cestrensis | the Chester [chronicler] | Ranulf Higden, *Polychronicon* (S note at first occurrence in a chunk). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| policia | polity | |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| neutra | neutral things | Things neither commanded nor forbidden (obedience *in neutris*). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| demereri | to demerit | |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| bonificare | make good | |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| procuratorium | proctor's mandate | |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| capitalis eleccio | the chapter's election | |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| proventus | proceeds | Kept apart from *redditus* "revenues". |
| decimacio | tithing | |
| decimantes | tithe-payers | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| papatus; racio papatus | papacy; the nature of the papacy | |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| est dare | one may posit | |
| insolubiliter | inextricably | Kept apart from *insolubilia* "insolubles". |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| postponere | set aside | "put after". |
| recitare | recite | To report, rehearse. |
| narrare | relate | |
| feria | day of the week | *feria septima* "the seventh day of the week". |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| ioculacio | jesting | |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| scandalizare (the saints) | defame | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| septipedalis; septipedalitas | seven feet long; seven-foot length | |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| evangelisacio | preaching of the gospel | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| obiectus (noun) | objection | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| lubricus | prone to slip | |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| famose | in the well-known way | The positive beside *famosius*. |
| signum materiale | material sign | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| infecte (loquendo) | imperfectly | C *logice* in another hand. |
| concordancie (legum) | concordances | |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 10-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-10-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-10-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "110.22–114.3"
divisions: "cap. 10 (heading 'CAPITULUM DECIMUM.' at 97.0); part 4 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "976 words; 976 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n117–n121 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 10, part 4: [TITLE]

## ¶1 · 110.22–111.11

> [p. 110] Nec dicat quis secundo de monasteriis religiosorum: Multi sunt boni et multi mali, et non est iustum quod boni cum malis in penis participent, ymmo posito quod isti sunt mali, boni et digni hiis temporalibus possunt illis succedere. Patet quoad primum quod iustum est innocentem puniri pro iniusto sui generis, cum Christus iuste punitus pro suis fratribus. Et primo De Civitate Dei capitulo IX declarat Augustinus quod iusti et predestinati puniuntur temporaliter pro debitis prescitorum, specialiter cum illis commixti a fraterna correpcione torpescunt. Et utinam istud peccatum presbiteros eciam non invadat. Si non fallor, omissio correpcionis fraterne est causa tocius sequentis erroris ecclesie. Verum tamen non quelibet ablacio civilis dominii religiosorum est eis penalis, sed religionem recte servantibus foret alleviamen deponens sarcinam devocionem in Deum tendencium retardantem, infirmioribus contra [p. 111] peccatum multiplex medicina. Ideo et ipsi deposita mundi solicitudine alienacionem temporalium affectarent et seculares nonnisi amorem fraternum et religiosorum utilitatem et contra sensualitatem eorum ad Christi paupertatem constringerent: hoc enim esset utile toti ecclesie. Nemo ergo debet proximum peiorare sed insolentem invitum caritative corrigere, ut sic iuvantes se mutuo discamus preterire temporalia ut non omittamus eterna. Et indubie hoc servarent religiosi quantumcunque boni successerint tenendo striccius viam apostolicam et renuncciando civili dominio.

[ENGLISH]

## ¶2 · 111.12–111.21

> [p. 111] Ex istis colligitur tercio quod omnes leges prohibentes ablacionem bonorum ecclesie intelligunt de ablacione iniusta, et omnes leges dicentes alienacionem bonorum ecclesie non posse esse legittimam intelligunt primam conclusionem de alienacione bonorum ab ecclesia catholica que est vera sponsa Christi; vel si de aliqua ecclesia particulari intelligant oportet quod modificetur negacio, ut supra, quod non potest legittime fieri non peccato supposito vel iuris modo et ordine observato. Aliter enim leges forent inpossibiles, obvie sibi ipsis.

[ENGLISH]

## ¶3 · 111.22–111.27

> [p. 111] Unde XVI, questione I Possessiones, narrantur tres casus in quibus licet alienare, aliter enim ecclesia non potest alienare vel vendere bona ad sui utilitatem, cum omnis vendicio dicit alienacionem venditi, quod esset nimis honerosum ecclesie. Unde omnis actus per quem transfertur dominium dicitur alienacio.

[ENGLISH]

## ¶4 · 111.28–112.2

> [p. 111] Sed largius accipitur tercio Decreto De Rebus Ecclesiasticis non alienandis, ut patet per Hostiensem in Summa ibidem questione I, de conduccione ypoteca emphyteusi, ut infra eodem, alienacionis in Autenticis De non alienandis et permutandis. Ista igitur vera et legalis sentencia non est contra ecclesiam sed pro [p. 112] utilitate sicut et eius practica secundum formam iuris.

[ENGLISH]

## ¶5 · 112.3–112.15

> [p. 112] Unde dico cum Lincolniensi Epist. XI de quodam monacho ad curam animarum diaconum inydoneum cum suis complicibus presentante: “Si, inquit, essent veri amatores Christi Jesu, non me sed mecum in hac parte corriperent, non me sed mecum in hac parte dampnarent.” Non enim qui adhibet placencia sensui petulantis ad deteriorandum animam, sed qui ista subtrahit vel modeste corripit, ut anime lucrifaciat, vere amat. Hucusque autem nichil dixi, unde offensam clericorum incurrerem, nisi quod domini temporales possunt meritorie dirigere ad legis Christi observanciam. Et indubie nedum debent illud de fide concedere sed supposito devio gaudenter appetere, sicut Leo papa appeciit ab imperatore.

[ENGLISH]

## ¶6 · 112.16–113.8

> [p. 112] Et si queratur casus in quo domini temporales possunt legittime auferre mobilia et immobilia ab ecclesiastico delinquente, dico quod solum in isto casu quo eis habitualiter abutatur, tunc enim eo ipso cadit in heresim; ut verbi gracia posito quod pertinaciter verbo vel opere defendat, quod edificacio ecclesie stat principaliter in accumulacione bonorum fortune; hoc enim est scripture sacre contrarium (ex XXXIX capitulo). Vel posito quod verbo vel facto pertinaciter dogmatiset quod ecclesiasticus principaliter debet cure mundi intendere, hoc eciam est scripture sacre contrarium, quia implicat Deum non esse a nobis super omnia diligendum. Vel tercio generaliter quando obmissione debiti vel commissione indebiti inficit habitualiter residuum Christi ecclesie; et sic nonnisi propter heresim debet ecclesiasticus spoliari per potenciam coactivam. Quod autem tunc licet, patet XXIII, questione VII Quicunque, et est racio Augustini ibi canonisata in terminis istis composita: Cum res quelibet terrena non recte a quoquam possideri possit, nisi vel iure diviso quo cuncta iustorum sunt, vel iure humano quod in potestate est regum terre; sed heretici neutro istorum modorum possident iuste quitquam sed iure humano iussi sunt a temporalibus que occupant spoliari, [p. 113] ut patet condicio de hereticis lege Cuncti heretici, ergo illud est licitum. Unde et illud practisatum est de Templariis anno primo regis Edwardi secundi, ut narrat quedam cronica De Gestis Anglorum XLII capitulo: Templarii, inquit, de heresi et aliis criminibus enormibus accusantur et ad instinctum regis Francie tamquam suspecti capiuntur et incarcerantur in Francia et in Anglia, et omnia bona eorum confiscantur.

[ENGLISH]

## ¶7 · 113.9–114.3

> [p. 113] Cum ergo tota communitas clericorum possessionatorum potest infici heresi, manifestum est quod residuum ecclesie potest meritorie ab ipsis temporalia subtrahere. Notet queso statum clericorum considerans dicta de heresi VII capitulo, et notet opinionem ac conversacionem clericorum hodie; et videbit (si non fallor) quod maior pars nostrum sit sanctis apostolis pro sabbato sue infidelitatis deterior. Verisimile quidem est michi quod Petrus, Johannes et ceteri apostoli tunc plus Christum dilexerant, pro lege Christi maiori discrimini se obiecerant, nec plus inperfecte fidem Christi discrediderant quam nos clerici facimus hiis diebus. Cum ergo ex concordi doctorum sentencia apostoli tunc fuerant infideles, tota fide ecclesie in beata virgine residente, manifeste videtur quod tota multitudo cleri possessionati potest simul cadere in infidelitatem ac in heresim, et per consequens potest legittime a temporalibus spoliari, sicut fuisset racionabile spoliasse apostolos, si cum paribus fuissent tunc dotati et in sua infidelitate vel heresi obstinati. Non ergo nisi propter heresim sunt clerici taliter spoliandi. Sed oportet notare modum loquendi scripture de hoc termino nisi. Quandoque enim tenetur inplicabiliter exceptive, ut IV. Reg. IV, 2: Non habeo ancilla quitquam in domo mea nisi parum olei quo ungar, quandoque vero tenetur condicionaliter negative, ut Gall. VI, 14: Michi autem absit gloriari nisi in cruce domini nostri Jesu Christi. Et sic sumitur nisi pro si non, quod non sit gloriandum in alio, sed quod non est gloriandum christiano, si non in cruce domini nostri Jesu Christi, et sic sumitur nisi pro si non, ut [p. 114] concordat gramatica sepius in scriptura. Et sic intelligo quod nemo debet quitquam facere nisi in caritate.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 110:
7. Cod.: spirituale.
26. In marg.: Solucio.
---
29. St. Augustini, Opp. tom. VII, pag. 8.

p. 111:
9. In marg.: Insolens corripiendus.
15. In textu: limitatam; correxit in marg.: legitimam. In marg.: Leges prohibentes ablacionem temporalium sunt modificande et quomodo.
23. Cod.: in quibuslibet alienare.
28. Cod.: Decretis.
29. Cod.: non deest.
30. Cod.: idem; ib. Cod.: ut conduccione.
31. Cod.: amphitheatri.
---
22. Cap. LXI.
28. Decreti Sec. Pars, Causa XII, Quaest. II, cap. XXII (?)
29. Summa Hostiensis mihi ad manum non est.
31. Collat. Secunda, De non alienandis rebus ecclesiasticis. Auth. Coll. I, tit. VI, Novell. VI: Alienationis autem nomen generalius ideo posuimus, ut prohibeamus venditionem . . . et extensam emphytheusim, que non procul ab alienacione consistit.

p. 112:
---
23. De Civili Dominio I., pag. 285.

p. 113:
18. Cod.: obicerent.
30. In marg.: exceptive.
32. In marg.: Condicionaliter.
---
1. Quid sibi vult hec lex: Cuncti heretici (?) Rectius ut videtur Urgentis in senium vel Cum secundum in Sexto.
13. Cf. supra pag. 58—60.

p. 114:
23. In marg.: Protestacio doctoris.
27. In marg.: Protestacio auctoris.
---
8. V. lib. I. cap. 42.
19. L. I. cap. 37, p. 269.
31. V. Protestationes mag. Johannis Wikleff in cod. Univ. Prag XI. E. 3. ed. Höfler, Anna von Luxemburg, Denkschriften der Wiener Akademie XX, 149.
35. Lib. I. cap. 42, p. 342.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 110: gladium dominorum | iusti et predestinati puniuntur temporaliter pro debitis | prescitorum, specialiter cum illis | commixti a fraterna | correpcione torpescunt.
p. 111: Ablacio civilis dominii prodesset religiosis; et declaratur modus. | Insolens corripiendus.
p. 112: essent'? veri amatores Christi Jesu, non me sed mecum in hac parte corriperent, non me sed mecum in hac parte dampnarentP | Cum res quelibet terrena non recte a quoquam possideri possit, nisi vel iure diviso quo cuncta iustorum sunt, vel iure humano | quod in potestate est regum terre;
p. 113: de heresi et aliis criminibus enormibus accusantur | et ad instinctum regis Francie \ tamquam suspecti capiuntur et incarcerantur in Francia et in Anglia, et omnia bona eorum confiscantur. | Non habeo ancilla quitquam in domo mea nisi parum olei | quo ungar y | Michi autem absit gloriari nisi in cruce domini nostri Jesu Christi. | si non,
p. 114: non intendo personam aliquam diffamare vel in dehonoracionem vel dedecus status papalis quitquam asserere ac aliquem clericum esse nunc pro illo peccato puniendum temere | affirmare, sed istas veritates quas leges et cronice referunt recitare, et ex illis condicionales vel de possibili veritates sequentes ex legibus recitare. Nec video quomodo illud offenderet pias aures.
```

---

## Chunk 11-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-11-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-11-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "114.4–118.30"
divisions: "cap. 11 (heading 'CAPITULUM UNDECIMUM.' at 114.0); part 1 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1260 words; 1259 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n121–n125 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 11, part 1: [TITLE]

## ¶1 · 114.4–114.26

> [p. 114] Quia maior pars doctorum excluditur per nostros clericos, dicentes quod solus papa qui non potest deficere debet ipsos ultimate corrigere et sic antequam ipse nos correxit non debere laici correccioni subiacere, ideo restat illud discutere. Declaratum est quidem superius et hic supponitur quod ipse potest cum Petro in heresim cadere et per consequens a laicis corripi et deponi, et multo evidencius a correpcione clericorum exterorum eciam de propria curia deficere; et per consequens clerici possent cum papa avaro ad destruccionem particularis ecclesie vel regni quod incolunt sic facere cum pecunia partem suam, quod minetur perturbacionem reipublice et enervacionem religionis christiane. Unde igitur habet se dubitabiliter, utrum domini temporales possunt legittime in aliquo casu papam corripere vel punire. Et videtur ex dictis XXXVII capitulo plane sequi quod sic. Nam quacunque persona ecclesiastica habitualiter abutente diviciis domini temporales possunt auferre ipsas legittime, et cum dominus noster papa est una persona ecclesiastica, videtur quod domini temporales possunt in hoc ipsum inpetere; consequens impossibile, cum tunc ad destruccionem ecclesie membra insurgerent contra caput.

[ENGLISH]

## ¶2 · 114.27–114.34

> [p. 114] In illa materia protestor publice quod non intendo personam aliquam diffamare vel in dehonoracionem vel dedecus status papalis quitquam asserere ac aliquem clericum esse nunc pro illo peccato puniendum temere affirmare, sed istas veritates quas leges et cronice referunt recitare, et ex illis condicionales vel de possibili veritates sequentes ex legibus recitare. Nec video quomodo illud offenderet pias aures.

[ENGLISH]

## ¶3 · 114.35–115.6

> [p. 114] Primo ergo suppono ex dictis XLII capitulo tercii libri papam esse quantumcunque peccabilem, et tunc [p. 115] concedenda est conclusio tamquam necessaria, quod domini temporales possunt legittime ab eo auferre divicias, nedum ne ipsum inordinate moveant obiective vel usualiter stante clerici dominio sed auferre ab eo quoad perpetuam carenciam civilis dominii, sive sint mobilia sive inmobilia racione ecclesie propriata.

[ENGLISH]

## ¶4 · 115.7–116.21

> [p. 115] Probatur legibus, racionibus et exemplis. Legibus sic: Potest papa legittime puniri a laycis, posito quod fuerit a fide devius, sed potest esse a fide devius, ergo sic potest puniri legittime. Maior patet distinccione XL: Si papa, ubi sic: Si papa sue et fraterne salutis negligens deprehenditur inutilis et remissus in operibus suis et cetera. Huius culpas redarguere presumat mortalium nullus, quia cunctos ipse iudicaturus a nemine est iudicandus nisi deprehendatur a fide devius. Ecce cum exceptiva implicat secundum logicos patet quod, posito casu deprehensionis quod a fide deviet, ab alia parte ecclesie debet argui. Et noto quod lex dicit non propter reprehensionem sed propter deprehensionem papam debere correpcioni subici; potest enim cardinalis propter ambicionem aut invidiam reprehendere papam iustissime. Presumpcio ergo foret nimia propter quodcunque iudicium falsum pape ecclesiam ipsam redarguere vel punire. Sed posito quod a fide pertinaciter deviet, sicut facit quicunque defendens pertinaciter quodlibet peccatum mortale, ut patet ex dictis VII et VIII capitulis, iuxta canonem cum deprehenditur in infidelitate, debet corrigi, quia aliter mineret periculum nimis magnum ecclesie, cum iustus Christi ex fide vivit, ut dicit Apostolus cum propheta. Minor argumenti patet in decretis distinccione XIX, ubi narrat Athanasius papa nacione Romanus temporibus Theodrici regis nutu divino percussus, eo quod communicasset sine consilio episcoporum vel presbiterorum. Ex quo evidenter capitur quod licet ecclesie, posito quod papa pertinaciter incidit in culpam consimilem vel maiorem, auferre ab ipso quecunque bona temporalia, cum hoc sit pena mitissima. Ymmo posito quod clerici [p. 116] sint desides, in hac parte laicorum est fidem Christi et iura ecclesie contueri. Unde distinccione LXXIX Nicholaus papa statuit istam legem: Si quis pecunia vel gracia humana aut populari aut militari tumultu sine concordi et catholica eleccione cardinalium et sequencium religiosorum clericorum fuerit apostolice sedi intronisatus, non apostolicus sed apostaticus habeatur, liceatque cardinalibus et aliis clericis Deum timentibus et laicis illum invasorem anathematisare et humano auxilio a sede apostolica repellere. Quod si hec infra urbem perficere nequeunt, apostolica auctoritate extra urbem congregati, loco quo eis placuerit eleccionem faciant, concessa electa auctoritate eligendi et disponendi res et utilitatem sancte Romane ecclesie iuxta qualitatem temporis quasi intronisatus sit. Ex ista sancta et indispensabili lege ecclesie patet quod, posito quod papa fuerit patenter et pertinaciter a fide devius, licet residue parti ecclesie, ymmo laicis ipsum deponere. Si enim licet in novello errore, nedum sensibiliter intoxicante ecclesiam, obstare minori ab usu eligendi, quanto magis practisato maiori facinori in effectum.

[ENGLISH]

## ¶5 · 116.22–116.29

> [p. 116] Et iste est casus inter octo casus quos recitat glossa ordinaria XXIII, questione V Principes (ut recitavi superius), in quorum quolibet laici habent iurisdicionem in clericis. Si ergo licet practisare hanc potestatem in capite demerente, multo magis in qualibet communitate vel persona que foret ipso inferior. Et revera si ambicio talis fuerit generaliter in ecclesia sic punita, longe aliter quam modo proficerentur prepositi etc.

[ENGLISH]

## ¶6 · 116.30–117.5

> [p. 116] Unde paucas practicas ad huius legis evidenciam prodest inserere. Narrat enim Cestrensis in suo Policronico libro V capitulo VIII quomodo Symacho papa post Anastasium succedente ordinabatur et alius papa Laurencius nomine cum eodem; quibus contendentibus fiebant in urbe cedes quam plurime. Sed cum ambo ad iudicium Theodrici convolassent, decrevit rex ut qui eorum prius fuisset ordinatus vel cui maior pars favisset eligencium, ille [p. 117] pontificium obtineret, quod quidem iudicium Symachum pretulit. Unde et Paschasius dyaconus in penam purgatorii ad serviendum balneis post mortem positus fuerat, quia parti Laurencii contra Simachum usque ad finem vite sue favit, sicut narrat Gregorius in libro Dialogorum.

[ENGLISH]

## ¶7 · 117.6–117.24

> [p. 117] Item, libro capitulo XIV narrat de Johanne papa XII Agapiti successore quomodo pater eiusdem Johannis Albericus nomine, cum esset potens in urbe Romana, induxit nobiles urbis ad iurandum quod mortuo papa Agapito filium suum Octavianum in papam eligerent. Quod et factum fuit. Et vocatum est nomen eius Johannes. Qui fuit venator et totus lubricus, adeo ut publice feminas teneret. Quamobrem aliqui cardinalium Othoni Saxonum imperatori per litteras suaserunt, ut Romam veniens ecclesie scandalo subveniret. Hoc papa percipiens nasum consiliantis et manum scribentis illam epistolam abscidi fecit. Unde, cum frequenter per clerum et imperatorem monitus corrigi noluisset, depositus est de papatu et Leo loco eius subrogatus, sed imperatore recedente intrusus est quidam Benedictus. Quapropter imperator rediens tamdiu urbem obsedit, donec Benedictum sibi redderent et Leonem restituerent. Hic Leo propter minaculum Romanorum qui suos passim intrudebant statuit, ut nullus papa efficeretur, nisi de consensu imperatorum.

[ENGLISH]

## ¶8 · 117.25–117.28

> [p. 117] Et libro V capitulo CV patet quomodo celebrato consilio Constantinopolitano presente rege Carolo concessum erat regi Carolo ius eligendi pontificem et sedem apostolicam ordinandi.

[ENGLISH]

## ¶9 · 117.29–118.8

> [p. 117] Item in eodem VI, capitulo XIX narrat, quomodo absente Othone imperatore Crescencius consul urbis Rome et patricius quendam perniciosum hominem nomine Placentinum intrusit, quem Johannem papam XVII nominavit. Sed Otho reddiens illum eiecit et Silvestrum secundum [p. 118] substituit. Qui quamvis prius monachus Floriacensis fuerat, deinde dimisso habitu diabolo fecisset omagium, ut sibi prospera provenirent; postea in tantum sciencia et litteratura fuit proficiens ut episcopus Remensis fieret, de hinc archiepiscopus Ravennatensis et demum Romanus pontifex; finis tamen felicitas quam in extremis ex misericordia omnipotentis dei obtinuit cetera vite sue incommoda recompensavit.

[ENGLISH]

## ¶10 · 118.9–118.22

> [p. 118] Item, XXVII eiusdem VIᵗⁱ narrat de multis paparum deposicionibus reciprocis; inter alia narrat quomodo quidam Benedictus papa cum esset rudis litterarum alium papam ad exequenda officia ecclesiastica substituit, quod cum multis displiceret superinductus est tercius qui vicem duorum expleret; uno itaque contra duos, duobusque contra unum de papatu altercantibus, Henricus imperator illis depositis Bambergensem episcopum, qui Clemens secundus dictus erat, instituit; coegitque Romanos iurare quod nunquam sine consensu suo Romanum eligerent antistitem. Sed et iste Benedictus papa depositus apparuit cuidam post mortem sub effigie monstruosa cum cauda scilicet asinina et capite ursino, asserens procul dubio taliter se apparere qualiter prius vixerat.

[ENGLISH]

## ¶11 · 118.23–118.30

> [p. 118] Item capitulo XXVIII eiusdem VIᵗⁱ narrat de quodam presbitero nomine Graciano, qui data pecunia papatum obtinuit. Sed Henricus imperator pro sedando scismate Romam veniendo (quo eciam testatur quod ioculatores a domo sua amovit et que illis prius dare consueverat pauperibus errogavit), dictus Gracianus quamvis eidem Henrico coronam auream obtulisset, convictus tamen de symonia deponitur et alius subrogatur.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 114:
23. In marg.: Protestacio doctoris.
27. In marg.: Protestacio auctoris.
---
8. V. lib. I. cap. 42.
19. L. I. cap. 37, p. 269.
31. V. Protestationes mag. Johannis Wikleff in cod. Univ. Prag XI. E. 3. ed. Höfler, Anna von Luxemburg, Denkschriften der Wiener Akademie XX, 149.
35. Lib. I. cap. 42, p. 342.

p. 115:
12. Cod.: reprehenditur.
16. Cod.: posite.
21. Cod.: iustissimum.
22. Cod.: iudicium fraternum.
37. In marg.: hoc.
---
11. Decreti Prima Pars, Dist. XL, cap. VI.
28. Rom. I, 17.
31. Cap. IX.

p. 116:
1. Cod.: licet in hac parte laicorum est.
6. Cod.: sedis.
22, 23. Cod.: glossator Dinarius.
24. Cod.: quodlibet.
33. Cod.: succedente; in marg.: Quomodo pape per imperatores depositi sunt et quomodo ius eleccionis paparum ad imperatores devolutum est
36. Cod.: colassent.
---
2. Cap. IX.
22. Cf. Glossam ad decretal. Principes ad vocem Intra ecclesiam.
31. Polychronicon l. c. tom. V, pag. 308.

p. 117:
1. Cod.: obtinet.
9. Cod.: ad monstrandum.
16. Cod.: scribentis ista manifesta.
30. Cod.: imperatori.
31. Cod.: pecuniosum.
32. In marg.: intrusit; ib. Cod.: Johannem XII.
---
6. Libro VI, cap. VIII, tom. VI, pag. 452.
25. Recte libro V, cap. XXVII, tom. VI, pag. 266. Ibidem rectius: Adrianus . . primus celebravit secundum concilium Constantinopolitanum trecentorum quinquaginta patrum. Aliud concilium celebravit in urbe Roma cum centum quinquagina patribus, presente rege Karolo. Cui concessum fuit tunc ius in electione summi pontificis . . .
29. Recte cap. XIV, tom. VII, pag. 62.

p. 118:
1. Cod.: Florianensis.
4. Cod.: Romensis.
5. Cod.: Ratoensis.
8. Cod.: recompensant.
16. Cod.: Rabegensem; Cestrensis: Ramburgensem.
---
1—7. Higden, lib. VI, p. 66.
9. Cap. XX, ibid. pag. 630—631.
23. Ibid. pag. 148.
24. Fugit auctorem, Gratianum fuisse e tribus pontificibus paullo ante nominatis.
31. Coelestinus V et Bonifacius VIII. Polychronicon VIII, p. 284.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 114: non intendo personam aliquam diffamare vel in dehonoracionem vel dedecus status papalis quitquam asserere ac aliquem clericum esse nunc pro illo peccato puniendum temere | affirmare, sed istas veritates quas leges et cronice referunt recitare, et ex illis condicionales vel de possibili veritates sequentes ex legibus recitare. Nec video quomodo illud offenderet pias aures.
p. 115: Si papa, | Si papa sue et fraterne salutis negligens | deprehenditur inutilis et remissus in operibus suis | Huius culpas | redarguere presumat mortalhtm nullus, quia cunctos ipse iudicaturus a nemine est iudicandus nisi | deprehendatur a jide devius. | iustus Christi ex fide vivit, | Athanasius papa nacione Romanus temporibus Theodrici regis nutu divino percussus, eo quod communicasset sine consilio episcoporum vel presbiterorum.
p. 116: Si quis pecunia vel | a-racia humana aut populari aut militari tumultu sine | concorai et cathohca eleccwne cardinahum et sequencium | re Hgj osorum clericorum fuerit apostolice sedi intronisatus, non apostolicus sed apostaticns habeatur, liceatque cardinalibus et aliis clericis Deum timentibus et laicis illum invasorem anathematisare et humano auxilio a sede apostolica repellere. Qiiod si hec infra urbem perficere | nequeunt, apostolica auctoritate extra urbem congregati, loco quo eis placuerit eleccionem faciant, concessa electa auctoritate eligendi et disponendi res et utilitatem sancte Romane ecclesie iuxta qualitatem temporis quasi intronisatus sit. | Symacho papa post | Anastasium succedente ordinabatur et alius papa Laurencius nomine cum eodem; quibus contendentibus fiebant in urbe cedes quam plurime. Sed cum ambo ad iudicium Theodrici | convolassent, decrevit rex ut qui eorum prius fuisset ordinatus vel cui maior pars favisset eligencium, ille | Apostaticus quis reputabitur. | glossator Dinarius.
p. 117: pontificium obtineret, qnod quidem iudicium Symachum pretulit. Unde et Paschasius dyaconus in penam purgatorii ad serviendum balneis post mortem positus fuerat, quia parti Laurencii contra Simachum usque ad finem | vite sue favit, sicut narrat Gregorius in libro Dialogorum. | pater eiusdem Johannis | Albericus nomine, cum esset potens in urbe Romana, induxit nobiles urbis ad iurandum quod mortuo papa Agapito | filium suum Octavianum in papam eligerent. Quod et factum fuit. Et vocatum est nomen eius Johannes. Qui fuit venator et totus lubricus, adeo ut publice feminas teneret. Quamobrem aliqui cardinalium Othoni Saxonum imperatori per litteras suaserunt, ut Romam veniens | ecclesie scandalo subveniret. Hoc papa percipiens nasum consiliantis et manum scribentis illam epistolam abscidi | fecit. Unde, cum frequenter per clerum et imperatorem monitus corrigi noluisset, depositus est de papatu et Leo | loco eius subrogatus, sed imperatore recedente intrusus | est quidam Benedictus. Quapropter imperator rediens tamdiu urbem obsedit, donec Benedictum sibi redderent et Leonem restituerent. | celebrato con- | silio Constantinopolitano presente rege Carolo concessum | erat regi Carolo ius eligendi pontificem et sedem aposto- | licam ordinandi. | Crescencius consul urbis | Rome et patricius quendam perniciosum hominem nomine Placentinum intrusit, quem Johannem papam XVII nominavit. Sed Otho reddiens illum eiecit et Silvestrum secundum
p. 118: cum esset rudis litterarum alium papam ad exequenda officia ecclesiastica substituit, quod cum multis displiceret super inductus est tercius qui vicem duorum expleret; uno itaque contra duos, duobusque contra unum de papatu altercantibus, Henricus imperator | HUs depositis Bambersensem episcopum, qui Clemens se- | r t v cundus dictus erat, instituit; coegitque Romanos nirare quod nunquam sine consensu suo Romanum eligerent antistitem. Sed et iste Benedictus papa depositus apparuit cuidam post mortem sub effigie monstruosa cum cauda | scilicet asinina et capite ursino, asserens procul dubio taliter se apparere qualiter prius vixerat. | nomine Graciano, qui daia pecunia papatum | obtinuit. Sed Henricus imperator pro sedando scismate | Romam veniendo | dictus Gracianus quamvis eidem Henrico coronam aur^am obtulisset, convictus tamen de symonia deponitur et alius subrogatur. | Q m ^ e ^ esimum predecessorem suum ad cedendum papatui | subdole induxit. et quod papa quilibet cedere posset | constitucionem fecit edere; quam constitucionem Celestino | cedente papatui ipsemet effectus papa postea revocavit. | De quo Celestinus papa ita prophetavit: Ascendisti ut vulpes, regnabis \ ut leo, morieris ut canis.
```

---

## Chunk 11-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-11-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-11-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "118.31–122.23"
divisions: "cap. 11 (heading 'CAPITULUM UNDECIMUM.' at 114.0); part 2 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1087 words; 1087 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n125–n129 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 11, part 2: [TITLE]

## ¶1 · 118.31–119.22

> [p. 118] Item, libro capitulo XXXVII narrat de Bonifacio papa qui Celestinum predecessorem suum ad cedendum papatui subdole induxit, et quod papa quilibet cedere posset constitucionem fecit edere; quam constitucionem Celestino cedente papatui ipsemet effectus papa postea revocavit. De quo Celestinus papa ita prophetavit: Ascendisti ut vulpes, regnabis ut leo, morieris ut canis. Ita sane [p. 119] contigit quod dictus Bonifacius rigide regens generosos quosdam de Columpna cardinales deposuit, regi Francorum in multis non solum obstitit, sed cum totis viribus deponere insudavit. Ergo senescallus regi Francie Wilelmus de Longareto dictus et fratres eius de Columpna predicti confederatis viribus Bonifacium comprehenderunt, et in equum effrenem versa facie ad caudam sine freno posuerunt et sic discurrere usque ad novissimam fatigacionem permiserunt ac tandem fame necaveruut. Licet autem iste modus puniendi verisimiliter fuerat illegalis, tamen verisimile est quod iste papa propter peccata preterita iuste fuit passus. Et patet quod non ex nudo tali facto arguitur preeminencia in facie ecclesie superantis, ut non opportet: Si papa coronans imperatorem pedibus coronam deponit, ut narrat Cestrensis libro VII capitulo XXIII, quod ex hoc fuit superior imperatore; sed econtra, si post ministracionem coronacionis laverit eius pedes vel ostenderit signum humilitatis aliud, tunc secundum testimonium Christi Luc. XXII capitulo foret maior. Maioritas vero clerici non penes fastum vel eminenciam in facie seculi sed penes signum humilitatis debet attendi.

[ENGLISH]

## ¶2 · 119.23–119.35

> [p. 119] Ex istis historiis patet quod christianissimi imperatores papas corripere possunt a fide devios, sicut lex sentenciat, si in ablacione naturalium ac sui officii, multo evidencius in ablacione civilis dominii, quod videtur esse ab ecclesiastico maxime elongatum. Non enim plus est hoc de per se racione nostri Romani pontificis, quam fuit de racione pontificatus Petri et aliorum sanctorum, cum pontificatus illi fuerint consimilis racionis. Cum ergo dicti principes corripientes ex uno latere verisimiliter erant iusti et dicti pontifices correpti ex alio latere pro causa correpcionis notorii peccatores, verisimile est quod dicte correpciones saltem pro maiori parte erant legittime, cum fuerunt conformes legi ecclesie.

[ENGLISH]

## ¶3 · 119.36–120.8

> [p. 119] Et confirmatur ex hoc quod Damascenus papa accusatus purgavit se cum XII episcopis, II, questione V Omnibus; quomodo ergo purgarent se coram ecclesia vel persona nisi iurisdicioni eius ut sic se submitterent, [p. 120] ut dictum est superius Leonem papam se subiecisse imperatori, II, questione V Nos si? Et si dicatur quod ex humilitate hoc fecit, revera tantum virtuose atque legittime, et cum papa debet esse maxime humilis, fecit ut debuit, et per consequens licet corripere eciam papam delinquentem. Ecclesia enim in cuius nomine fit correpcio est quacumque persona infinite superior, et si papa non tenetur ad consilium.

[ENGLISH]

## ¶4 · 120.9–120.21

> [p. 120] Ex istis legibus practisatis colligitur quod nec secularis nec clericus, eciam dominus papa vel beatus Petrus capitalis Christi apostolus, ab ista lege est exemptus quin si pertinaciter peccaverit est a residuo ecclesie corrigendus, non impetuose sed prudenti moderamine ex fraterna caritate ad utilitatem sui et universalis ecclesie, nec tamquam caput ecclesie, cum casus similiter a gratificante dividit, eciam papam a Christo capite, cum nemo sine tali gracia sit membrum ecclesie et sanare pretensum caput sic mortuum et ecclesie infectivum, si fuerit parti vive notorium a Christo quem oportet esse caput ecclesie est edoctum Math. XVIII, 15: Si peccaverit in te frater tuus etc.

[ENGLISH]

## ¶5 · 120.22–121.30

> [p. 120] Unde XL distinccione super lege Si papa querit glosa ordinaria primo, si papa potest ab aliquo iudicari, et tenet quod sic, cum papa vel patriarcha Dyoscorus fuit excommunicatus. Et quoad omnes leges in contrarium allegandas dicit quod debent intelligi, nisi papa peccando alteri se ipsum subiciat. Unde tenet quod de quocunque peccato mortali notorio, dum papa sit inde incorrigibilis et scandalisatur ecclesia, potest legittime accusari, quia omne peccatum tale sapit heresim. Secundo querit doctor si papa peccante debet corripi secundam regulam correpcionis fratere, Math. XVIII: Si peccaverit in te frater tuus, cum nomine fratris quilibet christianus debet intellegi, ut patet XI, questione III ad mensam. Sed tenet racionaliter quod non debet denuncciari ecclesie crimen de ipso nisi inde poterit accusari. Et veritas est. Nam forma correpcionis est quoad papam [p. 121] diligencius observanda, non preponendo sibi peccatum nisi patenter probari poterit, eo quod debet esse sanctissimus viator. Nec oportet observare istam formam correpcionis fraterne in desperato vel verisimiliter correpcioni triplici resistente. Sic enim Petrus sciens Ananiam et Saphiram condempnandos immediate dedit finalem sentenciam, ut patet Act. V. Et sic persona vel communitate potenti peccante notorie, cui de verisimili privata correpcio non valeret, dicendum esset publice immediate sed prudenter ecclesie. Tercio querit glossa, si papa potest statuere quod non posset accusari de heresi; et tenet patule quod non posset quia ex hoc, inquit, periclitaretur tota ecclesia, ut patet XXV, questione I Sunt quidem. Ideo alias sepe dixi quod nec homo Christus Jesus nec primus angelus potest statuere quin si peccaverit puniatur. Ideo defendentes papam esse a residuo ecclesie incorrigibilem implicat blasfemando quod vel sit deus impeccabilis vel aliter diabolus obstinatus. Peccabilitas igitur remediabilis citra peccatum in Spiritum Sanctum et correptibilitas tamquam passiones convertibiles correspondent. Quicunque ergo voluerit viatorem a possibilitate correpcionis eximere, deberet primo ipsum in statu impeccabilitatis statuere. Et quoad omnes leges in oppositum allegandas, quod nulli licet papam corripere, deponere vel punire, dico quod omnes intelliguntur, quod hoc non licet ipso stante in dignitate papali vel casu iuris aut ordine pretermisso. Cum enim lex limitat casum et ordinem, quo libet hoc facere foret nimis contraria, si non ista glossa racionabili salvaretur. Et eodem modo intelliguntur leges de honore et reverencia tribuendis Romane ecclesie.

[ENGLISH]

## ¶6 · 121.31–122.23

> [p. 121] Unde videtur michi quod propter quamcunque deviacionem a fide vel heresi sit papa ab officio deponendus. Heresis, cum XXIV questione ultima dicat glossa ordinaria Johannis, quod hereticus dicitur a novem modis; primo modo quicunque est dubius in fide, [p. 122] ut Extra De Hereticis demonstratur. Secundo modo omnis scismaticus I, questione I Quisquis. Tercio modo omnis precisus ab ecclesia secundum quod excommunicatus dicitur hereticus, ut IV, questione I et II. Quarto modo omnis qui male interpretatur sacram scripturam, ut XXIV, questione ultima. Quinto modo qui novam opinionem invenit, ut infra Hereticus. Sexto modo, qui vult auferre privilegium Romane ecclesie, XXV distinccione Omnis. Septimo modo qui transgreditur precepta sedis apostolice, XIX, distinccione Nulli. Octavo modo large quicunque non tenet articulos fidei. Nono modo stricte sumitur hereticus omnis qui remotus est ab ecclesia, et secundum hoc omnis hereticus est excommunicatus, ut Extra De Hereticis ad abolendam. Decimum modum heretici addit XL distinccio Si papa. Contumacia, inquit, dicitur heresis, ut LXXXI dicitur distinccione Si qui presbiteri. Et contumax dicitur infidelis. Non autem assero, quod membra non coincidunt, sed unum scio quod quicunque pertinaciter dogma falsum scripture sacre contrarium asserit, et solum talis est hereticus, omnis quidem existens in mortali peccato et ipsum defendens post correpcionem triplicem est nimis contumax et pro excommunicato pronuncciandus.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 118:
1. Cod.: Florianensis.
4. Cod.: Romensis.
5. Cod.: Ratoensis.
8. Cod.: recompensant.
16. Cod.: Rabegensem; Cestrensis: Ramburgensem.
---
1—7. Higden, lib. VI, p. 66.
9. Cap. XX, ibid. pag. 630—631.
23. Ibid. pag. 148.
24. Fugit auctorem, Gratianum fuisse e tribus pontificibus paullo ante nominatis.
31. Coelestinus V et Bonifacius VIII. Polychronicon VIII, p. 284.

p. 119:
3. Cod.: totis visibus.
5. Recte: Nogareto.
15. Cod.: pede pedibus.
17. In marg.: post ministerium.
36. Cod.: Damascenus; Recte: Damasus
---
15. Rectius: cap. XXVI (pag. 100).
37. Cf. Decret. Sec. Pars, Causa II, Quaest. VII, cap. XXXIX.

p. 120:
6. In hac columna multa haud facile legi possunt.
7. infinite; incert; leg. in cod.
8. tenetur; incert.
11. Cod.: avita lege.
---
1. p. 117.
2. Ibid. Cap. XLI.
23 Cf. Glossam ad vocem A nemine.

p. 121:
12. Cod.: particularetur.
18. Cod.: remediabitur circa.
22. debet in textu. Correxit in marg.
31. Cod.: Unde non.
33. In marg.: Heresis.
---
33. Cap. XXVII.

p. 122:
11. Cod.: alticleros fidei.
18, 19. Cod.: membra — quod in marg.
25. In marg.: Contumacia.
26. In marg.: Excommunicacio.
29. In marg.: Defensio pertinax.
---
1. Extrav. Comm. lib. V, tit. III, cap. I. Rectius: Decret. Greg. IX, lib. I, tit. VII, cap. I: Dubius in fide, infidelis est.
2. Rectius (ut videtur): Quisquis. Cap. LXX.
14. Decret. Greg. lib. V, tit. VII, cap. IX.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 118: cum esset rudis litterarum alium papam ad exequenda officia ecclesiastica substituit, quod cum multis displiceret super inductus est tercius qui vicem duorum expleret; uno itaque contra duos, duobusque contra unum de papatu altercantibus, Henricus imperator | HUs depositis Bambersensem episcopum, qui Clemens se- | r t v cundus dictus erat, instituit; coegitque Romanos nirare quod nunquam sine consensu suo Romanum eligerent antistitem. Sed et iste Benedictus papa depositus apparuit cuidam post mortem sub effigie monstruosa cum cauda | scilicet asinina et capite ursino, asserens procul dubio taliter se apparere qualiter prius vixerat. | nomine Graciano, qui daia pecunia papatum | obtinuit. Sed Henricus imperator pro sedando scismate | Romam veniendo | dictus Gracianus quamvis eidem Henrico coronam aur^am obtulisset, convictus tamen de symonia deponitur et alius subrogatur. | Q m ^ e ^ esimum predecessorem suum ad cedendum papatui | subdole induxit. et quod papa quilibet cedere posset | constitucionem fecit edere; quam constitucionem Celestino | cedente papatui ipsemet effectus papa postea revocavit. | De quo Celestinus papa ita prophetavit: Ascendisti ut vulpes, regnabis \ ut leo, morieris ut canis.
p. 119: dictus Bonifacius rigide regens generosos quosdam de Columpna cardinales deposuit, regi Francorum in multis non solum obstitit, sed cum totis viribus deponere insudavit. Ergo senescallus regi Francie | Wilelmus de Longareto | et fratres eius de Columpna predicti confederatis viribus Bonifacium comprehenderunt 9 et in equum effrenem versa facie ad caudam sine freno posuerunt et sic discurrere usque ad novissimam fatigacionem permiserunt ac tandem fame necaveruut. | foret maior.
p. 120: Nos si? | peccaverit in te frater tuus | Si papa | cum papa vel patriarcha Dyoscorus juit excommunicatus. | nisipapa peccando alteri se ipsum subiciat. | de quocunque peccato mortali notorio, dum papa sit inde incorrigibilis et scandalisatur ecclesia, potest legittime accusari, quia omne peccatum tale sapit heresim. | Si veccaverit in te frater tuus, cum nomine fratris | quilibet christianus debet intellegi, ut patet XI, questione III | quod non debet de- | nuncciari ecclesie crimen de ipso nisi inde poterit accusari. | avita lege.
p. 121: sipapapotest statuere | quod non posset accusari de heresi; | posset quia ex hoc, | periclitaretur tota ecclesia, ut patet | XXV, questione I Sunt quidem. | quicunque est dubius in fide, | Incorrigibilis aut est Deus aut diabolus obstinalus.
p. 122: De Hereticis | ad abolendam. | Si papa. Contumacia, | dicitur heresis, | Si qui
```

---

## Chunk 11-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-11-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-11-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "122.24–125.35"
divisions: "cap. 11 (heading 'CAPITULUM UNDECIMUM.' at 114.0); part 3 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "862 words; 861 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n129–n132 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 11, part 3: [TITLE]

## ¶1 · 122.24–123.17

> [p. 122] Unde quatuor sunt gradus famosiores heretici: primus est contumacia post correpcionem triplicem fraternam; secundus est cum quis pro excommunicato in facie ecclesie legittime promulgatur; tercius est cum post promulgacionem huiusmodi facit partem cum suis conplicibus ad suam pertinaciam defendendum, et quartus cum post diffinicionem et consensum universalis ecclesie ad exterminandum membrum putridum: quod taliter inficit matrem suam, vocatur authonomatice hereticus; et iste gradus heresis est proximus qui est gradus scismaticus, differunt secundum glossam ordinariam Johannis, sicut habitus et disposicio. Unde istos quatuor gradus notat [p. 123] ecclesia, Extra De Judiciis, In antiquis, Cum non ab homine: A nobis, inquit papa, fuit ex parte tua quesitum, utrum liceat regi vel alicui seculari persone iudicare clericos cuiuscunque ordinis sive in furtu sive in homicidio vel periurio seu alio crimine sive in quibuscunque fuerit criminibus deprehensus. Consultacioni tue taliter respondemus, quod si clericus in quocunque ordine constitutus furto vel homicidio vel periurio seu alio crimine fuerit deprehensus legittime atque convictus ab ecclesiastico iudice est deponendus; qui si depositus incorrigibilis inventus fuerit, excommunicari debet; deinde contumacia crescente ex anathematis mucrone feriri; postmodum vero si profundo malorum veniens contempserit, cum ecclesia non habeat quid ultimate faciat ne possit esse ultra perdicio plurimorum, per secularem comprimendus est potestatem. Itaque ei deputetur exilium vel alia pena legittima inferatur.

[ENGLISH]

## ¶2 · 123.18–123.27

> [p. 123] Correspondenter michi videtur ex scriptura, racione et sacris canonibus, si dominus papa ex abusu potestatis fuerit in causa periculose fluctuacionis ecclesie, venerabilis cetus cardinalium vel in defectu eorum universitas episcoporum vel in defectu eorum universitas secularium dominorum debet tali abusui constanter resistere, et crescente contumacia ipsum modeste deponere et in nomine domini alium preficere, ne iam instans particularis ecclesia in defectu capitis paciatur scandalum vel ruinam.

[ENGLISH]

## ¶3 · 123.28–123.34

> [p. 123] Sunt autem signa multiplicia ex quibus infirmitas illius capitis potest clarescere: primo si in curia sua precipue intendatur negociis secularibus, lege Christi postposita, et maiori parte curie in peccatis notoriis provolute; nam fons luminis qui debet ecclesie universali splendescere, debet peccatorum nebulas aptando sibi subiecta capacia in suis domesticis fortissime dissipare.

[ENGLISH]

## ¶4 · 123.35–124.25

> [p. 123] Secundum signum est, si caput et capitanei dicte curie ambicione honoris mundi infecti et cupiditate temporalium corrupti hos exemplo perversitatis inficiant, [p. 124] inter illos lites et bella disseminant, et canino appetitu temporalia sustentacioni remotarum ecclesiarum necessaria pro fovendis suis voluptatibus ab illis subtrahant etc. Tercium signum periculosum et ruine huius ecclesie patencius minatum est, si talis papa propter negligenciam, pecunias vel favores rectores ecclesiarum particularium constituat, qui non perficiant pastoris officium; peccatum enim prelatorum est maxime nocivum ecclesie, ut patet distincione LXIII, Nemo. Ideo Christus pastum ovium verbo et opere diligentissime commendavit, ut patet Johannis ultimo e processu evangelii. Ille ergo a summo pastore summe degenerat qui fugiendo propinquius eius officio ad perficiendum hoc opus a Christo maxime commendatum amore eius minus attenditur; et post exortacionem multiplicem ista est heresis periculosissima inter omnes. Unde Leo papa, XXIV, questione III: Quid autem, iniquius quam impia sapere et sapiencioribus doctoribusque non credere. Sed in hanc insipienciam cadunt qui cum ad cognoscendam veritatem aliquo impediuntur obscuro, non ad propheticas voces, non ad apostolicas litteras nec ad evangelicas auctoritates sed ad semetipsos recurrunt. Ex talibus multis signis concludit Lincolniensis quod omnes laici in defectu aliorum debent se pro lege Christi exponere ad destruendum talem heresim si surrepat.

[ENGLISH]

## ¶5 · 124.26–124.36

> [p. 124] Et ponitur ad hoc exemplum multiplex; primo posito quod fons irrigans ortum florigerum ex putrescencia fimi inficiat radices in orto nascencium, vel aquam solitam subtrahendo vel aquam putridam ministrando, nonne foret elemosina fontem huiusmodi defecare? Olim quidem Romana curia irroravit vineam domini aqua sapiencie Salvatoris, id est, lege evangelica que est doctrina Christi, sed modo dicitur quod fodiunt sibi cisternas, que continere aquas non valent, statuendo tradiciones humanas et illas exequendo solicite ad congregandum pecunias atque dominia que Apostolus reputavit ut stercora.

[ENGLISH]

## ¶6 · 124.37–125.8

> [p. 124] Secundum exemplum est, posito quod constitutus dux exercitus nobilissimi hostibus pluribus fortissimis et [p. 125] calidissimis circumsepti, ignarus actus bellici inermes, inpotentes et desides in custodiis alienis constituat, nonne totus exercitus laboraret ad talem capitaneum inveteratum inercia deponendum? Exercitus est populus christianus cui non est salus pugnando contra dyabolum et eius membra nisi sequendo Christum in vita et doctrina, qui maxime detestatus est proprietatem temporalium et sollicitudinem circa illa.

[ENGLISH]

## ¶7 · 125.9–125.13

> [p. 125] Tercium exemplum est, posito quod ortulanus orti fructiferi securi vel gladio prescindat plantas teneras alias suffocari zizaniam sinat et alias eradicet. Nonne dominantes fructus orti insurgunt contra talem ad amovendum eum, vel deprimendum eius vesaniam?

[ENGLISH]

## ¶8 · 125.14–125.35

> [p. 125] Correspondenter, si religiosi viri prescindantur a cremento sue religionis, distracti a disciplina Christi et necessitati ad innitendum secularibus negociis propter curas irreligiosas eis inpositas, vix radice caritatis et fidei remanente; vel si clerici ex officio in negociis secularibus et contencionibus et aliis perplexionibus dyabolicis gracia perquirendi numismatis permittantur; vel tercio si doctores maturissimi volentes seminare veritatem evangelii ad fructum ecclesie prescindantur vel feriantur gladio pretense censure ecclesie vel potencia seculari: nonne seculares domini tales contra ortulanum huiusmodi defenderent et foverent? Ad iudicandum vero de talibus necesse est legem Christi cognoscere et operibus practisatis si legi Christi dissolvant diligenter attendere. Si ergo fimus temporalium foveat dictam curiam in tali nequicia, et facit prelatos existentes non ad officium prelacie sed honorem et secularitatem attendere, elemosina foret secularibus, ymmo sub pena dampnacionis deficientibus aliis fimum dictum subtrahere, capientes exemplum a Christo qui mensas numulariorum et cathedras vendencium columbas evertit, ut dicitur Joh. II.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 125: *religiosi* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 122:
11. Cod.: alticleros fidei.
18, 19. Cod.: membra — quod in marg.
25. In marg.: Contumacia.
26. In marg.: Excommunicacio.
29. In marg.: Defensio pertinax.
---
1. Extrav. Comm. lib. V, tit. III, cap. I. Rectius: Decret. Greg. IX, lib. I, tit. VII, cap. I: Dubius in fide, infidelis est.
2. Rectius (ut videtur): Quisquis. Cap. LXX.
14. Decret. Greg. lib. V, tit. VII, cap. IX.

p. 123:
1. De Judiciis; in Cod.: De diviciis.
14. Cod.: ultitate; in marg.: Clericus comprimendus per secularem quando.
29. In marg.: 1.
35. In marg.: 2.
---
1. In antiquis Decret. Sec. Pars, Caus. XII, Quaest. II, p. 7. Cum non ab homine Decret. Greg. IX, lib. II, tit. I, cap. X.

p. 124:
4. In marg.: 3.
11. In marg : Heresis periculosissima.
27. Cod.: putrescentur.
30. defedare in textu. Correxit in marg.; ib. in marg.: Olim ecclesia Romana bona.
37. In marg.: 2.
---
9. Rectius XXXIII, cap. XII.
16. Cap. XXX.

p. 125:
29. Cod.: ext͡es (exemplantes?)
---
36. Cap. IX.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 122: De Hereticis | ad abolendam. | Si papa. Contumacia, | dicitur heresis, | Si qui
p. 123: In antiquis, Cum non ab homine: A nobis, | fuit ex parte tua quesitum, utrum liceat regi vel alicui seculari persone iudicare clericos cuiuscunque ordinis sive in furtu sive in homicidio | vel periurio seu alio crimine sive in quibuscunque fuerit criminibus deprehensus. Consultacioni tue taliter respondemus, quod si clericus in quocunque ordine constitutus furto vel homicidio vel periurio seu alio crimine fuerit deprehensus legittime atque convictus ab ecclesiastico | iudice est deponendus; qui si depositus incorrigibilis inventus fuerit, excommunicari debet; deinde contumacia | crescente ex anathematis mucrone feriri; postmodum vero si profundo malorum veniens contempserit, cum ecclesia non habeat quid ultimate faciat ne possit esse ultra i5perdicio plurimorum, per secularem comprimendus est potestatem. | Clericus comprimendus per secularem quando. | Signa injirmitatis in capite papa, nota bene. Secularia negocia, ambicio, honoris mundi.
p. 124: Qiiid autem, iniquius quam impia sapere et sapiencioribus doctoribusque non credere. Sed in hanc insipienciam cadunt qui cum ad cognoscendam veritatem aliquo impediuntur obscuro, non ad propheticas voces, non ad | apostolicas litteras nec ad evangelicas auctoritates sed ad semetipsos recurrunt. | Heresis periculosissima. | Exempla pro illo ut laici se opponant heresi paparum. | Olim ecclesia Romana bona.
p. 125: Et hoc diximus,
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **10-d** (pp. 110–114): none
- **11-a** (pp. 114–118): p. 118 *superinductus*
- **11-b** (pp. 118–122): p. 118 *superinductus*
- **11-c** (pp. 122–125): none
