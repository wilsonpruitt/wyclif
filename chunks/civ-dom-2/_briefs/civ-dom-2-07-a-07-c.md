# Translation brief: civ-dom-2 07-a–07-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-07-a.md chunks/civ-dom-2/wyc-civ-dom-2-07-b.md chunks/civ-dom-2/wyc-civ-dom-2-07-c.md` once and fix what it reports.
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

## Glossary (the 1517 rows these chunks use; the full file is GLOSSARY.md)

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
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| articulus fidei | article of faith | |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | |
| prepositura | office of superior | The abstract beside *prepositi*. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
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
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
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
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). (3 sites). |
| affeccio proprietaria | proprietary affection | |
| dotacio | endowment | |
| temporalia | temporal goods | |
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
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| commercium; commercari | trade; to trade | |
| conducentes | those who hire them | Ruled 2026-09-28. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). |
| contribules | countrymen | Lev. 25:17 (DR). |
| privilegiandus | the one to be privileged | |
| leges ecclesie | the laws of the church | |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | |
| donatorius | donee | The recipient of a *donacio*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. |
| scandalizari | be scandalized | The passive; the active row stands. |
| rebellio penalis | penal rebellion | The flesh's rebellion as the penalty of sin (Rom 7); a C note at first use. |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. |
| nomina transcendencia | transcendent names | |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| esse essenciale | essential being | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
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
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| sophisticari | to play the sophist | |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| contingens ad utrumlibet | contingent either way | T. p. 364. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| descripcio | definition | Not "description" (T. p. 363). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| aggregative | aggregatively | The church taken as an aggregate of its members. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| ingratitudo | ingratitude | Toward a person. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| sancti | the saints | The fathers. |
| novelli | the newer [doctors] | |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| sophistice | sophistically | |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| nuncupative | nuncupatively | "By name only". |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| exinanicio / exinanire / inanicio | emptying / empty | Phil. 2:7 (Douay "emptied himself"); *inanicio* (*Incarn.* 33) the same. |
| minoracio | lowering | |
| humiliacio | humbling | |
| regnacio | reigning | |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suppositum | supposit | |
| omagium | homage | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| pars discretiva | discrete part | |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| denominativum | denominative | |
| Doctor Subtilis | the Subtle Doctor | Scotus. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| carneus / carnalis | fleshy / carnal | |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| illacio (*mali*) | bringing-on | The logical *illacio* is a separate row, "illation". |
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
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| faccio | making | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| res racionis | thing of reason | |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| forma substancialis | substantial form | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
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
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| racio substancialis | substantial account | As *racio individui* "account". |
| suppositalis | of a supposit | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| peticio (principii) / petitur | begging [of the question] / is begged | |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| substancia | substance | Beside *substancia prima / secunda*. |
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
| describere | define | The verb of *descripcio* "definition". |
| aliquitas | somethingness | Being a something (*aliquid*). |
| informacio; informare | informing; inform | Of a form in its subject; not "information". |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| essencialiter | essentially | A mode adverb, one word. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). |
| locucio effectiva | effective speech | The words of institution that do what they say. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| dogmatisare | teach as dogma | Of the *moderni*. |
| figuracio | figuration | Beside *figura / figurare*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| illacio (logical) | illation | Kept apart from *consequencia* "inference" and from *illacio mali*. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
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
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| conducere / conductus | hire / one hired | the hired keeper against the civil lord deputed by God. |
| vinculum (civile / ewangelicum) | bond | the third of Wyclif's marks distinguishing civil from evangelical lordship (title, office, bond). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| provocacio | provocation (appeal) | the canonists' synonym for appeal, set beside attestaciones and appellaciones. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. |
| animacio | animation | the giving of animal life in generation. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. |
| connexio (amoris) | attachment | the bond of the affections, not the ruled logical conditional. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| descriptive | by definition | adverb of descripcio (row: definition); tagged with descripcio. |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| theologus | theologian | recurs as the denominated title; no row. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| fides media inter opinionem et scienciam | a faith midway between opinion and knowledge | the schools' definition; should be stable across volumes. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| locucio (bare) | locution | Wyclif's word for a spoken proposition about God (Deus est leo); rows exist only for locucio tropica / effectiva. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| divitas | riches | the noun of dives in Deum / in mundum (riches toward God / toward the world). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| potestas informis | unformed power | after fides informis; power without lordship. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| conneccio (of offices) | conjunction | the joining of clerical and lay office in one man; the rows connexio attachment and conditional do not fit. |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| sciencie lucrative | the lucrative sciences | the two laws against theology; recurs in Wyclif. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| signare (logical) | designate | naming the subject of an argument. |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| manerium | manor | kept apart from maneries kind. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| fulmen / fulminare / fulminacio | thunderbolt / fulminate / fulmination | Wyclif's figure for excommunication; fulminate already used in civ-dom-1 38-a, 40-c. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| denunciacio (sacerdotis) | denunciation | the public announcement of an excommunication; not a sacrament (174.20). |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| presentacio / presentare | presentation / present | to a benefice. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| sacra pagina | the sacred page | scripture, in the decretal. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| proheresis | choice | Greek prohairesis, deliberate choice; given by nature for choosing the better. |
| usurpative | by usurpation | the devil lord by usurpation, beside nuncupative. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| excomunicacio passiva | passive excommunication | excommunication as undergone, against the excommunicator's act. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. |
| dotator | endower | the agent of dotacio endowment. |
| circumpalpitare | flutter about | of seduced seculars. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| strictitudo | strictness | the founders' particular austerities. |
| subtilizacio | refinement | beside variacio, the added rites. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| comitiva | company | the honest company an alleged apostate keeps. |
| plantaria | plantings | recurring figure of growth. |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| palliator | cloaker | by the palliacio row. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| figuracio | figuration | Augustine's per figuracionem, beside figura. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| denominacio principalissima | the most principal naming | under the denominacio row; the bread remains, named chiefly from the body. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| glossa extraordinaria | the extraordinary gloss | Wyclif's jibe at the glossa ordinaria. |
| opponere (ordinandis) | examine | to put questions to ordinands. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| symoniace hereticus | simoniacal heretic | the adverb renders as the adjective; under the simonia row. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| figurancia | figuring | the act of figuring, kept apart from figura (its row) and figuracio (its row). |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| separabilitas | separability | of an accident from its subject. |
| meditullium (temporis) | middle span | the time after Christ's millennium. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| assistere (sacramentaliter) | be present (sacramentally) to | Christ's presence to the earthly substance, which remains. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| inpeticio (heresis) | impeachment (of heresy) | the commons' accusation. |
| solucio declarativa | declarative solution | beside the solucio row (resolution). |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| conpalpitare | grope | of Guitmund's uncertain teaching. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| assistencia / assistere (Christi, to the pope) | standing by / stand by | Christ's aid to the pope, kept apart from the assistere (sacramentaliter) row. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| spissim | thickly | how many ways the worshippers of signs are heretics. |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. |
| mundo divites (plural) | those rich to the world | plural of the ruled mundo dives. |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| connexio virtutum | the connection of the virtues | the scholastic doctrine; neither connexio row (logical conditional; attachment of the affections) fits. |
| oculus simplex / oculo simplici | a single eye / with a single eye | Matt. 6:22 Douay; the condition of a lawful taking-away. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| angulus incidencie / reflexionis | angle of incidence / of reflection | the perspectivists' pair. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| conducticius (domus) | hired | beside presbiteri conducticii hired presbyters. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| conduccio | hire | beside prestacio lending (prestare row). |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| renunciacio evangelica | evangelical renunciation | beside abdicacio; no row. |
| strictitudo (penalis) | strictness | already ruled as strictitudo usus strictness of use; extend to strictitudo alone. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| infringibilis | unbreakable | of scripture; no row. |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| felicitas | happiness | beside the ruled felicitas vie; kept apart from beatitudo blessedness, which alternates with it in the same sentences. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| instinctus | instinct | special promptings of those who hold primacy. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| curiositas superflua | superfluous curiosity | the civil lord's venial sin. |
| insuffocari | be choked | by the world. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| pure clericus | purely a cleric | the defining adverb of the chapter. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| conductorius | hirer | the tenant who hires a house, owner of its use without civil lordship; beside the conducere / conducticius rows; no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| locare / conducere (pair) | let / hire | the letting and hiring pair; conducere has its row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| decertacio | contest | no row. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| degradari (ab ordine clericali) | be degraded | put down from the clerical order; no row. |
| ingratus (of God) | ungracious | Deus ingratus et inprovidus; the ingratus row (displeasing to God) cannot stand with God as subject; G note. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| septenarium | the set of seven | the seven things left in Mark 10:29, beside the octonarius row (set of eight). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| philosophia politica | politic philosophy | beside politici politic men. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| donatum | the thing bestowed | the participle of donare; kept apart from donarium gift. |
| donator | bestower | the giver, from donare bestow; beside donatorius donee and dotator endower. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| placitum | plea, pleading | the noun beside the placitare row. |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| futuricio | being future | the pair of the pretericio row (being past). |
| dispensarius | the one dispensed | the person a dispensation releases. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| negociator evangelicus | evangelical dealer | under negociatores; the cleric's trade. |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| natura infecta | infected nature | fallen nature, from which polity is brought in. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| irreligiosus | irreligious (not of an order) | beside religiosi; the editor's foot would add et religiosis. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| separabilia | separable things | goods that can be parted from their holder. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| iurisdiccio civiliter coactiva | civilly coactive jurisdiction | beside the potestas civiliter coactiva row. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| cum paribus | other things being equal | the cum istis paribus row without istis. |
| angulus (Bernard, ubi singularitas ibi angulus) | corner | the angulus incidencie row is the perspectivists' angle; here the private nook ownership makes. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| coniector (iurium) | conjecturer (of the laws) | pun on coniector, dream-interpreter, with sompniant. |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| ceteris paribus | other things being equal | the rows hold cum paribus / cum istis paribus only. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| milites sive comites | knights or companions | Bede's thegns and gesiths; milites by its row. |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| nuncupative (clericus) | so called | the cleric who bears the name only; beside nominetenus. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| conneccio (Gregory, of the wicked) | union | the conneccio row (of offices, conjunction) does not fit. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| gravedo (peccati) | gravity | of hearts and bodies, weight tending down, "heaviness" (*Sept. don.* 219.4, C note); with gravis graver; of a person (24-m 558.37) weightier, C note. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| donatorie | by way of bestowal | debitor donatorie; the donare family. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| vicium | vice | the habit, set apart from peccatum the act. |
| privacio | privation | scholastic term; carencia stays lack. |
| insuffragabilis | beyond aid | the devil's sin with no tempter; keeps the suffragari family. |
| pena essencialis | essential penalty | beside beatitudo essencialis. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| pes superbie | the foot of pride | Ps. 35:12 Douay, carried into Wyclif's prose. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| concupiscibilis | the concupiscible [power] | faculty psychology. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| faccio simpliciter / faccio incompleta | making without qualification / incomplete making | under the faccio row. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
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
| gracia baptismalis | baptismal grace | set against the grace of predestination. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| felicitati | those made happy | the souls in purgatory assured of blessedness; beside the felicitas row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| artare | constrain | the brother's word (neminem artare ad bonum); kept apart from cogere compel and cohercere coerce. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| manus mortua | the dead hand | mortmain; the note gives the legal word. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| concutere (clergy) | do grave violence to | Douay's word at Luke 3:14 turned against kings. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| donatarius | donee | beside the ruled donatorius, same English. |
| redonacio | giving back | the king's restoring of the temporalities. |
| tenementum | tenement | land held of a lord; the settled legal word. |
| in dominico | in demesne | held in one's own hands. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| cantus novellus | the newer chant | Pange lingua; by analogy with novella ecclesia, the newer church. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| appendiculum | arm (of a balance) | the steelyard figure, short arm and long arm. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| inpetracio | impetration | grants obtained by petition at the curia. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| candens (colleccio) | burning | the eager collection of first fruits (the editor's margin: eager). |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| perplexus | perplexed | the moralists' perplexity, caught where either course is a sin; C note. |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| descriptibilis | definable | beside descripcio definition and describere define. |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| veritas connexionis | truth of connexion | the truth of a conditional law (if he changes his habit, he sins), on which the argument against statutes turns. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| sortilegium / sortilegus | sortilege (lot-casting) / lot-caster | fraternities as a lot cast for salvation; no row. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| strictitas | strictness | BC strictitudinem both times; render as the strictitudo row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| sacratores accidencium | hallowers of accidents | Wyclif's name for the priests of Baal; beside consecratores accidentis and the sacrare row. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| carnaliter | carnally | a mode adverb beside the ruled substancialiter and corporaliter; one word. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| equivocantes | the equivocators | those who call the host bread only equivocally; beside equivoce and equivocacio. |
| locucio figurativa / tropica (Augustine's rule) | figurative / tropical locution | CONTEXTUAL: the pair introducing Augustine's rule (*De doctr. chr.* III.16.24, *in locutionibus figuratis*), tagged under the bare *locucio* row (locution); Wyclif's own technical *locucio tropica* stays 'tropical speech' (*Euch.*). Reconciled at close-out 2026-12-25. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| proceres | great men | kept apart from the magnates row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. |
| falsi fratres | false brethren | beside pseudofratres (false friars) in one list; 2 Cor. 11:26, Douay; G note. |
| infringibiliter | unbreakably | adverb of the infringibilis row. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| cruciata | crusade | Despenser's, 1383; no row. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| persona sectaliter sequens | follow after the manner of a sect | adverb of secta; keeps the word visible. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| figura (of a habit or the host) | shape | not figure, the thing prefigured. |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| dogma (novum) | dogma | beside dogmatisare teach as dogma. |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. |
| pietas (against Douay godliness) | piety | the comment turns on what is owed to a mother; G note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| ydioticus | unlettered | adjective of ydiota unlettered man. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| appetere | crave | kept apart from affectare desire. |
| propinare | give to drink | the poisoned cup. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| indifferens, indifferencia | indifferent, indifference | a choice God leaves open. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| opinans | he who holds the opinion | beside opinative as an opinion. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| defectus essencialis | essential defect | the thesis; no row for bare defectus. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| integer (satisfaccio, sacramentum) | entire | against parcialis partial. |
| denunciare, denunciacio (absolucionis) | announce, announcement | the priest declares God's absolution; the denunciacio row is of excommunication; declare not used because declarare is make clear. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| informis (argucia) | formless | an argument without valid form; the rows' unformed is of faith and power. |
| indiffinite (dicitur) | indefinitely | the logician's indefinite proposition (no quantifier); the row's without fixed bounds does not fit; G note. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| ypocrita summus | chief hypocrite | the pope. |
| enucleare, enucleacio | lay bare, laying bare | to bring out the kernel of a teaching; no row. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| regularitas | regularity | opposite of irregularitas; no row. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| magnificencia (inanis) | magnificence | no row. |
| profectus (militancium) | progress | what torments Satan; no row. |
| angulus (Apoc. 20:7) | quarter in the Douay verse; corner in the comment | the corner row is Bernard's nook; G note 01 n. 10. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus iuris | the body of law | the legists' phrase as a parallel; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| baptizacio spiritualis | spiritual baptizing | under the baptisacio row. |
| seductivus (error) | which seduced | adjective of seducere, as fallacias seductivas at 682.5. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| temptabilis | who can be tempted | of the pope. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| futura contingencia | future contingents | the schools' term, here touching the pope himself; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| philomanticus | philomantic | adjective of the philomancia row. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omissio (Christi) | omission | a way of teaching, not the sin. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| in articulo (capcionis) | at the point of | beside in necessitatis articulo. |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. |
| medicina | medicine | the remedy against the two popes; recurs, no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| seductivus | seductive (of the monster); one who leads astray (of the friar) | no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| solucio, resolucio (ordinum) | dissolving, resolution | of the orders into the one Christian order; not the resolving of an argument. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| mendaciter | lyingly | no row. |
| plantacio | planting | Douay plant inside Matt. 15:13; plantaria has plantings. |
| petra iusticie | the rock of justice | Christ as foundation; no row. |
| schisma; scismaticus | schism; schismatic | no row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| simoniacus; symoniace | simoniac; by simony | beside simonia and symoniace hereticus. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| pater mendacii | father of lies | John 8:44; no row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| eleccio (summi pontificis) | choice | the choosing of Christ, playing on papal election; C note 04 n. 3. |
| summus pontifex (Christ, in play with the pope) | highest pontiff | the row has high priest; one English keeps the play with 555.1 and 555.6; C note 04 n. 3. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| fides (dare fidem suam) | give one's faith | belief and pledge at once; C note. |
| cristianismus | Christendom | what the apostles built up; no row. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| adiutores (dei) | coadjutors, after 1 Cor. 3:9 (Douay); helpers elsewhere | no row. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| cantus, cantacio | chant, chanting | of the choir office; no row. |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| gravedo (pene) | heaviness | of penalty, not of sin; the row allows both. |
| maturiacio (apostematum) | ripening | of an abscess coming to a head; no row. |
| fides militans | the faith militant | after the church militant; C note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| reprehendere | rebuke | sixth kind of consent; redarguere varies between rebuke and refute in the rows. |
| placide | pleasingly | so as to please; C note. |
| impossibilire | make impossible | rare verb. |
| obediencia resistiva | resistive obedience | obeying God by withstanding a superior; the card's rendering, no row; tagged on "obedience" only. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| secta cristiana | the Christian sect | beside secta Cristi; no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| sub non gradu | below any degree | literally under no degree; C note. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| appendicia | appendages | what hangs on the sects; not appendiculum arm. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| virtutes theologicas | the theological virtues | faith, hope and charity; no row. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| miraculum | miracle | kept apart from mirabile wonder (251.2). |
| seduccio | seduction | of the secular lords; the rows have only seductor and meridiana seduccio. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| perquirere (sibi) | acquire | of stipends and of the world; not the perquirere purchase row (land). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| communis opinio | the common opinion | set against the faith; by the opinio row. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| nostrates | our countrymen | no row. |
| ingratus (Christ's soul, to God) | ungrateful | by the exception in the ingratus row; note 6. |
| seminarium (dissensionis) | seed-bed | no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| mundi divites | the rich of the world | beside mundo divites rich to the world. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| redditus tenuare | make revenues thinner | lower the rents; no row for tenuare. |
| satisfaccionem restituere | restore satisfaction | to king and kingdom; by the satisfaccio row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| capacitas (hominum) | capacity | all that a man can do for God; no row. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| infectivus | which infect | by the inficere family. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. |
| curiositas (sciencie) | curiosity | beside the curiositas superflua row; no bare row. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| figuralis (dogma) | figural | adjective beside the figuraliter row. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| philomancia | philomancy | love-magic (*De contrarietate duorum dominorum* ch. 2, *Pol. Works* II, 700); beside nigromancia necromancy. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| paulative | little by little | no row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| eleccio (presumpta) | presumptuous choice | under the eleccio (ceca) row; C note. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| seducere (seduxisti) | seduce | parody of redemisti, Ps. 30:6; no row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| in mortis articulo | at the point of death | by the in necessitatis articulo row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| integrare; integritas (ecclesie) | make whole; wholeness | the three-part church. |
| subtiliare (partes, fideles) | refine | third shade of the CONTEXTUAL row: make fine by dividing; C note. |
| vinculatus | bound | of the married man, 1 Cor. 7:27 alligatus; C note. |
| perplexus | perplexed | The moral-theology sense: bound to sin whichever way one turns. Ruled 2026-09-28. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| conversacio | manner of life | "conversation". |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". |
| irreligiositas | irreligion | Ruled 2026-10-02. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| ydiota | unlettered man | Never "idiot". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| signa (of an argument) | stages | |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| amerciare; multacio | amerce; fine | Legal terms. |
| monstracio | muster | |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| denominacio; denominare | naming; to name | The argument turns on it. |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| habitus fidei | habit of faith | |
| pars quantitativa | quantitative part | |
| ecclesia nuncupativa | the church in name only | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| species specialissima | most special species | |
| unum per accidens | one by accident | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| equivoce | equivocally | |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| responsalis | the respondent | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| perplexitas | perplexity | The noun beside *perplexus* "perplexed". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| sophista | sophist | Kept apart from *sophisma*. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| signaculum | seal | |
| laicatus | the lay state | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| pars integralis | integral part | |
| res sacramenti | reality of the sacrament | |
| perfeccio secunda (mundi) | second perfection | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| palliacio; palliare | cloaking; to cloak | |
| potestas iudiciaria | judicial power | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| decretiste | decretists | The commentators on Gratian. |
| officiarii | officers | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| primogenitura | primogeniture | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| maneries | kind | |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| dileccio | love | Kept apart from *caritas* "charity". |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| impertinens; impertinencia | irrelevant; irrelevance | |
| eleccio equivoca | equivocal election | Ch. 8's two elections (God's and men's). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| connexio | conditional (proposition) | Logic: the "if … then" proposition. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| media (of an argument) | middle terms | |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| equivocacio | equivocation | |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". |
| preternecessarius | beyond necessity | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| pallium privilegii | cloak of privilege | Kept apart from *palliacio* "cloaking". |
| sacramentum cesareum | caesarean sacrament | Ironic. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| spissius (vivere) | more closely | Of living to a rule. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| capitalis eleccio | the chapter's election | |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| pagina (of a law) | page | |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| indiffinite | without fixed bounds | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| est dare | one may posit | |
| postponere | set aside | "put after". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). |
| salubriter | wholesomely | |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| scandalizare (the saints) | defame | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| evangelisacio | preaching of the gospel | |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| affectus | affection | Set against *intellectus*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| delecio | blotting out | Beside *delere* "blot out". |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| infecte (loquendo) | imperfectly | C *logice* in another hand. |
| concordancie (legum) | concordances | |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. |

---

## Chunk 07-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-07-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-07-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "58.8–62.37"
divisions: "cap. 7 (heading 'CAPITULUM SEPTIMUM.' at 58.0); part 1 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1340 words; 1337 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n65–n69 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 7, part 1: [TITLE]

## ¶1 · 58.8–59.2

> [p. 58] Cum tres iuris maneries scilicet canonicum, divinum et civile testantur concorditer quod licet hereticum a bonis tam naturalibus quam fortuitis spoliare, consonum videtur pro enucleacione ulterioris materie videre que sit racio formalis heretici. Et docet Lyncolniensis in quodam libello speciali istius materie quod heresis est dogma falsum scripture sacre contrarium, pertinaciter defensatum. Cum autem quelibet res secundum Augustinum necessario dicit se ipsam, patet quod sive habitualis sive sermocinalis sive operalis locucio sive unum ex omnibus hiis aggregatum, movens ad inducendum homines in errores, potest dici racionabiliter dogma falsum. Sed cum scriptura sacra sit fides catholica que est sermo Dei et sic veritas (iuxta illud Johannis X, 35: Non potest solvi scriptura: quem pater sanctificavit et misit in mundum) patet quod heresis est dogma falsum doctrine Christi contrarium. Nec illud sufficit, quia tunc omnis peccans in docendo falsum foret hereticus: ideo oportet tercio ad ultimum complementum heresis quod sit pertinaciter defensatum. Et intelligo pertinaciter sicut habitualiter, quando aliquis docet publice pretextu inanis glorie vel comodi temporalis errorem ecclesie infectivum, et post primam correpcionem evangelicam et secundam et terciam manet in malicia dogmatis obstinatus. Unde heresis grece latine diciter divisio, et hinc medici medicinas vocant divisivas flegmaticis, cuiusmodi sunt quatuor semina diuretica. Et Aristoteles primo Ethicorum vocat eleccionem, in qua bonum a malo dividitur, proheresim; et istum sensum dicit Lyncolniensis [p. 59] se extraxisse a Grecorum sentenciis; et concordant Latini catholici.

[ENGLISH]

## ¶2 · 59.3–59.18

> [p. 59] Ex quo patet quod omne falsum et omne peccatum hominis est in heresim inductivum. Nam omne falsum palam et pertinaciter edoctum est scripture sacre contrarium, cum ipsa contineat omnes veritates. Ideo non est alia falsitas impossibilis vel contingens, quin ex defensione illius homo posset induci cum paribus in heresim; falsitas autem ex parte rei non est heresis, cum non existat, sed disposicio mala qua quis formaliter denominatur hereticus. Nec est simplex error intellectus heresis, sed oportet quod sit error intellectus et affectus palam edoctus, et usque ad correpcionem triplicem defensatus: et illa disposicio aggregata vel ex illis resultans est heresis. Et patet quod peccatum quodcunque humanum, si sit tale quod potest in talem habitum malum vel disposicionem inducere quod omne peccatum humanum, est in heresim seductivum.

[ENGLISH]

## ¶3 · 59.19–59.33

> [p. 59] Patet secundo quod omnem heresim antecedenter comitatur error intellectus et affectus ac peccatum mortale pro quo est excommunicacio fulminanda. Cum enim nemo manet induratus in opinione erronea, nisi appareat sibi bonum, eo quod nichil appetitur nisi sub racione, qua apparet esse bonum, palam sequitur quod omnem heresim comitatur antecedenter error utriusque potencie. Ideo dicit Aristoteles quod omnis malus ignorans. Non enim est possibile quod pure ex errore intellectus ita impossibilium; quo dato sequitur nichil esse resultet heresis. Ideo communius mundani ydiote ex ignorancia scripture cadunt in heresim quam theologi vel philosophi, eciamsi erraverunt circa impossibilia speculando, verum tamen contigit hereticos associare sibi theologos honorum vel bonorum fortune cupidos ad suam heresim palliandum.

[ENGLISH]

## ¶4 · 59.35–60.36

> [p. 59] Ex istis videtur tercio posse sequi quod heresis periculosissima sequatur ex avaricia sacerdotum. Potest enim esse quod pars sacerdotum Christi mundo potencior sit tantum dedita avaricie ac civili dominio, quod doceat tam pertinaciter tam verbo quam opere [p. 60] quod licet illis secundum legem Christi secularibus negociis principaliter intendere et ecclesiam Christi de tanto in edificacionem crescere sequendo Christi vestigia, de quanto magis tumescat civili dominio, et sic debere maiorem sollicitudinem in temporalia quam in eum proicere; licet enim quis verbaliter tamquam ypocrita illud neget, potest tamen esse cum hoc quod opere et opinione illud edoceat, coniecturando media per potentes seculi conductos diviciis ad extinguendum quoscunque predicantes sacerdotes Christi debere vel habere civiliter. Cum ergo hec omnia sint sacre scripture contraria (ut patuit partim ex dictis et patebit planius ex dicendis), patet quod ex avaricia sacerdotum ecclesie potest talis heresis paulatim insurgere. Unde sicut ecclesia Judeorum fuit male regulata per iudices, peius per reges, pessime per sacerdotes, quorum avaricia inducens heresim de Messia fecit eos ipsum negantes in mortem eius proditorie conspirare, sic potest contingere quod ecclesia Christi sit per apostolos seculi iudices optime regulata; secundo per reges sed male, qui post dotacionem ecclesie constituunt sibi prepositos in suis ecclesiis, sed tercio pessime per sacerdotes qui aspirantes ad principale mundi civile dominium postposita lege Christi solicitentur precipue per que media symoniaca possent perplexius mundum sibi subicere; et crementum illius irreligiositatis innuit Apostolus prima Thim. VI, 7, ubi describendo hereticos quosdam estimantes questum esse pietatem sic infert: Nichil intulimus in hunc mundum, haut dubium, quia nec auferre quid possumus. Et sequitur regula quam Bernhardus exponit: Habentes autem alimenta et quibus tegamur hiis contenti simus; nam qui volunt divites fieri, incidunt in temptacionem et in laqueum diaboli et in desideria multa et inutilia et nociva que mergunt homines in interitum et perdicionem. Radix enim omnium malorum est cupiditas, quam quidam appetentes erraverunt a fide.

[ENGLISH]

## ¶5 · 61.1–62.4

> [p. 61] Ex istis videtur michi quod non omnes qui nuncupantur partes ecclesie sunt christiani catholici vel fideles: si enim sunt christiani, tunc sunt Christi discipuli; sed nemo potest esse Christi discipulus nisi renunciet omnibus que possidet, ut dicitur Luc. XIV, 33 et exponitur infra capitulo.. Sed multi sunt nominetenus in ecclesia qui non renunciant omnibus que possident, ergo conclusio. Item secundum Augustinum De Vita Christiana nomen christiani ille frustra, false et usurpative sortitur qui Christum non sequitur. Ille, inquit, non est christianus sed Christi pocius subsannator qui nomen christiani usurpat et ei virtuose servire dissimulat. Et Bernhardus in Speculo Peccatorum: Non est vere christianus qui vita et moribus est Christo contrarius. Et patet quod si omnes tales essent subtracti ab ecclesia, pauci in retibus remanerent. Et illud meminit Lyncolniensis in sermone domino nostro pape dicendo, quod christianismus passione martyrum et predicacione confessorum olim edificatus tam in brevi angulo est constrictus. Sicut patet subtractis infidelibus, hereticis, scismaticis et excommunicatis a septem mortalibus peccatis, sic quod iam cantu lugubri plangat illud Christus Michee VII, 1, 2: Ve michi, quia factus sum sicut qui colligit in autumpno racemos vindemie; non est botrus ad comedendum, preciosas uvas desideravit anima mea. Periit sanctus de terra et rectus in hominibus non est. Oportet ergo omnes vere christianos ista respuere que hinc inimica sunt homini. Et quoad catholicum vel fidelem patet quod iste qui offendit in uno articulorum fidei, factus est omnium reus, sic quod tunc non credit aliquem sicut debet. Omnis enim peccator cum errat in actu peccati quem iudicat esse licitum errat in fide, licet credat aliquem articulum informiter sicut demon. Sic igitur carens caritate, licet iudicetur esse iustus, apud homines politicos est iniustus, cum minimum vicium privat omnem iusticiam vel virtutem, sicut minimus defectus quo a [p. 62] fide erratur, inficiendo constituit infidelem, signa tamen sunt equivoca secundum quid et similiter vel iuxta communem distinccionem secundum fidem informem et caritate formatam.

[ENGLISH]

## ¶6 · 62.5–62.27

> [p. 62] Et patet quod theologus habeat materiam predicandi in ecclesia fidem Christi, quia totus error in ecclesia originatur ex modicitate vel defectu fidei christiane. Quis enim peccaret nisi discredendo magis bonum minus bono postponeret? Unde secundum doctores fides que secundum Apostolum Eph. VI, 16 est scutum contra tela hostium deest tripliciter viatori, primo quando titubat ex defectu colligancie caritatis, secundo quando est integrata et firmiter colligata, sed ex nimia tenuitate deest soliditas sufficiens ad resistendum iaculis; tercio quando est ex defectu substancie fidei quoad multos articulos perforata, dum credit hos articulos fidei, hos discredit; et sic colligacione, tenuacione et perforacione deest fides vianti secundum defectus trium virtutum theologicarum que secundum doctores in sua perfeccione similiter sunt connexe. Sicut enim non sufficit habere scutum eciam optimum, nisi fuerit debite colligatum, nec hoc sufficit habere scutum, nisi fuerit in sua substancia spissum; nec hec duo sufficiunt nisi in substancia sua sit integrum, proporcionaliter est de fide. Et sicut non refert ex quo istorum trium defectuum corporaliter militans moriatur, sic non refert quoad spiritualem pugnam ex quo istorum trium defectuum fidei christianus spiritualiter moriatur.

[ENGLISH]

## ¶7 · 62.28–62.32

> [p. 62] Primum defectum fidei causat concupiscencia oculorum, ut patet de provolutis in temporalibus extincto in eis vinculo caritatis; quod figuratur per Petrum qui in fluctibus cepit mergi Matth. XIV. Unde audivit a Christo: Modice fidei quare dubitasti?

[ENGLISH]

## ¶8 · 62.33–62.37

> [p. 62] Secundum defectum causat carnalis concupiscencia ex qua delectabilia sensui nostro presencia precipue sunt temporalia, oportet enim spissando fidem ad futura eterna lumen fidei penetrari; et inde rogarunt apostoli Luc. XVII, 5: Adauge, inquiunt, nobis fidem.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 58: *Lyncolniensis* (print = bt) [SUB]
  - 61: *VII, 1,* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 58:
12. Cod.: Lymcon.
---
2. Eadmeri Lib. De Excellentia b. Virg. Mariae ed. Paris 1721, pag. 142 very loosely quoted.
12. De Civili Dominio pp. 392 note 23, 393.
34. Aristoteles Eth. Nic. I, 4.

p. 59:
1. In marg.: Heresis Grece.
26—27. Hic locus corruptus est.
---
26. Cf. Sermones I, pag. 150, 182.

p. 60:
10. Hic locus corruptus est.
19. apostolos; amplos in cod.
20. res in textu; reges in marg.
26. In marg.: Prima.
---
13. Cf. Opus Evangelicum I, pag. 367, 368.
14. Cf. de Civili Dominio I, pag. 194, 195.
28. I. Tim. VI, 8.
30. S. Bernardus, ut supra.
35. I. Tim. VI, 10.

p. 61:
1. Cod.: qui deest.
11. In marg.: Subsannator Christi.
16. Cod. ut sepe alias Lymconiensis.
27. In marg.: vere.
---
8. S. Augustini Opp. tom. VI, App. pag. 186.
13. Rectius in Serm. X: In Coena Domini, pag. 1804.
16. Cf. Brown, Fasc. rer. expet. II. pag. 251.
23. Cf. De Ecclesia, pag. 99.
29. Jacobi II, 10.

p. 62:
19. Cod.: sunt que.
28. In marg.: 1.
33. In marg.: 2.
---
32. Matth. XIV, 31.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 58: siquidem nullum in hiis que Dei sunt iuste debet habere qui voluntati eius in hiis que Dei sunt non veretur pravis | actibus contraire. ^ | heresis est dogma falsum scripture sacre contrarium, pertinaciter defensatum. | Non potest solvi scriptura: quem pater sanctificavit et misit in mundnm) | dogma falsum | pertinaciter defensatum. | heresis quid et satis late.
p. 59: omnis malus ignorans.
p. 60: Nichil intulirhus in hunc mundum, haut dubium, quia nec auferre quid possumus. | Habentes autemlo alimenta et quibus tegamur hiis contenti simus; | Radix enim omnium malorum est cupiditas, | Ecclesia Christi decrescit. | apostolos; amplos
p. 61: renuncict ommbus | que possidet } | non est christianus | sed Christi pocius subsannator qui | nomen christiani usurpat et ei virtuose servire dissimulat. | Non est vere christianus qui vita et moribus est Christo contrarius. | Ve michi, quia factus sum sicut qui colligit in autumpno racemos vindemie; non est botrus ad comedendum, pre- | ciosas uvas desideravit anima mea. Periit sanctus de terra et rectus in hominibus non est. | qui offendit in uno articulorum fidei, factus est omnium | Christianus Christi discipulis. | Subsannator Christi. | Cantus lugubris Christi.
p. 62: est scutum contra | tela hostium | Modice fidei quare dubitasti? | nobis fidem. | Colligatum spissum integrum oportet esse scutum. | Tres defectus Jidei in quibus moritur spiritualiter christianits.
```

---

## Chunk 07-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-07-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-07-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "63.1–67.26"
divisions: "cap. 7 (heading 'CAPITULUM SEPTIMUM.' at 58.0); part 2 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1330 words; 1330 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n70–n74 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 7, part 2: [TITLE]

## ¶1 · 63.1–63.8

> [p. 63] Tercium defectum causat curiosa dispersio in errores quoad defectum fidei in particulas; et hoc videtur innui Matth. XVII, 19 in conpaccione seminea, cuius partes propinque iacent, cum dicitur: Si habueritis fidem ut granum synapis, dicetis monti huic: transi et transibit. In omnibus istis deficit nobis fides, quod si secundum partem fidei deficientem in nobis assit infidelitas sibi contraria, tunc sumus a fide devii.

[ENGLISH]

## ¶2 · 63.9–64.5

> [p. 63] Ex istis videtur ulterius, cum quilibet christianus debet se pro fide usque ad mortem exponere et indifferenter tam maiorem quam minorem in ista causa corripere, quod sine privilegio graduum vel dignitatum ecclesie inferior sufficiens debet superiori peccanti resistere. Sic enim Paulus restitit Petro in facie, quia reprehensibilis erat Gal. II, 11; sic Salomon nedum restitit sed deposuit Abiathar summum pontificem III. Reg. II; sic Yosias restitit Yoyade summo pontifici IV. Reg. XII, quia secundum beatum Gregorium figuratum est per correpcionem resistivam asine Balaam Num. XXIII. Et tangit istam Gracianus II, q. VII. Quotquot autem leges vel auctoritates correpcioni, accusacioni subditi videntur repugnare, omnes intelligende sunt de accusacione vel correpcione inprudenti vel temeraria, quod figuratum est per Petrum presumentem dominum suum corripere, quando dixit: Absit hoc a te Domine Matth. XVI, 22. Unde sanctus Thomas secunda secunde XXXIII sic concordans scripturas dicit: Quod in causa fidei quilibet sciens debet cum Paulo contra quemcunque peccantem habita oportunitate se modeste exponere. Unde, ut dicit, in quantum superior quoad homines committit peccatum, inferior inmunis, dum sit ut sic Deo accepcior est quoad Deum superior. Et moveret ad hoc dileccio Dei et proximi. Dileccio Dei, cum quilibet professus Deo ut summo domino ac patri dilectissimo obligatur ex iure omagii contra omnes domino contrarios se morte exponere. Aliter enim tacens in tanto dedecore Dei sui foret traditor, in effectu adversario suo consenciens. Unde [p. 64] quotquot acceperunt Deum, per fidem dedit eis potestatem filios Dei fieri et per consequens in causa patris sui contra principem mundi se gratanter exponere. Aliter indubie vel nichil vel minus debite diligit Deum suum.

[ENGLISH]

## ¶3 · 64.6–64.13

> [p. 64] Secundo ex lege dileccionis proximi patet idem. Nam iuxta Augustinum quilibet debet diligere spiritum et per consequens personam proximi plus quam corpus proprium vel vitam propriam corporalem, eo quod est sibi melius, ergo pro salvacione proximi debet animam corporalem minus bonam eciam ad mortem exponere. Aliter enim non diligit proximum, ut debet velle se ipsum illum diligere.

[ENGLISH]

## ¶4 · 64.14–65.19

> [p. 64] Tercio patet idem ex lucro comercii; cum enim quilibet debet cuicunque proficere, patet quod quilibet habet in peccato cuiuslibet interesse, quia peccat in quemlibet et preter hoc observata regula caritatis non est conpossibile quin eciam moriens plus sibi lucrifaciat. Veritas igitur salubris ut fides catholica occurrente opportunitate circumstancie est dicenda. Aliter enim Christus et sancti martyres non se exponerent morti in summo periculo, ubi adversarii occasione accepta passi sunt summum scandalum. Est iste est sensus Christi Matth. XV, 12, quando discipuli dixerunt: Scis quia Judei audito hoc verbo scandalisati sunt. At ille: Omnis plantacio, quam non plantavit pater meus celestis, eradicabitur, quasi diceret; propter ruinam prescitorum non debet homo debitam correpcionem predestinatorum dimittere, quia satis est non dare scandalum. Quando queso opponeret se Christi miles in causa Domini, si in rebellione novella ante maturatam rabiem retrocederet? Et ista sentencia patet XXIII, q. 5: Si, inquit decretum, per hec preter nostram voluntatem cuiquam malum acciderit, nobis non inputetur, alioquin nulla ferramenta fierent, ne quis ex ipsis se ipsum vel alium interimat. Et sequitur: Quid enim in usu hominum est bonum vel licitum, unde non possit pernicies irrogari? Ad istam [p. 65] paginam professores scripture sacre intenderent et non propter honorem vel lucra sectanda nec propter timores vel pericula inferenda dimitterent quin fidem Christi quam professi sunt oportunius et inportunius predicarent. Omissio quidem istius quod debet fieri est peccatum mortale primarium, unde Ysai. VI, 5 Ve michi, quia tacui, et ob defectum ymmo propter remissionem correpcionis huiusmodi Heli est mortuus et in suis posteris degradatus; patet I. Reg. II. Et angelus ecclesie Sardensis ob defectum huiusmodi correpcionis descriptus est ut mortuus ac sic in separacione subita nisi se correxerit detrudendus, ut patet Apoc. III. Illud quidem officium habuerunt generaliter omnes prophete veteris testamenti. Unde non memini aliquos quin passi fuerunt in hac causa a Moyse usque ad Baptistam. Et hoc docetur Jerem. I, 10: Ecce constitui te super gentes et regna et cetera; quanto magis doctores novi testamenti quorum officium ex maiori obligacione est adversarios Christi corripere.

[ENGLISH]

## ¶5 · 65.20–66.6

> [p. 65] Ideo (si non fallor) cum obligamur ex precepto tamquam boni milites Christi Jesu laborare pugnando contra inimicos crucis Christi, nos ignavi et desides propter gloriam aut favorem seculi, propter timorem amissionis temporalium vel illaciones penalitatum corpori peccamus mortaliter accidia ac defectu caritatis, cum diligimus plus hec temporalia quam Deum vel proximum. Et cum in hiis que concernunt mandata Dei et per consequens salutem anime, tenemur plus obedire Deo quam homini, patet quod ex nulla humana obediencia vel precepto debemus illud omittere. Act. IV patet quomodo apostolis predicantibus veritatem ewangelicam ad maximum scandalum Judeorum, loquentibus illis ad populum supervenerunt sacerdotes et magistratus templi et Saducei, dolentes quod docerent populum et iniecerunt in eos manus et posuerunt eos in custodiam. Et post Annas princeps sacerdotum et Cayphas et Johannes et quotquot erant de genere sacerdotali dixerunt ne amplius divulgetur in populum. Comminemur, inquit, eis, ne ultra loquantur in nomine huius [p. 66] ulli hominum. Et vocantes denunciaverunt, ne omnino loquerentur nec docerent in nomine Jesu. Petrus vero et Johannes respondentes dixerunt ad eos: Si iustum est in conspectu Dei vos pocius audire quam Deum, iudicate. Unde V capitulo idem apostoli responderunt: Obedire oportet magis Deo quam hominibus.

[ENGLISH]

## ¶6 · 66.7–66.20

> [p. 66] Ex isto processu patet michi quod docemur sub pena peccati mortalis, assistente circumstancia capacis auditorii et a Deo data sufficiencia predicandi, non omittere propter scandalum nobis verisimiliter imminens veritatem ewangelicam predicare: tunc enim Deum non diligimus ut debemus; et per consequens cum tenemur ex fide in Deum credere, hoc est, per amorem sibi firmiter adherere, patet quod ex defectu primi articuli fidei sumus quodammodo infideles. Omnis enim peccans mortaliter est ut sic infidelis in isto articulo, eo quod videns in arma domini sui, cui in baptismo fecit omagium, hostes inpingere accidiose consentit, bello iam existente, reviviscente et ingravescente ex nominetenus Christi militis desidia.

[ENGLISH]

## ¶7 · 66.21–67.2

> [p. 66] Et sic intelligitur dictum Augustini positum in decretis XI, questione III: Quis non vult, et iste nocere desiderat. Quoad ortum scandali, notet homo (ut supra) quod sufficit quod non sit occasio taliter male data; sed quis dubitat quod theologus non male dat occasionem, licet alii male accipiant in predicando veritatem salutarem ewangelicam. I. Cor. I, 23 dicitur: Nos autem predicamus Christum crucifixum, Judeis quidem scandalum. Et I. Petr. II, 8 dicitur: Cristus petra offensionis et lapis scandali. Scio quidem quod ex deliberacione spiritus consilii credita insufficiencia sacerdotis nisi in capacitate adiutorii est veritas ewangelica pro tempore subticenda. Scio insuper quod veritas impertinens ad salutem, cuiusmodi sunt veritates contingentes circa occupacionem temporalium, que vere fratrem non corriperent, est pro loco et tempore, supposita preservacione, commendacio [p. 67] retinenda, ut contingit de veritate dicta in placitis cum sibi similibus.

[ENGLISH]

## ¶8 · 67.3–67.26

> [p. 67] Unde XI, questione I, sic dicitur. Tributum petit imperator, non negamus: agri ecclesie solvant tributum. Si agros desiderat imperator, potestatem habet vindicandorum. Tollat eos, si libitum est: imperatori non dono, sed non nego. Ex quo dicto magni doctoris Ambrosii videntur michi tria per ordinem; primo quod ecclesiastici debent in solucione temporalium principibus obedire (ut est declaratum capitulo—). Secundo noto quod ecclesiastici debent in casu redditus donatos a dominis temporalibus redonare. Et tercio noto quod ecclesiastici non debent sollicitari placitando pro temporalibus nec indignis contra conscienciam suam annuere. O quam felices forent clerici simplici oculo pro lege Christi se exponere, ut tanto labore atque discrimini sicut se exponunt deficiente causa martirii pro temporalibus perquirendis. Unde super isto verbo Non nego glossa sic loquitur: Non nego, corporaliter me exponendo, quia pro temporalibus me morti exponere non debeo, pro altaribus libenter ymmolabor. Et eadem est sentencia XII, questione VIII. Ex istis colligitur quod solum pro veritate ewangelica est sic constanter, non timendo bonum corporis vel fraternum scandalum, decertandum, quia solum in ista causa, in qua paciens foret martyr huiusmodi, est veritas ewangelica, ut patet XXXIX capitulo: ergo conclusio.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 63:
1. In marg.: 3.
---
15—20. Decreti Sec. Pars, Causa II, Quaest. VII, cap. XLI, Gratian.
25. St. Thomae Summa l. c.

p. 64:
16. Cod.: peccant.
21. In textu: exposuerunt.
23. In marg : est.
---
1. Joh. I, 12.
32. E decreto II part. caus. XXIII, q. V, cap. VIII, De occidendis. Cf. Augustinum ad Publicolam Ep. CLIV.

p. 65:
5. In marg.: Omissio.
8. In marg.: Heli omissio.
9. In marg.: Angelus.
25. defectu deest; in marg.: Accidia, ignavia naturaliter.
38. Cod.: cominetur.
---
32. et seqq.: Act. Ap. IV, 1, 2, 3, 6, 17, 18, 19.

p. 66:
18, 19. Cod.: reminissente.
24. Cod.: occasionaliter.
35. Cod.: querve (sic) fratrem.
---
5. Act. V, 29.
22. Recte: Uterque reus est et qui veritatem occultat et qui mendacium dicit, quia et ille prodesse non vult et iste nocere desiderat. Causa XI, Quaest. III, cap. LXXX. Quisquis.

p. 67:
4. Cod.: precem habet.
6. Cod.: hos; eos in marg.
10. Cod.: Numerus capituli deest.
15. Cod.: se deest. Addidi. In marg.: Simplici oculo exponere se debet clericus.
32. Cod.: iusticia.
---
2. Recte: Si tributum. Decreti Sec. Pars, Causa XI, Quaest. I, Cap. XXVII.
18. Vide Glossam ord. ad vocem Non nego.
21. Error scribentis. Quaestio VIII non extat.
26. De Civili Dominio I, pag. 285 et seqq.
28. Ibid. pag. 265 et seqq.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 63: Si habueritis fidem ut | granum synapis, dicetis monti huic: transi et transibit. | quia reprehensibilis | Absit hoc a te Domine | Qiiod in causa fidei quilibet sciens debet cum Paulo contra quemcunque peccantem habita oportunitate se modeste exponere. Unde, ut dicit, in quantum | superior quoad homines committit peccatum, inferior inmunis, dum sit ut sic Deo accepcior est quoad Deum superior. | ociositas inducit mala, unde considerancia. u. | Subtilitas Chrisli consiliorum bene notetur. | Miratur autor. Ceremonias particulares nullas Christus exprimit.
p. 64: quotquot acceperunt Deum, per fidem dedit eis potestatem filios | Dei fieri | Scis quia Judei audito hoc verbo scandalisati sunt. | Omnis plan- | tacio, quam non plantavit pater meus celestis, eradicabitur, quasi diceret; | per hec preter nostram voluntatem cuiquam malum acciderit, nobis non inputetur, alioquin nulla ferramenta fierent, ne quis ex ipsis se ipsum vel alium interimat. | Qiiid enim in usu hominum est bonum vel licitum, unde non possit pernicies irrogari? | Scandali causantur mala. | lnducitur quod propter scandalum bonum non dimittendum. | duas tunicas habeatis, | The^au- | r j sa f e vo bis thesauros in celo, tibi nec errugo nec tinea | Homo quidam erat dives et induebatur purpura et bisso; | In die ista aufert dominus ornamentum calciamentorum | Quid ex\istis | videre? hominem ynollibus vestitum? ecce qui mollibus vestiuntur in domibus regum sunt | edentes et bibentes que aput eos | non omnes monachos nec fratres sed Cliristianos opportet esse. | due tunice. | vestimentorum usus triplex; | ad tegendum | abusus vestimentorum triplex. | Nota abusum vestimeniorum. | Yestimentorum asperitas, sed duplicitas increpatur. r
p. 65: Ve michi, quia tacui, | Ecce constitui te super gentes et regna | loquentibus illis ad populum supervenerunt sacerdotes et magistratus templi et Saducei, dolentes quod docerent populum et iniecerunt in eos manus et posuerunt | eos in custodiam. Et post Annas princeps sacerdotum et Cayphas et Johannes et quotquot erant de genere sacerdotali dixerunt ne amplius divulgetur in populum. Comminemur, | eis, ne ultra loquantur in nomine huius | Ego sum Paulus, alius Cephe vel Apollo 2b | esse quod. | Victus Christi in communi fuit. | Cum omni statu laudabile stat observancia christiane religionis. | Regula evangelica est regula regularum in qua stare foret expedicius. | monachi plurimum gloriosi. | Sergius monaclius monachus perversus. Pelagius herelicus monachus. Julianus apostata.
p. 66: ulli hominum. | Et vocantes denunciaverunt, ne omnino loquerentur nec docerent in nomine Jesu. Petrus vero et | Johannes respondentes dixerunt ad eos: Si iustum est in conspectu Dei vos pocius audire quam Deum, iudicate. | oportet magis Deo quam hominibus. | Qiiis non vult, et iste nocere desiderat. | Nos autem predicamus Christum crucijixum, Judeis quidem scandalum. | Cristus petra offensionis et lapis scandali. | Discas aut ores, doceas recreesve labores, | Qiti aufert que tua sunt ne repetas, | {personalis avaricia \ privata excellencia | disolvunt Christi ordiocium a Cliristi servicio | Extra religionem vivere, quomodo meritorium. | Obiectus triplex contra premissi.
p. 67: Tributimi petit im- | perator, non negamus: agri ecclesie solvant tributimi. Si | agros desiderat imverator. votestatem habet vindicandorum. | Tollat eos, si libitum est: imperatori non dono, sed non | Non nego, corporaliter me exponendo, quia pro temporalibus me | morti exponere non debeo, pro altaribus libenter ymmolabor. | solvit didragma | carceris custos verba hec Paulo, quia miserunt magistratus ut dimittamini. Nunc ergo exeuntes ite in pace. Pau- \b lus autem dixit eis: Cesos nos publice, indempnatos, homines Romanos miserunt in carcerem et nunc occulte nos eiciunt. Non ita, sed veniant, et ipsi nos eiciant. | Si hominem | Romanum et indempnatum licet vobis flagellare? | Ad tribunal, | Cesaris sto, ubi oportet me iudicari. | Judeis non nocui, sicut tu melius nosti; si enim nocui aut dignum morte aliquid feci, non recuso mori. Si vero nichil est horum, qui hii accusant me, nemo potest me illis dare. Cesarem appello. Cui Festus cum consilio locutus respondif. Cesarem appellasti, ad Cesarem ibis. | habent a Deo potestatem, | niam data est vobis potestas a Domino et virtus ab altissimo.
```

---

## Chunk 07-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-07-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-07-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "67.27–69.5"
divisions: "cap. 7 (heading 'CAPITULUM SEPTIMUM.' at 58.0); part 3 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "361 words; 361 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n74–n76 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 7, part 3: [TITLE]

## ¶1 · 67.27–68.4

> [p. 67] Ex hoc patet ulterius quod veritas de possibili ablacione temporalium ab ecclesiasticis XXXVII capitulo declarata est valde predicabilis, ut ibi dicitur. Cum veritas sit ewangelica, ex cuius noticia cum suis appendenciis peccata ab ecclesiasticis caverentur, demum ad curandum ecclesiarum iusticiam moverentur et clerici ab inpetracione insaciabili temporalium artarentur. Veritas enim que est per se bona, de quanto laboriosius oculo [p. 68] simplici promulgatur, de tanto est uni parti vel utrique utilior. Non sic autem de bonis nature et fortune que sunt bona per accidens; in illis enim foret vicium in excessu.

[ENGLISH]

## ¶2 · 68.5–68.26

> [p. 68] Et si obicitur quod domini temporales ex isto caperent audaciam ad iniuste spoliandum ecclesiasticos bonis suis, dicitur quod ex prima veritate, qui est Christus, ex sua conversione, predicacione ac miraculorum faccione ceperunt Judei cece occasionem ad opera iniustissima faciendum. Ideo consideret, rogo, sic meditans, utrum sit melius veritatem evangelicam, reductivam ecclesie ad statum in quo Christus eam instituit, predicare, quam paliare potestatem clericorum sophisticam, quod in nullo casu quitquid fecerint a dominis temporalibus puniantur; hoc enim est mendacium, scripture sacre contrarium, quod quis asserendo peccat mortaliter, dat occasionem ad subvertendum ecclesiam; quod monstruose fieret, si sacerdotes Christi essent conversi in dominos civiliter coactivos. Licet enim abusus temporalium sit in laicis ecclesie turbativus, tamen abusus illorum in clericis est striccius illis renunciantibus longe amplius ecclesie infectivus, tum propter peccati gravedinem ex obligacione stricciori quam Deo infringunt, tum quia sic obscuraretur speculum ecclesie conversum in terrestrem materiam et deficeret a montibus lumen intelligencie vallibus radiandi.

[ENGLISH]

## ¶3 · 68.27–69.5

> [p. 68] Consideret insuper sic opinans utrum clerici reducti ad statum quo Christus ipsos instituit forent disposiciores ad ortandum dominos temporales ne iniurientur ecclesie, abutendo diviciis, quam modo institutione Cesaris dotati diviciis (si non fallor) timor cleri perdendi divicias et candens affeccio perquirendi ac secularis exemplacio viciosa facit hos ut canes strangulatos mutescere, hos verbis mendacibus ac adulatoriis que sunt oleum peccatorum seculares seducere et hos populum laicalem perniciose exemplo subvertere. Quo contra si clerici habitualiter abutentes diviciis forent reducti ad limites temporalium quos Paulus instituit, tunc audacius peccatis [p. 69] laicorum resisterent, legem Christi et non Cesaris predicarent, sanctitate vite, humilitate et paciencia dominos temporales superarent; ideo indubie, si emendatis cleri abusibus foret peius ecclesie (quod non credo), cleri desidia foret causa.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 67:
4. Cod.: precem habet.
6. Cod.: hos; eos in marg.
10. Cod.: Numerus capituli deest.
15. Cod.: se deest. Addidi. In marg.: Simplici oculo exponere se debet clericus.
32. Cod.: iusticia.
---
2. Recte: Si tributum. Decreti Sec. Pars, Causa XI, Quaest. I, Cap. XXVII.
18. Vide Glossam ord. ad vocem Non nego.
21. Error scribentis. Quaestio VIII non extat.
26. De Civili Dominio I, pag. 285 et seqq.
28. Ibid. pag. 265 et seqq.

p. 68:
8,9 Cod.: ceperunt in marg.
25. Cod.: defecerit.
---

p. 69:
31. Cod.: quod quicquid.
33. Cod.: deviat.
34. In marg.: quod.
---
13. I. Cor. XVI, 14.
17. Joh. I, 16.
29. I. Cor. X, 31.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 67: Tributimi petit im- | perator, non negamus: agri ecclesie solvant tributimi. Si | agros desiderat imverator. votestatem habet vindicandorum. | Tollat eos, si libitum est: imperatori non dono, sed non | Non nego, corporaliter me exponendo, quia pro temporalibus me | morti exponere non debeo, pro altaribus libenter ymmolabor. | solvit didragma | carceris custos verba hec Paulo, quia miserunt magistratus ut dimittamini. Nunc ergo exeuntes ite in pace. Pau- \b lus autem dixit eis: Cesos nos publice, indempnatos, homines Romanos miserunt in carcerem et nunc occulte nos eiciunt. Non ita, sed veniant, et ipsi nos eiciant. | Si hominem | Romanum et indempnatum licet vobis flagellare? | Ad tribunal, | Cesaris sto, ubi oportet me iudicari. | Judeis non nocui, sicut tu melius nosti; si enim nocui aut dignum morte aliquid feci, non recuso mori. Si vero nichil est horum, qui hii accusant me, nemo potest me illis dare. Cesarem appello. Cui Festus cum consilio locutus respondif. Cesarem appellasti, ad Cesarem ibis. | habent a Deo potestatem, | niam data est vobis potestas a Domino et virtus ab altissimo.
p. 68: Palliare sophistice peccatum est; Cnristi institucionem predicare meritorium. | Abusus temporalium nocet laicis. | Longe ampliu^ clericis. | esse licite | Tres condiciones iustificantes activam persecucionem.
p. 69: omma nostra | in caritate fiant, | Vidimus gloriam eius quasi unigeniti a patre plenum gracia et veritate, de cuius plenitudine nos omnes accepimus. | quod non est aliud nomen sub celo, in quo oportet nos salvos fieri. | Omnia quecunque | facitis, in nomine Domini facite. | quod in ipso vivimus, movemur | et sumus. | iura civilia per Caym introducta sunt et post continuata sunt per generaciones gentilium,
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **07-a** (pp. 58–62): p. 60 *dominium*
- **07-b** (pp. 63–67): none
- **07-c** (pp. 67–69): none
