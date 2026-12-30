# Translation brief: civ-dom-2 05-c–06-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-05-c.md chunks/civ-dom-2/wyc-civ-dom-2-06-a.md chunks/civ-dom-2/wyc-civ-dom-2-06-b.md chunks/civ-dom-2/wyc-civ-dom-2-06-c.md` once and fix what it reports.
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

## Glossary (the 1488 rows these chunks use; the full file is GLOSSARY.md)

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
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. |
| suffragari | to aid by intercession | The verb of *suffragia*. Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| iuvencula | young girl | The church militant as Christ's young bride; kept apart from the Song's *adolescentula* "young maiden" (DR). |
| prepositura | office of superior | The abstract beside *prepositi*. |
| forisfacere | commit forfeiture | With an object, "make forfeit" (*Quatt. sect.* 249.7, 249.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| orator | CONTEXTUAL: bedesman / advocate / suppliant | Plural *oratores* "bedesmen" (Dialogus ruling); of one who pleads the church's cause (*orator ecclesie*, *Eccl.* 165.25, 166.4) "advocate", with a **C** note. Ruled 2026-10-02. Of one who prays to God himself (*devotus Dei orator*, *Pot. pape* 68.17) "suppliant", with a **C** note; ruled 2026-10-07. |
| exempcio | exemption | |
| expropriacio | renunciation of property | Never "expropriation" (seizure). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| panis / vinum | bread / wine | |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. |
| sanctificacio | sanctification | |
| invinacio | invination | Beside *inpanacio* "impanation". |
| proditorius seductor | traitorous seducer | |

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
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| dotacio | endowment | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| laboratores | labourers | The third estate. |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| prescripcio | prescription | The legal title by long use. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| procurator; procuratrix | proctor | Pollard's word. |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| indulgencie | indulgences | |
| oratores | bedesmen | Those bound or paid to pray for a benefactor; Pollard's side-note word. Not "those who pray". |
| commercium; commercari | trade; to trade | |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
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
| insolubilia | insolubles | The logicians' paradoxes of self-reference. |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). |
| contribules | countrymen | Lev. 25:17 (DR). |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| conquestus | conquest | |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. |
| scandalizari | be scandalized | The passive; the active row stands. |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regulus | kinglet | |
| virga / baculus | rod / staff | Wyclif contrasts them; where a Douay verse gives "staff" for *virga*, a note. |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| adiacencia (civilis) | attachment; *adiacens sibi civiliter* attached to him civilly | Goods lying beside a man by civil title, outside him. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| nomina transcendencia | transcendent names | |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| sompnus / sompnium | sleep / dream | Kept apart. |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| ex equo | on equal terms | Wyclif defines the qualifier at 127.31 ff.; one rendering needed. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| collegialiter | collegially | the community-as-owner of a college. |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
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
| assumptum | the assumption | The premiss taken for the argument. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| respectus; respectivus | relation; relational | |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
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
| redarguere | to refute | T. p. 365. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| descripcio | definition | Not "description" (T. p. 363). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| exproprietarii / exproprietarie | the propertyless / without property | The friars who profess to own nothing.; the adverb 2026-10-02 (*Eccl.* 169.6); the adjective (*status exproprietarius*) "propertyless", 2026-10-08 (*Pot. pape* 146.25). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| citra Christum | short of Christ | As *citra fidem*. |
| color (*non est color*) | colour (a plausible ground) | The period sense, as in "colour of title"; never "pretext". A **C** note at the first occurrence in each chunk. |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. |
| colorare | give colour to | The verb beside *color*. |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| incommunicans / incommunicantes (*nature*) | that do not communicate (with one another) | None predicated of, or shared with, another (Godhead, body, soul). Not "incommunicable": keep the participle. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| novelli | the newer [doctors] | |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| immediate | without intermediary | The scholastic sense, ⛔ not "at once". |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. |
| pars discretiva | discrete part | |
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
| peiorare / peioracio | make worse / worsening | |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| insolubilitas | inextricability | As *insolubiliter*. |
| peccabilis | able to sin | |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| mobilis / mobilitas | movable / movability | Of Christ's humanity (ch. 7). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| ministerialiter | ministerially | |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. |
| redarguere / redargucio | refute / refutation | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| reputacio | estimation | |
| habitacio | habitation | |
| incepcio | beginning | |
| conversio (of a proposition) | conversion | |
| humanitacio | humanation | |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| materia proxima / remota | proximate / remote matter | |
| colorate | with colour enough | With a plausible ground (cf. *color*). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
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
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| suppositalis | of a supposit | |
| beatificabilitas | beatifiability | |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| communioritas | greater commonness | |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| mixtim (bare) | in a mixed way | Beside *predicacio mixtim*. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| infirmitas (of Christ's flesh) | weakness | |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | |
| incompetens; incompetencia | unfitting; unfittingness | Not "incompetent". |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| describere | define | The verb of *descripcio* "definition". |
| aliquitas | somethingness | Being a something (*aliquid*). |
| informacio; informare | informing; inform | Of a form in its subject; not "information". |
| revera | in truth | Kept apart from *vere* "truly". |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| insolidus | unsolid | Of the modern doctors' fantasy. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| qualitas prima | first quality | Hot, cold, wet, dry. |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| predicatum infinitum / finitum | infinite / finite predicate | |
| qualitas secunda | second quality | Beside *qualitas prima*. |
| immediatus; immediacio | immediate; immediacy | With nothing between; the adjective and noun of *immediate* "without intermediary". |
| infinicies | infinitely many times | |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| mixtim dominantes | those exercising lordship in a mixed way | the greater part of the church, civil and evangelical at once; the mixtim (bare) row covers the adverb. |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| provocacio | provocation (appeal) | the canonists' synonym for appeal, set beside attestaciones and appellaciones. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| practica / praxis | practice | against contemplacio / speculacio. |
| animacio | animation | the giving of animal life in generation. |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| catheticus (noun) | cathetus | Witelo's perpendicular from the thing seen; Poole notes the original's perpendicularis. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| carta | charter | the instrument of grant, beside elemosina cartalis (charter alms). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. |
| collecta / colleccio | collection | 1 Cor. 16:1 Douay collections; Rom. 15:26 colleccionem in Douay is contribution (kept inside the verse). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| descriptive | by definition | adverb of descripcio (row: definition); tagged with descripcio. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| collectim / collective | collectively | one rendering for both, against divisim (dividedly); no row. |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. |
| redarguere (of persons) | rebuke | the row gives refute (of arguments); Grosseteste rebuking the friars is not a refutation. |
| fabulacio | fable | Douay's word; Wyclif applies it to unjust human laws, fabulaciones iniquas. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| putative (papa) | putatively | beside nominetenus, pope in name only. |
| occidui (nos) | we westerners | the Latin church against the Greeks. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| collacio (Scripturarum) | comparison | the comparing of texts; neither sense of the CONTEXTUAL row (conferral / collection). |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| quadrimembris | fourfold | after the quintimembris row (fivefold). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| honorificencia | honouring | effectual honour. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| potestas informis | unformed power | after fides informis; power without lordship. |
| honor vicarius | vicarial honour | after potestas vicaria. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| exproprietare (exproprietati) | take out of ownership | revenues taken out of the clergy's ownership; beside exproprietarie. |
| conquestor | conqueror | beside the ruled conquestus. |
| architectonice | architectonically | adverb beside architectorius (potestas). |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| inpropriare (improperare) | reproach | the abbot's reproach of seculars' ignorance. |
| apostasia monastica | monastic apostasy | founded on the monk's vow, Wyclif's charge. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| dormicio | sleeping | kept apart from the ruled sompnus sleep, as the passage alternates them. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. |
| manerium | manor | kept apart from maneries kind. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| ordo (of a sentence) | order | the judicial order of the canon's triad; not the clerical order. |
| infamia | ill fame | the noun beside the fama row (infamis disreputable); kept apart from diffamacio ill repute. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| foris factura | forfeiture | a crime that forfeits life or goods. |
| tenere in capite | hold in chief | tenure in chief; the king as the pope's tenant. |
| ymolaticius | sacrificial | of beasts fit for sacrifice. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| incarceracio | imprisonment | the subject of the chapter's close; no row. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| circumpalpitare | flutter about | of seduced seculars. |
| emplastrum (stercorum) | plaster (of dung) | temporal goods as a dressing for the wound of sin. |
| incomunicabilis (of the excommunicate) | one not to be communicated with | Matt. 18:17; communion sense, not the unshareable row. |
| carnifex | butcher | the warrior who kills without authority. |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| subtilizacio | refinement | beside variacio, the added rites. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| comitiva | company | the honest company an alleged apostate keeps. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| incepcio (university) | inception | the row gives beginning; here the master's inception feast: CONTEXTUAL sense wanted. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| parcitas | sparingness | parce vescatur, parcitas limitata. |
| insolubile (singular) | an insoluble | tagged under the insolubilia row; the row could list the singular. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| palliator | cloaker | by the palliacio row. |
| sciencia experimentalis | experimental science | the editor ties it to the charge of sorcery. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. |
| sanguisuga | horseleech | Douay, Prov. 30:15. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| expergefacere | awaken | the accidents awaken the soul to consider the sign. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| socii (moderni socii) | fellows (the modern fellows) | Wyclif's colleagues in the schools; not "companions". |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| respectus (genera respectuum) | respects (kinds of respects) | the seven categories beside substance, quantity and quality. |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| status exproprietarius | the propertyless state | under the exproprietarii row. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| cathechizacio | catechizing | the teaching the priest owes the secular before alms. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| iudaisare | judaize | of those who carry the old law's priestly judgment into the law of grace. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| ingeminare | chime | echo one another. |
| duodena | dozen | the twelve witnesses. |
| percuntacio | question | Arnulf's five questions. |
| suffragium (spirituale) | spiritual suffrage | the church's suffragia, not the aid of the suffragium row. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| iudaisantes | judaizers | under the iudaisare row; those who argue from Solomon's temple. |
| celebritas | renown | the temple's renown (fuit celebre) against the renown of the virtues. |
| novitas (privata) | novelty | the founders' and Peter's private novelties. |
| incomposite | incompositely | the sacrament without composition, pure nothing. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. |
| cathegorice / sincathegorice | categorematically / syncategorematically | the logicians' pair, beside the sinkategoremata row. |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. |
| ordo (a religious order, or the order of the church) | order | the existing ordo rows are the order of a sentence, ordo generalis / privatus, per accidens, cesareus; the plain religious sense recurs through Book III and has no row. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| abbas (Christ) | abbot | Christ as first abbot, from Abba (Rom. 8:15). |
| firmarius | farmer | one who holds land at farm, among those who owe human debts. |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| experimentatores | those who try them | those who make trial of the private orders; no row. |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| pericio | trial | uncommon; Latin doubt in the note. |
| irregularis (of the professed religious) | irregular | the regular called irregular because his rule stands outside Christ's (as 01-a n. 15). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| parcitas (usibilium, alimentorum) | scantiness | the measure of evangelical poverty. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| testificacio (gracie) | testimony | the three signs of grace. |
| parum potens | little able | the sense of pauper admitting degrees. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| mixtim (of rich and poor, *Civ. dom.* III) | mixedly | the third way of saying rich and poor. Elsewhere the mixtim (bare) row, "in a mixed way". |
| paupertas habitualis | habitual poverty | the five degrees. |
| ius utendi (civile) | right of using | kept apart from dominium civile. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| adventicius | adventitious | what comes to a man from without, against virtues and vices; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| incomposibilis | incompossible | the consummate happiness cannot stand with riches. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| nuditas (evidencie) | bareness | the doctors' want of proof. |
| instinctus | instinct | special promptings of those who hold primacy. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| curiositas superflua | superfluous curiosity | the civil lord's venial sin. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| ordo inferior quadruplex | the fourfold lower order | the four minor orders. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| conquirere | acquire | kept apart from conquestus (conquest); no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| erarium (commune) | the common treasury | the disciples' purse; no row. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| expropriare (expropriata) | expropriated | quoad civilitatem expropriata, beside the expropriacio row (renunciation of property); no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| voluntas exproprietaria | propertyless will | Augustine's will to give up the church's estates; tagged under exproprietarii. |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| fama (rumour) | report | fama sinistra in Gregory VII; the row's reputation does not fit a rumour; CONTEXTUAL sense wanted. |
| honestas (clericorum) | decency | the seemliness required of clerics; no row. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| precium | price | the price of buying and of redemption. |
| planacio (pene) | easing (of the penalty) | the lightening of punishment. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| suffragium (venale) | vote | Augustine's polity; not the suffrage or aid rows. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. |
| dispensarius | the one dispensed | the person a dispensation releases. |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. |
| victularius | victualler | one who deals in food; no row. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| exproprietas (civilis) | civil propertylessness | the noun beside the exproprietarii row; set against proprietas civilis. |
| luxuria | lechery | set against avaricia throughout ¶¶6–9. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| suffragatores | supporters | Augustine; not the suffragium rows. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| firma | farm | the fixed rent (editor's foot, Stubbs); beside the firmarius row. |
| gens sine capite / magna comitiva | a nation without a head / the great company | the routier bands; comitiva has its row. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| baro / comes | baron / earl | civil dignities; comes is earl here, not count or companion. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| bestialitas | bestiality | the counterpart of heroic virtue in Eth. VII.1; untagged. |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| induicio / hospitacio | clothing / lodging | the corporal works of covering. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| famulus / famula | household servant / serving-woman | Bede; kept apart from servus (servant) and ancilla (maidservant). |
| milites sive comites | knights or companions | Bede's thegns and gesiths; milites by its row. |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| expropriacio | expropriation | giving up ownership; beside propriacio and the canonists' appropriacio. |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| vita socialis | the social life | set against the solitary life; no row. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| ociositas | idling | kept apart from ocium idleness (its row) in the same sentence. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| decor (vindicte, universi) | beauty | the fittingness of just vengeance to the order of things; one word for both phrases. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| delictum | offence | Douay's word at Rom. 5:18. |
| subiectari | have its subject (in) | the verb of subiectum. |
| convertibilitas | convertibility | against priority quoad causam. |
| morula | little while | the time of the temptation. |
| comminatorie | by way of threat | the precept as a threat only. |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| pes superbie | the foot of pride | Ps. 35:12 Douay, carried into Wyclif's prose. |
| gula | gluttony | capital sin; castrimargia keeps gluttony of the belly. |
| luxuria spiritualis | spiritual lechery | the soul's fornication with the devil; under the luxuria row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| contraria immediata | immediate contraries | logic; just and unjust, virtue and vice. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| recreacio | re-creation | redemption as a second creation, beside creacio. |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| mereri | merit | no row beside demereri. |
| factibilitas | makeability | beside faccio. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| citra condignum | short of the condign | the schoolmen's formula for God's punishing. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| gracia baptismalis | baptismal grace | set against the grace of predestination. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| pura creatura | a mere creature | beside purus homo mere man. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| baptismus sanguinis | baptism of blood | third of the triad; the flaminis / fluminis rows exist. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| pompa (exequiarum, seculi, gentilis) | pomp | the pompa row (boasting) does not fit a funeral's pomp; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| executores (testamenti) | executors | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| suffragator | intercessor | the one who aids by intercession (verb row suffragari); the suffragatores row (supporters) is Augustine's political sense. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| suspensive | by hanging | or by suspension; C note. |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| arbitrium (suum) | decision | not liberum arbitrium free choice. |
| supple | supply | the commentator's direction to add words. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| libertus | freedman | Roman law, then of every creature before God. |
| tenementum | tenement | land held of a lord; the settled legal word. |
| in dominico | in demesne | held in one's own hands. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| fornicaria | fornicatress | a cleric's concubine, in the decretal. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| posicio (at table) | position | the place taken at the wedding and a position held; the logic row's English fits both, untagged here. |
| ius vicarium | the vicarial right | beside honor vicarius vicarial honour; the claim of the pope's place. |
| inveteracio | inveteracy | the third support of Antichrist's party, the custom's age (vetustas, 9.12). |
| practisare | reckon with | literally put into practice; C note. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| cantus novellus | the newer chant | Pange lingua; by analogy with novella ecclesia, the newer church. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| electores | electors | the cardinals who elect the pope; recurs through ch. 3. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| ineptare | make unfit | of the clergy made unfit by endowment. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| archicristiani | arch-Christians | those reputed the chief of Christians. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| abuti | use (a thing not one's own) / misuse | the cleric's use of a wife or of secular lordship; the alms misused by the froward. |
| solempnisare | solemnize | the disciples of Antichrist make a solemn thing of the blasphemers' teaching. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. |
| fornicacio spiritualis | spiritual fornication | the love of temporal goods brought in above Christ. |
| archidiaconus | archdeacon | the fourth torturer; punned on archidiabolus arch-devil. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| candens (colleccio) | burning | the eager collection of first fruits (the editor's margin: eager). |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| invalitudo (legis) | invalidity | the result of ch. VIII. |
| displicencia (de vita mala) | displeasure | the definition of penance; displicere be displeased. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| descriptibilis | definable | beside descripcio definition and describere define. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| indictare | indict | the lay people indicting the dean before the king's justice; no row. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| conciliarius | counsellor | friars as counsellors of the lords; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| ymaginacio | imagining | Wyclif's proposal, rendered literally; plan or proposal possible; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| archidiabolus | arch-devil | pun on archidiaconus (AC so read); no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| carnaliter | carnally | a mode adverb beside the ruled substancialiter and corporaliter; one word. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| aqua benedicta | holy water | recurs through ch. 17; no row. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| proceres | great men | kept apart from the magnates row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| affabilitas | affability | Grosseteste's term for Christ's bearing; no row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| verba adulterina; ordines adulterini | adulterous words; adulterous orders | one word with adulterare in 2 Cor. 2:17 and with the adulterous generation of ch. 4. |
| capitulum infame | disreputable chapter | a chapter of vices, as a convent's assembly; infamis by its row. |
| pietas (against Douay godliness) | piety | the comment turns on what is owed to a mother; G note. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| appetere | crave | kept apart from affectare desire. |
| propinare | give to drink | the poisoned cup. |
| innovare (fidem) | newly bring in | with novitas novelty. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| ut est bona | as it is good | the measure of ordered love. |
| irregularis (of a killer) | irregular | the canonical impediment; beside irregularitas; G note. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| exprobratorius | reproachful | Jude's eight words. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| immunis, immunitas (a crimine) | free, freedom | not immunity. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| facilitare ad (observanciam) | make things easy for | the facilitare row with ad. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| excellencius (includere) | more eminently | of degree, not praise. |
| partes extensive | extensive parts | pair of the partes intensive row. |
| securissimus (status) | most secure | superlative under the securitas row. |
| promotiva, retractiva | things that move forward, things that draw back | of helps to good and from evil; no row. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| a forciori | from the stronger | pair of a pari from the equal. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| informis (argucia) | formless | an argument without valid form; the rows' unformed is of faith and power. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| citra deum | short of God | below God; beside the citra condignum row. |
| equitatura | riding | the prelates' mounted state; no row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| occiduus | western | the church and pope of the West; beside the occidui row (we westerners). |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| vicarie tenere | hold as vicar | the vicarie row (vicariously) would mislead of a kingdom held for its lord. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| adulterinus (signum) | adulterous | as the verba adulterina row; of the contrived sacraments. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| infundere (potestatem) | pour into | of power or grace given; no row. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| magnificencia (inanis) | magnificence | no row. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| tegere (of Magog) | roof over | keeps the play on tectum; C note 01 n. 13. |
| sigillum commune | common seal | beside sigillum generale general seal. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| pars numeralis | numerical part | an aliquot part in ch. 3, any countable part in ch. 4; C note. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| baptizacio spiritualis | spiritual baptizing | under the baptisacio row. |
| seductivus (error) | which seduced | adjective of seducere, as fallacias seductivas at 682.5. |
| adversancia (singular) | opposition | the row has only the plural. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. |
| operarius | workman | beside laborator, labourer. |
| secunda pax, tercia pax | second peace, third peace | of man with himself, with God (Civ. dom. I, 436–437). |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| suffragari (apostolus sanctis) | aid | not intercession; doubtful, C note. |
| putativus (pater) | putative | beside the putative row; the play with reputari. |
| obtentus (sub obtentu beatitudinis, premii) | for the obtaining of | the corpus varies (hope, prospect, for the sake of); pretext also possible; C note. |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. |
| medicina | medicine | the remedy against the two popes; recurs, no row. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| seductivus | seductive (of the monster); one who leads astray (of the friar) | no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| compassibilis | compatible | of the two religions that can stand together; set against contrarie and repugnat. |
| diminutus | diminished | of the founders' religion beside Christ's; no row. |
| insolencia, insolens | insolence, insolent | of sins and of mind; no row. |
| incola | inhabitant | of the friars as residents under the lords' protection; no row. |
| de quanto | so far as | the measure of obedience; no row. |
| contencio | contention | no row. |
| incolorate | without colour | without pretext of right; C note. |
| sub obtentu (beatitudinis) | for the obtaining of | against sub obtentu, under the pretext of, 575.17; C note. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| vicarius (Satan's) | vicar | the pope as vicar of Satan; the vicarius rows are of God and Christ. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| simoniacus; symoniace | simoniac; by simony | beside simonia and symoniace hereticus. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| licenciare | to license | verb of the licencia row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| comparere, comparicio | appear, appearance | answering a summons in person. |
| insania | insanity | kept apart from vesania madness (548.8). |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| summus pontifex (Christ, in play with the pope) | highest pontiff | the row has high priest; one English keeps the play with 555.1 and 555.6; C note 04 n. 3. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| sigillum generale | general seal | the common seal of an order; no row. |
| innovacio | innovation | beside the innovare row; no row for the noun. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| adiutores (dei) | coadjutors, after 1 Cor. 3:9 (Douay); helpers elsewhere | no row. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| cantus, cantacio | chant, chanting | of the choir office; no row. |
| securare | assure | verb beside securus secure; no row. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| opus apponere (apposito) | set beside | C note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| reprehendere | rebuke | sixth kind of consent; redarguere varies between rebuke and refute in the rows. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| prioratus | priorate | the office of prior; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| onerosus, onerare, onustacio | burdensome, burden, burdening | beside the onustas and onus ecclesie rows. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| monachus | monk | the second sect; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. |
| forisfacere (transitive) | make forfeit | with an object and a dative of the lord; the row has commit forfeiture. |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. |
| miraculum | miracle | kept apart from mirabile wonder (251.2). |
| seduccio | seduction | of the secular lords; the rows have only seductor and meridiana seduccio. |
| hospicium (of friars) | lodging | the friars' house as seen by those who flock to it; no row. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| perquirere (sibi) | acquire | of stipends and of the world; not the perquirere purchase row (land). |
| irregularitates (plural) | irregularities | canonical bars from orders, by the irregularitas row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| collacio (ordinum) | conferral | by the collacio row; dacio ordinis is giving of orders. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| sigillacio | sealing | a declaration under the bishop's seal. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| collegium | college | the endowed houses of the universities; no row. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| Hospitalaria (nomen) | the name of the Hospital | the abstract, with a hint of hospitality; note. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| electi | the elect | beside predestinati; no row. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| satisfaccionem restituere | restore satisfaction | to king and kingdom; by the satisfaccio row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| fortitudo (the gift, the cardinal virtue) | fortitude | card ruling; fortis stays strong. |
| clemencia (trinitatis, sancti spiritus) | clemency | kept apart from misericordia mercy and pietas piety. |
| curiositas (sciencie) | curiosity | beside the curiositas superflua row; no bare row. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| habitudines glomeratas; glomeracio | conditions heaped together; heaping | what an order is apart from its persons; under the habitudo row; C note. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| seducere (seduxisti) | seduce | parody of redemisti, Ps. 30:6; no row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| oneracio, onerosus | burdening, burdensome (Douay chargeable, burthensome inside 2 Cor. 11:9) | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| occisor | killer | agent noun of the ruled occisio (killing); interemptor is slayer. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| suscitator (bellorum) | stirrer up | no row. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| basilica | basilica | the building, kept apart from ecclesia church; as already done in Civ. dom. and Blasph.; no row. |
| citra honorem dei | short of God's honour | beside the citra fidem row; C note. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| abbacia | abbey | no row. |
| fastidium | weariness | God's dealing with each person directly; no row. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| subtiliare (partes, fideles) | refine | third shade of the CONTEXTUAL row: make fine by dividing; C note. |
| hospites et advene | strangers and foreigners | Eph. 2:19, Douay. |
| monita | admonitions | |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| conversacio | manner of life | "conversation". |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| ritus | rite | Any usage or observance, not only liturgical. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| collegiatus | collegiate | |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| collacio | CONTEXTUAL: conferral / collection | "Collection" in *collacio proprietatum* (the personal properties gathered, *Incarn.* 129.31; coordinator 2026-10-22). Of a gift or endowment "conferral"; paired with *ablacio* "taking-away". |
| amerciare; multacio | amerce; fine | Legal terms. |
| monstracio | muster | |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| pars quantitativa | quantitative part | |
| species specialissima | most special species | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| responsalis | the respondent | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| rectiloqui | those who speak correctly | |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| incompossibilis | incompossible | Beside *compossibilis*. |
| beatificacio | beatification | |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| exequie | exequies | |
| liga | league | |
| memoriale | memorial | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| indulgere | to indulge | The etymology (*inde* + *algere*) turns on the verb. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| palliacio; palliare | cloaking; to cloak | |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| colorabilis | colourable | Beside *color*, *colorare*. |
| potestas ordinis | power of order | |
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| auctoritas | authority | |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| archivicarius | archvicar | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| decretiste | decretists | The commentators on Gratian. |
| religiositas | religiousness | |
| primogenitura | primogeniture | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| maneries | kind | |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| irregularitas | irregularity | Canonical impediment to orders or office. |
| Cestrensis | the Chester [chronicler] | Ranulf Higden, *Polychronicon* (S note at first occurrence in a chunk). |
| infundabilis; infundabiliter | without foundation | |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| pompare; pompacio; pompa | boast; boasting; boasting | |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| memorativa potencia | memorative power | A faculty of the soul (the "power" sense of *potencia*). |
| discrasia | distemper | Physicians' term. |
| media (of an argument) | middle terms | |
| potestas vicaria | vicarial power | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". |
| preponderancia; dispensacio | preponderance; dispensation | |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". |
| preternecessarius | beyond necessity | |
| cultus Dei | worship of God | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| vita suffraganea | the suffragan life | |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| procuratorium | proctor's mandate | |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| provisio (papal) | provision | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| coloracior | more colourable | Comparative, with the *color* / *colorabilis* rows. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| insolubiliter | inextricably | Kept apart from *insolubilia* "insolubles". |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| postponere | set aside | "put after". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| recitare | recite | To report, rehearse. |
| narrare | relate | |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| ineptus | inept | Kept apart from *indispositus* "unfit". |
| sollempnior (of doctors) | more eminent | The medieval sense of *sollempnis*; not "more solemn". |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). |
| sollempnius (of teaching) | more eminently / more eminent | Extends the *sollempnior* row; not "more solemnly". |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". |
| salubriter | wholesomely | |
| scandalizare (the saints) | defame | |
| melioracio | betterment | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| septipedalis; septipedalitas | seven feet long; seven-foot length | |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| evangelisacio | preaching of the gospel | |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. |
| pompaticus | boastful | Beside the *pompare* row. |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| delecio | blotting out | Beside *delere* "blot out". |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 05-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-05-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-05-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "45.1–47.7"
divisions: "cap. 5 (heading 'CAPITULUM QUINTUM.' at 36.0); part 3 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "571 words; 570 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n52–n54 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 5, part 3: [TITLE]

## ¶1 · 45.1–45.10

> [p. 45] Ecce triplex correpcio evangelica satis plana. Unde superius in de Vita et Honestate clericorum dicit papa: Prelatus vero qui tales in suis iniquitatibus presumpserit sustinere, maxime obtentu pecunie vel alterius commodi temporalis, pari subiaceat ulcioni. Hec lex benedicta solum ab execucione deficit, quod non rectificat ecclesiam Anglicanam. Videtur ergo quod dominorum temporalium est ipsam exequi per ministros in casu quo prelati deficiant, quia aliter maneret defectus in via sine proporcionali remedio.

[ENGLISH]

## ¶2 · 45.11–45.17

> [p. 45] Et hinc dicit Augustinus epistola XXXIII, quod ad reges pertinet quis in regno suo velit esse pudicus vel impudicus. Aliter enim deficiendo a debito correpcionis fraterne communicaret peccatis talis propositi; nam prohibere potentes et debentes ac super hoc scienter pestilentes in effectum consenciunt et per consequens alienis peccatis participant.

[ENGLISH]

## ¶3 · 45.18–46.9

> [p. 45] Item, domini temporales in Anglia astringuntur solempniter iuramento (ut patet in Magna Carta) defendere nedum regni iura sed immunitates et libertates ecclesie. Cum ergo ius et profectus regni precipuo stat in virtutum observancia quoad clerum, videtur quod ius debet esse precipue executum. Et ex parte libertatis ecclesie patet idem. Nam iuxta primam partem XXXIX. capitulo edificacio, libertas et profectus ecclesie non stat in accumulacione bonorum fortune sed in viciorum destruccione et virtutum ministracione. Sed reges et domini temporales iurant ad observandum et non ad destruendum libertates ecclesie, ergo tenentur de huiusmodi prepositis providere; et sic videtur quod procurando ineptos presbiteros contraveniunt multipliciter iuramento quod periculosissime corrumpunt ecclesiasticas libertates. Sicut ergo statutum est quod religiosis perquirentibus [p. 46] terras aut tenementa sine speciali regis licencia emcione, dotacione vel appropriacione dominus immediatus debet infra annum ingredi et domini mediati gradatim infra medietatem anni, quo inferiores domini in hoc desunt et demum dominus rex in quadruvio vel citra aliis deficientibus in hac parte. Et videtur per locum a maiori de maioribus defectibus in regno gravioribus senciendis, cuiusmodi sunt omnes occupaciones temporalium per clericos inveterate malicie.

[ENGLISH]

## ¶4 · 46.10–46.21

> [p. 46] Item, non est possibile nisi fuerit pace triplici confirmatum scilicet regnicole ad dominum, ad proximum et ad se ipsum; sed domini temporales tenentur pro perfecta pace regni disponere, ergo pro hac pace triplici et precipue pro suprema; intendentes enim paci duplici sine illa attenderent ad illud propheticum Jerem. VI, 14 quod prophete et sacerdotes avari dixerunt: Pax, pax, et non erat pax. Non enim est possibile sine triplici pace primaria fore pacem, quia Ysa. XLIX, 22 dicitur non est pax impiis, dicit Dominus. Quomodo, queso, foret pax homini cui Deus orbis terrarum eciam ipsemet ex invincibili iniuria est expresse contrarius?

[ENGLISH]

## ¶5 · 46.22–47.7

> [p. 46] Et patet quod regis est facere sacramenta ministrare, legem evangelicam predicare, et sic de aliis operibus pietatis. Sic enim ille devotus rex Yoas IV Regum, XII corripuit et correxit Yoyadam summum pontificem et alios sacerdotes capiens ab eis bona quibus abusi sunt: Nolite, inquit, amplius accipere pecuniam iuxta ordinem vestrum, sed ad instauracionem templi reddite eam. Prohibitique sacerdotes sunt ultra accipere pecuniam a populo, ubi Josephus dicit per totam Judeam ceperunt sacerdotes dimidium sycli de capite preter ultro oblata a pretereuntibus et viris numeratis ad bellum ad templum reparandum, et tamen erant desides eo quod avide commiscuerunt suam pecuniam. Sed post, ut dicit scriptura, ascendebent scriba regis et pontifex, effundebantque pecuniam et numerabat. Ecce quod regis est se intromittere de temporalibus cum summo pontifice in veteri testamento; [p. 47] quanto magis ad hoc gauderent christiani pontifices qui debent a temporalibus plus esse exuti et christiani reges qui sunt amplius ad Dei ministerium obligati? Revera utraque pars gauderet, de reciproco adiutorio et profectu; nec aliter caritative se diligerent cum quibus gauderent de correpcione fraterna.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 45:
2. Cod.: superius ut clericorum.
18. Cod.: astringuntur.
24. Cod.: capituli.
31. presbyteros; in marg.: pastores.
---
1. Decr. Greg. IX, De Vita et Honestate Cleric., cap. XIII.
11. Cf. Wyclif’s De Officio regis, p. 134.
19. . . . quod Anglicana ecclesie libera sit et habeat iura sua integre et libertates suas illaesas. Great Charter of Liberties Art. 1.
24. De Civili Dominio I, p. 285.

p. 46:
29. Cod.: sunt deest.
35. Cod.: ascendebat scriba regis pontificis effundebatque. Corr. ex textu Vulg.
---
27. IV. Reg. XII, 7.
30. Josephus, Antiq. Jud., lib. IX, cap. VIII.
35. IV. Reg. XII, 10.

p. 47:
14. Cod.: aspectus.
23. Cod.: Truscanus.
---
13—17. Polychron. Ranulphi Higden, mon. Cestrensis, ed. Lumby, vol. VII, pag. 256, 290.
23. Ibid. cap. III, pag. 298.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 45: Prelatus vero qui tales in suis iniquitatibus presumpserit sustinere, maxime obtentu pecunie vel alterius commodi | temporalisy pari subiaceat ulcioni. | ad reges | pertinet quis in regno suo velit esse pu | dicus vel impudicus. | Lex benedicta dejicit ab e.xecucione. | Prelatis dejicientibus domini comgant cterum.
p. 46: Pax, pax, et non erat pax. | non est pax impiis, dicit Dominus. | amplius accipere pecuniam iuxta ordinem vestrum, sed ad instauracionem templi reddite eam. Prohibitique sacerdotes sunt ultra accipere pecuniam a populo, | per totam Judeam ceperunt sacerdotes | dimidium sycli de capite preter ultro oblata a pretereuntibus et viris numeratis ad bellum ad templum reparandum, et tamen erant desides eo quod avide commiscuerunt suam pecuniam. | ascendebent scriba regis et pontifex, effundebantque pecuniam | et numerabat.
p. 47: fecit omnia monasteria Anglie perscrutari et pecuniam, que propter eius timorem in | eis reposita lofuit, in erarium suum fecit transferri. | abbas Clastonie Tur | nomine post multa mala tn monachos irruit, duos ad | crepidinem altaris occidit, duodeviginti vulneravit, sagittas et iacula ad ymagines et feretra ecclesie direxit; monachi iam necessitate compulsi utcumque poterant se defendentes cum scampnis et candelabris quosdam de militibus vulneraverunt. | Hinc moto iudicio coram rege abbas ad monasteriimi suum Normanie, de quo eum Willelmus rex transtulerat, reversus est; monachi vero iussu regis per epi°,copatus et abbacias dispersi sunt. | Post mortem vero regis Willelmi Turstanus predictus emit monasterium Clastonie a Willelmo Ruffo quingentis libris.
```

---

## Chunk 06-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-06-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-06-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "47.8–51.16"
divisions: "cap. 6 (heading 'CAPITULUM SEXTUM.' at 47.0); part 1 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1143 words; 1142 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n54–n58 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 6, part 1: [TITLE]

## ¶1 · 47.8–48.15

> [p. 47] Ultimo restat declarandum historiace quomodo supradicta conclusio fuit effectualiter practizata; et licet huius veritatis innumerabilia sunt exempla, tamen satis est pauca de regno Anglie a tempore Willelmi Conquestoris adicere. Ad cuius declaracionem neccessarius est cronicator Cestrensis vir religiosus, litteratura precipuus et in narrando concernentibus suum ordinem non suspectus. Narrat in libro suo septimo, capitulo primo, quomodo rex Willelmus quorundam ductus consilio, inter quos Rogerus comes Herfordie (ut patet capitulo secundo) erat precipuus, fecit omnia monasteria Anglie perscrutari et pecuniam, que propter eius timorem in eis reposita fuit, in erarium suum fecit transferri. Nec mirum, cum sacerdotes possunt esse causa conquestus Caldeorum precipua. Unde eodem libro capitulo secundo narrat idem cronicans quomodo abbas Clastonie Turstanus nomine post multa mala in monachos irruit, duos ad crepidinem altaris occidit, duodeviginti vulneravit, sagittas et iacula ad ymagines et feretra ecclesie direxit; monachi iam necessitate compulsi utcumque poterant se defendentes cum scampnis et candelabris quosdam de militibus vulneraverunt. Quis igitur prudens rex talem insanum regni perturbatorem non modestius amoveret? Unde eodem capitulo secundo subditur: Hinc moto iudicio coram rege abbas ad monasterium suum Normanie, de quo eum Willelmus rex transtulerat, reversus est; monachi vero iussu regis per episcopatus et abbacias dispersi sunt. Post mortem vero regis Willelmi Turstanus predictus emit monasterium Clastonie a Willelmo Ruffo quingentis libris. [p. 48] Unde superius libro, capitulo XCIXV narrat idem monachus quomodo rex Ine consilio Aldomi monasterium Clastonie condidit quod per Danos est destructum. Item, sub patre Dunstano opere regum Edmundi et Edigan iterum reparatum est. Ceterum ex tunc, dicit cronicans hic, nescio quo infortunio ista abbacia semper pessimis infesta est laboribus. Quin eciam abbates loci, rerum gloria elati, tirannos se exhibent, foris tumidi sed invalidi, intus crudeles et incomodi. Nec mirum de hoc, cum temporalium superhabundancia sit causa insolencie secularis. Unde idem Cestrensis capitulo ultimo quinti libri sic infert: Omnia nostro sub tempore ita in Anglia mutavit ambicio, quod res quas antiqui liberaliter contulere monasteriis magis dispergantur pessimis ingluvie quam indigencium et hospitum famuletur vite.

[ENGLISH]

## ¶2 · 48.16–48.31

> [p. 48] Unde libro quinto capitulo CVI narrat quod monachi monasterii beati Martini Turonensis ad lasciviam a deo defluxerant, ut vestibus sericis induerentur. Unde uno monacho aspiciente duo angeli dormitorium ingressi omnes monachos extinxerunt, preter illum solum qui eos videbat. Et libro VII, capitulo VI narrat quomodo tempore Lanfranci qui elegit sibi locum in Normania paupertate loci et religione, captus eo quod Herwinum abbatem loci ad coquendum panes cuncta conspicatus est. Hic postquam cathedratus est in archiepiscopum, monachos Cantuarie castigavit. Monachi, inquit, Cantuarie sicut et omnes fere tunc temporis in Anglia secularibus haut absimiles nisi quod pudiciciam non facile perderent, venari, aucupare, tesseras quatere, potibus indulgere consueverant, ut magis illos consules quam monachos pre famulorum frequencia putares.

[ENGLISH]

## ¶3 · 48.32–49.26

> [p. 48] Unde cap. VII narrat quomodo Willelmus Ursus, qui Anshelmum fecerat archiepiscopum propter insolenciam clericorum archiepiscopatum Cantuarie, episcopatus Sarum et Wintonie, tres abbatias in manu sua [p. 49] tenuit et ad firmam dimisit. Nec oportet multiplicare exempla quibus reges Anglie pro avariciantibus, pro contemptibus et forisfacturis iustis ceperunt ab ecclesia tam bona mobilia, cum ex legibus humanis superius allegatis illud sit licitum peccato supposito, et posicionem peccati experiencia memorialis satis docet. Et nemo dubitat quin consequatur rex iuste temporalia ab ecclesiastico abutente auferendo. Et patet quod dicta conclusio de possibili non est novitas inaudita. Nec dicat aliquis quod dicti reges ceperunt tirannice dicta bona, cum idem Cestrensis VI capitulo de Willelmo conquestore sic infert: Erat, inquit, rex timoris immodici, secularia et ecclesiastica ad libitum disponens, nullum pro apostolico in terra sua admittens nisi suo animo blandiretur. Et subditur causa illud necessitans ad retencionem hostium multis egens plurima fisco sociavit; excusabat quodammodo factum regis pecunias glomerantis ipsa necessitas, qua opportuit eum multis pecuniis pacem procurare provincie quam armis subegerat. Facta, inquit, igitur regis Willelmi predicanda sunt respectu modernorum regum magnanimitatis exempla que quondam dicebantur presumpcionis facinora. Est ergo evidencia probabilis quod talis aut tantus rex habens cum aliis multos instinctus abditos, intulit tamquam Dei baculus in suis adversariis iustam penam. Et idem credendum est pie ab aliis regibus qui secundum leges Anglie tam probabiles tociens temporalia abstulerunt.

[ENGLISH]

## ¶4 · 49.28–50.19

> [p. 49] Si enim nostri clerici dampnarent assertive hos reges, non obligarent se perpetuo pro illis ad orandum gracia redditus perquirendi, cum pro prescito quem viator scit esse dampnatum et pro predestinato quem scit esse salvatum,... oratores, licet cognoscant quod ab ecclesiasticis temporalia sua sine restitucione abstulerunt, cum tamen affuit utrumque restituendi circumstancia oportuna, videtur eos consentire implicite quod predicti domini sunt salvati. Temerarium autem videtur in causa ambigua et specialiter, ubi est tanta salvacionis evidencia, similiter [p. 50] dampnacionem eorum diffinire. Quis enim dubitat quin clericus quantumcunque possessionatus, habituatus malicia mereretur nedum ablacionem temporalium que est pena mitissima, sicut eorum adiacencia bonum est minimum, sed et ablacionem naturalium ac quantumlibet graviorem? Deus enim infinitum punit gravius, eo ipso quo quis peccat mortaliter. Ablacio quidem gracie est infinitum gravior, cum eius inexistencia sit temporalium adiacencia infinitum melior. Quis iterum dubitat quin domini temporales habentes instinctus tam abditos possunt licite iniuriam domini vindicare, pretendendo principaliter honorem Dei, utilitatem populi et fraternam correpcionem, et puniti amovendo superbiam de potencia deprimendi, invidiam, propriam iniuriam vindicandi et avariciam temporalium subditi cupidi, que si assint est indubie spoliacio iusta ac legittima? Et sicut defectus circumstancia rectificantis contingit in punicione domini secularis, sic indubie contingit hodie in punicione prepositi ecclesiastici propter pecuniam.

[ENGLISH]

## ¶5 · 50.20–51.16

> [p. 50] Unde videtur, scripturam spoliacionem Nabuchodonosor approbare. Nam certum est ex processu Jeremie et IV Regum quod sacerdotes et reges meruerunt a temporalibus et vasis templo sacratis spoliari ac naturalibus. Aliter enim non precepisset Dominus regi Jude et suo populo quod se traderent manibus Caldeorum, ut patet Jeremie XXXVIII, 3. Et certum videtur ex scriptura quod Deus auctorisavit Nabuchodonosor ad hoc opus. Nam Jeremie XXVII, 6 scribitur: Ego dedi omnes istas terras in manu Nabuchodonosor regis Babilonis servi mei et bestias agri dedi ei. Et sequitur: Sed ad Sedechiam regem Juda loquutus sum secundum omnia verba hec dicens: Subicite colla vestra sub iugo regis Babilonis et servite ei. Et XLIII capitulo sic habetur: Ecce ego mittam et assumam Nabuchodonosor regem Babilonis servum meum et ponam thronos meos super lapides istos. Et eadem sentencia patet Ezech. XXVI. Et confirmari potest ex approbacione ecclesie qua testatur Nabuchodonosor electum esse ad numerum salvandorum et per consequens Deus eternaliter elegit [p. 51] eum, ut continue esset in gracia predestinacionis et perficeret instrumentaliter illud opus. Nam in decretis XXIII, q. IV sub auctoritate Augustinus recitat Gracianus quod licet Nabuchodonosor et Pharao in hoc conveniant quod ambo erant homines, ambo reges, ambo captivum populum Dei possidebant, ambo flagellis clementer ammoniti, quia tamen primus manum Domini senciens et recordacionem proprie iniquitatis ingemuit, alter contra misericordiam Dei libero pugnavit arbitrio, ideo fines dispares sunt secuti. Licet autem Nabuchodonosor prius ex eius superba blasfemia peccavit, ut patet Daniel III, tamen ex punicione Judeorum non convincitur quod peccavit. Et licet dicitur quod spoliando Judeos peccaverit, tam ipse quam populus suus, sicut contingit facillime in conquestu, tamen non convincitur ex scriptura sed eius oppositum quin spoliacio ecclesie Judaice quoad mobilia fuit iusta.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference Ecclcsiastical (51.17).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 47:
14. Cod.: aspectus.
23. Cod.: Truscanus.
---
13—17. Polychron. Ranulphi Higden, mon. Cestrensis, ed. Lumby, vol. VII, pag. 256, 290.
23. Ibid. cap. III, pag. 298.

p. 48:
3. Cod.: est deest.
4. Cod.: Dinistimo.
7. Cod : Quando eciam.
8. Cod.: timidi.
19. Cod.: duo illorum. Correxi e textu Polychronici, p. 242.
32. Ursus; recte Rufus.
---
1. Cap. XXII, tom. VI, pag. 206: Rex Jne, sicut Aldelmus aliquando ei consulerat, construxit monasterium apud Glastoniam, quod splendide duravit usque ad tempora Dacorum. Sed postmodum ope Dunstani . . . .
16. Cap. XXXVIII, pag. 292.
21. Tom. VII, pag. 330, Vide notam 5.
26. Ibid. pag. 338.
31. Vide p. 358, 360.

p. 49:
6. Cod.: experienciam.
12. Cod.: modici.
19. Cod.: annis.
31, 32. Hic aliquot verba exciderunt.
---
1. Firma see above, p. 41, n. 15.
3. Forisfactura = forfeiture.
12. Higden, l. c. pag. 334.
16. Ib. pag. 336.

p. 50:
2. In marg.: quantumcunque.
3. Cod.: et nedum ablacio.
5. Recte: ac penam.
11. In marg.: possunt.
29. Cod.: dedi deest.
34. Vulg.: thronos eius.
---
30. Jer. XXVII, 12.
33. Jer. XLIII, 10.
36. De Ecclesia, pag. 534 et saepe alibi.

p. 51:
4. Cod.: Augustinus.
18. Cod.: adomobilium.
20 Cod.: miliciam et.
23. Cod.: aliquas in marg.
29. Cod.: Dumensi.
33. Cod.: Vonitoniam.
---
3. Decreti secunda pars, causa XXIII, q. IV, cap. XXII, loosely quoted.
28. Haudan, i. e. Howden.
34. Cf. Polychron. VI, pag. 464; ib. Novum Monasterium, i. e. New-minster.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 47: fecit omnia monasteria Anglie perscrutari et pecuniam, que propter eius timorem in | eis reposita lofuit, in erarium suum fecit transferri. | abbas Clastonie Tur | nomine post multa mala tn monachos irruit, duos ad | crepidinem altaris occidit, duodeviginti vulneravit, sagittas et iacula ad ymagines et feretra ecclesie direxit; monachi iam necessitate compulsi utcumque poterant se defendentes cum scampnis et candelabris quosdam de militibus vulneraverunt. | Hinc moto iudicio coram rege abbas ad monasteriimi suum Normanie, de quo eum Willelmus rex transtulerat, reversus est; monachi vero iussu regis per epi°,copatus et abbacias dispersi sunt. | Post mortem vero regis Willelmi Turstanus predictus emit monasterium Clastonie a Willelmo Ruffo quingentis libris.
p. 48: rex Ine consilio Aldomi monasterium Clastonie condidit quod per Danos est destructum. Item, sub patre Dunstano opere regum Edmundi et Edigan iterum reparatum est. Ceterum ex tunc, | nescio quo infortunio ista abbacia semper pessimis infesta est laboribus. Qiiin eciam abbates loci y rerum gloria elati, tirannos se exhibent, foris tumidi sed | invalidi, intus crudeles et incomodi. | Omnia nostro sub tempore ita in Anglia | mutavit ambicio, quod res quas antiqui liberaliter contulere monasteriis magis ~dispergantur pessimis ingluvie quam indigencium et hospitum famuletur vite. | monasterii beati Martini Turonensis ad lasciviam a deo defluxerant, ut vestibus sericis induerentur. Unde uno monacho aspiciente duo angeli dormitorium ingressi omnes monachos extinxerunt, preter illum solum qui eos videbat. | qui elegit sibi locum in Normania paupertate loci et religione, captus eo quod Herwinum abbatem loci ad coquenditm panes cuncta conspicatus est. | Cantuarie sicut et omnes fere | tunc temporis in Anglia secularibus haut absimiles nisi | quod pudiciciam non facile perderent, venari, aucupare, | tesseras quatere, potibus indulgere consueverant, ut magis illos consules quam monachos pre famulorum frequencia
p. 49: rex timoris immodici, secularia et ecclesiastica ad libitum disponens, nullum pro apostolico in terra sua admittens nisi suo animo blandiretur. | excusabat quodammodo factum regis pecunias glomerantis ipsa necessitas, qua opportuit eum multis pecuniis pacem procurare provincie quam armis subegerat. Facta, | igitur regis | Willelmipredicanda sunt respectu modernorum regum magnanimitatis exempla que quondam dicebantur presumpcionis facinora.
p. 50: Ego dedi omnes istas terras in manu Nabuchodonosor regis Babilonis servi mei et bestias agri dedi ei. | Sed ad Sedechiam regem Juda loquutus sum | secundum omnia verba hec dicens: Subicite colla vestra sub iugo regis Babilonis et servite ei. | Ecce ego mittam et assumam Nabuchodonosor regem Babilonis servum meum et ponam thronos meos super lapides istos.
p. 51: licet Nabuchodonosor et Pharao in hoc conveniant | quod ambo erant homines, ambo reges, ambo captivum populum Dei possidebanty ambo Jlagellis clementer ammoniti, quia tamen primus manum Domini senciens et recordacionemproprie iniquitatis ingemuit, alter contra misericordiam Dei libero pugnavit arbitrio, ideo fines dispares sunt secuti. | ^wlmlm^the* | rex in Novo Monasterio, quod nunc Hyda dicitur, monachos loco clericorum 3b prius instituit. | laborem chori fugientes et bona ecclesie pro libito suo alibi consumentes vicarios parum ad victum habentes loco sui
```

---

## Chunk 06-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-06-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-06-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "51.17–55.12"
divisions: "cap. 6 (heading 'CAPITULUM SEXTUM.' at 47.0); part 2 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1102 words; 1095 confirmed by Fordham or the vote; 6 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n58–n62 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 6, part 2: [TITLE]

## ¶1 · 51.17–52.10

> [p. 51] Ulterius quoad mobilium bonorum translacionem ecclesie Anglicane dicit alius testis sufficiens quod rex Willelmus videns Angliam ex appropriacione temporalium in manum mortuam depauperatam, et miliciam exhinc (ut secum contingit) posse alias in manum conquestorum incidere, aliquas abbacias destruxit, ab aliis tenementa subtraxit dotando milites et alias innovavit. Unde de magna abbacia Heliensi dotavit episcopum Eliensem, de abbacia sancti Albani, cuius redditus extendebantur fere usque ad Londonias, magnam partem subtraxit, de redditibus abbacie de Burgo sancti Petri subtraxit redditus comitatus de Haudan iuxta Eboracum; quem dedit episcopo Dunelmensi. Et sic de multis translacionibus, subtraccionibus particularibus pro tunc factis; sed et ritus religiosorum in eodem loco legimus per reges Anglie mutatos fuisse. Nam apud Wintoniam tempore Edgari narrat Cestrensis libro VI, capitulo XIV, quod dictus rex in Novo Monasterio, quod nunc Hyda dicitur, monachos loco clericorum prius instituit. Et causam subdit: Clerici, inquit, laborem chori fugientes et bona ecclesie pro libito suo alibi consumentes vicarios parum ad victum habentes loco sui [p. 52] constituerant, sed cum ipsi ad monita regis Edgari episcopi Ethelwoldi ac archiepiscopi Dunstani minime corrigerentur, rex ipse prebendas clericorum vicariis prefatis contulit. Sed in primatum promoti facti sunt peiores prioribus. Unde rex turbatus annuente papa Johanne XIII monachos ibi constituit. Et sic translata est Wigorniensis ecclesia a clericis secularibus propter eorum insolenciam in monachos; et sic de multis collegiis regularium in Anglia, ut recitat idem Cestrensis, sicut et nostris temporibus erat visum.

[ENGLISH]

## ¶2 · 52.11–53.19

> [p. 52] Cum ergo habitus non facit monachum, sed et ipsi possent esse alias tantis insolenciis dediti, sicut alii seculares, videtur quod ex causa preponderante possunt et regulares plus delinquentes alias meritorie spoliari, cum gravior culpa vindictam exigit graviorem. Ille igitur qui legittime in bonis nature potest penam inferre, ut patet de lege Anglie quoad clericos incarceratos legitime et dampnatos, potest punire in bonis minimis, supposito delicto amplius exigente. Unde Cestrensis capitulo XXXI libri VIIⁱ narrat, quomodo tempore regis Henrici barones Anglie circa festum Johannis Baptiste episcopum Herfordensem, priorem Wenleti et alios prelatos alienigenas tamquam regis proditores incarceraverunt, ceteros vero regi propinquiores ab Anglia expulerunt et bona eorum sumpserunt. Inter quos Symon de Monte Forti erat precipuus, de quo in eadem causa occiso iuxta Eveschium fama celebris, quod multis post obitum radiavit miraculis. Nec mirum de punicione vel premiacione huiusmodi variata secundum materiam, cum lex Dei exigat sacerdotes suos a layca parte diligi et presbiteros inveterate malicie naturaliter abhorreri. Unde V. libro Cestrensis capitulo LXXXIV (et capitur ex libro Bede in De Gestis Anglorum) sic scribitur: Erat tunc temporis doctoribus magna cura Deo servire non seculo, cordi non ventri. Quapropter religionis habitus in magna erat veneracione, ita ut clericus et monachus [p. 53] libenter susciperentur, et ab itinerantibus benediccio eorum posceretur nec alia adeundi eis vicos causa fuit quam predicandi, baptizandi et animas curandi gracia nec alias possessiones ad construendum monasteria nisi a potestatibus oblatas quasi coacti susciperent. Unde libro VI capitulo XXXIII narrat idem Cestrensis de sancto Wolstano quod dum semel monachi sui migrarent ad maiorem ecclesiam quam ipse contruxerat, videret antiquam ecclesiam destrui quam sanctus Ozwaldus fundaverat lacrimas fudit. Super quo modeste redargutus quod pocius gauderet quod se superstite tantus honor sue ecclesie accessisset, quod eciam multiplicatis monachis edificia augerentur, respondit: Ego longe aliter intelligo. Quid nos miseri sanctorum opera destruimus, ut nobis laudem comparemus? Non noverat ista etas pompatica construere sed sub qualicunque tecto se ipsos Deo ymolare subiectosque exemplum attrahere, nos econtra nitimur ut animas negligentes cumulemus lapides; quare ergo non pateremur a secularibus voragine viciorum exigente?

[ENGLISH]

## ¶3 · 53.21–54.10

> [p. 53] Nec licet non blasfemum negare quin quicunque ordo angelicus vel humanus potest citra confirmacionis morulam in quantumcunque gravida peccata incidere etc. Unde beatus Bernhardus in libro suo, quem intitulat Apologeticum, sic loquitur: Non adversus ordinem sed propter ordinem disputans, non ordinem in hominibus sed hominum vicia reprehendo. Unde diligentes ordinem scio procul dubio que referam gratanter accepturos. Quod si quibusdam displiceat, manifestant ut sic quod non ordinem sed corrupcionem ordinis, quia vicia, complectuntur quibus illud Gregorianum responsio est: Melius est, ut scandalum oriatur quam ut veritas relinquatur. Absit, inquit, ut credam sanctos patres tantas quantas video in plerisque monasteriis vanitates ac superfluitates precepisse vel subditis concessisse. Miror etenim unde inter monachos tanta intemperancia in commessacionibus et potacionibus, in vestimentis et lectisterniis, in equitaturis et construendis edificiis inolescere potuit, quatenus ubi hec fiunt studiosius, voluptuosius atque effusius, ibi ordo teneri melius dicatur, ibi [p. 54] melior putetur religio. Ecce enim parcitas putatur avaricia, sobrietas austeritas creditur, silencium tristicia reputatur. Econtra remissio discrecio dicitur, effusio liberalitas, loquacitas affabilitas, cachinacio iocunditas, mollicies vestimentorum et equorum fastus honestus, lectorum superfluus cultus mundicia. Nobis convenientibus in unum non est qui panem doctrine requirat vel tribuat, cum nichil de scripturis vel salute agitur animarum sed nuge, risus et verba superflua proferuntur. Inter prandentes quantum fames dapibus, tantum aures pascuntur rumoribus.

[ENGLISH]

## ¶4 · 54.11–55.12

> [p. 54] Interim autem fercula ferculis apponuntur et pro solis carnibus a quibus abstinetur grandium piscium corpora duplicantur. Cumque prioribus fueris saciatus, si fercula secunda attigeris, ex curiositate ac arte cocorum disponitur, quatenus quatuor vel quinque ferculis devoratis nec prima impediant posteriora, nec sacietas minuat appetitum. Palatum quippe dum novellis seducitur condimentis disuescens cognitis, veluti ieiunium avide renovatur; venter quidem nescius oneratur, sed varietas tollit fastidium. Quia enim puras (ut natura creat) epulas fastidimus, dum aliis multifarie permiscentur spretis naturalibus que Deus indidit, quibusdam adulterinis gula provocatur saporibus, transitur nimirum meta neccessitatis sed necdum delectacio superatur. Quis enim dicere sufficit, quot modis ut talia taceam, sola ova venantur et versantur, quanto studio evertuntur, subvertuntur, liquantur, diminuuntur, durantur et nunc quedam frixa nunc quedam assa nunc farsa, nunc mixtim, nunc sigillatim apponuntur? Et hec omnia ut fastidio consulatur. Unde licet stomachus crebris ructibus refectum se indicet, tamen nec aspectus coloribus nec gustus saporibus saciatur. Et sic infelix stomachus coactus omnia ista suscipere, oppressus magis obruitur quam reficitur; de aque potu ut olim monachi reticetur, dum vinum aquatum respuitur, cum enim monachi sumus, et sic stomachos infirmos habemus, cum consilium Apostoli de utendo modico vino semper stomachum, ut consulit I. Thymo. V postponimus; vino quidem abutimur. A quo stomachum modico pretermisso pudet dicere, sed magis pudeat actitari, si pudeat audiri, non pudeat emendari. Videbis in prandio ter vel quater semiplenum calicem [p. 55] reportari, quatenus diversis vinis magis odoratis quam potatis nec tam haustis quam attactis sagaci probacione ac celeri cognicione vinum forcius tandem, pluribus eligatur. Unde in magnis monasteriis vina delibuta melle, pigmentorum respersa pulveribus solent in festis sollempnibus inhauriri. Quod ego ad nichil aliud valere video nisi ut vel amplius vel delectabilius ebibatur. Nam venis vino repletis, spiritus in capite palpitantes dormire necessitantur, et sic surgendo ad vigilias cum stomacho indigesto non cantum sed planctum pocius extorquebunt. Cum autem ad lectum revenerint, non plangunt incommodum crapule qua peccaverint, sed quod non que untut prius aspere manducare.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 52: *a* (print = bt) [BT-ONLY]
- **Omitted per §3.5 / kept in the English** (margin matter): reference Ecclcsiastical (51.17).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 51:
4. Cod.: Augustinus.
18. Cod.: adomobilium.
20 Cod.: miliciam et.
23. Cod.: aliquas in marg.
29. Cod.: Dumensi.
33. Cod.: Vonitoniam.
---
3. Decreti secunda pars, causa XXIII, q. IV, cap. XXII, loosely quoted.
28. Haudan, i. e. Howden.
34. Cf. Polychron. VI, pag. 464; ib. Novum Monasterium, i. e. New-minster.

p. 52:
1, 2. Cod.: episcopi Adewod.
15. Cod.: est cum Error scribentis ẽ pro c (cum).
27. occiso; in textu occasio corr. in marg.
---
9. nostris temporibus. Cf. De Ecclesia, pag. 332.
27. Cf. Dictum de Kenilworth 8: „ne Simon comes Leycestriae a quocunque pro sancto vel iusto reputetur, cum in excommunicacione sit defunctus, sicut sancta tenet ecclesia; et mirabilia de eo vana et fatua proferuntur.”

p. 53:
2. In marg.: vicos.
7. Cod.: Wolfframo.
18. Cod.: curemus.
29. Cod.: displiceam.
38. Cod.: insolescere.
---
6. Lib. VII, cap. 8, vol. VII, p. 374.
25. St. Bernardi Apologia ad Guilielmum abbatem Opp. (Ed. Basil.) 1129.

p. 54:
3. Cod.: libertas.
11. Cod.: Iterum.
22. Cod.: condidit.
34. Cod.: recitetur.
37. Cod.: I . . . V deest.
39. Cod.: actitare . . . audire.
---

p. 55:
2. Cod.: accitatis.
8. Cod.: necessitant.
10. Cod.: extorquebant.
12. Cod.: querunt.
16—21. Hic locus corruptus est. In textu S. Bernardi ita leges: Non quidem corporis infirmantis ruinas reficere pro incommodo sed carnis luxuriantis curam perficere in desiderio.
27. Cod.: autem.
35. Cod.: eis deest.
---
34. I. Thess. V, 3.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 51: licet Nabuchodonosor et Pharao in hoc conveniant | quod ambo erant homines, ambo reges, ambo captivum populum Dei possidebanty ambo Jlagellis clementer ammoniti, quia tamen primus manum Domini senciens et recordacionemproprie iniquitatis ingemuit, alter contra misericordiam Dei libero pugnavit arbitrio, ideo fines dispares sunt secuti. | ^wlmlm^the* | rex in Novo Monasterio, quod nunc Hyda dicitur, monachos loco clericorum 3b prius instituit. | laborem chori fugientes et bona ecclesie pro libito suo alibi consumentes vicarios parum ad victum habentes loco sui
p. 52: constituerant, sed cum ipsi ad tnonita regis Edgari episcopi Ethehvoldi ac archiepiscopi Dunstani minime corrigerentur, rex ipse prebendas clericorum vicariis prefatis contulit. Sed in primatum promoti facti sunt peiores prioribus. | ^ nc ^ e rex turbatus annuente papa Johanne XIII monachos | ibi constituit. | Erat tunc | r\ temporis doctonbus magna cura Deo servire non seculo, cordi non ventri.
p. 53: maiorem ecclesiam quam ipse contruxerat, videret antiquam ecclesiam destrui quam sanctus Opvaldus fundaverat | lacrimas fudit. Super quo modeste redargutus quod pocius gauderet quod se superstite tantus honor sue ecclesie accessisset, quod eciam multiplicatis monachis edificia augerentur, respondit: Ego longe aliter intelligo. Qiiid nos miseri sanctorum opera destruimus, ut nobis laudem | comparemus? Non noverat ista etas pompatica construere sed sub qualicunque tecto se ipsos Deo ymolare subiectosque exemplum attrahere, nos econtra nititnur ut animas negligentes cumulemus lapides; | Non adversus ordinem sed propter ordinem disputans, non ordinem in hominibus sed hominum vicia reprehendo. Unde diligentes ordinem scio procul dubio que referam gratanter accepturos. Qiiod si quibusdam displiceat, manifestant ut sic quod non ordinem | sed corrupcionem ordinis, quia vicia, complectuntur quibus illud Gregorianum responsio est: Melius est, ut scandalum oriatur quam ut veritas relinquatur. Absit, inquit, ut credam sanctos patres tantas quantas video in plerisque monasteriis vanitates ac superfluitates precepisse vel subditis | concessisse. Miror etenim unde inter monachos tanta intemperancia in commessacionibus et potacionibus, in vestimentis et lectisterniis, in equitaturis et construendis edificiis inolescere potuit, quatenus ubi hec fiunt studiosius, voluptuosius atque effusius, ibi ordo teneri melius dicatur, ibi
p. 54: meliorputetur religio. Ecce enim parcitas putatur avaricia, sobrietas austeritas creditur, silencium tristicia reputatur. Kcontra remissio discrecio dicitur, effusio liberalitas, loquacitas affabilitas, cachinacio iocunditas, mollicies vestimentorum et equorum fastus honestus, lectorum super- | fluus cultus mundicia. Nobis convenientibus in unum non est qui panem | doctrine requirat vel tribuat, cum nichil l \ de scripturis vel salute agitur animarum sed nuge, risus et verba superflua proferuntur. Inter prandentes quantum fames dapibus, tantum aures pascuntur rumoribus. | Interim autem fercula ferculis apponuntur et pro solis | carnibus a quibus abstinetur grandium piscium corpora duplicantur. Cumque prioribus fueris saciatus, si fercula secunda attigeris, ex curiositate ac arte cocorum disponitur, quatenus quatuor vel quinque ferculis devoratis nec prima | impediant posteriora, nec sacietas minuat appetitum. Palatum quippe dum novellis seducitur condimentis disuescens cognitis, veluti ieiunium avide renovatur; venter quidem nescius oneratur, sed varietas tollit fastidium. Quia enim puras (ut natura creat) epulas fastidimus, | dum aliis multifarie permiscentur sprelis naturalibus que Deus indidit, quibusdam adulterinis gula provocatur saporibus, transitur nimirum meta neccessitatis sed necdum delectacio superatur. Quis enim dicere sufficit y quot modis ut talia taceam, sola ova venantur et versantur, quanto | studio evertuntur, subvertuntiir y liquantur, diminuuntur, durantur et nunc quedam frixa nunc quedam assa nunc farsa, nunc mixtim, nunc sigillatim apponuntur? Et hec omnia ut fastidio consulatur. Unde licet stomachus cre- | bris ructibus refectum se indicet, tamen nec aspectus | coloribus nec gustus saporibus saciatur. Et sic infelix stomachus coactus omnia ista suscipere, oppressus magis obruitur quam reficitur; de aque potu ut olim monachi reticetur, dum vinum aquatum respuitur, cum enim monachi sumus, et sic stomachos infirmos habemus, cum consilium 35 Apostoli de utendo modico vino semper stomachum, ut consulit I. Thymo. Vpostponimus; vino quidem abutimur. A quo stomachum modico pretermisso pudet dicere, sed magis pudeat actitari, si pudeat audiri, non pudeat emendari. Videbis in prandio ter vel quater semiplenum calicem
p. 55: reportarij quatenus diversis vinis magis odoratis quam potatis nec tam haustis quam attactis sagaci probacione ac celeri cognicione vinum forcius tandem, pluribus eligatur. Unde in magnis monasteriis vina delibuta melle, pigmen- | torum respersa pulveribus solent in festis sollempnibus inhauriri. Qiiod ego ad nichil aliud valere video nisi ut vel amplius vel delectabilius ebibatur. Nam venis vino repletis, spiritus in capite palpitantes dormire necessitantur, et sic surgendo ad vigilias cum stomacho indigesto non cantum | sed planctum pocius extorquebunt. Cum autem ad lectum revenerint, non plangunt incommodum crapule qua peccaij2* verint, sed quod non | que untut prius aspere manducare. | et non reticendum arbitror quod | monachi iuvenes, sani atque incolumes conventum deserant in domo infirmorum tam validi esu carnium sese pascunt, quod vix egrotis et omnino debilibus ex regule auctoritate pro virium reparacione conceditur. Hii quidem non intendunt corporis infirmantis custodiendam ad Deum | fortitudinem suam ruinas reficere sed carnis luxuriantis curam perficere. Rogo que est hec securitas inter frendencium undique hostium fulgurantes hastas et circumvolancia spicula tamquam finito iam bello et triumphato adversario arma proicere ac prandiis longioribus accubare 2d aut nudum in molli lectulo volutari? Qiiid ergo ignavie est 0 boni milites? Sociis in sanguine et cede versantibus: vos autem cibos diligitis delicatos aut sompnos capitis matutinos. Aliis inquam nocte et die cura pervigili tempus redimentibus, vos autem e converso dormitando longas | noctes consumitis et dies fabulando ducitis ociosos. Cur non verecundamini exprobracionem Apostoli Hebr. XII, 4 : Nondum, inquit, restitistis usque ad sanguinem. Cur non expergiscimini ad eiusdem terribilis comminacionis tonitruum, cum dixerint, inquit, pax et securitas, tunc repentinus | eis superveniet interitus. | Delicata nimis medicina est prius ligari quam vulnerari, membra necdum percussa plangere, manum ad minas ymaginarias admovere, fovere ungento
```

---

## Chunk 06-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-06-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-06-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "55.14–58.7"
divisions: "cap. 6 (heading 'CAPITULUM SEXTUM.' at 47.0); part 3 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "807 words; 806 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n62–n65 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 6, part 3: [TITLE]

## ¶1 · 55.14–56.32

> [p. 55] Ridiculum, inquit, et non reticendum arbitror quod monachi iuvenes, sani atque incolumes conventum deserant in domo infirmorum tam validi esu carnium sese pascunt, quod vix egrotis et omnino debilibus ex regule auctoritate pro virium reparacione conceditur. Hii quidem non intendunt corporis infirmantis custodiendam ad Deum fortitudinem suam ruinas reficere sed carnis luxuriantis curam perficere. Rogo que est hec securitas inter frendencium undique hostium fulgurantes hastas et circumvolancia spicula tamquam finito iam bello et triumphato adversario arma proicere ac prandiis longioribus accubare aut nudum in molli lectulo volutari? Quid ergo ignavie est o boni milites? Sociis in sanguine et cede versantibus: vos autem cibos diligitis delicatos aut sompnos capitis matutinos. Aliis inquam nocte et die cura pervigili tempus redimentibus, vos autem e converso dormitando longas noctes consumitis et dies fabulando ducitis ociosos. Cur non verecundamini exprobracionem Apostoli Hebr. XII, 4: Nondum, inquit, restitistis usque ad sanguinem. Cur non expergiscimini ad eiusdem terribilis comminacionis tonitruum, cum dixerint, inquit, pax et securitas, tunc repentinus eis superveniet interitus. Delicata nimis medicina est prius ligari quam vulnerari, membra necdum percussa plangere, manum ad minas ymaginarias admovere, fovere ungento [p. 56] membrum validum, adhibere emplastrum, ubi nec dolor adiacet vel cesura. Ad discernendum utique inter sanos et egrotos monachos baculos inficte gestare in manibus iubentur, egrotant palam quos nec pallor in vultu nec macies in corpore nec baculus sustentans in valitudine gestatur in manibus. Non dixerim monachos recreacionem firmarii adoptandos. Modo itaque isti opposito Macharius vixit, Basilius docuit, Anthonius instituit; sic sancti patres in Egypto fuerant conversati. Hii, inquit, sancti ab Apostolo didicerunt habentes victum et vestitum, his contenti simus. Queritur quid ad utendum non quod sacietas nec vestitum appetimus, sed ad ornatum. Queritur ad utendum non quod utilius sed quod subtilius invenitur, non quod frigus repellat sed quod superbire conpellat et non iuxta regulam quod vilius comparari potest sed quod venustius ymo vanius sustentari. Heu me miserum qualemcunque monachum. Cur adhuc vivo? videre ad hec nostrum ordinem advenisse, ordinem qui primus fuit in ecclesia, ymmo a quo incepit ecclesia, quo nullus angelicis ordinibus similior, nullus ecclesie, triumphanti scilicet, vicinior, sive ob decorem castitatis sive caritatis ardorem, cuius apostoli institutores, cuius hii, quos Paulus tam sepe sanctos meminit, extiterant inceptores. Cum inter illos quispiam quod suum esset retinuit, dividebatur enim (ut scriptum est) singulis prout cuique opus erat non quod quilibet pueriliter gestire poterat. Sane ubi tantum quod opus erat accipiebatur, ibi procul dubio nichil ociosum admittebatur. Quanto magis nichil curiosum, superfluum vel superbum? Quod, inquit, opus erat. Hoc est quantum ad indumenta quod nuditatem tegeret et frigus repelleret. Putasne ibi gabadunum cuiquam querebatur ad induendam aut mula ducentorum solidorum parabatur cuiquam ad equitandum? Hec Bernhardus.

[ENGLISH]

## ¶2 · 56.34–58.7

> [p. 56] Ex istis videtur michi istum sanctum intendere, quod monachi sicut apostoli nichil habuerunt civiliter, ut plane elici potest ex regula beati Benedicti et professione unanimi monachorum. Aliter enim non fuisset hec regula ab apostolis inchoata non habendo quicquam in proprio nec veram profitens paupertatem. Ex istis secundo colligitur (cum dictis superius) quod pertinens elimosina esset [p. 57] dominis temporalibus in desidia prelatorum reducere religiosos, degenerantes si fuerint, cum moderamine correpcionis fraterne ad ordinem primum morum; nam ex consumpcione bonorum communium superbia, avaricia et peccatis carnalibus, ac ex inbrigacione monstruosa reipublice per monachos denegantes ac subtraccione iniustissima spiritualis suffragii, videtur dominos habere precipuum interesse. Nec displicere debet piis religiosis ista sentencia, cum scriptura sacra, sancti et approbati doctores ecclesie de omni genere hominum tam bonos quam malos describunt quoad mores et circumstancias adiacentes, ut posteri bonis diligencius innitantur et mali caucius caveantur. Igitur rogo supplicius omnes audientes sentenciam istam eandem intencionem de me concipere; possum enim et debeo illud intendere, nec adhuc ex sentencia, in quam prorupi inprovide, sum infamis. Si ergo Constantinus contegeret pallio fornicarium sacerdotem, quanto magis religiosus supportaret sacerdotem vinum correpcionis secundum Christi regulas et primum sentencias infundentem. Cum enim generalia ac condicionalia verba proferam, si vivunt regulariter, non ad istos sed irregulariter debent appetere salubriter regulari. Cognoscere quidem ex dictis possumus quod ex quantumcunque patribus quisquam religiosus processerit, si degeneret ab ipsis in moribus, non ipsum ut sic exaltat eorum sanctitas sed confundit. Unde Matth. III, 9 sanctus Baptista alloquitur phariseos: Ne velitis inter vos dicere: patrem habemus Abraham; dico enim vobis quoniam potens est Deus, de lapidibus hiis suscitare filios Abrahe. Unde Augustinus in epistola quam scripsit civibus Ypponensibus ita dicit: Simpliciter fateor caritati vestre coram domino Deo nostro, qui testis est super animam meam, ex quo Deo servire cepi, quomodo de difficili expertus sum meliores quam qui in monasteriis profecerunt, ita non sum expertus peiores, quam qui in monasteriis ceciderunt. Ex quibus (cum dictis superius) plane patet quod oportet clericos preter cartas [p. 58] aut dotaciones hominum habere cartam caritatis ad simpliciter iustum dominium. Unde Anshelmus De Excellencia beate virginis capitulo ultimo ita scribit: Ius siquidem nullum in hiis que Dei sunt iuste debet habere qui voluntati eius in hiis que Dei sunt non veretur pravis actibus contraire.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 55:
2. Cod.: accitatis.
8. Cod.: necessitant.
10. Cod.: extorquebant.
12. Cod.: querunt.
16—21. Hic locus corruptus est. In textu S. Bernardi ita leges: Non quidem corporis infirmantis ruinas reficere pro incommodo sed carnis luxuriantis curam perficere in desiderio.
27. Cod.: autem.
35. Cod.: eis deest.
---
34. I. Thess. V, 3.

p. 56:
9. Cod.: fuerant in marg.
10, 11. Cod.: et vestitum hiis contenti simus deest.
13. Cod.: vilius.
25. Cod.: gestare.
31. mula; Cod.: milia.
---

p. 57:
16. In marg.: In quam.
29. In marg.: est.
30. In marg.: Augustinus.
33. Cod.: Anima mea. Correxi e textu S. Augustini.
---
13. De civili Dominio I, pp. 226, 267.
17. Cf. Sermones I, pag. 120.
30. S. Augustini Opp. tom. II, pag. 186.

p. 58:
12. Cod.: Lymcon.
---
2. Eadmeri Lib. De Excellentia b. Virg. Mariae ed. Paris 1721, pag. 142 very loosely quoted.
12. De Civili Dominio pp. 392 note 23, 393.
34. Aristoteles Eth. Nic. I, 4.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 55: reportarij quatenus diversis vinis magis odoratis quam potatis nec tam haustis quam attactis sagaci probacione ac celeri cognicione vinum forcius tandem, pluribus eligatur. Unde in magnis monasteriis vina delibuta melle, pigmen- | torum respersa pulveribus solent in festis sollempnibus inhauriri. Qiiod ego ad nichil aliud valere video nisi ut vel amplius vel delectabilius ebibatur. Nam venis vino repletis, spiritus in capite palpitantes dormire necessitantur, et sic surgendo ad vigilias cum stomacho indigesto non cantum | sed planctum pocius extorquebunt. Cum autem ad lectum revenerint, non plangunt incommodum crapule qua peccaij2* verint, sed quod non | que untut prius aspere manducare. | et non reticendum arbitror quod | monachi iuvenes, sani atque incolumes conventum deserant in domo infirmorum tam validi esu carnium sese pascunt, quod vix egrotis et omnino debilibus ex regule auctoritate pro virium reparacione conceditur. Hii quidem non intendunt corporis infirmantis custodiendam ad Deum | fortitudinem suam ruinas reficere sed carnis luxuriantis curam perficere. Rogo que est hec securitas inter frendencium undique hostium fulgurantes hastas et circumvolancia spicula tamquam finito iam bello et triumphato adversario arma proicere ac prandiis longioribus accubare 2d aut nudum in molli lectulo volutari? Qiiid ergo ignavie est 0 boni milites? Sociis in sanguine et cede versantibus: vos autem cibos diligitis delicatos aut sompnos capitis matutinos. Aliis inquam nocte et die cura pervigili tempus redimentibus, vos autem e converso dormitando longas | noctes consumitis et dies fabulando ducitis ociosos. Cur non verecundamini exprobracionem Apostoli Hebr. XII, 4 : Nondum, inquit, restitistis usque ad sanguinem. Cur non expergiscimini ad eiusdem terribilis comminacionis tonitruum, cum dixerint, inquit, pax et securitas, tunc repentinus | eis superveniet interitus. | Delicata nimis medicina est prius ligari quam vulnerari, membra necdum percussa plangere, manum ad minas ymaginarias admovere, fovere ungento
p. 56: membrnm ralidum, adhibere emplastrum, ubi nec dolor adiacet vel cesura. Ad discernendum utique inter sanos et egrotos monachos baculos inficte gestare in manibus iubentur, egrotant palam quos nec pallor in vultu nec macies in corpore nec baculus sustentans in valitudine | gestatur in manibus. Non dixerim monachos recreacionem firmarii adoptandos. Modo itaque isti opposito Macharius vixit, Basilius docuit, Anthonius instituit; sic sancti patres in Egypto fuerant conversati. Hii, inquit, sancti ab Apostolo didicerunt habentes victum et vestitum, his contenti | simus. Qiieritur quid ad utendum non quod sacietas nec vestitum appetimus, sed ad ornatum, Qjieritur ad utendum non quod utilius sed quod subtilius invenitur, non quod frigus repellat sed quod superbire conpellat et non iuxta regulam quod vilius comparari potest sed quod venustius | ymo vanius sustentari. Heu me miserum qualemcunque monachum. Cur adhuc vivo? videre ad hec nostrum ordinem advenisse, ordinem qui primus fuit in ecclesia, ymmo a quo incepit ecclesia, quo nullus angelicis ordimbus \ similior, | nullus ecclesie, triumphanti scilicet, vicinior, siveob decorem | castitatis sive caritatis ardorem, cuius apostoli institutores, cuius hii, quos Paulus tam sepe sanctos meminit, extiterant inceptores. Cum inter illos quispiam quod suum esset retinuit, dividebatur enim (ut scriptum est) singulis prout cuique opus erat non quod quilibet pueriliter gestire | poterat. Sane ubi tantum quod opus erat accipiebatur, ibi procul dubio nichil ociosum admittebatur. Quanto magis nichil curiosum, superfluum vel superbum? Qiiod, inquit, opus erat. Hoc est quantum ad indumenta quod nuditatem tegeret et frigus repelleret. Putasne ibi gabadunum cui- | quam querebatur ad induendam aut mula ducentorum solidorum parabatur cuiquam ad equitandum?
p. 57: velitis inter vos dicere: patrem habemus Abraham; dico enim vobis quoniam potens est Deus, de lapidibus hiis | suscitare filios A brahe. | fateor caritati vestre coram domino Deo nostro, qui testis est super animam meam, ex quo Deo servire cepi, quomodo de difficili expertus sum meliores quam qui in | monasteriis profecerunt, ita non sum expertus peiores, quam qui in monasteriis ceciderunt.
p. 58: siquidem nullum in hiis que Dei sunt iuste debet habere qui voluntati eius in hiis que Dei sunt non veretur pravis | actibus contraire. ^ | heresis est dogma falsum scripture sacre contrarium, pertinaciter defensatum. | Non potest solvi scriptura: quem pater sanctificavit et misit in mundnm) | dogma falsum | pertinaciter defensatum. | heresis quid et satis late.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **05-c** (pp. 45–47): p. 45 *pudicus*; p. 47 *Turstanus*
- **06-a** (pp. 47–51): p. 47 *Turstanus*; p. 51 *iuxta Eboracum;*; p. 51 *Cestrensis*
- **06-b** (pp. 51–55): p. 51 *iuxta Eboracum;*; p. 51 *Cestrensis*; p. 52 *monita*; p. 52 *Ethelwoldi*; p. 52 *Unde*; p. 52 *religionis*
- **06-c** (pp. 55–58): p. 57 *Abrahe.*
