# Translation brief: christo-et-adversario 01–05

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/christo-et-adversario/wyc-christo-et-adversario-01.md chunks/christo-et-adversario/wyc-christo-et-adversario-02.md chunks/christo-et-adversario/wyc-christo-et-adversario-03.md chunks/christo-et-adversario/wyc-christo-et-adversario-04.md chunks/christo-et-adversario/wyc-christo-et-adversario-05.md` once and fix what it reports.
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
editor, the seven manuscripts), each unverified claim marked `[verify]`; ~250 words at most. It explains the scribal joke above
ch. I: *Plexitic de Sanetha Enciosolu* is *Explicit de Sathane Solucione* with its syllables turned about (the colophon of the tract
before it in the manuscript, which Buddensieg prints here). ⛔ Not the card's summary: "the move" is how the tract *builds* its case.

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

## Glossary (the 970 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | Ruled 2026-09-28 (4 sites). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. Ruled 2026-10-01 (≈22 sites in *De ecclesia*; first *Eccl.* 10.12). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| orator | CONTEXTUAL: bedesman / advocate / suppliant | Plural *oratores* "bedesmen" (Dialogus ruling); of one who pleads the church's cause (*orator ecclesie*, *Eccl.* 165.25, 166.4) "advocate", with a **C** note. Ruled 2026-10-02. Of one who prays to God himself (*devotus Dei orator*, *Pot. pape* 68.17) "suppliant", with a **C** note; ruled 2026-10-07. |
| exempcio | exemption | Ruled 2026-10-02 (*Eccl.* 9). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.23–25). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.27). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
| dominacio | exercise of lordship | Kept apart from *dominium*. Ruled 2026-09-28 (6 sites). |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Ruled 2026-09-28 (22 sites). Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| clerus cesareus | the caesarean clergy | Wyclif's term for clergy in secular office. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| simonia | simony | Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| patronus | patron | Of a benefice. Ruled 2026-09-28 (coordinator, delegated) (13 sites). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| oratores | bedesmen | Those bound or paid to pray for a benefactor; Pollard's side-note word. Not "those who pray". Ruled 2026-09-28 (5 sites). |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| blasphemia | blasphemy | With simony and apostasy the three sins against the Trinity (*Apost.* 1.2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 4.2). |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| conquestus | conquest | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| caritas obiectiva / subiectiva | objective / subjective charity | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| accidia | sloth | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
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
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. Ruled 2026-09-28 (41 sites). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. Ruled 2026-10-01 (*Eccl.* 21.27). |
| aggregative | aggregatively | The church taken as an aggregate of its members. Ruled 2026-10-02 (26.21). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| influxus / influere | inflow / flow in | The head's inflow of grace into the members; not "influence" (which renders *influencia*). Ruled 2026-10-02 (33–34). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). Ruled 2026-10-02 (73.11). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| compossibilis | compossible | Ruled 2026-10-02 (271.13). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.1). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 13.3). |
| abstractive | abstractively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 10.6). |
| copulative (adv.) | conjunctively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 9.23). |
| ypostatice | hypostatically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 12.2). |
| ypostaticus | hypostatic | *Unio ypostatica* "the hypostatic union". Ruled 2026-10-23 (coordinator, close-out review; *Incarn.* 220.23). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| regnacio | reigning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| individuum | individual | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 35.7). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| unio | union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 39). |
| universitas creaturarum | the totality of creatures | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| Doctor Subtilis | the Subtle Doctor | Scotus. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.24). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| moderniores loquentes | the more modern speakers | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 59.21). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| ypostasis | hypostasis | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| intricaciones sophistice | sophistical entanglements | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 82). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| illusor | deceiver | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| illusivus | deceptive | Beside *illusor*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 92.9). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| exemplaria / exemplata | exemplars / things exemplified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.6). |
| mathematici | mathematicians | The astrologers (configurations of the heavens), C note at first use; not the modern sense. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 140.11). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 142.10). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 151.17). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| concretum / abstractum | concrete [term] / abstract [term] | *Homo* the concrete, *humanitas* the abstract. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.25). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.1). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 196.18). |
| partes proporcionales | proportional parts | The halving division of a continuum. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 194.24). |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.14). |
| proporcio racionalis | rational proportion | The mathematical ratio. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 207.7). |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.23). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 214). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 221.20). |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 225.6). |
| mixtim (bare) | in a mixed way | Beside *predicacio mixtim*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 230.21). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| accidens sine subiecto | accident without a subject | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.19). |
| substancia | substance | Beside *substancia prima / secunda*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.14). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.4). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.16). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| illusio | illusion | Kept apart from *decepcio* "deception". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 57.10, 57.24). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| extense loquendo | speaking in an extended sense | Cf. *large / stricte loquendo*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.15). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| locucio effectiva | effective speech | The words of institution that do what they say. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 115.10). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 128.24). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.9). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| qualitas prima | first quality | Hot, cold, wet, dry. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 197.24). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| visio intuitiva / abstractiva / enigmatica | intuitive / abstractive / enigmatic vision | The schools' kinds of cognition; *enigmatica* after 1 Cor 13:12. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.4). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| qualitas secunda | second quality | Beside *qualitas prima*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 236.11). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| illabi | to flow into | Ruled 2026-09-28. |
| mixtim dominantes | those exercising lordship in a mixed way | the greater part of the church, civil and evangelical at once; the mixtim (bare) row covers the adverb. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| maxima | maxim | recurring; Poole reads maxime as the noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| heredes quoad corpus | heirs as to the body | the fee-tail formula, set by Wyclif against inhabiles quoad Deum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| theologus | theologian | recurs as the denominated title; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| locucio (bare) | locution | Wyclif's word for a spoken proposition about God (Deus est leo); rows exist only for locucio tropica / effectiva. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| quadrimembris | fourfold | after the quintimembris row (fivefold). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| conclusionaliter | by way of conclusion | registrum formula. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| vir duplex | a double man | the prelate with order and without virtue; kept literal for the play on dupliciter. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| ierarchia / yerarchia | hierarchy | the three estates called hierarchies (oratores, defensores, laboratores). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| defensores | defenders | the second estate beside the ruled seculares domini. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| conquestor | conqueror | beside the ruled conquestus. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| taciturnitas | silence | silence as a species of consent, the canonists' maxim. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| commilitans | that fight together | the members of the church militant. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| dormicio | sleeping | kept apart from the ruled sompnus sleep, as the passage alternates them. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| patronatus | patronage | the thing held, beside ius patronatus (right of patronage). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| conventiculum | conventicle | the houses of the orders; not pejorative here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| lex papalis | the papal law | set against the law of Christ as a third law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| incarceracio | imprisonment | the subject of the chapter's close; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| monarchia quadruplex | the fourfold monarchy | the four kingdoms of the statue as one series. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| dotator | endower | the agent of dotacio endowment. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| contestacio | attestation | the bishops' confession turned into witness to the world. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| subtilizacio | refinement | beside variacio, the added rites. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| religio communis | the common religion | Christ's religion against the private religions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| parcitas | sparingness | parce vescatur, parcitas limitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitales ecclesie | heads of the church | the great men of the church. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subieccio | subjection | Peter's subjection against Porphyry's subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| accidentari | be subject to accidents | the verb beside the accidentatus row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| confessus (noun) | penitent | the one who confesses to the friar. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| abstraccio ultimata (termini ultimate abstraccionis) | the last abstraction (terms of the last abstraction) | the most abstract terms used to defend Firmiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| socii (moderni socii) | fellows (the modern fellows) | Wyclif's colleagues in the schools; not "companions". Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| separabilitas | separability | of an accident from its subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| materiatum | what is made of matter | the effect of the material cause. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| descensivus | descending | tending downward, of a heavy body. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| plurificacio | plurification | one thing made many. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| obediencia ficta | feigned obedience | the obediences vowed in the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| mundo pauper | poor to the world | the pair of the mundo-dives row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| parcitas (usibilium, alimentorum) | scantiness | the measure of evangelical poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| reliccio (omnium) | leaving | the apostles' leaving of all things, kept apart from dimissio and renunciacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| equivocaciones paupertatum | equivocations of poverties | plural kept: the senses of the word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| mixtim (of rich and poor, *Civ. dom.* III) | mixedly | the third way of saying rich and poor. Elsewhere the mixtim (bare) row, "in a mixed way". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paupertas habitualis | habitual poverty | the five degrees. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| laboricium | labour | Paul's handiwork; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| canonisacio | canonization | the noun beside the canonizare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| instinctus | instinct | special promptings of those who hold primacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| pure clericus | purely a cleric | the defining adverb of the chapter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| conquirere | acquire | kept apart from conquestus (conquest); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| muliebre consorcium | the company of women | the clergy's celibacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| clericaliter | clerically | as clerics; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contractus | contract | the agreement joining two givings. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| precium | price | the price of buying and of redemption. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| proporciones testamentorum | the portions of testaments | the shares left by will. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pro modo | for the present | modo, now; not by measure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| magistratus | magistrates | Augustine's two laws. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| prerogativa dominii | prerogative of lordship | the pope's above other protectors. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| irreligiosus | irreligious (not of an order) | beside religiosi; the editor's foot would add et religiosis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| separabilia | separable things | goods that can be parted from their holder. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| duplices legiste | double legists | after vir duplex a double man. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| iurista | jurist | beside legista legist and decretista; one word each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| patrocinium | protection | Hugh's protection owed by the royal power in return for service. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| apostemare | fester (over) | the verb of the apostema row (abscess). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| omnivolens | all-willing | beside omnipotens, omnisciens. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| procerus (corpore) | tall of body | from Bede's young nobles. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| dileccio proprietaria | proprietary love | beside affeccio proprietaria. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| conventuales | conventuals | against exclaustrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| communitas (bonorum) | community | the twofold community of the church's goods. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| volitiva potencia | volitive power | the will as power. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| subiectari | have its subject (in) | the verb of subiectum. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| convertibilitas | convertibility | against priority quoad causam. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| comminatorie | by way of threat | the precept as a threat only. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| armonica proporcio | harmonic proportion | the body's harmony with the soul and the heavens. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iusticia creata / increata | created / uncreated justice | equivocal pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| concupiscibilis | the concupiscible [power] | faculty psychology. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| difficultacio | making-difficult | noun of the difficultare row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| pure homo | mere man | as pure clericus purely a cleric. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| gracia baptismalis | baptismal grace | set against the grace of predestination. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| esse effectuale | effectual being | pair of the esse intelligibile row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| purgatorium | purgatory | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| militantes | the militant (the church militant) | beside the ecclesia militans row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| superedificare | build upon | Douay's verb; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| posicio (at table) | position | the place taken at the wedding and a position held; the logic row's English fits both, untagged here. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| grossus (decretista) | gross | blunt, unsubtle; the ordinary glossator of the Decretum. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| logica baptiste / logica divina | the logic of the Baptist / the divine logic | Wyclif's name for tropical predication: John denies he is Elias in person, Christ grants he is Elias in figure. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| vices Cristi (simulare) | the place of Christ | the pope's claim; kept apart from vicarius Christi. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| regularius | more by rule | comparative of regulariter (as a rule). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| servicior | more serving | the comparative of service against the comparatives of rank. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| multiplicacior | more manifold | the more double. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| servitus (deo) | servitude | the secular lord's principal service owed to God. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| superintendens | superintendent | the bishop as overseer (episkopos). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 14, proposed by the translator). |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| conciliarius | counsellor | friars as counsellors of the lords; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| confessor | confessor | friars as confessors of lords and kings; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| religio simplex cristiana | the simple Christian religion | Christ's religion without the orders' additions; beside religio communis and religio primeva. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| interregna | interregnums | among the signs of Matt. 24; untagged. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| conventiculares | men of conventicles | beside the conventiculum row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| equivocantes | the equivocators | those who call the host bread only equivocally; beside equivoce and equivocacio. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| proceres | great men | kept apart from the magnates row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 22, proposed by the translator). |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| desponsari cum | be wedded to | of the sects and lying; also in the sentence MS alpha adds at 16.17. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| subterfugere (dicere) | shrink from (telling) | Paul's non subterfugi is Douay have not spared; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| participem se constituere | make oneself a partaker | the common saying on consent. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| patronus (of an order) | patron | the founder whom the order follows; third sense beside the benefice and the saint. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| frontose | brazenly | with sine verecundia without shame. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| individuacio | individuation | what makes a sect this one; beside individuum individual. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| delirare | rave | verb beside deliramenta ravings. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| concomitancia mulierum | company of women | not the eucharistic concomitancia concomitance. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| appetere | crave | kept apart from affectare desire. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| propinare | give to drink | the poisoned cup. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| lex Hieronymi | the law of Jerome | a saying of Jerome received into Gratian. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| illusor (Jude 18) | deceiver in the comment, mockers inside Douay | the row's deceiver fits the comment's decipiunt; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| increpare in confuso | rebuke in an indistinct way | under confuse / confusus. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| specificacio | specification | no row. Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| fides (dare fidem suam) | give one's faith | belief and pledge at once; C note. Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| spiritus dyabolus | spirit devil | against dyabolus incarnatus. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| simulari (for assimilari) | be made like | C note; not simulare, feign. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| cristianismus | Christendom | what the apostles built up; no row. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| adiutores (dei) | coadjutors, after 1 Cor. 3:9 (Douay); helpers elsewhere | no row. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| fides militans | the faith militant | after the church militant; C note. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| impossibilire | make impossible | rare verb. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| secta cristiana | the Christian sect | beside secta Cristi; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| wlgares | the commons | the third part of the church and foundation of the kingdom; plebs has the commons, wlgares no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| monachus | monk | the second sect; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| error patulus | open error | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| superaltare | portable altar | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| clerus sophisticus | sophistical clergy | with predicatores sophistici sophistical preachers (263.21). Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| exemplificare (deus) | give an example | beside exemplare exemplify. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| purgacio, expurgare | purging, purge | of a sect; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| patronissa | patroness | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| necessitatus (a Cristo) | put under a necessity | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| defendere, quin | gainsay | medieval sense forbid; C note. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| balbutire, balbutitus | stammer, stammered out | of the friars' phrase and of his own tract; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| fortitudo (the gift, the cardinal virtue) | fortitude | card ruling; fortis stays strong. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| philomancia | philomancy | love-magic (*De contrarietate duorum dominorum* ch. 2, *Pol. Works* II, 700); beside nigromancia necromancy. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| nigromancia | necromancy | as at 98.19; no row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| omnivolus | all-willing | variant form of the ruled omnivolens. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| decrescere (decrevit) | dwindle | of the church's unity; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| desponsare, desponsacio (Christ and the church; kindred) | espouse, espousal | the ruled desponsari cum be wedded to is of the sects and vices. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| subintrare | enter in | of statutes and of the sects; one word for the echo. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| lingwa triplex | a threefold tongue | the three languages of the queen's gospel. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| finalis gracia | final grace | the grace of final perseverance; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| emungere | wring out | extorting credence as faith; C note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| pertinax | pertinacious | adjective of the pertinaciter row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| eleccio (presumpta) | presumptuous choice | under the eleccio (ceca) row; C note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| dyabolus incarnatus | a devil incarnate | of a bad superior; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| minucie; partes grosse | small amounts; gross parts | the friars' takings against the possessioners' large shares. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 3, proposed by the translator). |
| servancia | keeping | kept apart from observancia (observance); no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| basilica | basilica | the building, kept apart from ecclesia church; as already done in Civ. dom. and Blasph.; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| appropriator | appropriator | agent noun of appropriare; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| integrare; integritas (ecclesie) | make whole; wholeness | the three-part church. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| subtiliare (partes, fideles) | refine | third shade of the CONTEXTUAL row: make fine by dividing; C note. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| principium individuans | the principle of individuation | under the individuacio row. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| mulier fortis | valiant woman | DR Prov. 31:10. Pilot |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| irreligiositas | irreligion | Ruled 2026-10-02. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| mundialis (noun) | worldly man | Beside *mundialitas*. Ruled 2026-10-02 (*Eccl.* 14). |
| clericatus | clerical state | Ruled 2026-10-02 (*Eccl.* 14). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). Ruled 2026-10-02 (*Eccl.* 16, 373–374). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. Ruled 2026-10-02 (*Eccl.* 17, 403.25). |
| habitus fidei | habit of faith | Ruled 2026-10-02 (*Eccl.* 17, 407–408). |
| pars quantitativa | quantitative part | Ruled 2026-10-02 (*Eccl.* 17, 406–407). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| unum per accidens | one by accident | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| acephala; incapitata | acephalous; unheaded | *Incapitata* pairs with *capitatus*. Ruled 2026-10-02 (*Eccl.* 18, 435.20–23). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| equivoce | equivocally | Ruled 2026-10-02 (*Eccl.* 19, 444; as in 05-a, 06-b, 06-f). |
| responsalis | the respondent | Ruled 2026-10-02 (*Eccl.* 19, 445.24). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. Ruled 2026-10-02 (*Eccl.* 19, 463.15). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pars integralis | integral part | Ruled 2026-10-02 (*Eccl.* 21, 514.15). |
| perfeccio secunda (mundi) | second perfection | Ruled 2026-10-02 (*Eccl.* 22). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| thesaurus ecclesie | treasury of the church | Ruled 2026-10-02 (*Eccl.* 23, 551.11). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. Ruled 2026-10-07 (*Pot. pape* 23.17). |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". Ruled 2026-10-07 (*Pot. pape* 29.26). |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which. Ruled 2026-10-07 (*Pot. pape* 41.21); qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| deliramenta | ravings | Ruled 2026-10-07 (*Pot. pape* 06-c). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dileccio | love | Kept apart from *caritas* "charity". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| influencia (celestis) | (celestial) influence | Astrological sense. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 172.1). |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 154–155). |
| eleccio equivoca | equivocal election | Ch. 8's two elections (God's and men's). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 177.4). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| equivocacio | equivocation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.1). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| patronus (a saint) | patron | A second sense beside the benefice row; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.17–19). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| provisio (papal) | provision | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* ch. 12). |
| decimacio | tithing | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.26). |
| decimantes | tithe-payers | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.24). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 403.25). |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.14). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| melioracio | betterment | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 293.13). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| doctor decretorum | doctor of decrees | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| signum materiale | material sign | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 49.13). |
| exemplari | be modelled | Beside *exemplaria / exemplata*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.15). |
| concordancie (legum) | concordances | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.29). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 01: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-01.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-01
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "653.1–655.19"
divisions: "cap. 1 (heading 'CAP. I.' at 653.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "389 words; 385 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n282–n284 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 653.1–653.4

> [p. 653] Secundum⁵ catholicos ecclesia est predestinatorum universitas. Et sic est triplex⁶ ecclesia,⁷ scilicet ecclesia triumphancium in celo, ecclesia militancium hic in mundo et ecclesia dormiencium in purgatorio.

[ENGLISH]

## ¶2 · 654.1–654.12

> [p. 654] Ecclesia autem militancium ex approbacione Cristi expressa vel tacita dicitur communiter tripartita, scilicet ecclesia clericorum, qui debent esse propinquissimi ecclesie triumphanti et iuvare⁸ residuum ecclesie militantis, ut sequatur⁹ Cristum propinquius, qui est caput tocius ecclesie, ut patet Eph. primo: ipsum, inquit Paulus, dedit caput super omnem ecclesiam, que est corpus ipsius.¹⁰ Secunda pars militantis ecclesie dicitur esse militum ita, quod, sicut prima pars istius ecclesie dicitur instruencium¹¹ oratorum, ita secunda pars ecclesie dicitur corporalium defensorum. Tercia vero pars ecclesie dicitur wlgarium vel laboratorum. Et in armonia ista trium parcium ad imitacionem trinitatis increate consistit sanitas corporis istius¹² ecclesie militantis.

[ENGLISH]

## ¶3 · 654.13–654.17

> [p. 654] Debet autem in ista ecclesia et qualibet sui parte esse pax et unitas,¹³ cum omnes partes et singule¹⁴ debent mutuo se iuvare, cum locorum distancia non impedit adiutorium spirituale.¹⁵ Et sic ista ecclesia militans debet ad instar triumphantis ecclesie et finaliter¹⁶ ad similitudinem trinitatis appetere unitatem.

[ENGLISH]

## ¶4 · 654.18–655.3

> [p. 654] Et istam doctrinam eliciunt quidam ad sensum misticum ex verbo domini dicto Moysi Exodi vicesimo quinto: omnia fac, sicut tibi in monte monstratum est, ac si mistice deus doceret ecclesiam¹⁷ militantem, quod imitetur secundum noticiam suam et¹⁸ graciam¹⁹ in disposicionibus ecclesiam²⁰ triumphantem, quia certum est, quod ipsa errare non poterit, ut²¹ exemplatur²² inferius, de quanto [p. 655] exemplar istud debite imitatur. Istam autem unitatem videtur docere apostolus Eph. quarto, cum sic dicit:²³ unus dominus, una fides, unum baptisma, unus deus et pater omnium.

[ENGLISH]

## ¶5 · 655.4–655.14

> [p. 655] Ista autem quadruplex unitas²⁴ doceret militantem ecclesiam servare ex dei gracia unitatem. Recoleremus itaque,²⁵ quomodo dominus²⁶ Iesus Cristus, qui est rex regum et caput tocius ecclesie, appetit unitatem. Secundo recoleremus, quomodo fidei uniformitas facit in²⁷ membris militantis ecclesie unitatem. Unde gentiles principes, licet in errore fidei perseverent, nituntur reducere suas provincias ad fidei unitatem, ut patet de Antiocho illustri²⁸ primo Macc.²⁹ primo, ymo de Alexandro magno, qui primus³⁰ regnavit in Grecia, dicitur, quod fecit totam legem dei interpretari sibi a lingwa³¹ hebrea in grecam; et per hoc ex dei gracia monarchiam generalius conquisivit.³²

[ENGLISH]

## ¶6 · 655.15–655.19

> [p. 655] Tercium signum, ad unitatem excitans, est unitas baptismalis.³³ Debemus enim ex fide supponere, quod spiritualis baptizacio est influencia viantis³⁴ ex gracia summi dei. Et istud recolens et unitatem increatam in deo quarto considerans et quomodo triumphans ecclesia in ipso finaliter unietur, appeteret naturaliter unitatem.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 653: *militancium* (print = bt (coordinator, plate 2026-12-29)) [SUB]
  - 654: *locorum* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 653:
CAP. I.
a [purgatorio, l. 4]: Cp. the same division and definition, Arnold, S. E. W. III, 339: Christis Chirche in his Spouse that hath three partis; the first part is in blis etc. and Three Tract. by J. de Wycliffe ed. Dr. Todd (Dublin 1851) cap. 1 p. III: The first part in clepid overcoming. The myddil is clepid slepyng. The thridde is clepid fightyng. Vgl. Trial. IV, 22, 325; also Daniel, Thesaurus hymn. V, 106
---
CAP. I.
1 suo ABD in the Expl., E in the Inc. | ous (i. e. suo) C in the Expl. | eius B in the Inc.
2 adversario AD in the Expl., BE in the Inc. and Expl. | adsairouer (i. e. adversario) C in the Expl.
3 anticristo AB in the Expl. | E in the Inc. and Expl. | om. C,D in the Expl. and B in the Inc.
4 Expl. . . . Iohannis Wyklef A | Explicit Cruciata ewangelici doctoris Incipit eiusdem de Cristo et eius adversario cap. primum B | without this Expl. C, because the scribe of the preceding Tract De ordine cristian. did not fill up the last column 124ᵃ there are wanting about 17 lines | Explicit liber Ambrosii de moribus ecclesie etc. D, nearly at the end of fol. 230ᶜ | Explicit De nova prevaricancia mandatorum Incipit tractatus de Cristo et suo adversario anticristo E
5 B fol. 70ᵃ lin. 43 | C fol. 124ᵇ lin. 1 | D fol. 230ᵈ lin. 1 | E fol. 125ᵃ lin. 37
6 triplex AD | duplex BC
7 in A is add. in mar.: Ecclesia A¹

p. 654:
b [primo, l. 5]: v. 22—23
c [quinto, l. 19]: v. 40: Inspice et fac secundum exemplar quod tibi in monte monstratum est; the quotation is not accurate, κατὰ σύνεσιν. Cp. Acts 7, 44; Hebr. 8, 5
d [inferius, l. 23]: cp. cap. X
---
8 iuvare CD | iuvans A | uuuare B
9 sequatur ABC | sequitur D
10 ipsius AB | Cristi ipsius CD
11 instruentium B | instrumentum ACD
12 cons. san. corp. consistit sanitas (these two last words cr. out) istius A | cons. san. corpori sconsistit sanitas istius BCD | cons. san. corp. istius E, but there is add. in mar. with ref. to corp.: Consistit sanitas istius E¹
13 in A is add. in mar.: Unitas ecclesie bene notatur A²
14 et singule ACD | singule B
15 spirituale CD | spiritale AB
16 finaliter BCD | specialiter A
17 deus doceret ecclesiam AB | deus d. ecclesiam (sic) CD, therefore diceret according to the palaeographical rules, cp. below cap. II note 18
18 et ACD | om. B
19 graciam ABD | gracia C
20 ecclesiam CD | ecclesiarum AB
21 ut A | nec BCD
22 exemplatur AB | exemplatum CD

p. 655:
e [quarto, l. 2]: v. 5—6
f [primo, l. 11]: v. 43—45: Et scripsit rex Antiochus omni regno suo, ut esset omnis populus unus; et relinqueret unusquisque legem suam. Et consenserunt omnes gentes secundum verbum regis Antiochi; et multi ex Israel consenserunt servituti eius et sacrificaverunt idolis et coinquinaverunt sabbatum
g [recolens, l. 17]: this substantivation of the participle frequently occurs in W.'s writings, cp. for instance cap. VII: sic dicens concurrentibus cap. III, negans cap. X; Shirley, Fasc. Ziz. 100: contra tenentem opinionem
---
23 dicit AB | dicat CD
24 unitas ABC | veritas D
25 itaque CDE,A¹ in mar. | igitur A | regulam B
26 dominus ABC | deus D
27 in ABD | om. C
82 in E is add. above the col.: Fidei unitas procurabatur eciam a gentilibus principibus E²
29 Mach ABCD | Mᵗ E | Macha E¹ in mar.
30 primus ABCD | om. E
31 dei int. si. a ling. A | dei si. int. a ling. CD | dei sibi a lingwa B, but in mar. with mark of ref. to dei is add. interpretari B¹
32 in E is add. in mar.: Alexander unde monarcha E²
33 baptismalis ABD | baptizabilis C
34 viantis ABC | unitatis D
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 02: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-02.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-02
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "656.1–658.3"
divisions: "cap. 2 (heading 'CAP. II. 1' at 656.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "416 words; 414 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n285–n287 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 2: [TITLE]

## ¶1 · 656.1–656.4

> [p. 656] Ex istis quidam fideles eliciunt, quod debet in militante ecclesia esse unica secta domini Iesu Cristi,² et per consequens quatuor secte, post sectam Cristi per dyabolum introducte, debent cessare gracia unitatis ecclesie militantis.

[ENGLISH]

## ¶2 · 656.5–656.6

> [p. 656] Sunt autem iste secte quatuor,³ ut sepe dictum est, clerus cesareus, monachi,⁴ canonici atque fratres.

[ENGLISH]

## ¶3 · 656.7–656.17

> [p. 656] Clerus cesareus est multitudo sacerdotum,⁵ qui temporali dominio sunt dotati, cuius patronus instabilis dicitur esse papa et regula lex papalis. Secunda secta dicitur esse monachi bipertiti, cuius patronus dicitur esse Benedictus, et regula, quam ex eius sentencia beatus Gregorius compilavit. Tercia secta dicuntur⁶ canonici, cuius patronus fingitur Augustinus. Et dicitur, quod sacerdotibus sibi sociis dedit regulam⁷ facilem cum lege dei⁸ concordantem. Quarta secta et ultima dicuntur⁶ fratres, qui in ritibus et aliis observanciis⁹ multipliciter sunt divisi,¹⁰ sicut et triplex secta possessionatorum in¹¹ albos (et) nigros viros et feminas, quas sanctimoniales dicimus, dividuntur.¹²

[ENGLISH]

## ¶4 · 656.18–657.3

> [p. 656] Et talis divisio instinctu¹³ dyaboli indubitanter in militantem ecclesiam subintravit, et sicut confundit unitatem secte domini Iesu Cristi, sic confundit religiositatem ordinis cristiani.¹⁴ Ideo, ut sepe [p. 657] dicitur, circa¹⁵ unitatem secte domini tota militans ecclesia laborat,¹⁶ cum Alexander Macedo, princeps ethnicus, circa hoc laudabiliter laboravit.

[ENGLISH]

## ¶5 · 657.4–657.11

> [p. 657] Unde secte iste, verecundantes suam divisionem a secta domini, dicunt, quod non sunt alie a secta domini Iesu Cristi, quia tunc indubie non forent nisi equivoce cristiani.¹⁷ Sed suppono illis sine¹⁸ contencione,¹⁹ ut dictum est alibi, quod unitas secte requirit unitatem regule et patroni, et cum iste secte quatuor tam in patrono quam regula²⁰ variantur a secta Cristi, evidens est, quod iste secte sunt dispares, sicut sunt ordines ex confessione propria variati.

[ENGLISH]

## ¶6 · 657.12–657.19

> [p. 657] Nec valet dicere,²¹ quod secta Cristi est genus, et habet sub se species multiplices, quia ad unitatem individuam date secte sufficit unitas²² individua regule et patroni. Sed Cristus et lex ewangelica sunt individua, ergo tota secta Cristi, sicut et sua ecclesia, est ad unitatem individuam reducenda. Quando autem secta Cristi fuit primo²³ simplex individua, tunc crescebat;²⁴ sed expost, cum false ficta fuerat esse genus, et partes specifice fuerunt²⁵ sine auctoritate Cristi vel eius licencia introducte, tunc decrevit.

[ENGLISH]

## ¶7 · 657.20–658.3

> [p. 657] Ymo constat logicis, quod individuum non potest crescere ad genus vel speciem; ideo non potest vere dici, quod iste secte quatuor²⁶ sunt species contente sub genere secte Cristi. Ymo cum diversitas numeralis²⁷ recedit ab unitate et secta Cristi,²⁸ ut patet ex suis²⁹ principiis, sit optima secta³⁰ possibilis, manifestum videtur, quod sit irreligiosa stulticia, sic recedere ab individua secta Cristi. [p. 658] Nec possunt iste secte subterfugere, quin ab individua secta domini recesserunt. Sed quis processus terruit illos,³¹ quod sic ab ista³² unitate secte domini declinarunt?

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 656:
CAP. II.
a [sepe, l. 5]: Cp. for instance De quattuor Sectis novellis above p. 212
---
CAP. II.
1 In C a new column begins, above it: Quid est clerus cesareus, quid monachi, canonici fratres C³
2 in A is add. in mar: Secta unica esse debet A¹
3 in A is add. in mar.: Quatuor secte A¹ | in C in mar.: Quattuor secte C
4 cesareus monachi etc. ABCD | cesareus est multitudo sacerdotum etc.; the scribe got into the wrong line, led astray by clerus cesareus | likewise E, but here the missing words are supplied in a note below the col.
5 in B is add. in mar.: Clerus cesareus quid sit B¹ | in D is add. in mar.: Prima clerus cesareus D⁴
6 dicuntur ABD | dicitur C
7 in A below the col. 240ᵃ: Quatuor secte A¹
8 dei A | domini BCD
9 observanciis ACD,B¹ in mar. | observacionibus B
10 mu. s. di. AB | s. mu. di. CD
11 in ABCD | et E
12 dividunt BCD, also A, but ur is add. by A¹ with red ink | dividuntur E
13 instinctu BCD | in fructu A,E fructu ud., above it stinctu E¹
14 in E is add. above the col.: Divisio sectarum confundit unitatem et religionem E²

p. 657:
b [patroni, l. 8]: for instance, above De Fundat. Sect. p. 21
---
15 circa BCD | citra A
16 laborat ACD | laboret B
17 in E is add. below the col.: Secte unde convincerentur a Cristo divise E²
18 sine ABC | sentencie D
19 in C is add. in mar.: Supposicio C¹
20 regula ABD | in regula C
21 dicere ABD | d. (sic) C, cp. above cap. I note 17
22 unitas ABC | et unitas D
23 primo ACD | om. B
24 in E is add. above the col.: Lex secte Cristi simplex et individua profecit E²
25 fuerunt ABC | fuerant D
26 ist. se. quat. ACD | ist. se. B, but in mar. quatuor B¹
27 numeralis ABD | naturalis C
28 Cristi CD,A¹ corr. into the text | om. AB
29 suis ABC | eius DE
30 secta ACD,B¹ in mar. | om. B

p. 658:
CAP. III.
a [primo, l. 5]: v. 22—23: Et ipsum dedit caput supra omnem ecclesiam, quae est corpus ipsius et plenitudo eius, qui omnia in omnibus adimpletur
b [Salomo, l. 11]: cp. Cant. 4, 8 ff.
c [hic, l. 11]: cp. Eph. 1, 24
d [hic, l. 22]: cp. above l. 5 ff.
---
31 illos ACD | illis B
32 ista AB | om. CD
CAP. III.
1 sophiste ACD | sophistice B
2 visibilis ABC | universalis D
3 in A is add. in mar.: Ecclesia est unum corpus A¹
4 Salomo AD | Salomon BCE
5 fideli BCD,E¹ with mark of ref. below the col. | om. AE
6 in AB,E, but in mar. totaliter is add. by E¹ | totaliter in CD
7 composicio ACD | posicio B, but B¹ com in mar.
8 sit ACD,B¹ in the text | om. B
9 substancie AB | om. CD
10 sint AB | sunt CD
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 03: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-03.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-03
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "658.4–660.6"
divisions: "cap. 3 (heading 'CAP. III.' at 658.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "452 words; 452 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n287–n289 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 3: [TITLE]

## ¶1 · 658.4–658.8

> [p. 658] Sed contra istam sentenciam instant sophiste¹ dyaboli, — contra hoc, quod dicit apostolus Eph. primo, quod visibilis² ecclesia est unum corpus³ et dominus eius caput, — primo sic: omne corpus est unum continuum, quia aliter foret substancia huius mundi corpus, licet fuerit in indivisibilia separata.

[ENGLISH]

## ¶2 · 658.9–658.20

> [p. 658] Sed hic dicitur concedendo primum principium tamquam fidem. Cum enim ecclesia sit sponsa Cristi et mulier fortis, ut dicit Salomo,⁴ necessario erit corpus, ut hic dicit apostolus, nec dubium fideli,⁵ quin Cristus non sit cum duris et frigidis lapidibus, cum lignis et aliis concurrentibus ad composicionem basilice desponsatus. Ideo oportet, quod ecclesia, sponsa Cristi, ex angelis et hominibus componatur. Et sic concedunt, quod ecclesia est unum continuum, quia secundum partes corporeas, et totus mundus est unum corpus maximum et foret, licet per impossibile in⁶ indivisibilia dividatur. Continuacio enim et parcium composicio,⁷ cum sit⁸ accidens, non est principium nature corporee, cum totum genus accidentis a toto genere substancie⁹ sit causatum. —

[ENGLISH]

## ¶3 · 658.21–659.2

> [p. 658] Secundo sic arguitur: cum angeli sint¹⁰ partes ecclesie, et ipsa est unum corpus continuum, ut hic dicitur, sequitur, quod continuum [p. 659] componitur ex non quantis,¹¹ cuius¹² oppositum demonstrat Aristoteles multis locis.

[ENGLISH]

## ¶4 · 659.3–659.15

> [p. 659] Hic concedenda est conclusio, ut patet ex multis evidenciis. Nam omnes partes istius corporis vel sunt pure divisibiles, vel pure indivisibiles¹³ sive mixtim. Primo modo enim¹⁴ dicitur, cum tunc omnes ille¹⁵ partes assignate in principio¹⁶ non sunt omnes, cum¹⁷ habent medietates, quartas, et sic de aliis partibus proporcionabilibus, et per consequens ille assignate in principio¹⁶ non sunt omnes.¹⁸ Nec potest dici, quod ille omnes sunt indivisibiles, quia tunc nulla pars continui foret composita. Ideo relinquitur tercium membrum, quod nec omnes partes corporis sunt divisibiles nec omnes¹⁹ indivisibiles, sed commixte. Et sic est de partibus corporis ecclesie, quod alique sunt divisibiles, ut corpora beatorum, alique²⁰ indivisibiles, ut spiritus beatorum, et alique mixtim, ut partes corporis ecclesie, que ex istis partibus componuntur. —

[ENGLISH]

## ¶5 · 659.16–659.19

> [p. 659] Sed tercio arguitur per hoc principium mathematicum, quod omne totum est maius sue parte quantitativa.²¹ Sed totum corpus ecclesie non est maius, quam est corpus hominum beatorum, ergo corpus visibilis ecclesie non est ex hominibus et angelis aggregatum.

[ENGLISH]

## ¶6 · 659.20–659.26

> [p. 659] Hic dicitur, quod illud principium mathematicum, quod intelligitur²² de quantitate, que est principium talis sciencie, ut quantitas discreta, que est principum arithmetice, vel quantitas continua, que est principium geometrie, — illud idem,²³ inquam, principium intelligitur de partibus quantitatis²⁴ huiusmodi subiectorum. Et istud est verum, licet unum totum a sua parte maxima per indivisibile sit excedens, ut patet tam de quantitate continua quam discreta.

[ENGLISH]

## ¶7 · 660.1–660.6

> [p. 660] Et sic dupliciter potest intelligi, unum corpus esse maius reliquo, scilicet continue vel discrete; continue, sicut corpus excedit sui partem quamlibet numeralem,²⁵ discrete autem unum corpus excedit reliquum per partes indivisibiles, que non sunt partes numerales vel proporcionales geometrice suo toti. — Et in ista equivocacione laborant inutiliter sciencie, que miscentur.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 658:
CAP. III.
a [primo, l. 5]: v. 22—23: Et ipsum dedit caput supra omnem ecclesiam, quae est corpus ipsius et plenitudo eius, qui omnia in omnibus adimpletur
b [Salomo, l. 11]: cp. Cant. 4, 8 ff.
c [hic, l. 11]: cp. Eph. 1, 24
d [hic, l. 22]: cp. above l. 5 ff.
---
31 illos ACD | illis B
32 ista AB | om. CD
CAP. III.
1 sophiste ACD | sophistice B
2 visibilis ABC | universalis D
3 in A is add. in mar.: Ecclesia est unum corpus A¹
4 Salomo AD | Salomon BCE
5 fideli BCD,E¹ with mark of ref. below the col. | om. AE
6 in AB,E, but in mar. totaliter is add. by E¹ | totaliter in CD
7 composicio ACD | posicio B, but B¹ com in mar.
8 sit ACD,B¹ in the text | om. B
9 substancie AB | om. CD
10 sint AB | sunt CD

p. 659:
11 in A is add. in mar.: Continuum componitur ex non quantis A¹
12 cuius ABC | cum D
13 in A is add. in mar..: Ecclesie partes alique sunt divisibiles, alique indivisibiles A¹
14 enim A | non BCD
15 ille ABC | om. D
16 principio ABC | puro (?) D (the abbreviation is not clear)
17 omnes, cum etc. BCD | omnes, nec potest dici etc. AE | the scribe got into the wrong line, led astray by non sunt omnes
18 omnes D, certainly also the original of A, cp. note 17 | omnia BC
19 omnes ACD,B¹ in mar. | om. B
20 alique ACD | et alique mixtim ut partes corporis ecclesie (ud.) alique B
21 in A is add. in mar.: Omne totum est maius sua parte, quomodo intelligitur A¹
22 quod intelligitur B | quod (cr. out & ud.) intell. AC | intell. E, but in mar. quod E¹
23 idem AB | om. CD
24 quantitatis ABC | quantitativis D

p. 660:
25 numeralem ABD | materialem C
CAP. IV.
1 ierarchie AC | gerarchie BD
2 posicionem ABC | potenciam D
3 constituunt ABC | consistunt D
4 quan. et p. qual. AB | qual. et p. quan. CD | in A is add. in mar.: Pars corporis est duplex, quantitativa et qualitativa A¹
5 quomodo B,C¹, in C the scribe left a blank space, in it quomodo was inserted by C¹, but the blank was not filled by it, so that there is after corporis a lacuna | quam AD
6 stat ACD | constat B
7 loquuntur ABCD | loquentur (?) E
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 04: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-04.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-04
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "660.7–662.24"
divisions: "cap. 4 (heading 'CAP. IV.' at 660.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "572 words; 572 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n289–n291 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 4: [TITLE]

## ¶1 · 660.7–660.12

> [p. 660] Sed adhuc instatur contra istam sentenciam, que asseritur esse fides: quelibet pars quantitativa corporis est corpus, sed tres ierarchie¹ celestes sunt partes quantitative corporis ecclesie, ergo quelibet illarum est corpus, et per consequens spiritus, non habentes posicionem² vel continuacionem, constituunt³ unum corpus. Sed quid impossibilius?

[ENGLISH]

## ¶2 · 660.13–660.17

> [p. 660] Hic dicunt catholici, quod duplex est pars corporis eciam secundum philosophos, scilicet pars quantitativa et pars qualitativa;⁴ et cum omnis homo sit corpus, et anima sit pars eius, non vertunt in dubium, quin non quelibet pars corporis et non quelibet pars qualitativa hominis est corpus.

[ENGLISH]

## ¶3 · 660.18–661.2

> [p. 660] Sed ulterius considerant theologi subtilius in ista materia, cum considerant de parte indivisibili corporis, quomodo⁵ stat⁶ resolucio quoad molem. Et sic loquendo de parte quantitativa corporis ecclesie locuntur⁷ de ipsa communius, quam locuntur philosophi, scilicet de parte qualibet numerali, et sic negant, quamlibet partem quantitativam corporis esse corpus, cum spiritus indivisibilis quoad molem sit pars quantitativa corporis ecclesie, licet non habeat [p. 661] extensionem;⁸ ut patet de ierarchia celesti et spiritibus, qui sunt partes hominum.

[ENGLISH]

## ¶4 · 661.3–661.11

> [p. 661] Sed difficultas est, utrum aliqua ierarchia celestis vel aggregatum ex spiritibus hominum sit corpus. Et dicunt quidam, quod sic, quia corpus misticum, et sic aliquod est corpus, quod non est divisibile quoad molem. Et sic videntur legiste loqui, vocantes legum suarum indivisibilem multitudinem corpus iuris, et sic aliquod est corpus, ex tribus partibus indivisibilibus, posicionem⁹ non habentibus, integratum. Et ipsi dicunt, quod quelibet multitudo trium spirituum beatorum vel plurium est corpus ecclesie, sed corpus misticum. Nec¹⁰ dissencio ab ista sentencia.

[ENGLISH]

## ¶5 · 661.12–661.16

> [p. 661] Si enim in fide scripture patule sit fundata,¹¹ secundo obicitur per hoc, quod si Cristus sit caput ecclesie, tunc est pars ecclesie,¹² quia aliter ecclesia foret corpus acephalum. Consequens videtur¹³ falsum, quia Cristus est deitas,¹⁴ et deitas¹⁵ non potest esse pars creature, quia sic creatura foret perfeccior creatore.

[ENGLISH]

## ¶6 · 661.17–661.22

> [p. 661] Hic dicunt catholici, quod Cristus est indubitanter caput ecclesie, ut patet ad Eph. primo, et sic potest dici esse dignissima¹⁶ et suprema pars ecclesie, sed secundum humanitatem. Unde, sicut Augustinus in libro Retractacionum suarum vellet vocare Cristum hominem dominicum, si auctoritatem habuerit ex scriptura, ita nos vellemus in ista materia¹⁷ loqui, sed de scripture locucionibus contentamur.

[ENGLISH]

## ¶7 · 661.24–662.6

> [p. 661] Et ita videtur, quod ante incarnacionem ecclesia non fuit acephala, cum habuit¹⁸ deitatem extrinsecus, non intrinsecus capitantem. Habuit tamen ex incarnacione Cristi perfeccionem inestimabilem, [p. 662] cum fuit¹⁹ intrinsecus capitata. Et de isto capite videtur loqui apostolus ad Hebreos primo secundum eius humanitatem, quando dicit, quod Cristus tanto melior angelis effectus, quanto²⁰ differencius pre illis nomen hereditavit. Hoc autem nomen videtur esse homo, deitati²¹ ypostatice copulatus, et in racione istius nominis gaudebant angeli²² tempore veteris testamenti.

[ENGLISH]

## ¶8 · 662.7–662.10

> [p. 662] Sed tercio dubitatur de racione, secundum quam homines et angeli sunt corpus ecclesie. Videtur enim, ecclesiam esse corpus valde heteromogenum,²³ et sic videtur esse congruum militanti ecclesie, habere sectas disparium naturarum.

[ENGLISH]

## ¶9 · 662.11–662.19

> [p. 662] Hic dicunt catholici, quod racio corporis ecclesie non est continuitas²⁴ mathematica, sed verius est²⁵ predestinacio, secundum quam [in] deo²⁶ ecclesia est unita. Et ita quoad istud ecclesia est²⁷ secundum quamlibet sui partem consimilis racionis,²⁸ cum tam²⁹ Cristus quam³⁰ angelus sit predestinatus, ut patet Rom. primo. Ideo cum secta sit spiritualis, sicut predestinacio vel unio in deo, consonum est racioni, quod sit unica secta Cristi. Et sic conceditur, quod secundum racionem disparem Cristus est caput et sponsus ecclesie.³¹

[ENGLISH]

## ¶10 · 662.20–662.24

> [p. 662] Alias autem difficultates, ut quod ecclesia ante incarnacionem fuit acephala, licet tunc cum deitate fuit³² desponsata, non audeo tangere, sed relinquo posteris pertractandas, sicut relinquo sophistis, quomodo idem corpus potest esse quantumcunque modicum et simul in zenith capitis, in nadir et³³ in polis.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 660:
25 numeralem ABD | materialem C
CAP. IV.
1 ierarchie AC | gerarchie BD
2 posicionem ABC | potenciam D
3 constituunt ABC | consistunt D
4 quan. et p. qual. AB | qual. et p. quan. CD | in A is add. in mar.: Pars corporis est duplex, quantitativa et qualitativa A¹
5 quomodo B,C¹, in C the scribe left a blank space, in it quomodo was inserted by C¹, but the blank was not filled by it, so that there is after corporis a lacuna | quam AD
6 stat ACD | constat B
7 loquuntur ABCD | loquentur (?) E

p. 661:
CAP. IV.
a [legiste, l. 6]: The Legists are, according to the custom of the Middle Ages, the doctors of the roman, the Decretists of the canonical law
b [primo, l. 18]: v. 22
---
8 extensionem ACD,BE, but add. by B¹ in mar., and E¹ has add. in the text co (therefore coext.)
9 posicionem BD | positum AC
10 nec BCD,A¹ in mar., corr. into the text by E¹ | ut E (ud.), A
11 sit fundata AB | sunt hec fundata CD
12 in A is add. in mar.: Cristus si est pars ecclesie A¹
13 videtur A | videtur esse B | est CD
14 deitas ABCD | deistas E
15 deitas ABCD | de ita E
16 potest dici esse dignissima ACD | potest esse dirigi (dir. cr. out) dignissima B
17 in ista materia BCD | istam materiam A
18 habuit ABCD,E¹ in mar. | om. E

p. 662:
c [primo, l. 2]: v. 4
d [[in], l. 13]: cp. unio in deo line 16
e [primo, l. 15]: v. 4
f [polis, l. 24]: The nadir is that point of the globe, which is just opposite the Zenith, therefore not visible
---
19 fuit ABCD,E¹ in mar. | sint E
20 quanto B,A (corr. by the texthand | est quanto CD
21 editati AB | deitate CD
22 angeli AB | angeli et patres C | apostoli et patres D
23 ethromogenum A | ethromogenium (the first m ud.) B | ethromogenium C | etromogenium D | et romogenum E
24 in A is add. in mar.: Ecclesie continuitas A¹
25 est AB | om. CD
26 deo BCDE | dei A
27 est AB | om. CD
28 partem consimilis racionis B | partem est cons. racion. CD | part. cons. sanctis AE, but below the text is add. racionis by E¹
29 tam ABC | tamen D
30 quam ABC | quomodo D
31 in A is add. in mar.: Caput et sponsus ecclesie est Cristus secundum racionem disparem A¹
32 fuit ABC | fuerit D
33 the passage is corrupt in consequence of the uncommon nadir: in nadaer et A,
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 05: write to `/Users/wilsonpruitt/wyclif/chunks/christo-et-adversario/wyc-christo-et-adversario-05.md`

### Scaffold

````markdown
---
chunk_id: wyc-christo-et-adversario-05
work_la: De Christo et suo adversario Antichristo
work_en: On Christ and His Adversary Antichrist
volume_slug: christo-et-adversario
editor: Rudolf Buddensieg
year: 1883
pages: "663.1–665.21"
divisions: "cap. 5 (heading 'CAP. V.' at 663.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "560 words; 557 confirmed by Fordham or the vote; 3 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n292–n294 (printed p. = leaf + 371)"
status: draft
---

# *De Christo et suo adversario Antichristo*, chapter 5: [TITLE]

## ¶1 · 663.1–663.2

> [p. 663] Relicta ista abstracta materia restat tangendum grossius de sensibili ecclesia militante.

[ENGLISH]

## ¶2 · 663.3–663.4

> [p. 663] Et incipiendo a radice supponendum est ut fides, quod Cristus sit caput illius ecclesie, ut sepe dicit apostolus.

[ENGLISH]

## ¶3 · 663.5–663.20

> [p. 663] Sed de primatu apostolorum est apud modernos¹ dissensio. Primo videndum est, utrum fundari posset in fide scripture, quod Petrus fuit caput ecclesie.² Et videtur quod non, quia de racione capitis est,³ conferre omnibus membris sui corporis motum et sensum. Sed Petrus nec contulit nec conferre potuit omnibus membris corporis sue ecclesie motum et sensum ad propositum, ergo Petrus non fuit caput sue ecclesie. Sensus enim non est pertinens isti proposito nisi sapiencia legis domini ad viandum. Et illum sensum⁴ servavit deus ut sibi proprium, licet occasione doctorum fidelium eciam cuilibet⁵ creature possit deus doctrinam suam imprimere. Et quantum ad motum, patet, quod non est pertinens nisi excitacio potencie volitive⁶ ad serviendum deo voluntarie, quod est proprium deo, qui mentem humanam illabitur.⁷ In cuius signum apostolus, qui fuit vas eleccionis thesauri divine sapiencie constitutus, sepe vocat Cristum caput ecclesie, et numquam in fide scripture vocatur caput ecclesie aliquis cristianus.

[ENGLISH]

## ¶4 · 663.21–664.6

> [p. 663] Et quantum ad tria nomina Petri, patet secundum interpretacionem [p. 664] Hieronymi, quod⁸ non sonant, quod Petrus sit caput ecclesie alicuius. Petrus enim dicitur agnoscens sive discalcians, Simon autem dicitur obediens, ponens⁹ tristiciam vel auditor meroris; Cephas¹⁰ vero est nomen tercium a Cristo sibi impositum, ut patet Ioh. primo, et ipsum interpretatur potens vel firmitas;¹¹ et¹² est nomen syrum, non hebreum.

[ENGLISH]

## ¶5 · 664.7–664.12

> [p. 664] Sed rogo: quid sonat interpretacio alicuius istorum¹³ nominum, ut Petrus sit caput ecclesie? Si igitur Augustinus timuit,¹⁴ vocare Cristum hominem dominicum ex hoc, quod eius sensus non est patulus ex scriptura,¹⁵ quanto magis timendum est, aliquem cristianum vocare caput ecclesie, ne forte blasphemetur in Cristum, cui hoc nomen ex trinitatis concilio tamquam sibi proprium est servatum.

[ENGLISH]

## ¶6 · 664.13–665.3

> [p. 664] Videtur autem, modernos philocaptos¹⁶ esse frontosos ex heretica cecitate,¹⁷ quia ponunt Petrum¹⁸ et papas generaliter, quorum quosdam est verisimile esse dyabolos,¹⁹ esse caput tocius ecclesie militantis, ymo precipiendo angelis, esse caput ecclesie triumphantis. Et tamen fratres asserunt publice, quod ille est hereticus, qui ponit quemcunque²⁰ dampnatum esse dyabolum, sicut Cristus vocavit Scarioth. Et in tali errore lapsi sunt plurimi, ut quidam dicunt expresse, quod hoc est impossibile, quod Cristus descendit ad inferos, cum nichil de Cristo nisi spiritus suus descendit ad inferos, et impossibile est, illum spiritum esse Cristum; et ultra innuunt,²¹ quod iste articulus fidei sit²² valde hereticus, quia implicat, quod [p. 665] ille spiritus est dominus Iesus Cristus, et sic, ut balbuciunt, Cristus non foret tunc verus homo vel integer, sed foret identificacio rerum, ex qua sequitur oppositum cuiuslibet articuli fidei cristiane.

[ENGLISH]

## ¶7 · 665.4–665.7

> [p. 665] Suppositis autem oppositis horum deliramentorum, videtur esse sanum catholice, nec concedere de Petro nec aliquo²³ cristiano, quod sit caput alicuius ecclesie, sed hoc tamquam proprium domino reservare.

[ENGLISH]

## ¶8 · 665.8–665.18

> [p. 665] Quis autem apostolorum fuit princeps²⁴ vel capitaneus plus dilectus, est dissensio apud multos, sed Petrum videtur habere prerogativam²⁵ humilitatis, paupertatis et voluntarie administracionis, sicut videtur ipsum conversando cum Cristo habuisse primatum²⁶ quendam interrogando, respondendo et operando, ac si hoc innueret, Petrum habiturum quandam²⁷ principalitatem secundum legem domini in regimine ecclesie militantis. Sed hoc nullo modo innuit, quod Petrus fuit²⁸ caput ecclesie, sed quod fuit humilior, pauperior et servitivior, cum Cristus diffinit, quod inter apostolos penes hoc maioritas attendatur, ut patet Matth. vicesimo, Marc. decimo et Luc. vicesimo altero.

[ENGLISH]

## ¶9 · 665.19–665.21

> [p. 665] Ideo videtur multis ex fide scripture, quod²⁹ dyabolus numquam emungeret³⁰ hunc errorem, nisi ut placeatur hominibus et attendatur superbia in prelatis.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 663:
to our eye. Nadir and Zenith are ‘the poles of the fundamental plain of the horizon’; they are, therefore, as is shown by astronomers, every where a quadrant (viz. 90 degrees) distant from the latter.
CAP. V.
a [sepe, l. 4]: Cp. Eph. 1, 22 ff.; also above cap. I p. 656
---
but nadir A⁴ in mar. | in nadaor (? nadaer) et B | invadit et C | invadit delicta ista abstracta materia restat (cr. out & ud.) in nadir et D, the scribe got into the wrong line, which begins cap. V, but cp. delicta
CAP. V.
1 est ap. mod. AB | ap. mod. est. CD
2 in D is add. below the col.: Petrus utrum fuit caput ecclesie D²
3 in A is add. in mar.: Capitis condicio A¹
4 illum sensum BCD | illud secundum A (?)
5 cuilibet CD | cuiuslibet AB
6 volitive ABC | valentem D
7 illabitur ACD,B¹ away from the line, in mar. | om. B

p. 664:
b [primo, l. 5]: v. 42
c [dyabolum, l. 18]: as to this assertion, cp. De Diab. et membr. eius cap. I, above p. 361
---
8 secundum int. Hier. quod EA¹ | quod sec. int. Jer. quod BCD | quod (cr. out by A¹) sec. int. Hi. quod A
9 ponens BCD | pavens A
10 in D is add. below the col.: Cephas D²
11 firmitas AC | finitas BD
12 et ABC | eciam D
13 alicuius istorum BCD | aliquorum A
14 timuit ABC | innuit D
15 in A is add. in mar.: Preter scripturam aliquid asserere est periculosum A¹
16 philocaptos AD | philocaptas B | filo (ud.) philocaptos C
17 cecitate BCDE | pravitate (ud.) cecitate A
18 petrum ABD | pe. (sic) C
19 in A is add. in mar.: Johannes papa XXIII. fuit in concilio Constancienci pro dyabolo incarnato publice per suos cardinales et totum concilium condempnatus anno domini millesimo CCCCᵒ XVᵒ A²
20 quemcunque BCD | quomodocunque A
21 innuunt ABCD | innuuntur E
22 sit AB | est CD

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
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01** (pp. 653–655): p. 653 *SUO ADVERSARIO ANTICRISTO.*; p. 653 *predestinatorum*; p. 655 *Iesus*
- **02** (pp. 656–658): p. 656 *II.*; p. 656 *Iesu*; p. 656 *Iesu*; p. 657 *Iesu*
- **03** (pp. 658–660): none
- **04** (pp. 660–662): none
- **05** (pp. 663–665): p. 663 *Cristus*; p. 665 *Iesus*; p. 665 *hoc*
