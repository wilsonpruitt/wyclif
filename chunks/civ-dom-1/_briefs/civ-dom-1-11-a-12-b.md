# Translation brief: civ-dom-1 11-a–12-b

You translate these 4 chunk(s) of Wyclif's *Tractatus de civili dominio, liber primus* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-1/wyc-civ-dom-1-11-a.md chunks/civ-dom-1/wyc-civ-dom-1-11-b.md chunks/civ-dom-1/wyc-civ-dom-1-12-a.md chunks/civ-dom-1/wyc-civ-dom-1-12-b.md` once and fix what it reports.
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

# TRANSLATOR CARD — one *De civili dominio* I chunk

This card replaces reading CONVENTIONS, the pilot and Thakkar in full: it is their working core.
Adapted from the *De eucharistia* card (2026-11-24; **reviewed 2026-11-24** on `prol` + `01-a`: `_review/REVIEW-prol-01a.md`). Read it, then `GLOSSARY.md`,
then your scaffold (or your brief, which carries all three). Consult CONVENTIONS.md only when the card sends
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

*Tractatus de civili dominio, liber primus*, ed. Reginald Lane Poole (Wyclif Society, 1885), from the plates
of archive.org `latinworks04wycl` (**leaf = page + 39**; leaf images in `text/civ-dom-1/raw/leaves/`).
Book I of three; the third of the twelve books of Wyclif's *Summa in theologia* (*tercius in ordine*, as the
incipit and explicit say). English exists only in extracts (Penn 2019, savaged by Thakkar; older selections).

Chunk ids: `prol` (p. 1: the incipit's two principles, *Ius divinum presupponitur iuri civili* / *Dominium
naturale presupponitur dominio civili*), `01-a … 44-l` the forty-four chapters, `reg-a … reg-d` the registrum.

- **pp. 1–442, the treatise.** Wyclif's case that lordship rests on grace: the unjust man has, properly
  speaking, no lordship, and the just man in grace has lordship of all God's goods (chs. 1–14, Poole's
  note to p. 1), with the law of charity (chs. 15–16) and the doctrine of the community of goods; then
  civil lordship and its limits, the clergy's endowments, tithes and alms, the duty of temporal lords to take
  away the goods of a church that abuses them, excommunication, and (ch. 44) the authority of Scripture over
  human law. A **treatise**: Wyclif speaks in the first person, states conclusions, raises objections (often
  in long quoted runs, every line opening with ‘) and answers them. From ch. 22 some chapters carry an italic
  title under the numeral; it is part of the heading: give its English in the heading.
- **pp. 443–460, the registrum** (*Explicit registrum suum proprium super primo libro de civili dominio*): a
  medieval summary, chapter by chapter, that came down with the work. Translate it like the text. Its
  chapter numerals and section letters stand in the margin and are not in the Latin.

**One manuscript, no sigla.** Vienna, Hofbibliothek **cod. 1341** (Books I–II; Book III is cod. 1340), an
early 15th-century hand, Bohemian by Poole's judgement (two scribes; the hand changes at f. 96B); if written in Bohemia, corrected before 1410 by two or three correctors whom Poole holds to have collated it with its exemplar (Preface, read 2026-11-24). Its columns
are cited **A, B** (recto) and **C, D** (verso): the margin sigla (`[107B`, `57A`) are folio-and-column marks,
and `*` in the print marks where a column changes; neither is in the Latin. Poole's apparatus says **cod.**
for the manuscript's reading.

**Poole's text.** With a single witness Poole conjectured "far more freely than would be necessary in regard
to most books", always naming the manuscript's reading at the foot (`16. que: cod. qua.`). Punctuation,
capitals and paragraphing are his, not the manuscript's. Scripture references are his (roman chapter +
verse); other references are the manuscript's. **`†` is Poole's obelus**: a passage he judged corrupt and
could not emend. Translate the print and give a **T** note on every †; propose a sense only if the Latin
plainly yields one, marked as ours.

**The page foot** (in your brief as "apparatus", by page) has two blocks, both keyed to Poole's **line**
numbers: the readings (`16. que: cod. qua.`) and his source notes and comments, which are rich (Grosseteste
quoted at length, cross-references "Cf. supra, p. 58, l. 14"). A reference Poole gives is `editor` in the
ledger. The OCR of it is rough: read it for sense, and read the plate foot where a reading matters.
⚠ Pages marked `[tesseract …]` were re-read from the image (the scan's OCR had lost them), rougher still; a page
whose block looks cut short (it opens mid-note) has lost lines: read that plate foot before you call the variant
list complete.
⛔ **The readings block is lost from the OCR on most pages** (found in wave 1, 2026-11-24): the "apparatus" text
usually keeps only the commentary. Read Poole's readings from the plate strip for every page,
`text/civ-dom-1/readings_strips/pNNN.jpg`. Your brief's last section says how.
⚠ **Poole misnumbers his lines on pp. 319, 332 and 420** (off by one, one and five): the Latin's line
numbers follow his print, so his apparatus still matches.

**Side-notes: not reproduced.** Poole's margin is a running English abstract of the whole book (~24,700
words). As with Harris's in *De incarn.*, it is not translated or shown; the headnote says so once.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against Fordham's text to p. ~300 and a two-scan vote throughout; residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/civ-dom-1/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/civ-dom-1/raw/leaves/nLEAF.jpg`,
  LEAF = page + 39 padded to four digits: p. 1 = `n0040.jpg`). The manuscript's reading (Poole's *cod.*) that gives
  the sense → translate it + **T** note; a compelling emendation → translate it + **T** note "(our
  emendation)"; neither → translate the print and flag it. Never smooth nonsense into sense. Report every
  such case. **Poole's printed text governs** (as for the Loserth volumes, ruled 2026-10-02; the
  manuscripts-outrank-the-print rule is Harris's volumes only): translate it, his conjectures included,
  unless it will not construe; the codex's reading (his *cod.*) is chosen only then, or where the source
  Wyclif quotes, read this session, agrees with it. Every departure gets a T note giving both readings.
  ⚠ Poole conjectures freely: where his conjecture and *cod.* both construe, follow Poole and give *cod.*
  in a T note when the sense differs. ⚠ **2da manu.** Poole prints the correctors' readings as a rule, the first hand
  going to the foot: `27. exigitur pro exigit emendatum 2da manu` = the print's *exigitur* is the corrector's, the
  first hand wrote *exigit*; `15. pro distribucioni, distribucio 2da manu` = the print keeps the first hand, the
  corrector wrote *distribucio*. Every 2da manu reading that touches the English gets a **T** note.
- **The registrum (`reg-a … reg-d`) summarises chapters whose Latin is already established** in this
  directory. Where its ellipsis leaves a construal open, grep the chapter's `>` blocks, follow them, and cite
  the page in the **C** note: that is construal, not source verification, and one call.
- **English layout:** `[N]` at the same word as `[p. N]` in the Latin (the chunk's first `[p. N]` is
  implicit). Supplied words in `[brackets]`, sparingly, ⛔ never in italics. **Quotations** (a quotation running on across ¶s or into the next chunk opens each ¶ with a double quote and closes only at its end; quotations inside it take single quotes) in quotation
  marks. Your brief carries Poole's **italic runs** per page where the scan's OCR gives them (rough;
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
   **Ruled at the first-chunk review (2026-11-24):** *iusticia / iniusticia* **justice / injustice** (⛔ never
   "righteousness": the virtue, the state of grace and the title are one thing in this book) · *iustus /
   iniustus* just / unjust, the just man / the unjust man (⛔ not "righteous"; Poole's "unrighteous" is named once,
   in the G note at 3.28) · *iuste / iniuste* justly / unjustly (not "rightly") · *occupare / occupacio* occupy /
   occupation (neutral: the adverb says whether justly) · *quoad* with respect to · *ut sic* as such · *ius ad rem
   / in re* right to / in a thing · *ratificacio* ratification (not *confirmacio*) · *bona fortune / nature /
   gracie* goods of fortune / of nature / of grace · *opus extrinsecum* outward work · *intelligere per* mean by ·
   *movere* (an argument) urge, raise · *bonum de genere* good in its kind (*bona de genere* merged into it).
   Wave 1 (2026-11-24): *dare / dacio* give / giving · *donare / donacio* bestow / bestowal (*gratuita dacio*;
   the pair is kept apart: *mundo dat, ecclesie donat*) · *prestare / prestarius* lend / borrower (in the
   giving argument; of an abstract object, grant / provide by sense) · *gratus* pleasing (to God), the pair of
   *ingratus* · *tyrannisare* tyrannize · *dotarius* the endowed holder · *pollitici* politic men.
   Wave 2: *traditor* traitor (not *proditor*) · *iuste moraliter / naturaliter* justly, morally / naturally
   (never merged) · *possidere / possessio* possess / possession · *pena dampni / sensus* the penalty of loss / of
   sense · *mundani* worldly men · *pedum posicio* the placing of feet (seisin).
   Wave 3: *acomodare* loan, lend for use (not *prestare*) · *tyrannus* tyrant · *donatorius* donee ·
   *simulacrum* idol · *prescius* foreknowing (not *prescitus*) · *vendicacio* claim · *conquestus* conquest.
   Wave 4: *fama* reputation (*infamis* disreputable, *famatus* reputed) · *diffamare* defame / spread
   abroad, by sense · *condonacio* joint bestowal (not pardon, here) · *esse existere* existing-being ·
   *terminative* terminatively · *burdacio* jesting · *ususfructus* usufruct · *scandalizari* be scandalized.
   Wave 5: *liberi tenentes* free tenants · *donarium* gift (as *donum*) · *rebellio penalis* penal rebellion.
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

`python3 scripts/w3/bible.py "I Cor 10:16"` (Vulgate + Douay–Rheims; psalms in Vulgate numbering) or
`python3 scripts/w3/bible.py --find "panis quem frangimus"`. Where Wyclif's Latin agrees with the
Clementine Vulgate, use the **Douay–Rheims wording**. Where he departs, translate *his* Latin and write
an **S** note giving the Vulgate. Modern references in the English (1 Cor. 10:16). The chapter numbers
are Wyclif's, the verse numbers Poole's (he converted every scripture reference to chapter + verse) (the headnote says so once).

## Notes

- `[^n]` from 1, the marker placed in the same edit as its note, each opening with a type letter **with a
  full stop** (`**C.**`; the site strips only that form): **T** text · **C** construal · **G** glossary
  (passage-specific only; otherwise a tag) · **S** source · **R** reception/context (a reader's marginal note where Poole records it, never a corrector's reading, which is **T**; Hus's or the Hussites' reuse where Poole notes it). A note that does two
  jobs takes the combined code (`**S/T.**`, `**C/S.**`; lint accepts it). The first occurrence of a CONTEXTUAL
  row in each chunk (*sentencia*, *inconveniens*) always gets its **C** note.
- **Density: about one note per 70–100 Latin words**, fewer where the text is plain. Short, factual,
  says what the Latin does and stops. No modern theology, no evaluation, ⛔ no judgement on whether
  Wyclif's doctrine of lordship is right.
- **Every identification** other than scripture checked with bible.py gets a ledger row in your report
  with a status: `editor` (Poole's source reference at the page foot), `to-verify` (from memory: every
  patristic, scholastic or canon-law identification you did not read in this session), `verified` (you
  read the source text this session: say where; local PL at `~/patrologia/sources/pl/tei/`). ⛔ Never
  pass memory off as verified. Id `L<chunk>-<n>` (`L01a-1`; ⚠ `L`, since `D` is the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*), cited in the note:
  "(LEDGER L01a-1)". Poole's references (page foot) are `editor`; give canon law in modern form (C. 23 q. 7
  c. 1) and say the form is ours. Expect above all: Augustine (*De civ. Dei*, *In Ioh.* tr. 6 on *ius poli /
  ius fori*, letters), **Grosseteste** (*Dicta*, sermons, letters: "Lincolniensis", often quoted at length;
  Poole prints passages at the foot), **FitzRalph, *De pauperie Salvatoris*** (the source for lordship
  founded in grace; printed in the Society's *De dominio divino* volume, catalog slug `dominio-divino`),
  Gratian (C. 11 q. 3 on excommunication, C. 12 and C. 16 on church goods, C. 23), Bernard *De
  consideratione*, Aristotle (*Ethics*, *Politics*; ⚠ Poole cites the *Ethics* by an older chapter division, *Eth. Nic.* v. 3 for Bekker's V.1: give the Bekker form, say it is ours, keep Poole's in the note), Gregory *Moralia*, Chrysostom, and Wyclif's own *De
  dominio divino* ("tractatu tercio de Dominio divino"). Each of these is `to-verify` until read.

## Model of register

`pilots/wyc-ecclesia-01a.md` (De ecclesia pp. 1–5) is a reviewed model of register and note style: read
it for that only (it predates some GLOSSARY rulings; **GLOSSARY governs**). **The first chunk, `prol`** (the
incipit and the two principles), carries the `## Headnote` for the whole volume; `reg-a` carries a short
headnote for the registrum. The headnote (CONVENTIONS §12 order: occasion, text, the work's move, where it is
answered; date, editor, the single manuscript, Poole's conjectures and obelus, the registrum, the side-notes
not reproduced), each unverified claim marked `[verify]`; ~300 words at most. Poole's Preface reads the first division as a commentary on Augustine's *Fidelis hominis totus mundus divitiarum est* (quoted at 5.22). ⛔ Not the card's summary: "the move" is how Book I
*builds* its case, and the date is the modern dating (Poole defers the question to his second volume), `[verify]`.

## Transcription notes

The variant list is either complete against the page-foot apparatus or headed "selected"; none that affects the
English may be left out. A run the front matter says "stood by rule" is identified here (page.line and the printed words), never "not identified": the coordinator lists them in your brief's header or you find it by the Latin. Plate readings and fixes to the Latin (stray stops that were ink flecks) are recorded
there.

## Side-notes

None: Poole's English margin is not reproduced (see The volume).

## Finish

1. `status: translated` in the front matter (nothing else changes there).
2. `.venv/bin/python scripts/w3/lint.py chunks/civ-dom-1/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 660 rows these chunks use; the full file is GLOSSARY.md)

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
| pars peregrinans; peregrinari | the pilgrim part; to be a pilgrim | Augustine's *peregrinatio* (Ench. 56). Pilot. |
| predestinatus, -i | the predestinate (sg. "a predestinate [person]") | Never "the elect", which is *electi* and gets "the elect". |
| prescitus, -i | **the foreknown** | ⭐ Wyclif's technical term for those God foreknows will be damned. It is **not** "the reprobate" (*reprobi* → "the reprobate"). Explain it in a note at its first occurrence in **each work**. The English word misleads on its own and Penn explains it only once (T. p. 361 n. 12). Pilot. |
| presciencia | foreknowledge | |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| corpus Christi misticum | the mystical body of Christ | |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. Ruled 2026-09-28 (10 sites). |
| sacerdotes vulgares | common priests | The adjective; kept apart from *vulgares*, "the common people". Ruled 2026-09-28 (2 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. Ruled 2026-10-01 (≈22 sites in *De ecclesia*; first *Eccl.* 10.12). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | Ruled 2026-10-02 (85.8). |
| adolescentula | young maiden | Song 1:2, 6:7 (DR "young maidens"). Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. Ruled 2026-10-02 (89.27, 90.7). |
| regalia | regality | The king's royal right. Ruled 2026-10-02 (*Eccl.* 148.3, 151.12, 152.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| exempcio | exemption | Ruled 2026-10-02 (*Eccl.* 9). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.3, 3.30). |
| panis / vinum | bread / wine | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.8). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| claritas (of the glorified body) | clarity | The dowry of the glorified body (with agility, subtlety, impassibility); not "brightness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c). |
| tegumentum | covering | The sacrament as the body's sign or covering. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.11). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 29.23). |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| baptiste signorum | baptizers of the signs | Not "Baptists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.29). |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.23–25). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 116.28). |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.1). |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.27). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| pena talionis | penalty of retaliation | The accuser's penalty in canon law. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 156.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| usus (ecclesie) | use | A church's customary practice or way of speaking, and by play its liturgical Use. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.25 ff.). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |
| invinacio | invination | Beside *inpanacio* "impanation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 221.20). |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
| regnum | kingdom | Every sense: the political state as well as the kingdom of God and scripture's kingdoms. Not "realm". Wilson, Ruled 2026-09-28 (27 sites). |
| dominacio | exercise of lordship | Kept apart from *dominium*. Ruled 2026-09-28 (6 sites). |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Ruled 2026-09-28 (22 sites). Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| consuetudo | custom | Ruled 2026-09-28 (28 sites). |
| magnates | magnates | Ruled 2026-09-28. |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| titulus | title | As in title to property. |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| vicarius deitatis / vicarius humanitatis Christi | vicar of the Godhead / vicar of Christ's humanity | King and priest respectively (*Dial.* 2.14–16; *Off. reg.* 13, 137). Pilot. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| ditare | to enrich | Kept apart from *dotare*, endow. Ruled 2026-09-28 (coordinator, delegated) (21 sites). |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| sacramentalia | sacramentals | Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| beneficium ecclesiasticum | ecclesiastical benefice | Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| commercium; commercari | trade; to trade | Ruled 2026-09-28 (21 sites). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| vulgares | the common people | The third estate. Not "the vulgar". Pilot. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. Ruled 2026-09-28 (*Dial.* 7.5, 7.8). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). Ruled 2026-10-02 (*Eccl.* 128.3). |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). Ruled 2026-10-02 (145.19). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). Ruled 2026-10-02 (*Eccl.* 162–165; as earlier chunks). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (the betrayer, Judas). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| donatorius | donee | The recipient of a *donacio*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| rebellio penalis | penal rebellion | The flesh's rebellion as the penalty of sin (Rom 7); a C note at first use. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). Ruled 2026-09-28 (11 sites). |
| credulitas | credence | With *credere*, believe (*Dial.* 23.17–24.4). Ruled 2026-09-28. |
| argumentum topicum | topical argument | Merely probable, not demonstrative. Ruled 2026-09-28 (4 sites). |
| medium inductivum | a middle term that leads on | Ruled 2026-09-28 (*Dial.* 25.5). |
| ars obligacionis | the art of obligation | The disputation genre *de obligationibus*. Ruled 2026-09-28 (2 sites). |
| assumptum | the assumption | The premiss taken for the argument. Ruled 2026-09-28 (3 sites). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). Ruled 2026-09-28 (coordinator, delegated). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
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
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| propositio copulativa / disiunctiva | conjunction / disjunction | Not "copulative proposition" (T. p. 365). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). Ruled 2026-09-28 (*Dial.* 4.15). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. Ruled 2026-09-28 (41 sites). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| reditus | revenue(s) | Ruled 2026-09-28 (23 sites). Exception: *Dial.* 18 (ch. 9 n5), *reditus* = the clergy's "return" (to wealth), on *revertatur* 15.9 / *redire* 15.21; the note gives "revenue" as the alternative. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| formido (*sine / cum formidine*) | misgiving | The scholastic "fear of the opposite" that qualifies assent; "fear" only where it is plainly the emotion. Ruled 2026-10-01 (19 sites in *De ecclesia*; first 5.24). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| fucus | disguise; pretence | CONTEXTUAL. "Disguise" of hypocrisy, its recurring use (*Eccl.* 51.23, 53.24). "Pretence" of a specious argument (*ex isto fuco concluditur*, *Pot. pape* 12-f). Ruled 2026-10-02; merged with the *Pot. pape* row 2026-10-12. |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. Ruled 2026-10-02 (60.18). |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). Ruled 2026-10-02 (73.11). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. Ruled 2026-10-02 (76.29, 76.34). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). Ruled 2026-10-02 (*Eccl.* 104.23 ff., 107.23). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. Ruled 2026-10-02 (146.11). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| distribucio accomoda | accommodated distribution | The logicians' term. Ruled 2026-10-02 (268.19). |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). Ruled 2026-10-22 (Wilson; *Incarn.* 5.15). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.8). |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.1). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). Ruled 2026-10-22 (Wilson; *Incarn.* 7.1) as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 14.11). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 16–17). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 24). |
| nedum | not only | "Let alone" where the sense is a fortiori. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21, 24). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| exinanicio / exinanire / inanicio | emptying / empty | Phil. 2:7 (Douay "emptied himself"); *inanicio* (*Incarn.* 33) the same. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| regnacio | reigning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| spoliare / spoliacio | despoil / despoiling | Of hell. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 31–32). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| universitas creaturarum | the totality of creatures | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| diccio (logical) | word | A single term in a proposition. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.3). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| intransitive | intransitively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 45.28). |
| dos immortalitatis | dower of immortality | Of the glorified body. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.24). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| communicacio ydiomatum | communication of idioms | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.1). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| Doctor Subtilis | the Subtle Doctor | Scotus. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.24). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| forma totalitatis | form of totality | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.7). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| construccio synecdochica | synecdochic construction | Beside *synecdochica locucio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.5). |
| carneus / carnalis | fleshy / carnal | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.21). |
| moderniores loquentes | the more modern speakers | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 59.21). |
| ampliativus | ampliative | Beside *ampliacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 57.29). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| mobilis / mobilitas | movable / movability | Of Christ's humanity (ch. 7). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.11). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| predicacio synecdochica | synecdochic predication | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.27). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 107, 116). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| significatum | significate | Kept apart from *signatum* "thing signified". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 111). |
| sermo vocalis | the spoken word | Against *Sermo* "Speech", the divine title. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 113). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| reputacio | estimation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habicio | holding | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 119.7). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| exemplaria / exemplata | exemplars / things exemplified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.6). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 145.23). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 142.10). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 146.33). |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 151.17). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.25). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| doctores signorum | the doctors of signs | The logicians who reason from terms, not things. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.26). |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| fruicio | fruition | The enjoyment of God in beatitude. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| accidens absolutum | absolute accident | Quantity and quality, against relative accidents. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| vicem supplere / vicis supplecio | supply the place / the supplying of a place | God supplying the place of a second cause. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 187.26). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.1). |
| transsubstanciacio | transubstantiation | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.10). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 197.1–7). |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 196.18). |
| universitas creabilis | the creatable totality | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 199.5). |
| multiplicacio dimensionalis | dimensional multiplication | One body in several places by its dimensions. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.6). |
| proporcio racionalis | rational proportion | The mathematical ratio. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 207.7). |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.5). |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.23). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| nomen appellativum | appellative name | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.29). |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 214). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 216.14). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 221.20). |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 225.6). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| signum reduplicatum | the reduplicated sign | The reduplicative word (*secundum quod*, *in quantum*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 230.23). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| infirmitas (of Christ's flesh) | weakness | Ruled 2026-10-22 (Wilson; *Incarn.* 5.31–6.11). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| realiter | really | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "actually". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| invisibiliter | invisibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 1.4–2.5, review b1). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| predicacio ydemptica / tropica | identical / tropical predication | The treatise's key pair; *tropica* kept apart from *figurative*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.21). |
| accidens sine subiecto | accident without a subject | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.19). |
| substancia | substance | Beside *substancia prima / secunda*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.14). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.5). |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.4). |
| locucio tropica | tropical speech | With *predicacio tropica* "tropical predication". Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 4.26). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.16). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| sensacio | sensation | One of the five. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 20.18). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| sentire (an opinion: sensit quod) | hold | Of a doctor's or church's opinion; the "perceive" row is the sacrament sensed. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 30.30, 31.18). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| elicere | elicit | Of an act of will or judgement. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 44.5). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| cedere (in) | give way (into) | Of the bread passing into the body. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 58.3, 60.9). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.1). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| famosius | as best known | The adverb of *famosior*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 90.15). |
| insensibiliter | imperceptibly | Beside *insensibilis*; the opposite of *sensibiliter* "perceptibly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e). |
| essencialiter | essentially | A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| locucio effectiva | effective speech | The words of institution that do what they say. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 115.10). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 128.24). |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.7). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 149.13). |
| utrobique | on both sides | In citation formulae and argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 148.21). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.9). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| ponderacio | weighing | Beside *ponderositas* "heaviness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.17). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| qualitas prima | first quality | Hot, cold, wet, dry. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 197.24). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| sensus tropicus | tropical meaning | As *sensus* (of words) "meaning". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 217.22). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| verba adiectiva | adjectival verbs | Grammar: set against the substantive verb *est*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 230.22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| predicatum infinitum / finitum | infinite / finite predicate | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 235.29). |
| qualitas secunda | second quality | Beside *qualitas prima*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 236.11). |
| dos subtilitatis | dower of subtlety | Beside *dos immortalitatis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 243.28). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.9–10). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| argumentum temptativum | tentative argument | Aristotle's *peirastic* argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 256.4). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
| eviternitas | eviternity | Kept apart from *evum* "aeviternity" and *evitas* "aeveity". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 266.19). |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| insensibilis | imperceptible; of a thing that cannot feel, without sensation | Two senses by referent: what cannot be perceived / what cannot perceive (*lapis insensibilis*, *Dial.* 56.3). Kept visibly paired with *sensibilis*. Ruled 2026-09-28 (3 sites). |
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| sub divo | in the open air | The refrain of cap. 21. Ruled 2026-09-28 (10 sites). |
| affectare | to desire | Kept apart from *affeccio*, affection. Ruled 2026-09-28 (3 sites). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| autonomatice / antonomastice | by antonomasia (pre-eminently) | Pilot (*Eccl.* 1.16) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). Ruled 2026-09-28 (8 sites). |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| mendicacio; mendicare; mendicitas | begging; to beg; beggary | Kept apart; *mendicitas* is DR's "beggary" (Prov. 30:8). Ruled 2026-09-28. |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| ditarius | almsman | The one enriched by the alms (cf. *ditare*, §B). Ruled 2026-10-02 (*Eccl.* 13). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. Ruled 2026-10-02 (*Eccl.* 14). |
| mundialis (noun) | worldly man | Beside *mundialitas*. Ruled 2026-10-02 (*Eccl.* 14). |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Ruled 2026-10-02 (*Eccl.* 14). Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| redempcio temporalium | redemption of the temporal goods | Chapters buying back seized goods. Ruled 2026-10-02 (*Eccl.* 15, 340.15). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| redempcio (of a sentence) | redemption | Buying off a penalty; kept apart from *redempcio temporalium*. C note at first use. Ruled 2026-10-02 (*Eccl.* 15, 352.1). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| dii subterranei | gods beneath the earth | Ruled 2026-10-02 (*Eccl.* 15, 357.30). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| potencia absoluta | absolute power | Ruled 2026-10-02 (*Eccl.* 16, 375). |
| presbiteri conducticii | hired presbyters | Ruled 2026-10-02 (*Eccl.* 16, 374). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| collacio | CONTEXTUAL: conferral / collection | "Collection" in *collacio proprietatum* (the personal properties gathered, *Incarn.* 129.31; coordinator 2026-10-22). Of a gift or endowment "conferral"; paired with *ablacio* "taking-away". Ruled 2026-10-02 (*Eccl.* 16, 385–386). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| argumentum ad hominem | argument to the man | Ruled 2026-10-02 (*Eccl.* 17, 405.13). |
| pars quantitativa | quantitative part | Ruled 2026-10-02 (*Eccl.* 17, 406–407). |
| ecclesia nuncupativa | the church in name only | Ruled 2026-10-02 (*Eccl.* 17, 408.27). |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). Ruled 2026-10-02 (*Eccl.* 18, 415–416). |
| falsarius | falsifier | The opponent's epithet. Ruled 2026-10-02 (*Eccl.* 17, 414.6). |
| unum per accidens | one by accident | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| persona successiva | successive person | Ruled 2026-10-02 (*Eccl.* 17, 414.1). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| circumscriptive | circumscriptively | Ruled 2026-10-02 (*Eccl.* 18, 423.24). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| equivoce | equivocally | Ruled 2026-10-02 (*Eccl.* 19, 444; as in 05-a, 06-b, 06-f). |
| gracia gratificans | grace that makes pleasing | Ruled 2026-10-02 (*Eccl.* 18, 441.8). |
| deputacio | deputation | Ruled 2026-10-02 (*Eccl.* 19, 443.34). |
| responsalis | the respondent | Ruled 2026-10-02 (*Eccl.* 19, 445.24). |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). Ruled 2026-10-02 (*Eccl.* 19, 445.23). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| indisposicio | unfitness | Noun of *indispositus*. Ruled 2026-10-02 (*Eccl.* 19). |
| evidencia topica | topical evidence | Pairs with *argumentum topicum*. Ruled 2026-10-02 (*Eccl.* 19). |
| porisma | porism | A consequence drawn from a principle; kept apart from *corollarium* "corollary". Ruled 2026-10-02 (*Eccl.* 19, 462.22). |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. Ruled 2026-10-02 (*Eccl.* 19, 463.15). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| affidacio | affiance | Betrothal by plighted trust; keeps the play on *confidit*. Ruled 2026-10-02 (*Eccl.* 20, 475.22). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. Ruled 2026-10-02 (*Eccl.* 20, 481.14). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. Ruled 2026-10-02 (*Eccl.* 21, 498.31). |
| signaculum | seal | Ruled 2026-10-02 (*Eccl.* 21, 500.21). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pars integralis | integral part | Ruled 2026-10-02 (*Eccl.* 21, 514.15). |
| res sacramenti | reality of the sacrament | Ruled 2026-10-02 (*Eccl.* 21, 511.8). |
| gracie gratis date | graces freely given | Kept apart from *gracia gratificans*. Ruled 2026-10-02 (*Eccl.* 21, 512.13). |
| baptismus flaminis | baptism of the Spirit | Ruled 2026-10-02 (*Eccl.* 21, 514.24). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| sacerdotes annales | annual priests | Priests hired to say masses for a year. Ruled 2026-10-02 (*Eccl.* 22). |
| perfeccio secunda (mundi) | second perfection | Ruled 2026-10-02 (*Eccl.* 22). |
| oracio absoluta / condicionata | absolute / conditional prayer | Ruled 2026-10-02 (*Eccl.* 22). |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`). Ruled 2026-10-02 (*Eccl.* 22); merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | Ruled 2026-10-02 (*Eccl.* 22). |
| liga | league | Ruled 2026-10-02 (*Eccl.* 22). |
| affeccio naturalis / deliberativa | natural / deliberative affection | Ruled 2026-10-02 (*Eccl.* 22). |
| beatitudo circularis | circular blessedness | Hostiensis's term. Ruled 2026-10-02 (*Eccl.* 22). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| reatus pene | liability to punishment | Ruled 2026-10-02 (*Eccl.* 23, 552.4). |
| copia / habundancia | plenty / abundance | Ruled 2026-10-02 (*Eccl.* 23, 553.15, 555.20). |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| premium accidentale | accidental reward | Ruled 2026-10-02 (*Eccl.* 23, 565.6). |
| venia | forgiveness | Kept apart from *condonacio* "pardon". Ruled 2026-10-02 (*Eccl.* 23, 573.4). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. Ruled 2026-10-02 (*Eccl.* 23, 575.31). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. Ruled 2026-10-07 (*Pot. pape* 23.17). |
| Ardmacanus; dominus Ardmacanus | Armachanus; the lord of Armagh | Richard FitzRalph. The bare name stays "Armachanus" (as in *De ecclesia*); with *dominus* "the lord of Armagh" (card). Ruled 2026-10-07. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| trahere in consequenciam | draw into a precedent | The legal idiom; *consequencia* stays "inference". Ruled 2026-10-07 (*Pot. pape* 94.13). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| Lincolniensis | Lincoln | Robert Grosseteste, bishop of Lincoln (S note at first occurrence), as in *De ecclesia*. Ruled 2026-10-07 (*Pot. pape* 59.8). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| correpcio fraterna | fraternal correction | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-i). |
| dileccio | love | Kept apart from *caritas* "charity". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| generalis attornatus | general attorney | Legal term (a proctor with general powers). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 140.10). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| sessiva / sesina | seisin | *Sesina* the spelling at *Incarn.* 33. So the manuscripts (Loserth 170.8, *ita cod.*); feudal possession that perfects a title. Ruled 2026-10-08 (coordinator, delegated). |
| heresis realis | real heresy (heresy in deed) | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 159.13). |
| eleccio equivoca | equivocal election | Ch. 8's two elections (God's and men's). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 177.4). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| infundabilis; infundabiliter | without foundation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 195–196). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| pompare; pompacio; pompa | boast; boasting; boasting | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 204.11). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| eleccio passiva / activa | passive / active election | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 254.31). |
| equivocacio | equivocation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.1). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| penalis | hard, of hardship | Beside *penalitas*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 280.20). |
| episcopus Nullatensis | a bishop "of Nowhere" | Ruled 2026-10-02 (*Eccl.* 23). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| correptibilis | open to reproof | Beside *corripere* "reprove". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 301.3). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| sacramentum cesareum | caesarean sacrament | Ironic. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 320.23). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| provisio (papal) | provision | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* ch. 12). |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.31). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| gravandi | those to be charged | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 360.24). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| papatus; racio papatus | papacy; the nature of the papacy | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 365.17). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| diccio procuratoria | proctorial pronouncement | C note gives *dicio* "authority" as the alternative. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 386). |
| ars cesarea | the caesarean art | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| servitus ydolorum | servitude of idols | Beside *servitus laboris*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| ingeniacio | wit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 394). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.28). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| sentire (the sacrament, the body) | perceive | "sense". As *sensibilis* "perceptible". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.10, 1.17). |
| postponere | set aside | "put after". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.8). |
| fingere (a miracle) | feign | "imagine". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.14). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| adopcio (positus in adopcione) | choice | The root sense *adoptare* "choose"; not "adoption". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 175.27, 176.17). |
| rima | chink | Wyclif's figure for a loophole. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.21). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| vertibilis | turnable | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291.6). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| signum vicarium | vicarial sign | Beside *sensus vicarius*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.14). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 316.12). |
| pompaticus | boastful | Beside the *pompare* row. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 09-l). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| penitencia (the sacrament) | penance | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| doctor decretorum | doctor of decrees | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| anterioracio | putting before | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.27). |
| reditus (a coming back) | return | Apart from the *reditus* "revenue(s)" row. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.29). |
| salutare (arguments) | greet | Ironic: to touch on in passing. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.1). |
| infideliter | faithlessly | Ruled 2026-11-09 (coordinator, delegated; *Quest.* 347.17). |
| famose | in the well-known way | The positive beside *famosius*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.24). |
| signum materiale | material sign | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 49.13). |
| exemplari | be modelled | Beside *exemplaria / exemplata*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.15). |
| concordancie (legum) | concordances | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.29). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 11-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-11-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-11-a
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "73.4–77.33"
divisions: "cap. 11 (heading 'XI.' at 73.0); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1381 words; 1377 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 4 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n112–n116 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 11, part 1: [TITLE]

## ¶1 · 73.4–73.19

> [p. 73] Ulterius pro istis duabus claris veritatibus, quantum pronunc expedit, argumentatur contra istas tripliciter. Videtur primo contra sentenciam quod omnis prelatus, alteri ex vocacione Dei prepositus, sit cuilibet sue iurisdiccioni subiecto vere dominus; et sic, rex constitutus super gentes et regna (ut dicitur Ieremie i. 10), nedum foret dominus, sed eciam rex eorum: quod tripliciter videtur esse falsum; ‘primo ex doctrina sacri canonis, quo inhibetur prelatis subditis dominari. Nam 1 Petri v. 2 prelatis dicitur, Pascite qui ‘in vobis est gregem Dei; et sequitur, non dominantes in ‘clero. Secundo confirmatur ex testimonio Originis super ‘idem Ieremie iam allegato, dicentis, Hic (inquit) committitur ‘prophete officium predicandi, non dominium possidendi: tercio ‘ex hoc quod homines essent sibi reciproce domini et servi; ‘consequens inpossibile, cum tunc eadem persona esset ‘simul inferior et superior se ipsa.’

[ENGLISH]

## ¶2 · 73.20–74.31

> [p. 73] Hic oportet notare distinccionem in principio tractatus de Divino Dominio, capitulo tercio, declaratam, quod aliud est dominium divinum, aliud angelicum, et aliud humanum: ipsum autem subdividitur, cum aliud civiliter coactivum, et aliud ewangelice regimentum; primo modo non debet ecclesiasticus dominari, sed secundo modo debet quilibet Christianus modo suo dominari cuilibet; et sic prophete erant reges eorum quibus a Deo preficiebantur, et prelati tempore legis gracie sunt reges eorum quibus spiritualiter sunt prefecti, et tanto verius quam reges seculi, quo officium regendi exercent in animam. Alii vero ad regimen corporale primo [p. 74] respiciunt; scio tamen quod mundani cum vulgo, solum acceptans sibi famosius, vocant solum regem, potentem seculi communitatis, principaliter ac corporaliter humanitus regitivum; et diversificantur plurimum (ut in Hibernia quilibet capitaneus generacionis alicuius dicitur rex eorum; in Anglia vero et alibi solum dicitur rex ille qui capitaliter et politice regit provinciam sive regnum): et correspondenter ad reges vel regulos quoad corpus, oportet esse reges animorum secundum ordinem se habentes; et sicut reges gencium utuntur iuribus civilibus pro suo regimine, ita debent reges spirituales uti pro suo regimine lege ewangelica inpermixte. Et sic intelligenda est Scriptura quandocunque attribuit Christo titulum regnandi vel nomen regis, ut patet inferius capitulo xvi. Verumtamen notandum quod in isto genere regnandi Christus Dei filius naturalis dicitur autonomatice et equivoce in comparacione ad alios filios adoptivos, quia ipse capitaliter, cum sit caput ecclesie, et alii ministraliter ut ballivi; in cuius signum tam crebro vocati sunt ministri Christi in Scriptura canonica, et precipiuntur, Marc. vi. 8, non baculum sed virgam ferre in exercendo predicacionis officium, ad denotandum quod sunt balivi Domini, habentes potestatem regendi subiacentes et sumendi stricte quantum alimenta et tegumenta exigunt de subiectis, et non ad regnum civile onuste et superflue pompando cum baculis. Unde Math. x. 10 et Luc. ix. 3, prohibentur huiusmodi grosse virge, ut exponit Augustinus xx. de Concordia. Ex istis colligitur quod Scriptura sacra, Origenes, Augustinus, et quotquot alii negaverunt dominium vel regnacionem a viris ecclesiasticis, intelligendi sunt de dominio civili coactivo, quod in penam peccati introductum est et viris ewangelicis propter eius inperfeccionem interdictum est.

[ENGLISH]

## ¶3 · 74.32–75.13

> [p. 74] Sed ne videar ex propriis fingere istam sentenciam, declaro istam tripliciter: primo ex hoc quod non est racio quare prefectus communitatis regimini quoad corpus foret exinde rex eiusdem, quin a maiori vel pari prefectus sibi in [p. 75] spiritualibus foret proporcionaliter rex eiusdem; sic enim vocatur Christus rex, et consequenter eius vicarii: aliter enim non foret sacerdos in eternum secundum ordinem Melchisedech, qui simul fuit rex et sacerdos, ut diffuse prosequitur apostolus, Hebr. v. et infra. Huic sentencie alludit beatus Petrus (1 Petri ii. 9), sic inquiens: Vos estis genus electum, regale sacerdocium; ubi patet attendenti quod prelati, ymmo omnes Christiani, debent simul esse episcopi atque reges, quia ad minimum superintendendo sensibus se ipsos regere: ymmo, cum prius debent naturaliter ministrare sacram doctrinam ac eciam sacramenta, quam cohercendo regem, ideo signanter est in dicto Petri sacerdocium substantive suppositum et regale mobiliter adiectum.

[ENGLISH]

## ¶4 · 75.14–76.8

> [p. 75] Secundo confirmatur ex hoc quod minister vel servus, in quantum huiusmodi, respicit dominum relative; sed quilibet Christianus debet reciproce alteri ministrare, ergo et esse reciproce servus et dominus. Minor patet ex doctrina Christi (Luc. xxii. 24–27) sedantis contencionem inter discipulos, quis eorum videretur esse maior, per istam sentenciam quod Christianus, in quantum humilior atque in officio ministrandi diligencior, sic est maior. Unde, distinguendo dominium civile et ewangelicum (ut tactum est superius) atque secludendo ab eis civile dominium, ita dicit, Reges gencium dominantur eorum, et qui potestatem habent super eos benefici vocantur: vos autem non sic. Ecce primo quod civile dominium est ritu gencium introductum, et potestas coactiva ex consuetudine et consensu acceptata est a populo racionabiliter commendata, quia Rom. xiii. 4, quod non sine causa portant gladium: sed quia oportet discipulos Christi, si voluerint ipsum sequi, excellenciorem modum dominandi addiscere, adicit negativam, que generaliter obligat et prosemper, dum dicit, Vos autem non sic: et tercio tradens regulam dominandi, subdit expressius, Marc. x. 43, 44, Quicunque voluerit fieri maior, erit minister vester, et qui primus voluerit esse in vobis, erit omnium servus; et subdit racionem [p. 76] huius, nam filius hominis non venit ministrari sed ministrare, ut dicitur Math. xx. 8. Ex quo patet quod volens sequi doctrinam Christi in opere et sermone, obligatur ad faciendum similiter. Et hinc sumpsit beatus Gregorius et alii sancti pape evidenciam vocandi se non patres sanctissimos sed servos servorum Dei, non fingendo mendacia sed verba ministerio conpensando. Et patet quod dominus et servus ewangelicus non repugnant sed pocius se invicem consequuntur.

[ENGLISH]

## ¶5 · 76.9–77.4

> [p. 76] Unde ad pauca respiciunt qui dicunt quod ‘domini temporales et non viri ecclesiastici proprie dominantur, pro eo’ quod fingunt ‘quod dominium, ut huiusmodi, sapit violenciam ‘coactivam.’ Idem videtur enim sic dicere et inponere Christo vel nature quod institucio sua sit solum inpropria et tradicio hominum propria atque vera; sed quid insanius? cum, notata racione positiva dominandi, in quantum perfeccionem sapit, habet verius et proprie esse ex opere creacionis et recreacionis quam ex ficticia vel deputacione peccancium cecatorum. Ideo econtra debet Christianus asserere quod divites trahentes iniuste Christicolas ad iudicia, sicut et quicunque solum civiliter dominantes, false vel inproprie dominantur; econtra presbiteri, imitatores Christi, tamquam filii carissimi: cum primi solum ex titulo humane iusticie, alii dominantur ex titulo Salvatoris. Et quod additur racioni proprii dominii, ‘sapere violenciam vel peccatum,’ falsum assumitur; cum Deus propriissime dominatur universitati create, quilibet innocens vel iustus dominatur toti mundo sensibili et beati regnant tamquam veri reges super omnia bona Dei. Et correspondenter de servicio vel ministerio est censendum sic: quod civilitas sive penalitas per accidens, racione peccati, advenit servicio et facit ipsum recedere a vera et propria racione; angeli enim serviunt Deo et homini, sicut corpus et totus mundus sensibilis spiritui creato existenti in gracia, sine violencia vel racione huiusmodi coactiva. Sed scio quod mundani temporalibus inviscati, audito de servo vel domino, statim ex infirmitate puerili applicant ad illos qui sunt constituti [p. 77] humanitus, et locucionem de dominio vel ministerio ewangelico abiciunt tamquam vanam; non sic autem Christi discipulus vel sacre Scripture professor qui vel salutem anime vel universaliter in racionibus exemplaribus naturas considerant.

[ENGLISH]

## ¶6 · 77.5–77.33

> [p. 77] Tercio confirmatur catholice ex regula indispensabili Christiane religionis qua scimus quemcunque Christianum, in quantum est donis Dei fertilior, in tantum debet esse aliis membris Christi servitute subieccior et per consequens magis servus. Argumentum patet per hoc quod quilibet servus Dei ad hoc recipit hec dona, ut aliis membris corporis Christi mistici subministret, in tantum quod aliter abutitur datis Dei; sed cuicunque aliquis subministrat, eius servus efficitur et alius eius dominus; ergo omnes Christiani debent ex regula sue professionis adinvicem esse domini atque servi. Confirmatur ex hoc quod de quanto quis magis obligatur ut serviat, de tanto efficitur magis servus. Nec abhorreat Christianus naturam servi, eciam quoad fratres; cum Christus (Math. x. 24 et Marc. x. 43, 44) ex ministerio concludit quod ministrans, in quantum huiusmodi, sit servus homini ministrato; et angelus, Apoc. xxii. 9, confessus est se esse conservum discipulorum Christi; et peccator dicitur servus peccati (ut patet Rom. viii. 21 et vi. 17); et sic corpus servit anime; et omne ministrans alteri, vel natura inferius iuvans sive proficiens, servit sibi. Ista ergo est regula Christiane religionis, qua observata non esset necesse aliam superaddere, scilicet quod serviant sibi reciproce: et id docet vicarius Christi, 1 Petri ii. 13, Subiecti (inquit) estote omni creature propter Deum; et apostolus, Ephes. v. 21, Subiecti estote invicem in timore Christi; et ad Rom. xii. 10, precipiuntur viri apostolici quod sint honore invicem prevenientes, quod fit quandocunque quis meritorie iuvat fratrem ad portandum onus ecclesie, redendo sponso amorem debitum: unde et precipit apostolus, Alter alterius onera portate (ad Galat. vi. 2).

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 73: *erant* (zoomed: print = bt (single r)) [AGREE]
  - 75: *(1* (old-style 1 Petri; take bt) [AGREE]
  - 76: *constituti* (print breaks consti-/tuti at line end [coord: line-end fragment → whole word]) [SUB]
  - 77: *quod* (print: per hoc quod quilibet servus) [OMIT]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 73:
[tesseract, page foot below the text; rough]
6. sentenciam conieci : cod, 24m , 8. subiecto : cod. subzecte.
I5. Orig. in lerem, Hom. i. § 7 (vol. iii. 128 et seq., ed. C. Delarue,
Paris, 1740, folio). The quotation gives the sense of Origen’s argu-
ment, but does not answer exactly to any sentence of it.
20. De Dom, div. i. 3: cod. Vindob. 1339, f. 5 A, 5.

p. 74:
2. vocant: cod. vocat. 4. regithntm : cod. regitivam. diversificantur
e. coni. d. Herzberg-Fraenkeli : cod. dnisificanUtr.

p. 75:
[tesseract, page foot below the text; rough]
31. addiscere : cod. adzscere.
22. V. supra, f. 24 A.

p. 76:
[tesseract, page foot below the text; rough]
15. post zz quantus, inguit legitur, id quod (utpote glossam pro zz guantum)
omittere non dubitavi. 29. civilitas : cod, czvzlis.

p. 77:
10. hoc: cod. hec. 15. quodm cod. bis legitur. 20. xxii. : cod. 9.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 73: to our | Pascite qui | in vobis esl gregem Dei; | ?wn dorninantes in | prophete officium tredicandi, non do?nittium possidendi: | Preiiminary * 1 L Distmciion: | subiectoi co&.subiecte.
p. 74: Answerto the
p. 75: sacerdos in cternu?n secundum ordinem Melchisedcch, k ™s s | Vos eslis genus electum, regale sacerdocium ; | quis eorum viderctur esse maior, | Reges gencium dominanfur eorum, et qui polestatem habent supcr cos bencfici 2$vocan/ur : vos aulem non sic. | Vos autem non sic: | Quicunque voluerit fieri maior, erit minister vesier, ei qui primus l^volucrit esse in vobis, eril omnium servus ;
p. 76: nam filius hominis non venit ministrari sed ministrare, | in quantum, inquit | iu quautum)
p. 77: estote omni crealure propter Deum; | Subiecti estote invicem in timore Christi; | honore invicem prevenientes, | Alter alterius onera portate
```

---

## Chunk 11-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-11-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-11-b
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "77.34–80.7"
divisions: "cap. 11 (heading 'XI.' at 73.0); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "639 words; 637 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n116–n119 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 11, part 2: [TITLE]

## ¶1 · 77.34–78.23

> [p. 77] Sed adhuc non deprehenditur fucus sophisticus supra tactus, quod homines, reciproce se maiores et minores, sint [p. 78] sibi invicem servi et domini. Solucio vero stat in hoc quod omnis homo cum sit duarum naturarum, utraque (scilicet corpus et anima) servit sibi ipsi et cuilibet iusto, si sit in gracia; et sic secundum naturam corpoream est inferior quam ipse vel alius frater suus est secundum spiritum, et sic est servus ac dominus sui ipsius. Et sic diceret logicus quod non oportet, si servus, in quantum talis, sit secundum aliquam naturam inferior quocunque domino suo, quod simpliciter sit ipso inferior; sed satis est quod secundum racionem qua servit. Verumtamen logica Scripture est concedere quod Christicole invicem servientes sunt sese maiores; et exinde non sequitur quod sint maiores quam sunt secundum aliquam racionem, sed sufficit quod sint reciproce alique raciones precellencie. Unde maioritas et minoritas ewangelica propter suam spiritualitatem, sicut dominium et servitus ewangelica, non repugnant: unde Veritas, Luc. xxii. 27, dicit quod Maior est qui recumbit, et tamen se ipsum dicit in medio stare ministrantem; et sic ille qui se ipsum exinanivit inferioravit se suis discipulis. Unde apostolus, ad Philip. ii. 2, 3, docet hanc regulam ecclesiasticam sub hiis verbis, Implete gaudium meum, ut idem sapiatis, eandem caritatem habentes, unanimes, id ipsum sencientes, nichil per contencionem neque per inanem gloriam sed in humilitate superiores sibimet arbitrantes.

[ENGLISH]

## ¶2 · 78.24–79.5

> [p. 78] Et revera ista sola regula sufficeret ad fundare religionem congruam toti mundo; sed in hoc gravatur Christicolla quod quilibet sit dominus, cum ecclesia canit de Deo, Tu solus Dominus, hoc dicitur quod dominus dicitur equivoce de Deo et aliis (ut patet, de Divino Dominio, capitulo ii.). Unde si hoc moveret, nec concedendum esset quod aliquis preter Deum sit magister, quia Math. xxiii. 10, dicitur, Nec vocemini magistri, unus est enim Magister vester; et tamen sanctum vas eleccionis, 2 ad Thim. i. 11, dicit se magistrum gencium: [p. 79] possunt eciam viri ecclesiastici et bene et male vocare se dominos; male blasphemando quod ex se sint domini vel usurpando sibi civile dominium, et bene effectuantur domando rebelles regule Christiane: unde quod licet Christianis reciproce vocare se dominos.

[ENGLISH]

## ¶3 · 79.6–80.7

> [p. 79] Ex hoc evidet quod sancti doctores, ut Augustinus, Ieronimus, et ceteri, in epistolis vocant se dominos; et cum omne mendacium in tam perfectis viris cum tanta deliberacione conscriptum foret mortale peccatum, verisimile est quod sint sibi invicem domini sicut scribunt. Unde Augustinus in epistola xcii. ad Maximianum hereticum, qui solebat rebaptisare baptisatos, ita scribit: Domino dilectissimo et honorabili fratri Maximiano Augustinus presbyter ecclesie catholice in Domino salutem; et quia stilus talis directus incredulo posset ad scribentis vicium imputari, sic subinfert: Prius quam (inquit) ad rem veniam de qua tue benivolencie scribere volui, tituli huius epistole, ne vel te vel alium quempiam moveam, racionem breviter reddam, de eo quod scripsi, quia (ad Galat. v. 13) scriptum est, Vos in libertate vocati estis, fratres, tantum ne libertatem in occasionem carnis detis, sed per caritatem servite invicem: cum ergo hoc officio litterarum per caritatem tibi serviam, non absurde dominum voco propter unum et vere Dominum qui nobis ista precipit. Dilectissimo eciam scripsi, cum novit Dominus quod non solum te diligo sed eciam ut me ipsum; honorabili vero addidi, non ut honorarem tuum episcopatum, cum mihi non sis episcopus, nec econtra, neque hoc in contumelia dictum acceperis, sed ex animo quo in ore nostro debet esse, est et non. Honorabilem ergo te ex illa regula libenter appello, qua novi te esse hominem et novi hominem ad ymaginem et similitudinem Dei factum, et per consequens ipso iure nature in honore positum; iuxta illud Psalmi xlviii. 13, [p. 80] Homo cum in honore esset, non intellexit. Ecce primo testimonium Augustini fundatum in Scriptura de reciproco dominio. Et nota secundo quod non licet fingere sermones floridos ut quod scribens sit† creature persone ad quam scribitur sancta ex eius pura gracia: et sic de ceteris infundabilibus que ignari inferunt blasphemando; ideo etc.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 79: *tue* (print tue benivolencie) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 77:
10. hoc: cod. hec. 15. quodm cod. bis legitur. 20. xxii. : cod. 9.

p. 78:
26. Tu solus Dominus, from the Gloria in Excelsis in the Missal.
28. De Dom. div. i. 3 : cod. Vindob. i33c>, f. 5 a, b. Most of the ex-
position of the present chapter is closely modelled upon the principles
laid down in the early part of the De Dominio divino.

p. 79:
29. appeilo: cod. apello. 31. xlviii. : cod. 98.
10. August. ep. xxiii. ad Maximinum (vol. ii. 30 E — 31 b).
18. De eo quod scripsi. I leave the text as it stands, because Wycliffe
had probably a bad manuscript of Augustin before him. The editions
have ' Dotnino scripsi,' beginning a new sentence, like 'Diteciissimo,' &c,
below.

p. 80:
8. contra predictam sentenciam ex emendatione 2dae manus in margine additum :
cod. per dictam sentenciam. 24. sunt : Bibl. suae.
4. For persone the text will admit per se : but I do not think that
this makes the sentence, which must be corrupt, any the more intelli-
gible.
9. ' Quod videtur,' scil. 'according to Wycliffe's argument/ an at-
tempted reductio ad absurdum.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 77: estote omni crealure propter Deum; | Subiecti estote invicem in timore Christi; | honore invicem prevenientes, | Alter alterius onera portate
p. 78: Maior esl qui recumbit, | Implete gaudium | meum, ut idem | sapiatis, eandem caritatem habentes, unanimes, | id ipsum sencientes, nichil per contencionem neque per inanem gloriam sed in humililate superiores sibimet arbitrantes. | Nec voceminiio | magistri, unus est enim Magistcr vester: | idem. 20. ecclesiasticam: | grav.it„r:
p. 79: Domino dilectissimo et ho?iorabili fratri Maximiatio Augusti?ms presbyler ecclesie catholice i?i Do??iino salu!e?n ; | Prius quam | ad rem veniam de qua lue benivolencie scribere volui, tituli huius epislole, ne vel le vel alium que?npiam movea?n, racionem breviter redda?n, de eo quod scripsi, quia | scriptum esi, | cum ergo hoc officio lilterarum per caritale?n tibi servia?n, ?ion absurde | voco propter wium et vere Do?ni?iu??i qui ?iobis ista precipil. | eciam scripsi, cum novit Do?ninus quod no?i solum te diiigo sed eciam | ut ?ne ipsu?n ; | vero addidi, non ut honorare??i tuum episcopatum, cum mihi ?ion sis episcopus, ?icc cconlra, ?ieque hoc in conlumelia dictum acceperis, sed ex animo quo in ore nostro debel esse, | ergo te ex ilia regula libenier appello, qua novi te esse hominem el novi ho??iinem ad Z°ymaginem et similitudinem Dei faclum, et per consequens ipso iure nalure in honore positum ; | vel te | viro. addidi non | quod addidi non ad hoc adduii.
p. 80: Homo cum in honore esset, non intellexil. | zo our as- | dives in mundum | dives in | Stulte, hac nocle repetent animam tuam a te ; que autem parasti, cuius erunt ? | est qui sibi thezaurizat et non est in Deum dives. | Est quasi dives cum nihil habeat, et est quasi pauper cum in multis diviciis sil; | Redempcio anime viri divicie sunt; qui autem pauper est, increpacionem non suslinet; | quasi divites:
```

---

## Chunk 12-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-12-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-12-a
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "80.8–84.23"
divisions: "cap. 12 (heading 'XII.' at 80.0); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1204 words; 1202 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n119–n123 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 12, part 1: [TITLE]

## ¶1 · 80.8–81.3

> [p. 80] Secundario principaliter argumentatur contra predictam sentenciam per hoc ‘quod videtur omnes iustos esse eque ‘divites, et per consequens tam Scriptura quam vulgaris ‘opinio de divitibus foret falsa.’ Hic dicitur quod dupliciter dicitur dives satis equivoce, ut dives in mundum et dives in Deum: dives in Deum est cui Deus donat divicias; dives in mundum est qui solum ex titulo mundi habet divicias, cuiusmodi sunt omnes avari. Patet hec distinccio Luc. xii. 20, 21, ubi post parabolam de divite avaro volente ampliare horrea ad proprietarie congregandum, subditur divina sentencia, Stulte, hac nocte repetent animam tuam a te; que autem parasti, cuius erunt? et sequitur Veritatis distinccio, Sic (inquit) est qui sibi thezaurizat et non est in Deum dives. Et sic loquitur Salomon, Prov. xiii. 7, 8, Est quasi dives cum nihil habeat, et est quasi pauper cum in multis diviciis sit; et declarando quod virtutes, non estimacio mundi faciunt vere divitem, ita subdit: Redempcio anime viri divicie sunt; qui autem pauper est, increpacionem non sustinet; ubi patet ipsum intendere quod vere dives et pauper virtutes primo respiciunt, illos autem qui iniuste occupant bona Dei vocat quasi divites: et ista distinccio de divite multum confert ad [p. 81] intelligendum Scripturas, quando quotlibet Scripture sint intelligentes divitem utut in malum, et alique ut sonant in bonum.

[ENGLISH]

## ¶2 · 81.4–82.3

> [p. 81] Patet autem ex dictis istorum diversitas, cum omnis dives in Deum sit vere, large, et utiliter sibi dives; econtra autem dives in mundum sit false vel reputative dives, stricte et dampnabiliter sibi. Primum patet ex hoc quod solum dives in Deum habet verum titulum possidendi; cum, deficiente titulo illius principalis Domini, est omnis dissimiliter occupacio usurpata. Unde Apocal. iii. 17, 18, angelo Laodicie ecclesie dicit Testis fidelis et verus, Dicis quod Dives sum et locupletus, et nullius egeo; et nescis quia tu es miser, et miserabilis, et pauper, et cecus, et nudus. Swadeo tibi emere aurum ignitum et probatum, ut locuples fias et vestimentis albis induaris, ut non appareat confusio nuditatis tue; et collirio inunge oculos tuos ut videas. Ecce, primo, error opinionis mundane quoad suas divicias; et ecce, secundo, medicina faciendi vere divitem, emendo sapienciam caritate formatam (ut supra, capitulo vii.): quia sine caritate, que est vestis nupcialis, non habet aliquis tantum iuste, cum quanto possit carenciam divine donacionis contegere; et consequenter magna confusio est racionali creature nichil habere nisi habicione naturali ut bestie: et tunc cognosceret prius cecatus diviciis quomodo dives in mundum non est vere dives, sed solum dives in Deum quoad largitatem et strictitudinem. Patet ex dictis viii. et ix. capitulis quod omnis dives in Deum est vere dominus universi: ideo dicit apostolus sic divitibus, I Cor. i. 5, In omnibus divites facti estis in illo. Et quoad alium in mundum divitem, dicunt Augustinus et Ieronimus quod Infidelis eciam obulo indiget, cum nullius usum habet. Quoad tercium: Cum omnis predestinatus dives in Deum meretur sibi vitam eternam, omnis autem prescitus, quantumcunque [p. 82] dives in mundum, meretur dampnacionem; patet quam utiles sunt ille divicie et quam inutiles divicie mundialiter usurpate.

[ENGLISH]

## ¶3 · 82.4–82.19

> [p. 82] Et ideo dicit Veritas, Math. xvi. 26, Quid prodest homini, si universum mundum lucretur, anime autem sue detrimentum paciatur? Indubie dampnificacio vel deterioracio est homini quamlibet sic ditari, quia omnis renitencia contra Deum incutit dampnum, eo gravius renitenti, quo plus innititur: sicut nitens inpingere in murum inmobilem, de quanto inpetuosius innititur, de tanto violencius prosternitur; sic nitens ditari contra insuperabilem veritatem fit de tanto pauperior. Oportet enim secundum legem Dei invincibilem, si quis sibi lucrifaciat, quod comodum ex Deo veniat propter observanciam legis sue; ideo, a contrario antecedentis convertibilis consequenti, cum hoc non ex Deo sibi eveniat, se ipsum peccando dampnificat; quia argumentatur: Deus degradatus et in lege sua superatus desineret esse Deus, cum adversarius suus factus Deo potencior reportaret comodum rebellando, et bonum utile contingeret non ex Deo.

[ENGLISH]

## ¶4 · 82.20–83.2

> [p. 82] Non ergo debemus attendere iudicio vel opinioni mundialium reputancium solum suos vere divites, cum Scriptura sacra et vivax racio sentenciant quod quantumcunque gloriosi censeantur divites quoad mundum, si non ex observancia mandatorum ipsas possideant, se ipsos dampnificant, incidant in miserimam paupertatem. Ideo signanter vocat Veritas, Luc. xii. 20, mundi divitem stultum; et subditur racio, quia, nocte peccati, et per consequens ignorancia, precipitanter decidens, spoliabitur anima quam prius perdidit. Nam vitam suam, pro qua stulte sollicitus fuit, diaboli, quos Deus formavit ad illudendum ei false, repetent tamquam suam; et insuper relinquent abusum temporalium ex quibus dampnum percipiet, et iustus comodum omniquaque. Et revera non est maior stulticia quam inniti ad finem aliquem, ut esse divitem, per medium quod patenter inducit oppositum; et ideo mundi prudencia vocatur a beato Iacobo, tercio capitulo, [p. 83] stulticia aput Deum, et per consequens est pure stulticia. Patet totum ex duabus preclaris veritatibus supradictis.

[ENGLISH]

## ¶5 · 83.3–83.17

> [p. 83] Ex istis colligitur quod predicata a sanctis doctoribus non sunt ficta sed verissime demonstrabilia; primo quod divicie in persecucione vel fuga ut umbre fugiunt vel sequuntur. Sicut enim umbra aufugit proporcionaliter se sequentem et insequitur fugientem, sic temporales divicie aufugiunt sine conprehensione possibili affectum, a luce vera prepostere declinantem et istis temporalibus secundum faciem animi innitentem; econtra autem consequuntur ad affectum, ipsas postponentem et faciem ad solem iusticie dirigentem. Istam sentenciam insensati in inferno unanimiter confitentur, sed sensus cecatus voluptatibus et simulacris temporalium nunc non sentit. Patet idem in terminis Sap. v. 8, 9, ubi inter alia sic dicitur: Quid profuit nobis superbia, aut diviciarum iactancia quid contulit nobis? Transierunt omnia ista tamquam umbra.

[ENGLISH]

## ¶6 · 83.18–84.12

> [p. 83] Unde signanter comparat Lincoliensis, Dicto i., amatorem mundialium famelico, qui intrat ortum fructiferum, in quo sunt arbores fructus suavissimos in sumitate ferentes, quorum fructuum umbras proiciunt super spinas, tribulos, et urticas. Ingressus autem declinans ad umbras, manus apprehensione, oris morsu, et lingue gustacione umbram nititur apprehendere, deglutire, et virtutem famelicam saturare, sed reperit in apprehensione punccionem, in morsione laceracionem, et in gustacione inanicionem. Sic, inquit, homo esuriens cibum anime, mundum ingrediens, dum non ista exemplaria virtutum que sursum sunt respicit, sed temporalia super terram, in istis diviciis puncciones sentit spinosas, que sensum mentis consequente dolore ledunt, ut spine, iuxta similitudinem Veritatis, Luc. viii. 14, de semine quod cecidit inter spinas. Quod si mordendo abutitur hiis temporalibus ad suam iactanciam ostendendam, invenit laceracionem affectus, tamquam ad tribulos, que affeccio debet [p. 84] esse continua ad Deum amandum. Quod si tercio degustaverimus voluptates carnalium, manebit affectus finaliter frustratus et urticatus, quia novissima voluptatis huius amara sicut absintium. Si ergo aliquid racionis in nobis vigeret, deberemus per umbras huiusmodi transeuntes reminisci veri boni permanentis, quod umbram talem proicit et sibi inniti subnixius, cum ibi solum sit solida suavitas finaliter quietata; et illa est fructus virtutum anime fundatus in Deo, quam solum iusti violentantes se ipsos per penitenciam rapiunt ascendendo. Et ista est sentencia Veritatis, quod oportet tollendo crucem regnum celorum rapere violenter, ut patet Luc. xiv. et Math. xi. 12.

[ENGLISH]

## ¶7 · 84.13–84.23

> [p. 84] Sed notandum pro acceptacione logice, quod amare dupliciter capitur in Scriptura, scilicet pro desiderare, habere volitum, vel pro velle sibi bonum, et utrumque membrum dupliciter, vel principaliter vel secundarie; unde amare accipitur sepe in Scriptura autonomatice, pro finaliter vel principaliter diligere, et qui sic amat vitam suam vel aliqua transitoria perdit illa, ut dicitur Ioh. xii. 25. Odire eciam accipitur dupliciter, correspondenter opposite, scilicet pro nolle, habere sibi oditum, vel pro velle sibi malum† pene ut sibi serviat; et odit temporalia, cum vult ipsa habere civiliter ut Deo placeat. Et istas significaciones oportet notare pro intellectu Scripture.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 80: *sentenciam* (print sentenciam) [AGREE]
  - 81: *quantumcunque* (print breaks quantum-/cunque at line end [coord: line-end fragment → whole word]) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 80:
8. contra predictam sentenciam ex emendatione 2dae manus in margine additum :
cod. per dictam sentenciam. 24. sunt : Bibl. suae.
4. For persone the text will admit per se : but I do not think that
this makes the sentence, which must be corrupt, any the more intelli-
gible.
9. ' Quod videtur,' scil. 'according to Wycliffe's argument/ an at-
tempted reductio ad absurdum.

p. 81:
9. Dissimiliter. For the construction, compare ' nullis similiter/
infra, p. 118, 1. 25.
19. V. supra, f. 15 D.
30. Cf. supra, pp. 5 seq., 20, n. 13.

p. 82:
35. Actually, 1 Cor. iii. 19.

p. 83:
16. iactancia in cod. deest : supplevi e Sap. Salom. 19. inlrat ; correxi e
Lincoln. : cod. intrans.
18. Grosseteste, Dict. i. : cod. Bodl. 830 f. 1 c. The passage is ex-
tremely loosely quoted, and the concluding sentence introduced by
' inquit ' has no precise parallel in the original.

p. 84:
1. tercio in margine suppletum 2da manu : sicut et 3. urticatus. 23. signifi-
caciones : cod. sighes.
12. Luc. xiv. Perhaps ch. xvi. 16.
13. The sense of this paragraph as well as of the following (as far as
p. 86, 1. 7) is taken from Grosseteste, /. c. (f. 1 A, b) ; but although the
latter part is substantially a quotation, Wycliffe has entirely rearranged
the sentences. omitted a good deal, and added glosses of his own. The
original will be found in the Introduction, ch. ii. § 1 .
31. After malum the manuscript has a sign of insertion, and a corre-
sponding mark in the margin ; but the words to be added are accidentally
there also omitted. There seems to be a somewhat large lacuna : but,
as I despair of supplying a plausible conjecture, I have punctuated the
sentence as it stands.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 80: Homo cum in honore esset, non intellexil. | zo our as- | dives in mundum | dives in | Stulte, hac nocle repetent animam tuam a te ; que autem parasti, cuius erunt ? | est qui sibi thezaurizat et non est in Deum dives. | Est quasi dives cum nihil habeat, et est quasi pauper cum in multis diviciis sil; | Redempcio anime viri divicie sunt; qui autem pauper est, increpacionem non suslinet; | quasi divites:
p. 81: Dicis quod Dives sum et locupleius, ct nullius egeo; et nescis quia tu es miser, el miserabilis, et pauper, et cecus, et nudus. Swadeo tibi emere aurum ignitum el probalum, ut locuples fias et vestimentis albis | induaris, ut non appareat confusio nudiiatis tue; ei collirio inunge oculos tuos ui videas. | In omnibus divites facti eslis in illo. | Infideiis eciam obulo indiget, | quod: co&.que.
p. 82: 26 > QuM Prodesl homini, | universum mundum lucrelur, anime aulem sue delrimenlum
p. 83: Quid profuit nobis superbia, aul diviciarum iactancia quid contulit nobis ? Transierunt omnia ista tamquam umbra. | famelico, qui intral orlum fructiferum, in quo | sunt arbores fructus suavissimos in sumitale ferentes, quorum frucluum umbras proiciunt super spinas, tribulos, et urticas. Ingressus autem dec/inans ad umbras, manus apprehensione, oris morsu, el lingue gustacione umbram nititur apprehendere, deglutire, et virtutem famelicam saturare, sed reperit in appre- | hensione punccionem, in morsione laceracionem, el in gustacione inanicionem. Sic, | homo esuriens cibum anime, mundum ingrediens, dum non ista exemplaria virtutum que sursum sunt respicit, sed temporalia super terram, in istis diviciis puncciones sentit spinosas, que sensum mentis consequente dolore ledunt, ut 2flSpine, iuxta similitudinem Veritatis, Luc. viii. | de semine quod cecidit inter spinas.
p. 84: desiderare, habere voliium, | velle sibi bonum, | t S Jii!Z& ish | notte, habcre 20 stbi odiium, | veile sibi malum
```

---

## Chunk 12-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-12-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-12-b
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "84.24–88.5"
divisions: "cap. 12 (heading 'XII.' at 80.0); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "909 words; 908 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n123–n127 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 12, part 2: [TITLE]

## ¶1 · 84.24–85.20

> [p. 84] Ex quibus Lincoliensis elicit triplicem veritatem, primo quod omnis inordinate amans transitoria, odit ea; et omnis ordinate vel inordinate odiens temporalia, amat ea. Prima pars patet capiendo amorem primo modo: et quicunque [p. 85] inordinate vult habere divicias, vult eas servire sue libidini; et cum create sint ut serviant ordinate voluntati hominis Deo subservientis, quod est illarum bene esse, patet quod quicunque sic amat hec temporalia, implicite odit illa; quia, ut sic, vult istorum malum esse. Secunda vero pars ex hoc liquet quod moderate contempnens hec transitoria nihil de eis cupit nisi ut ministrent Deo obedientibus, quantum ad hoc expedit, vel hominibus Deo inobedientibus, quantum ad eorum conversionem, iustam punicionem, vel aliorum utilitatem proficeret: cum ergo in hoc consistit eorum secunda perfeccio, sequitur quod omnis sic odiens, contempnens, vel abiciens hec temporalia, amat ea, quia vult illa esse in fine debito quo Deus ordinat illa esse. Et sic condescendendo modo vulgari, loquitur Veritas in ewangelio de amore et odio que sese consequenter respiciunt: dicitur enim vulgariter quod affectus tantum alicui temporalium ut offendat in aliquo mandatorum, multum amat ipsum, cum tamen realiter odit ipsum; et postponens temporale propter observanciam mandati, odit ipsum, cum vult ipsum deficere a bonitate veritatis quam elegit.

[ENGLISH]

## ¶2 · 85.21–85.30

> [p. 85] Secunda conclusio doctoris, quod ordinate odiens quecunque temporalia est dominus eorundem, probatur: Omnis sic odiens hec temporalia vult plene de illis conformiter, quoad predicta quatuor, ut vult Deus; sed oportet voluntatem Dei generaliter esse adimpletam, ergo et cuilibet moderate odienti hec temporalia modo dicto; et cum hoc sit servire voluntati humane, in omnibus se conformari et subici ad gaudium et profectum, patet conclusio: et iste sensus Scripture, Omni habenti dabitur et habundabit, Math. xxv. 29, et Prov. xii. 21, Iustum non contristabit, quidquid ei acciderit.

[ENGLISH]

## ¶3 · 85.31–86.25

> [p. 85] Ex istis tercio concludit doctor quod inmoderate amans hec temporalia non est istorum dominus, quamcunque dives fuerit aput mundum. Probatur ex hoc quod illa non obediunt sue voluntati, cum vult in eis habere quietem et quod serviant sibi inobedienti Deo: quod est impossibile. Cum [p. 86] ergo vult sic ordinem nature pervertere ut temporalia serviant sue libidini, eo ipso quod Deus convertat ipsa ad oppositum, ut cedant homini ad flagellum: quod si desint, torquet eum anxietas et desiderii sollicitudo; si habentur a talibus, torquet timor amittendi et solicitudo conservandi. Habenda igitur sunt temporalia ut vere amentur et plene possideantur et in omnibus gaudium inveniatur. Hec doctor. Iusti eque divites, cum predestinati sint prescitis diciores (ut patet supra, capitulo ix.). Et de predestinatis est quedam differencia anotanda. Nam licet eque sint divites in via et patria, quia eandem universitatem habentes in usibus, tamen in modo habendi et in partibus dominii variantur, ut in via sunt filii Dei multis penalibus convoluti, ut patet Hebr. xi. 37, Circuierunt in melotis etc. Hii ergo sunt abiecti mundo, et gemendo adopcionem filiorum secundum plenam fruicionem desiderant, cuius dulcedinem nunc, ad modum pignorum, parum gustant. Patet ista sentencia Rom. viii. 23 et I Ioh. iii. 2, Carissimi, nunc filii Dei sumus, et nondum apparuit quid erimus. In patria vero regnabimus plene, fruentes Deo et utentes sine rebellione vel miseria qualibet creatura, ut patet Apoc. xxii. 5 (de beatis dicitur, Regnabunt in secula seculorum, et sequitur, Scribe hec verba; fidelissima sunt): et patet quod in patria habemus beatitudinem et multa bona, a quibus modo deficimus; sed et modo habemus multa bona que tunc non habebimus sed fructum eorum.

[ENGLISH]

## ¶4 · 86.26–88.5

> [p. 86] Quod si argumentatur Deum iniuste tardare dando premium servis suis, dicitur quod non, sed utrobique nobis utiliter. Nam hic dat dominium nobis universitatis partibiliter succedentis, quod valet plus quam civilitas possibilis, et apertat nobis pronunc usum dominabilis competentem ad tractatum servilem utilem, iuxta illud apostoli Gal. iv. 1, [p. 87] Quanto tempore heres parvulus est, nihil differt a servo, cum sit dominus omnium; habemus enim modo patrie sive gaudii, cum solicitudine sub temporalibus huius mundi et super vescibilibus, usum parcum, qui de quanto fuerit moderacior, de tanto est usui patrie proporcionalior; unde tediosum esset nobis, a felicitate distrahens, ac ad perdendum ius occasionem prebens, quod gloria mundi, modo primogeniti regis temporalis vel principis, floremus. Coronacio ergo, qua intrando in gaudium Domini frueremur, est adhuc in deposito aput Deum; cum nec adhuc ipsam plene meruimus nec sumus eius capaces, sed dominium nunc habemus cum fructu congruo: oportet enim, secundum processum Cantici Canticorum, quod fidelis anima sit primo adolescentula currens in montibus post dilectum; secundo concubina in lectulum floridum contemplacionis, tamquam dormiens, absente tamen dilecto graciosius introducta; tercio est sponsa in morte et purgatorio, de securitate beatitudinis, spe felici, fruendo sponso, omni ambiguitate postposita, affidata (et ista sponsalia erant in apostolo et multis aliis sanctis viantibus celebrata); sed quarto est regina in lecto Salomonis accepta, perpetuis ac indissolubilibus fruens sponsi amplexibus, iam plene beata. Et cum omnia tempus habent, patet quod non sequitur: Iste coheres Christi iam est dominus regni, ergo iam est beatus et habens quemlibet usum eius; quia usus et dominium distinguuntur. Unde signanter promittit Veritas (Marc. x. 29, 30 et Luc. xviii. 29, 30) quod relinquens civilitatem propter ipsum, contentus de titulo sui dominii, habebit universitatem bonorum hic in via, sed vitam eternam ac plenam possessionem primo in patria. Et istam sentenciam compendiose tractat Augustinus epistola xxxvii., ut dixi superius: Fideles, inquit, et pii, quorum vere sunt omnia, qui nichil ex iniustis fiunt, sed inter illos tantum viventes malis eorum non obstringuntur sed [p. 88] exercentur, pervenient ad illam civitatem ubi hereditas eternitas est; ubi non habet nisi iustus locum, nisi sapiens principatum: ibi possidebunt, quicunque ibi erunt vere sua. Hic autem vita nostra abscondita est in Christo etc.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 84:
1. tercio in margine suppletum 2da manu : sicut et 3. urticatus. 23. signifi-
caciones : cod. sighes.
12. Luc. xiv. Perhaps ch. xvi. 16.
13. The sense of this paragraph as well as of the following (as far as
p. 86, 1. 7) is taken from Grosseteste, /. c. (f. 1 A, b) ; but although the
latter part is substantially a quotation, Wycliffe has entirely rearranged
the sentences. omitted a good deal, and added glosses of his own. The
original will be found in the Introduction, ch. ii. § 1 .
31. After malum the manuscript has a sign of insertion, and a corre-
sponding mark in the margin ; but the words to be added are accidentally
there also omitted. There seems to be a somewhat large lacuna : but,
as I despair of supplying a plausible conjecture, I have punctuated the
sentence as it stands.

p. 85:
13. condcsccndendo : cod. condescendo. 21. doctoris: cod. potius doctorulri.
26. odienti : cod. odientis.

p. 86:
7. doctor addidi e coni. d. Herzberg-Fraenkeli. 18. Carissimi : cod. carissini.
23. patet 2da manu inter columnas additum. 29. civilitas : cod. civilis.
9. V. supra, f. 21 D.
28. Partibiliter succedentis, ' by way of instalment of that to come,'
according to Wycliffe's loose use of adverbs, as though cases of the
related noun. But 1 should not be surprised if he took partibilis not
(with Ducange) as itt partes dividuus but simply as ' partial.'

p. 87:
3. solicitudine : cod. solitudine. 7. mundi in margine 2da manu adiectum.
10. deposito: cod., ut videtur, deposite. 19. postposita: cod. preposita. 32. vereV
August. iure. nichil ex iniustis _fiunt, sed : Aug. vel ex illisjfiunt vel.
23. Eccl. iii. 1.
31. August. ep. cliii. § 26; vol. ii. 534 F, g. See on p. 25, supra.

p. 88:
4. Col. iii. 3.
10. Augustin's classification is less definite. With him the highest goods
are the ■ virtutes quibus recte vivitur,' the principles of life : below these
stand its indispensable and dispensable conditions, the ' potentiae animi
sine quibus recte vivi non potest,* and the 'species quorumlibet cor-
porum sine quibus recte vivi potest:' Retractt. i. 9. § 4 (vol. i. 13 f).
The place is cited from the De lib. Arbitr. ii. 19. § 50 (p. 607 c).
12. Cf. supra, p. 44, n. 19.
15. V. supra, f. 3 B-4 B.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 84: desiderare, habere voliium, | velle sibi bonum, | t S Jii!Z& ish | notte, habcre 20 stbi odiium, | veile sibi malum
p. 85: Omni habenli dabitur et habundabit, | Iustum non contristabit, quidquid ei acciderit.
p. 86: Circuierunt in meloiis | Carissimi, nunc filii Dei sumus, et nondum ap- | paruit quid erimus. | Regnabunt in secula seculorum, | Scribe hec verba; fidelissima sunt) | in vias ei scpes, et compelle inirare ;
p. 87: Quanlo le?npore heres parvulus est, nihil differl a servo, cum sil dominus omnium; | omnia tempus habent, | el pii, quorum vere sunt omnia, qui nichil ex iniustis fiunl, sed intcr illos tanium viventes malis eorum non obstringunlur sed | a viis ei sepibus, | id est: cod.et. | scis»iatibus:
p. 88: exercenlur, pervenicnl ad illam civilatem ubi kereditas elernitas | esl; ubi non habet nisi iusius locum, nisi sapiens principatum: ibi possidebunl, quicunque ibi erunt * vere sua. | Digression on | Habemus thesauthe different ciasses ofgoods, rum istum in vasis fictilibus, | nameiy, nn- | created good and goods ofgiory, | grace, nature, | and/ortune; | primo fieri obsecraciones, oraciones, poslulaciones, graaarum acciones pro omnibus hominibus, | pro regibus et pro omnibus qui in sublimiiate constitu/i sunt; | pro vila Nabochodonozor: | Omnis anima potestatibus sublimioribus subdita sit: | Non cst | potestas nisi a Deo ; que autem suni, a Deo ordinala sunt : itaque qui resisiii potestati, ordinacioni Dei resistii.zo | atcstatus. 9. huius>nodi:
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **11-a** (pp. 73–77): p. 73 *XI.*
- **11-b** (pp. 77–80): p. 79 *hominem*
- **12-a** (pp. 80–84): none
- **12-b** (pp. 84–88): p. 86 *deficimus;*


## Poole's textual readings: read them from the plate strips
The apparatus text given above for each page is the scans' OCR. It keeps Poole's English commentary but has
LOST most of his small-type Latin readings block (the first lines under the text: "10. pro conversionis
suspicor conversi", "22. xxxvii.: cod. 3a", "4. non 2da manu additum"), so "(none)" or a commentary-only
apparatus above does NOT mean there are no readings. For EVERY page of your chunks, read the strip
`text/civ-dom-1/readings_strips/pNNN.jpg` (NNN = page, three digits; one Read per page): it starts just
under the page's last line of Latin. The strip decides; apply the card's apparatus rules to what it shows (a
reading that changes the sense gets a T note; 2da manu per the card). If the block runs off the strip's foot,
open the full plate `text/civ-dom-1/raw/leaves/nLLLL.jpg` (LLLL = page + 39, four digits).
