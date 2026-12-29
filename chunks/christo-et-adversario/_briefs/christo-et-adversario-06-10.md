# Translation brief: christo-et-adversario 06–10

You translate these 5 chunk(s) of Wyclif's *De Christo et suo adversario Antichristo* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/christo-et-adversario/wyc-christo-et-adversario-06.md chunks/christo-et-adversario/wyc-christo-et-adversario-07.md chunks/christo-et-adversario/wyc-christo-et-adversario-08.md chunks/christo-et-adversario/wyc-christo-et-adversario-09.md chunks/christo-et-adversario/wyc-christo-et-adversario-10.md` once and fix what it reports.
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

# TRANSLATOR CARD — *De Christo et suo adversario Antichristo* (Polemical Works II, tract XXIV)

The working core of CONVENTIONS, the pilot and Thakkar; adapted from the *De blasphemia* card (2026-12-29), with the wave
rulings left to GLOSSARY.md, whose rows your brief carries. Consult CONVENTIONS.md only when the card sends you there. Work in
`~/wyclif`. Wyclif is approached with **daggers drawn**: the most recent English versions were "worse than useless" because of
four error classes (below). Your English must survive a hostile reader with the Latin open.

## Work lean (cost is per tool call: each call re-sends your whole context)

1. One call reading what you need (the brief, or CARD + GLOSSARY + scaffold).
2. **One** `bible.py` call with every scripture reference you need (it takes many refs).
3. Plates **only** for a Latin doubt the print plus apparatus cannot settle.
4. Write each finished chunk in **one** Write of the whole file (Latin blocks copied unchanged).
5. Lint once; fix; done. Draft in your head, not in the file.

## The tract

*De Christo et suo adversario Antichristo*, "On Christ and His Adversary Antichrist", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* II (Wyclif Society, 1883; paging runs on from volume I), tract XXIV, pp. 653–692, from archive.org `latinworks29wycl` (**leaf = page − 371**); p. 653 = n0282. First printed by
Buddensieg himself (Gotha, 1880), then here. Fifteen chapters. No complete English translation is known. Volume I's eleven tracts (`chunks/fundatione-sectarum/` … `detectione-perfidiarum/`) go before it: same opponents, same words, same renderings.

- **The argument** (pp. 635–637): I, the Church is the community of the predestinate in three parts, triumphant, militant, *dormiens*; its unity. II–IV, the four sects
  break that unity; the scholastic objections (is a multitude something besides its members? *omne continuum componitur ex non quantis*). V–X, four questions: is Peter
  head of the Church? is he Christ's vicar above the others? has the pope his power from Peter? can he err? XI–XV, ⭐ **twelve contrasts of Christ and
  the pope**, each from the gospels, and the conclusion.
- ⭐ **Ch. II–IV are logic**: use GLOSSARY part C exactly, and the renderings of the *Logica* / *Trialogus* rows for *continuum, non quantum, aggregatum, multitudo, totum, pars*.
  Do not smooth a hard argument: a C note says in one or two sentences what is at stake. The editor's note (p. 639 n. 2) derives the atomism from Grosseteste:
  `editor`, `to-verify`.
- **671, end of ch. VII: Wyclif's protestation** (that he will withdraw what is shown false), marked in the manuscripts' margins *Protestacio doctoris
  ewangelici*: an R note. *doctor ewangelicus*, "the Evangelical Doctor", is his followers' title.
- **The date** (pp. 637–638): end of 1383 or start of 1384: *cruciata nuper erecta* (681), those "killed in body and soul" in it (682), the pope who flees by stealth
  (683; ⚠ flight dates nothing: GLOSSARY row *refuga*). `editor`.
- Read-across (editor): 656 with *De detectione perfidiarum Antichristi* 380; 657 with *De fundatione sectarum* 21; 669 with *De citationibus frivolis* 549; 671 with *De
  solutione Satanae* 392; 672 with *Trialogus* 427 (ed. Lechler).
- **Tone:** polemic. Never soften or heighten it, never endorse it in a note.

**Six manuscripts** (pp. 640–641): at Vienna **A** = 3929, **B** = 3933, **C** = 4527, **D** = 3930, **E** = 1337; at Prague **S** = III. G. 16 (chapters XI–XV only). A–E and C–D are pairs.

**The page foot** (in your brief as "apparatus", READ FROM THE PLATE) has two tiers. Letters: Buddensieg's sources and notes,
in English, with the word and line each is keyed to (`a [acute, l. 8]: see Matthew, E. W. h. u. 313`): use them for the
LEDGER (`editor`). Figures: readings, keyed to the raised figure in the Latin (`micius³`): the FIRST reading in an entry is
normally the one printed. *om.* omits; *mar.* margin; *ud.* underdotted. His abbreviations: *E. W. h. u.* = Matthew's *English
Works of Wyclif hitherto unprinted* (1880); *S. E. W.* = Arnold's *Select English Works*; *Trial.* = Lechler's *Trialogus*
(1869) with its *Supplementum*; *Fasc. Ziz.* = Shirley. Figures in the Latin stay in the Latin; never carry them into the English.

**Variants: list, don't note.** A variant that does not change the English goes in the Transcription notes' list only
(selected: this apparatus records every slip); a **T** note only where a reading changes or sharpens the sense. **The printed
text governs**: `(italics in brackets)` are Buddensieg's own conjectures (say so in a T note where one matters).
**No side-notes:** this edition prints none; its English summary (in his Introduction to the tract) is the editor's, not reproduced; it may be cited as his
construal ("Buddensieg's summary").
⚠ **Canon-law citations name the chapter by its incipit**: italicise it as a title.

## Settled in this tract, wave by wave

   Wave lines (added by coord.py):
   *Christo* wave 3 (ch. 11–15): twelve conditions / contrasts; "contrary to Jesus Christ"; condition of Antichrist; open Antichrist; familiar (*domesticus*); lowliness; dung (of temporal goods); shrine of his breast.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against six scans' OCR; residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/christo-et-adversario/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/christo-et-adversario/raw/leaves/nLEAF.jpg`,
  LEAF = page − 371 padded to four digits: p. 653 = `n0282.jpg`). **The editor's printed text governs** (as for the
  Loserth and Poole volumes; the manuscripts-outrank-the-print rule is Harris's volumes only): translate it
  unless it will not construe; then the manuscript reading at the foot that gives the sense → translate it + **T**
  note; a compelling emendation → translate it + **T** note "(our emendation)"; a needed word → `[supply]` +
  **T** note "our supply" (standing rule, 2026-10-02); neither → translate the print and flag it. Never smooth
  nonsense into sense. Report every such case. ⚠ Where another manuscript's reading changes the English, give it in a **T** note. *in marg. alia manu* = a later hand: **T** if it
  touches the English.
- **English layout:** `[N]` at the same word as `[p. N]` in the Latin (the chunk's first `[p. N]` is
  implicit). Supplied words in `[brackets]`, sparingly, ⛔ never in italics. **Quotations** (a quotation running on across ¶s or into the next chunk opens each ¶ with a double quote and closes only at its end; quotations inside it take single quotes) in quotation
  marks. Your brief carries the editors' **italic runs** per page where the scan's OCR gives them (rough;
  ⚠ page numbers drift: a run not in your page's Latin belongs to a neighbouring page): they are
  the editor's judgement of where a quotation runs, not the manuscript's: follow them by default, depart
  where the source shows otherwise (say so in a note). Reviews do not check quotation bounds against the
  italics. Italicised scripture inside indirect speech is quoted too; where quoting would garble the
  sentence, leave it unquoted and give the reference in an **S** note.
- **Note letters (this edition):** a raised letter after a chapter number is the editor's source-note letter, and the note letter *o* looks just like a degree sign (16.14 *Tim. 4°* = Tim. 4, note o). Check the page's letter sequence before reporting a dropped °.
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
   the pair is kept apart: *mundo dat, ecclesie donat*) · *prestare / prestarius* lend / borrower (in the
   giving argument; of an abstract object, grant / provide by sense) · *gratus* pleasing (to God), the pair of
   *ingratus* · *tyrannisare* tyrannize · *dotarius* the endowed holder · *pollitici* politic men.
   (never merged) · *possidere / possessio* possess / possession · *pena dampni / sensus* the penalty of loss / of
   sense · *mundani* worldly men · *pedum posicio* the placing of feet (seisin).
   *simulacrum* idol · *prescius* foreknowing (not *prescitus*) · *vendicacio* claim · *conquestus* conquest.
   abroad, by sense · *condonacio* joint bestowal (not pardon, here) · *esse existere* existing-being ·
   *terminative* terminatively · *burdacio* jesting · *ususfructus* usufruct · *scandalizari* be scandalized.
   minister (to) / ministry · *ballivus* bailiff · *regimentum / regimen* governance / rule · *regulus* kinglet ·
   *virga / baculus* rod / staff · *dives in Deum / in mundum* rich toward God / toward the world.
   "communicate") · *proprietas* ownership · *communia* common [things] · *procuracio* stewardship · *amicicia*
   friendship · *benivolencia* benevolence · *usibile* usable thing · *rapina / furtum / latrocinium* robbery /
   theft / brigandage · *servitor / ministrator* server / one who ministers · full list in GLOSSARY.
   (not injury) · *condicio (caritatis)* condition · *caritas obiectiva / subiectiva* · *sompnus / sompnium* sleep /
   dream · *accidia* sloth · *intelleccio* understanding (not *intellectus*) · full list in GLOSSARY.
   *communicans / incommunicans* sharing / not sharing · *proprietarius* (noun) proprietor · *civiliter / ewangelice*
   civilly / evangelically · *lex caritatis* the law of charity · *ius divinum / canonicum / civile / humanum* ·
   *appreciari* value (not appreciate) · full list in GLOSSARY.
   Rulings of tract 1 (they stand here), then this tract's own waves:
   **Wave 5 (14–16):** *sensus* (of scripture) sense; *reatus* guilt.
   **Wave 4 (10–13):** *communicare* communicate (of church communion), not share; *substernere* put beneath; *sollicitudo* solicitude even inside 1 Pet. 5:7 (G note).
   **Wave 3 (06–09):** *demonium* demon (Douay devils only inside 1 Tim. 4:1); *protervus / protervire* stubborn / be stubborn (2 Tim. 3:4), *obstinatus* obstinate; *pietas* piety in the comment, Douay godliness in the verse; *peccare in* offend against (Matt. 18:15); *religiosarcha* religion-founder, also of James; *dapifer* provider of the table; *castella caimitica* Caim's castles; *capitulum infame* disreputable chapter; *dogma* dogma; *signum claustrale* sign of the cloister; *aufugium* shunning.
   **Wave 2 (02–05):** *negociari de* = make merchandise of (2 Pet. 2:3), kept wherever the lemma returns; *cruciata* crusade, *pugna* fight; *patronus* of an order = patron; *speculatores* 28.14 observers; *limitator* limiter, his *patria* district; *habitus* habit (dress and disposition, one word for the pun); *figura* of a habit = shape; *analogum entis* the analogue of being; *obsequium deo* service.
   **Wave 1 (01):** *dure* = sharply (Titus 1:13, Douay), sharing its English with *acute*; *falsi fratres* false brethren, *pseudofratres* false friars; *demonium* demon, *dyabolus* devil; plural *anticristi* lower-case antichrists; *organum* instrument; *desponsari cum* be wedded to; *Lincolniensis* Lincoln.
   **This tract's own words, each with its GLOSSARY row where one exists; propose the rest:** *secta* sect · *secta Cristi*
   the sect of Christ (⛔ never softened to "following": the pun is the thesis, chs. III–IV) · *quattuor secte* the four
   sects (endowed clergy, monks, canons, friars) · *fundacio / fundare* foundation / found (in scripture; the title word) ·
   *ordo* order · *fratres* friars / brethren (CONTEXTUAL: chs. VI, XI, XIII turn on it; C note) · *pseudofratres* false friars (its row;
   in Paul's own words, 2 Cor. 11:26, Douay "false brethren", G note where the pun works) · *ypocrisis* hypocrisy · *exproprietarii* · *pugna / bellum* the Crusade of 1383.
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
are Wyclif's (often roman, with a degree sign: *Matth. xvii°*); give the modern chapter and verse, and check with bible.py where Wyclif's chapter looks wrong.

## Notes

- `[^n]` from 1, the marker placed in the same edit as its note, each opening with a type letter **with a
  full stop** (`**C.**`; the site strips only that form): **T** text · **C** construal · **G** glossary
  (passage-specific only; otherwise a tag) · **S** source · **R** reception/context (a reader's marginal note the editor records; never a corrector's reading, which is **T**). A note that does two
  jobs takes the combined code (`**S/T.**`, `**C/S.**`; lint accepts it). The first occurrence of a CONTEXTUAL
  row in each chunk (*sentencia*, *inconveniens*) always gets its **C** note.
- **Density: about one note per 70–100 Latin words**, fewer where the text is plain. Short, factual,
  says what the Latin does and stops. No modern theology, no evaluation, ⛔ no judgement on whether
  Wyclif's judgement of the friars and the other orders is right.
- **Every identification** other than scripture checked with bible.py gets a ledger row in your report
  with a status: `editor` (a source the editors name), `to-verify` (from memory: every
  patristic, scholastic or canon-law identification you did not read in this session), `verified` (you
  read the source text this session: say where; local PL at `~/patrologia/sources/pl/tei/`). ⛔ Never
  pass memory off as verified. Id `QX<chunk>-<n>` (`QX01-1`; ⚠ `QX`: `Q` alone is *De fundatione sectarum*, and `F` is *De blasphemia*, `A` is *De apostasia*, `B` *De civ. dom.* III, `D` the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*, `L` *De civ. dom.* I, `O` *De off. reg.*), cited
  in the note: "(LEDGER QX01-1)". Give canon law in modern form (C. 23 q. 7 c. 1) and say the form is ours.
  Expect above all: Scripture (Vulgate epistles, quoted at length); the canon law against new orders (X 3.36.9 *Ne nimia
  religionum diversitas*; VI 3.17); Grosseteste ("Lincolniensis"), Richard FitzRalph ("Ardmachanus"), Augustine, Jerome,
  Chrysostom and the *Opus imperfectum*, Bernard; Wyclif's *Trialogus* and *Supplementum*, his other polemical tracts and English
  works (Buddensieg's letters give the pages). Each is `to-verify` until read.

## Model of register

`pilots/wyc-ecclesia-01a.md` (De ecclesia pp. 1–5) is a reviewed model of register and note style: read
it for that only (it predates some GLOSSARY rulings; **GLOSSARY governs**). **The first chunk, `01`**,
carries the `## Headnote` for the whole tract (CONVENTIONS §12 order: occasion, text, the work's move, where it is answered; date,
editor, the manuscripts), each unverified claim marked `[verify]`; ~250 words at most. ⛔ Not the card's summary: "the move" is how the tract *builds* its case.

## Transcription notes

The variant list is either complete against the page-foot apparatus or headed "selected"; none that affects the
English may be left out. A run the front matter says "stood by rule" is identified here (page.line and the printed words), never "not identified": the coordinator lists them in your brief's header or you find it by the Latin. Plate readings and fixes to the Latin (stray stops that were ink flecks) are recorded
there.

## Finish

1. `status: translated` in the front matter (nothing else changes there).
2. `.venv/bin/python scripts/w3/lint.py chunks/christo-et-adversario/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 1125 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | Ruled 2026-10-02 (*Eccl.* 9). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 14.29, 15.17). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| pseudofrater; pseudofratres | false friar; false friars | Kept apart from *pseudomonachus* "false monk". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 139.13). |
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
| potencia regulata racione | power regulated by reason | Pilot. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| decime; pars decima | tithes; the tenth part | |
| dotacio | endowment | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| simonia | simony | Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| beneficium ecclesiasticum | ecclesiastical benefice | Ruled 2026-09-28 (coordinator, delegated). |
| legalitas | legal standing | Ruled 2026-09-28 (coordinator, delegated). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| censura | censure | Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| indulgencie | indulgences | Ruled 2026-09-28 (7 sites). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| blasphemia | blasphemy | With simony and apostasy the three sins against the Trinity (*Apost.* 1.2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 4.2). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| possessionati | the possessioners | Endowed religious. |
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| curia romana | the Roman curia | Ruled 2026-09-28 (*Dial.* 7.8; 5 sites). |
| plenitudo potestatis | plenitude of power | The canonists' term for papal power. Ruled 2026-10-01 (6 sites in *De ecclesia*; first 13.6). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| privilegiandus | the one to be privileged | Ruled 2026-10-02 (*Eccl.* 12). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| conquestus | conquest | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| sompnus / sompnium | sleep / dream | Kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| signanter | pointedly | as earlier chunks; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| credulitas | credence | With *credere*, believe (*Dial.* 23.17–24.4). Ruled 2026-09-28. |
| medium inductivum | a middle term that leads on | Ruled 2026-09-28 (*Dial.* 25.5). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | Ruled 2026-09-28 (coordinator, delegated) (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| famosior | best-known [sense] | Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| citra fidem | short of faith | The contrast with *ex fide*: held on evidence, not as faith teaches. Ruled 2026-09-28 (4 sites). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. Ruled 2026-09-28 (41 sites). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.3–4). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 16–17). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| protervus | obstinate | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| spoliare / spoliacio | despoil / despoiling | Of hell. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 31–32). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| unio | union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 39). |
| diccio (logical) | word | A single term in a proposition. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.3). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| significatum | significate | Kept apart from *signatum* "thing signified". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 111). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| exemplaria / exemplata | exemplars / things exemplified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.6). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 197.1–7). |
| partes proporcionales | proportional parts | The halving division of a continuum. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 194.24). |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.14). |
| proporcio racionalis | rational proportion | The mathematical ratio. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 207.7). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 1.4–2.5, review b1). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.4). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 55.11, 56.15). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| famosius | as best known | The adverb of *famosior*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 90.15). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| yronice | ironically | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.4). |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.9). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.4). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| infinicies | infinitely many times | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 237.10). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| punctale (noun) | punctual | A point-like thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 253.10). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
| punctalitas | punctuality | Beside *punctale*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 269.25). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| vecors; vecorditer; vecordia | faint-hearted; faint-heartedly; faint-heartedness | The medieval sense, not classical "senseless". Ruled 2026-09-28 (5 sites). |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| maxima | maxim | recurring; Poole reads maxime as the noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| practica / praxis | practice | against contemplacio / speculacio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| munus | gift (outside scripture); bribe where Douay has it | Douay varies (gifts Prov. 17:23, bribe 1 Kings 12:3, Exod. 23:8); a ruling would fix the non-scriptural rendering. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| stipendia | wages | the pay given to princes, as Luke 3:14. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| multatus | the one fined | participle of the ruled multacio, fine. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| munus a manu / a ministerio aligena | a gift from the hand / a gift from a foreign service | Gregory's kinds of simoniacal gift; ledger L28b-2. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| expectancia | expectancy | the papal grant of a title to a benefice before it falls vacant; C note at first use. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| regnicole | inhabitants of kingdoms | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| sors | lot | the chance of birth set against election. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| vendicio (venditio) | sale, selling | not vendicacio (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| sors Domini (sacerdotes de sorte Domini) | the Lord's lot | the clericus etymology; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| habilitacio | qualifying | noun of habilitare (to qualify). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| maniace | madly | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| pseudosentencia | false teaching | pairs with sentencia (teaching). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| occidui (nos) | we westerners | the Latin church against the Greeks. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| swadere (quod non) | urge | argues for one side. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| conclusionaliter | by way of conclusion | registrum formula. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificencia | honouring | effectual honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor vicarius | vicarial honour | after potestas vicaria. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| edificatorius | that builds up | adjective of the ruled edificacio building up. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| conquestor | conqueror | beside the ruled conquestus. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| signare (logical) | designate | naming the subject of an argument. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| commilitans | that fight together | the members of the church militant. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| census | tax | tribute paid to rulers, beside tributum tribute (Matt. 17). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| fulmen / fulminare / fulminacio | thunderbolt / fulminate / fulmination | Wyclif's figure for excommunication; fulminate already used in civ-dom-1 38-a, 40-c. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| habilitas | fitness | the qualification that shows in work; beside the inhabilis row (unqualified). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| presentacio / presentare | presentation / present | to a benefice. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| prohibens (noun) | what hinders | the removens prohibens sense. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| usurpative | by usurpation | the devil lord by usurpation, beside nuncupative. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| impertibilis | indivisible | the liege cannot be parted between two lords. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| luciferinus | luciferine | pattern of Lucifer's pride. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| conventiculum | conventicle | the houses of the orders; not pejorative here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| incarceracio | imprisonment | the subject of the chapter's close; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| circumpalpitare | flutter about | of seduced seculars. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| pseudocristiani | false Christians | the print's word, kept apart from pseudochristus false christ. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| stipendiarius | hired soldier | the paid soldier who cannot know whether his general is in grace. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| contestacio | attestation | the bishops' confession turned into witness to the world. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| episcopium | bishopric | the see as an office, beside status episcopalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| excusacio | excuse | the friars' three excuses for silence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| episcopari | be made a bishop | friars raised to bishoprics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| sciencia experimentalis | experimental science | the editor ties it to the charge of sorcery. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| adversancie | oppositions | iurgia et adversancie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitales ecclesie | heads of the church | the great men of the church. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| confessus (noun) | penitent | the one who confesses to the friar. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pseudopropheta | false prophet | Douay, 2 Pet. 2:1. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| expergefacere | awaken | the accidents awaken the soul to consider the sign. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| oracio dominica | the Lord's prayer | fixed phrase. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| symoniace hereticus | simoniacal heretic | the adverb renders as the adjective; under the simonia row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| separabilitas | separability | of an accident from its subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| per se notum | known of itself | under the per-se row; the self-evident principle. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| significancia (panis et vini) | signifying | beside signancia (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| iudaisare | judaize | of those who carry the old law's priestly judgment into the law of grace. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| duodena | dozen | the twelve witnesses. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| signum patens | open seal | sub signo patente sui capitanei: the head of the order's sealed answer, as letters patent; kept apart from the signum row (sign). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| iudaisantes | judaizers | under the iudaisare row; those who argue from Solomon's temple. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| novitas (privata) | novelty | the founders' and Peter's private novelties. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| desidia | slackness | kept apart from accidia sloth. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| experimentatores | those who try them | those who make trial of the private orders; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| curiales | courtiers | the pope's household in Bernard; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| vecorditer | faint-heartedly | of cloisterers withdrawing from the fight. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| irregularis (of the professed religious) | irregular | the regular called irregular because his rule stands outside Christ's (as 01-a n. 15). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| equiparancia | equalling | no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| pseudosatellites | pseudo-satellites | Antichrist's false henchmen; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| pseudoapostoli | pseudo-apostles | against veri Christi apostoli. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| disciplinatus (Christi) | discipleship | hapax-like abstract. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| status viandi | the state of wayfaring | beside status vie and viantes; the state of those on the way. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paupertas habitualis | habitual poverty | the five degrees. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| adventicius | adventitious | what comes to a man from without, against virtues and vices; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| libratur (moderamine) | is balanced | no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| laboricium | labour | Paul's handiwork; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| instinctus | instinct | special promptings of those who hold primacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| defecare | refine | charity cleared of its dregs in purgatory. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| caput virtutum | the head of the virtues | evangelical poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| terminus magistralis | a term used in the masters' way | a school term. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| vestibilia | things to wear | no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| conquirere | acquire | kept apart from conquestus (conquest); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| occupator | occupier | agent noun of the occupare row; tagged there. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| practisare | practise | regula humilitatis docta et practisata; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| intensio | intension | the degree of a quality, beside intendi be intensified. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| ficcio | fiction | a fictive ground of title. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| calumpnia | false charge | the gloss's feigned contradiction. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| contractus | contract | the agreement joining two givings. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| merces | hire | the wage owed for merit, kept apart from premium (reward). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| precium | price | the price of buying and of redemption. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pro modo | for the present | modo, now; not by measure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| merces (merx) | wares | goods for sale; kept apart from the merces row (hire). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| scrutator regis | the king's scrutineer | the officer who would examine clerical purchases. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| extravagantes | extravagants | John XXII's constitutions outside the collections. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| magistratus | magistrates | Augustine's two laws. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| prerogativa dominii | prerogative of lordship | the pope's above other protectors. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| futuricio | being future | the pair of the pretericio row (being past). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dispensarius | the one dispensed | the person a dispensation releases. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| columba (the church) | the dove | Song 6:8; the editor glosses columbe i.e. ecclesie. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| usus iuris / usus facti | use of right / use of fact | John's pair; beside simplex usus facti. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| natura infecta | infected nature | fallen nature, from which polity is brought in. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| separabilia | separable things | goods that can be parted from their holder. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| tradicio sathane | delivering to Satan | 1 Cor. 5:5; kept apart from the tradicio rows (appointment, handing-on, traditions). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| columpne ecclesie | pillars of the church | Peter and Paul (Gal. 2:9). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| liber vite | the book of life | the first sense of sacred scripture. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| terminus iuris | a term of law | the chapter's question. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| ethimologia / derivacio | etymology / derivation | the grammarians' method the chapter rejects. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| socius (cuius est socius) | fellow | the socii row is Wyclif's colleagues in the schools. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| iurista | jurist | beside legista legist and decretista; one word each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| apostemare | fester (over) | the verb of the apostema row (abscess). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| omnivolens | all-willing | beside omnipotens, omnisciens. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| procerus (corpore) | tall of body | from Bede's young nobles. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| pseudodoctor | pseudo-doctor | beside pseudopropheta; doctor kept as doctor. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| pseudoantichristi | pseudo-antichrists | so printed. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| solitudo | solitude (inside Hos. 2:14 and Job 39:6 too, against Douay wilderness) | the argument turns on the word; G note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| conventuales | conventuals | against exclaustrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| venialitas | veniality | abstract beside peccatum veniale. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| convertibilitas | convertibility | against priority quoad causam. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| comminatorie | by way of threat | the precept as a threat only. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccabilitas | peccability | beside the pronitas row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| pes superbie | the foot of pride | Ps. 35:12 Douay, carried into Wyclif's prose. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccatum nature | the sin of nature | against the first man's personal sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccata personalia | personal sins | added to original sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iusticia creata / increata | created / uncreated justice | equivocal pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| caritas consummata | consummated charity | charity with final perseverance. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| difficultacio | making-difficult | noun of the difficultare row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| dimittere (peccata) | forgive | kept apart from remittere remit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| voluntas signi | the will of sign | the schools' term against the will of good pleasure; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| militantes | the militant (the church militant) | beside the ecclesia militans row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| superedificare | build upon | Douay's verb; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| incorrigibiliter | unerringly | of Christ the head intending suffrage; not incorrigibly. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| famosus (modus loquendi famosus sanctorum) | well-known | adjective beside the ruled famose / famosior; untagged here. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| vecorditer | in cowardice | keeping silent about the truth; classically senselessly. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| practisare | reckon with | literally put into practice; C note. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| discipulatus | discipleship | Anselm's pair with monachatus. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| claves sciencie | the keys of knowledge | under the claves row; Luke 11:52 the key of knowledge. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| vices Cristi (simulare) | the place of Christ | the pope's claim; kept apart from vicarius Christi. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| electores | electors | the cardinals who elect the pope; recurs through ch. 3. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| regularius | more by rule | comparative of regulariter (as a rule). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| servicior | more serving | the comparative of service against the comparatives of rank. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| cardinalatus | cardinalate | the office of cardinal; no row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| consulere (with dative) | care for | kept apart from counselling at 66.1. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| multiplicacior | more manifold | the more double. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| servitus (deo) | servitude | the secular lord's principal service owed to God. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| superintendens | superintendent | the bishop as overseer (episkopos). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| privilegialia | privilege-grants | C privilegiaciones. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| protelacio (vite) | prolonging | the accessory cause of Paul's appeal. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| patencia | plainness | the plainness of the danger; A potenciam. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| officiare | officiate | the verb the official is named from; C officere (hinder). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| pseudo-episcopi | pseudo-bishops | beside the ruled pseudocardinales (pseudo-cardinals). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| ficcio | fiction | the second evasion; beside the ficticia row (fiction). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| penitencialia | penitential | penal works are penitential; beside penalia. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| officiarius | officer | singular of the officiarii row; any office-holder. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| confitibile | what is confessable | beside detegendum; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 14, proposed by the translator). |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| confessor | confessor | friars as confessors of lords and kings; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| societas | fellowship | of king, lords and people once the patrimony is in lay hands; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| interregna | interregnums | among the signs of Matt. 24; untagged. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| conventiculares | men of conventicles | beside the conventiculum row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| profunditas | depth | the third dimension of the bread, a body by Aristotle's quantity; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| pseudo-officiarius | pseudo-officer | beside the officiarius row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| proceres | great men | kept apart from the magnates row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| silvestricare | run wild | of the part of England least obedient; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| subtriplum | a third part | the ratio term; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| iudaysmus / saracismus | Judaism / Saracenism | beside the Christianismus row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 22, proposed by the translator). |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| perversus | perverse | against fideles in domino. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| subterfugere (dicere) | shrink from (telling) | Paul's non subterfugi is Douay have not spared; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| participem se constituere | make oneself a partaker | the common saying on consent. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| lupi rapaces; meridiani lupi | ravening wolves; noonday wolves | Douay at Acts 20:29, joined with Ps. 90:6. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| persona sectaliter sequens | follow after the manner of a sect | adverb of secta; keeps the word visible. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| patria (of a limiter) | district | not homeland; contracta has the same English. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| frontose | brazenly | with sine verecundia without shame. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| protervire | be stubborn | with protervus stubborn, Douay at 2 Tim. 3:4; the protervus row has obstinate, which is kept here for obstinatus 44.23. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| propinare | give to drink | the poisoned cup. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| irregularis (of a killer) | irregular | the canonical impediment; beside irregularitas; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| solvere Iesum | dissolve Jesus | Douay at 1 John 4:3, kept in the comment; the union row has loose. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| increpare in confuso | rebuke in an indistinct way | under confuse / confusus. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| accusacio confusa | indistinct accusation | against a man named. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| opinans | he who holds the opinion | beside opinative as an opinion. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. Ruled 2026-12-29 (coordinator, delegated; *Christ. adv.* wave 3, proposed by the translator). |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. Ruled 2026-12-29 (coordinator, delegated; *Christ. adv.* wave 3, proposed by the translator). |
| pseudodiscipulus | false disciple | beside pseudoclerici. Ruled 2026-12-29 (coordinator, delegated; *Christ. adv.* wave 3, proposed by the translator). |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| pseudopredicantes | false preachers | no row. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| duodenarius | twelve (plural twelves) | duodena has dozen and jury. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| tres tercie (ecclesie) | the three thirds | the three estates; beside tercia pars ecclesie. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| operarius | workman | beside laborator, labourer. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| raciones impermixtae | unmixed accounts | racio as account. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| omnisciencia | omniscience | no row. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| mania | madness | noun beside maniace, madly. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| superfluitas (sectarum) | superfluity | noun beside superfluere. Ruled 2026-12-29 (coordinator, delegated; *Contr. dom.* wave 1, proposed by the translator). |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. Ruled 2026-12-29 (coordinator, delegated; *Perf. stat.* wave 1, proposed by the translator). |
| elegit, eleccio (the postulant's; God's) | choice; election | two senses in one tract, C note at 01 n. 4. Ruled 2026-12-29 (coordinator, delegated; *Perf. stat.* wave 1, proposed by the translator). |
| stolidatus | turned dolt | participle beside the stolidus row (dolt). Ruled 2026-12-29 (coordinator, delegated; *Rel. priv. II* wave 1, proposed by the translator). |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. Ruled 2026-12-29 (coordinator, delegated; *Rel. priv. II* wave 1, proposed by the translator). |
| tradiciones (bare, of the orders) | traditions | tagged under tradiciones humane. Ruled 2026-12-29 (coordinator, delegated; *Rel. priv. II* wave 1, proposed by the translator). |
| quidam dominus | a certain lord | the unnamed opponent; under the dominus row; C note. Ruled 2026-12-29 (coordinator, delegated; *Rel. priv. II* wave 1, proposed by the translator). |
| de quanto | so far as | the measure of obedience; no row. Ruled 2026-12-29 (coordinator, delegated; *Quatt. impr.* wave 1, proposed by the translator). |
| racionabilitas | reasonableness | no row. Ruled 2026-12-29 (coordinator, delegated; *Quatt. impr.* wave 1, proposed by the translator). |
| contencio | contention | no row. Ruled 2026-12-29 (coordinator, delegated; *Diss. pap.* wave 1, proposed by the translator). |
| vicarius (Satan's) | vicar | the pope as vicar of Satan; the vicarius rows are of God and Christ. Ruled 2026-12-29 (coordinator, delegated; *Diss. pap.* wave 1, proposed by the translator). |
| mendaciter | lyingly | no row. Ruled 2026-12-29 (coordinator, delegated; *Diss. pap.* wave 1, proposed by the translator). |
| acceptare, acceptacio (in patronum) | accept, acceptance | taking a saint as patron; the acceptance rows are of God and of a bestowal. Ruled 2026-12-29 (coordinator, delegated; *Rel. van.* wave 1, proposed by the translator). |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. Ruled 2026-12-29 (coordinator, delegated; *Rel. van.* wave 1, proposed by the translator). |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. Ruled 2026-12-29 (coordinator, delegated; *Duob. haer.* wave 1, proposed by the translator). |
| simoniacus; symoniace | simoniac; by simony | beside simonia and symoniace hereticus. Ruled 2026-12-29 (coordinator, delegated; *Duob. haer.* wave 1, proposed by the translator). |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. Ruled 2026-12-29 (coordinator, delegated; *Duob. haer.* wave 1, proposed by the translator). |
| licenciare | to license | verb of the licencia row. Ruled 2026-12-29 (coordinator, delegated; *Mend. frat.* wave 1, proposed by the translator). |
| pater mendacii | father of lies | John 8:44; no row. Ruled 2026-12-29 (coordinator, delegated; *Mend. frat.* wave 1, proposed by the translator). |
| laborare (ad curiam) | labour | medieval sense travel; labour kept because ch. 2 argues from the labor viantis; G note 02 n. 1. Ruled 2026-12-29 (coordinator, delegated; *Cit. friv.* wave 1, proposed by the translator). |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. Ruled 2026-12-29 (coordinator, delegated; *Cit. friv.* wave 1, proposed by the translator). |
| eleccio (summi pontificis) | choice | the choosing of Christ, playing on papal election; C note 04 n. 3. Ruled 2026-12-29 (coordinator, delegated; *Cit. friv.* wave 1, proposed by the translator). |
| summus pontifex (Christ, in play with the pope) | highest pontiff | the row has high priest; one English keeps the play with 555.1 and 555.6; C note 04 n. 3. Ruled 2026-12-29 (coordinator, delegated; *Cit. friv.* wave 1, proposed by the translator). |
| specificacio | specification | no row. Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| fides (dare fidem suam) | give one's faith | belief and pledge at once; C note. Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| scrutinium (veritatis) | scrutiny | no row. Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| spiritus dyabolus | spirit devil | against dyabolus incarnatus. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| sathan / sathanas | Satan | the adversary, set apart from dyabolus; no row. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| simulari (for assimilari) | be made like | C note; not simulare, feign. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| cristianismus | Christendom | what the apostles built up; no row. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| stolidus | dolt | kept apart from stultus fool (346.12, 348.14); no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| securare | assure | verb beside securus secure; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| ecclesia malignancium | the church of the malignant | already the rendering in nine places of the corpus, against Douay's assembly at Ps. 25:5; no row found. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| fides militans | the faith militant | after the church militant; C note. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| reprehendere | rebuke | sixth kind of consent; redarguere varies between rebuke and refute in the rows. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| secta cristiana | the Christian sect | beside secta Cristi; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| terminari (ad) | have its term in | of intention and devotion; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| sopitus | laid to rest | of Christ's works; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| anticristivus | antichristian | adjective of the anticristus row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| onerosus, onerare, onustacio | burdensome, burden, burdening | beside the onustas and onus ecclesie rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| citra sectam | short of a sect | by the citra fidem row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| miraculum | miracle | kept apart from mirabile wonder (251.2). Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| opera viva, vivacia | living works | against dead signs; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| seduccio | seduction | of the secular lords; the rows have only seductor and meridiana seduccio. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| circumvencio | circumvention | fraud by getting round a person; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| stipendia (for masses) | wages | by the stipendia row, here for celebrating for the dead. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| irregularitates (plural) | irregularities | canonical bars from orders, by the irregularitas row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| racio vivax | living reason | the ground accepted beside scripture; by the opera vivacia row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| superaltare | portable altar | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| exemplificare (deus) | give an example | beside exemplare exemplify. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| nostrates | our countrymen | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| principium calumpniatum | the principle that was challenged | by the calumpnia (challenge) row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| gentiles consuetudines | pagan customs | by the gentilitas row; Dialogus 26 has heathenism for gentilitas. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| terminare (an institution) | end | as at 249.3; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| electi | the elect | beside predestinati; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| evidencia quietans | evidence that gives rest | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| necessitatus (a Cristo) | put under a necessity | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| manus viva | the living hand | pair of manus mortua the dead hand. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| defendere, quin | gainsay | medieval sense forbid; C note. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| habilior, inhabilior | better qualified, less qualified | by the habilis and inhabilis rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| infectivus | which infect | by the inficere family. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| derivare (humano generi) | pass down | our emendation dirivatum for divinatum; T note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| compendiosissimus | most economical | tagged at the compendiose row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| omnivolus | all-willing | variant form of the ruled omnivolens. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| decrescere (decrevit) | dwindle | of the church's unity; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| dispensare cum | dispense with | verb of the dispensacio row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| beneficencia | beneficence | love shown in a sign. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| facere fidem | produce faith | carry conviction; C note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| finalis gracia | final grace | the grace of final perseverance; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| eleccio (presumpta) | presumptuous choice | under the eleccio (ceca) row; C note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| dyabolus incarnatus | a devil incarnate | of a bad superior; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| seducere (seduxisti) | seduce | parody of redemisti, Ps. 30:6; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| oneracio, onerosus | burdening, burdensome (Douay chargeable, burthensome inside 2 Cor. 11:9) | no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 3, proposed by the translator). |
| culpabiliter | blameworthily | adverb of the culpabilis row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 3, proposed by the translator). |
| servancia | keeping | kept apart from observancia (observance); no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| spoliativus | given to despoiling | adjective of the ruled spoliare. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| citra honorem dei | short of God's honour | beside the citra fidem row; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| appropriator | appropriator | agent noun of appropriare; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| regula saracenica | Saracen rule | as secta saracenica in Ord. frat.; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| expectacio (beatitudinis) | awaiting | no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| altrinsecus | on both sides | both the old order and the new are lost; C note. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| culpabilis | blameworthy | kept apart from culpa fault. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. Ruled 2026-09-28 (coordinator, delegated). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| pseudomonachus | false monk | Kept apart from *pseudofrater* if it appears. Ruled 2026-10-02 (*Eccl.* 13). |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Ruled 2026-10-02 (*Eccl.* 14). Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| ritus | rite | Any usage or observance, not only liturgical. Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| pseudoprepositi | false superiors | Ruled 2026-10-02 (*Eccl.* 15, 358.24). |
| calumpnia (ponere / capere) | challenge (to lay a challenge against / to be open to challenge) | The disputant's formal objection to a premiss. Ruled 2026-10-02 (*Eccl.* 16, 363.18, 363.24, 367.11). |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". Ruled 2026-10-02 (*Eccl.* 16, 366.29). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| ficcio | fiction | As *ficticia*; Wyclif numbers six *ficciones*. Ruled 2026-10-02 (*Eccl.* 16, 385.7). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". Ruled 2026-10-02 (*Eccl.* 17, 389.2–3). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. Ruled 2026-10-02 (*Eccl.* 17, 403.25). |
| habitus fidei | habit of faith | Ruled 2026-10-02 (*Eccl.* 17, 407–408). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| circumscriptive | circumscriptively | Ruled 2026-10-02 (*Eccl.* 18, 423.24). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| pseudocardinales | pseudo-cardinals | Ruled 2026-10-02 (*Eccl.* 18, 426.32). |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". Ruled 2026-10-02 (*Eccl.* 19, 445). |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). Ruled 2026-10-02 (*Eccl.* 19, 445.23). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. Ruled 2026-10-02 (*Eccl.* 19, 463.15). |
| habilis / habilitas; habilitare | qualified / qualification; to qualify | The positive of *inhabilis* "unqualified". Ruled 2026-10-02 (*Eccl.* 19, 469.4). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| signaculum | seal | Ruled 2026-10-02 (*Eccl.* 21, 500.21). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pseudoclerici | false clerics | Cf. *pseudomonachus*. Ruled 2026-10-02 (*Eccl.* 21, 511.17). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| liga | league | Ruled 2026-10-02 (*Eccl.* 22). |
| memoriale | memorial | Ruled 2026-10-02 (*Eccl.* 22). |
| beatitudo circularis | circular blessedness | Hostiensis's term. Ruled 2026-10-02 (*Eccl.* 22). |
| indulgere | to indulge | The etymology (*inde* + *algere*) turns on the verb. Ruled 2026-10-02 (*Eccl.* 23, 549). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. Ruled 2026-10-02 (*Eccl.* 23, 563.10). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| venia | forgiveness | Kept apart from *condonacio* "pardon". Ruled 2026-10-02 (*Eccl.* 23, 573.4). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. Ruled 2026-10-02 (*Eccl.* 23, 575.31). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. Ruled 2026-10-07 (*Pot. pape* 23.17). |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". Ruled 2026-10-07 (*Pot. pape* 29.26). |
| pseudochristus | false christ | Matt. 24:24 (DR "false Christs"). Ruled 2026-10-07 (*Pot. pape* 28.32). |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which. Ruled 2026-10-07 (*Pot. pape* 41.21); qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |
| coraula | choir-leader | Ruled 2026-10-07 (*Pot. pape* 92.17). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| criminosus | criminous man | Ruled 2026-10-07 (*Pot. pape* 06-c). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| Pseudo (as a noun) | the Pseudo | Wyclif's name for the false pope of the eleven conditions (ch. 6). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| pseudopapa | pseudo-pope | Cf. *pseudocardinales*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 180.33). |
| impertinens; impertinencia | irrelevant; irrelevance | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 179–180). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| irregularitas | irregularity | Canonical impediment to orders or office. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 190.30). |
| infundabilis; infundabiliter | without foundation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 195–196). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| memorativa potencia | memorative power | A faculty of the soul (the "power" sense of *potencia*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 219.27). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 263.2). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* ch. 11). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| pastor cesareus | caesarean shepherd | The *papa cesareus* family. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 290.24). |
| questores | questors | Kept apart from *perdoniste* "pardoners". Ruled 2026-10-02 (*Eccl.* 23, 584). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| calumpniator | challenger | Under *calumpnia* "challenge". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 323.10). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| pseudopontifices | false pontiffs | Cf. *pseudoclerici*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 335.1). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| provisio (papal) | provision | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* ch. 12). |
| proventus | proceeds | Kept apart from *redditus* "revenues". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 353.25). |
| decimacio | tithing | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.26). |
| decimantes | tithe-payers | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.24). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| gravandi | those to be charged | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 360.24). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.28). |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 403.25). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. Ruled 2026-10-12 (close-out R2; *Pot. pape* 169.2). |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.14). |
| cordatus | stout-hearted | Not "wise" (C note where it leans). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.6). |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 286–287). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| signum vicarium | vicarial sign | Beside *sensus vicarius*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.14). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 316.12). |
| penitencia (the sacrament) | penance | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| claves | keys | The power of the keys; the compound row *claves potestatis / auctoritatis* stays. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.10). |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.12). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 340.1–25). |
| famose | in the well-known way | The positive beside *famosius*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.24). |
| exemplari | be modelled | Beside *exemplaria / exemplata*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.15). |
| infecte (loquendo) | imperfectly | C *logice* in another hand. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 51.27). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |

---

## Chunk 06: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-06.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-06
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "665.22–668.25"
divisions: "cap. 6 (heading 'CAP. VI.' at 665.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "617 words; 607 confirmed by Fordham or the vote; 9 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n294–n297 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 6: [TITLE]

## ¶1 · 665.22–666.7

> [p. 665] Superest videre, si Petrus fuit appropriate vicarius Cristi in terris et habens super quoscunque reliquos¹ apostolos² ad hoc propriam [p. 666] potestatem.³ Et videtur quod sic,⁴ quia Matth. sexto decimo Cristus singulariter dicit Petro: quodcunque ligaveris super terram, erit ligatum et in celis, et quodcunque solveris super terram, erit solutum et in celis; et ibidem prerogative dicitur sancto Petro: tu es Petrus, et super hanc petram edificabo ecclesiam meam, et tibi dabo claves regni celorum. Et in istam sentenciam sonant fides et usus⁵ ecclesie.

[ENGLISH]

## ¶2 · 666.8–667.14

> [p. 666] Sed antequam ulterius procedatur, videtur dicendum, quid⁶ in isto puncto proposito⁷ sit credendum. Videtur autem probabile, quod omnibus apostolis Cristus dedit plenitudinem potestatis ad ligandum et solvendum⁸ et faciendum quodcunque prelati officium in ecclesia militante, ut plane dicitur Matth. duodevicesimo et Ioh. vicesimo. Aliter enim non fuisset Cristus providus mittendo illos apostolos sic solitarie ad tam separatas provincias regulandum. Non enim consuluerunt⁹ ceteri apostoli ex suis provinciis sanctum Petrum, ac si ab illo papalis potestas necessario¹⁰ emanaret, sed Paulus dicit signanter, quod illi, qui videbantur esse aliquid et columpne ecclesie, nichil sibi contulerunt,¹¹ ut patet Gal. secundo: deus, inquit, personam hominis non accipit; michi enim, qui videbantur esse¹² aliquid, nichil contulerunt, sed e contra cum vidissent, quod creditum est michi¹³ ewangelium prepucii, sicut et Petro circumcisionis¹⁴ — qui enim operatus et Petro¹⁵ in apostolatu circumcisionis, operatus est michi¹⁶ inter gentes — et cum cognovissent graciam dei, que data est michi, Iacobus et Cephas et Iohannes, qui videbantur esse columpne, dextras dederunt michi et [p. 667] Barnabe societatis,¹⁷ ut nos inter gentes, ipsi autem in circumcisione, tantum ut pauperum memores essemus, quod eciam sollicitus fui¹⁸ hoc ipsum facere. Cum autem venisset Cephas Antiochiam, in faciem ei¹⁹ restiti, quia reprehensibilis erat.²⁰ Prius²¹ enim, quam venirent quidam ab Iacobo, cum gentibus edebat; cum autem venissent, subtrahebat et segregabat se timens eos, qui ex circumcisione erant, et simulacioni eius consenserunt ceteri Iudei, ita ut et Barnabas duceretur²² ab eis in illam simulacionem. Sed cum vidissem, quod non recte ambularent ad veritatem ewangelii, dixi Cephe coram omnibus: si²³ tu, Iudeus cum sis,²⁴ gentiliter vivis et non iudaice, quomodo gentes cogis iudaizare? — Istam autem benedictam fidem historiacam spiritus sanctus²⁵ in ewangelio Pauli secundum istam formam²⁶ inseruit ad confundendum superbiam et heresim sequencium prelatorum.

[ENGLISH]

## ¶3 · 667.15–667.18

> [p. 667] Primo igitur patet in hoc ewangelio, quod apud²⁷ deum non est accepcio personarum. Ideo erubescerent heretici dicentes,²⁸ quod Petrus habet ceteris apostolis excellenciorem potenciam,²⁹ quia est episcopus Romanorum.

[ENGLISH]

## ¶4 · 667.19–668.2

> [p. 667] Patet secundo, quod isti tres principales apostoli non contulerunt sensum vel motum ewangelii sancto Paulo, sed quod Iacobus, qui [p. 668] episcopus³⁰ Hierosolymitanus, ubi Cristus fuit episcopus, a deo in hoc ewangelio Simoni³¹ antefertur.

[ENGLISH]

## ¶5 · 668.3–668.6

> [p. 668] Patet tercio, quod mundana honorificencia et nomen vocacionis patris sanctissimi non inter istos apostolos relucebat,³² cum isti precipui confessi sunt, Paulum et Barnabam esse sibi socios, non prelatos dominos aut³³ magistros.

[ENGLISH]

## ¶6 · 668.7–668.10

> [p. 668] Quarto patet, quomodo Paulus ex caritate Petro patenter³⁴ restitit,³⁵ cum certus fuerat, quod peccavit ad relinquendum exemplum aliis, ut ipsi faciant postmodum sine personarum accepcione similiter.

[ENGLISH]

## ¶7 · 668.11–668.14

> [p. 668] Quinto patet, cum quanto fervore et timore no(ce)ndi³⁶ ecclesie Paulus servavit³⁷ contra Petrum ewangelicam libertatem. Et utinam³⁸ ista doctrina foret hodie practizata! Tunc enim cessarent legales ritus istarum sectarum quatuor introducti.

[ENGLISH]

## ¶8 · 668.15–668.25

> [p. 668] Redeundo ergo ad primum propositum patet logicis,³⁹ quod Petrus habuit in aliquo prerogativam supra ceteros apostolos,⁴⁰ et e contra alii Petrum in aliquo excedebant,⁴¹ cum notum sit, quod verbum Cristi, singulariter dictum Petro, fuit exemplar et doctrina sequenti ecclesie militanti. Sed si fuit Petri⁴² excellencia simpliciter supra alios, hoc fuit ex dei gracia et propter meritum humilitatis que floruit excellencius in hoc Petro. Petrus enim dicitur aliqualiter fuisse⁴³ firmus in fide, sed notatur ex dicto Cristi, quod illa fides fuit fundamentaliter gracia Iesu Cristi. Vanum igitur est, nobis ex talibus verbis Petrum⁴⁴ simpliciter anteferre,⁴⁵ sed vivamus humiliter in fide secura et nobis ambiguum dimittamus.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 668: *no(ce)ndi* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 665:
d [vicesimo, l. 17]: v. 26—27
e [decimo, l. 18]: v. 43—44
f [altero, l. 18]: v. 26—27
---
23 al. ABD | de al. C
24 princeps ABC | principalis D
25 in D is add. in mar.: Petrus habuit prerogativam D²
26 in D is add. in mar.: Primatum D²
27 quandam BCD | quendam A
28 fuit AB | erit CD
29 mul. ex fi. scr. quod E | mult. quod (qu. cr. out) ex fi. script. quod A | mult. quod ex fi. script. BCD
30 emungeret C | coniungeret AE | iniungeret B | enim iungeret (ud.) D, but in mar. is add. gigneret D²
CAP. VI.
1 reliquos ABD | aliquos (a ud.) C, but corr. into the text by C¹
2 apostolos ACD,B¹ in mar. | om. B

p. 666:
CAP. VI.
a [decimo, l. 2]: v. 19
b [ibidem, l. 4]: v. 18
c [omnibus, l. 10]: cp. Chronicon Angliae 395
d [duodevicesimo, l. 12]: v. 18
e [vicesimo, l. 13]: v. 23
f [secundo, l. 18]: v. 6—14
---
3 in A is add. in mar.: Si Petrus fuerit supremus apostolus A¹
4 sic BCD | sit A
5 so. fi. et us. ACD | sonat fides ut usus B
6 quid ACD | quod B
7 proposito ACD | proposite B
8 in A is add. in mar..: Omnibus apostolis dedit Cristus plenitudinem potestatis A¹
9 consuluerunt ABCD | consoluerunt E
10 necessario ACD | necessaria A
11 contulerunt ACD | contulerant B
12 esse ABD,C¹ in mar. | om. C
13 quod cred. est michi BE | quod est (est cr. out) cr. est m. A | q. e. cr. m. CD
14 petro circumcisionis etc. ABCD | petro in apostolatu circumcisionis etc. E
15 petro ABD | petrus C
16 michi ACD | et michi B

p. 667:
g [erat, l. 4]: with ref. to note 20 and 21, cp. Corp. iur. can. ed. Leipzig 1879, I, 332
h [Romanorum, l. 18]: cp. the same passage, Ypodigma Neustriae 324
---
17 in D is add. in mar.: Dextras dederunt D²
18 fui ABD | sui C
19 ei ABC | eius D
20 in A is add. in mar.: Cyprianus episcopus p. 24 q. 1ᵒ cap. loquitur ad petrum, dicit, quod omnibus apostolis post resurreccionem suam parem potestatem tribuit. Ad item est Hieronymus, Dist. 95 cap.: Olim idem presbiter et episcopus A²
21 above col. 242ᵃ and ᵇ, in the margin of the folium is written: Ciprianus episcopus p. 24 q. 1ᵒ capitulo loquitur etc. as note 20
22 duceretur ABCD | diceretur E
23 si ABCD | sed E
24 Iudeus cum sis ABCDE | Vulg.: cum Iudaeus sis
25 sanctus ABC | sancti D
26 formam AB,C¹ (inserted in the blank left by C) | foret D
27 apud ABC | sic apud D
28 in D is add. above the col.: Erubescere debent heretici de excellencia Petri D²
29 in A is add. in mar.: Potestatem equalem ligandi et solvendi habuerunt aposotli A¹

p. 668:
30 episcopus BD,A, but in mar. erat A¹ | erat (ud.) episcopus C | erat episcopus E
31 Simoni C (corr. from Simone), AD | Simone BE
32 relucebat ABC | om. D
33 aut AB | ac CD
34 patenter CD,E¹ in mar. | patens ABE
35 restitit ABC | resistit E
36 notandi ABC | vocavi D
37 servavit AB | servat CD
38 utinam ABC | ut iam D
39 logicis ABD | loicis C
40 in D is add. above the col.: Prerogativa D³
41 in A is add. in mar.: Petrus habuit prerogativam aliquam supra alios apostolos et e contra A¹
42 petri AB | pe. (sic) CD, cp. above cap. V, 18 and belowe note 44
43 fuisse BCD,E¹ above the col. | habuisse AE
44 petrum ABC | pe. (sic) D, ep. above cap. V, 18 and VI, 42
45 anteferre ACD | anteferri B
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 07: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-07.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-07
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "669.1–671.17"
divisions: "cap. 7 (heading 'CAP. VII.' at 669.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "568 words; 565 confirmed by Fordham or the vote; 3 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n298–n300 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 7: [TITLE]

## ¶1 · 669.1–669.3

> [p. 669] Habito, quomodo Petrus et ceteri apostoli se habuerunt ad Cristum ad ecclesie serviendum, restat videre, quomodo romanus pontifex vel papa se habeat ad Petri potestatem vicariam subeundum.¹

[ENGLISH]

## ¶2 · 669.5–669.10

> [p. 669] Et constat primo ex fide, quomodo potestas, quam papa exercet, fuit a potestate cesarea derivata, nec habet fundamentum in fide scripture nisi, ut loquar yronice, ex illo Luc. vicesimo altero:² reges gencium dominantur eorum, vos autem non sic. Ideo si non sit potestas nisi a deo, patet, quod maior potestas, quam³ false vendicat, sit potestas sophistica et sic dyabolica usurpata.

[ENGLISH]

## ¶3 · 669.11–670.11

> [p. 669] Primo tamen restat videre, si ad continuacionem regiminis militantis ecclesie oportet, Cristi et Petri vicarium in ecclesia capitaliter presidere.⁴ Et videtur quod non, quia Cristus post ascensionem sui in celum maxime prudenter regebat⁵ ecclesiam tum ex aprte sapiencie domini presidentis, tum eciam ex habilitate⁶ ecclesie militantis. Sed tunc non reliquit⁷ aliquem taliter⁸ presidentem, ergo nec modo debet aliquis taliter⁹ presidere, et in signum istius Paulus vere vocavit Petrum suum socium.¹⁰ Vere confessus fuit, quod Petrus nichil sibi contulit et sibi acute in suo errore seductivo¹¹ ecclesie contradixit. Quomodo ergo non foret maius peccatum, introducere istam novitatem gentilem sine fundacione debita legis dei? Nam licet cesar ex sua stulticia vellet privilegium tale concedere, viri tamen apostolici foret, ipsum renuere. Ideo qui nititur excusare in hoc Silvestrum vel alium a peccato, nititur accusare [p. 670] Cristum et contempnere Cristi legem.¹² Cristus autem tradidit officium et legem suis discipulis, in quibus, quantumcunque habiles fuerint,¹³ forent plenarie occupati. Quis ergo potuit eis dare potestatem extraneam tardantem vel subtrahentem ab illo officio et ad seculare officium a Cristo prohibitum inducentem? Et si dicitur, quod sic dicens imponit calumpniam beato Silvestro et cesari, certum est, quod ex¹⁴ leviori causa imponimus culpam, ut imponit fides ewangelii¹⁵ sancto Petro. Supponi tamen potest, quod sanctus Silvester de isto crimine postmodum penitebat.¹⁶ Hoc tamen asseritur citra fidem, qua creditur, quod Petrus post culpas suas multiplices fructuosius postmodum penitebat.

[ENGLISH]

## ¶4 · 670.12–670.20

> [p. 670] Ex istis patet peccatum paparum sequencium, qui ex vita Petri talem presidenciam mendaciter concludebant,¹⁷ et cum nemo debet mentiri propter salvacionem seculi,¹⁸ patet, quod pape, sic continuantes in hac presidencia, graviter continue peccaverunt. Et hic dicitur, quod a maligno spiritu agitantur,¹⁹ quod locum²⁰ prophanissimum,²¹ in quo effusus fuit sangwis multorum martirum, ut romanum curiam elegerunt.²² Ex continuacione vero sue secularis vite et luciferine superbie patet, quomodo contra Cristum continuant in errore. Ideo fideles cordati contradicerent in hoc romano pontifici.

[ENGLISH]

## ¶5 · 670.21–671.5

> [p. 670] Si igitur Petrus peccavit contra libertatem ewangelii in hoc, quod ab esu cum gentibus se subtraxit, quanto magis anticristive peccat,²³ qui cupit²⁴ super omnem habitabilem²⁵ presidere et non servato officio, quod Cristus limitat, impedit alios, ut volentes ewangelizare [p. 671] et alia opera apostolica²⁶ exercere, per suam fictam et infundabilem iurisdiccionem,²⁷ eciam infundabilem potestatem regis superbie, ne currat libere sermo dei. Et tamen propter timorem servilem nulli vel pauci sunt, qui audent istam sentenciam ewangelicam diwulgare.

[ENGLISH]

## ¶6 · 671.6–671.17

> [p. 671] Persona tamen,²⁸ hec asserens, protestatur,²⁹ quod, si docta fuerit vel aliquis viancium docere sciverit, quod ista sentencia sit fidei scripture vel racioni contraria, wlt ipsam humiliter revocare; credit³⁰ tamen evidenter, quod tenetur ex lege dei, publicare istam sentenciam, quia omittendo peccaret in Cristum et in³¹ eius ecclesiam, cum³² videtur multis peritis probabile, quod iste papa sit precipuus anticristus et coraula ducens exercitum dyaboli contra Cristum, et tamen³³ more³⁴ dyaboli simulat,³⁵ se habere potestatem maiorem ad dimittendum peccata et alias indulgencias ac privilegia concedendum, ultra quam fecerat Cristus vel aliquis apostolorum. Ideo est multis verisimile, quod ista simulata ficcio in dyabolo est fundata.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 669:
CAP. VII.
a [altero, l. 7]: v. 25—26
---
CAP. VII.
1 In D is add. below the col.: Quomodo papa habeat se ad potestatem Petri D² | in A is add. in mar.: Quomodo papa habet potestatem A¹
2 22ᵒ A | 20ᵒ BCD
3 potestas quam etc. ABCD,E¹ with mark of ref. below the col. | potestas sophistica et sic etc. E
4 presidere BD | esse (cr. out & ud.) presidere C | residere A
5 regebat ABC | regebant D
6 habilitate BCD | humilitate A
7 reliquit AB | relinquit CD
8 aliquem taliter A | aliqualiter B | aliqualiter taliter CD
9 taliter ACD | om. B
10 in D is add. in mar..: Paulus vocavit Petrum socium D²
11 seductivo ABC | seduccio D

p. 670:
12 in D is add. in mar.: Qui excusat Silvestrum, accusat Cristum D² | in A mar.: Silvester peccavit dotacionem acceptando A¹
13 fuerint AB | fuerunt CD
14 ex ACD,B¹ corr. into the text | om. B
15 ewangelii ACD | ewangelium B
16 in C is add. below the col.: Silvester penituit C³
17 concludebant ABD | concludebat C
18 in D is add. in mar.: Nemo debet mentiri D²
19 in D is add. in mar.: A maligno spiritu agitantur D²
20 locum ABCD | locum locum (the second lo. cr. out) E
21 prophanissimum ABC | eligerent proph. D
22 in D is add. in mar.: Romanam curiam elegerunt D² | in A in mar.: Roma est locus prophanissimus, quem pape a dyabolo agitati elegerunt A³
23 peccat AE | peccarunt BCD | peccaverunt E¹ in mar.
24 cupit BCDE | peccat (cr. out & ud.) cupit A | cupiunt B¹ corr. into the text
25 habitabilem BD | habitabile A | terram (cr. out & ud.) habitabilem C

p. 671:
b [contraria, l. 8]: With ref. to this protestat of the Author, who here appeals to the Scriptures, cp. Woodford’s interesting Tract in Fasciculus Rerum Expetend. Orth. Grat. ed. Ed. Brown, London 1690, 257
---
26 apostolica BCDE | ewangelica ex (cr. out & ud.) apostolica A
27 in A is add. in mar.: Iurisdiccio pape A¹
28 tamen ABD | autem C
29 in C is add. in mar.: Protestacio magistri (texthand) | in A in mar.: Protestacio doctoris ewangelici A³
30 credit AB | credidit CD
31 in ACD | om. B
32 cum ACD | tamen B
33 tamen AB | cum CD
34 more ACD | mare B
35 similat ABC | similant D
CAP. VIII.
1 et A | atque BCD
2 tamen CD | cum AB
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 08: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-08.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-08
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "671.18–674.5"
divisions: "cap. 8 (heading 'CAP. VIII.' at 671.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "560 words; 554 confirmed by Fordham or the vote; 5 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n300–n303 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 8: [TITLE]

## ¶1 · 671.18–672.5

> [p. 671] Ex istis claret causa divisionis, que est in ecclesia militante. Olim enim fuit per questum Cristi in suis apostolis et pastoribus suis fidelibus, ipsos sequentibus, nostra habitabilis conquisita lacius, quam est modo. Cuius causa indubie est defectus pastorum, qui sunt perversi in mercenarios et¹ lupos, et non secuntur dominum Iesum Cristum et tamen² Petrus, quem pseudoapostoli nominant [p. 672] papam, scribit fidelibus I. Petri secundo: Cristus, inquit,³ passus est⁴ pro nobis⁵ nobis relinquens exemplum, ut sequamur vestigia eius. Quis enim non haberet conscienciam super isto, quod Cristus in persona propria vixit tam aspere et passus est⁶ tam dire,⁷ ut cristiani, qui forent oves sue, ipsum in moribus sequerentur?

[ENGLISH]

## ¶2 · 672.6–672.13

> [p. 672] Si ergo papa, quicunque episcopi vel prelati ecclesie adversantur Cristo in doctrina,⁸ vita et moribus, non mirum, si ex hoc et isto dicto Petri in consciencia vel peccato animi sint⁹ gravati. Si autem perversi sint in mercenarios et¹⁰ lupos,¹¹ non mirum, si laniando et spoliando oves ab ovili domini sint¹² dispersi. Et hec creditur racio, quare secta saracenica, que est hodie longe maior¹³ quam secta cristiana, a cristianismo cecidit.¹⁴ Non dubium, quin pastorum superbia et¹⁵ cupiditas altrinsecus¹⁶ est in causa.

[ENGLISH]

## ¶3 · 672.14–672.17

> [p. 672] Et eadem est causa casus secundi, quare Greci a nominetenus fidelibus sunt divisi.¹⁷ Creditur tamen, quod nostri occidui, qui sunt nimis maniaci,¹⁸ divisi sunt a grecis fidelibus et¹⁹ fide domini Iesu²⁰ Cristi.

[ENGLISH]

## ¶4 · 672.18–673.9

> [p. 672] Hec eciam est tercia causa, quare papis aspirantibus ad dignitatem istam cesaream²¹ popul(i),²² adherentes ipsis, ab unitate fidei sunt divisi. Non dubium, quin error consistit in ipsis pastoribus, qui debent in moribus sequi Cristum. Sed²³ quis eorum est, qui vitam suam corporalem ponit pro ovibus, quin²⁴ pocius vitam corporalem [p. 673] ovium ponunt pro suis superbiis ac avariciis tamquam lupi. Ymo, qui videntur pastores laudabiles, sunt mercenarii, temporale stipendium et non beatitudinem pro sua custodia expectantes. Ipsi autem videntes adventum lupi rapacis, fugiunt ut vecordes, cuius causa est indubie, quod non sunt fundati in fide, spe et caritate, sed in amore temporalium ut mercenarii non mercedem beatitudinis expectantes. Ideo talis mercenarius non est pastor, nec habet oves proprias, cum pro sua²⁵ custodia premium beatitudinis non expectat; patet tota²⁶ ista sententia Ioh. decimo.

[ENGLISH]

## ¶5 · 673.10–673.13

> [p. 673] Sed fideles credunt unionem ecclesie sub²⁷ uno ovili et uno pastore ante diem iudicii vel post in beatitudine,²⁸ quia iuxta dicta superius divisio sectarum in fide et moribus necessario²⁹ est ad unitatem in mercede beatitudinis vel pene finaliter³⁰ reducenda.

[ENGLISH]

## ¶6 · 673.14–673.17

> [p. 673] Unde quidam fideles publicant in wulgari, quod, sicut bonum esset, habere papam,³¹ qui sequeretur³² Cristum et Petrum in moribus et doctrina, sic malum esset, habere papam, qui in hiis duobus foret pastoribus istis³³ contrarius.

[ENGLISH]

## ¶7 · 673.18–673.23

> [p. 673] Secundo dictum est, si papa adversatur istis pastoribus in vita, moribus et doctrina, tunc est precipuus anticristus. Istud autem possunt fideles cognoscere ex fructibus, qui proveniunt³⁴ ex suis laboribus. Et comperto, quod pastores isti sophistici sunt taliter anticristus,³⁵ tunc sunt tamquam dyaboli detestandi, quia episcopus animarum Iesus Cristus, in celis residens, est caput vivax tocius ecclesie militantis.³⁶

[ENGLISH]

## ¶8 · 673.24–674.5

> [p. 673] Tercio dictum est, si cristiani adorent huiusmodi anticristum,³⁷ ac si fuerit verus Cristus, tunc dyabolus per hoc habet desideratum medium ad seducendum populum ad infernum.³⁸ Ideo cum ex fide I. Cor. quarto et undecimo³⁹ nemo debet sequi in moribus Petrum, [p. 674] Paulum vel aliquem cristianum, nisi de quanto ipse sequitur dominum Iesum Cristum, patet, quod error istorum ficte pastorum deviancium positus est in signum, ut fideles ab eis fugiant et sequantur dominum Iesum Cristum. Nescio contradicere isti sentencie, cum sit propinqua fidei cristiane.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 672: *Si* (print = bt (coordinator, plate 2026-12-29)) [BT-ONLY]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 671:
b [contraria, l. 8]: With ref. to this protestat of the Author, who here appeals to the Scriptures, cp. Woodford’s interesting Tract in Fasciculus Rerum Expetend. Orth. Grat. ed. Ed. Brown, London 1690, 257
---
26 apostolica BCDE | ewangelica ex (cr. out & ud.) apostolica A
27 in A is add. in mar.: Iurisdiccio pape A¹
28 tamen ABD | autem C
29 in C is add. in mar.: Protestacio magistri (texthand) | in A in mar.: Protestacio doctoris ewangelici A³
30 credit AB | credidit CD
31 in ACD | om. B
32 cum ACD | tamen B
33 tamen AB | cum CD
34 more ACD | mare B
35 similat ABC | similant D
CAP. VIII.
1 et A | atque BCD
2 tamen CD | cum AB

p. 672:
CAP. VIII.
a [secundo, l. 1]: v. 21
---
3 inquit ACD | in quid B
4 in D is add. below the col.: Cristus passus est pro nobis D³
5 pro nobis AB | om. CD
6 passus est A | vixit CD | om. B
7 dire ABC | dure D
8 in D is add. below the col.: Prelati adversantur Cristo D³
9 sint AB | sunt CD
10 et A | vel in B | vel CD
11 in D is add. below the col.: Perversi sunt in lupos D³
12 sint AB | sunt CD
13 hodie longe maior ACD | hodie maior B, but B¹ has add. in mar. longe
14 cecidit ABC | occidit D | in A is add. in mar.: Quare secta saracenica a cristianismo cecidit et sic de grecis fidelibus divisis a nominetenus fidelibus A³
15 et A | atque BCD
16 altrinsecus BCD | altrisentis A,E
17 in D is add. below the col.: A Grecis divisi sunt D¹
18 maniaci ABC | numerati D
19 et BCD | ex A
20 Iesu ACD | nostri Iesu B
21 in D is add. below the col.: Ad dignitatem aspirantes cesaream D³
22 all codd. read populo
23 sed A | si BCD
24 quin ABCD | quando E, cp. cap. IX, note 22; X, 18

p. 673:
b [decimo, l. 9]: v. 1—15
c [superius, l. 12]: cp. above cap. II
d [quarto, l. 27]: v. 16
e [undecimo, l. 27]: v. 1
---
25 sua BCD | suo A
26 tota ACD | om. B
27 sub BC | super AD
28 in A is add. in mar.: Quando erit unus pastor et unum ovile A³
29 necessario AD | necesse BC
30 finaliter ACD,B¹ in mar. | fideliter B
31 in D is add. below the col.: Bonum est habere papam D³
32 sequeretur BCD | sequetur A
33 istis ABC | om. D
34 proveniunt ABC | proveninuit D (a corr. word, probably proveniunt)
35 anticristus ABCD | anticristi E
36 in D is add. in mar.: Caput Cristus D²
37 in D is add. in mar.: Adorare anticristum D³
38 infernum BCDE | inferum A
39 et undecimo BCDE | et 11° (cr. out) A

p. 674:
CAP. IX.
a [sui, l. 22]: With ref. to this use of sui, cp. cap. VII p. 669: post ascensionem sui, cap. XIII p. 687: sui cum illis societas and frequently
---
CAP. IX.
1 principio BCDE | p , ut (sic) A, the passage is illegible in consequence of an erasure having taken place
2 in A is add. in mar.: Si papa licite eligit 12 cardinales A¹
3 in D is add. in mar.: De eleccione D³
4 multas ABC | multos D
5 duodecim ACD | 2ᶜⁱᵐ B
6 ipsi BCD | Cristi A
7 presumpcio ACD | presupscio (cio cr. out) B
8 loco BCDE | laco A
9 quod ABC | quia D
10 conturbant ABC | perturbant D
11 defectu AB | effectu CD
12 in D is add. in mar.: Eleccio erronea duorum paparum D³
13 secundum B | secundam ACD
14 utramque vel AB | utramque partem vel CD
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 09: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-09.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-09
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "674.6–676.15"
divisions: "cap. 9 (heading 'CAP. IX.' at 674.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "476 words; 473 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n303–n305 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 9: [TITLE]

## ¶1 · 674.6–674.9

> [p. 674] Superest scrutari profundius errorem in isto principio,¹ ut caucius caveatur.² Dicitur enim, curiam illam statuere sibi pro regula, quod papa, qui sit summus Cristi vicarius in terris, a cardinalibus eligatur.³

[ENGLISH]

## ¶2 · 674.10–674.19

> [p. 674] Videtur autem error in isto principio multas⁴ sequentes hereses parturire. Cristus enim, verus deus et homo, ex summa sapiencia elegit sibi duodecim⁵ apostolos, et ex fide cardinales non possunt equiparari in isto ipsi⁶ sapiencie increate. Ergo stulta presumpcio⁷ foret, hoc sine evidencia fidei attemptare. Quando ergo papa non est sufficiens ad eligendum sibi cardinales loco⁸ apostolorum, multo magis ipsi cardinales non sufficiunt, sine errore papam eligere tamquam Cristum. Et confirmacio istius est ex hoc, quod⁹ multi pseudocardinales sunt electi per eleccionem istam stolidam, qui postmodum multum onerant ecclesiam et conturbant.¹⁰

[ENGLISH]

## ¶3 · 674.20–675.7

> [p. 674] Et idem patet in defectu¹¹ de eleccione erronea istorum paparum duorum; que eleccio non potest subterfugi fuisse erronea¹² secundum¹³ utramque vel¹⁴ alteram sui partem. Et verisimile est multis, quod partes dividentes ecclesiam totam occiduam, swadentes [p. 675] eleccionem sibi contrariam, fuisse erroneam, verum¹⁵ dicunt, cum naturali instinctu homines desiderant¹⁶ et consenciunt veritati. Et sic est verisimile, quod ambe elecciones paparum ad primatum huiusmodi¹⁷ erant stulte; similiter non procedere in sibi ambiguo, ubi operacio securior et meritorior, magis patet, sed eleccio paparum per istos cardinales est ipsis ambigua, et operacio securior et meritorior est¹⁸ a domino limitata.

[ENGLISH]

## ¶4 · 675.8–675.10

> [p. 675] Ergo eleccio illa est secundum dei prudenciam¹⁹ dimittenda, et alia operacio, ut ewangelizacio, diccio oracionis dominice vel alia a²⁰ deo ordinata ad edificacionem ecclesie est humiliter amplectenda.

[ENGLISH]

## ¶5 · 675.11–675.18

> [p. 675] Nam iuxta principium fidei dictum a Hieronymo²¹ et incorporatum in Decretis de Con. dist. quinta: non mediocriter peccat, qui dimisso magis bono et magis facili elegit minus bonum. Sed quis dubitat, quin²² recta ewangelizacio sit securior atque facilior quam pape talis eleccio? Ergo electores debent hoc maius bonum eligere et insecurum dimittere. Et ista videtur esse sentencia apostoli Rom. decimo quinto, quando dicit: non enim audeo aliquid eorum loqui, que per me non efficit Cristus.

[ENGLISH]

## ¶6 · 675.19–676.6

> [p. 675] Numquid credimus istos electores cognoscere, quod Cristus ad edificacionem ecclesie elegit²³ hunc in²⁴ papam? Videtur ex facto apostolorum post missionem spiritus sancti contrarium. Nam ipsi [p. 676] eligendo Matthiam non audebant istud presumere, sed miserunt sortem super Matthiam et Ioseph, et cecidit sors super Matthiam, ut patet Act. primo. Que ergo prudencia est, quod iste cetus cardinalium est Paulo et istis apostolis in eligendo hunc summum Cristi vicarium, quem fingunt esse superiorem Matthia, audacior? Revera videtur, quod sit²⁵ irregularis eleccio et frontosa.²⁶

[ENGLISH]

## ¶7 · 676.7–676.15

> [p. 676] Similiter ecclesia Cristi posset regulari prospere²⁷ et quiete sine tali papa,²⁸ ut patet de tempore ab ascensione usque ad dotacionem ecclesie. Ergo cum nec racio nec auctoritas eleccionem huiusmodi introduxit, videtur, quod pape talis eleccio et potestatis sue libracio²⁹ sint³⁰ contrarie racioni. Et hoc patet ex facinore, a papis precedentibus³¹ pullulante.³² Capit enim papa supra suam noticiam atque potenciam regulam ad regendum totam ecclesiam militantem,³³ cum nunc supponunt,³⁴ quod vita sua et mandatum suum sit regula cunctis fidelibus ad viandum.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 674: *paparum* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 674:
CAP. IX.
a [sui, l. 22]: With ref. to this use of sui, cp. cap. VII p. 669: post ascensionem sui, cap. XIII p. 687: sui cum illis societas and frequently
---
CAP. IX.
1 principio BCDE | p , ut (sic) A, the passage is illegible in consequence of an erasure having taken place
2 in A is add. in mar.: Si papa licite eligit 12 cardinales A¹
3 in D is add. in mar.: De eleccione D³
4 multas ABC | multos D
5 duodecim ACD | 2ᶜⁱᵐ B
6 ipsi BCD | Cristi A
7 presumpcio ACD | presupscio (cio cr. out) B
8 loco BCDE | laco A
9 quod ABC | quia D
10 conturbant ABC | perturbant D
11 defectu AB | effectu CD
12 in D is add. in mar.: Eleccio erronea duorum paparum D³
13 secundum B | secundam ACD
14 utramque vel AB | utramque partem vel CD

p. 675:
b [quinta, l. 12]: i. e. in Decretis, de Consecratione, Dist. V. The passage is to be found Corp. iur. can., Decr. p. III de Consecratione, dist. V., cp. 24; it runs as follows: Mediocre bonum non est magno praeferendum. Item Hieronymus (in regula monachorum ex Hieronymo collecta — Polycarpus l. 3 t. 25): Non mediocriter errant, qui bono magno praeferunt mediocre bonum. Nonne rationabilis homo dignitatem amittit qui vel ieiunium caritati aut vigilias praefert sensus integritati, ut propter abstinentiam immoderatam atque indiscretam psalmorum vel officiorum decantationem aut amentiae aut tristitiae notam incurrat? etc. — Cp. Corp. iur. can., Lpzg. 1879, I, 1418
c [quinto, l. 17]: v. 18
---
15 verum AB,C² in the text, C¹ in mar. | unum CD
16 desiderant AD | considerant C | desiiderant B this orthography is peculiar to B, cp. also consiiderare, hiistoriacam and some others
17 huiusmodi ACD | huius B
18 est ABCD,E¹ in mar. | om. E
19 prudenciam ABD | prudencia C
20 a BCDE,A¹ in mar. | om. A
21 Hieronymo ABC | Cristo D
22 quin ABCD,E¹ in mar. | quando (ud.) E
23 elegit ABC | eligit D
24 in ACD,B¹ corr. into the text | om. B

p. 676:
d [primo, l. 3]: v. 26
---
25 sit ABCD,E¹ in mar. | om. E
26 in E is add. above the col.: Eleccio pape unde redditur insecura et periculosa E²
27 prospere ABDC¹ | in C there is a lakuna
28 in A is add. in mar.: Regulari potest ecclesia sine papa A³
29 libracio ABC | liberacio D
30 sint ACD | sit B
31 precedentibus ABD | procedentibus C
32 pululante ABC | pululantem D
33 eccl. militantem ACD | eccl. introducto nam ex dignitate presumpta (from int. ud.) militantem B, the scribe got into the wrong line, cp. commencement of cap. X
34 supponunt A | supponitur BCD
CAP. X.
1 In D is add. below the col.: Ex dignitate presumpta fides est sopita D³
2 dyabolica ABC | dyaboli D
3 in D in mar.: Papa non errat A¹
4 quidquam ABC | quemquam D | quidquid C² in mar.
5 sic CD | om. AB
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 10: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-10.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-10
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "676.16–679.18"
divisions: "cap. 10 (heading 'CAP. X.' at 676.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "678 words; 676 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n305–n308 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 10: [TITLE]

## ¶1 · 676.16–676.18

> [p. 676] Ex istis lucescit error pullulans ex errore isto temere in ecclesiam introducto; nam ex dignitate presumpta papali fides catholica est sopita¹ et fides dyabolica² introducta.

[ENGLISH]

## ¶2 · 676.19–677.12

> [p. 676] Nam hodie capitur tamquam fides, quod non est possibile, papam manentem papam errare in moribus et specialiter in fide catholica,³ quia capitur tamquam regula, quod si papa quidquam⁴ diffinierit, tunc erit fides et sic⁵ infinita de privilegis, indulgenciis [p. 677] et⁶ excommunicacionibus et censuris aliis capiuntur a simplicibus tamquam fides, et cum certum sit, quod⁷ papa sit vir temptabilis, et a multis dyabolis assidue est temptatus, nec⁸ est deus necessitatus, electoribus istis condescendere, dando isti pape graciam et virtutem, patet, quod faciliter potest corruere in quamcunque⁹ voraginem viciorum. Nam apostoli ut Petrus et ceteri in presencia magistri optimi in multa vicia corruerunt.¹⁰ Quare ergo est¹¹ deus necessitatus¹² ad dandum huic pape graciam, qui preter eius auctoritatem in suum tam eximium vicarium est electus? Revera videtur, sic opinantes blaspheme innuere, quod apud Cristum sit necessario accepcio personarum, quod est contra apostolum ad Gal. secundo et sepe alibi.

[ENGLISH]

## ¶3 · 677.13–677.20

> [p. 677] Similiter cum superbia sit pes inducens in totam voraginem viciorum, et iste primatus contra mandatum domini sapit manifestam superbiam,¹³ videtur, quod iste prelatus sit manifestissime labilis in peccatum. Nam Psalmo tricesimo quinto dicitur: non veniat mihi pes superbie, et manus peccatoris non moveat me. Ex quo fideles eliciunt, quod superbia est primus pes,¹⁴ per quem peccator a deo decidit, ut patet de Lucifero et aliis personis in ecclesia a deo apostatantibus.¹⁵

[ENGLISH]

## ¶4 · 677.21–678.9

> [p. 677] Et quantum ad manus peccatorum, ad varietates criminum excitantes, patet, quod papa ex suo presumpto officio ad diversitatem consensus peccati multorum hominum est temptatus. Ubi enim Cristus noluit ex sua omnisciencia esse iudex vel divisor bonorum fortune,¹⁶ ut patet Luc. duodecimo, papa capit supra¹⁷ [p. 678] se, esse iudex vel divisor omnium beneficiorum ecclesie propter lucrum, nec dubium, quin¹⁸ papa non habet generaliter scienciam, quin dat consensum multis dyabolis in particione huiusmodi sic presumpta.¹⁹ Que ergo fides, quod iste papa peccare non poterit?²⁰ Et si dicatur, quod peccare non poterit manens papa, eque evidenter vel evidencius nullus predestinatus peccare poterit manens in gracia.²¹ Hoc enim patet ex famosa significacione terminorum fidei,²² sed iste terminus papa et hec sompniata sentencia non sunt fundata ex racionibus vel scriptura.

[ENGLISH]

## ¶5 · 678.10–678.26

> [p. 678] Similiter ut fides capitur, quod papa sit pater²³ sanctissimus et caput ecclesie in tantum, quod, ut experimento didici, negans istam sentenciam erit tamquam hereticus persecutus. Sed certum est, quod nec papa in persona propria nec ecclesia²⁴ conversans cum illo, cui non sit revelacio, scit,²⁵ si predestinatus fuerit vel prescitus et per consequens, si sit membrum ecclesie vel dyabolus incarnatus. Quomodo ergo perversa est in fidem²⁶ ista presumpcio, quod papa necessario est salvandus et errare non²⁷ poterit in agendis. Ista quidem blasphemia acueret dyabolice multos homines, ut sint pape, quod²⁸ possint²⁹ credere istam heresim, quod postmodum errare non poterunt³⁰ vel peccare. Sed colligat papa cum suis cardinalibus et aliis Cristi fidelibus sensum suum et videat, si papa potest esse contrarius Iesu Cristo, videat, si revelacionem habuerit de futuris contingentibus sibi ipsi, si³¹ alium papam adversantem sibi cum suis consencientibus excommunicare poterit et e contra, ymo generaliter, si dando indulgenciam³³ vel fulminando censuram conformis fuerit deo suo.

[ENGLISH]

## ¶6 · 679.1–679.7

> [p. 679] Que ergo certitudo, quod papa tam stolidus errare non poterit vel peccare! Numquid credimus partiri poterit beneficia ecclesiastica imperitis³³ propter primos fructus vel aliud munus, quod³⁴ expresse sapiat symoniam? Numquid Simon Magus³⁵ propter mentem peccatis infectam et recessum ab imitacione Cristi eximitur, ne committere poterit³⁶ symoniam? Numquid ille terminus aut officium illud sine Cristi licencia introductum³⁷ facit ista miracula?³⁸

[ENGLISH]

## ¶7 · 679.8–679.18

> [p. 679] Revera si vite Cristi sit manifeste contrarius, est evidens, quod sit dyabolus, cum Matth. decimo sexto³⁹ docet fides, quod Petrus, ut videtur, pia intencione et simplici dicens⁴⁰ Cristo: absit hoc a te, domine, vocatus fuit sathanas⁴¹ ab ipsa veritate: vade, inquit Cristus, post me, sathana. Et indubie si perseverasset finaliter⁴² in illo proposito adversarius⁴³ Cristo in sua⁴⁴ voluntate, ut ceperat Petrus, fuisset dyabolus condempnandus. Numquid credimus, papas aliquos adversantes Cristo in sua voluntate in illa adversancia⁴⁵ interire?⁴⁶ Multi possunt credere, quod multi pape possunt superbia indurari tamquam dyabolus et mori in tali adversancia, quam taquam sathanas adversantur⁴⁷ domino Iesu Cristo.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 676:
d [primo, l. 3]: v. 26
---
25 sit ABCD,E¹ in mar. | om. E
26 in E is add. above the col.: Eleccio pape unde redditur insecura et periculosa E²
27 prospere ABDC¹ | in C there is a lakuna
28 in A is add. in mar.: Regulari potest ecclesia sine papa A³
29 libracio ABC | liberacio D
30 sint ACD | sit B
31 precedentibus ABD | procedentibus C
32 pululante ABC | pululantem D
33 eccl. militantem ACD | eccl. introducto nam ex dignitate presumpta (from int. ud.) militantem B, the scribe got into the wrong line, cp. commencement of cap. X
34 supponunt A | supponitur BCD
CAP. X.
1 In D is add. below the col.: Ex dignitate presumpta fides est sopita D³
2 dyabolica ABC | dyaboli D
3 in D in mar.: Papa non errat A¹
4 quidquam ABC | quemquam D | quidquid C² in mar.
5 sic CD | om. AB

p. 677:
CAP. X.
a [secundo, l. 11]: v. 6
b [alibi, l. 12]: cp., for instance, Deut. 10, 17; II Chron. 19, 7; Job 34, 19; Ecclesi. 35, 16; Acts 10, 34; Rom. 2, 11; I Pet. 1, 17
c [quinto, l. 16]: cp. Ps. 36, 12
d [duodecimo, l. 25]: v. 22—29
---
6 et A | de B | om. CD
7 et cum cert. sit quod A | et tamen certum est cum BCD
8 nec ABD | ut C
9 quamcunque ACD | quantamcunque B
10 in A is add. in mar.: Petrus et ceteri in presencia magistri optimi in vicia corruerunt A³
11 est AB | om. CD
12 qua. er. est de. nec. A | qua. er. de. est. nec. B | qua. er. de. nec. CD
13 in D in mar.: Primatus sapit manifestam superbiam D³
14 in A in mar.: Pes primus est superbia A³
15 apostatantibus BC | apostotantibus AD
16 in A is add. in mar.: Papa dividens beneficia errat A¹
17 supra ACD | super B

p. 678:
e [terminorum, l. 7]: cp. above p. 176 ff.
---
18 quin ABCD | quando E, cp. cap. VIII, 24; IX, 22
19 presumpta AB | presumptam CD
20 in D is add. in mar.: Que ergo fides etc. — poterit D³
21 in A is add. in mar.: Papa non potest peccare manens papa A¹
22 ex fam. sign. term. fi. AB | ex famoso sermone ter. fi. C | e scenoso sermone dominorum fi. D
23 pater ABC | om. D
24 nec ecclesia AB | nec eciam eccl. D, (eccl. ud.) C
25 scit E | nescit A, but ne cr. out by A¹,BCD,E¹ in mar.
26 fidem ABD | fide C
27 non ABCD | om. E
28 quod CDE,A¹ in mar. | quia AB
29 possint AB | possunt CD
30 poterunt ABC | potuerit (?) D
31 si ABC | scilicet B
32 indulgenciam ABC | sentenciam indulg. D | sentenciam C¹ in mar.

p. 679:
f [sathana, l. 12]: v. 22—23
---
33 imperitis ACD | imperitus B
34 vel aliud munus quod AC | vel al. minus quod B | vel ad munus aliquod quod D
35 magus ABCD | magnus E
36 poterit ABC | posset D
37 introductum ABC | introductam D
38 ista miracula ABD | ista (cr. out & ud.) miracula ista C, but transposed by marks, therefore ist. mir.
39 16° ABD | 10 C
40 dicens ABD | dicere C
41 in D is add. in mar.: Petrus vocatus fuit Sathanas D³
42 finaliter ABCD | dyabolus condempnandus (ud.) finaliter E, the copier got into the wrong line, deceived by fuisset
43 adversarius A | adversans BCD
44 sua CD | om. AB
45 adversancia BCD | adversitate A
46 interire AB | in terris CD
47 adversantur B | adversaretur AC | adversatur D
CAP. XI.
1 From this chapter on to the end of the Tract, cod. III. G. 16., δ, fol. 36ᵃ (of the Univ.-Library at Prague) contains our text. Its title (written by the texthand) runs thus: Capitulum undecimum ex tractatu wikleff de cristo
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **06** (pp. 665–668): p. 665 *Iesus*; p. 665 *hoc*; p. 666 *potestatem.*; p. 666 *Ioh.*; p. 666 *vidissent,*; p. 667 *societatis,*; p. 667 *erat.*; p. 667 *Iacobo,*; p. 667 *Iudei,*; p. 668 *episcopus*; p. 668 *Iesu*
- **07** (pp. 669–671): p. 669 *seductivo*; p. 670 *contempnere*; p. 670 *legem.*; p. 671 *Iesum*
- **08** (pp. 671–674): p. 671 *Iesum*; p. 672 *Iesu*; p. 672 *popul(i),*; p. 673 *Iesus*; p. 674 *Iesum*; p. 674 *Iesum*
- **09** (pp. 674–676): p. 674 *Iesum*; p. 674 *Iesum*; p. 675 *a*; p. 675 *Nam*; p. 676 *nec*
- **10** (pp. 676–679): p. 676 *nec*; p. 677 *excommunicacionibus*; p. 678 *Iesu*; p. 679 *Iesu*; p. 679 *XI.*
