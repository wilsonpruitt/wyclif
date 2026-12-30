# Translation brief: civ-dom-2 01-a–02-b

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-01-a.md chunks/civ-dom-2/wyc-civ-dom-2-01-b.md chunks/civ-dom-2/wyc-civ-dom-2-02-a.md chunks/civ-dom-2/wyc-civ-dom-2-02-b.md` once and fix what it reports.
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

## Glossary (the 1602 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. |
| forisfacere | commit forfeiture | With an object, "make forfeit" (*Quatt. sect.* 249.7, 249.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| expropriacio | renunciation of property | Never "expropriation" (seizure). |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| tegumentum | covering | The sacrament as the body's sign or covering. |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| canoniste | canonists | Beside *decretiste* "decretists". |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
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
| familia | household | A great man's retinue. Ruled 2026-09-28. |
| magnates | magnates | Ruled 2026-09-28. |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| vicarius deitatis / vicarius humanitatis Christi | vicar of the Godhead / vicar of Christ's humanity | King and priest respectively (*Dial.* 2.14–16; *Off. reg.* 13, 137). Pilot. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. (2 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| decime; pars decima | tithes; the tenth part | |
| dotacio | endowment | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| curatus | curate | In the old sense: a priest with the cure of souls. Note at first occurrence per work. *Blasph.*: bare *curatores* (the parish clergy) are the same office, "curates", tagged here; the *curator* row is kept for *curator domorum* / *curatoris officium* (close-out 2026-12-25). |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| brachium seculare | the secular arm | (7 sites). |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| laboratores | labourers | The third estate. |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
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
| locus a maiori | the topic from the greater | The dialectical topic; for *a simili* see "the topic from likeness" (2026-09-28 row). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| contribules | countrymen | Lev. 25:17 (DR). |
| franchisia | franchise | |
| privilegiandus | the one to be privileged | |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| autenticus / autenticacio | authentic / authentication | The key term of *Eccl.* 13. Ruled 2026-10-02. |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| terminative | terminatively | Paired with *reputative / subiective*. |
| scandalizari | be scandalized | The passive; the active row stands. |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| benivolencia / malivolencia | benevolence / ill-will | |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| nomina transcendencia | transcendent names | |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| sompnus / sompnium | sleep / dream | Kept apart. |
| trabea | robe of state | |
| ewangelici methaphysici | the gospel metaphysicians | |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| abdicare / abdicabilis / abdicacio | abdicate / abdicable / abdication | the mark of civil lordship against natural; keep apart from alienare and extraneare (ruled "estrange"). |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| collegialiter | collegially | the community-as-owner of a college. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| ius divinum creatum | created divine law | against the law eternal in God. |
| lex caritatis | the law of charity | recurring; no row yet. |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. |
| curatores animarum | curators of souls | beside prepositi animarum (rendered with the prepositi row, superiors of souls). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| medium inductivum | a middle term that leads on | |
| assumptum | the assumption | The premiss taken for the argument. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| locus a simili | the topic from likeness | Wyclif's jibe *a simiali similitudine*: "from apish likeness". (6 sites). |
| sophisticari | to play the sophist | |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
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
| redarguere | to refute | T. p. 365. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| argucie; argucia | stratagems, quibbles; a quibble | T. p. 367. |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| exproprietarii / exproprietarie | the propertyless / without property | The friars who profess to own nothing.; the adverb 2026-10-02 (*Eccl.* 169.6); the adjective (*status exproprietarius*) "propertyless", 2026-10-08 (*Pot. pape* 146.25). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| impetrare | obtain (by request) | Ruled 2026-10-02. |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). |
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
| sophistice | sophistically | |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| regnacio | reigning | |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. |
| pars discretiva | discrete part | |
| intransitive | intransitively | |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| ampliativus | ampliative | Beside *ampliacio*. |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| peiorare / peioracio | make worse / worsening | |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| exclusiva | the exclusive [proposition] | |
| redarguere / redargucio | refute / refutation | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| habitacio | habitation | |
| conversio (of a proposition) | conversion | |
| humanitacio | humanation | |
| deduccio | deduction | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| materia proxima / remota | proximate / remote matter | |
| personari | be made a person | |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| nativitas | nativity | Christ's twofold birth. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| beatificabilitas | beatifiability | |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| assertibile | assertible | The thing a proposition asserts. |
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
| realiter | really | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "actually". |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| inprecative | by way of imprecation | The third mode beside *laudative / effective*. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| cedere (in) | give way (into) | Of the bread passing into the body. |
| informacio; informare | informing; inform | Of a form in its subject; not "information". |
| revera | in truth | Kept apart from *vere* "truly". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| locus a maiori | the topic from the greater | The dialectical topic. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| bonificacio | bettering | Of the bread made better, not destroyed. |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio intuitiva / abstractiva / enigmatica | intuitive / abstractive / enigmatic vision | The schools' kinds of cognition; *enigmatica* after 1 Cor 13:12. |
| locus a completa similitudine | the topic from complete likeness | Beside *locus a maiori*. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| predicatum infinitum / finitum | infinite / finite predicate | |
| qualitas secunda | second quality | Beside *qualitas prima*. |
| infinicies | infinitely many times | |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| evitas | aeveity | Kept apart from *evum* "aeviternity". |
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
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| predari / depredacio / predatum | plunder / plundering / what is plundered | kept apart from rapere / rapina (rob / robbery) and predo (robber), all three in one argument. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| portancitas | burden-bearing | non-classical; the ass and camel figure. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| practica / praxis | practice | against contemplacio / speculacio. |
| animacio | animation | the giving of animal life in generation. |
| Beghardi | Beghards | the heretical sect named by Poole's note; proper name, not translated. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. |
| mancipium / mancipare | bondman / consign as a bondman | the civil servant as property, kept apart from the ruled servus (servant) and servitus (servitude). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| exactores | exactors | those who exact servitude (Exod. 5 taskmasters); C note. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| nativus | born bondman | the villein by birth (neif) of English law, turned by Wyclif to the bondage of sin. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| carta | charter | the instrument of grant, beside elemosina cartalis (charter alms). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| malediccio / maledicere | curse / to curse | Wyclif's second sense of excommunication (precans malediccionem); Ps. 108:28 Douay curse. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| excipere (bona fortune) | take out | the lord takes the goods off the ecclesiastic; not except or receive. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. |
| collecta / colleccio | collection | 1 Cor. 16:1 Douay collections; Rom. 15:26 colleccionem in Douay is contribution (kept inside the verse). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| mancipacio | consignment as bondmen | the noun of the ruled mancipare; Christ's law as bondage. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| media allectiva / exactiva | alluring / exacting means | exactiva tied to the exaccio row (exacting). |
| domestici | those of the household | taken as the parish clergy among their own people, against the friars; no row. |
| yconomus | household manager | the oeconomus beside the merchant in Paul's third argument; kept apart from villicus (steward, Luke 16); no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| purificaciones | churchings | the purification of women after childbirth; no row. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| onustas | burden | the burden of service attached to God's gift (sine onustate sui servicii); no row. |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| collectim / collective | collectively | one rendering for both, against divisim (dividedly); no row. |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| ternarius | threesome | beside quaternarius (the four). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| redarguere (of persons) | rebuke | the row gives refute (of arguments); Grosseteste rebuking the friars is not a refutation. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| fabulacio | fable | Douay's word; Wyclif applies it to unjust human laws, fabulaciones iniquas. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| respublica | commonwealth | no row; the political body the law of Christ rules. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| postilacio (explanativa) | postilling | the act of the postillantes row; set against addicio. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| divitas | riches | the noun of dives in Deum / in mundum (riches toward God / toward the world). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| deformis (of Christ's conversacio) | not uniform | of unlike parts, the chapter's corpus ethrogenum (179–180); not deformed. |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| hortacio (prudens) | exhortation | registrum's name for the chapter's prudens fraterna correccio. |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| fabrica (Dei) | handiwork | God's made world; no row. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| potestas informis | unformed power | after fides informis; power without lordship. |
| honor vicarius | vicarial honour | after potestas vicaria. |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| exproprietare (exproprietati) | take out of ownership | revenues taken out of the clergy's ownership; beside exproprietarie. |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| inpropriare (improperare) | reproach | the abbot's reproach of seculars' ignorance. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| autentica | the Authentic | the Authenticum inserted in the Code; kept apart from the autenticus row. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. |
| exacciones (plural) | exactions | what is levied, beside census; the exaccio row (exacting) names the act. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| scandalizacio | scandal | noun beside the scandalizare rows. |
| presentacio / presentare | presentation / present | to a benefice. |
| primi fructus | first fruits | annates. |
| argucia imperialis | imperial quibble | a quibble in the form of a command (imperium). |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| subregulus | under-kinglet | beside the ruled regulus (kinglet). |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. |
| difformari | be out of form with | a friar differing in observance from his confreres. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| carceri mancipare | consign to prison | idiom; the mancipare row (of bondage) is not meant. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. |
| circumpalpitare | flutter about | of seduced seculars. |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| vitulamina | slips | Wis. 4:3 (Douay bastard slips), the orders as grafts on the holy root. |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. |
| libertas merendi | liberty of meriting | what the vow of obedience takes away. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| parcitas | sparingness | parce vescatur, parcitas limitata. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| palliator | cloaker | by the palliacio row. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| pulsio / traccio / veccio / vertigo | pushing / pulling / carrying / whirling | Aristotle's four kinds of motion by another. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| expergefacere | awaken | the accidents awaken the soul to consider the sign. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| socii (moderni socii) | fellows (the modern fellows) | Wyclif's colleagues in the schools; not "companions". |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. |
| enigma | riddle | the eighth argument's case put as a puzzle. |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside the a simili row (locus a simili). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| status exproprietarius | the propertyless state | under the exproprietarii row. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. |
| oppositum in adiecto | an opposite in the adjunct | the qualifier contradicting what it qualifies. |
| locus (physical); locatum | place; located thing | Aristotle's place, kept apart from the topic rows (locus a simili etc.). |
| assistere (sacramentaliter) | be present (sacramentally) to | Christ's presence to the earthly substance, which remains. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| solucio declarativa | declarative solution | beside the solucio row (resolution). |
| desperatus (desperate substancie) | disparate | of kinds that cannot be one; not despaired. |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. |
| duodena | dozen | the twelve witnesses. |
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
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| locus a testimonio | the topic from testimony | beside the locus a sufficienti similitudine row and argumentum topicum. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| obmutescencia | silencing | the noun of obmutescere, after 1 Pet. 2:15. |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| onus ecclesie | burden of the church | the added rites and offices; beside the onustas row. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| celebritas | renown | the temple's renown (fuit celebre) against the renown of the virtues. |
| novitas (privata) | novelty | the founders' and Peter's private novelties. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| experimentatores | those who try them | those who make trial of the private orders; no row. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| oculus simplex / oculo simplici | a single eye / with a single eye | Matt. 6:22 Douay; the condition of a lawful taking-away. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. |
| loculi | purse | Douay's word (John 12:6). |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| subregulare | rule under (as under-kings) | beside the subregulus row. |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| parcitas (usibilium, alimentorum) | scantiness | the measure of evangelical poverty. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| desperati | men past hope | not the logicians' desperatus (disparate). |
| testificacio (gracie) | testimony | the three signs of grace. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| paupertas habitualis | habitual poverty | the five degrees. |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| directivare | direct | so the MS (editor's foot); rare verb; no row. |
| renunciacio evangelica | evangelical renunciation | beside abdicacio; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| laboricium | labour | Paul's handiwork; no row. |
| infringibilis | unbreakable | of scripture; no row. |
| difformitas (sculpture) | uncomeliness | the plain cut that serves compunction. |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| difformior (sacerdos layco) | more difform | under the difformis row; here of the priest unlike the layman, a C note if it recurs. |
| canonisacio | canonization | the noun beside the canonizare row. |
| argucia | subtlety | the opponents' arguments, slightly pejorative. |
| inpressiones | impressions | the meteorological impressions of Aristotle's Meteorology. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. |
| summus modus | the supreme mode | Augustine; the pun with ad modum respicit wants one word. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| caput virtutum | the head of the virtues | evangelical poverty. |
| inmiscacio | entanglement | of clerics with the world. |
| terminus magistralis | a term used in the masters' way | a school term. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| subministratorie | as under-ministers | beside the ministratorie / administratorie rows; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| abdicacio civilitatis | abdication of civil standing | by the abdicacio and civilitas rows, beside renuncciacio civilitatis; untagged as a phrase. |
| coniuges (in Clement's letter) | spouses | the community of spouses in the canon Dilectissimis; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| expropriare (expropriata) | expropriated | quoad civilitatem expropriata, beside the expropriacio row (renunciation of property); no row. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| voluntas exproprietaria | propertyless will | Augustine's will to give up the church's estates; tagged under exproprietarii. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| pro nitente ad temporalia | for one straining after temporal goods | so printed; the editor queries prompte. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| caristia | dearth | against fertilitas and copia. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside locus a minori. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| yconomia | household management | beside the existing yconomus row (household manager). |
| contractus | contract | the agreement joining two givings. |
| merces | hire | the wage owed for merit, kept apart from premium (reward). |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| status medius clericalis | the middle clerical state | between innocence and blessedness. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| merces (merx) | wares | goods for sale; kept apart from the merces row (hire). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| hostia (pro peccato) | victim | not the eucharistic host row. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. |
| dispensarius | the one dispensed | the person a dispensation releases. |
| victularius | victualler | one who deals in food; no row. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| negociator evangelicus | evangelical dealer | under negociatores; the cleric's trade. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| bonificare | make good | circumstances make an act good accidentally. |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. |
| moles | bulk | lordship not great by bulk nor intensively. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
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
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| exproprietas (civilis) | civil propertylessness | the noun beside the exproprietarii row; set against proprietas civilis. |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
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
| methanomice | metonymically | this book's spelling of the methonomatice row; tag as a variant form or add the spelling. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| gens sine capite / magna comitiva | a nation without a head / the great company | the routier bands; comitiva has its row. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| persona parcialis | partial person | a member of the aggregate convent, against the convent taken categorematically. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| terminus iuris | a term of law | the chapter's question. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| socius (cuius est socius) | fellow | the socii row is Wyclif's colleagues in the schools. |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| scolasticus | the schoolman | untagged; recurs as a type. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). |
| ydoneus | fit | the pair of the inydoneus row (unfit). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| predonice | as robbers do | adverb of predo (robber). |
| discoliter | frowardly | adverb beside the discolisare row (turn froward). |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| expropriacio | expropriation | giving up ownership; beside propriacio and the canonists' appropriacio. |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| votum | vow | only votum fatuum / periodicus have rows; the plain word recurs through the vow discussion. |
| votum sensibile / insensibile | perceptible / imperceptible vow | by the sensibilis / insensibilis rows. |
| votum providum / improvidum | provident / improvident vow | Wyclif's division. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). |
| potencie assensitive | the powers of assent | print confirmed on the plate; editor's margin inward assent. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| ydoneitas | suitability | kept apart from habilitas fitness (its row). |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| privacio | privation | scholastic term; carencia stays lack. |
| subiectari | have its subject (in) | the verb of subiectum. |
| convertibilitas | convertibility | against priority quoad causam. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| liber carcer | free prison | the fallen state, in which the will stays free. |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| factibilitas | makeability | beside faccio. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| gracia baptismalis | baptismal grace | set against the grace of predestination. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| ius vicarium | the vicarial right | beside honor vicarius vicarial honour; the claim of the pope's place. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| inveteracio | inveteracy | the third support of Antichrist's party, the custom's age (vetustas, 9.12). |
| practisare | reckon with | literally put into practice; C note. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| coniuracio | conspiracy | the third of the devil's meanders, in malo sub apparencia boni coniuracio. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| artificanda | things to be worked up | the craftsman's materials, bought lawfully, against goods bought to be sold whole. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| directicare | set straight (our conjecture) | unknown word in the Chrysostom quotation; see the T note. |
| coniugacio | coupling | the pairing of the horseleech's daughters; the earthly marriage to perpetual temporal goods, beside dotari and dotes. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| abuti | use (a thing not one's own) / misuse | the cleric's use of a wife or of secular lordship; the alms misused by the froward. |
| solempnisare | solemnize | the disciples of Antichrist make a solemn thing of the blasphemers' teaching. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| visitacio | visitation | the prelate's visitation of the parishes. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| patencia | plainness | the plainness of the danger; A potenciam. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| sciolus | knowing | instructed; not the classical smatterer. |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| penitencia pecuniaria | money penance | penance commuted for money; taxant plays on the canons' penitencie taxate. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| discolus | froward | beside the ruled discolisare (turn froward); Douay 1 Pet. 2:18. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| coaccio / cogere | compulsion / compel | the second objection and its answer turn on what compulsion can fall on. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| viscus / nexus / clavus | birdlime / knot / nail | Ambrose's figures, recurring in the quotation. |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| parrochianus | parishioner | the layman who may withhold tithes from an unworthy rector; no row. |
| rector | rector | the beneficed curate, set against the simple priest; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| predonare | give away beforehand | the clergy surrendering goods before the rising; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| confratres | confreres | the brethren of an order sharing suffrages; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| persona collecta / globata / conglobata | the collective person / the person massed together | the order as one aggregate person; beside the aggregatus row (aggregate person). |
| paganismus | paganism | the gentilitas row gives paganism; one English for both, or keep apart?. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| inprecari (inprecandum) | pray for | the verb of the seven inprecaciones at p. 270; one rendering wanted before ch. 18. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| inprecacio | petition | the seven petitions for the realm (the card's word); not imprecation. |
| proceres | great men | kept apart from the magnates row. |
| silvestricare | run wild | of the part of England least obedient; no row. |
| subtriplum | a third part | the ratio term; no row. |
| parliamentum | parliament | first occurrence in this volume as far as the rows show; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| mamona | mammon | Luke 16:9 (Douay); only mammonicus has a row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| iudaysmus / saracismus | Judaism / Saracenism | beside the Christianismus row; no row. |
| iuvamina mortuorum | the helps of the dead | pardons for souls, beside suffragia; no row. |
| curator (domorum; curatoris officium) | curator | kept for the play with curatus; only curatores animarum has a row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. |
| infringibiliter | unbreakably | adverb of the infringibilis row. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| cruciata | crusade | Despenser's, 1383; no row. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| elemosinans populus | the people who give alms | verbal use, beside the noun elemosinans almsgiver. |
| coniurator | conjurer | one who conjures by holy names; not coniuracio conspiracy. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| frontose | brazenly | with sine verecundia without shame. |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| innovare (fidem) | newly bring in | with novitas novelty. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| exprobratorius | reproachful | Jude's eight words. |
| valencia | worth | of the sects' claims. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| increpare in confuso | rebuke in an indistinct way | under confuse / confusus. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| accusacio confusa | indistinct accusation | against a man named. |
| opinans | he who holds the opinion | beside opinative as an opinion. |
| scolaris | scholar | apart from scolasticus the schoolman. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| facilitare ad (observanciam) | make things easy for | the facilitare row with ad. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| a forciori | from the stronger | pair of a pari from the equal. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| informis (argucia) | formless | an argument without valid form; the rows' unformed is of faith and power. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| Scarioth | Iscariot | as in De blasphemia 05-b. |
| attemptare (ut fundamentum) | attempt | doubtful reading, T note. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| obstare principiis | withstand the beginnings | a tag from Ovid. |
| capitale crimen | capital crime | the crime of the head; capitalis has several rows. |
| ypocrita summus | chief hypocrite | the pope. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| modificacio, modificare (confessionis) | modification, modify | Innocent III's change to confession; no row. |
| absolutoria potestas | the absolving power | beside absolucio; no row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| relevamen; relevare | relief; relieve | set against onustare burden. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| domesticus (adjective, of Christ) | familiar | at home with his own; the domestici row (those of the household) does not fit; C note. |
| domesticitas | familiarity | noun of the same; shares its English with familiaritas. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| frontosus | brazen | adjective of the frontose row. |
| baptizacio spiritualis | spiritual baptizing | under the baptisacio row. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| philomanticus | philomantic | adjective of the philomancia row. |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| nunciative | by way of announcement | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| solucio, resolucio (ordinum) | dissolving, resolution | of the orders into the one Christian order; not the resolving of an argument. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| inclusio (religiosorum) | shutting-up | with includi, be shut up; kept apart from inclaustracio. |
| petulancia (carnis) | wantonness | contrary of the counsel of chastity; no row. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| vicarius (Satan's) | vicar | the pope as vicar of Satan; the vicarius rows are of God and Christ. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| licenciare | to license | verb of the licencia row. |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| summus pontifex (Christ, in play with the pope) | highest pontiff | the row has high priest; one English keeps the play with 555.1 and 555.6; C note 04 n. 3. |
| fabrica (hominum) | handiwork | as the fabrica (Dei) row, here of idols. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| invehitur (impersonal) | it is inveighed | opens the second and third objections; here the invective is Antichrist's; C note 07 n. 1. |
| modus et medium | manner and means | the pair the answer turns on; medium is means throughout ch. 7, not the middle term or the mean. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| inniti | lean on | of the people's reliance on traditions and on God's law. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| domesticari | be tamed | beside domestici, of the household (370.28); no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| coniurare (tales dyabolicos) | conjure | verb of the coniurator row. |
| innovacio | innovation | beside the innovare row; no row for the noun. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. |
| prurigo | itch | as in 2 Tim. 4:3; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| reprehendere | rebuke | sixth kind of consent; redarguere varies between rebuke and refute in the rows. |
| exteri | outsiders | those outside the order who defend it; T note. |
| impossibilire | make impossible | rare verb. |
| compulsio ewangelica | gospel compulsion | Luke 14:23. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| dantes fidem (evidencie) | that give faith | beside the facere fidem row (produce faith); C note. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| prioratus | priorate | the office of prior; no row. |
| beneplacitum | good pleasure | of God's will; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| onustacio | burdening | noun beside the onustas row (burden). |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| terminari (ad) | have its term in | of intention and devotion; no row. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| coniuracio (dyaboli, armorum) | conjuration | with coniurator conjurer, against the coniuracio conspiracy row; untagged; C note. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| anticristivus | antichristian | adjective of the anticristus row. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| onerosus, onerare, onustacio | burdensome, burden, burdening | beside the onustas and onus ecclesie rows. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| monachus | monk | the second sect; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. |
| forisfacere (transitive) | make forfeit | with an object and a dative of the lord; the row has commit forfeiture. |
| miraculum | miracle | kept apart from mirabile wonder (251.2). |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| subducere (tradiciones) | withhold | except from a submission; no row. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| coniuracio (with the holy name) | conjuring | beside the coniurator conjurer row; not the coniuracio conspiracy row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| clerus sophisticus | sophistical clergy | with predicatores sophistici sophistical preachers (263.21). |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| collegium | college | the endowed houses of the universities; no row. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| gentiles consuetudines | pagan customs | by the gentilitas row; Dialogus 26 has heathenism for gentilitas. |
| terminare (an institution) | end | as at 249.3; no row. |
| evidencia quietans | evidence that gives rest | no row. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| coniunccio (planetarum) | conjunction | astronomical; no row; C note, not eclipse. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| philomancia | philomancy | love-magic (*De contrarietate duorum dominorum* ch. 2, *Pol. Works* II, 700); beside nigromancia necromancy. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| funiculus | cord | the bonds under Eccles. 4:12. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| extremum (relacionis) | extreme | either of the two terms of the espousal. |
| natura terna | threefold nature | memory, reason, will; beside terna generacio. |
| cognatorum coniugacio, coniugium | marrying, marriage of kindred | the coniugacio row has coupling, for the horseleech's daughters. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| facere fidem | produce faith | carry conviction; C note. |
| invehere contra | inveigh against | as in De ordinatione fratrum. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| resipiscencia, resipiscere | repentance, repent | kept apart from penitencia; no row. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| elemosinaria libertas | freedom in almsgiving | liberality possible; C note; no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| inveccio; invehere | invective; inveigh | the critics' speech against the orders; keeps the pair of noun and verb. |
| frivolus | frivolous | the standing epithet of the friars' rule. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| emuli (Scripture's) | opponents | The opponents of Scripture (44-h). |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| sciolus | knowing, wise | "smatterer" (the classical sense). Neutral in Wyclif. Pilot (*Eccl.* 5.8) |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| conversacio | manner of life | "conversation". |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| irreligiositas | irreligion | Ruled 2026-10-02. |
| elemosina cartalis | charter alms | Alms granted by charter. |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| ritus | rite | Any usage or observance, not only liturgical. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| collegiatus | collegiate | |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| potencia absoluta | absolute power | |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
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
| responsalis | the respondent | |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| precaria | precarial grant | Wyclif defines it (*Eccl.* 453.21). |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| locus evidencie | topic of evidence | *locus* = dialectical topic (cf. *locus a maiori*); not "place". |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| beatificacio | beatification | |
| perfeccio secunda (mundi) | second perfection | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| exequie | exequies | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| copia / habundancia | plenty / abundance | |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| palliacio; palliare | cloaking; to cloak | |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primitas | firstness | Being first in order, as against *primatus*. |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| decretiste | decretists | The commentators on Gratian. |
| officiarii | officers | |
| religiositas | religiousness | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| primogenitura | primogeniture | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| heresis realis | real heresy (heresy in deed) | |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| potestas vicaria | vicarial power | |
| locus a simili | the topic from likeness | Dialectical topic. |
| ordo cesareus / divinus | the caesarean / divine order | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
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
| episcopus Nullatensis | a bishop "of Nowhere" | |
| bonificare | make good | |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| difformitas; difformis | difformity; difform | Paired against *uniformitas*. |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| pallium privilegii | cloak of privilege | Kept apart from *palliacio* "cloaking". |
| interludium | interlude | |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| provisio (papal) | provision | |
| decimacio | tithing | |
| decimantes | tithe-payers | |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| est dare | one may posit | |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| fingere (a miracle) | feign | "imagine". |
| recitare | recite | To report, rehearse. |
| narrare | relate | |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| precavicio | precaution | |
| sollempnior (of doctors) | more eminent | The medieval sense of *sollempnis*; not "more solemn". |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). |
| sollempnius (of teaching) | more eminently / more eminent | Extends the *sollempnior* row; not "more solemnly". |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
| postillantes | those who write postils | |
| vertibilis | turnable | |
| scandalizare (the saints) | defame | |
| sensus vicarius | vicarial meaning | |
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
| absolvere; absolucio | absolve; absolution | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |

---

## Chunk 01-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-01-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-01-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "1.2–5.36"
divisions: "cap. 1 (heading 'CAPITULUM PRIMUM.' at 1.0); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1239 words; 1236 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n8–n12 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 1, part 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 1.2–1.14

> [p. 1] Licet capitulo tricesimo septimo rogarem obnixius omne genus auditorii fovere evangelicam veritatem qua dixi ecclesiasticos ad tantum posse delinquere quod domini temporales possent ab eis legittime ac meritorie auferre temporalia, quantumcunque humanis legibus fuerint confirmata, surrepunt tamen emuli (licet in cassum) nitentes veritatem istam dirimere. Et revera sepe revolvi in animo quid movebat illum dominum et socium de ordine sancti Benedicti inter omnes valentes Oxon̄. tam singulariter ac prepostere dictum negocium attemptare. Prepostere dico, eo quod videtur multis sapientibus istam materiam pertractandum scolastice, antequam predicata fuerit super tecta.

[ENGLISH]

## ¶2 · 1.15–2.5

> [p. 1] Sed demum dictum est mihi enigmatice per discretos quod sunt nonnulli eciam paupertatem evangelicam profitentes, peragrantes regna, transmeantes maria et se ipsos periculis itineris multiformibus exponentes, ut exproprietarie contra professionem pecunias sibi accumulent, religiosos viros sui ordinis per palliata privilegia privata infestent ac sibi ac suis complicibus exempciones ab ordinis observancia suggestionibus pretensis impetrent. Nec mirum, quia in Christi collegio passus est Deus Scarioth portantem loculos gracia colligendi proprietarie pecuniam fingere communicacionem unguenti per dicionem temerariam et sic de opere multipliciter evangelico dedignantem. Tales, inquiunt, audientes de abdicacione temporalium cum pulsus suus tangitur, ferunt molestius et ex inveterato habitu cum fremitu ac stridore dencium [p. 2] reprobati sepius tam opere quam sermone ipsum usque ad mortem fuerant persecuti. Equus enim, in extremitatibus scabiosus, hinnit atque recalcitrat eciam ad minas vel tactum levem manuum, quando equus sani corporis fricacionem rigidam tollerat pacienter.

[ENGLISH]

## ¶3 · 2.6–2.11

> [p. 2] Sed pretermittendo talia consultum est mihi omnino satisfacere duodecim argumentis quibus videtur sibi infringere sentenciam evangelicam supradictam, tum quia imponit mihi blasfemiam, scandalum, superbiam et heresim, tum quia inspicienti videri poterit quod evidencie doceant partem suam.

[ENGLISH]

## ¶4 · 2.12–2.20

> [p. 2] Feci autem superius sentencialiter istam evidenciam pro conclusione proposita: Deus non posset esse, nisi possit permittere ecclesiasticos ad tantum delinquere quod mereantur a suis possessionibus spoliari, nec posset spoliacionem talem causare, nisi posset facere temporales dominos meritorie exequi causam illam, ergo tota conclusio. Studeat frater meus cum omnibus suis coadiutoribus, et (si non fallor) nec ipsi nec angeli de celo possunt veritatem istam dissolvere.

[ENGLISH]

## ¶5 · 2.21–2.30

> [p. 2] Unde miror quo spiritu contendit quod dicta veritas est novitas inaudita. Scio quidem quod dicta conclusio Veritas sit increata a qua omne verum creatum secundum venerabilem Anshelmum est verum formaliter, et scio ex eiusdem Veritatis testimonio, Joh. XI, 42 quod istam veritatem pater omnium semper audit. Ideo indubie dicta Veritas absolute necessario est audita. Non ergo sequitur: Hec veritas apud fratrem meum est sibi ex inadvertencia inaudita, ergo est penitus inaudita, cum formaliter sequatur oppositum.

[ENGLISH]

## ¶6 · 2.31–3.7

> [p. 2] Est autem evidencia fratris mei capta ex dictis beati Bernhardi in quadam epistola civibus Lugdunensibus de festo Concepcionis beate virginis Marie sentencialiter, ut asserit, assumentis, quod si illud festum foret celebrandum, nunquam tot sanctos patres speciales zelatores virginis preterisset. Sic, inquit, est in proposito. Si ex lege [p. 3] nova vel veteri fundari poterit quod domini temporales possunt ecclesiasticorum vicia per subtraccionem temporalium refrenare, sancti doctores assidue postillantes sacram scripturam nunquam istam sentenciam preterissent. Cum ergo nec scriptura sacra nec aliquis doctor ecclesiasticus catholicus (ut false asserit) sentenciam istam sensit, videtur quod non sit fundabilis in scriptura.

[ENGLISH]

## ¶7 · 3.9–3.31

> [p. 3] Hec evidencia quoad assumptum est inductiva multipliciter in caribdim, primo in hoc quod condempnat ritum ab ecclesia catholica approbatum in celebrando virginis quinque festa, scilicet Concepcionis, Nativitatis, Annunciacionis, Purificacionis et Assumpcionis. Et indubie si socii evidencia urgeret ad non celebrandum concepcionem beate virginis, perinde ecclesia nunquam solempnisaret aliquod festum eius, quia antequam primum festum beate virginis fuit in ecclesia celebratum, multi erant sancti patres in ecclesia ut Evangelista, Paulus, Dyonisius cum sibi similibus specialibus zelatoribus huius virginis, quos omnes quodlibet festum beate virginis preterivit. Ideo dicunt sancti quod crescente successive noticia et devocione ecclesie non fuit contenta de festis ac devocionibus precise prioribus, nisi superadderet ad priores, quia aliter nunquam cresceret devocio vel ritus fidelium. Ideo si racio ista sine peccato procederet, sequitur quod ecclesia tam secularium quam religiosorum non sit dotanda civiliter possessione temporalium, quia multi sancti patres, episcopi ac monachi utilitatis ac bonorum ecclesie precipui zelatores precesserunt beatum Silvestrum atque Benedictum, quos omnes talis dotacio preterivit.

[ENGLISH]

## ¶8 · 3.32–3.38

> [p. 3] Et sic frater meus nidum proprium patenter inficit, quem nititur incubare, quia estimo ipsum non intendere dotacionem huiusmodi infringere sed fovere. Insurgente itaque novitate cause probabilis est ordinacio racionabiliter innovanda, quia aliter beatus Bernhardus cum suis discipulis nunquam a residua parte discipulorum beati Benedicti quoad discrepancias religionis et rituum recessisset.

[ENGLISH]

## ¶9 · 4.1–4.7

> [p. 4] Quoad beatum Bernhardum certum videtur quod probabiliter opinatus est beatam virginem fuisse conceptam in originali peccato et sic novitatem celebracionis concepcionis beate virginis sine auctitoritate valida reprobare. Sed unum scio, si confrater plene crederet dictis beati Bernhardi, forsitan et michi crederet in hoc parte.

[ENGLISH]

## ¶10 · 4.8–4.21

> [p. 4] Quo ad secundam partem non dubium quin ex qualibet parte scripture sequitur veritas de possibili recitata; ymmo cum sit veritas absolute necessaria sequens ad quidlibet, patet ex sentencia venerabilis Anshelmi quod sit realiter verbum Dei, et per consequens negans ipsam negat fidem catholicam, quia Christum; nec hoc preteriit inauditum, cum reges veteris testamenti ut Salomon III, Reg. II, Nabugodonosor in captivitate Babilonica IV, Reg. XXV, Tytus et Vespasianus XXXII anno post ascensionem Domini, ut patet per Josephum in De bello Judayco, spoliacionem temporalium exercuerant a sacerdotibus veteris testamenti et, ut multis videtur, meritorie ad Dei beneplacitum, vel saltem indubie hoc opus iustum exercere meritorie potuerunt.

[ENGLISH]

## ¶11 · 4.22–4.29

> [p. 4] Et illud allegatum est superius ex testimonio Augustini, Isidori et multorum paparum, ut Gracianus in Decretis XXIII recitat copiose. Nonne, posito quod episcopus Mediolanensis vel alius insurgat infideliter cum seculari brachio contra papam, liceret brachium seculare rebellem huiusmodi legittime depredari? Nonne regnum Anglie et Francie, quasi miraculose (ut dicitur) legittime ac meritorie hoc exercuit in Templarios uno die?

[ENGLISH]

## ¶12 · 4.30–5.7

> [p. 4] Et credo quod frater meus non presumit dicere quin ecclesiastici nostri possunt incidere in culpam consimilem vel maiorem. Non enim habent cartam sue confirmacionis, sicut de se ipsis sompniavit heresis Beghardorum. Si ergo gladius secularium dominorum legittime sevire potuit in Templarios, qui erant ecclesiastici, nedum usque ad spoliacionem temporalium sed usque ad intericionem [p. 5] naturalium, non dubium quin adhuc eodem gladio subtrahere possunt temporalia ab ecclesiastico proporcionaliter delinquente. Miles enim qui licite potest in maius, eciam licite in minus potest eiusdem generis. Et patet quod scolasticus qui non habet aures aspidis surde vel suis infingibilibus delitentis autumpnali tempore non diceret quod dicta conclusio sit novitas inaudita.

[ENGLISH]

## ¶13 · 5.8–5.17

> [p. 5] Secundum argumentum videtur directe procedere capiens ex testimonio utriusque testamenti quod sacerdotes peccantes per se ipsos ac suos episcopos debent corrigi. Nam Levit. IV, 3: Si sacerdos qui est unctus peccaverit delinquere faciens populum, offeret pro peccato suo vitulum inmaculatum. Et Apostolus 1 Thy. V, 19, 20 dicit illi episcopo: Adversus presbiterum noli accusacionem accipere nisi sub duobus vel tribus testibus; peccantes autem coram omnibus argue. Dare ergo potestatem puniendi sacerdotes regibus foret legem Christi infringere.

[ENGLISH]

## ¶14 · 5.18–5.36

> [p. 5] Sed miror qua fronte frater meus ausus est deduccionem tam frivolam fingere, specialiter coram tam sciolo et venerabili auditorio in ecclesia beate virginis Oxonie: Sacerdotes debent corrigi per se ipsos vel suos episcopos: ergo in nullo casu debent corrigi per dominos seculares. Si enim frater meus ignorat consequencias vel legem oppositorum que prius evident in hac parte, antequam mihi inposuisset heresim, pro ista argucia consuluisset socios vel sophistas qui dicunt quod subditus potest corrigi a prelato et in defectu illius potest corrigi legittime ac meritorie a prelato superiori, ymmo in defectu talium a iudice subalterno; cum ista quidem argucia posset decipere confratres ad exempcionem avidos, faciendo eos errantes credere, quod nullus monachus debet visitari vel corrigi per episcopum, eo quod debet corrigi per abbatem: possunt inquam ecclesiastici per directe superiores ecclesiasticos licenter corrigi et in defectu illorum per dominos seculares, ut patet in solucione proximi argumenti.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 5: *1* (print = bt) [AGREE]
  - 5: *19,* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 1:
1. Cod.: cogitarem; rogarem in marg. with mark of reference.
5-6. Cod.: aufugere temporalia.
25. Cod.: ungenti.
26. Cod.: multipliciter (or multis?) evangelice.
---
1. De Civili Dominio I, 265 et seqq.
8. Cf. Serm. III, 188, 189.
9. Socium de ordine S. Benedicti: Cf. append. I.
12. Cf. Fasciculi zizaniorum XXI.
24. Joh. XII, 6.

p. 2:
1. Cod.: quam twice.
2. In marg.: Equus scabiosus.
23. a qua — creatum in marg. sup.
---
13. Cf. De Civili Dominio I, p. 267.
24. Dialogus de Veritate, cap. I (ed. Gerberon), p. 109.
33. St. Bernardi Epistolae, Ad canonicos Lugdunenses, De Conceptione S. Mariae, Ep. LXXIV (Ed. Basel 1566), p. 902—905

p. 3:
2, 3. In marg.: temporalium.
3. Cod.: postilantes.
14. Cod.: a domino celebrandum.
21. Ideo in cod. Rectius: Item.
---

p. 4:
10. sequens in marg. al. manu.
14. Cod.: Salomonis.
15. Cod.: Nabugʳ; in marg.: Reges abstulerunt sacerdotum bona.
17. Cod.: et de bello.
20. Cod.: salutem; in marg. saltem.
33. Cod.: Berharʳᵘᵐ; in marg.: heresis Beghardorum.
---
11. Cf. Wyclif, De Benedicta Incarnacione, p. 152.
18. Cf. De bello Jud., lib. IV, cap. III.
22. De Civili Dominio I, p. 269.
24. Cf. Decreti sec. p. Caus. XXIII, q. IV, cap. 41 et passim alibi.

p. 5:
6. infingibilibus. Ita cod.
7. Cod.: sit deest.
13 Cod.: 1 Thym. VI.
14. Cod.: illo episcopo.
26. qui dicunt; Cod.: quis (in marg. corr.: quin) dant.
---
5. Psalm LVII, 5.
37. Gen. XLVII, 22.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 1: ecclesiasticos ad tantum posse delinquere quod domini | temporales possent ab eis legittime ac meritorie auferre tem-
p. 2: Deus non posset esse, nisi possit permittere ecclesiasticos ad tantum delinquere quod mereantur a suis possessionibus spoliari, nec posset spoli- | acionem talem causare, nisi posset facere temporales | dominos meritorie exequi causam illam, | ergo tota conclusio. | veritatem pater omnium semper audit. | Argumentum pro ablacione temporalium a clero. | veritas Christi increata est et semper audita.
p. 3: multa sancti patres tcmpore succedenles statuerunt. | a dnmino celebrandum. | dolacionem mulli prccesserunt. | Innovantur qnedam racionabiliter.
p. 5: dotes peccantes per se ipsos ac suos episcopos debent | Si sacerdos qui est unctus peccaverit delinquere faciens populum, offeret pro peccato suo vitulum inmaculatum. | Adversus presbiterum noli accusacionem | accipere nisi sub duobus vel tribus testibus; peccantes autem coram omnibus argue. | Sacerdotes debent corrigi per se ipsos vel suos episcopos: ergo in nullo casu debent corrigi per dominos seculares.
```

---

## Chunk 01-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-01-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-01-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "5.37–8.20"
divisions: "cap. 1 (heading 'CAPITULUM PRIMUM.' at 1.0); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "696 words; 696 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n12–n15 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 1, part 2: [TITLE]

## ¶1 · 5.37–6.5

> [p. 5] Tercio alludit frater meus historie Gen. XLVII, ubi imminente fame sterilitatis Egipcii sacerdotes pagani [p. 6] non sunt compulsi possessiones suas vendere sed dabantur eis alimenta de horreis publicis; ergo multo magis sacerdotes christiani debent ab omni exaccione regia esse liberi et quieti et non per ablacionem temporalium in aliquo perturbari.

[ENGLISH]

## ¶2 · 6.6–6.15

> [p. 6] Pro solucione istius argumenti facti per locum a simili opportet attendere primo quod illi sacerdotes Egipcii erant philosophi quos astronomia instruxerat de parcis vite necessariis more philosophancium contentari. De quibus meminit Aristoteles in Prologo I Methaphysice. Hii autem sacram doctrinam dantes populo habiti sunt in magna reverencia propter neccessitatem sui officii et religiositatem in parco modo vivendi, et modo evangelicorum sustentati sunt de bonis publicis, ut innuit tam textus Genesis quam exponentes textum Aristotelis.

[ENGLISH]

## ¶3 · 6.16–6.33

> [p. 6] Secundo rogo quod sic arguens per locum a simili iuxtaponat suam arguciam: Exactores Egipcii ex informacione Joseph Hebrei pepercerunt suis sacerdotibus tempore pacis propter necessarium eorum officium et parcum dominium, ergo per idem temporales in regno Anglie non debent in aliquo casu de sacerdotibus possessionatis quicquam exigere, licet appropriarunt plus quam terciam partem regni, quantumcunque adversati fuerint legi Christi et quantumcunque magna necessitas immineat hostibus resistendi. Opportet ergo addiscere iuxtaponere sufficienciam similitudinis ad hoc quod teneat argumentum a simili. Sicut enim sacerdotibus gentilibus fungentibus debite officio suo limitabantur vite neccessaria de bono publico, sic sacerdotibus christianis, quorum religio foret abdicare temporalia instar Christi, debet populus quem edificant in bonis publicis vite necessaria providere. Et hoc concluditur ex textu tam per locum a simili quam maiori.

[ENGLISH]

## ¶4 · 6.34–7.6

> [p. 6] Sed tercio notandum ex dictis quod videtur conclusionem quam frater meus inculcat esse simpliciter concedendam, scilicet quod Christiani sacerdotes debent esse [p. 7] ab omni exaccione liberi et quieti et non per ablacionem temporalium perturbari, quia debent de alimentis et tegumentis nichil habentes in proprio contentari et rapinam bonorum si eveniat cum gaudiis sustinere. Cayphas quidem, cum esset pontifex, ut dicitur Joh. XI, 51, ignorans vocem propriam, prophetavit.

[ENGLISH]

## ¶5 · 7.7–7.13

> [p. 7] Sed alius videtur sensus pretensus ex verbis aliis fratris mei. Videtur enim ipsum velle innuere quod nulli religiosi in Anglia solvant regi decimas, quindenas vel quodcumque pendagium, quantumcunque illi fuerint temporalibus predotati et quantumcunque immineat ardua causa regis. Sed absit catholicum credere exemcionem istam fore legittimam, cum includit repugnanciam.

[ENGLISH]

## ¶6 · 7.14–7.31

> [p. 7] Unde audivi religiosos possessionatos in quodam parliamento Londonie illud expetere et unum dominum periciorem ceteris secundum quandam fabulam respondisse. Quondam, inquit, audivi congregatas fuisse aviculas, inter quas bubo affuit sed inplumis. Simulans se exsanguem et frigidum petivit tremulus pennas ab aliis aviculis sibi dari. Quibus misericordia motis singula pennas buboni adiecerat, quousque fuerat pennis alienis deformiter onustata. Quo facto statim affuit accipiter ad depredandum; aves autem ad evitandum invasionem defensione vel fuga insultus accipitris a bubone pennas proprias repetebant. Quo negante quelibet propriam pennam violenter arripuit, et sic evaserunt periculum bubone remanente deplumato miserabiliter plus quam prius. Sic, inquit, si contra nos bellum ingruerit, oportet de clericis possessionatis temporalia tamquam nobis communia et regno recipere et regnum nostrum cum bonis propriis tamquam magis superfluis prudenter defendere.

[ENGLISH]

## ¶7 · 7.32–8.20

> [p. 7] Nec miretur quis quod in isto sim tam diffusus, tam particulariter narrativus et acute quodammodo invectivus: ideo siquidem sum diffusus, ut pateat quod raciones fratris mei non habeant scintillam evidencie pro parte sua, si debite sint servate; particulariter narro ut conformem me socio qui indubie ministravit materiam sic [p. 8] narrandi. Tercium didici a magistro nostro Jesu Christo qui fuit scribarum et Phariseorum in causa divitis acutissimus redargutor, ut patet Matth. XXIII et sepe alibi, nunc eos ex verbis propriis reprobando, nunc manifeste ex malis operibus exprobrando, nunc Ve multis inprecando et nunc simulacris imperatoriis acutissime similando, nam Matth. XXIII in octo Ve illis prophetatis loquitur: Ve vobis scribe et Pharisei, yppocrite, qui similes estis sepulcris dealbatis que a foris apparent hominibus, intus autem plene sunt omni spurcicia. Sic et vos apparetis quidem hominibus iusti, intus autem pleni estis ypocrisi et iniquitate. Et ex hinc Paulus didicit vocare summum sacerdotem Act. XXIII, 3, parietem dealbatum. Et Baptista, Luc. III, 7, vocat phariseos genimina vipperarum. Ex quibus docemur indubie acutissime sed prudenter invehere contra adversarios legis Christi; prudenter dico, non inponendo fratri nostro defectum nobis ambiguum, de quo per Dei graciam precavebo. Sed unum puto me scire, quod singulum argumentorum socii vel in materia vel in forma deficit vel utrumque.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 5:
6. infingibilibus. Ita cod.
7. Cod.: sit deest.
13 Cod.: 1 Thym. VI.
14. Cod.: illo episcopo.
26. qui dicunt; Cod.: quis (in marg. corr.: quin) dant.
---
5. Psalm LVII, 5.
37. Gen. XLVII, 22.

p. 6:
3, 4. Cod.: debent esse . . . . esse liberi.
8. philosophi; Cod.: phiei; Correxit in marg.: p͡hi; ib.: quos in.
10. Cod.: prologo in.
17. Cod.: Egipti.
19. In marg.: necessitatem.
34, 35. In marg.: Conclusio.
---
10. Aristoteles, Metaphysica interprete Bessarione I, Edit ac. Boruss. tom. III, p. 481.

p. 7:
1. In marg.: ab omni.
3. habent in cod. Correxit in marg.
5. Cod.: Joh. XII.
7. Nota conclusionem concedendam ad certum sensum.
17. Cod.: Quedam.
27. Sic in margine.
28. bellum in marg.
32. Cod.: si tam diffusus.
33. Cod.: narrantibus . . . iniectivus.
36. Narro; in marg.: viro.
---
3. Hebr. X, 34.
15. Fasciculi zizaniorum, p. XXI. Cf. Thomae Walsingham Hist. Angl. I, p. 314.

p. 8:
1. Tertium; Cod.: 3ᵐ.
7. Cod.: illis prophetantis.
24. Cod.: ac peccatis suis.
---
7. Matth. XXIII, 27.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 5: dotes peccantes per se ipsos ac suos episcopos debent | Si sacerdos qui est unctus peccaverit delinquere faciens populum, offeret pro peccato suo vitulum inmaculatum. | Adversus presbiterum noli accusacionem | accipere nisi sub duobus vel tribus testibus; peccantes autem coram omnibus argue. | Sacerdotes debent corrigi per se ipsos vel suos episcopos: ergo in nullo casu debent corrigi per dominos seculares.
p. 6: non sunt compulsi possessiones suas vcndere sed dabantur eis alimenta de horreis publicis; | Christiani sacerdotes debent esse 2,
p. 7: ab omni exaccione liberi et quieti et non per ablacionem | tetnporalium perturbari, quia debent de alimentis et tesu- | mentis mchil habentes in proprio contentari et rapinam | bonorum si eveniat cum gaudiis sustinere. | audivi congregatas fuisse aviculas, inter quas bubo affuit sed inplumis. Simulans se exsanguem et frigidum petivit tremulus pennas ab aliis | aviculis sibi dari. Quibus misericordia motis singula pennas buboni adiecerat, quousque fuerat pennis alienis deformiter onustata. Quo facto statim affuit accipiter ad depredandum; aves autem ad evitandum invasionem defensione vel fuga insultus accipitris a bubone pennas proprias repete- 2d bant. Quo negante quelibet propriam pennam violenter arripuit, et sic evaserunt periculum bubone remanente depiumato miserabiliter plus quam prius. Sic, | si contra nos bellum ingruerit, oportet de clericis possessionatis temporalia tamquam nobis communia et regno re- | cipere et regnum nostrum | cum bonis propriis tamquam magis superfluis prudenter defendere. | Jnh. XII. | Nota conclusionem concedendam ad certum sensum. | Fabula de bubone pulcra.
p. 8: Ve vobis scribe et Pharisei, yppocrite, qui similes estis sepulcris dealbat.s que a foris apparent hominibus, intus autem plene sunt omni spurcicia, Sic et vos appa- | retis quidem hominibus iusti, intus autem pleni estis ypocrisi et inquitate. | parietem dealbatum. | genimina vipperarum. | predicate evangelium omni creature.
```

---

## Chunk 02-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-02-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-02-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "8.22–12.14"
divisions: "cap. 2 (heading 'CAPITULUM SECUNDUM.' at 8.0); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "980 words; 979 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n15–n19 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 2, part 1: [TITLE]

## ¶1 · 8.22–9.26

> [p. 8] Primum argumentum secundi ternarii sic formatur: Si licet regibus sacerdotes Christi peccantes per ablacionem temporalium a peccatis suis avertere, a multo forciori tenentur multos infideles totam ecclesiam infestantes sub pena peccati mortalis ab infidelitate sua per subtraccionem temporalium avertere. Et sic videtur istam sentenciam dominos temporales facientes oppositum condempnare; Christi autem doctrina est (ut false asserit) neminem artare ad bonum sed inducere predicando, unde Marc. XVI, 14 non dicit Christus: Artate sed predicate evangelium omni creature. Revera cederet ad honorem socii supersedere a fabricacione et promulgacione talis argucie, cui non potest locus competere et per consequens nec a simili nec a maiori. Nam curati et alii christiani tenentur in casu sub pena peccati mortalis [p. 9] subiectos corrigere et domesticis predicare, et per nullum locum argumenti sequitur quod tenentur a maiori Judeis infidelibus peioribus predicare. Christus enim qui dicit se missum ad oves que perierant domus Israel, negaret istam arguciam. Sic enim confundentur iurisdicciones et quilibet obligaretur ad sibi impossibile. Nec sequitur: homo tenetur in casu sub pena peccati mortalis fratris sui cuius videt indigenciam relevare, ergo per idem tenetur sub eadem pena subvenire cuilibet amplius indigenti. Revera Aristoteles ethnicus non occuparet vibraniam circa solucionem talis argucie, quanto magis evangelicus, qui debet primo fidei domesticis providere iuxta doctrinam Apostoli Gal. VI, 10. Domini ergo temporales cum causa sua agitur, disponere debent pro temporalibus regni sui et specialiter de illis que progenitores sui clero dederunt et ut pro ipsis et pro ecclesie merendo Deo debite ministretur. Et sic pugnarent primo contra domesticos inimicos et post illorum conversionem possent ordinacius convertere infideles. Unde (si non fallor) longe plus infestatur ecclesia ab inimicis domesticis, ut clero avaricie dedito et sic cruci Christi ac legi evangelice inimico quam a Judeis vel paganis forinsecis. Unde reor apcius medium pro infidelibus convertendis ecclesiam christianam onustatam temporalibus coactive redigere ad paupertatem evangelicam primitivam.

[ENGLISH]

## ¶2 · 9.27–10.11

> [p. 9] Obiciunt nempe nobis infideles convertendi quod sumus prevaricatores manifestissimi legis nostre, cum predicamus despeccionem temporalium ac aspiracionem caritativam et pacificam ad eterna; et tamen de facto nulla gens insistit ardencius circa civile dominium vel pro temporalibus fratrem suum contra caritatem perturbando persequitur; ideo ut aiunt nos sumus in capitulo phariseico Matth. XXIII, ubi Veritas de scribis et phariseis loquens sic precipit: Secundum opera, inquit, eorum [p. 10] nolite facere, dicunt enim et non faciunt. Ideo pertinenter ex lege propria nobis improperant illud Matth. VII, 5 crimen ypocrisis quod eiciamus primo trabem de oculis nostris et tunc sumus dispositi festucam de oculo fraterno excipere: non ergo per rapinam temporalium sed instar Christi ac suorum discipulorum, per eorum renunciacionem sermone et opere convertimus infideles. Unde multos infideles experti referunt velle converti ad christianismum, si non obesset humana tradicio, qua statuitur quod conversis appropriatis ad ultimum omnia temporalia eorum cedant prelatis ecclesie.

[ENGLISH]

## ¶3 · 10.12–11.5

> [p. 10] Sed ulterius quoad potenciam coactivam certum est quod dictum fratris nimis inprobandam heresim manifestam, cum Christus docuit opere et sermone quod christianus sit multipliciter artandus ad bonum, ut Augustinus docet epistola XXXIII ad Bonifacium, ut superius capitulo VII est expressum. Aliter enim fratres religiosi contra regulam Christi fratres indomitos perpetuo carceri manciparent. Aliter enim papa contra doctrinam Christi puniret hereticos ac alios ecclesie rebelles. Nec non quod plus est presbiteri pretendentes se habere gladium temporalem districtissime cohercerent subditos christianos secundum potenciam civiliter coactivam; sed quomodocunque sit de huiusmodi licencia, certum est quod domini temporales meritorie possunt artare christicolas per subtraccionem bonorum temporalium ad Dei servicium; clerus vero hortando, excommunicando et demum advocando brachium seculare. Unde Salvator postquam fecit flagellum oves et boves de templo exagitando mensas numulariorum cum ere subvertendo docuit Luc. XIV, 23 eius discipulos expellere gentiles intrare ecclesiam. Sic enim artavit Apostolum prosternendo atque cecando, Act. IX, et sic cogit quottidie resipiscentes bona fortune subtrahendo vel penam corporis secundum providenciam abditam inferendo; virtus enim in infirmitate perficitur. Nec oportet [p. 11] salutare arguciam cum assensu; eciam non sub contrario ridiculose arguitur ad contradictum sensus extranei ut sic, Christus precipit suis discipulis predicare evangelium omni creature; ergo nulli Christi discipuli debent christianos cogere vel artare.

[ENGLISH]

## ¶4 · 11.6–11.18

> [p. 11] Secundo arguit quod domini temporales obligantur ex precepto Domini Matth. XVIII, 15—17 ad correpcionem fraternam secundum ordinem ibi doctum. Et notat primo quod reges christiani et sui subditi sunt confratres, iuxta illud I. Thym. VI, 2: Servi qui fideles habent dominos non contempnant, quia confratres sunt. Secundo notat quod tam reges quam alii tenentur observare processum ewangelicum in correpcionibus faciendum. Et tercio notat quod deficiente gladio corporali recurrendum est ad excommunicacionem vel gladium spiritualem cui tamquam superiori corporalis gladius est subiectus. Sed eciam omnibus istis tamquam catholicis, ut patet superius capitulo IV, plene consencio.

[ENGLISH]

## ¶5 · 11.19–12.3

> [p. 11] Ex istis tamen infert ulterius quod reges temporales contra libertates ecclesie preter voluntatem sui capitis non debent se intromittere ecclesiasticos puniendo. Sed eciam ista conclusio est satis catholica, cum libertas ecclesiastica sit lex perfecte libertatis. Contra spirituales ecclesie, quos beatus Petrus vocat animas, debent se subicere dominis civilibus propter Deum, quia ut dicit I Petr. II, 15: Sic est voluntas Dei ut obmutescere faciatis inprudencium hominum ignoranciam qui temporalia spiritualibus anteponunt. Et patet quod non est contra libertatem ecclesie vel voluntatem capitis nostri Christi secundum regulam correpcionis fraterne auferre ab ecclesiasticis vel ipsis ablacionem huiusmodi sustinere. Quod si per caput ecclesie notat Romanum pontificem, certum est quod, nisi multe correpciones...., peccatis suppositis, quemque preter voluntatem suam...., fratrem in Anglia et regnis aliis a provida visitacione sua distantibus, olim foret ecclesiarum subversio. Ideo domini temporales [p. 12] debent prepositis cleri in nomine Christi precipere, quod visitent clerum subiectum ne contra legem Christi innitantur possessioni temporalium.

[ENGLISH]

## ¶6 · 12.4–12.14

> [p. 12] Simili modo, posito quod clerus subditus remaneat in peccato, debet adhibere testes ydoneos, ut clericos vel dominos seculares qui non corrumpantur muneribus, et iterum sub pena subtraccionis temporalium sunt monendi; quod si tercio in suis prevaricacionibus perseverent, nunciandum est ecclesie, id est, toti congregacioni fidelium tam clericis quam laycis regni dati. In cuius consilio provideri debet discrescius de multitudine ac ministerio presbiterorum ac clericorum proporcionabilium tali regno et limitari sibi bona fortune necessaria ac suum ministerium exequendum subtrahendo superflua.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 8:
1. Tertium; Cod.: 3ᵐ.
7. Cod.: illis prophetantis.
24. Cod.: ac peccatis suis.
---
7. Matth. XXIII, 27.

p. 9:
1, 2. an per illum locum legendum?
10, 11. vibraniam ita cod.
14. In marg.: debent.
24. sumus in marg. al. manu; in marg.: Contra inimicos domesticos primo bellandum, medium convertendi infideles apcius. [word stands at l. 28]
33. In marg.: Caritas predicatur.
---
4. Matth. X, 6.
35. Matth. XXIII, 3.

p. 10:
3. crimen; Cod.: cam̃.; ib. A in marg.: Eiciamus trabem.
10. Cod.: aporiantis.
13. inprobandam, adde: dicit.
15. In marg.: Artandus Christianus.
31, 32. expellere, recte: compellere.
---
16. St. Augustini, Ep. CLXXXV, Opp. tom. II, p. 652; De Civili Dominio I, p. 52—53.
31. Matth. XXI, 12; Lucae XIX, 46.

p. 11:
9. In marg.: 1.
11. In marg.: 2.
14. In marg.: 3.
17. In marg.: catholicis.
29. In marg.: Modi emendandi clerum abutentem; ib. in marg. alia manu: petri before voluntatem.
30, 31. ab ecclesiasticis, adde: temporalia
32—36. Hic locus corruptus est. Aliquot verba excidisse apparet. Correpciones, add. fierent.
---
18. De Civili Dominio I, p. 331—335.
23. Cf. Jac. I, 23.

p. 12:
22. Cod.: parte persecuta.
26. quin; sic cod.
27. Cod.: est rapina.
31. Cod.: amovenda.
35. Cod.: iniusticia.
35, 36. Cod.: si fuerit.
36. In marg.: Clerus.
---
28. De Civili Dominio, lib. I, p. 289.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 8: Ve vobis scribe et Pharisei, yppocrite, qui similes estis sepulcris dealbat.s que a foris apparent hominibus, intus autem plene sunt omni spurcicia, Sic et vos appa- | retis quidem hominibus iusti, intus autem pleni estis ypocrisi et inquitate. | parietem dealbatum. | genimina vipperarum. | predicate evangelium omni creature.
p. 9: ad oves que perierant domus Israel, | primo jidei domesticis providere | Secundum opera, | Confusio et impossibilitacio sequitur aliquando. | Cuilibet subvenire debet homo quomodo. | Obiecciones injidelium quare non convertuntur ad Jidem. | Predicatur despeccio lemporalium.
p. 10: ekiamus primo trabem de oculis nostris et tunc sumus dispositi festucam de oculo fraterno excipere: | expellere gentiles intrare ecclesiam. | Artandus Christianus.
p. 11: Serri qui fideles habent dominos non contempnant, quia confratres sunt. | Sic est voluntas Dei ut obmutescere fa- | ciatis inprudencium hominum ignoranciam | libertas ecclesie est le.x perfecte liberlatis. | Modi emendandi clerum abutentem;
p. 12: Thomas martyrium propler iniustam ablacionem passus est. | est rapina.
```

---

## Chunk 02-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-02-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-02-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "12.16–16.33"
divisions: "cap. 2 (heading 'CAPITULUM SECUNDUM.' at 8.0); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1179 words; 1179 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n19–n23 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 2, part 2: [TITLE]

## ¶1 · 12.16–13.10

> [p. 12] Quod si quarto maneant obstinati, nolentes propter affeccionem ad civile dominium submittere se ordinacioni talis consilii sed ad magnam perturbacionem regni et eius depauperacionem expetere curas alienas, communicacio cum ipsis tamquam cum inimicis ecclesie debet penitus interdici. Quod si obicitur consilium regni posse subverti et partem cleri persecutam habere iusticiam, sicut patuit in martirio sancti Thome, ubi necesse est ad ecclesiam magis autenticam appellare, dicitur quod causa persecucionis huiusmodi et modus persequendi docent faciliter quin iuvamen exterum est petendum, cum nunquam ex rapina vel contencione temporalium, sed ex zelo servandi iusticiam fiet martir, ut dictum est XXXIX° capitulo de martyrio sancti Thome, ubi nec forma correpcionis fraterne servata fuit nec ablacio temporalium, sed iniusticia dominorum amovendo temporalia per se fuit causa martirii. Impedivit enim clerum regni a Dei ministerio peragendo; et quando casus talis evenit, tunc instar sancti Thome est auxilium Romani pontificis vel cuiuscunque alterius petentis et zelantis pro iusticia, sive fuerit secularis sive clericus, expetendum, et confiscacio temporalium tamquam bonorum representacionis minime [p. 13] sufferenda. Absit pro iniuria personali de bonis fortune quod iudicium exterum ad regni perturbacionem et caritatis ommissionem a Christi discipulo sit petenda, spiritualiter tamen tunica anime, scilicet bona virtutis et gracie, ex tollerancia talis iniurie accresceret danti pallium bonorum fortune, ut docet Veritas Matth. V. Unde si predicta fraterna correpcio fuisset quandocunque debuit observata, nunquam clerus Anglie contra rempublicam legem evangelicam cervicem tam indomitam erexisset.

[ENGLISH]

## ¶2 · 13.11–13.18

> [p. 13] Ex istis incidenter declaratur quid est communitatem habitualiter abuti diviciis; quando enim manet post correpcionem terciam obstinata, tunc est abusus habitualis temporalium, quia habitus avaricie excommunicacionem exigens induratus. Tempus autem induracionis huiusmodi limitat lex Anglie ad terminum, ut patet inferius capitulo quinto. Et patet quod ex lege correpcionis fraterne sequitur conclusio quam socius nititur impugnare.

[ENGLISH]

## ¶3 · 13.20–13.25

> [p. 13] Nec oportet clerum Anglie non zelantem voluptuose dominare civiliter ac hereditarie de dominis temporalibus quoad vite necessaria dubitare, cum beato Augustino Anglorum apostolo cum suis sociis ministratum est de vite necessariis a dominis infidelibus copiose, quanto magis ministraretur dignitas a populo tam fideli.

[ENGLISH]

## ¶4 · 13.26–14.9

> [p. 13] Unde diebus nostris audivi quendam de valencioribus dominis regni nostri monachis de sua fundacione concedere quod tot monachis quot sunt modo quoad omnia vite necessaria subductis curis seculi ministraret, eciam copiosius quam modo ministratum est cum prevaricacione et sollicitudine mundanorum, informatusque fuit per quendam virum ecclesiasticum hoc esse licitum, eo quod reipublice foret expediens et monachis medium ad observandum votum et regulam quam sollemniter sunt professi. Primum autem triplici via est ostensum, primo per hoc, quod in manu dominorum temporalium, quorum interest de causis civilibus se intromittere foret idem dominium longe fertilius. Secundo per hoc quod religiosi inmiscentes se seculo necessitati sunt ad [p. 14] dampnum reipublice tribus generibus hominum temporalia sua prodigaliter impertiri, scilicet discolis viris regni vacatis, canonicis et temporalibus dominis, qui eos potuerunt infestare. Istis quidem tribus funiculis nexus putridus temporalium virum nominetenus evangelicum est complexus. Tales quidem tres Antichristi discipuli dissipant scolam Christi. Tercio per hoc quod tam populi quam fructuum terre sterilitas subrepit in regno Anglie ex dominiis manu mortue mancipatis.

[ENGLISH]

## ¶5 · 14.10–15.3

> [p. 14] O quam sanctum et fertile foret regnum Anglie, si ut olim quelibet parrochialis ecclesia haberet unum sanctum rectorem cum sua familia residentem, quodlibet regni dominium haberet unum iustum dominum cum uxore et liberis cum proporcionali familia residentem; tunc enim non sterilescerent in Anglia tot terre arabiles nec rarescerent ex defectu yconomie tante caristie artificialium peccorum terre nascencium, sed regnum habundaret omni genere huiusmodi bonorum, adessentque servi atque artifices labori debito per civiles dominos mancipati. Nunc vero mercenarii civile dominium ecclesiasticorum indignantes, ymmo quodammodo naturaliter abhorrentes, hinc ociantur, tepentes disponuntur yconomice pro non suis, hinc furantur propter defectum supervisionis proprietarii domini civilis, et hinc discrasiantur in moribus et effrenes facti secundum omne genus lascivie vacando dissipant bona regni, ecclesiasticique ex parte sua innitentes secularibus utcunque nec non cultibus sumptuosis, dominique temporales ut excedant vulgus et clericos sunt in victu suo et ornatu nimium sumptuosi; et sic regnum patitur omniumque discrasiam multiplicem, cuius (si non fallor) clerus est causa precipua. Si enim ipsi verbo et opere docerent efficaciter legem Christi sicut ab olim, cessarent abusus huiusmodi; modo vero non debent maledici, qui declinant a mandatis Dei, sed excommunicantur in vertice qui declinant a mandatis vel decretis prepositi. Si autem civiles yconomi haberent temporalia ista in propriis, multiplicantes coniugia, liberos atque familias, ex quibus secundum Aristotelem [p. 15] elementis crescit respublica, tunc nimirum resultaret regnum in omnibus bonis suis uberius, que modo destruuntur in suis principiis.

[ENGLISH]

## ¶6 · 15.4–15.27

> [p. 15] Hec omnia mala eveniunt ex ordinacione prepostera, qua ecclesiastici fiunt proprietarii et qui contempnendo vivificarent ecclesiam, difformiter sunt activi. Unde non dubium si quelibet pars ecclesie secundum legem Christi staret in suis limitibus, constantissime staret regnum. Et patet quomodo reipublice expediret, quod temporalia ecclesie forent in manibus temporalium dominorum prodessetque presbiteris, eo quod tunc liberius possent contemplacioni et cultui divino intendere, que sursum sunt religiosius querere, et amplius merendo plus regno proficere; igitur illud quod sic foret utrique parti expediens foret valde legittimum, quia legi terre consonum. Nec obstaret ex parte cleri nisi affeccio proprietarie dominandi, quia illud quod obiciunt quod temporalia post mortem unius domini vel post eius benivolenciam religiosis deficerent, ideo oportet quod habeant elemosinas eis proprietarie perpetuo assignatas, hoc (inquam) contradicit fidei ac spei in Christo, modificante solicitudinem irreligiosam circa temporalia contra evangelicam veritatem que precepit suis discipulis non sollicitari in crastinum circa temporalia; multo minus ergo sollicitarentur circa hereditatem ac civilitatem perpetuo fundandam in terris. Sed iuxta doctrinam Apostoli Hebr. XIII, 14, celestem inquirerent.

[ENGLISH]

## ¶7 · 15.28–16.2

> [p. 15] Hec sentencia licet a quibusdam doctoribus sit derisa, et ab aliis verberata, dicendo quod sum liber inferni, a nullo tamen efficaciter est inpugnata; nec mirum de primo, eo quod Luc. XVI, 14, post conformem sentenciam de abdicacione temporalium a domino predicata, sic scribitur: Audierunt autem hec omnia Pharisei qui avari erant et deridebant eum. Et quoad secundum, deficiente Phariseis evidencia Christi miraculum inpugnandi, conviciando [p. 16] dixerunt quia in Belzebub principe demoniorum eicit demonia.

[ENGLISH]

## ¶8 · 16.3–16.17

> [p. 16] Ex istis colligitur talis racio: reges, principes et omnes domini temporales tenentur ad fraternam correpcionem assistente circumstancia correpcionem huiusmodi requirente; sed potest esse quod clerus delinquat cum tali circumstancia, quod correpcio fraterna efficacissima foret temporalia quibus abutitur prudenter diripere; ergo potest esse quod domini temporales de lege Christi teneantur hoc facere. Nec valet dicere quod pape dispensacio privilegio vel exemplo hoc excludit, quia absit catholicum optare quod liceat Christi vicario per suas tradiciones statuere quod privet vel impediat practicam legis Christi ac dominos temporales presumpto huiusmodi statutis annuere. Non ergo licet homini quicquam eximere, sic ut quantumcunque peccaverit non liceat potenti ipsum corripere.

[ENGLISH]

## ¶9 · 16.18–16.33

> [p. 16] Ex istis patet responsio ad terciam evidenciam quam socius meus format: Quilibet, inquit, tenetur ex consilio Christi Luc. XVI, 9 facere amicos de mamona iniquitatis, ergo domini temporales non tenentur ab ecclesiasticis temporalia diripere sed augere, cum sint instrumenta virtutis et meriti, quibus ecclesiastici recipiunt dominos illos in eterna tabernacula post hanc vitam. Patet quod distribuendo hec temporalia clero indigno, ut sint eis causa petulancie et inobediencie legi Christi, est de temporalibus facere inimicos. Et hoc post hoc sencient effrenes ecclesiastici, licet in presenti senciant quandam palliatam pruriginem dominandi. Ex quo principio palam sequitur quod domini temporales in casu auferentes superhabundanciam temporalium a presbiteris et distribuentes pauperibus habebunt exhinc amicos perpetuos hos et illos.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 12:
22. Cod.: parte persecuta.
26. quin; sic cod.
27. Cod.: est rapina.
31. Cod.: amovenda.
35. Cod.: iniusticia.
35, 36. Cod.: si fuerit.
36. In marg.: Clerus.
---
28. De Civili Dominio, lib. I, p. 289.

p. 13:
1. In marg.: Iniuria personalis.
7. Si predicta in marg al. manu.
13. Cod.: obstinatum.
35. In marg.: 1.
38 In marg.: 2.
---
17. V. infra, p. 41.
26. Cf. app. II.

p. 14:
7. In marg.: 3.
15. In marg.: Terra sterilis fertilis fieret, quando et utinam (cod. istis, ita sit.
27. In marg.: utcunque.
32. Cod.: sicut deest.
36. Cod.: ycomi; correxit in marg. Rectius: yconomi.
---

p. 15:
4. Cod.: ordinacio prepostera.
7. Cod.: dubium sed.
8. sanctissime staret in textu; constantissime in marg.
12. prodessetque in marg. al. man.
15. In marg.: Foret valde.
21. modificante; cod.: modicitatem.
27. In marg.: Obicitur si in manu dominorum essent temporalia quid clero videtur, et solvitur.
---
24. Matth. VI, 34.
27. Hebr. XIII, 14 futurum inquirerent.

p. 16:
5 In marg.: Assistente circumstancia.
14. Recte: presumptis.
---
1. Marc. III, 22.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 12: Thomas martyrium propler iniustam ablacionem passus est. | est rapina.
p. 13: habitualiter abuti diviciis; | Habitualiter diviciis abuti quid sit bene nota. | Ab infidelibus ministraretur viris ecclesiasticis.
p. 14: Terra steri/is fertilis fieret, quando et utinam | istis, ita sil.
p. 15: temporalia post mortem unius domini vel post eius benivolenciam religiosis deficerent, ideo oportet quod habeant elemosinas | eis proprietarie perpetuo assignatas, | non sollicitari in crastinum | celestem inquirerent. | quod sum liber tnfernt, | Audierunt autem hec omnia Pharisei qui avari erant et deridebant eum. | Foret valde. | Obicilur si in manu dominorum essent temporalia quid clero videtur, et solvilur. | Deridetur sentencia doctorts et verberatur sicut et Christi.
p. 16: quia in Bel^ebub principe demoniorum eicit demonia. | tenetur ex consiho | facere amicos de mamona iniquitatis, | ergo domini temporales non tenentur ab ecclesiasticis temporalia diripere sed augere,
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01-a** (pp. 1–5): p. 4 *allegatum*
- **01-b** (pp. 5–8): none
- **02-a** (pp. 8–12): p. 11 *15—17*
- **02-b** (pp. 12–16): none
