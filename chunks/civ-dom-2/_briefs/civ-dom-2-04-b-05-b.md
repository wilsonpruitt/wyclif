# Translation brief: civ-dom-2 04-b–05-b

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-04-b.md chunks/civ-dom-2/wyc-civ-dom-2-04-c.md chunks/civ-dom-2/wyc-civ-dom-2-05-a.md chunks/civ-dom-2/wyc-civ-dom-2-05-b.md` once and fix what it reports.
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

## Glossary (the 1645 rows these chunks use; the full file is GLOSSARY.md)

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
| corpus Christi misticum | the mystical body of Christ | |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. |
| suffragari | to aid by intercession | The verb of *suffragia*. Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| matrix ecclesia | mother church | The local mother church (cathedral or metropolitan); a **C** note at the first occurrence in each chunk, to keep it apart from the church as *mater nostra*. |
| universitas fidelium | the whole body of the faithful | |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. |
| regalia | regality | The king's royal right. *Civ. dom.* I chs. 27–28: kingship as a polity (against the judges); same word (2026-11-24, wave 14). |
| forisfacere | commit forfeiture | With an object, "make forfeit" (*Quatt. sect.* 249.7, 249.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| hostia; hostia consecrata | host; consecrated host | |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| cognacio (Christi cum membris) | kinship | With those who do the Father's will (Matt 12:50; 314.21–22). |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| canoniste | canonists | Beside *decretiste* "decretists". |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| accepcio personarum | respect of persons | The Douay phrase. |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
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
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). (3 sites). |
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
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| ius patronatus | right of patronage | |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| beneficium ecclesiasticum | ecclesiastical benefice | |
| patronus | patron | Of a benefice. (13 sites). |
| gleba | glebe | (12 sites). |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| legalitas | legal standing | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| censura | censure | (4 sites). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| indulgencie | indulgences | |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). |
| redditus elemosinarii | revenues of alms | As *redditus* "revenues" (§C *proventus* row). |
| religiosi | the religious | Members of the orders. |
| claustrales | cloisterers | |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| curia romana | the Roman curia | |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| locus a maiori | the topic from the greater | The dialectical topic; for *a simili* see "the topic from likeness" (2026-09-28 row). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| contribules | countrymen | Lev. 25:17 (DR). |
| privilegiandus | the one to be privileged | |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| donatorius | donee | The recipient of a *donacio*. |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| vendicacio | claim | |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| adiacencia (civilis) | attachment; *adiacens sibi civiliter* attached to him civilly | Goods lying beside a man by civil title, outside him. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| sompnus / sompnium | sleep / dream | Kept apart. |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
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
| architectorius (potestas) | architectonic (power) | Poole suspects autocraticam. |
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
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| locus a simili | the topic from likeness | Wyclif's jibe *a simiali similitudine*: "from apish likeness". (6 sites). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| contingens ad utrumlibet | contingent either way | T. p. 364. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| propositio copulativa / disiunctiva | conjunction / disjunction | Not "copulative proposition" (T. p. 365). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. |
| ingratitudo | ingratitude | Toward a person. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| compossibilis | compossible | |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| verificari (de) | be true (of) | The logicians' sense; not "verified" (modern "checked"). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| sancti | the saints | The fathers. |
| copulative (adv.) | conjunctively | |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| minoracio | lowering | |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| omagium | homage | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| universitas creaturarum | the totality of creatures | |
| pars discretiva | discrete part | |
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
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. |
| Donum | the Gift | The Holy Spirit. |
| passionatus | subject to passion | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| accidentatus | subject to accidents | |
| mobilis / mobilitas | movable / movability | Of Christ's humanity (ch. 7). |
| passibilis | passible | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. |
| immobilis / immobilitas | immovable / immovability | |
| res racionis | thing of reason | |
| universitas creata | the created totality | Beside *universitas creaturarum*. |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| forma substancialis | substantial form | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
| accidens | accident | The category; *accidit* "befalls". |
| habitacio | habitation | |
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
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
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
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| peticio (principii) / petitur | begging [of the question] / is begged | |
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
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| accidens sine subiecto | accident without a subject | |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| substancia | substance | Beside *substancia prima / secunda*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| insensibiliter | imperceptibly | Beside *insensibilis*; the opposite of *sensibiliter* "perceptibly". |
| locus a maiori | the topic from the greater | The dialectical topic. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. |
| accidentalitas | accidentality | Beside *substancialitas*. |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. |
| fantasiare | fancy | The verb beside *fantasia* "imagination". |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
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

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| insensibilis | imperceptible; of a thing that cannot feel, without sensation | Two senses by referent: what cannot be perceived / what cannot perceive (*lapis insensibilis*, *Dial.* 56.3). Kept visibly paired with *sensibilis*. |
| affectare | to desire | Kept apart from *affeccio*, affection. |
| ingratus | displeasing (to God) | *Ingratus deo*: unpleasing to God. "Ungrateful" only where a person is ungrateful to someone. |
| gratus | pleasing (to God) | The pair of *ingratus*: in grace, pleasing to God. "Grateful" only where a person is grateful to someone. |
| villicus | steward | Douay–Rheims word in Luke 16:1–2, which Wyclif cites; kept apart from ballivus (bailiff) and custos (custodian). |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. |
| vinculum (civile / ewangelicum) | bond | the third of Wyclif's marks distinguishing civil from evangelical lordship (title, office, bond). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. |
| portancitas | burden-bearing | non-classical; the ass and camel figure. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. |
| animacio | animation | the giving of animal life in generation. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| policia iudicialis / regalis | the judicial polity / the regal polity | the two polities of chs. 26–28, rule by judges against rule by kings; adjective kept literal so the pair reads as one. |
| regalia (as a polity) | regality, with a C note: kingship as a form of rule | the ruled row is the king's royal right (De eccl.); here the kingly polity set against the aristocratica, so a sense line may be wanted. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. |
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. |
| connexio (amoris) | attachment | the bond of the affections, not the ruled logical conditional. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| iocale (Dei) | jewel | the office as God's jewel. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| filii populi | sons of the people | children born out of wedlock in English law. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| heredes quoad corpus | heirs as to the body | the fee-tail formula, set by Wyclif against inhabiles quoad Deum. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| carta | charter | the instrument of grant, beside elemosina cartalis (charter alms). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| malediccio / maledicere | curse / to curse | Wyclif's second sense of excommunication (precans malediccionem); Ps. 108:28 Douay curse. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| excipere (bona fortune) | take out | the lord takes the goods off the ecclesiastic; not except or receive. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. |
| oblacio / oblaciones | oblation(s) | paired with decime throughout; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| detencio (decimarum, temporalium) | detention | withholding of tithes due; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| nobilis / marca (coins) | noble / mark | a mark is two nobles; C note 43-c n. 3; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| codex, codices (nostri correcti) | copy, copies | Augustine's mendosum codicem and Wyclif's corrected codices; "manuscript" would anachronize. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| collacio (Scripturarum) | comparison | the comparing of texts; neither sense of the CONTEXTUAL row (conferral / collection). |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. |
| locus ab auctoritate | the topic from authority | beside the other locus rows; locus alone (441.24, 441.25) the topic. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| prestare (Rom. 13:6, argued) | lend, Latin kept | as the 1 Tim. 6:17 ruling: Douay pay inside the quoted verse, lend where Wyclif argues from the word. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| honor vicarius | vicarial honour | after potestas vicaria. |
| bone fidei possessor | possessor in good faith | the lawyers' term; kept apart from possessio as such. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| conneccio (of offices) | conjunction | the joining of clerical and lay office in one man; the rows connexio attachment and conditional do not fit. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| architectonice | architectonically | adverb beside architectorius (potestas). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| claustraliter | in the cloister | adverb of claustrales. |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. |
| exacciones (plural) | exactions | what is levied, beside census; the exaccio row (exacting) names the act. |
| census | tax | tribute paid to rulers, beside tributum tribute (Matt. 17). |
| manerium | manor | kept apart from maneries kind. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| patronatus | patronage | the thing held, beside ius patronatus (right of patronage). |
| castrum spirituale | spiritual castle | the parish in the kingdom's defence. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| tenere in capite | hold in chief | tenure in chief; the king as the pope's tenant. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| lex papalis | the papal law | set against the law of Christ as a third law. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| dotator | endower | the agent of dotacio endowment. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. |
| professio | profession | the vow of an order, recurring through the book. |
| obligacio (of an order) | obligation | what distinguishes the orders in species. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| strictitudo | strictness | the founders' particular austerities. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| comitiva | company | the honest company an alleged apostate keeps. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| capellania papalis | papal chaplaincy | the exemption friars bought. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| religio communis | the common religion | Christ's religion against the private religions. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| fratrifactus | the man made a friar | the pair of fratrifactor. |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| pater spiritualis | spiritual father | ACD pater familias. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| expergefacere | awaken | the accidents awaken the soul to consider the sign. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| ecclesie extere | foreign churches | presumably the alien priories (note). |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside the a simili row (locus a simili). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| rima (rime doctorum) | chinks | the doctors' weak places, palliantur; rhymes possible (C note). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. |
| separabilitas | separability | of an accident from its subject. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| unicordes | of one heart | the adversaries' disagreement on what bread names. |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| locus (physical); locatum | place; located thing | Aristotle's place, kept apart from the topic rows (locus a simili etc.). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| illibertas | unfreedom | the noun beside illibertare (rob of liberty). |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| solucio declarativa | declarative solution | beside the solucio row (resolution). |
| verificacio | being true | the noun beside verificari be true (of). |
| suffragium (spirituale) | spiritual suffrage | the church's suffragia, not the aid of the suffragium row. |
| undena / undenarius | an eleven / the eleven | the eleven witnesses of each millennium, beside the duodena row. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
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
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. |
| codices (beside habitus corporales, ritus sensibiles) | books | the codex row (copy, copies) is ruled for copies of a text; here the orders' written rules and books, signs of religion by accident; CONTEXTUAL row or a second sense. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| firmarius | farmer | one who holds land at farm, among those who owe human debts. |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| experimentatores | those who try them | those who make trial of the private orders; no row. |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| curiales | courtiers | the pope's household in Bernard; no row. |
| connexio virtutum | the connection of the virtues | the scholastic doctrine; neither connexio row (logical conditional; attachment of the affections) fits. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| pericio | trial | uncommon; Latin doubt in the note. |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| status innocencie | the state of innocence | recurring; untagged. |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. |
| detencio (tributi) | detention | tagged under the existing row; withholding. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. |
| claustralis (singular noun) | cloisterer | beside the claustrales row. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| equivocaciones paupertatum | equivocations of poverties | plural kept: the senses of the word. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| paupertas habitualis | habitual poverty | the five degrees. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| paupertas vie | the poverty of the way | poverty in the state of wayfaring, against perfect poverty in patria; via/patria rows. |
| strictitudo (penalis) | strictness | already ruled as strictitudo usus strictness of use; extend to strictitudo alone. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| infringibilis | unbreakable | of scripture; no row. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| pure clericus | purely a cleric | the defining adverb of the chapter. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| vestibilia | things to wear | no row. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| lex politica | the politic law | adjective of the politici row; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| cassacio | quashing | cassacio elacionis, the quashing of the disciples' elation; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| demonstracio potissima | the most perfect demonstration | the schools' strictest demonstration (of a geometrical conclusion); G note; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| vesania | madness | vivendo in vesania, of the cleric who deserts poverty; no row. |
| coniuges (in Clement's letter) | spouses | the community of spouses in the canon Dilectissimis; no row. |
| ingratus (of God) | ungracious | Deus ingratus et inprovidus; the ingratus row (displeasing to God) cannot stand with God as subject; G note. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| locus a minori | the topic from the lesser | beside the a maiori vel pari row; no row. |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| prestatarius | borrower (under the prestarius row) | tanquam Dei prestatarius; a longer form of prestarius; tagged prestarius. |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| pro nitente ad temporalia | for one straining after temporal goods | so printed; the editor queries prompte. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| philosophia politica | politic philosophy | beside politici politic men. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| caristia | dearth | against fertilitas and copia. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| donatum | the thing bestowed | the participle of donare; kept apart from donarium gift. |
| donator | bestower | the giver, from donare bestow; beside donatorius donee and dotator endower. |
| rite (adverb) | duly | Wyclif argues from each rite in the Institutes; beside ritus rite. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. |
| honestas (clericorum) | decency | the seemliness required of clerics; no row. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. |
| prestacio; prestitor; prestitum | lending; lender; the thing lent | the family of the prestare row. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| locus a sufficienti similitudine | the topic from sufficient likeness | beside locus a minori. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| status medius clericalis | the middle clerical state | between innocence and blessedness. |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| tiriaca | theriac | the medieval antidote; a medical word kept as such. |
| castrimargia | gluttony of the belly | Greek gastrimargia, kept apart from gula (gluttony) in the same sentence. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| pro modo | for the present | modo, now; not by measure. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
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
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. |
| datum (divinum) | gift | God's gift against the potentate's approval. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. |
| perfeccio regalia | regal perfection | Christ's kingly perfection, beside the regalia row (regality). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| separabilia | separable things | goods that can be parted from their holder. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| regaliter | royally | adverb beside the regalia row; the argument claims more than civiliter. |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. |
| luxuria | lechery | set against avaricia throughout ¶¶6–9. |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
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
| indisponere | indispose | civil lordship unfits the cleric for the offices of Jer. 1:10. |
| tutela | protection | gladius extrinsecus ad tutelam. |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| suffragatores | supporters | Augustine; not the suffragium rows. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| cum paribus | other things being equal | the cum istis paribus row without istis. |
| firma | farm | the fixed rent (editor's foot, Stubbs); beside the firmarius row. |
| gens sine capite / magna comitiva | a nation without a head / the great company | the routier bands; comitiva has its row. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| baro / comes | baron / earl | civil dignities; comes is earl here, not count or companion. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| socius (cuius est socius) | fellow | the socii row is Wyclif's colleagues in the schools. |
| bestialitas | bestiality | the counterpart of heroic virtue in Eth. VII.1; untagged. |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| iurista | jurist | beside legista legist and decretista; one word each. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| patrocinium | protection | Hugh's protection owed by the royal power in return for service. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| collacio decima | the tenth collation | the Libri feudorum as the tenth collatio of the Authenticum; distinct from the collacio rows. |
| induicio / hospitacio | clothing / lodging | the corporal works of covering. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). |
| ceteris paribus | other things being equal | the rows hold cum paribus / cum istis paribus only. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| insensitas | insensibility | spiritual numbness of the consenting patron. |
| milites sive comites | knights or companions | Bede's thegns and gesiths; milites by its row. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| votum sensibile / insensibile | perceptible / imperceptible vow | by the sensibilis / insensibilis rows. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| venialitas | veniality | abstract beside peccatum veniale. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| conneccio (Gregory, of the wicked) | union | the conneccio row (of offices, conjunction) does not fit. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| studium / industria (peccare ex) | of set purpose / on purpose | Gregory's third way of sinning; Douay on purpose at Job 34:27. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| gravedo (peccati) | gravity | of hearts and bodies, weight tending down, "heaviness" (*Sept. don.* 219.4, C note); with gravis graver; of a person (24-m 558.37) weightier, C note. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. |
| donatorie | by way of bestowal | debitor donatorie; the donare family. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| subiectari | have its subject (in) | the verb of subiectum. |
| convertibilitas | convertibility | against priority quoad causam. |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| gula | gluttony | capital sin; castrimargia keeps gluttony of the belly. |
| luxuria spiritualis | spiritual lechery | the soul's fornication with the devil; under the luxuria row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| indisposicio quintuplex | fivefold unfitness | under the indisposicio row. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| concupiscibilis | the concupiscible [power] | faculty psychology. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| mereri | merit | no row beside demereri. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| dimittere (peccata) | forgive | kept apart from remittere remit. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| pure homo | mere man | as pure clericus purely a cleric. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| executores (testamenti) | executors | no row. |
| legata / legare | legacies / bequeath | no row. |
| purgatorium | purgatory | no row. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| suffragator | intercessor | the one who aids by intercession (verb row suffragari); the suffragatores row (supporters) is Augustine's political sense. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| carnalis copula (clericorum) | carnal union | the marriage of clerics (19-b); no row. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| decime, quindene (granted to the king) | tenths, fifteenths | royal taxes; the decime row has tithes. |
| confrater (of a king and his subjects, 1 Tim. 6:2) | fellow brother (plural fellow brethren) | the confratres row's confrere is for one order or the schools. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| manus mortua | the dead hand | mortmain; the note gives the legal word. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| suspensive | by hanging | or by suspension; C note. |
| concutere (clergy) | do grave violence to | Douay's word at Luke 3:14 turned against kings. |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| ius vicarium | the vicarial right | beside honor vicarius vicarial honour; the claim of the pope's place. |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| detinens | the one who withholds | withholder of what the pope claims, beside subtrahens 17.24. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| coniuracio | conspiracy | the third of the devil's meanders, in malo sub apparencia boni coniuracio. |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. |
| obieccior (deo) | more set against God | comparative of obiectus; sense uncertain. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| indisponere (se) | make oneself unfit | the vicar of Christ limed in the devil's net. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| coniugacio | coupling | the pairing of the horseleech's daughters; the earthly marriage to perpetual temporal goods, beside dotari and dotes. |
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
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| fornicacio spiritualis | spiritual fornication | the love of temporal goods brought in above Christ. |
| archidiaconus | archdeacon | the fourth torturer; punned on archidiabolus arch-devil. |
| amerciamentum | amercement | the noun, tagged under the amerciare row. |
| visitacio | visitation | the prelate's visitation of the parishes. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| patencia | plainness | the plainness of the danger; A potenciam. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| illiberare | rob of liberty | the verb beside the illibertare row (illibertans 164.3, illibertando 164.23); could be added to that row. |
| veritas connexionis | truth of connexion | the truth of a conditional law (if he changes his habit, he sins), on which the argument against statutes turns. |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| cancellaria | chancery | the king's chancery held by the archbishop; no row. |
| archidiabolus | arch-devil | pun on archidiaconus (AC so read); no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| strictitas | strictness | BC strictitudinem both times; render as the strictitudo row. |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. |
| confratres | confreres | the brethren of an order sharing suffrages; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| sacratores accidencium | hallowers of accidents | Wyclif's name for the priests of Baal; beside consecratores accidentis and the sacrare row. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| carnaliter | carnally | a mode adverb beside the ruled substancialiter and corporaliter; one word. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| graduare | grade (confer degrees) | beside the graduacio row; with sophista, baccalaureus, doctor. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| equivocantes | the equivocators | those who call the host bread only equivocally; beside equivoce and equivocacio. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| curator (domorum; curatoris officium) | curator | kept for the play with curatus; only curatores animarum has a row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| falsi fratres | false brethren | beside pseudofratres (false friars) in one list; 2 Cor. 11:26, Douay; G note. |
| infringibiliter | unbreakably | adverb of the infringibilis row. |
| fictus | feigned | of names and of love; one word keeps the echo. |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. |
| exhorbitare a | stray from | as in De blasphemia 73.2; no row. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| elemosinans populus | the people who give alms | verbal use, beside the noun elemosinans almsgiver. |
| patronus (of an order) | patron | the founder whom the order follows; third sense beside the benefice and the saint. |
| coniurator | conjurer | one who conjures by holy names; not coniuracio conspiracy. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| prenosticare | foretoken | of the habit as a sign of its wearer. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. |
| appetere | crave | kept apart from affectare desire. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| gradus amoris, gradus caritatis | degree of love, degree of charity | not rank. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| macula, maculose | spot, as spots | Douay at Jude 12, carried into the comment. |
| egestas | neediness | apart from paupertas poverty and inopia destitution. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| immunis, immunitas (a crimine) | free, freedom | not immunity. |
| opinans | he who holds the opinion | beside opinative as an opinion. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| professor (religionis) | the one who professes [a religion] | recurring formula obligans suum professorem; never professor; no row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| facilitare ad (observanciam) | make things easy for | the facilitare row with ad. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus culpabilis | blameworthy defect | under the culpabilis row. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| excellencius (includere) | more eminently | of degree, not praise. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| securissimus (status) | most secure | superlative under the securitas row. |
| claustralis (adjective, status claustralis) | of the cloister | adjective beside the noun rows. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| integer (satisfaccio, sacramentum) | entire | against parcialis partial. |
| a forciori | from the stronger | pair of a pari from the equal. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| acceptare (causam, personas) | accept | the respect-of-persons sense; the acceptare row is of a patron. |
| attemptare (ut fundamentum) | attempt | doubtful reading, T note. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| vicarie tenere | hold as vicar | the vicarie row (vicariously) would mislead of a kingdom held for its lord. |
| capitale crimen | capital crime | the crime of the head; capitalis has several rows. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| absolutoria potestas | the absolving power | beside absolucio; no row. |
| regularitas | regularity | opposite of irregularitas; no row. |
| rex pacificus | the peaceful king | taken as Christ; C note. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| relevamen; relevare | relief; relieve | set against onustare burden. |
| profectus (militancium) | progress | what torments Satan; no row. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| inhiacio | gaping (after) | of the pope and his priests after worldly desires. |
| exteri (of a papal citation) | outsiders | people of other lands; the row has those outside an order; C note. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| pars numeralis | numerical part | an aliquot part in ch. 3, any countable part in ch. 4; C note. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus misticum | mystical body | of any multitude of spirits; the row has only corpus Christi misticum. |
| corpus iuris | the body of law | the legists' phrase as a parallel; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| patronus instabilis | unstable patron | the pope; no row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| adversancia (singular) | opposition | the row has only the plural. |
| philomanticus | philomantic | adjective of the philomancia row. |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| retorquere (ad) | bend back to | reducing a claimed perfection to a moral disposition. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| suffragari (apostolus sanctis) | aid | not intercession; doubtful, C note. |
| obtentus (sub obtentu beatitudinis, premii) | for the obtaining of | the corpus varies (hope, prospect, for the sake of); pretext also possible; C note. |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| sortes | Socrates | the logicians' stock individual; G note. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| solucio, resolucio (ordinum) | dissolving, resolution | of the orders into the one Christian order; not the resolving of an argument. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| compassibilis | compatible | of the two religions that can stand together; set against contrarie and repugnat. |
| inclusio (religiosorum) | shutting-up | with includi, be shut up; kept apart from inclaustracio. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| diminutus | diminished | of the founders' religion beside Christ's; no row. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| sub obtentu (beatitudinis) | for the obtaining of | against sub obtentu, under the pretext of, 575.17; C note. |
| precipuus hostis | leading enemy | by the precipui sacerdotes row. |
| vicarius (Satan's) | vicar | the pope as vicar of Satan; the vicarius rows are of God and Christ. |
| mendaciter | lyingly | no row. |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| licenciare | to license | verb of the licencia row. |
| pater mendacii | father of lies | John 8:44; no row. |
| comparere, comparicio | appear, appearance | answering a summons in person. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| eleccio (summi pontificis) | choice | the choosing of Christ, playing on papal election; C note 04 n. 3. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| invehitur (impersonal) | it is inveighed | opens the second and third objections; here the invective is Antichrist's; C note 07 n. 1. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| spiritus dyabolus | spirit devil | against dyabolus incarnatus. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| coniurare (tales dyabolicos) | conjure | verb of the coniurator row. |
| stercora temporalium | the dung of temporal goods | Phil. 3:8; as in Fund. sect. and Apost. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. |
| securare | assure | verb beside securus secure; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| quaternarius mendax | this lying four | the four sects as one; the quaternarius row extended from number exegesis. |
| gravedo (pene) | heaviness | of penalty, not of sin; the row allows both. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| exteri | outsiders | those outside the order who defend it; T note. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| prioratus | priorate | the office of prior; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| sub non gradu | below any degree | literally under no degree; C note. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| coniuracio (dyaboli, armorum) | conjuration | with coniurator conjurer, against the coniuracio conspiracy row; untagged; C note. |
| sopitus | laid to rest | of Christ's works; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| onerosus, onerare, onustacio | burdensome, burden, burdening | beside the onustas and onus ecclesie rows. |
| securitas hereditaria | hereditary security | of perpetual endowment against the title of alms. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| monachus | monk | the second sect; no row. |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. |
| forisfacere (transitive) | make forfeit | with an object and a dative of the lord; the row has commit forfeiture. |
| opera viva, vivacia | living works | against dead signs; no row. |
| hospicium (of friars) | lodging | the friars' house as seen by those who flock to it; no row. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| subducere (tradiciones) | withhold | except from a submission; no row. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| collacio (ordinum) | conferral | by the collacio row; dacio ordinis is giving of orders. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| coniuracio (with the holy name) | conjuring | beside the coniurator conjurer row; not the coniuracio conspiracy row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| studium generale | general school | a university; tagged studium; Euch.–Eccl. 05-a had general studies in an etymology. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| ingratus (Christ's soul, to God) | ungrateful | by the exception in the ingratus row; note 6. |
| purgacio, expurgare | purging, purge | of a sect; no row. |
| Hospitalaria (nomen) | the name of the Hospital | the abstract, with a hint of hospitality; note. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| patronissa | patroness | no row. |
| brachium militare | the military arm | beside brachium seculare. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| coniunccio (planetarum) | conjunction | astronomical; no row; C note, not eclipse. |
| manus viva | the living hand | pair of manus mortua the dead hand. |
| satisfaccionem restituere | restore satisfaction | to king and kingdom; by the satisfaccio row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| capacitas (hominum) | capacity | all that a man can do for God; no row. |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| clemencia (trinitatis, sancti spiritus) | clemency | kept apart from misericordia mercy and pietas piety. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| philomancia | philomancy | love-magic (*De contrarietate duorum dominorum* ch. 2, *Pol. Works* II, 700); beside nigromancia necromancy. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| cognatorum coniugacio, coniugium | marrying, marriage of kindred | the coniugacio row has coupling, for the horseleech's daughters. |
| dispensare cum | dispense with | verb of the dispensacio row. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| beneficencia | beneficence | love shown in a sign. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| facere fidem | produce faith | carry conviction; C note. |
| invehere contra | inveigh against | as in De ordinatione fratrum. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| eleccio (presumpta) | presumptuous choice | under the eleccio (ceca) row; C note. |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| elemosinaria libertas | freedom in almsgiving | liberality possible; C note; no row. |
| oneracio, onerosus | burdening, burdensome (Douay chargeable, burthensome inside 2 Cor. 11:9) | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| producere (a syllable) | lengthen | prosody; no row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| iuratores | swearers | those who take God's name superfluously; no row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. |
| suscitator (bellorum) | stirrer up | no row. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| abbacia | abbey | no row. |
| fantastice | fancifully | adverb; the fantasticus row (imaginary, phantastic) has none. |
| inveccio; invehere | invective; inveigh | the critics' speech against the orders; keeps the pair of noun and verb. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| integrare; integritas (ecclesie) | make whole; wholeness | the three-part church. |
| vinculatus | bound | of the married man, 1 Cor. 7:27 alligatus; C note. |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| conversacio | manner of life | "conversation". |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| elemosina cartalis | charter alms | Alms granted by charter. |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". |
| cognoscere super | take cognizance of | Legal sense. |
| ablatarius | the one from whom it is taken | Beside *ablacio* "taking-away". |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| potencia absoluta | absolute power | |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| collacio | CONTEXTUAL: conferral / collection | "Collection" in *collacio proprietatum* (the personal properties gathered, *Incarn.* 129.31; coordinator 2026-10-22). Of a gift or endowment "conferral"; paired with *ablacio* "taking-away". |
| amerciare; multacio | amerce; fine | Legal terms. |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| argumentum ad hominem | argument to the man | |
| habitus fidei | habit of faith | |
| pars quantitativa | quantitative part | |
| species specialissima | most special species | |
| unum per accidens | one by accident | |
| legiste | legists | Civil lawyers. |
| persona successiva | successive person | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| equivoce | equivocally | |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| deputacio | deputation | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| indisposicio | unfitness | Noun of *indispositus*. |
| locus evidencie | topic of evidence | *locus* = dialectical topic (cf. *locus a maiori*); not "place". |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| pars integralis | integral part | |
| res sacramenti | reality of the sacrament | |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| exequie | exequies | |
| liga | league | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| indulgere | to indulge | The etymology (*inde* + *algere*) turns on the verb. |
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
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| auctoritas | authority | |
| archivicarius | archvicar | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| officiarii | officers | |
| religiositas | religiousness | |
| primogenitura | primogeniture | |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| maneries | kind | |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| fantasia | imagination | The faculty (scholastic *phantasia*). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). |
| impertinens; impertinencia | irrelevant; irrelevance | |
| eleccio equivoca | equivocal election | Ch. 8's two elections (God's and men's). |
| connexio | conditional (proposition) | Logic: the "if … then" proposition. |
| Cestrensis | the Chester [chronicler] | Ranulf Higden, *Polychronicon* (S note at first occurrence in a chunk). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| fantasticus | CONTEXTUAL: imaginary / phantastic (of the faculty) | Cf. *fantasia* "imagination". "Phantastic" where it names the power (*estimative fantastice … organice*, *Euch.* 208.27, coordinator 2026-11-07). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| media (of an argument) | middle terms | |
| policia | polity | |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| potestas vicaria | vicarial power | |
| locus a simili | the topic from likeness | Dialectical topic. |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| equivocacio | equivocation | |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. |
| preponderancia; dispensacio | preponderance; dispensation | |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| episcopus Nullatensis | a bishop "of Nowhere" | |
| demereri | to demerit | |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| vita suffraganea | the suffragan life | |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. |
| patronus (a saint) | patron | A second sense beside the benefice row; untagged. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| capitalis eleccio | the chapter's election | |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| illibertare | rob of liberty | |
| provisio (papal) | provision | |
| decimacio | tithing | |
| decimantes | tithe-payers | |
| gravandi | those to be charged | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| papatus; racio papatus | papacy; the nature of the papacy | |
| dicere (logical use) | signify | Of a term or name. |
| specularis prudencia | the prudence of a watchman | |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| suadere | make the case | To persuade, not to prove. |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| recitare | recite | To report, rehearse. |
| cognacio (family) | kindred | Seth's line apart from Cain's; kept apart from *cognacio* "kinship" (with Christ). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| rima | chink | Wyclif's figure for a loophole. |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. |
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
| verbum substandi | the verb of being | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| affectus | affection | Set against *intellectus*. |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). |
| absolvere; absolucio | absolve; absolution | |
| obiectus (noun) | objection | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. |

---

## Chunk 04-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-04-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-04-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "30.30–34.28"
divisions: "cap. 4 (heading 'CAPITULUM QUARTUM.' at 26.0); part 2 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1036 words; 1035 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n37–n41 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 4, part 2: [TITLE]

## ¶1 · 30.30–31.12

> [p. 30] Cum ergo secundum Augustinum in De Bono Virginitatis cognacio nostra spiritualis est carnali prestancior, ac bona ecclesie debent potissime esse cuilibet christiano communia, eo quod sunt specialiter bona pauperum, videtur quod tradicio Phariseica esset negare temporalium relevamen pauperibus parentibus spiritualibus, clerici possessionati in egestate positis pretextu appropriacionis, mortificacionis, consecracionis vel devocionis [p. 31] facte ecclesie. Non ergo dicat ecclesiaticus habundans diviciis egeno Christi discipulo spiritualiter gignenti ecclesiam, tamquam parens ecclesie: bona que ego occupo, sunt bona ecclesie, ideo sacrilegium foret hec tibi tribuere, sed confideret cum beato Bernhardo quod hec omnia bona sunt pauperum, et sic prudentissime dantur ecclesie, dum capta a clero bona Domini consumente dantur pauperibus qui vere sunt Christi ecclesia. Sed si verbaliter maledicens parentibus carnalibus ex lege Exod. XXI, 17, debet mori, quanto magis contra legem Christi in facto maledicens parentibus spiritualibus spiritualiter debet mori.

[ENGLISH]

## ¶2 · 31.13–31.21

> [p. 31] Et ex ista doctrina Christi que precipit suis discipulis habere omnia communia, potest secularis convincere quomodo bona possessionatorum non timendo vocatum sacrilegium potest pauperibus meritorie ministrare. Quoad martiriologium sanctorum in causa dotacionis ecclesie cum socius cece sompniat fantastice in communi et non iugiter vel particulariter exprimit hoc in facto, sufficit consulere quod non credat huiusmodi fantasmata simulata.

[ENGLISH]

## ¶3 · 31.22–31.26

> [p. 31] Secundo vero obicit frater meus per locum a simili, retorquendo exemplum quod posui in me ipsum: Si, inquit, foret clausula secularem excipere spinas diviciarum putrescencium de pedibus Pharisei, per idem peccatum spinas huiusmodi recipere in se ipsum.

[ENGLISH]

## ¶4 · 31.27–32.15

> [p. 31] Sed socius meus nimis sepe arguit per locum a simili sine fundacione sufficientis similitudinis. Constat quidem quod in corpore Christi mistico quod est militans ecclesia temporales domini racione vite active comparantur manibus, et speculativi similantur oculis qui debent esse nudi diviciis et ex fervore caritatis ac alienacione a carnalibus instar oculorum nunquam frigescere et more speculatorum pericula ecclesie ac comoda providere. Ideo Ezech. III, 17 dicitur: Speculatorem dedi te domui Israel. Sicut non sequitur: homo debet manibus spinas colligere et sepelire, ergo per idem et oculis: sic non [p. 32] sequitur: Ecclesia debet sibi providere de temporalibus secundum active viventes, ergo per idem secundum clericos contemplantes. Et sicut spina nichil activis oculis nocet, illis qui manibus vel pedibus non urerent, sic occupacio circa temporalia vel culpa macularum gravaret clericis qua excusacione obligacionis et ignorancie laycos non ligaret. Advertendum insuper quod non sequitur: Clericus vel laycus habet divicias, ergo affeccionem diviciis corumpentem, quia rex secularis David edocuit: divicie si affluant, nolite cor apponere Psalm. LXI, 11. Ideo miranda connexio quam frater meus invehit: Si domini temporales capiunt temporalia a clericis eis abutentibus, ergo per idem inordinate ponunt ea in suis affectibus; satis est quod prudenter sepiant eis vineam domini, ministrando ipsa egentibus.

[ENGLISH]

## ¶5 · 32.17–33.17

> [p. 32] Sed eciam defectus huius loci a simili fecit fratrem meum ad tantum desipere quod asserit non licere clerico de gradu exilioris beneficii ad alciorem ascendere. Et format ad hoc talem evidenciam que (ut asserit) movet ipsum: Matrimonium, inquit, carnale per mutuum consensum inter personas capaces legitime contractum nunquam dissolvitur ipsis viventibus; ergo, inquit, per locum a maiori spiritualis contractus legitimus inter curatum et ecclesiam nunquam legittime dissolvitur ipsis viventibus. Peccat quidem hec racio mortaliter in argumento, cum Christus fornicacionem excipiat, peccat eciam in fide sacramenti matrimonii ineundi perpetuo inter sponsos; non sic autem inter curatum et suam ecclesiam. Ideo iste locus a simili ad tantum desipit, ac si argueret quod curatus teneretur suis ovibus solvere debitum carnalis copule et ex suis ovibus carnaliter procreare. Insuper attendamus quo tendat ista vesania; nititur enim inpugnare omnem ascensum Romanorum pontificum sanctorum, ab officio abbatis, prioris vel inferioris episcopi ad papatum, ymmo omnem translacionem pontificis vel prelatis ab una cura [p. 33] in aliam; quod noverunt legentes sanctorum cronicas et specialiter deposiciones, translaciones, prestolaciones abbatum, pontificum et paparum nimis prosumptuose impugnare facta ecclesie. Unde si ista racio movere debeat fratrem meum, nunquam a tanto deseruisset claustrum suum Ybernie, vagando, non dico contra professionem, per patrias, ut ad gradum perveniat alciorem. Quod si dicat secundum intencionem rectam subducta avaricia et non aliter hoc licere: revera, nec aliter licet visitare abbaciam, aliquem dignitatis gradum appetere, intrare religionem vel aliquid operari. Unum rite deserens beneficium exilius pro beneficio pinguiori remanet forcius copulatus utrique ecclesie vinculo caritatis et ex vi communionis plus eis ac ecclesie universali proficiens, quam si ceteris paribus in ecclesia magis paupere resideret. Aliter enim non liceret resignare vel commutare beneficium propter fictum matrimonium.

[ENGLISH]

## ¶6 · 33.18–33.24

> [p. 33] Ultimo magis efficaciter arguit per locum: Si, inquit, sequatur: Si Deus est, ergo domini temporales possunt meritorie auferre ab ecclesiasticis bona sua; per eadem media sequitur: Si deus est, tunc viri ecclesiastici possunt meritorie a dominis temporalibus auferre bona sua; et indubie hec evidencia valet totum praevaricantem undenarium supradictum.

[ENGLISH]

## ¶7 · 33.25–34.21

> [p. 33] Conceditur ergo quod dicta conclusio necessaria sequitur ostensive. Et utinam sic arguentes, sicut pars eis adversa, palam descenderent ad medullam. Declaratur dicta conclusio per effectum: Nam dominus papa Clemens V. (ut recitat libro VII De Jure Jurando) principatum Romanum a Grecis transtulit in Henricum, rege Sicilie deiecto, et sic remanet imperium usque hodie secundum formam eleccionis inextricabilis cum Germanis. Sic et dominus Innocencius III. dominium Anglie et Ybernie contulit regi Johanni, reddendo sibi annuatim septingentas marcas pro Anglia et ducentas [p. 34] pro Hibernia, ut meminit Cestrensis in suo Policronico libro VI, septimo capitulo. Et Urbanus V. nostris temporibus transtulit (quantum in ipso fuit) regnum Hyspanie in Henricum Bastardum, auferendo ipsum a Petro, legittimo rege eius, ut dicitur. Quem dominus Bastardus postmodum prodire regulavit. Et sic de multis regnorum dominiorum christianitatis translacionibus, quas Romanus pontifex vendicat se posse facere ex iure successionis vicarie sancti Petri. Utrum autem hoc fecerit propter personarum affeccionem vel propter suorum complicum confederacionem ad suum dominium civile suscipiendum, vel propter abutencium temporalium correpcionem, non est meum discutere; sed scio quod quolibet istorum trium modorum. Et tercio modo hoc legittime poterit attemptare; quando enim persona ecclesie ut papa, imperator, rex, episcopus vel dominus temporalis patenter cadit in heresim, debet tota ecclesia secundum exhortacionem cleri atque consilium insurgere contra ipsum, auferre ab eo tam bona nature quam bona fortune, tamquam iniusto detentore, reipublice corruptore et Dei ac proximi proditore.

[ENGLISH]

## ¶8 · 34.22–34.28

> [p. 34] Sunt quedam alie vie, quibus verificari potest dicta conclusio, ut noverunt philosophi. Nam viri ecclesiastici possunt esse domini temporales et econtra; et ex utraque parte possunt tantum transgredi quod Deus precipiat uni parti sub obtentu eterni premii quod spoliet partem ream. Ideo nullus sanus catholicus dubitat de conclusione tali possibili supradicta.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 33: *dominus* (print = bt (broken m)) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 30:
1. Cod.: inciderent.
11. Cod.: sed sacerdotibus.
14. Cod.: 1 supp.
18. In marg.: 3.
24. Hic locus corruptus est.
33. spiritualibus; hic verbum: dominacione excidit.
---
21. Matth. XII, 50: Quicunque enim fecerit voluntatem Patris mei . . ., ipse meus frater et soror et mater est.
31. St. Augustini Opp. tom. VI, p. 342.

p. 31:
16. In marg.: sacrilegium.
17. Cod.: Quodad; rectius: Et quoad.
19. Cod.: et non vigilat vel particulariter.
21. Cod : phantasma simulacra.
22. In marg.: 2.
24. clausula (?); cod.: cla.
33. Cod.: non more.
---
5. Cf. Sermon. II, pp. 377, 407

p. 32:
4. Cod.: non uterent.
5—8. Hic locus corruptus esse videtur.
8. Cod.: habere.
26. argumento; cod.: aᶜo. (aliquo? assumpto?)
27. Cod.: mundi perpetuo.
---
19. This was the older rule affecting bishops see Leo the Great's Decr. XXXVIII, in Justels Bibliotheca Juris canon. veteris (Paris 1661), tom I, pp. 233, 234.
30. Matth. V, 32.

p. 33:
2—4. Et hic locus corruptus est.
10. gradum deest: addidi; in marg.: Intrare.
19. Cod.: Si deest.
31. Cod.: rege Cilicis in marg.: Cecilis.
35. annatim septuaginta.
---
19. De Civili Dominio I, 267.
29. Decret. Clementinarum lib. II, tit. IX, Cap. Romani principes.

p. 34:
1. Cod.: Cistrensis.
2. Cod.: Urbanus IV.
33. Cod.: Israel et.
---
1. De Radulpho monacho Cistrensi cf. De Eucharistia, p. 107 In supra memorato capitulo hic locus non extat. Rectius: libro VII, cap. XXIV. Cf. De Eucharistia, p. 278.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 30: Vos auterii dicitis | Qiiicunque dixerit patri vel matri, | Munus quodcunque ex me est, | deberet sibi prodesse | frater, soror et mater | cognacio nostra spiritualis est carnali prestancior,
p. 31: Speculatorem dedi te domui Israel. | et non vigilat vel particulariter. | phantasma simuiacra. | non more.
p. 32: divicie si affluant, nolite cor apponere
p. 33: Si Deus est, ergo domini temporales possunt | meritorie auferre ab ecclesiasticis bona sua; | De Jure Jurando)
p. 34: Non accipietH | princeps de hereditate populi per violenciam et de | n thepeople's^ possessione eorum, sed de possessione sua hereditatem inheritance by dabit Jiliis suis. | Contra herelicos insurgitur. | Per violenciam sequitur iniusta ablacio sive exaccio.
```

---

## Chunk 04-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-04-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-04-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "34.29–35.35"
divisions: "cap. 4 (heading 'CAPITULUM QUARTUM.' at 26.0); part 3 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "325 words; 325 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n41–n42 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 4, part 3: [TITLE]

## ¶1 · 34.29–35.4

> [p. 34] Sed obicit socius illud Ezech. XLVI, 18: Non accipiet princeps de hereditate populi per violenciam et de possessione eorum, sed de possessione sua hereditatem dabit filiis suis. Constat ex dictis illius prophete quod tribus Israel principibus limitate sunt possessiones et predia, quorum limites non licebat transgredi, paucis villis cum suis suburbiis et aliis decimis, oblacionibus de sorte domini sacerdotibus limitatis. Ideo non fuit racionabile quod quisquam auferret sacerdotibus tam [p. 35] parce viventibus quicquam boni. Unde argumentum fratris a simili conforme est evidencie sue de sacerdotibus Egipti, quia per idem rex Anglie non auferret a clero aliquid, licet acquisiverit dimidium regni.

[ENGLISH]

## ¶2 · 35.5–35.24

> [p. 35] Sed ulterius notaret socius quomodo scriptura per violenciam intelligit exaccionem iniustam et per populum partem sibi subiectam preter tribum sacerdotalem; et tunc pateret sibi quod non obest principem recipere de quibuscunque subditis iniuste occupantibus bona sua, quantumcunque recalcitrent. Unde rogarem fratrem meum cum aliis notare quomodo eadem scriptura paulo ante dicit quod non licet principi quicquam alienare de suo genere. Si, inquit, dederit legatum de hereditate sua uni servorum suorum, erit ius usque ad annum remissionis et revertitur ad principem. Si ergo non licuit sacerdotibus corporalibus retinere quicquam de hereditate principis ultra annum iubileum, sed limitata fuit illis parca possessio, quanto magis non liceret spiritualibus Christi sacerdotibus, quibus precipit relinquere omnia que possident, accumulare sibi iure perpetuo ultra terciam partem regni. Revera ex lege eiusdem capituli posset rex licite hereditatem suam repetere nedum in quinquagesimo anno vel in septuagesimo sed quomodocunque de possibili racione idem exigere.

[ENGLISH]

## ¶3 · 35.25–35.35

> [p. 35] Ex istis colligitur quod veritas evangelica supradicta, de quanto tractatur sedulius, de tanto more aromatum magis claret et redolet, falsitas autem sibi contraria more stercorum strictorum, de quanto magis teritur vel rimatur, de tanto evangelicis Christum sapientibus magis fetet. Unde suspectum verbum est et expers prudencie quod sanctus propheta Samuel I. Reg. VIII de iure regis ad terrorem populi finxit mendacium. Quo contra cavendum est avaris clericis ne pretextu temporalium mendaciter transferant scripturam, simulent sanctitatem et imponant vicariis Christi blasfemiam.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 34:
1. Cod.: Cistrensis.
2. Cod.: Urbanus IV.
33. Cod.: Israel et.
---
1. De Radulpho monacho Cistrensi cf. De Eucharistia, p. 107 In supra memorato capitulo hic locus non extat. Rectius: libro VII, cap. XXIV. Cf. De Eucharistia, p. 278.

p. 35:
28. In marg.: stercorum.
---
13. Ezech. XLVI, 17.
31. I. Reg. VIII, 11 et seqq.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 34: Non accipietH | princeps de hereditate populi per violenciam et de | n thepeople's^ possessione eorum, sed de possessione sua hereditatem inheritance by dabit Jiliis suis. | Contra herelicos insurgitur. | Per violenciam sequitur iniusta ablacio sive exaccio.
p. 35: dederit legatum de hereditate sua uni servorum suorum, erit ius usque ad dnnum re- | missionis et revertitur ad principem.
```

---

## Chunk 05-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-05-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-05-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "36.2–40.28"
divisions: "cap. 5 (heading 'CAPITULUM QUINTUM.' at 36.0); part 1 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1217 words; 1214 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n43–n47 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 5, part 1: [TITLE]

## ¶1 · 36.2–37.4

> [p. 36] Cum per breviora et faciliora instar nature debemus ingredi difficiliora ostensa infringibili racione et defensata obiectuum solucione quod de potencia remota, que dicitur Dei potencia absoluta, possunt domini temporales vel seculares legittime auferre a clericis sua temporalia, suadendum est hoc idem de potencia hominum ordinata tam secundum leges hominum quam effectus, et primo secundum iura civilia que tam antiquitate quam generalitate et racionabilitate (ut multis videtur) precedunt alia. Nam Codice De Episcopis et Clericis, lege scilicet CXXIII sic scribitur: Nec curialem aut officialem clericum fieri permittimus, ne ex hoc venerabili Deo et clero iniuria fiat. Si vero tales persone in clero constituantur, tamquam non ad ordinacionem producte proprie fortune restituantur, nisi forte monachalem vitam quindecim annis impleverint. Quibus remanebit quarta pars substancie, reliquis partibus curie et fisco vindicandis. Si autem aliquis clericus tempus hoc non impleverit, sed post clericatus honorem uxorem aut concubinam habuerit, proprie fortune reddatur. Ecce fundabilis racio huius legis; nam de voluntate immutabili Dei est quod omnes servi sui delinquentes eo ipso proporcionaliter puniantur. Quomodo ergo non debent superiores aut prudenciores ecclesie conformando se voluntati divine in hiis, quibus sciunt non fieri passis iniuriam, exequi legem Christi; debent enim scire quod taliter prevaricantes perdiderunt dominium quoad Deum. Et infra de sanctissimis episcopis lege Generaliter inquit: Sanximus omnes viros reverendissimos episcopos nec non presbyteros seu diaconos subdiaconos et precipue monachos, licet non sint clerici, immunitatem ipso iure habere. Et sequitur condicio: eos tantum clericos et monachos habere huiusmodi beneficium sanximus qui ad sacrosanctas ecclesias [p. 37] et monasteria permanent, non devagantes neque circa divina ministeria desides, cum propter hoc ipsum beneficium eis indulgemus, ut, omnibus aliis derelictis, Dei omnipotentis inhyent ministeriis.

[ENGLISH]

## ¶2 · 37.5–37.14

> [p. 37] Ecce sancta condicio imperatorum indubie emanans de legibus suis, cum qua nec homo nec angelus poterit dispensare. Unde infra De Hereticis lege V: Privilegia que contemplacione religionis indulta sunt, catholice tantum legis observatoribus prodesse oportet, hereticos non solum huiusmodi privilegiis alienos esse volumus sed muneribus diversis confringi et subici. Ecce secunda lex idem sentenciat ex supradicto principio, quod ablata per se causa finali auferri debet et medium; aliter enim medium foret frustra.

[ENGLISH]

## ¶3 · 37.15–37.24

> [p. 37] Item de revocandis donacionibus lege Generaliter sic habetur: Generaliter sanximus omnes donaciones lege confectas firmas illibatasque manere. Si non donacionis acceptor ingratus circa donatores inveniatur. Unde ad denotandum generalitatem huius condicionis in dotacione quacunque sic scribitur lege prima: Et si perfectis donacionibus in possessione inductus libertus quantolibet tempore ea que sibi donata sunt pleno iure ut dominus possideat, tamen si ingratus sit, omnis donacio mutata patronorum voluntate revocanda sit.

[ENGLISH]

## ¶4 · 37.25–38.15

> [p. 37] Et ad idem sunt quotlibet leges in iure canonico, ubi ponuntur quinque cause, propter quas dotacio est cassanda; primo propter ingratitudinem, ut XII, q. II Episcopus; secundo, quando donatarius infert graves iniurias donatori. Extra De Donacionibus Propter eius; tercio propter suscipiencium fraudem, XXXVII, q. III Constituit; quarto propter non implecionem condicionis donandi, Extra De Condicionibus appositis c. IV; quinto propter dantis impotenciam, XII, q. II Episcopus. Non enim est legittimum quod [p. 38] extraordinarie dans bona ecclesie affeccione carnali conpleat dacionem. In omnibus istis legibus et sibi similibus ab externis regibus exemplatis est eo maior constancia legis apud Deum, quo quelibet creatura racionalis existens libertus domini maiorem ingratitudinem peccando ostendit contra Deum. Joh. XIV, 15 scribitur: Si quis diligit me, sermonem meum servabit. Maxima igitur ingratitudo possibilis est defectus observancie mandatorum, maxima iniuriacio possibilis, maxima fraus possibilis suscipiendo Dei carismata sic in vanum; maximus defectus implecionis coniugii spiritualis et maxima impotencia peccatorum promittentis Deo quod iniuste occupat. In legibus quidem humanis possibilis est flexio vel dispensacio sed non est possibilis dispensacio in istis legibus quoad Deum.

[ENGLISH]

## ¶5 · 38.16–39.5

> [p. 38] Et si ulterius attendimus gratam communionem sanctorum, reperiemus infinitum maiorem ingratitudinem fratris spirituale suffragium subtrahentis quam si quantumlibet magnum bonum fortune a donatore domino temporali debitum secundum leges humanas subtraheret. Si ergo propter ingratitudinem in bonis minimis debet ecclesiasticus a donatore domino temporali de donatis temporalibus spoliari, quanto magis propter infinitum maiorem ingratitudinem in bonis maximis infinitum maioribus ac universalioribus debet attencius spoliari. Revera non subest racio nisi accusatoria quod ex defectu fidei solum temporalibus bestialiter inhiamus. Ideo notet politicus causas civiles, unde donacio debeat revocari per locum sufficientissimum a maiori. Unde propter huius legis vehemenciam Deus non potest sinere quin a donatorio fratris sui peccante mortaliter donum promptissime revocetur; patet ex hoc quod necesse est prius existentem in gracia peccantem mortaliter ut sic perdere omnia bona sua; patet superius de fundamento dominii. Si ergo essemus fideliter expergefacti, tunc perciperemus veritates istas insensibiles, sed non sumus simulacris sensibilibus separati. Et tantum de iure canonico et civili, quia non dubito quin quotlibet capita legum possunt retorqueri ad idem. [p. 39] Nec refert quantum ad conclusionem primo propositam, sive auctoritate cleri sive dominorum secularium hec facta fuerint, quia certum est quod auctoritate Dei eciam secundum leges humanas meritorie, quia legittime, possunt fieri a Deo, auctoritate parte ecclesiastica renitente.

[ENGLISH]

## ¶6 · 39.7–39.30

> [p. 39] Quoad iura Anglie constat quod ex racionali ac approbata consuetudine, quod propter contemptum cleri, prodicionem vel aliam forisfacturam potest rex Anglie ab eis auferre temporalia tam mobilia quam eciam immobilia; et hoc ex voluntaria eorum obligacione propria. Nam in Magna Carta, cui rex et magnates Anglie ex iuramento obligantur, capitulo XXII, sic habetur: Nulla ecclesiastica persona amercietur secundum quantitatem beneficii ecclesiastici sui sed secundum laycum tenementum suum. Ecce quod secundum iura Anglie possent clerici ab exaccionibus esse liberi, si non forent civili dominio infiscati. Unde in statutis Westmonasterii XLI capitulo sic habetur: Ordinatum est quod marescallus regis de quolibet comitatum vel baroniam integre tenentem pro tempore quo fecerit suum omagium de unico pallefrido vel precio quod sibi equivaleat sit contentus. De archiepiscopis, episcopis, abbatibus et prioribus baroniam integram tenentibus cum omagium vel fidelitatem fecerint pro baroniis suis capiat pallefridum vel precium. Fit autem fidelitas vel omagium (ut dicitur) sub hac forma: Tenens genu flexus complexis manibus et manibus regis inclusis et nudo capite profert verba ista: Ego devenio amodo homo vester quoad vitam et honorem terrenum, et fidem portabo secundum tenementum quod de rebus teneo.

[ENGLISH]

## ¶7 · 39.31–40.13

> [p. 39] Et est talis fidelitas vel omagium necessarium regni regimini, supposita dotacione ecclesie, ut est modo, quia aliter posset clerus infatuatus credere, quod ex se sine revocacione possibili habeat civiliter ista bona, et sic ingrate peccando presumens contra dominos fundatores [p. 40] subtraheret dampnabiliter debitum suffragium spirituale, putando ut bestia quod, non ut serviat regi et populo ministerio ecclesiastico adiacent illa bona, sed ut laute, voluptuose et omnimode secundum fastum seculi vivat effrenis; modo vero per fidelitatem predictam ex provida dispensacione divina ad mortem ipsius communitatis prepositi rex capit temporalia in manibus tamquam eorum dominus, ut vel sic ex eorum redonacione cognoscant dominium esse condicionatum secundum eorum fidele servicium; et nisi dominia ecclesie Anglie forent taliter intercisa, ab olim (ut estimo) foret nostra ecclesia per exteros dissipata. Ideo benedictus dominus qui talem tiriacam apposuit contra ipsos.

[ENGLISH]

## ¶8 · 40.14–40.28

> [p. 40] Aliam autem causam donacionis talis ecclesie licet minus validam ponunt nostri politici, scilicet quod habent castra atque dominia in confinibus Anglie et alibi tuicioni regni debitis, ut sint agricolis ad tutelam. Unde nisi forent frenati antidotho regalis dominii, possent esse tanta desidia sopiti quod illis residentibus in castris cum epulosa familia quiescentibus in lectis eburneis bestiali lascivia, domini temporales non sufficerent ab invadentibus regnum defendere, eciamsi se exposuerint mortis discrimini et expensis. Ideo necesse est pro tali casu possibili potestatem revocativam in dominiis temporalibus residere. Aliter enim posset contingere quod ab infidelibus destruerentur in regno Anglie bona gracie corporis et fortune. Sed utinam hoc ministerium foret pure secularibus deputatum.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 36: *ostensa* (print = bt) [SUB]
  - 36: *episcopis* (print = bt (broken i)) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 36:
3. Cod.: infringili.
9 Cod.: affectus.
11. Cod.: pretendunt.
12. Cod.: CXIII sic.
13. Cod : ut non ex hoc.
15. Cod.: ordiacionem.
15, 16. Recte: perducte.
29, 30. Cod.: Sanximus autem.
34. Cod.: quoad.
---
11. Codicis lib. I, tit. III, De Episcopis et clericis 4. Ex Novellis CXXIII, cap. XV.
29. Decreti sec. pars, Causa XVI, q. I, cap. 40.

p. 37:
1. Cod.: pertinent.
8. Cod.: contemplative; ib. Cod.: religionis.
9. Cod.: prodesse deest.
10, 11. Cod.: in itineribus adversis.
15. Cod.: revocadis.
16. Cod.: dotaciones.
17. Cod.: Si vero donacionis.
21. Cod : dotacionibus; in marg.: Dotacio cassanda ex quinque causis; ib. Cod : in possessionem.
22. Cod.: devota sunt.
24. Cod.: renovanda sit.
30. XXXVII, q. III, Recte ut inferius.
32. Cod.: c. V.
---
7. Codicis Justin. lib. I, tit. V, De haereticis et Manichaeis etc., cap. 1.
15. Cod. lib. VIII, tit. LVI, cap. 10. Generaliter.
27. Decreti sec. pars, causa XII, q. II, cap. XXXIV.
29. Decret. Greg. IX, lib. III, tit. XXIV, cap. X.
30. Decr. sec. pars, causa XVI, q. VII, c. 42 et causa XX, q. III, cap. 5.
32. Decret. Greg. IX, lib. IV, tit. V, cap. IV, Verum quum.

p. 38:
3. Cod.: eternis.
9. In marg.: Ingratitudo maxima.
26. In marg.: Racio accusatoria.
37. Et hic locus corruptus est. An simulatis legendum.
---
34. De Civili Dominio I, Cap. I.

p. 39:
13. Cod.: capitulo XV.
15. Cod.: beneficium.
18. Cod.: statutis vestium; in marg. infer.: Westmonasterii.
26. In marg.: forma homagii.
27. In marg.: Juribus regum ostenditur ablacio temporalium. Cod.: comvlosis manibus.
34. Cod.: habeant.
---
14. Cap. XXII: Nullus clericus amercietur de laico tenemento suo, nisi secundum modum aliorum predictorum et non secundum quantitatem beneficii sui ecclesiastici. Stubbs, Select Charters, p. 299.
18. Second Stat. of Westminster, 13. Edw. I, Cap. XLII (Statutes of the Realm, vol. I. p. 92. Ed. 1810).

p. 40:
1. Cod.: subtraherent.
5. Cod.: prefidelitatem.
6. Cod.: ipsi et communitatis.
16. Cod.: In confinibus in marg. infer. al. man.; in textu: in consimili.
17. debitis. Cod.: de lutis.
24. Cod.: revocatam.
30, 31. Cod.: in statutis vescium.
---
30. Second Stat. of Westm. cap. XLI (Stat. of the Realm), vol. I, p. 91.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 36: Nec curialem | au t officialem clericum fieri permittimus, ne ex hoc vene- | rabili Deo et clero imuria fiat. Si vero tales persone in | clero constituantur, tamquam non ad ordinacionem pro- | ducte proprie fortune restituantur, nisi forte monachalem | vitam quindecim anms impleverint. Qinbus remanebit | auarta pars substancie, reliquis partibus curie et fisco | vindicandis. Si autem aliquis clericus tempus hoc non impleverit, sed post clericatus honorem uxorem aut con- | cubinam habuerit, proprie fortune reddatur. | omnes viros reverendissimos episcopos nec non presbyteros | seu diaconos subdiaconos et precipue monachos, licet non | s j n t clerici, immunitatem ipso iure habere. | eos tantum clencos et monachos habere hiausmodi beneficium sanximus qui ad sacrosanctas ecclesias
p. 37: et monastena permanent, non devasantes neque circa | dnnna mimsteria desides, cum propter hoc ipsum bene- | jicium eis indulgemus, ut, omnibus aliis derelictis, Dei omnipotentis inhyent ministeriis. | que contemplacione religionis indulta sunt, catholice tantum legis observatoribus prodesse oportet, hereticos non solum | huiusmodi privilegiis alienos esse volumus sed muneribus diversis confringi et subici. | Generaliter sanximus omnes donaciones lege | confectas firmas illibatasque manere. Si non donacionis | acceptor ingratus circa donatores inveniatur. | Et si perfectis donacionibus in possessione inductus libertus quantolibet tempore ea que sibi donata sunt pleno iure ut dominus possideat, tamen si ingratus sit, omnis donacio mutata patronorum voluntate revocanda sit. | Propter eius;
p. 38: Si quis diligit me, sennonem meum servabit.
p. 39: Nulla ecclesiastica persona amercietur secundum | id quantitatem beneficn ecclesiastici sui sed secundum laycum tenementum suum. | Ordinatum est quod marescallus | regis de quolibet comitatum vel baroniam integre tenentem pro tempore quo fecerit suum omagium de unico pallefrido vel precio quod sibi equivaleat sit contentus. De archiepis- | copis, episcopis, abbatwus et priorwus baroniam integram | tenentibus cum omagium vel fidelitatem fecerint pro ba- | roniis suis capiat pallefridum vel precium. | flexus complexis manibus et manibus regis inclusis et nudo capite profert verba ista: Ego devenio amodo homo vester quoad vitam et honorem terrenum y et fidem | portabo secundum tenementum quod de rebus teneo.
p. 40: si abbates, priores, custodes hospitalium et aliarum do- | morum religiosarum et fundatarum ab ipso vel progenitori- | ^us suis alienaverint de cetero tenementa domibus istis ab | ipsis vel vrogenitoribus suis collata, tenementa sua in | manu donuni regis capiantur et ad voluntatem suam | teneantur et emptor amittat suum recuperare tam de censu
```

---

## Chunk 05-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-05-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-05-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "40.29–44.35"
divisions: "cap. 5 (heading 'CAPITULUM QUINTUM.' at 36.0); part 2 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1163 words; 1161 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n47–n51 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 5, part 2: [TITLE]

## ¶1 · 40.29–41.13

> [p. 40] Modo restat secundum principia iuris Anglie quoad bona vocata immobilia confirmare dictam sentenciam. Nam in Statutis Westmonasterii XLI capitulo statuit dominus rex quod, si abbates, priores, custodes hospitalium et aliarum domorum religiosarum et fundatarum ab ipso vel progenitoribus suis alienaverint de cetero tenementa domibus istis ab ipsis vel progenitoribus suis collata, tenementa sua in manu domini regis capiantur et ad voluntatem suam teneantur et emptor amittat suum recuperare tam de censu [p. 41] quam de pecunia quam pagavit. Si vero domus illa a comite vel barone vel aliis fundata sit, de tenementis sic alienatis habeat ille, a quo vel a cuius antecessore tenementum sic alienatum collatum fuerit, breve ad recuperandum illud in dominico. Et sequitur post forma brevis. Eodem modo de tenemento dato pro cantoria sustentanda vel luminari in aliqua ecclesia vel capella vel aliis elemosinis sustentandis: Si tenementum sic datum alienetur et si forte tenementum sic datum pro cantoria vel aliis elemosinis faciendis non fuerit alienatum, si subtrahatur talis elemosina per biennium, competit accio donatori vel eius heredi ad petendum tenementum sic datum in dominico, sicut statutum est in statutis Gloucistrie de tenementis sic dimissis.

[ENGLISH]

## ¶2 · 41.14–41.30

> [p. 41] Unde in statutis Gloucistrie capitulo III° sic habetur: Si quis dimittit terram suam vel tenementum ad firmam vel ad inveniendum estoverium in victu et vestitu ad estimacionem quarte partis veri valoris illius terre vel tenementi; et iste qui terram tenet, ipsam sic onerat vel sterilem dimittit, ita quod districcio non possit inveniri per duos annos vel tres absque firme solucione vel quicquam faciendo quod in scriptis inter eos confectis continetur, de illis provisum est quod post duos annos transactos habeat sequestracionem ad petendum in dominicum tenementum per breve ad cancellariam regis. Et si iste conversus, quo terra petitur, ante iudicium veniat et reddat arreragium et dampna, eciam inveniat securitatem sufficientem secundum consideracionem curie ad inveniendum post modum quod in scriptis predictis continetur, recipiat terram illam; et si moretur quousque iudicium sit redditum, ipsam in perpetuum amittat.

[ENGLISH]

## ¶3 · 41.31–41.34

> [p. 41] Ecce quod secundum iura Anglie in casibus satis communibus et forte de multis bonis ecclesie appropriatis continentibus licet regibus et dominis temporalibus de regno Anglie tam mobilia quam in mobilia legaliter auferre.

[ENGLISH]

## ¶4 · 42.1–42.30

> [p. 42] Ex quibus contra nitentes hereticare supradictam sentenciam sic arguo: Domini temporales debent in casu valde possibili auferre ab ecclesiasticis temporalia puniendo; ergo possunt legittime sic facere. Sed consequens (ut asserunt) est hereticum, ergo multo evidencius vel pari evidencia antecedens et per consequens tres maneries hominum, has tres leges tam constanter atque diutine defendentes interdicente correpcione triplici forent manifesti heretici. Sed sic dicere foret in totum christianismum inpingere; nam domini seculares per totam christianitatem defendunt supradicta iura civilia vel sibi similia, vel iura provincialia, cuiusmodi sunt iura Anglie recitata. Clerici vero nostri nedum profiterentur iura papalia supradicta, sed in Anglia episcopi sunt ad predicta iura regni condenda specialiter vocati consentanei et iurati. Quis ergo sine causa notoria presumeret hereticare tantum populum et tam gravem? Revera cum quilibet eciam pretensus catholicus debet insurgere contra imponentes sibi heresim, primo purgative et postea invasive, clerici racione et seculares brachio coactivo, patet quod totus prenominatus populus insurgeret contra homines predictam sentenciam tamquam hereticam impugnantes: sunt enim post correpcionem fraternam triplicem heretici, quia defendentes oppositum orthodoxe fidei et per consequens ab ecclesia extirpandi; quia indubie oportet unam partem vel aliam esse hereticam, sed predicta iura de puniendo sic clericos non sunt heretica, ergo relinquitur quod dicta illis iuribus opposita et per consequens defendentes pertinaciter ista dicta sunt graves heretici.

[ENGLISH]

## ¶5 · 42.31–43.7

> [p. 42] Ex istis secundo colligitur quam racionalia et legibus eternis consona sunt iura Anglie supradicta. Quis, queso, mentis compos non preponderaret bonum prestancius et ipsum exequeretur diligencius? Sed iuxta predicta bonum gracie quo mereretur ecclesiasticus sibi et brachio seculari foret infinitum prestancius temporalibus, ergo pro illius complecione habet dominus temporalis diligencius insistere et desides oportet sibi penaliter cohercere, ymmo, si diligenter attendimus, ecclesiastici sic habitualiter desides proditorie frangunt fidem. Proditorie dico, quod abscondite defraudant regnum a bono gracie, quod supponitur esse melius quam omnia temporalia regni nostri. Si ergo mittens in manus hostium preter regni [p. 43] licenciam laciam vel aliud iocale, ex qua missione fit regnum pauperius, confederando se cum hostibus, constituitur ut sic proditor regni, quanto magis clericus conmittens dyabolo hosti Anglie capitali corpus et animam ab omnibus bonis gratuitis dissipandam ad maiorem regni depauperacionem, cum divicie virtutis excellunt omnes divicias temporales.

[ENGLISH]

## ¶6 · 43.8–43.19

> [p. 43] Licet autem avari cecati derideant istam sentenciam, tamen indubie sequitur demonstrative ex principiis de bono tercio superius declaratis. Et eodem modo sequitur quod clerici sic effrenes conspirant implicite in mortem spiritualem regis et breviter in omne crimen incidunt lese regie maiestatis. Quomodo ergo servarent in minimo qui sic sunt infideles in maximo? indubie quicunque est infidelis quoad bona virtutum, est infidelis in quocunque ministerio temporalium, quia sive ministret sive quomodolibet utatur, facit ad magnum detrimentum regis et regni utrobique aliter quam deberet.

[ENGLISH]

## ¶7 · 43.20–43.29

> [p. 43] Et ideo Augustinus Epist. XXXIII dicit quod ad reges pertinet tales defectus secundum leges suas in subditis emendare. Quid ergo legi de correpcione fraterna pocius consonum quam quod prevaricatores habeant unum annum pro correpcione annorum, secundum annum pro correpcione timorum et tercium annum quo finaliter datur iudicium pro correpcione rigorum? Sic enim obstinati longe amplius quam forent multe pene huiusmodi demererentur. Et ista lex inter omnes leges Anglie debite executa pacificaret regnum Deo et homini.

[ENGLISH]

## ¶8 · 43.30–44.4

> [p. 43] Cum autem rex nichil donat ad manum mortuam eciam nec glebam ecclesie nec appropriandi licenciam nisi sub condicione quod debite oretur pro ipso, suis progenitoribus et statu regni, videtur probabile quod subtracto habitualiter huiusmodi spirituali ministerio quocunque peccato notorio, ut accidia, avaricia, gula, luxuria, vel defectu numeri, qui racionaliter posset ex [p. 44] tali elemosina sustentari, regis est per ministros in defectu prelati ministerium professum et condicionatum exigere et dotatum post tempus correpcionis triplicis in manu sua capere.

[ENGLISH]

## ¶9 · 44.5–44.10

> [p. 44] Patet ex hoc quod de regula indispensabili caritatis quilibet debet magis attendere ad bonum sibi utilius, sed rex debet de iure regni pro minori defectu puniendo et minori profectu querendo execucionem tam strictam facere, ergo multo evidencius pro maiori. Ille enim non diligit ut debet qui sic bonum infimum anteponit.

[ENGLISH]

## ¶10 · 44.12–44.23

> [p. 44] Notet secularis dominus quomodo tenetur Christum sequi in moribus, tenere eius preceptum in operibus et videat si a via Christi non deviat, dimittendo bonum prestancius et nedum ad quod habet perficiendum potenciam sed de facto esset sibi utilius. Nonne talis avare temporalia spiritualibus anteponit? Nonne contradicit precepto domini de correpcione fraterna? Numquid limitatur membro ecclesie exequi pro complecione unius convertibilium diminuendo reliquum, ut quod vivatur pacifice non curando si regnicole sint homines bone voluntatis; quicunque enim exequitur pro altero cum sibi invicem consequuntur?

[ENGLISH]

## ¶11 · 44.24–44.35

> [p. 44] Ex istis tercio poterit opinari quod correpcio fraterna, specificata Extra De Vita et Honestate clericorum Sicut ad extirpanda et sepe alibi est Anglia nedum a prelatis sed in defectu istorum sub pena peccati mortalis a dominis temporalibus observanda. Fraternitati, inquit, vestre mandamus quatenus clericos vestre iurisdiccionis qui in subdyaconatu et supra fornicarias habuerint, studiose monere curetis, ut, a se istas removeant, eas ulterius minime admissuri. Si vero acquiescere contempserint, eos ab ecclesiasticis beneficiis usque ad satisfaccionem condignam suspendatis et si eas suspensi presumpserint detinere, ipsos ab eisdem beneficiis perpetuo removere curetis.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 41: *III°* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 40:
1. Cod.: subtraherent.
5. Cod.: prefidelitatem.
6. Cod.: ipsi et communitatis.
16. Cod.: In confinibus in marg. infer. al. man.; in textu: in consimili.
17. debitis. Cod.: de lutis.
24. Cod.: revocatam.
30, 31. Cod.: in statutis vescium.
---
30. Second Stat. of Westm. cap. XLI (Stat. of the Realm), vol. I, p. 91.

p. 41:
1, 2. In marg.: pagare; Cod.: fundata twice.
13. Gloriscescere in cod.
21. Cod.: faciendum.
24. Cod.: ad cancellaria.
---
5. Dominicum, land held as demesne, or connected with it (Stubbs). Demesne, demenium, the portion of a manor which the Lord retains in his own hands and cultivates by his villeins; ib. Loco cit. pag. 91, 92.
14. Stat. of Gloucester, 6 Edw. I, Cap. IV. (Statutes of the Realm Vol. 1, pag. 48.
15. Firma, ferm, or farm a fixed sum or rent payable by way of composition (Stubbs). Estomerium see above.
16. Estomerium, Estoverium, Estu-, verium, fire-wood; originally provision or stuff generally (Stubbs).

p. 42:


p. 43:
1. latiam in cod.: Recte lauciam; lautia = lauticia = deliciae.
16. Cod.: ministrent; in marg.: Infidelis quoad bona virtutum est infidelis in ministerio quocunque temporalium.
24. annorum ita cod.
35. Cod.: notoria.
35. Cod.: numerum. [word stands at l. 36]
---
10. Supra p. 23.
19. St. Augustini Ep. XXXII. Cf. De Officio regis, p. 134. [word stands at l. 20]

p. 44:
16. Cod.: uti utilius; A in marg.: Avare temporalia anteponit quis.
29. Cod.: in deest.
30. supra adde; in domibus.
31. eas; cod.: causas.
---
25 In Extrav. De Vita et Honestate titulus Sicut ad extirpandas non extat. Recte: Decret. Greg. IX, lib. III, tit. II, De Cohabitatione, cap. IV.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 40: si abbates, priores, custodes hospitalium et aliarum do- | morum religiosarum et fundatarum ab ipso vel progenitori- | ^us suis alienaverint de cetero tenementa domibus istis ab | ipsis vel vrogenitoribus suis collata, tenementa sua in | manu donuni regis capiantur et ad voluntatem suam | teneantur et emptor amittat suum recuperare tam de censu
p. 41: quam de pecunia quam pagavit. Si vero domus illa a comitebm | V el barune rcl aWs fundata sit, dc tcncmcntis sic alicnatis | habcat ille, a quo vel a cuius antecessore tcncmcntum | sic ahenatum collatum fuent, breve ad recuperandum illud | 5 in dominico. | Eodem modo de tenemento dato pro cantoria sustentanda vel luminari in aliqua ecclesia vel capella vel aliis elemosinis sustentandis: Si tenementum sic datum alienetur et si forte tenementum sic datum pro cantoria vel aliis elemosinis | faciendis non fuerit alienatum, si subtrahatur talis elemosina per biennium, competit accio donatori vel eius heredi ad petendum tenementum sic datum in dominico, | Si quis dimittit terram suam vel tenementum ad firmam vel ad inveniendum estoverium in victu et vestitu ad estimacionem quarte partis veri valoris illius tcrre vel tenementi; et iste qui terram tenet, ipsam sic onerat vel sterilem dimittit, ita quod districcio non possit inveniri | per duos annos vel tres absque firme solucione vel quicquam faciendo quod in scriptis inter eos confectis continetur, de illis provisum est quod post duos annos transactos habeat sequestracionem ad petendum in dominicum tenementum per breve ad cancellariam regis. Et si iste | conversus, quo terra petitur, ante iudicium veniat et reddat | et dampna, eciam inveniat securitatem sufficientem secundum consideracionem curie ad invenicndum post modum quod in scriptis predictis continetur, recipiat terram illam; et si moretur quousque iudicium sit redditum, | ipsam in perpetuum amittat.
p. 44: vestre mandamus quatenus clericos vestre iurisdiccionis qui in subdyaconatu et supra fornicarias habuerint, studiose | monere curetis, ut 9 a se istas removeant, eas ulterius minime admissuri. Si vero acquicscere contempserint, eos ab ecclesiasticis benejiciis usque ad satisfaccionem condignam suspendatis et si eas suspensi presumpserint detinere, ipsos ab eisdem benefciis perpetuo removere curetis.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **04-b** (pp. 30–34): none
- **04-c** (pp. 34–35): none
- **05-a** (pp. 36–40): p. 38 *legibus*
- **05-b** (pp. 40–44): p. 43 *constituitur*
