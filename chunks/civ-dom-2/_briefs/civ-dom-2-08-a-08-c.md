# Translation brief: civ-dom-2 08-a–08-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-08-a.md chunks/civ-dom-2/wyc-civ-dom-2-08-b.md chunks/civ-dom-2/wyc-civ-dom-2-08-c.md` once and fix what it reports.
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

## Glossary (the 1509 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| iuvencula | young girl | The church militant as Christ's young bride; kept apart from the Song's *adolescentula* "young maiden" (DR). |
| prepositura | office of superior | The abstract beside *prepositi*. |
| forisfacere | commit forfeiture | With an object, "make forfeit" (*Quatt. sect.* 249.7, 249.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| canoniste | canonists | Beside *decretiste* "decretists". |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| pseudofrater; pseudofratres | false friar; false friars | Kept apart from *pseudomonachus* "false monk". |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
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
| magnates | magnates | Ruled 2026-09-28. |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| vicarius deitatis / vicarius humanitatis Christi | vicar of the Godhead / vicar of Christ's humanity | King and priest respectively (*Dial.* 2.14–16; *Off. reg.* 13, 137). Pilot. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| curatus | curate | In the old sense: a priest with the cure of souls. Note at first occurrence per work. *Blasph.*: bare *curatores* (the parish clergy) are the same office, "curates", tagged here; the *curator* row is kept for *curator domorum* / *curatoris officium* (close-out 2026-12-25). |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| brachium seculare | the secular arm | (7 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| legalitas | legal standing | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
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
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| plenitudo potestatis | plenitude of power | The canonists' term for papal power. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| contribules | countrymen | Lev. 25:17 (DR). |
| privilegiandus | the one to be privileged | |
| autenticus / autenticacio | authentic / authentication | The key term of *Eccl.* 13. Ruled 2026-10-02. |
| leges ecclesie | the laws of the church | |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| ius divinum creatum | created divine law | against the law eternal in God. |
| lex caritatis | the law of charity | recurring; no row yet. |
| curatores animarum | curators of souls | beside prepositi animarum (rendered with the prepositi row, superiors of souls). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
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
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| influxus / influere | inflow / flow in | The head's inflow of grace into the members; not "influence" (which renders *influencia*). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| distribucio accomoda | accommodated distribution | The logicians' term. |
| compossibilis | compossible | |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| minoracio | lowering | |
| humiliacio | humbling | |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| omagium | homage | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| universitas creaturarum | the totality of creatures | |
| pars discretiva | discrete part | |
| intransitive | intransitively | |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| comprehensor | comprehensor | The blessed, against *viator*. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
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
| habitacio | habitation | |
| figura / figuratum | figure / thing figured | |
| exceptiva | exceptive [proposition] | Beside *exclusiva*. |
| conversio (of a proposition) | conversion | |
| humanitacio | humanation | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| personari | be made a person | |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| augmentacio | augmentation | Growth in quantity (Aristotle's motion of increase). |
| mocio / motus (paired) | motion (*mocio*) / movement (*motus*) | Only where Wyclif pairs them; otherwise "motion". |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| figurare | figure | Both senses: to prefigure (the lamb figured Christ) and to shape (*figurare Deum nostrum*), which Wyclif plays on; one English word keeps the pun. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| cedere (in) | give way (into) | Of the bread passing into the body. |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| organisare | form (sounds) with the organs | Of speech. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| dogmatisare | teach as dogma | Of the *moderni*. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| figuracio | figuration | Beside *figura / figurare*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| non communicans (of times) | not communicating | Of times with no common part. |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | |
| principative | principatively | Beside *principaliter*. |
| quando (the category) | the when | Beside *ubi* "where". |
| quandalitas | whenness | The abstract of *quando*. |
| diuturnitas | length | Of duration; apart from *duracio* and *mora*. |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| apostema | abscess | A recurring medical figure. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| vinculum (civile / ewangelicum) | bond | the third of Wyclif's marks distinguishing civil from evangelical lordship (title, office, bond). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| provocacio | provocation (appeal) | the canonists' synonym for appeal, set beside attestaciones and appellaciones. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| portancitas | burden-bearing | non-classical; the ass and camel figure. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| animacio | animation | the giving of animal life in generation. |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| expectancia | expectancy | the papal grant of a title to a benefice before it falls vacant; C note at first use. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. |
| mancipium / mancipare | bondman / consign as a bondman | the civil servant as property, kept apart from the ruled servus (servant) and servitus (servitude). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| accomodarius | loanee | beside prestarius (borrower) and balivus (bailiff); the one lent to for use (acomodare). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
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
| proscripcio | proscription | civil death, the outlawing that answers to excommunication. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| oblacio / oblaciones | oblation(s) | paired with decime throughout; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| inferribiliter | in the order of inference | no row. |
| habilitacio | qualifying | noun of habilitare (to qualify). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| pseudosentencia | false teaching | pairs with sentencia (teaching). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| collacio (Scripturarum) | comparison | the comparing of texts; neither sense of the CONTEXTUAL row (conferral / collection). |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| completivus | completive | the law of Christ completive of all laws. |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| hortacio (prudens) | exhortation | registrum's name for the chapter's prudens fraterna correccio. |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| honor vicarius | vicarial honour | after potestas vicaria. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| obviare sibi ipsi | run against itself | self-contradiction of a position, not the logical meet of the obviare row. |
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
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. |
| exacciones (plural) | exactions | what is levied, beside census; the exaccio row (exacting) names the act. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| ordo (of a sentence) | order | the judicial order of the canon's triad; not the clerical order. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| habilitas | fitness | the qualification that shows in work; beside the inhabilis row (unqualified). |
| facultas (theologica, philosophica) | faculty (of theology, of philosophy) | the university faculty; the third law's term. |
| presentacio / presentare | presentation / present | to a benefice. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| tenere in capite | hold in chief | tenure in chief; the king as the pope's tenant. |
| ymolaticius | sacrificial | of beasts fit for sacrifice. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| carceri mancipare | consign to prison | idiom; the mancipare row (of bondage) is not meant. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| pseudocristiani | false Christians | the print's word, kept apart from pseudochristus false christ. |
| facula | kindling (little torch) | the fuel temporal goods give the flame of greed. |
| carnifex | butcher | the warrior who kills without authority. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| comitiva | company | the honest company an alleged apostate keeps. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| capitales ecclesie | heads of the church | the great men of the church. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| figuracio | figuration | Augustine's per figuracionem, beside figura. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| glossa extraordinaria | the extraordinary gloss | Wyclif's jibe at the glossa ordinaria. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| pater spiritualis | spiritual father | ACD pater familias. |
| pseudopropheta | false prophet | Douay, 2 Pet. 2:1. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| expergefacere | awaken | the accidents awaken the soul to consider the sign. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| millenarius (sextus millenarius) | millennium (the sixth millennium) | Augustine's reckoning of the thousand years; recurs through ch. 6–7. |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| oracio dominica | the Lord's prayer | fixed phrase. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| figurancia | figuring | the act of figuring, kept apart from figura (its row) and figuracio (its row). |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| accomodacio (earum) | lending | beside acomodare (loan, lend for use). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| inpeticio (heresis) | impeachment (of heresy) | the commons' accusation. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| construccio intransitiva | intransitive construction | beside the intransitive row and predicacio ydemptica. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| celebritas | renown | the temple's renown (fuit celebre) against the renown of the virtues. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| ordo (a religious order, or the order of the church) | order | the existing ordo rows are the order of a sentence, ordo generalis / privatus, per accidens, cesareus; the plain religious sense recurs through Book III and has no row. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| firmarius | farmer | one who holds land at farm, among those who owe human debts. |
| accomodatarius | borrower | beside the ruled acomodare (lend for use). |
| desidia | slackness | kept apart from accidia sloth. |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| experimentatores | those who try them | those who make trial of the private orders; no row. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| caracter (of a rule) | character | Comestor's mark distinguishing each order's rite; tagged under the caracter row, which is ruled for the perceptible character. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| irregularis (of the professed religious) | irregular | the regular called irregular because his rule stands outside Christ's (as 01-a n. 15). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| pseudosatellites | pseudo-satellites | Antichrist's false henchmen; untagged. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. |
| pseudoapostoli | pseudo-apostles | against veri Christi apostoli. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| dignacio tua | your Worthiness | Jerome's form of address. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| directivare | direct | so the MS (editor's foot); rare verb; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| involucrum | wrapping | FitzRalph's one sense for all Christ's sayings. |
| laboricium | labour | Paul's handiwork; no row. |
| infringibilis | unbreakable | of scripture; no row. |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| instinctus | instinct | special promptings of those who hold primacy. |
| excepcio (dominati) | exception | the reserving of part of what is held. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| summus modus | the supreme mode | Augustine; the pun with ad modum respicit wants one word. |
| insuffocari | be choked | by the world. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| villa | estate | Augustine's hec villa mea est and Peter's purchase; no row. |
| vestibilia | things to wear | no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| degradari (ab ordine clericali) | be degraded | put down from the clerical order; no row. |
| septenarium | the set of seven | the seven things left in Mark 10:29, beside the octonarius row (set of eight). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| caristia | dearth | against fertilitas and copia. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| facultates (ecclesie) | resources | the church's means; the facultas rows are the university faculty. |
| honestas (clericorum) | decency | the seemliness required of clerics; no row. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| recepcio (celestis, evangelica, civilis) | receiving | the pair of dacio. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. |
| calumpnia | false charge | the gloss's feigned contradiction. |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| abnuere / abnuicio | disown / disowning | renouncing temporal goods held; kept apart from abrenunciare renounce. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| futuricio | being future | the pair of the pretericio row (being past). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. |
| columba (the church) | the dove | Song 6:8; the editor glosses columbe i.e. ecclesie. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| potestas exortativa | exhortative power | against coactive power. |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| duplices legiste | double legists | after vir duplex a double man. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| iurisdiccio civiliter coactiva | civilly coactive jurisdiction | beside the potestas civiliter coactiva row. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| columpne ecclesie | pillars of the church | Peter and Paul (Gal. 2:9). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| firma | farm | the fixed rent (editor's foot, Stubbs); beside the firmarius row. |
| gens sine capite / magna comitiva | a nation without a head / the great company | the routier bands; comitiva has its row. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| subdominus | under-lord | the pair of capitalis dominus chief lord; beside the subdominans row. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| baro / comes | baron / earl | civil dignities; comes is earl here, not count or companion. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| ethimologia / derivacio | etymology / derivation | the grammarians' method the chapter rejects. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| bestialitas | bestiality | the counterpart of heroic virtue in Eth. VII.1; untagged. |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| ydoneus | fit | the pair of the inydoneus row (unfit). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| famulus / famula | household servant / serving-woman | Bede; kept apart from servus (servant) and ancilla (maidservant). |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| pseudodoctor | pseudo-doctor | beside pseudopropheta; doctor kept as doctor. |
| pseudoantichristi | pseudo-antichrists | so printed. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| decor (vindicte, universi) | beauty | the fittingness of just vengeance to the order of things; one word for both phrases. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| ydoneitas | suitability | kept apart from habilitas fitness (its row). |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| delictum | offence | Douay's word at Rom. 5:18. |
| privacio | privation | scholastic term; carencia stays lack. |
| subiectari | have its subject (in) | the verb of subiectum. |
| insuffragabilis | beyond aid | the devil's sin with no tempter; keeps the suffragari family. |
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
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| liber carcer | free prison | the fallen state, in which the will stays free. |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| factibilitas | makeability | beside faccio. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| filius regni / filius dyaboli / filii gehenne / filii amicicie | son of the kingdom / son of the devil / sons of Gehenna / sons of friendship | recurring set beside filius predestinacionis. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| executores (testamenti) | executors | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| purgatorium | purgatory | no row. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| incorrigibiliter | unerringly | of Christ the head intending suffrage; not incorrigibly. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| calumpnia (Luke 3:14) | calumny in the comment beside Douay calumniate | the row's false charge would break the tie with the verse; G note. |
| dominium capitale fructiferum | a fruitful chief lordship | the king's reserved title that still yields. |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| supple | supply | the commentator's direction to add words. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| libertus | freedman | Roman law, then of every creature before God. |
| potestas revocativa | power of revoking | the lords' reserved power over endowments. |
| in dominico | in demesne | held in one's own hands. |
| districcio | distress | goods seizable to compel payment; G note. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| purgative / invasive | by way of purging / by way of attack | the two defences against a charge of heresy. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| pax triplex / pax suprema | threefold peace / the highest peace | of the inhabitant with God, neighbour and self. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| vicarii (chori) | vicars | paid deputies of the canons. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| firmarium | infirmary | kept apart from firmarius farmer. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| ius omagii | the right of homage | the vassal's obligation, from baptism. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| reductivus (ecclesie ad statum) | which leads back | adjective of the lords' and preachers' work of reform. |
| prima veritas | the first truth | of Christ. |
| institucio Cesaris | the institution of Caesar | the endowment, against Christ's institution. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| ius vicarium | the vicarial right | beside honor vicarius vicarial honour; the claim of the pope's place. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. |
| inpetracio | impetration | grants obtained by petition at the curia. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| directicare | set straight (our conjecture) | unknown word in the Chrysostom quotation; see the T note. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| abuti | use (a thing not one's own) / misuse | the cleric's use of a wife or of secular lordship; the alms misused by the froward. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. |
| amerciamentum | amercement | the noun, tagged under the amerciare row. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| patencia | plainness | the plainness of the danger; A potenciam. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| penitencia pecuniaria | money penance | penance commuted for money; taxant plays on the canons' penitencie taxate. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| pseudo-episcopi | pseudo-bishops | beside the ruled pseudocardinales (pseudo-cardinals). |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| facultas (si detur ydoneitas et facultas) | opportunity | not the faculty row; a CONTEXTUAL flag on facultas may be wanted. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| religio simplex cristiana | the simple Christian religion | Christ's religion without the orders' additions; beside religio communis and religio primeva. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| exorcista | exorcist | the minor order; beside the ostiarii row; no row. |
| pseudo-officiarius | pseudo-officer | beside the officiarius row; no row. |
| proceres | great men | kept apart from the magnates row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| curator (domorum; curatoris officium) | curator | kept for the play with curatus; only curatores animarum has a row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| infringibiliter | unbreakably | adverb of the infringibilis row. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| organum (dei, Cristi) | instrument | the prophets and apostles through whom God speaks; recurs in ch. 2. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| cruciata | crusade | Despenser's, 1383; no row. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| figura (of a habit or the host) | shape | not figure, the thing prefigured. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| callide / subdole, subdolus | cunningly / craftily, crafty | kept apart. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| dogma (novum) | dogma | beside dogmatisare teach as dogma. |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| propinare | give to drink | the poisoned cup. |
| sollicitudo inside 1 Pet. 5:7 | solicitude | against Douay care, by the existing scripture exception; G note. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| ut est bona | as it is good | the measure of ordered love. |
| irregularis (of a killer) | irregular | the canonical impediment; beside irregularitas; G note. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| involvere se (voluptatibus) | wrap oneself | kept apart from intricare and implicare entangle. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| accusacio confusa | indistinct accusation | against a man named. |
| immunis, immunitas (a crimine) | free, freedom | not immunity. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| facilitare ad (observanciam) | make things easy for | the facilitare row with ad. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| mocio (dei) | motion | inward prompting; C note. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| excellencius (includere) | more eminently | of degree, not praise. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| communissima religio cristianorum | the most common religion of Christians | beside religio communis. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| inconsentaneus | who does not consent to | opposite of the consentaneus row. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| incorrigibilis (of a prelate) | beyond correction | ironic; the incorrigibiliter row's unerringly does not fit. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| illegius | not a liege | of friars who own another lord; C/T note. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| vicarie tenere | hold as vicar | the vicarie row (vicariously) would mislead of a kingdom held for its lord. |
| obstare principiis | withstand the beginnings | a tag from Ovid. |
| capitale crimen | capital crime | the crime of the head; capitalis has several rows. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| villa (parva) | village | beside castrum; the estate row does not fit. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| pseudodiscipulus | false disciple | beside pseudoclerici. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus iuris | the body of law | the legists' phrase as a parallel; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| presidencia | presidency | the pope's presiding as head; shares its English with presulatus. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| futura contingencia | future contingents | the schools' term, here touching the pope himself; C note. |
| pseudopredicantes | false preachers | no row. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| secunda pax, tercia pax | second peace, third peace | of man with himself, with God (Civ. dom. I, 436–437). |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| sortes | Socrates | the logicians' stock individual; G note. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| solucio, resolucio (ordinum) | dissolving, resolution | of the orders into the one Christian order; not the resolving of an argument. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| vicarius (Satan's) | vicar | the pope as vicar of Satan; the vicarius rows are of God and Christ. |
| schisma; scismaticus | schism; schismatic | no row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| licenciare | to license | verb of the licencia row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| insania | insanity | kept apart from vesania madness (548.8). |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| summus pontifex (Christ, in play with the pope) | highest pontiff | the row has high priest; one English keeps the play with 555.1 and 555.6; C note 04 n. 3. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| cristianismus | Christendom | what the apostles built up; no row. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| petere (assumptum) | beg | after the peticio / petitur row, begging of the question. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| devium (noun) | byway | a way off the road, against sequela; no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| prioratus | priorate | the office of prior; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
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
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. |
| forisfacere (transitive) | make forfeit | with an object and a dative of the lord; the row has commit forfeiture. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| irregularitates (plural) | irregularities | canonical bars from orders, by the irregularitas row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| collacio (ordinum) | conferral | by the collacio row; dacio ordinis is giving of orders. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| dyaconatus; dyaconus | diaconate; deacon | no row. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| principium calumpniatum | the principle that was challenged | by the calumpnia (challenge) row. |
| purgacio, expurgare | purging, purge | of a sect; no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| evidencia quietans | evidence that gives rest | no row. |
| brachium militare | the military arm | beside brachium seculare. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| habilior, inhabilior | better qualified, less qualified | by the habilis and inhabilis rows. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| fortitudo (the gift, the cardinal virtue) | fortitude | card ruling; fortis stays strong. |
| fortitudo animi; fortitudo mentis | fortitude of mind (both) | animi and mentis are used alike; set against fortitudo corporalis bodily fortitude. |
| clemencia (trinitatis, sancti spiritus) | clemency | kept apart from misericordia mercy and pietas piety. |
| derivare (humano generi) | pass down | our emendation dirivatum for divinatum; T note. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| facula (a dyabolo preparata) | little torch | the counterfeit of the fiery tongues; the row gives kindling (little torch). |
| figuralis (dogma) | figural | adjective beside the figuraliter row. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| devium | byway | kept apart from exhorbitare stray from. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| funiculus | cord | the bonds under Eccles. 4:12. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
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
| resipiscencia, resipiscere | repentance, repent | kept apart from penitencia; no row. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| suscitator (bellorum) | stirrer up | no row. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| expectacio (beatitudinis) | awaiting | no row. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| vinculatus | bound | of the married man, 1 Cor. 7:27 alligatus; C note. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| carecter, caracter (sensibilis) | (perceptible) character | "reputation". The mark of orders. |
| conversacio | manner of life | "conversation". |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| pseudomonachus | false monk | Kept apart from *pseudofrater* if it appears. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". |
| subdominans | holding lordship under | Beside *dominari*. |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| pseudoprepositi | false superiors | |
| calumpnia (ponere / capere) | challenge (to lay a challenge against / to be open to challenge) | The disputant's formal objection to a premiss. |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| collacio | CONTEXTUAL: conferral / collection | "Collection" in *collacio proprietatum* (the personal properties gathered, *Incarn.* 129.31; coordinator 2026-10-22). Of a gift or endowment "conferral"; paired with *ablacio* "taking-away". |
| amerciare; multacio | amerce; fine | Legal terms. |
| monstracio | muster | |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| pars quantitativa | quantitative part | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| pseudocardinales | pseudo-cardinals | |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| habilis / habilitas; habilitare | qualified / qualification; to qualify | The positive of *inhabilis* "unqualified". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| laicatus | the lay state | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| pseudoclerici | false clerics | Cf. *pseudomonachus*. |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| exequie | exequies | |
| memoriale | memorial | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| relaxare; relaxacio | to relax; relaxation | |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| venia | forgiveness | Kept apart from *condonacio* "pardon". |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| pseudochristus | false christ | Matt. 24:24 (DR "false Christs"). |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| auctoritas | authority | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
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
| correpcio fraterna | fraternal correction | |
| dileccio | love | Kept apart from *caritas* "charity". |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| Pseudo (as a noun) | the Pseudo | Wyclif's name for the false pope of the eleven conditions (ch. 6). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| influencia (celestis) | (celestial) influence | Astrological sense. |
| pseudopapa | pseudo-pope | Cf. *pseudocardinales*. |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| irregularitas | irregularity | Canonical impediment to orders or office. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| memorativa potencia | memorative power | A faculty of the soul (the "power" sense of *potencia*). |
| discrasia | distemper | Physicians' term. |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| potestas vicaria | vicarial power | |
| ordo cesareus / divinus | the caesarean / divine order | |
| eleccio passiva / activa | passive / active election | |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". |
| preternecessarius | beyond necessity | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| episcopus Nullatensis | a bishop "of Nowhere" | |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| calumpniator | challenger | Under *calumpnia* "challenge". |
| sacramentum cesareum | caesarean sacrament | Ironic. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| pseudopontifices | false pontiffs | Cf. *pseudoclerici*. |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| dominativa forma | lordly form | After *potestas dominativa*. |
| provisio (papal) | provision | |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| involucrum | wrapping | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| obviare; obvia (logical) | meet; meeting | Of a case or argument. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| postponere | set aside | "put after". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| recitare | recite | To report, rehearse. |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| salubriter | wholesomely | |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| sensus vicarius | vicarial meaning | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| affectus | affection | Set against *intellectus*. |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 08-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-08-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-08-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "69.7–73.38"
divisions: "cap. 8 (heading 'CAPITULUM OCTAVUM.' at 69.0); part 1 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1381 words; 1381 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n76–n80 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 8, part 1: [TITLE]

## ¶1 · 69.7–70.13

> [p. 69] Ex supradictis patenter colligitur quod nullus sacerdos Christi vel clericus debet per coactam ablacionem bonorum corripi per brachium seculare nisi auctoritate ecclesie in defectu spiritualis prepositi et casu quo fuerit a fide devius. Prima pars patet eo quod nullus dominus temporalis debet corripere, nisi prius teneatur esse in gracia, quia iuxta mandatum apostoli omnia nostra in caritate fiant, et per consequens omnis correpcio fraterna debet sic fieri; sed istud oportet a Christo procedere qui est caput ecclesie: ergo prima pars conclusionis Joh. I, 14 scribitur: Vidimus gloriam eius quasi unigeniti a patre plenum gracia et veritate, de cuius plenitudine nos omnes accepimus. Ideo Act. IV, 12 dicitur quod non est aliud nomen sub celo, in quo oportet nos salvos fieri. Ex quo patet ulterius quod non licet dominis temporalibus redditus petere, nisi auctoritate ecclesie, quia Christi, vel quitquam facere nisi auctoritate ecclesie, quia auctoritate verbi Dei, qui est caput ecclesie. Si enim sunt expertes gracie, exigendo debitum peccant mortaliter, quod non licet; sed non possunt habere graciam nisi de plenitudine verbi Dei; ergo non possunt quicquam facere, nisi dictum verbum habilitando ipsos licenciet. Ideo dicit Apostolus: Omnia quecunque facitis, in nomine Domini facite. Constat igitur quod, cum non divisus sit Christus, quicquit ecclesia facit, legittime facit, oportet quod auctoritative emanet ab ipso capite. Ille enim derivat nobis motum et sensum, cum Act. XVII, 28 dicat apostolus quod in ipso vivimus, movemur et sumus. Absit itaque ignarum dividere Christum vel [p. 70] eius ecclesiam, ut dicat aliqua licenter fieri auctoritate Christi et alia ex opposito auctoritate Cesaris vel domini temporalis. Idem enim foret sic dicere et dominos temporales a nomine Christi et via salvandorum excludere. Sicut ergo sponsa non habet auctoritatem bona domus tribuere, quam non a sponso receperit, sic ecclesia catholica nec aliqua eius pars auctoritatem habet quicquam facere nisi quam Christus sibi communicat tamquam sponse vel membro ecclesie. Ideo omnis auctoritas partis ecclesie est principaliter Christi auctoritas communicata graciose et accomodatorie membro suo; qua auctoritate eo ipso christianus abutitur quo deviat a Christi consiliis vel preceptis.

[ENGLISH]

## ¶2 · 70.14–70.18

> [p. 70] Et patet quod multi in ecclesia fingunt se habere ad multa autenticam potestatem, dum tamen vel talem potestatem non habeant vel, si habeant, non ad illud. Nemo enim habet potestatem vel auctoritatem nisi ad edificacionem ecclesie, ut patet II. Cor. X et XIII.

[ENGLISH]

## ¶3 · 70.19–71.19

> [p. 70] Secunda pars conclusionis patet eo quod ordo in correpcione fraterna est diligentissime observandus, ut domini temporales regant inmediate et directe suos subditos quoad temporalia et quoad corpus; consequenter autem et accessorie quoad animam. Quod tamen debet esse primum in ordine cause finalis. Econtra autem sacerdotes Christi debent principaliter et directe regere quoad spiritualia carismata ut virtutes; consequenter autem et accessorie quoad bona naturalia et fortune; et sic oportet suas iurisdicciones esse conmixtas et mutuo se iuvantes stante racione decoris vel morum. Patet ista sentencia in decretis XXIII, questione V, ubi dicit Leo papa: Res communes ecclesie aliter tute esse non possunt, nisi que ad divinam confessionem pertinent, et regia et sacerdotalis defendat auctoritas. Et supra eadem questione dicit Augustinus: Non frustra sunt instituta potestas regis, ius cognitoris, ungule carnificis, arma militis, disciplina dominantis et severitas boni patris; habent, inquit, omnia ista modos suos, causas, raciones et utilitates: hec cum timentur, mali cohercentur et boni [p. 71] inter malos quieti vivunt. Necesse est ergo ecclesiam fulciri brachio seculari ut corpore, et clero ut anima, ut iuvent se reciproce in suis officiis a Domino limitatis, instar anime et corporis in eodem supposito Si ergo clericales prepositi facerent correpcionem quoad tempus et locum generaliter suis subditis ut deberent, superflueret laicorum correpcio quoad illos; tunc enim remanerent clerici spirituales de sorte Dei et se ipsos ab omnibus negociis secularibus exuentes; modo saltem contingente peccato vel superiores sacerdotes vel clerici inferiores preveniendo se ipsos corrigerent et huiusmodi defectu totum malum ingruebatur ecclesie. Unde XXIII, questione IV sub auctoritate Ambrosii dicit ecclesia: Si is qui prelatus est debitori dominico culpas inpune committit, non mediocriter offendit, eo quod debita celestis regis et domini sua presumpcione resolvit. Ea itaque que in nobis committuntur facile possumus remittere, ea vero que in Deum magna discrecione, nec tamen sine penitencia possumus relaxare.

[ENGLISH]

## ¶4 · 71.20–72.8

> [p. 71] Ex quibus videtur mihi quod superiores prepositi foventes clericos subditos per penas pecuniarias in peccatis, contra legem Christi et ecclesie, peccant mortaliter; nam postponunt exaccionem debitam Dei sui propter lucrum proprium quod subdole sibi suscipiunt, et sic proditoria avaricia peccant in Deum et proximum. Ad quid ergo ordinarentur leges de Vita et Honestate clericorum capitulo V, si non debeant esse pro loco et tempore execute? si iuste sunt, quomodo non impletur, quomodo fratrem diligit, qui ad hoc sufficiens non corripit? Unde Augustinus supra epist. X et ponitur in decretis XXIII, questione V: Non putes tunc amare servum tuum, quando eum delinquentem non cedis, aut tunc amare filium tuum, quando non das disciplinam, aut tunc amare vicinum tuum, quando non corrigis eum; non est caritas, sed languor. Cum ergo superiores ecclesiastici habent corrigendi officium ab ecclesia limitatum, [p. 72] a scriptura sacra commendatum, et gracia illius instrumentum temporalium a secularibus limitatum, quomodo non exciderent a dileccione Dei et proximi in correpcionibus tepescendo vel formam correpcionis ab ecclesia positam excidendo? Si ergo nullo tempore foret peccatum in prepositis Christi ecclesie, quoad puniciones, non obstando principiis, non foret necesse sacerdotes specialiter corripi per brachium seculare.

[ENGLISH]

## ¶5 · 72.9–72.38

> [p. 72] Tercia pars conclusionis evidet ex hoc quod nullus cristianus debet corripi per ablacionem bonorum nisi incidat in mortale. Sed omnis peccans mortaliter a fide deviat ex proximo capitulo, ergo conclusio. Cristus enim non fuit punitus, ut debuit pro nostris peccatis que in se portaverat, Job fuit punitus ad augmentum meriti, cecus natus ad gloriam Dei manifestandum, et iudex secularis occasione peccati meritorie condempnans hominem incurrit irregularitatem quam aliqui vocant penam; sed nulla istarum punicionum fuit correpcio, ut huiusmodi presupponit correptum peccasse in Dominum; et licet venialiter peccans debeat corripi hortative, non tamen a laicis coactive. Unde modus corripiendi est specialiter attendendus. Sicut enim ecclesia habet duas partes, scilicet clericos et laicos tamquam corpus et animam, sic habet duos modos corripiendi in genere, scilicet spiritualiter hortative et corporaliter coactive; prima fit legis Christi predicacione et racionis confirmacione, et ista spectat ad doctores et sacerdotes Christi, qui debent esse ut spiritus contemplativi et curati, qui sunt congregati. Secunda fit bonorum nature vel fortune subtraccione, et ista spectat ad laicos, qui tamquam corpus active viventes debent secundum doctrinam contemplativorum reos penis corporalibus cohercere. Sicut enim corpus hominis non debet facere opus aliquod animale nisi proporcionaliter ut habet influxum et mocionem a spiritu, sic pars laicalis ecclesie non debet in aliquam correpcionem fraternam procedere sacerdotibus inconsultis. Ab illis enim oportet quod procedat auctoritative ac originaliter quecunque secularis correpcio.

[ENGLISH]

## ¶6 · 73.1–73.38

> [p. 73] Unde secunda divisione distinguunt alii modum corripiendi per hoc quod quidam est modus corripiendi autentice vel principaliter, et quidam ministracione et instrumentaliter, et uterque subdividitur secundum gradus multiplices. Nam quidam est modus corripiendi auctoritative simpliciter, qui soli Deo potest conpetere, et quidam auctoritative humanitus, qui conpetit Christo formaliter; et derivatur communicative in eius vicarios sacerdotes, cuiusmodi sunt apostoli et alii ecclesie nati pro patribus. Ipsis enim committitur potestas corripiendi spiritualiter hortative, et sunt gradus huius officii secundum gradus septem ordinum, qui sunt ianitor, lector, exorcista, acolitus, subdiaconus, dyaconus et sacerdos. Et in quolibet istorum sunt gradus multiplices ex commixtione civilitatis. In alio modo corripiendi corporaliter coactive sunt gradus multiplices. Nam monarcha seculi capit a Christo potestatem corripiendi humanitus auctoritative quoad coactivum regimen corporale, et sub ipso reges et reguli, duces, comites, barones et milites cum suis famulis atque servis. Omnes autem istos modos corripiendi Christus qui est prior nostri ordinis atque principium, in se virtualiter et exemplariter congregavit. Ille enim qui est sacerdos in eternum, propheta magnus atque magister, exortatus est saluberrime crebrius predicando. Sed cum sit rex regum, exercuit tam auctoritative quam instrumentaliter correpcionem humanitus coactivam, sic enim dicens: Ego sum; fecit enim suos captores retro cedere et cadere in terram, Joh. XVIII; sed post resurreccionem, postquam data est sibi omnis potestas in celo et in terra, prostravit Paulum, cecavit atque stimulo castigavit et conformiter multos fratres suos alios, nec non et ministratorie exercuit correpcionem temporalia superflua subtrahendo. Joh. II, 14, 15, 16 scribitur: Invenit in templo vendentes et ementes oves et boves et columbas et nummularios sedentes; et cum fecisset quasi flagellum de funiculis suis, eiecit de templo oves quoque et boves, et nummulariorum effudit es, et mensas subvertit et hiis qui columbas vendebant dixit: Auferte ista hinc.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference Correction (73.1).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 69:
31. Cod.: quod quicquid.
33. Cod.: deviat.
34. In marg.: quod.
---
13. I. Cor. XVI, 14.
17. Joh. I, 16.
29. I. Cor. X, 31.

p. 70:
3. In marg.: enim.
20. Cod.: est diligentissime est.
22. In marg : contendere.
27. In marg.: Jurisdicciones commixte.
29. Cod.: stante racionum deca vel morum.
32. Cod.: defensionem pertinent.
---
31. Recte: Res omnes, cap. XXI.
34. Ibid. cap. XVIII.

p. 71:
5. Cod.: facent.
18. Cod.: in dominicum.
25. In marg.: Avaricia proditoria.
27. Cod.: debeant esse pro loco twice.
30. Recte: tractatu VII.
---
14. Decreti Sec. Pars, Causa XXIII, Causa IV, cap. XXVIII.
30. Cap. XXXVI.

p. 72:
28. Cod.: contemplativi et cura.
---
15. Joh. IX, 3.

p. 73:
1. In marg.: modum corripiendi.
12. In marg.: Ordines septem.
32. In marg. sup.: supertrahendo.
---
27. Joh. XVIII, 6, 8.
29. Data est, Matth. XXVIII, 18.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 69: omma nostra | in caritate fiant, | Vidimus gloriam eius quasi unigeniti a patre plenum gracia et veritate, de cuius plenitudine nos omnes accepimus. | quod non est aliud nomen sub celo, in quo oportet nos salvos fieri. | Omnia quecunque | facitis, in nomine Domini facite. | quod in ipso vivimus, movemur | et sumus. | iura civilia per Caym introducta sunt et post continuata sunt per generaciones gentilium,
p. 70: Res communes ecclesie aliter tute esse non possunt, nisi que ad divinam confessionem pertinent, et regia et sacerdotalis defendat auctoritas. | Non frustra sunt instituta potestas regis, ius cognitoris, ungule carnificis, | arma militis, disciplina dominantis et severitas boni patris; habent, | omnia ista modos suos, causas, raciones et utilitates: hec cum timentur, mali cohercentur et boni | lurias V atl | Paulus nolebat cxire carcetem ad lictorum mandata. | Appellavit Apostolus cesarem; in quo casu.
p. 71: Si is qui prelatus est debitori dominico culpas inpune | committit, non mediocriter offendit, eo quod debita celestis regis et domini sua presumpcione resolvit. Ea itaque que in nobis committuntur facile possumus remittere, ea vero que in Deum magna discrecione, nec tamen sine penitencia possumus relaxare. | Non putes tunc amare servum tuum, quando eum delinquentem non cedis, aut tunc amare filium tuum, quando non das disciplinam, aut tunc amare vicinum tuum, quando non corrigis eum | non est caritas, sed languor.
p. 72: con, empl a, M et cura. | Sacerdotibus mconsultis seculares corrigere non debent.
p. 73: sacerdos in eternum, | Ego sum; fecit enim suos captores retro cedere et cadere in terram, | Invenit in templo vendentes et ementes oves et boves et columbas et | nummularios sedentes; et cum fecisset quasi flagellum de funiculis suis, eiecit de templo oves quoque et boves, et nummulariorum effudit es, et mensas subvertit et hiis qui columbas vendebant dixit: Auferte ista hinc. | Christus prior ordinis nostri. | Christus omnes corripiendi modos in se virtualiter et exemplariler aggregavit.
```

---

## Chunk 08-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-08-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-08-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "74.1–78.31"
divisions: "cap. 8 (heading 'CAPITULUM OCTAVUM.' at 69.0); part 2 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1344 words; 1342 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n81–n85 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 8, part 2: [TITLE]

## ¶1 · 74.1–74.33

> [p. 74] Et hinc in decretis XXIII, questione IV et V docet ecclesia sub auctoritate scripture quod auxilium a regibus est petendum et rei corporaliter cohercendi, eo quod Christus hoc docuit. Potestas enim, exercicium vel modus potestatis, que non exemplantur a Christo, non sunt legitima, et quanto opus iudicis est sibi conformius, erit de tanto legalius. Sed cum oportet esse raciones singulares in suis principiis, hic dicunt doctores quod Christus officium ianitoris exercuit. Officium vero lectoris exercuit Luc. IV, 17, quando aperiens in templo librum Ysaie legit et exposuit; tercio exercuit officium exorciste, cuius est officium exorcismo liberare a demonis, ut patet Luc. IV, 35 et sepe alibi demoniacos liberando; quarto exercuit officium acoliti vel ceroferarii, cum fuit portator assiduus duorum luminum, deitatis scilicet et humanitatis, Joh. IX, 5: Quamdiu sum in mundo, lux sum mundi. Supplevit eciam officium subdiaconi Joh. XIII, 4, 5, quando posuit vestimenta sua et, precingendo se linteo, posuit aquam in pelvim et lavit pedes eorum. Ipse quidem fuit secundum corpus subdiaconus sibi ipsi secundum interiorem hominem diaconus. Ibi enim secundum spiritum lavit affecciones interiorum hominum operacione eius humillima et mundavit lintheo virtutis quo precinctus fuit in animo; hec enim corporalis locio subserviens figurabat. Sacerdos fuit in cena corpus suum conficiens Matth. XXVI. Unde et se ipsum sacramentum obtulit intrando semel in sancta post ymolacionem sui in cruce, que fuit complementum omnium figurarum veteris testamenti, ut patet Hebr. IX. Ordines celebravit dando apostolis missis ad celebrandum potestatem caracteris Matth. VI; pueros confirmavit Matth. X; peccata remisit Luc. V, quamcunque partem ecclesie, ymmo quamlibet creaturam.

[ENGLISH]

## ¶2 · 74.34–75.11

> [p. 74] Patet ergo predicta tota conclusio. Ex qua videtur plane sequi quod omnes leges sonantes quod laici non debent clericos vel sacerdotes corripere, omnia dicta sanctorum vel evidencie capte ex factis principum intelligende sunt condicionaliter ad hunc sensum, quod [p. 75] laici non debent facere hec, correpcionis modo et ordine pretermisso, aut clero stante in suis limitibus quoad mores. Si enim degenerarent perversi a statu et condicione clerici in monstruosissimos seculares, quis dubitat quin seculares debent ipsos corripere, ne demoniace inficiant rempublicam, semper tamen auctoritate ecclesie castigamine proporcionabili ad delictum? Sic enim in Anglia iuste levantur amerciamenta a presbiteris delinquentibus se vel suis. Numquid non licet regi ex contemptu sanctitatis fruges Christi consumi bestiis sacerdotis?

[ENGLISH]

## ¶3 · 75.12–76.36

> [p. 75] Numquid non licet regi ex contemptu vel alia forisfactura omagiarii sui, eciam episcopi, punire, per ablacionem temporalium proporcionalem ad delictum? Numquid sacerdote provoluto ad tantam insaniam, ut fiat latro vel publicus homicida, eciam si religiosus fuerit, non debet capi a brachio seculari et vinculis ac carceri mancipari? numquid domus religiosorum furtive a propriis fratribus spoliate de iure hoc exigunt a secularibus regni nostri? Quomodo ergo possumus nos clerici negare correpcionem clericorum per laicos esse legitimam, cum approbamus et requirimus puniciones huiusmodi ab eisdem? Quomodo ergo conveniemus debitores nostros secundum iura regni severissime inpetendo, si subieccionem nostram quoad istas leges in nobis respuimus. Vel ergo teneamus nos in limitibus quos nobis Christus et sancti apostoli ordinaverunt vel volendo dominari civiliter ex gracia regum terre subiciamus nos et oneri consequenti. Probatur huiusmodi racionabilitas ex legibus nature; nam omnis consuetudo a tempore quo non est humana memoria, continuata sine repugnancia eiusdem consuetudinis ad scripturam est tamquam lex iusta continuanda; huiusmodi est lex et consuetudo regni nostri quoad clericos cohercendos, ergo conclusio. Maior patet in decretis distinccione XIII, ubi Nicolaus papa sic scribit Michaeli imperatori: Scit, inquit, sancta Romana ecclesia quod nichil obsunt saluti [p. 76] credencium diverse pro loco et tempore consuetudines, si illis non obstat canonica auctoritas, pro qua illis obviare debemus. Unde nichil iudicamus eis debere vel posse resistere. Et infra: Consuetudo precedens et racio, que consuetudinem suasit, tenenda est; et quicquid contra longam consuetudinem fit, ad sollicitudinem suam revocabit preses provincie, quia diuturniores consensu utencium approbati legem imitantur. Ideo (ut ibidem dicitur) ridiculum est et satis abhominabile dedecus, ut tradiciones quas antiquitus a sanctis patribus suscipimus infringi paciamur. Patet ergo quod non est intencionis Romane ecclesie leges infringere regnorum, sed statuta sua, que videntur legibus regum contraria, cum excepcione consuetudinis loci concordare, ut patet libro VI De Constitucionibus capitulo Licet. Minor autem ex hoc evidet, quod multi sancti pape saltem tacendo, multi sancti reges Anglie ab ecclesia canonizati, confessores et martyres, approbando in dictas leges Anglie usque ad mortem consenserant, quod non est verisimile, si leges Anglie forent scripture sacre contrarie, in qua est omnis veritas, ut dicit Augustinus III De Doctrina Christiana in fine; ergo minor vera; hoc enim dicere foret implicare omnes dictos dominos cum suis consencientibus fuisse hereticos. Patet ergo quod domini temporales possunt clericos delinquentes racione temporalium et perturbacione pacis regni et in naturalibus castigare; nec dubium quin, si possunt legittime auferre a nobis bona nature, possunt meritorie supposito peccato auferre divicias minus bonas. Nec dubium quin, si possunt auctoritate ecclesie modo sibi debito auferre a clericis meritorie ista bona, tunc possunt auferre legitime ista bona; aliter enim concedendum foret quod sic auferre possunt legitime, et tamen non possunt auferre legitime; quod nullus concederet compos mentis; tunc enim non foret inferibile quod laica persona potest facere quicquam legitime, quia indubie, si sic, hoc ideo facit legitime, quia facit, ut debet ex auctoritate ecclesie.

[ENGLISH]

## ¶4 · 77.1–77.22

> [p. 77] Quoad iura civilia patet idem. Nam Collacione prima dicit imperator Constantinus: Maxima quidem in hominibus sunt dona Dei a superna collata clemencia, sacerdocium et imperium, illud quidem divinis ministrans, hoc autem humanis presidens ex uno eodemque principio utraque procedencia humanam exornant vitam. Itaque nichil erit sic studiosum imperatoribus, sicut sacerdotum honestas, cum utique et pro illis ipsi Deo semper supplicent. Nam si hoc quidem sit inculpabile, undique et aput Deum fiducia plenum, imperium autem recte et competenter exornet traditam sibi rempublicam, erit consonancia quedam bona, omne quicquid utile est, humano conferens generi. Nos igitur maximam habemus sollicitudinem circa vera Dei dogmata et circa sacerdotum honestatem, quam illis obtinentibus credimus quod per eam maxima nobis dona dabuntur a Deo et ea que sunt, firma habebimus, et que nondum actenus venerunt, acquiremus. Bene autem universa geruntur, si rei principium fiat decens et amabile Deo; hoc autem futurum esse credimus, si sacrarum regularum observacio custodiatur, quam iusti laudandi et ordinandi inspectores et ministri verbi Dei tradiderunt apostoli. Et post dat leges et limites sub quibus vult clericos militare.

[ENGLISH]

## ¶5 · 77.23–78.17

> [p. 77] Ex illa lege facta legi Dei consona et per consequens per nullam aliam abroganda patet primo quod utraque potestas imperialis et sacerdotalis, procedens ab eodem principio Jesu Christo, eciam necessaria est iuvamento reciproco ad conservandum statum ecclesie. Patet secundo quod imperatorum et dominorum temporalium est precipue sollicitari circa statum et mores clericorum, eo quod sine illis non stabit pax et tranquillitas humani imperii; sicut ergo corpus confert anime virtutum vehicula et organa operandi, sic domini seculares debent sacerdotibus Christi providere; patet tercio quod imperatorum est episcopos et sacerdotes specialiter deficiente castigare castigacione, aliunde ad similitudinem conversacionis Christi et apostolorum, supposita deviacione, constringere; [p. 78] illius enim, cuius est leges super sacerdotes condere, est ipsarum execucionem precipere. Sicut ergo intencio fuit imperatoris dotantis ecclesiam quod viverent vitam apostolicam et per consequens conversacione sancta ac meritoria servirent imperio et sub illa condicione dotavit ecclesiam, sicut nec Deus nec homo illa pretermissa conferre potuit quicquam sacerdoti, sic racione temporalium supposito peccato in illis subiacent iudicio atque castigamini temporalium dominorum. Quomodo ergo modo cativo cupimus esum piscis et abnuimus laborare ac laborem piscacionis ad esum huiusmodi naturaliter consequentis? Oportet enim sacerdotem piscari spiritualiter complectendo homines predicacione vel oracione in retibus legis Christi, quia aliter indubie est indignus vel vite necessaria a domino temporali percipere; patet eo quod tunc est indignus a Deo quicquam percipere, ergo multo evidencius a domino temporali.

[ENGLISH]

## ¶6 · 78.18–78.31

> [p. 78] Quoad iura canonica patet ex dictis V capitulo quod in quinque casibus est donacio eciam facta clerico minus valida et auctoritate ecclesie racionabiliter repetenda. Seculares igitur exequentes oblaciones huiusmodi possunt legitime auferre ab ecclesiasticis bona sua. Licet enim iniuste occupacionis pro tempore non sint sua, tamen ex caritate et ante et post oblacionem conministratoriam esse sua; posito ergo quod Petrus sacerdos iniuste occupando civiliter data temporalia, per hanc horam fructuose peniteat de abusu, et quod Paulus minister cesaris meritorie per eandem horam capiat ab eo exinde caritatem gaviso dicta temporalia quoad civile dominium remanente cum Petro continue dominio naturali; et patet conclusio.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 75: *facere* (print = bt (broken f)) [SUB]
- **Omitted per §3.5 / kept in the English** (margin matter): reference Corrcction E (74.1).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 74:
22. Cod.: operone.
---
1. Cf. Decreti sec. part. caus. XXIII, q. IV, cap. XLI Non invenitur. Quest. V, cap. IV Prodest.

p. 75:
3. In marg.: degenerarent.
7. Cod.: delectum.
8. Cod.: avariciamenta.
10. Hic aliquod verba desunt.
26. in talibus in cod. extinct. correxit in marg.: in limitibus.
33. continuanda; an continuacio (?)
---
36. Non Nicolaus sed Leo IX, non dist. XIII, sed XII, cap. III.

p. 76:
4. Cod.: preteriens et racio qua.
6. Cod.: ad soliditatem; in marg.: Consuetum (sic) variatur. 1.
13. Cod.: legum contraria.
---
4. Ibid. Distin. XII, cap. VII. Consuetudo.
7. Ibid. cap. V. Ridiculum.
16. De Rescriptis et Mandatis apostolicis, cap. II. Licet.
20. S. Augustini Opp. tom. III, p. I, p. 64.

p. 77:
14. Cod.: sacerdocii.
15. Cod.: maximam . . . debentur.
21. Sequencia desunt in cod.: et sancti patres custodierunt et explanaverunt.
26. Cod.: est deest.
34. castigacione in textu; in marg: castigamine. Uterque textus falsus est.
---
1. Non est Constantini sed Justiniani ad Epiphanium archiepiscopum et patriarcham Constantinopolitanum. Vide Auth. Coll. I. tit. VI, Nov. VI. Praefatio ad cap. I. Quomodo episcopi presbyteri etc. creandi sint.

p. 78:
22. In textu: dona; in marg.: bona.
30. In textu: manente; in marg.: remanente.
---
35. Decret. Greg. IX, lib. III, tit. I, cap. XVI. Ex literis. Ibid. In Decreto: et gaudere volentes privilegio clericali, volunt statutis patriae (quibus quoties expedit, sicut laici se tuentur) in negociacionum suarum quaestibus subiacere.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 74: Qitamdiu sum in mundo, lux sum mundi. | posuit vestimenta sua et, precingendo se linteo, posuit aquam in pelvim et lavit pedes eorum.
p. 75: Scity^mnfamation* | sancta Romana eccles ; a quod nichil obsunt saluti | Non corngere modo et ordine correpaonis pretermisso. clero stante in suts liviitibus. | in talibus
p. 76: credencium divcrse pro loco et tempore consuetudines, si i/lis non obstat canonica auctoritas, pro qua illis obviare debemus. Unde nichil iudicamus eis debere vel posse resistere. | Consuetudo precedens et racio, que consuetudinem suasit, tenenda est; et quicquid contra lon-b gam consuetudinem fit, ad sollicitudinem suam revocabit preses provincie, | ridiculum est et satis abhominabile dedecus, ut tradiciones quas antiquitus a sanctis patribus suscipimus infringi paciamur. | in qua est omnis veritas,
p. 77: Maxlma quidem in hominibus | sunt dona Dei a superna collata clemencia, sacerdocium et | imperium, illud quidem divinis mimstrans y hoc autem humanis | presidens ex uno eodemque principio utraque procedencia | humanam exornant vitam. Itaque nichil erit sic studiosum | imperatoribus, sicut sacerdotum honestas, cum utique et pro illis ipsi Deo semper supplicent. Nam si hoc quidem sit inculpabile, undique et aput Deum fiducia plenum, loimperium autem recte et competenter exornet traditam | sibi rempublicam, erit consonancia quedam bona, omne | quicquid utile est, humano conferens generi. Nos igitur | maximam habemus sollicitudinem circa vera Dei dogmata | et circa sacerdotum honestatem, quam illis obtinentibus | credimus quod per eam maxima nobis | dona dabuntur a Deo et ea que sunt, firma habebimus, et que nondum actenus venerunt, acquiremus. Beneautem universa geruntur, si rei principium fiat decens et amabile Deo; hoc autem futurum esse credimus, si sacrarum regularum observacio | custodiatur, quam iusti laudandi et ordinandi inspectores et ministri verbi Dei tradiderunt apostoli.
p. 78: Ex litteris Pontini, | Intelleximus, \i quod quidam clerici terre sue pocius secularibus nego-
```

---

## Chunk 08-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-08-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-08-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "78.32–83.19"
divisions: "cap. 8 (heading 'CAPITULUM OCTAVUM.' at 69.0); part 3 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1295 words; 1294 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n85–n90 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 8, part 3: [TITLE]

## ¶1 · 78.32–79.14

> [p. 78] Sed propius accedendo patet quod tam in causa civili quam in causa criminali possunt clerici corripi a domino seculari; in causa civili patet Extra, de Vita et Honestate clericorum Ex litteris Pontini, ubi sic: Intelleximus, quod quidam clerici terre sue pocius secularibus negociacionibus [p. 79] quam officiis divinis intendunt, et gaudere volentes privilegio clericali a statutis patrie differenter ad laicos se tuentur, et sic volunt in negociacionum suarum questibus subiacere. Et infra: Mandamus quod, si tales tercio a te amoniti ab huiusmodi non resipuerint, sed pretermissis divinis officiis, negociacionibus insistant supradictis, cum facto huiusmodi privilegium abici aut clericale, tu quominus, dum hiis se implicant, de suis facultatibus, statutis et consuetudinibus patrie subiaceant, non defendas eosdem. Ecce quod frustra implorat legis auxilium qui committit contra legem. Non attendit clericus dictum Apostoli Rom. XIII contra clericos duplices taliter murmurantes: Vis non timere potestatem, bonum fac et habebis laudem.

[ENGLISH]

## ¶2 · 79.15–80.16

> [p. 79] In causa autem criminali possunt clerici a laicis castigari tripliciter: Primo ex insufficiencia sacerdotum XXIII, questione V Principes, et hoc allegavi XXXVII capitulo. Secundo ex negligencia prelatorum, ut distinccione LXXIX, Si quis pecunia (ut patebit XI capitulo subsequente). Tercio propter incorrigibilem culpam atque notoriam peccatorum, ut XI questione I, Ex hiis omnibus. Sicut ergo insufficiencia sacerdotum, negligencia prelatorum et contumacia conturbativa reipublice peccatorum faciunt laicos punire clericos satis legitime degenerantes; unde XXIII, questione V Principes dicit glossa ordinaria super illo verbo Intra ecclesiam, quod laici habent iurisdiccionem in causa multiplici intra ecclesiam, et licet recitet octo casus, sufficit tamen quatuor exprimere pro presenti, primo quando persone ipse sunt a prelatis incorrigibiles, ut XI, questione I scribitur: Idem est quod a vobis poposcimus et nunc iterum postulamus, ut Paulinum Acquilegiensem episcopum pseudo et istum Mediolanensem episcopum ad clementissimum principem sub custodia digna dirigatis; secundo propter ingressum illegitimum sacerdotis ad apicem (ut distinccione LXXIX Si quis pecunia, de quo inferius); tercio cum fidem volunt [p. 80] subvertere (ut XXXIII, questione V. Quasi nos, ubi Pelagius papa de quibusdam episcopis volentibus subvertere ecclesiasticam unitatem sic subdit: Salutantes paterno affectu gloriam vestram petimus, ut nuncciis qui a sede nostra directi sunt in omnibus prebeatis auxilium nec putetis alicuius peccati esse, si huiusmodi homines comprimuntur); quarto cum vivendo seculariter scisma faciunt (ut XXIII, questione V De Liguribus, ubi papa dicit, quod seculares habent ydoneam excellenciam ex racione et potestate reprimere malos episcopos de sua rusticitate gloriantes, et ne timeant persequi taliter lacerantes ecclesiam, subdit in fine: Hec breviter digerenda curavi, cum mille alia exempla et constituciones sint, quibus evidenter cognoscitur, ut facientes scissuras in sancta ecclesia non solum ex illis sed eciam proscripcione rerum et dura custodia per publicas potestates debeant coherceri).

[ENGLISH]

## ¶3 · 80.17–80.25

> [p. 80] Talia multa exempla et casus ponit ecclesia, que omnia reducuntur ad hoc unum, quod quandocunque clericus, eciam episcopus, peccat notorie et habitualiter contra Dominum, dominorum secularium est in defectu superiorum ipsum corripere; nec deest auctoritas ecclesie, licet pontifex nunc superstes defecerit, quia doctrina et auctoritas emanans a papis prioribus filios futuros tempore hoc precipientibus satis autenticat seculares iam superstites ad hoc opus.

[ENGLISH]

## ¶4 · 80.26–81.14

> [p. 80] Ex istis patet, quod lex de privilegiis clericorum, XI questione I cum sibi similibus non obviat huic sentencie. Nemo, inquit, umquam episcopum aut reliquos clericos apud iudicem secularem accusare presumat. Cum enim lex non obviat sibi ipsi, patet quod intelligit de seculari iudice, modo et ordine iudicii pretermisso, et de clerico qui statum et mores clerici non offendit. Ideo additur non presumat; unde quod non debet intelligi negative simpliciter, patet ex lege proxima: Clericum, inquit, cuiuslibet ordinis absque pontificis sui permissu nullus presumat ad seculare iudicium attrahere. Quod verbum additum cum non superfluit, videtur quod cum permissione pontificis satis licet; et indubie tres pontifices [p. 81] scilicet Christus. Petrus et Paulus nedum permittunt sed docent illud debere fieri, supposito peccato tam opere quam sermone. Et quoad condicionem clerici a talibus iudiciis eximendi subdit lex alia: Continua lege sanximus ut nullus episcoporum vel clericorum qui necessitatibus ecclesie serviunt ad iudicia ordinariorum vel extraordinariorum iudicum pertrahantur. Et subditur causa huius: Habent, inquit, suos iudices nec quicquam est commune hiis et publicis legibus. Ecce quod clerici si voluerint renunciare seculo et nichil possidere preter vite neccessaria, possunt immunes ab exaccionibus istis forinsecis castigari secundum iudicium proprii confessoris, et sic racione purgacionis vel correpcionis nec capitulis nec sinodis interest, ut patet de fratribus.

[ENGLISH]

## ¶5 · 81.15–81.28

> [p. 81] Et ista videtur sentencia decreti distinccione VIII, ubi succincte sub auctoritate Augustini sic loquitur: Tolle iura imperatorum et quis audet hec dicere: Hec villa mea est, hic servus meus est, hec domus mea est? hec iura humana per imperatores regesque seculi Deus distribuit humano generi. Si, inquit, ut teneantur ista ab hominibus, regum iura fecerunt. Vultis ut reticeamus leges ut gaudeatis quasi diceret: Inconsonum est christianum temporalia possidere et legibus regum non subici. Unde subditur: Apostolus voluit serviri regibus, voluit honorari reges. Noli ergo dicere: Quid michi et regi? Quid tibi ergo et possessioni? Per iura regum possidentur possessiones. Noli dicere possessiones tuas: si iura renunciasti humana quibus possessiones possidentur.

[ENGLISH]

## ¶6 · 81.29–82.20

> [p. 81] Unde XI, questione I dicitur: Ex hiis omnibus datur intelligi quod clericus in civili causa ante civilem iudicem est conveniendus; in criminali vero causa non nisi ante episcopum examinandus est, nisi forte cum consensu episcopi, quando incorrigibilis invenitur. Et quoad causas civiles dicitur causa patens: Sicut, inquit, ecclesiasticarum legum iudex est administrator, itaque et civilium non nisi civilis debet esse [p. 82] executor. Solus enim ille habet ius interpretandi leges et exequendi qui habet ius condendi. Et patet fortificacio racionis facte de lege imperatoris collacione prima iam proxime declarata. Ex istis colligitur, quod sicut triplex est pax, scilicet hominis ad Deum, hominis ad proximum et hominis ad se ipsum, sic potest clericus coram triplici iudice conveniri: scilicet coram episcopo in causa criminali ad iniuriam Dei vindicandam et pacem Dei ad hominem reformandam; coram seculari iudice in causa civili ad iniuriam proximi vindicandam et pacem inter homines reformandam; et tercio coram speciali preposito in causa peccati privati, ut coram proprio confessore in causa peccati abditi ad vindicandum propriam iniuriam hominis in se ipso et pacem suam sibimet reformandam. Sed cum ecclesiasticos iudices contingit esse desides in subditos rebelles ad penas infligendas horribiles, patet quod domini temporales habent in quolibet istorum casuum ecclesie auctoritatem post defectum notorium, secundum suum modum et ordinem, potenciam corripiendi; et illud volunt sacri canones utrobique.

[ENGLISH]

## ¶7 · 82.21–83.19

> [p. 82] Et patet quod nulla lex auctorisare potest quod clerici quomodocunque peccaverint non debent a secularibus iudicibus iudicari, sed oportet volentes gaudere hoc privilegio se tenere in limitibus sue legis, quia XI, questione III sub auctoritate Gregorii dicit ecclesia: Privilegium omnino iuris meretur omittere, qui permissa sibi abutitur potestate. Sed quis dubitat quin sacerdos eo ipso quo negociis se secularibus involvit sua abutitur potestate, unde XI, questione I dicit canon: Si quis sacerdotum vel reliquorum clericorum suo episcopo inobediens fuerit, aut si insidias paraverit, aut contumeliam aut calumpniam vel convicia contulerit et convinci potuerit, mox depositus curie tradatur et recipiat quod inique gessit, ubi notat glossa ordinaria; quod in hiis tribus casibus potest clericus a layco iudicari. Sed quis dubitat quin, eo ipso quod quis peccat mortaliter, est inobediens episcopo animarum. Et si obicitur quod oportet clericos [p. 83] tradendo curie ad antea degradari et postea tamquam non clericos cruciari, dicitur quod hoc non inficit sed infert conclusionem primo propositam; si enim possunt clerici secundum istum ordinem legitime a laicis castigari, tunc possunt a laicis legitime castigari: conclusio namque, que debet esse principium ad dicenda, oportet quod virtualiter et confuse contineat omnia ex ipsa particulariter explenda. Unde manifestum est quod non licet cuiquam multare vel punire clericum nisi prius degradatus fuerit a se ipso et per consequens nisi summus pontifex Jesus Christus ipsum degradaverit de merito exigente. Ideo verum concluditur quod clericus, non sub racione qua clericus debet coram iudice seculari in causa propria conveniri; sed certum est quod non oportet generaliter expectare degradacionem sensibilem factam per Romanum pontificem vel suum subditum, sed satis est cognoscere plane crimen et defectum prepositi qui efficacius emendaret.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 78:
22. In textu: dona; in marg.: bona.
30. In textu: manente; in marg.: remanente.
---
35. Decret. Greg. IX, lib. III, tit. I, cap. XVI. Ex literis. Ibid. In Decreto: et gaudere volentes privilegio clericali, volunt statutis patriae (quibus quoties expedit, sicut laici se tuentur) in negociacionum suarum quaestibus subiacere.

p. 79:
9. statutis; in marg.: statuatis; ib. Cod.: ut consuetudinibus.
13. Cod.: potestatem deest; ib. Cod.: bene.
26. Cod.: necessaria ecclesiam.
30, 31. Recte: Istud est.
33. Cod.: a clementissimum.
---
14. Rom. XIII, 3.
17. Decret. sec. pars, causa XXIII, quest. V, cap. XX. See De Civili Dominio I, p. 271.
21. Cap. XXX. Glossa ad Decret. Sicut enim.
25. Vide Glossam ad cap. Principes, ed. Venet. tom. II, 1259.
30. Cap. XX. Istud est.

p. 80:
29. In marg.: Pontifices tres.
---
1. Recte: Quali nos cap. XLIV.
8. Cap. XLIII.
28. Decreti Sec. Pars, Causa XI, quaest. I, cap. I.
34. Ibid. cap. III.

p. 81:
7. Cod : iudicium.
9. Clerici; in textu: ecclesiastici. Correct. in marg. In marg.: Clerici habent suos iudices.
11. Cod.: possunt enim.
24. Cod.: honorare.
---
4. Ibid. cap. V.
16. Decreti Prima Pars, Dist. VIII, Cap. I. Quo iure.
29. Decreti Prima Pars, Quaest. I, cap. XXIX. Gratian.

p. 82:
4. In marg.: Pax triplex.
9. In marg.: Clerus potest conveniri coram triplici iudice. Judices desides subditi rebelles; penas (cod.: pe) horribilitatesque indicunt Cod.: et subditos rebelles ac.
32. Cod. aut omitted; ib. Cod.: vel comminari contulerit.
36. In textu: quod; correxit in marg.
---
25. Decreti Secunda Pars, Quaest. III, cap. LXIII.
29. Ib. Quaest. I, cap. XVIII.

p. 83:
9. Cod.: clerus; correxit in marg.
9, 10. Textus: dedignatus; correxit in marg.
23. In marg.: Que.
33. In marg.: Hugo dicens laicum non posse mittere manum in clericum, quomodo intelligitur.
---
21. Cf. Hugonis de S. Victore Opp. pars II, De Sacramentis, lib. II, pars II (ed. Migne), pag. 420 et seqq.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 78: Ex litteris Pontini, | Intelleximus, \i quod quidam clerici terre sue pocius secularibus nego-
p. 79: ciacionibus quam ofjiciis dirinis intendunt, et gaudere volentes privilegio clericali a statutis patrie differenter ad laicos se tuentur, et sic volunt in negociacionum suarum questibus subiacere. | Mandamus quod, si tales | tercio a te amoniti ab huiusmodi non resipuerint, sed pretermissis divinis officiis, negociacionibus insistant supradictis, cum facto huiusmodi privilegium abici aut clericale, tu quominus, dum hiis se implicant, de suis facultatibus, statutis et consuetudinibus patrie subiaceant, non defendas | Vis non timere potestatem, bonum fac et habebis laudem. | Si quis pecunia | l y Ex hiis omnibus. | Intra ecclesiam, | laici habent iurisdiccionem in causa multiplici intra ecclesiam, | Idem est quod a vobis poposcimus et nunc iterum postulamus, ut Paulinum Acquilegiensem episcopum pseudo et istum Mediolanensem episcopum ad clementissimum principem sub custodia digna dirigatis; | Si quis pecunia,
p. 80: Qiiasi nos, | Salutantes paterno affectu gloriam vestram petimus, ut nuncciis qui a sede nostra directi sunt in omnibus prebeatis auxilium nec putetis alicuius peccati esse, si huiusmodi homines comprimuntur); | De Liguribus, | ydoneam excellenciam ex racione et potestate reprimere malos episcopos de sua rusticitate | gloriantes, et ne timeant persequi taliter lacerantes ecclesiam, | Hec breviter digerenda curavi, cum mille alia exempla et constituciones sint y quibus evidenter cognoscitur, ut facientes scissuras in sancta ecclesia non solum ex illis sed eciam proscripcione rerum | et dura | custodia per publicas potestates debeant coherceri). | umquam episcopum aut reliquos | clericos apud iudicem secularem accusare presumat. | non presumat; | cuiuslibet ordinis absque pontificis sui permissu | nullus presumat ad seculare iudicium attrahere.
p. 81: lege sanximus ut nullus episcoporum vel clericorum qui necessitatibus ecclesie serriunt ad iudicia ordinarioruni vel extraordinariorum iudicum pertrahantur. | suos iudices nec quicquam est commune hiis et publicis legibus. | Tolle iura imperatorum et quis audet hec dicere: Hec villa mea est, hic servus meus est, hec domus mea est? | ut teneantur ista ab hominibus, regum iura fecerunt. Vultis ut reticeamus leges ut gaudeatis quasi diceret: | Apostolus voluit serviri regibus, voluit honorari reges. | Noli ergo dicere: Quid michi et regi? Qiiid tibi ergo et possessioni? Per iura regum possidentur possessiones. Noli dicere possessiones tuas: si iura renunciasti humana quibus possessiones possidentur. | Ex hiis omnibus \ daturin- | telligi quodclericus in civili causa antecivilem iudicem est con- | veniendus; in criminali vero causa non nisi ante episcopum examinandus est, nisi forte cum consensu episcopi, quando incorrigibilis invenitur. | ecclesiasticarum legum iudex est | administrator, itaque et civilium non nisi civilis debet esse
p. 82: executor. Solus enim ille habet ius interpretandi leges et exequendi qui habet ius condendi. | vilegium omnino iuris meretur omittere, qui permissa sibi abutitur potestate. | Si quis sacerdotum vel reliquorum clericorum suo episcopo in- | obediens fuerit, aut si insidias paraverit, aut contumeliam aut calumpniam vel convicia contulerit et convinci potuerit, mox depositus curie tradatur et recipiat quod inique gessit,
p. 83: quod iusticia illa que terrene potestati in subiectis data est, quinque modis determinatur, secundum personam, 2b secundum causam, secundum modum, secundum locum et tempus. Secundum personam, ut seculari iudici in personam laycam y si peccaverit, manum mittere licet, in clericum non licet. | Si iudex secularis in personam ecclesiasticam manum mitteret, violaretur iusticia. | Degradatur clericus per peccatum morlale. | Hugo dicens laicum non posse mittere manum in clericum, quomodo intelligitur.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **08-a** (pp. 69–73): none
- **08-b** (pp. 74–78): p. 76 *longam*
- **08-c** (pp. 78–83): p. 81 *ante civilem*
