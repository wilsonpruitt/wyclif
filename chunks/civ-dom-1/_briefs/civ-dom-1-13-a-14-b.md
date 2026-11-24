# Translation brief: civ-dom-1 13-a–14-b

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-1/wyc-civ-dom-1-13-a.md chunks/civ-dom-1/wyc-civ-dom-1-13-b.md chunks/civ-dom-1/wyc-civ-dom-1-14-a.md chunks/civ-dom-1/wyc-civ-dom-1-14-b.md` once and fix what it reports.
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
   Wave 6: *servus* servant (not *servitus* / *servicium*) · *minister / ministrare / ministerium* minister /
   minister (to) / ministry · *ballivus* bailiff · *regimentum / regimen* governance / rule · *regulus* kinglet ·
   *virga / baculus* rod / staff · *dives in Deum / in mundum* rich toward God / toward the world.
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

## Glossary (the 634 rows these chunks use; the full file is GLOSSARY.md)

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
| viator | wayfarer | One still on the road, not yet in the homeland. Loserth: "a traveller on earth". Pilot. |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| corpus Christi misticum | the mystical body of Christ | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | Ruled 2026-09-28 (4 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). Ruled 2026-10-02 (*Eccl.* 55.16). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| panis / vinum | bread / wine | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.8). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| cognacio (Christi cum membris) | kinship | With those who do the Father's will (Matt 12:50; 314.21–22). Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c 10.11). |
| claritas (of the glorified body) | clarity | The dowry of the glorified body (with agility, subtlety, impassibility); not "brightness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c). |
| missantes | mass-priests | Priests hired to say masses; pejorative. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 15.25). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| peregrinacio | pilgrimage | The church's way to the *patria*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 36.9). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.1). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| pena talionis | penalty of retaliation | The accuser's penalty in canon law. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 156.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| usus (ecclesie) | use | A church's customary practice or way of speaking, and by play its liturgical Use. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.25 ff.). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
| dominacio | exercise of lordship | Kept apart from *dominium*. Ruled 2026-09-28 (6 sites). |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Ruled 2026-09-28 (22 sites). Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| consuetudo | custom | Ruled 2026-09-28 (28 sites). |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| curatus | curate | In the old sense: a priest with the cure of souls. Note at first occurrence per work. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| procurator; procuratrix | proctor | Pollard's word. Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). Ruled 2026-10-02 (*Eccl.* 128.3). |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). Ruled 2026-10-02 (145.19). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| pollitici | politic men | Poole's 'statesmen' at need in a G note; the Latin's class of worldly judges who see the substance of a deed only. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| donatorius | donee | The recipient of a *donacio*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| conquestus | conquest | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| scandalizari | be scandalized | The passive; the active row stands. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| donarium | gift | As *donum*; no separate word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). Ruled 2026-09-28 (3 sites). |
| argumentum topicum | topical argument | Merely probable, not demonstrative. Ruled 2026-09-28 (4 sites). |
| medium inductivum | a middle term that leads on | Ruled 2026-09-28 (*Dial.* 25.5). |
| ars obligacionis | the art of obligation | The disputation genre *de obligationibus*. Ruled 2026-09-28 (2 sites). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). Ruled 2026-09-28 (coordinator, delegated). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | Ruled 2026-09-28 (coordinator, delegated) (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| respectus; respectivus | relation; relational | Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| contingens ad utrumlibet | contingent either way | T. p. 364. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| propositio copulativa / disiunctiva | conjunction / disjunction | Not "copulative proposition" (T. p. 365). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| descripcio | definition | Not "description" (T. p. 363). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). Ruled 2026-09-28 (*Dial.* 4.15). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| reditus | revenue(s) | Ruled 2026-09-28 (23 sites). Exception: *Dial.* 18 (ch. 9 n5), *reditus* = the clergy's "return" (to wealth), on *revertatur* 15.9 / *redire* 15.21; the note gives "revenue" as the alternative. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. Ruled 2026-10-01 (*Eccl.* 21.27). |
| aggregative | aggregatively | The church taken as an aggregate of its members. Ruled 2026-10-02 (26.21). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. Ruled 2026-10-02 (60.18). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). Ruled 2026-10-02 (*Eccl.* 104.23 ff., 107.23). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| falsigraphus | false writer | The one who sets out false figures or texts. Ruled 2026-10-02 (*Eccl.* 9). |
| distribucio accomoda | accommodated distribution | The logicians' term. Ruled 2026-10-02 (268.19). |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). Ruled 2026-10-22 (Wilson; *Incarn.* 5.15). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). Ruled 2026-10-22 (Wilson; *Incarn.* 7.1) as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 13.3). |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 14.11). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 16–17). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 24). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| exinanicio / exinanire / inanicio | emptying / empty | Phil. 2:7 (Douay "emptied himself"); *inanicio* (*Incarn.* 33) the same. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| spoliare / spoliacio | despoil / despoiling | Of hell. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 31–32). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| individuum | individual | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 35.7). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| unio | union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 39). |
| universitas creaturarum | the totality of creatures | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| intransitive | intransitively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 45.28). |
| dos immortalitatis | dower of immortality | Of the glorified body. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.24). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| communicacio ydiomatum | communication of idioms | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.1). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| denominativum | denominative | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.30). |
| forma totalitatis | form of totality | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.7). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| construccio synecdochica | synecdochic construction | Beside *synecdochica locucio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.5). |
| carneus / carnalis | fleshy / carnal | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.21). |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 60.13). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.23). |
| Donum | the Gift | The Holy Spirit. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.21). |
| passionatus | subject to passion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| passibilis | passible | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.12). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| predicacio synecdochica | synecdochic predication | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.27). |
| paranymphus | paranymph | The bridegroom's friend (Gabriel). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 93.3). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 107, 116). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| significatum | significate | Kept apart from *signatum* "thing signified". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 111). |
| sermo vocalis | the spoken word | Against *Sermo* "Speech", the divine title. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 113). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| reputacio | estimation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habicio | holding | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 119.7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| denominacio respectiva | relational naming | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.17). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| deduccio | deduction | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.21). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| complexio | complexion | The mixture of qualities. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137–138). |
| materia proxima / remota | proximate / remote matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137.1). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 145.23). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| nativitas | nativity | Christ's twofold birth. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.25). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| fruicio | fruition | The enjoyment of God in beatitude. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| accidens absolutum | absolute accident | Quantity and quality, against relative accidents. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| mocio / motus (paired) | motion (*mocio*) / movement (*motus*) | Only where Wyclif pairs them; otherwise "motion". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 180). |
| posicio anime | the laying-down of the soul | John 10:17–18; not the logical *posicio* "position", C note. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 183.3). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| vicem supplere / vicis supplecio | supply the place / the supplying of a place | God supplying the place of a second cause. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 187.26). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.1). |
| transsubstanciacio | transubstantiation | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.10). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| habitudo relativa | relative respect | The "respect" sense of the CONTEXTUAL *habitudo* row. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.19). |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 197.1–7). |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 196.18). |
| partes proporcionales | proportional parts | The halving division of a continuum. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 194.24). |
| universitas creabilis | the creatable totality | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 199.5). |
| multiplicacio dimensionalis | dimensional multiplication | One body in several places by its dimensions. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.6). |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.14). |
| proporcio racionalis | rational proportion | The mathematical ratio. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 207.7). |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.5). |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.23). |
| mocio progressiva / motus progressivus | progressive motion | Locomotion. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 205.28). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| nomen appellativum | appellative name | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.29). |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 214). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| infirmitas (of Christ's flesh) | weakness | Ruled 2026-10-22 (Wilson; *Incarn.* 5.31–6.11). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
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
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.4). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| conus (of the visual cone) | apex | The point of the visual triangle in the eye. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 20.21). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| mixtum; mixta | mixed body; mixed bodies | The compounds of the elements. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 42.23, 44.10). |
| describere | define | The verb of *descripcio* "definition". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.9). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| cedere (in) | give way (into) | Of the bread passing into the body. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 58.3, 60.9). |
| informacio; informare | informing; inform | Of a form in its subject; not "information". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.13). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.1). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| calculatorius | calculatory | As *casus calculatorii*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 76.22). |
| extense loquendo | speaking in an extended sense | Cf. *large / stricte loquendo*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.15). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| insensibiliter | imperceptibly | Beside *insensibilis*; the opposite of *sensibiliter* "perceptibly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| essencialiter | essentially | A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| relacio ydemptitatis | relation of identity | The grammatical relative of identity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 116.6). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| bonificacio | bettering | Of the bread made better, not destroyed. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 129.14). |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 128.24). |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.7). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| ponderacio | weighing | Beside *ponderositas* "heaviness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.17). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| qualitas prima | first quality | Hot, cold, wet, dry. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 197.24). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| visio intuitiva / abstractiva / enigmatica | intuitive / abstractive / enigmatic vision | The schools' kinds of cognition; *enigmatica* after 1 Cor 13:12. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.4). |
| sensus tropicus | tropical meaning | As *sensus* (of words) "meaning". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 217.22). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| verba adiectiva | adjectival verbs | Grammar: set against the substantive verb *est*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 230.22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| predicatum infinitum / finitum | infinite / finite predicate | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 235.29). |
| qualitas secunda | second quality | Beside *qualitas prima*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 236.11). |
| infinicies | infinitely many times | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 237.10). |
| dos subtilitatis | dower of subtlety | Beside *dos immortalitatis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 243.28). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 257–258). |
| argumentum temptativum | tentative argument | Aristotle's *peirastic* argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 256.4). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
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
| gratus | pleasing (to God) | The pair of *ingratus*: in grace, pleasing to God. "Grateful" only where a person is grateful to someone. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). Ruled 2026-09-28 (coordinator, delegated). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| laude digni | worthy of praise | (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| mulier aliena | strange woman | Proverbs' figure. Pilot |
| mulier fortis | valiant woman | DR Prov. 31:10. Pilot |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. Ruled 2026-10-02 (*Eccl.* 14). |
| mundialis (noun) | worldly man | Beside *mundialitas*. Ruled 2026-10-02 (*Eccl.* 14). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| ritus | rite | Any usage or observance, not only liturgical. Ruled 2026-10-02 (*Eccl.* 14). |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| ablacio | taking-away | Set against *restituere*/*restitucio*. Ruled 2026-10-02 (*Eccl.* 15). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| dii subterranei | gods beneath the earth | Ruled 2026-10-02 (*Eccl.* 15, 357.30). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| potencia absoluta | absolute power | Ruled 2026-10-02 (*Eccl.* 16, 375). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| denominacio; denominare | naming; to name | The argument turns on it. Ruled 2026-10-02 (*Eccl.* 17, 391.17, 398.2). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. Ruled 2026-10-02 (*Eccl.* 17, 403.25). |
| argumentum ad hominem | argument to the man | Ruled 2026-10-02 (*Eccl.* 17, 405.13). |
| habitus fidei | habit of faith | Ruled 2026-10-02 (*Eccl.* 17, 407–408). |
| pars quantitativa | quantitative part | Ruled 2026-10-02 (*Eccl.* 17, 406–407). |
| ecclesia nuncupativa | the church in name only | Ruled 2026-10-02 (*Eccl.* 17, 408.27). |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). Ruled 2026-10-02 (*Eccl.* 18, 415–416). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| unum per accidens | one by accident | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| persona successiva | successive person | Ruled 2026-10-02 (*Eccl.* 17, 414.1). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| equivoce | equivocally | Ruled 2026-10-02 (*Eccl.* 19, 444; as in 05-a, 06-b, 06-f). |
| gracia gratificans | grace that makes pleasing | Ruled 2026-10-02 (*Eccl.* 18, 441.8). |
| responsalis | the respondent | Ruled 2026-10-02 (*Eccl.* 19, 445.24). |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). Ruled 2026-10-02 (*Eccl.* 19, 445.23). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| porisma | porism | A consequence drawn from a principle; kept apart from *corollarium* "corollary". Ruled 2026-10-02 (*Eccl.* 19, 462.22). |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. Ruled 2026-10-02 (*Eccl.* 19, 463.15). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| rectiloqui | those who speak correctly | Ruled 2026-10-02 (*Eccl.* 19, 468.15). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. Ruled 2026-10-02 (*Eccl.* 20, 481.14). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| signaculum | seal | Ruled 2026-10-02 (*Eccl.* 21, 500.21). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pars integralis | integral part | Ruled 2026-10-02 (*Eccl.* 21, 514.15). |
| res sacramenti | reality of the sacrament | Ruled 2026-10-02 (*Eccl.* 21, 511.8). |
| gracie gratis date | graces freely given | Kept apart from *gracia gratificans*. Ruled 2026-10-02 (*Eccl.* 21, 512.13). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| perfeccio secunda (mundi) | second perfection | Ruled 2026-10-02 (*Eccl.* 22). |
| oracio absoluta / condicionata | absolute / conditional prayer | Ruled 2026-10-02 (*Eccl.* 22). |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`). Ruled 2026-10-02 (*Eccl.* 22); merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | Ruled 2026-10-02 (*Eccl.* 22). |
| affeccio naturalis / deliberativa | natural / deliberative affection | Ruled 2026-10-02 (*Eccl.* 22). |
| beatitudo circularis | circular blessedness | Hostiensis's term. Ruled 2026-10-02 (*Eccl.* 22). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| thesaurus ecclesie | treasury of the church | Ruled 2026-10-02 (*Eccl.* 23, 551.11). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| reatus pene | liability to punishment | Ruled 2026-10-02 (*Eccl.* 23, 552.4). |
| copia / habundancia | plenty / abundance | Ruled 2026-10-02 (*Eccl.* 23, 553.15, 555.20). |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| Ardmacanus; dominus Ardmacanus | Armachanus; the lord of Armagh | Richard FitzRalph. The bare name stays "Armachanus" (as in *De ecclesia*); with *dominus* "the lord of Armagh" (card). Ruled 2026-10-07. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which. Ruled 2026-10-07 (*Pot. pape* 41.21); qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| procuratoria potestas | proctorial power | From *procurator* "proctor". Ruled 2026-10-07 (*Pot. pape* 63.9). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). Ruled 2026-10-07 (*Pot. pape* 101.7). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| Lincolniensis | Lincoln | Robert Grosseteste, bishop of Lincoln (S note at first occurrence), as in *De ecclesia*. Ruled 2026-10-07 (*Pot. pape* 59.8). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| relacio racionis | relation of reason | Scholastic term (a relation in the mind only). Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 3.7). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| maneries | kind | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.17). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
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
| negociacio | dealing | Pairs with *negociatores* "dealers". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 194.5). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| policia | polity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 174.30). |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| eleccio passiva / activa | passive / active election | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 254.31). |
| equivocacio | equivocation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.1). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| pastor cesareus | caesarean shepherd | The *papa cesareus* family. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 290.24). |
| episcopus Nullatensis | a bishop "of Nowhere" | Ruled 2026-10-02 (*Eccl.* 23). |
| bonificare | make good | Ruled 2026-10-02 (*Eccl.* 23). |
| correptibilis | open to reproof | Beside *corripere* "reprove". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 301.3). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). Ruled 2026-10-12 (coordinator, delegated). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| procuratorium | proctor's mandate | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 336.11). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.31). |
| involucrum | wrapping | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 357.9). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| papatus; racio papatus | papacy; the nature of the papacy | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 365.17). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| specularis prudencia | the prudence of a watchman | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| ars cesarea | the caesarean art | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| servitus ydolorum | servitude of idols | Beside *servitus laboris*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| ditacio | enrichment | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 401.4). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.14). |
| recitare | recite | To report, rehearse. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.4, 3.10, 4.18). |
| cognacio (family) | kindred | Seth's line apart from Cain's; kept apart from *cognacio* "kinship" (with Christ). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 42.14). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| ineptus | inept | Kept apart from *indispositus* "unfit". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 188.28). |
| rima | chink | Wyclif's figure for a loophole. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.21). |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 284.17). |
| salubriter | wholesomely | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 285.22). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| scandalizare (the saints) | defame | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 293.29). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| melioracio | betterment | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 293.13). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| absolvere; absolucio | absolve; absolution | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 337.22). |
| obiectus (noun) | objection | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.28). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| delecio | blotting out | Beside *delere* "blot out". Ruled 2026-11-09 (coordinator, delegated; *Pen.* 338.8). |
| mercari | trade | Beside *commercium*. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 339.3). |
| anterioracio | putting before | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.27). |
| reditus (a coming back) | return | Apart from the *reditus* "revenue(s)" row. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.29). |
| salutare (arguments) | greet | Ironic: to touch on in passing. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.1). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 13-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-13-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-13-a
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "88.6–91.35"
divisions: "cap. 13 (heading 'XIII.' at 88.0); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1013 words; 1013 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n127–n130 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 13, part 1: [TITLE]

## ¶1 · 88.6–88.19

> [p. 88] Cum, secundum apostolum, 2 Cor. iv. 7, Habemus thesaurum istum in vasis fictilibus, expedit pro eius custodia, ne perdatur, gradus bonorum cognoscere, ne obmittendo bonum preponderans ex eleccione culpabili pereamus. Quamvis autem secundum Augustinum, primo Retractacionum ix., omne bonum sit fortune, nature, vel gracie, tamen sine huiusmodi repugnancia Lincoliensis distinguit quintuplex genus boni, quod et potest dupliciter intelligi: primo computando bonum increatum et consequenter bonum glorie, gracie, nature, et fortune (de quibus supra tactum est secundo capitulo); vel obmittendo bonum increatum, propter eius equivocam excellenciam, in calculacione et inserendo bonum fame, bonorum laudis, vel amicicie, medium inter bonum gracie et nature.

[ENGLISH]

## ¶2 · 88.20–89.32

> [p. 88] Sed notandum quod amicicia potest intelligi quoad mundum carnaliter vel quoad Deum spiritualiter; et in hoc differunt, quia prima precise fundatur in bonis nature vel fortune, secunda vero fundatur in bonis gracie. Dimittendo ergo primam propter eius ineptitudinem, secunda potest dupliciter intelligi, vel quod sit relacio equiparancie virtuosorum se mutuo diligencium pro virtute, vel quod sit communis relacio cuilibet nature racionalis iuvantis iustum sibi similem in natura: et correspondenter distinguendum est [p. 89] de inimicicia. Unde secundo modo necesse est quod iusto quilibet proximus sit amicus: et cum caritas tollit inimiciciam, et cum inimicicia, sicut et amicicia, sit relacio equiparancie, patet quod iusto non sit possibile aliquem esse taliter inimicum; nam ad talem amiciciam sufficit mutuum adiutorium similium in natura, set iustum iuvat quilibet iniustus vel active vel passive (ad modum loquendi I Cor. iii. 9, Dei adiutores sumus), ergo conclusio. Quilibet enim actus salvati vel dampnati cedit iusto ad bonum utile, et sic Veritas vocat Iudam amicum (Math. xxvi. 50) et prescitum in finali iudicio carentem veste nupciali (Math. xxii. 12). Sed primo modo loquendi est iniusto quilibet proximus et ipsemet inimicus, quia Psalmo x. 6: Qui diligit iniquitatem odit animam suam. Et ex hoc colligitur apparencia repugnancie Scripturarum: cum enim amicicia sit benivolencia (in contra passis viii. Ethic. capitulo iv.) et non est simpliciter iusta volencia nisi in moraliter virtuoso, patet quod non sit propria amicicia in iniusto. Unde propter defectum talis noticie benivolencie reciproce et disparitatem vicii ad virtutem, videtur Salvator dicere, Ioh. xv. 13, 14, Vos amici mei estis, si feceritis que precipio vobis; iam non dicam vos servos, quia servus nescit quid faciat dominus eius: ubi patet quod ad amiciciam requiritur mutua benivolencia, cognita inter personas consimiles in virtute. Ex quo patet quod si aliqua pars ecclesie sit sic amicus Dei, tunc amicus Christi, et econtra; eo quod amicicia consequitur ad virtutem. Patet eciam quod generalis amicicia, que est mutua iuvancia, requirit graciam in altero extremorum, ut dampnati non iuvant se mutuo sed impediunt. Unde quandocunque Scriptura vocat peccatorem inimicum iusti, intelligit per inimiciciam malivolenciam non impeditivam quia observantibus caritatem cuncta proficiunt, sed peccatum perturbat relacionem equiparancie.

[ENGLISH]

## ¶3 · 90.1–90.32

> [p. 90] Patet ergo quod ista quinque bona fortune, nature, amicicie, gracie, et glorie se habent, in ordine superhabundancie bonitatis, sic quod quodlibet posterius melius sit priori. Et suppono quod intelligimus bonum utile sive habitudinem habendi, et non bonum essencie absolutum; et probatur tunc quod melius est esse perfectum in naturalibus quam habere civiliter quotlibet divicias temporales. Probatur primo ex hoc quod ablacio bonorum fortune, cum sit homini extrinseca, non tantum inperficeret hominem, sicud ablacio bonorum nature; et cum generaliter principale tam bonum est quodlibet quam mala foret eius privacio, sequitur quod habicio naturalium sit melior quam quantumlibet magnum pretensum dominium. Secundo ex hoc quod homo instinctu naturali doctus perderet omne bonum fortune de possibili adiacens sibi civiliter propter penam corporis aufferendam; sed natura non docet commutare bonum prestancius pro minori, ergo melius est habere bona nature quam bona fortune civiliter. Tercio ex hoc quod natura, prestancior opere quam ars humana, plus perficit hominem dando sibi naturalia, quam policia adiciens temporalia; ergo naturalia sunt fortuitis meliora. Antecedens patet ex hoc quod civilitas est tantum inpertinens perfeccioni hominis quod stat cum eius carencia esse quantumlibet perfectum in naturalibus atque moralibus, et cum eius habicione esse quantumlibet miserum quoad naturalia et ad mores; ergo naturalia sunt perfeccioni hominis propinquiora: sed et illud determinat Boecius primo de Consolacione diffuse. Adiacencia enim civilis temporalium facit precipue divitem esse magnum in reputacione hominum deceptorum, naturalia vero in reputacione Dei, et iuvant propinquis ad virtutes: ymmo si bona fortune proficiunt, hoc est in quantum sunt media ad sustentacionem naturalium, et per consequens naturalia, ut finis illorum, sunt mediis meliora.

[ENGLISH]

## ¶4 · 90.33–91.20

> [p. 90] Secundo principaliter patet quod genus moralium sit melius quam genus naturalium accidentaliter in existencia, sic quod melius esset habere minimam virtutem moralem quam totam [p. 91] multitudinem naturalium: primo ex hoc quod ablacio cuiuscunque moralis induceret peccatum mortale, quod faceret hominem magis odiosum Deo quam cuiuscunque naturalis ablacio; cum ergo reputacioni vel iudicio divino sit standum quoad valorem appreciabilis, sequitur quod habere virtutem, quod est Deo carius, sit melius quam habere quecunque naturalia. Similiter cum habicione naturalium propter eorum ab usum stat perpetua dampnacio: cum nullius virtutis habicione stat dampnacio, eo quod non contingit abuti virtutibus; ergo melius est habere virtutes quam bona nature. Consequencia patet ex hoc quod plus proficit illud bonum cum quo non stat miseria, quo non contingit abuti vel ipsum invite perdere, quam bonum condicionis opposite. Similiter, Deus nunquam appropriate dat formam absolutam superadditam, nisi sit gracia; ergo quelibet virtus (si Deo est proprium dare quamlibet virtutem moralem) est melior quam forma supposita naturalis. Argumentum patet ex hoc quod natura creata non potest induere formam superadditam, cum sit melior quam forma ex qua materialiter resultat; ergo multo magis Deus, qui non potest nisi meliorando procedere.

[ENGLISH]

## ¶5 · 91.21–91.35

> [p. 91] Ex istis tercio colligitur, quod melius est esse in amicicia proximi fundata in caritate quam habere naturalia; quia hoc presupponit habere bona naturalia, et superaddit bonum communicacionis meritorie: sed omne meritum proximi, quoad vitam eternam, est melius quam bonum nature; ergo melius est habere hominem taliter amicum quam bonum continens naturale. Patet deduccio ex hoc: cum tali bono amicicie repugnat divinum odium sive dampnacio (cum omni bono nature stat odium Dei et eterna dampnacio); ergo melius est habere amiciciam huiusmodi spiritualem. Unde, propter prestanciam amicicie supra bona fortune, videtur sapiens, Ecclesiastici xxix. 13, perdere peccuniam propter fratrem et amicum; et propter bonum perpetuum spiritualis amicicie, Prov. xvii. 17, omni tempore diligit qui amicus est.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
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

p. 89:
15. I» contra passis. As Wycliffe is here adopting the sentence of
Aristotle, I suppose we should emend ' in consequencia passus,' or the
like.

p. 90:
3. qiwdlibet in margine adiectum ada manu. 16. commutare : cod. commnni-
care. 19. adiciens in margine additum 2da manu.

p. 91:
28. re/>ugna( : cod. repiignat.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 88: exercenlur, pervenicnl ad illam civilatem ubi kereditas elernitas | esl; ubi non habet nisi iusius locum, nisi sapiens principatum: ibi possidebunl, quicunque ibi erunt * vere sua. | Digression on | Habemus thesauthe different ciasses ofgoods, rum istum in vasis fictilibus, | nameiy, nn- | created good and goods ofgiory, | grace, nature, | and/ortune; | primo fieri obsecraciones, oraciones, poslulaciones, graaarum acciones pro omnibus hominibus, | pro regibus et pro omnibus qui in sublimiiate constitu/i sunt; | pro vila Nabochodonozor: | Omnis anima potestatibus sublimioribus subdita sit: | Non cst | potestas nisi a Deo ; que autem suni, a Deo ordinala sunt : itaque qui resisiii potestati, ordinacioni Dei resistii.zo | atcstatus. 9. huius>nodi:
p. 89: Dei adiutores sumus), | Qui dihgii iniquilalcm odil animam | Vos amici mei eslis, si feceritis que precipio vobis; iam non dicam vos servos, quia servus nescit quid faciat dominus eius: | Vis autern non tirnere poteslatern; bonum fac, et habebis laudem ex ipsa : Dei enim minister est tibi in bonum. | Si autem malum feceris, time ; non enim sine causa portat gladiurn. Dei enim minister est, vindex in iram ei qui malum fecit. | asiiterunt reges terre et principes convenerunl in unum adversus | Dominum et adversus Chrisium eius | assisterut. convenerunt:
p. 91: perdere peccuniam | proptcr fratrem * et amicum ; | omni tempore diligil qui | amicus est.
```

---

## Chunk 13-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-13-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-13-b
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "92.1–96.14"
divisions: "cap. 13 (heading 'XIII.' at 88.0); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1237 words; 1237 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n131–n135 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 13, part 2: [TITLE]

## ¶1 · 92.1–93.21

> [p. 92] Quarto patet quod bonum virtutis est melius quam bonum amicicie humane; quia bonum virtutis, cum sit subiectum passionis, que est amicicia divina, est melius vel eque bonum cum amicicia divina: sed melius est esse amicum Dei quam esse amicum proximi; ergo melius est esse virtuosum quam amicum proximi. Hoc enim est bonum per se sufficiens ad beatitudinem, licet reliquum non ponatur, sed primum est necessarium ad salutem. Hic tamen opportet attendere quod in bono virtutis sunt quinque maneries bonorum fundate. Primum est bonum operis virtuosi, quod procedens a virtutibus intellectualibus et moralibus philosophi vocant felicitatem vie; et id dicitur ab Aristotele, primo Ethicorum, esse melius virtute, cum sit quasi fructus vel finis, gracia cuius virtutes sunt donate. Et ex operibus huiusmodi virtutis procedit bonum laudis, honoris, et fame, et consequenter bonum amicicie. Et hec omnia quinque sunt bona gracie; quia omnis virtus moralis, cum denominat subiectum formaliter gratum Deo, est donum gracie, et per idem quodlibet aliorum fundatum in gracia. Nemo enim habet amiciciam proximi nisi dominus papa ipsam sibi donaverit, et per consequens nisi prius fuerit carus Deo; et de fama dictum est supra, octavo capitulo, quod oportet ipsam fundari in gracia et terminari ad primum Iudicem arbitrantem. Unde de istis quinque modis bonorum, quod sit reliquo melius, est difficultas, cum sint contexta adinvicem: certum tamen videtur quod actus caritatis sit melior virtute mediante ad ipsum; honor autem differt a laude, cum laudamus lapidem ex virtute, honor autem est solum merces iusticie; virtus autem videtur esse melior, quia per se sufficiencior, quam aliqua istarum quatuor habitudinum, honor, laus, fama, vel amicicia: omnia autem hec quinque, ut sonant in bonum, pullulant ex virtute, tamquam ex per se causa ad quam consequuntur inseparabiliter, sicut passio ad subiectum; non sic autem bonum [p. 93] virtutis ad bonum nature, nec actus ad habitum, vel merces ad meritum. Ideoque oportet efficientem secundum graciam superadditam in istis meliorando procedere; et cum multe sunt raciones boni, nil obest unum istorum habere plus de una racione boni et reliquum de reliqua. Nam virtus habet plus racionem permanencie et sufficiencie, cum caritas non excidit sed sufficit ad salutem: operacio virtuosa habet enim plus racionem delectabilis et utilis quam virtus; fama, de quanto est utilis, sicut laus et honor, consequitur ad virtutem, et amicicia consequitur ad posicionem extremorum observancium caritatem: unde cum hec quinque bona superaddunt virtutem, quam presupponunt in subiecto, videtur quod computando virtutem habent racionem excellencie bonitatis. Unde, quia hec bona videntur esse permixta, alii dicunt quod bona gracie, bona nature, bona sciencie, bona potestatis sive potencie, et bona fortune sunt quinque genera bonorum que Deus servis suis distribuit hic in via; et cum sciencia inflat aut potestate contingit abuti, patet quod virtus sit melior quam hec duo, que videntur esse bona nature, sicut alia accidencia acquisita. Sed ista consideracio plus habet curiositatis quam utilitatis, ideo ista dimissa ad propositum redeundo manifestum est.

[ENGLISH]

## ¶2 · 93.22–94.3

> [p. 93] Quintoque omnibus istis bonis est melius bonum glorie, cum hec omnia media sint ad id. Et iterum manifestum est quod omne bonum glorie subiectum, cum sit clarivisio, sive fruicio, sive caritas consumata, vel aggregatum ex omnibus istis et dotibus utriusque nature, est infinitum minus bonum quam bonum increatum, quod est primum obiectum. Unde satis est ad divisionem boni quod aliquod est bonum inconmutabile increatum, et aliquod bonum conmutabile et creatum; et super descripcione et adherencia istorum bonorum stat tota religio Christiana: cum nemo observat religionem Christi nisi dum bonum prestancius, scilicet insensibilius, preficit in amore; nec evanescit a religione Christi, nisi dum bonum conmutabile prefert bono inconmutabili, vel [p. 94] bonum sensibile bono insensibili meliori. Sicut enim sensibilia sunt minus encia et bestialibus plus cognita, sic sunt regulariter minus bona.

[ENGLISH]

## ¶3 · 94.4–95.34

> [p. 94] Unde Veritas, Math. xxv. 14, 15, comparat se ipsum homini cuidam qui peregre proficiscens vocavit servos suos et distribuit illis secundum gradus triplices bona sua. Christus enim, secundum Gregorium, peregre profectus est quando, relinquens patriam nativitatis sue, ascendendo in celestem Ierusalem, visitat limina beatorum; et cum perante fundavit ecclesiam, vocavit tempore peregrinacionis sue servos triplices, ad mercandum, ad laborandum, ad edificandum ecclesiam usque ad eius adventum ad finale iudicium. De bonis vero predestinatis vocavit alios contemplativos et alios activos, ex illis constituendo ecclesiam, tamquam ex anima et corpore. Unde contemplativis dedit quinque talenta, activis duo, et generacioni reprobe dedit unum. Per talentum enim, quod est maximum in mensuris ponderum, secundum Hugonem de Sancto Victore ponderans centum libras, intelligitur donum sapiencie, discernendi bonum, ad regulam Prov. xvi. 16, Posside sapienciam, quia auro melior est. Ista quidem sapiencia est cunctis aliis scienciis humanis preponderans. Contemplativis vero dat Deus, secundum elaboracionem quinque sensuum, discrecionem intellectualiter discernendi, secundum quinque gradus, de quinque dictis bonis et malis eis oppositis: primo discernendo inter bonum et malum, secundo discernendo de bonis meliora et de melioribus optima, tercio discernendo de malis peyora et de peyoribus pessima, quarto distinguendo sagaciter et universaliter omne bonum (unde Rom. xiv. 5, Alius iudicat inter diem et diem, alius iudicat omnem diem: et tale talentum creditur Moysen, apostolum, et alios celestes theologos habuisse), et quinto discernendo estimacione sagaci universaliter omne malum: qui autem secundum hos quinque gradus discrecionis iugi [p. 95] meditacione informat affectum superlucratur quinque maneries actuum meritoriorum in voluntate, condelectando legi Dei de omnibus istis quinque, quodlibet quinque bonorum diligendo in suo ordine, sed bonum preponderans magis care et omnia in mensura et pondere primi boni. Oportet autem activos ecclesie inter bonum et malum scire et discutere sive discernere ac deliberacione consultiva cognoscere, quomodo bonum complendum sit in opere. Unde duplex talentum activi geminatur, quando sciencia et consilium sanum in opere conpletur: et signanter attribuuntur activo duo talenta, tum propter scienciam et consilium, tum quia satis est sibi scire et discernere inter utile et inutile et quid utilium sit magis utile: cum constat quod discutere de gradibus malorum vel universaliter de omnibus malis foret activo inpertinens, et cognoscere utiliter quidquid foret nobis utilius esset statui activi viatoris inconpossibilis. Ideo de istis quinque combinacionibus, activis solum pertinent duo membra; unde apostolus Rom. viii. 26, Quid, inquit, oremus sicut oportet nescimus: unde de bonis mediis et operibus circa illa, quod foret expedicius, solum noverunt illi qui supernaturaliter Spiritu Domini ducti, ut patet de bonis fortune et nature; cum apostolus ter rogavit Deum propter amocionem stimuli carnis et non obtinuit, 2 Cor. xii. 8, 9. Sic et Moises stulto labore consumtus est, ut patet Exod. xviii. 18. Et multo magis nos ignoramus de multis agibilibus, quid foret nobis plus utile in bona expedicione nostra: bene ergo est sibi qui habet alteram istarum multitudinem talentorum [?et] apponit diligenciam ad corrigendum cum Deo meritorie talentum creditum geminando, quia indubie intrabit in gaudium Domini pro labore, emendo pro talento fructum centesimum; ubi habens secundum sui capacitatem bona naturalia vel donum intellectus, et nec utitur eis speculative nec practice, sed contra mandatum Domini involvit se terrenis negociis, spoliabitur perpetuo cunctis bonis.

[ENGLISH]

## ¶4 · 95.35–96.14

> [p. 95] In noticia ergo istorum bonorum completa in actu vel [p. 96] opere stat conservacio predicti dominii, et in eorum defectu eius perdicio. Nec obest istam Scripturam sensum habere alterum plus splendentem, quia campus Scripture propter eius fertilitatem in floribus est longe copiosior quam est sufficiencia ecclesie ad carpendum; ymmo in qualibet eius parte potest, cui Deus donaverit, varios flores colligere et medicinas salubres conficere, alius sic et alius sic, sine repugnancia cum summo Medico, opus proprium bonum de genere secundum donaria ad hoc data. Thesaurus ergo qui est sapiencia increata, et consequenter eius carismata, ut omnia dona gracie ac dona nature vel fortune, quantum ad eorum dominium, conservantur in homine per amorem ordinatum potencie volitive, etc.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference 5. 1 Cor. xiii. S. (93.34).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 92:
8. tamen vel inde, lect. incert.
12. Arist. Eth. Nic. i. 10. .
10 Ntmo, &c: apparently because the social relation is broken by
excommunication. 2l- V supra. f. 17 D et seqq.

p. 93:
19. acquisita: cod, ai/uisita. 33. ?tec evanescit : cod. ne evanescat.

p. 94:
22. elaboracionem : cod. eleboracionem.
7. Greg. Hom. in Evang. i. 9 (Opp. vol. i. 1464 seqq.), from whom
in the main Wvcliffe also borrows the interpretation of the different
numbers of talents. He has however much enlarged on his original.

p. 95:
12. quid: cod. quod. 26. nostra: bene: cod. nostri nnde. 28. corri-
genduin e.\ emendatione 2dae manus inter columnas addita : cod. colligtndum.

p. 96:
25. hominum : cod. hominem.
15. The previous two objections, to which Wycliffe's answer is con-
tained in chaps. xi. and xii., oppose (1) his doctrine of lordship by that
.of the Christian ministry, and (2) his doctrine of possession by the Scrip.
tural language concerning riches. The present objection attacks his
doctrine of the community of goods by arguing that on his shewing
robbery can have no existence, in other words, that the universal posses-
sion claimed for the righteous can be itself nothing but mere robbery.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 93: caritas non excidit
p. 94: from the Parable | ofthe Taients: | peregre proficiscens vocavit servos suos | Posside sapienciam, quia auro melior est. | Alius iudicat inter diem el diem, alius iudicat onmem diem :
p. 95: oremus sicui oportet nescimus: | slullo labore
p. 96: to oiir r r assertion o/tke | commumty of
```

---

## Chunk 14-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-14-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-14-a
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "96.15–100.23"
divisions: "cap. 14 (heading 'XIV.' at 96.0); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1086 words; 1086 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n135–n139 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 14, part 1: [TITLE]

## ¶1 · 96.15–96.19

> [p. 96] Tercio principaliter argumentatur contra predicta per hoc ‘quod, si omnia debent esse communia, tunc non contingeret ‘rapere aliena, cum quicunque qui usus fuerit bonis Dei, ‘iuste ipsa occupat tamquam sua.’ Hic dicitur quod prima consequencia non valet, cum formaliter sequitur oppositum.

[ENGLISH]

## ¶2 · 96.20–97.3

> [p. 96] Pro cuius intellectu sunt tria dicenda per ordinem: primo quod omnia bona Dei debent esse communia. Probatur sic: Omnis homo debet esse in gracia, et si est in gracia est dominus mundi cum suis contentis; ergo omnis homo debet esse dominus universitatis: quod non staret cum multitudine hominum, nisi omnes illi deberent habere omnia in communi; ergo omnia debent esse communia. Et ista racio notatis predictis daret cuilibet catholico plenam fidem. In cuius confirmacionem Veritas cum suis discipulis aufugit proprietatem sed habuit temporalia in communi (ut patet posterius), [p. 97] et post eius ascensionem erant eius discipulis omnia communia; dividebatur enim singulis prout cuicunque opus erat, Act. iv. 35.

[ENGLISH]

## ¶3 · 97.4–98.6

> [p. 97] Secundo restat tollere obiectus sophisticos qui volant communiter contra id. Primo videtur ‘quod perirent pollicie, ‘cum nullus curat de rebus communibus.’ Sed declarabitur posterius quod, observata ista lege, foret policia optime conservata; et quod plurimi minus curant de bonis communibus, est peccatum; et per consequens non infirmat quod omnia debent esse communia, quia indubie quilibet maxime curaret de bonis communibus. Probatur: Proporcionabiliter sunt bona diligenda ut sunt meliora; bona comunia sunt optima; ergo sunt maxime diligenda. Maior supponitur ex proximo declaratis: et minor patet de prima veritate que est communissimum; et cetere veritates, ut universaliores, sunt prius intente a natura et per consequens meliores; ymmo, considerando racionem utilitatis et profectus, patet quod universaliora magis proficiunt, quia instar Dei magis causant et sunt ad plura maxime requisita; ymmo, cum generaliter tam bonum sit aliquid quam mala foret eius privacio, et generaliter minus mala foret privacio particularioris quam universalioris, patet quod generaliter minus bonum est particulare suo universaliori. Minor patet per deducens ad impossibile, capiendo a falsigrapho quod non sit magis malum non esse animal quam non esse hominem: contra, primum tolleret omne bonum hominis et insuper omnia alia bona omnium aliorum animalium, ergo ablacio generis animalis, cum magis bonum tolleret, foret simpliciter magis mala. Et idem est argumentum de quocunque communiori, respectu sui minus communis. Unde (ut alias declaravi) non est possibile Christianam religionem infringere, nisi ex inordinata affeccione, preponendo veritates particulares veritatibus communibus. [p. 98] Econtra Christus plus dilexit speciem humanam quam humanitatem propriam, et generaliter veritatem communem plus quam veritatem privatam: nec potuit fecisse oppositum, cum sua dileccio correspondet, ad secundam, bonitati rei dilecte; sed communia sunt privatis generaliter meliora, ergo etc.

[ENGLISH]

## ¶4 · 98.7–99.10

> [p. 98] Ymmo, plus accedendo ad sensus philosophorum sensibilium, simpliciter melius esset quod datum usibile foret communicatum cuilibet individuo humani generis, quam quod esset proprium soli Petro; et idem est argumentum de quocunque consimili. Probatur primo ex hoc quod, omni homine observante caritatem, omnis homo foret dominus dati usibilis; et solo Petro observante caritatem, solus Petrus foret eius dominus (ut patet ex dictis): sed melius esset quod omnis homo foret in caritate quam quod solus Petrus sic foret; ergo melius esset quod datum usibile esset commune omni homini quam quod esset proprium soli Petro. Secundo confirmatur ex hoc quod communicacio multorum dominorum super eodem usibili meliorat et roborat eorum dominium; sed quanto dominium est forcius est melius; ergo melius est quod multi communicent dominando in eodem quam foret dominacio propria uni soli. Argumentum patet ex hoc quod multorum communicacio in caritate roborat caritatem, et cum illa sit fundamentum dominii mensurans dominii passionem, sequitur intentum. Tercio patet idem ex parte usibilis: nam de perfeccione secunda cuiuscunque usibilis est quod serviat ordinate hominibus ordinate servientibus Deo, et de inperfeccione sua est quod deficiat ab isto ordine (ut patet supra ex testimonio Lincoliensis, capitulo xii.); sed de quanto plures homines sibi dominantur, de tanto ordinacius et copiosius servit ut debet; ergo melius est simpliciter quod dominium usibilis communicetur pluribus, quam in paucioribus sit restrictum. Et confirmacio [p. 99] illius est quod dominium vie sic communicatum foret similius dominio status innocencie et dominio patrie: cum ergo ista sint mensure inperfecti dominii viatoris, sequitur quod dominium vie, racione sue communicacionis, sapit perfeccionem. Secunda confirmacio est quod dominium, ut communicabile, est naturale et spirituale; dominium autem, ut repugnat communicacioni, est artificiale et corruptibile; ergo melior est condicio communicacionis in dominio quam condicio proprietatis. Et iste raciones darent cuicunque philosopho nutrito in rectis principiis plenam fidem.

[ENGLISH]

## ¶5 · 99.11–100.6

> [p. 99] Secundo obicitur ex hoc quod ‘Aristoteles, secundo Politicorum, capitulo primo, diffuse per multas raciones vivaces ‘reprobat policiam Socratis opinantis quod omnia debent ‘esse communia: ymmo Nicolaus dyaconus de quo Act. vi. 5 ‘legitur contaminatus ex ista heresi; unde Apoc. ii. 6 dicit ‘Deus episcopo ecclesie Ephesine, Hoc habes bonum, quod ‘odisti facta Nicholaitorum que et ego odi.’ Ad illud dicitur quod sentencie philosophorum contra quos arguit Aristoteles sunt, ut plurimum, catholice et per consequens philosophice, licet raciones sue ex equivoca vel sinistra intelleccione videantur secundum corticem verborum, procedere contra istos. Capit ergo Aristoteles de Socrate quod omne bonum hominis debet esse commune cuilibet, ad quemlibet usum dandum; et sic uxores forent communiter cuilibet supponende, et sic periret bonum coniugii vel educacio, cognacionis distinccio, parentum discrecio aut veneracio; et confusio feminarum pluris discordie, quia vinculi pacis dirrupcio contra legem nature. Unde non credo Socratem sic sensisse, sed iustum sensum solum catholicum habuisse, quod cuilibet licet habere aliquem usum utilem de quibuscunque bonis fratris; quod est catholicum, eo quod non aliter diligit proximum sicut debet, nisi complaceat sibi de bonis proximi. [p. 100] Et revera illa meritoria complacencia in bonis alterius, et displicencia in nocivis, est usus prestancior quam procreacio prolis, quia actus meritorius, quo communicans comitat in bonis anime que sunt utiliora quam bona corporis: unde istum usum fructiferum docet apostolus, Rom. xii. 15, volens nos gaudere cum gaudentibus et flere cum flentibus.

[ENGLISH]

## ¶6 · 100.7–100.23

> [p. 100] Et revera Aristoteles decidet istum fucum sophisticum: ‘Quilibet debet habere uxorem proximi commune bonum, ‘eciam quoad usum; ergo debet ipsam carnaliter cognoscere:’ cum turpissime argumentatur a superiori ad suum inferius sine aliquo rectificante consequenciam. Et forte fuit in isto errore Nicolaus diaconus: ‘Si cibaria erant apostolis ‘communia ad vescendum et sic de quibuscunque aliis quo ad ‘usum debitum, ergo per idem uxor debet esse communis ad ‘actum venericum:’ sed procul a fideli logico ista deduccio. Sive autem Socrates sic intellexerit, sive non, non contendo; sed scio quod quilibet Christianus ex lege caritatis debet habere talem usum de quibuscunque bonis proximi, eciam malis pene (iuxta illud apostoli 2 Cor. xi. 29: Quis infirmatur et ego non infirmor? quis scandalisabitur et ego non uror?), et per consequens omnia positiva proximi; eciam mors et pena debent esse sua, ut dicit apostolus, 1 Cor. iii. 22.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 96:
25. hominum : cod. hominem.
15. The previous two objections, to which Wycliffe's answer is con-
tained in chaps. xi. and xii., oppose (1) his doctrine of lordship by that
.of the Christian ministry, and (2) his doctrine of possession by the Scrip.
tural language concerning riches. The present objection attacks his
doctrine of the community of goods by arguing that on his shewing
robbery can have no existence, in other words, that the universal posses-
sion claimed for the righteous can be itself nothing but mere robbery.

p. 97:
5. This, like the following objection, is taken from Arist. Polit. ii. 1.
See especially the sentence (in the old version) : Quod enim multorum
commune est, in eo minima adhibetur diligentia, nam de propriis max-
ime curant homines, de communibus autem minus quam quantum sin-
gulis competit: vol. iii. f. 120 verso (ed. Venet. 1550).

p. 98:
26. nam: cod. non. 30. xii. : cod. 9". dominantur : cod. donantur.
4. Ad secundam, sc, essentiatn.
7. Compare the extract from Grosseteste in the Introd., ch. ii. § 1.
30. V. supra, f. 27 D.

p. 99:
7. refugnat e corr. 2dae manus in margine appositum : cod., ut videtur, respectat.
Similiter 9. darcnt : cod. docent. 17. Nicholaitorum : cod. Nicholaicorum.
11. This is the second of the objections announced above, p. 97, but
opens the third tlivision of the chapter. See the register, sub fin., f 149 ts.
Arist. Polit. ii. 1.

p. 100:
15. deduccio: cod. deduco. 17. quilibet in cod. bis legitur.
33. I am at a loss to know why Wycliffe selects as his example the
unfortunate ally of Crescentius, the anti-pope, John of Placentia. I note
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 96: to oiir r r assertion o/tke | commumty of
p. 97: dividebatur enim singtdis prout cuicunque opus erat,
p. 99: Hoc habes bonum, quod ' odisli /acta Nicholailorwn que et ego odi.'
p. 100: gaudere cum gaudenlibus et flere cum flentibus. | Quis infirrnatur ei ego non infirmor ? quis scandalisabitur et ego non 20 uror ?),
```

---

## Chunk 14-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-14-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-14-b
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "100.24–103.18"
divisions: "cap. 14 (heading 'XIV.' at 96.0); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "720 words; 719 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n139–n142 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 14, part 2: [TITLE]

## ¶1 · 100.24–101.19

> [p. 100] Ex istis patet quarto solucio sophismatum quibus argumentatur a disiunctis in relativis ad coniuncta; ut ‘Si caput ‘vel pars Petri sit meum, tunc est caput vel pars mea; si hec ‘uxor sit mea, tunc est uxor mea;’ et sic de similibus inaniter conglobatis. In absolutis tamen et stantibus ad relacionem pertinentem tenet consequencia a disiuncto ad coniunctum; ut, Si ista res vel hoc bonum sit meum, tunc est bonum meum, et si iste servus sit meus, tunc est servus meus; cum servus generaliter dicit ministerium vel inferioris in natura iuvamen, quia aliter angeli non dicerentur servi, Iohannes xvi. papa [p. 101] servus servorum, nec Christus formam servi accepisse. Quia tamen nomen servi, rotatum in ore politici, signat subieccionem politicam et condicionem peccati (quod tamen facit regularius in Scriptura), ideo mirantur politici quod rex sit servus plebis, vel papa servus Christianitatis, ymmo quilibet iustus servus sibi ipsi: sed dicunt quod sit servitor vel ministrator, sed non servus. Theologus autem, utens terminis in sua significacione propria, debet concedere quomodolibet talem, ad sensum expositum, servum esse. Et de substancialibus per se in genere potest probabiliter concedi disiunctim et non divisim quod Iste homo est meus, hoc corpus est meum, hoc accidens est meum; et ceteris per se in genere, que coniuncta cum possessivis sapiunt relacionem, extra racionem suam absolutam. Sed secus est de transcendentibus et divinis nominibus, ut conceditur quod Trinitas est Deus meus, et quod iste Deus est meus, quia donum mihi datum, si quidquam possideo; Spiritus tamen sanctus est meus, sed non est spiritus meus. Sufficit enim ad hoc quod aliquid sit meum, quod habeam illud aliquo modo habendi.

[ENGLISH]

## ¶2 · 101.20–102.4

> [p. 101] Redeundo ergo ad propositum, conceditur quod omnis iniustus occupans quodcunque bonum Dei capit rapina, furtu, vel latrocinio aliena, ut dixi superius capitulo quinto. Ideo dixi ex ista sentencia catholica quod contingit faciliter hominem esse furem, cum in quantum incidit in mortale, abutendo bonis Dei, perdit dominium, et per consequens, iniuste, latente aut invito domino, usurpat capere aliena: ideo oportet sic arguentem sic fundare quod manet dominium cum iniusticia; quod non potest. Unde cum videns mulierem ad concupiscendum eam iam mechatus est in corde suo, et per consequens deest sibi eius dominium; multo magis procedens ad abusum grossiorem illicitum abutitur [p. 102] alienis: et sic de quibuscunque bonis, eo ipso quod viciose presumpserit ipsa occupare, deest sibi illorum dominium; et† quibuscunque bonis usus fuerit, quomodocunque et quicunque voluerit satis licet.

[ENGLISH]

## ¶3 · 102.5–103.18

> [p. 102] Ideo concedatur conclusio adiecta in fine argumenti, et sic intelligenda sunt dicta Scripture, Ioh. x. 8, Omnes quotquot venerunt in officium prelacie, et non per ostium qui est Christus, fures sunt et latrones; quia indubie, et latenter et publice, sub nomine pastoris rapiunt aliena. Et patet ex testimonio Salomonis, Prov. xi. 24, Alii dividunt propria et diciores fiunt, alii rapiunt non sua et semper in egestate sunt: prima pars patet ex hoc quod communicando caritative bona fortune non abdicatur eorum dominium naturale; et secunda pars patet ex hoc quod predones non sunt domini alicuius. Et patet quomodo intelligendi sunt sancti predicantes catholice quod divites abutentes temporalibus iniuriantur pauperibus, cum illorum sint bona que superbi dissipant. Unde Bernhardus in quodam sermone (et recitat Lincoliensis de Gradibus Humilitatis) alloquitur ecclesiasticos in hec verba: Clamant nudi, clamant famelici, conqueruntur et dicunt, In freno quid aurum? Numquid frigus repellit aut sedat esuriem? Nobis fame et frigore miserabiliter cruciatis, quid conferunt tot mutatoria vestium vel extensa in perticis vel plicata in manticis? Nostrum est quod ad oculos pascendos effunditur; nobis iniuste atque crudeliter, inaniter expensum subtrahitur. Nec dubium de ista sentencia, intelligendo egenos cum paupertate [p. 103] spiritus, cum illorum sint omnia. Unde beatus Augustinus, epistola xxxiii. ad Bonifacium: Attendant, inquit, Donatiste ipsos, quondam suos, iam nostros socios et fraterna nobis dileccione coniunctos, quemadmodum sua teneant, non solum que habebant, sed eciam nostra que non habebant: que tamen, si pauperum conparticipes sumus, et nostrum sunt et illorum; si autem privatim quid nobis sufficiat possideamus, non sunt illa nostra sed pauperum quorum procuracionem gerimus, non proprietatem nobis usurpacione dampnabili vendicamus. Et post probat multipliciter quod corpus Christi misticum habet omnia bona mundi: primo per illud apostoli, I Cor. iii. 22, 23, Omnia vestra sunt; vos autem Christi, Christus autem Dei; secundo per illud Sapient. x. 19, Iusti tulerunt spolia impiorum; et tercio per illud Prov. xiii. 22, Thezaurizantur iustis divicie impiorum. Ecce ydoneus testis sentencie supradicte; et indubie iste tres Scripture possunt pertinenter demonstrari, etc.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 102: *paupertate* (print breaks pau-/pertate at line end [coord: line-end fragment → whole word]) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 100:
15. deduccio: cod. deduco. 17. quilibet in cod. bis legitur.
33. I am at a loss to know why Wycliffe selects as his example the
unfortunate ally of Crescentius, the anti-pope, John of Placentia. I note

p. 101:
this because one might else naturally understand the text as referring to
John xvi., where however no appropriate passage occurs.
1. Phil. ii. 7.
20. The paragraph refers back to the original terms of the objection
stated in p. 96.
22. V. supra, ff. 10 D, 11 a. 28. Matth. v. 2

p. 102:
18 Bemard. ep. xlii. al. Tract. de Officio Episcoporum ii. § 7 (Opp.
vol i col. 464 B, ed. Jo. Mabillon, Paris 1690 folio). Part of the quo-
tation is corrupt: it reads in the edition, 'dicunt, Dicite, ponhfices, m
freno facit aurum? [The words are a corrupt quotation from
quid Nobis
Persius, Sat. ii. 69.] Numquid aurum a freno repelht fngus?
. . laborantibus, conferunt,' &c. The rest is, as usual, far from
quid to
'literal. Its intermediate stage in Grosseteste I have not been able
trace His i42d Dictum (printed in Edw. Brown, FascicRer. expetend.
et fugiend. ii. 290 seqq., London, 1690 folio) discusses the ' gradus hum.l-
itatis' and twice quotes S. Bernard ; but it does not contam the passage
in the text.
23. Extensa in perticis. Cf. Ducange s.v. Mutatoria.

p. 103:
1. Matth. v. 3.
2. Aug. ep. clxxxv. (otherwise known as Liber ad Bonifacium de Cor-
rectione Donatistarum) cap. ix. § 35 : Ipsos certe adtendant quondam
suos, &c: vol. ii. 657 F, G.
10. Ibid. §§ 36, 37 (658 A, c) : cf. § 40 (659 D).
14. Prov. xiii. 22, according to the Septuagint.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 100: gaudere cum gaudenlibus et flere cum flentibus. | Quis infirrnatur ei ego non infirmor ? quis scandalisabitur et ego non 20 uror ?),
p. 101: servus servorum, | videns mulierem ad concupiscendum eam iam mechatus est in corde opsuo,
p. 102: Omnes quolquot venerunt | fures sunt et latrones; | AUi dividunt propria el^ diciores fiunt, alii rapiunl non sua et semper in egestate sunt: | Clamant nudi, clamant/amelici, conquerunlur el dicunl, Infreno quid aurum? Numquid frigus repellil aut sedat esuriem ? Nolis fame et frigore miserabiliter cruciatis, quid conferunl lot mutatoria vestium vel extensa in perticis vel plicata in manlicis? Noslrum est quod ad oculos pascendos effunditur; nobis iniuste atque | crudeliter, inaniter expensum sublrahitur. C
p. 103: Donatiste ipsos, quondam suos, iam nostros socios el fralerna nobis dileccione coniunctos, quemadmodum sua teneant, non solum | que habebant, sed eciam nostra que non habebant: que tamen, si pauperum conparticipes sumus, et nostrum sunt et illorum; si autem privalim quid nobis sufficiat possideamus, non sunt illa nostra sed pauperum quorum procuracionem gerimus, non proprietalem nobis usurpacione dampnabili vendicamus. | Omnia veslra sutit; vos aulem Chrisii, Chrisius autem Dei; | Iusii lulerunt spolia impiorum ; | Thezauriit>zantur iustis divicie impiorum, | ^ltu^lT™ | suos(ex | quod suos.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **13-a** (pp. 88–91): none
- **13-b** (pp. 92–96): none
- **14-a** (pp. 96–100): none
- **14-b** (pp. 100–103): none


## Poole's textual readings: read them from the plate strips
The apparatus text given above for each page is the scans' OCR. It keeps Poole's English commentary but has
LOST most of his small-type Latin readings block (the first lines under the text: "10. pro conversionis
suspicor conversi", "22. xxxvii.: cod. 3a", "4. non 2da manu additum"), so "(none)" or a commentary-only
apparatus above does NOT mean there are no readings. For EVERY page of your chunks, read the strip
`text/civ-dom-1/readings_strips/pNNN.jpg` (NNN = page, three digits; one Read per page): it starts just
under the page's last line of Latin. The strip decides; apply the card's apparatus rules to what it shows (a
reading that changes the sense gets a T note; 2da manu per the card). If the block runs off the strip's foot,
open the full plate `text/civ-dom-1/raw/leaves/nLLLL.jpg` (LLLL = page + 39, four digits).
