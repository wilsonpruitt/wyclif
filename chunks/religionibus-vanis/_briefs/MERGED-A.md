<!-- MERGED BRIEF: 6 tracts, one translator. Card and glossary below serve all; each further tract follows with its own section. Where the card names a slug, ledger prefix or page, read the tract you are in. -->
# Translation brief: religionibus-vanis 01

You translate these 1 chunk(s) of Wyclif's *De religionibus vanis monachorum* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/religionibus-vanis/wyc-religionibus-vanis-01.md` once and fix what it reports.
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

# TRANSLATOR CARD — *De religionibus vanis monachorum* (Polemical Works II, tract XVII)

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

*De religionibus vanis monachorum sive De fundatore religionis*, "On the Vain Religions of the Monks, or On the Founder of Religion", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* II (Wyclif Society, 1883; paging runs on from volume I), tract
XVII, pp. 437–440, from archive.org `latinworks29wycl` (**leaf = page − 371**); p. 437 = n0066. One short piece. Volume I's eleven tracts (`chunks/fundatione-sectarum/` … `detectione-perfidiarum/`) go before it: same opponents, same words, same renderings.

- ⚠ **This tract alone is printed as a letter-for-letter copy of one codex (A), with its punctuation** (foot, p. 437 n. 1): commas where we want
  stops, capitals at random, *Vnusquisque*, *diuisio*. Construe past the punctuation and punctuate the English by sense. The print's long s is
  given as s in our Latin; say so once in the headnote and in the Transcription notes.
- **The argument** (p. 435): dividing the Church into sects breaks the unity Christ sought; if Peter and Paul might not be made heads of parties
  (1 Cor. 1; 3), much less Augustine, Benedict, Dominic and Francis; Christ is the only foundation (*petra iusticie*); no saint compares.
- **The date** (p. 435): "contains no evidence whatever", probably late. `editor`. He calls it "very probably a short fragment from some larger work".
- *religio* **religion** in the sense of religious order / way of life (its GLOSSARY row; C note once) · *patronus* patron · *fundator* founder.
- **Tone:** polemic. Never soften or heighten it, never endorse it in a note.

**Six manuscripts** (p. 436): **A** = Vienna 3929 (copied), **C** = 4527, **D** = 3930, **H** = 4515, **J** = 1338, **Ol** = Olomouc I. V. 34. Since A was
copied and not edited, a reading of the other five may be better: T note where the sense turns on it.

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
  (`text/religionibus-vanis/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/religionibus-vanis/raw/leaves/nLEAF.jpg`,
  LEAF = page − 371 padded to four digits: p. 437 = `n0066.jpg`). **The editor's printed text governs** (as for the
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
  pass memory off as verified. Id `QQ<chunk>-<n>` (`QQ01-1`; ⚠ `QQ`: `Q` alone is *De fundatione sectarum*, and `F` is *De blasphemia*, `A` is *De apostasia*, `B` *De civ. dom.* III, `D` the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*, `L` *De civ. dom.* I, `O` *De off. reg.*), cited
  in the note: "(LEDGER QQ01-1)". Give canon law in modern form (C. 23 q. 7 c. 1) and say the form is ours.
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
2. `.venv/bin/python scripts/w3/lint.py chunks/religionibus-vanis/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 291 rows these chunks use; the full file is GLOSSARY.md)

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
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| ydolatrare | idolatrize | Beside *ydolatria*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 143.24). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 177.3–9). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominacio | exercise of lordship | Kept apart from *dominium*. Ruled 2026-09-28 (6 sites). |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Ruled 2026-09-28 (22 sites). Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| patronus | patron | Of a benefice. Ruled 2026-09-28 (coordinator, delegated) (13 sites). |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| franchisia | franchise | Ruled 2026-10-02 (*Eccl.* 239.22). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). Ruled 2026-09-28 (coordinator, delegated). |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| citra fidem | short of faith | The contrast with *ex fide*: held on evidence, not as faith teaches. Ruled 2026-09-28 (4 sites). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| dulia / latria | dulia / latria | Kept as the theologians' terms, glossed once per chunk. Ruled 2026-10-02 (95.17). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| ydolatra | idolater | agent noun beside the ruled ydolatria / ydolatrare; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificencia | honouring | effectual honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| prestare (Rom. 13:6, argued) | lend, Latin kept | as the 1 Tim. 6:17 ruling: Douay pay inside the quoted verse, lend where Wyclif argues from the word. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| edificatorius | that builds up | adjective of the ruled edificacio building up. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| defensores | defenders | the second estate beside the ruled seculares domini. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| ordo (of a sentence) | order | the judicial order of the canon's triad; not the clerical order. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| patronatus | patronage | the thing held, beside ius patronatus (right of patronage). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| plantaria | plantings | recurring figure of growth. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| excusacio | excuse | the friars' three excuses for silence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| ydolatra (adjective, avaricia ydolatra) | idolatrous | the noun row (idolater) does not fit the adjective. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| percuntacio | question | Arnulf's five questions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| ordo (a religious order, or the order of the church) | order | the existing ordo rows are the order of a sentence, ordo generalis / privatus, per accidens, cesareus; the plain religious sense recurs through Book III and has no row. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| ducatus | generalship | beside dux (exercitus) general. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| canonisacio | canonization | the noun beside the canonizare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| prestatarius | borrower (under the prestarius row) | tanquam Dei prestatarius; a longer form of prestarius; tagged prestarius. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| prestacio; prestitor; prestitum | lending; lender; the thing lent | the family of the prestare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| ydola mortuorum | images of the dead | tomb effigies; ydolum otherwise idol. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| patrocinium | protection | Hugh's protection owed by the royal power in return for service. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| apostemare | fester (over) | the verb of the apostema row (abscess). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| peccabilitas | peccability | beside the pronitas row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iusticia creata / increata | created / uncreated justice | equivocal pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| gracia baptismalis | baptismal grace | set against the grace of predestination. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| superedificare | build upon | Douay's verb; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| regularius | more by rule | comparative of regulariter (as a rule). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| superintendens | superintendent | the bishop as overseer (episkopos). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| baptisacio (eorum) | baptizing | the moderns' renaming of the sacrament as an accident; cf. baptiste signorum. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| confitibile | what is confessable | beside detegendum; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| interregna | interregnums | among the signs of Matt. 24; untagged. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 22, proposed by the translator). |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| cruciata | crusade | Despenser's, 1383; no row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| patronus (of an order) | patron | the founder whom the order follows; third sense beside the benefice and the saint. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| cristianismus | Christendom | what the apostles built up; no row. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| secta cristiana | the Christian sect | beside secta Cristi; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| monachus | monk | the second sect; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| citra sectam | short of a sect | by the citra fidem row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| superaltare | portable altar | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| patronissa | patroness | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| defendere, quin | gainsay | medieval sense forbid; C note. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| appropriator | appropriator | agent noun of appropriare; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| patronus (a saint) | patron | A second sense beside the benefice row; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.17–19). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| ydolatria | idolatry | Beside *ydolatrare*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 297.25). |

---

## Chunk 01: write to `/Users/wilsonpruitt/wyclif/chunks/religionibus-vanis/wyc-religionibus-vanis-01.md`

### Scaffold

````markdown
---
chunk_id: wyc-religionibus-vanis-01
work_la: De religionibus vanis monachorum
work_en: On the Vain Religions of the Monks
volume_slug: religionibus-vanis
editor: Rudolf Buddensieg
year: 1883
pages: "437.1–440.14"
divisions: "cap. 1 (unheaded in print)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "541 words; 393 confirmed by Fordham or the vote; 30 runs stood by rule (both witnesses garbled); 118 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n66–n69 (printed p. = leaf + 371)"
status: draft
---

# *De religionibus vanis monachorum*, chapter 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 437.1–440.12

> [p. 437] Saluator³ noster diligens vnitatem religionis,⁴ et plantaciones phariseicas odiens dicit in suo ewangelio, quod est sufficiens regula sue⁵ religionis, Mt. 15°.⁶ Omnis plantacio quam non plantauit pater meus celestis eradicabitur, Talis autem plantacio est quelibet⁷ religio, aut⁸ secta humanitus inventa,⁸ que sonat¹⁰ in diuisionem cristiane religionis, et hec diuisio contingit vbicunque aliquis citra [p. 438] cristum honoratur et acceptatur, tamquam patronus¹¹ principalis alicuius secte ordinis aut religionis, Et si¹² illicitum est acceptare petrum, aut paulum, aut alium apostolum, in fundatorem cristiane religionis, a multo forciori illicitum est Augustinum, aut Franciscum, siue¹³ dominicum acceptare pro patrono principali, cum de eis non fiat expressa mencio in lege cristi, Ideo¹⁴ paulus apostolus videns corinthios cecitate scismatis percussos, reprobat ipsos¹⁵ dicens, Vnusquisque vestrum¹⁶ dicit Ego quidem¹⁷ sum pauli, Ego autem apollo Ego vero cephe, Ego autem cristi, diuisus est ergo cristus, Numquid paulus pro vobis crucifixus est, aut in nomine pauli baptizati estis, q. d. non,¹⁸ Igitur neque petrus neque paulus, nec aliquis alius citra cristum est dignus, ut sit patronus principalis alicuius religionis, quoniam¹⁹ idem apostolus²⁰ humiliter confitetur²¹ subsequenter²² dicens, Ego plantaui scilicet per predicacionem, Apollo rigauit, scilicet per consilium aut baptizacionem, sed deus incrementum dedit, scilicet per graciam fidem et religionis fundacionem, Itaque neque²³ qui plantat²⁴ est aliquid, neque qui rigat est aliquid, scilicet supra²⁵ quod potest secta ordo²⁶ aut religio fundari, sed qui incrementum dat deus, ipse est ecclesie [p. 439] fundamentum, Quid igitur est apollo, quid vere²⁷ paulus, ministri eius cui credidistis Et sequitur vnusquisque autem videat quomodo superedificet,,²⁸ Fundamentum enim aliud nemo potest ponere, preter id quod positum est cristus Iesus, hoc autem fundamentnm est petra iusticie, de qua loquitur cristus in ewangelio d. b.²⁹ petro Tu es petrus et super hanc petram edificabo ecclesiam meam, Super quo dicit beatus Augustinus,³⁰ Non enim a petro petra, sed petrus a petra, sicut nec cristus a cristiano, sed cristianus a cristo vocatur, petra autem erat cristus, non ergo edificabo me supra te, sed te super me, Nam homines volentes edificare super homines dixerunt, Ego quidem sum pauli, ego autem³¹ apollo, ego vero cephe, vt patet supra, per hoc³² patet, quod nec viui, nec mortui homines, possunt esse³³ ut fundamentum principale alicuius religionis, Unde beatus Augustinus de vera religione³⁴ dicit, non sit nobis religio cultus hominum mortuorum, quia si pie vixerunt, non sic habentur vt tales querant honores,³⁵ sed illum a nobis coli volunt,³⁶ quo illuminante letantur meriti sui nos esse consortes, honorandi ergo sunt propter imitacionem, non adorandi propter religionem. hec ille,³⁷ Ecce quam plane beatus Augustinus probat, quod sancti citra cristum, non sunt acceptandi vt principales patroni alicuius religionis, cum talis acceptacio³⁸ sit [p. 440] honor latrie soli deo exhibendus, Quicunque igitur³⁹ siue³⁷ monachi siue canonici, aut fratres, uel alii aliqui⁴¹ acceptauerint Augustinum, Benedictum, Franciscum aut dominicum, uel aliquem alium citra cristum, in principalem patronum secte uel religionis, sunt scismatici et ydolatre, ab omnibus fidelibus fugiendi, peccant igitur⁴² grauiter domini et domine, et populus qui tales sectas approbant,⁴³ et inter tales religiosos comorantur eos defendendo aut fouendo in tam grandi peccato scismatis et ydolatrie, quoniam secundum apostolum⁴⁴ Roman.⁴⁵ 1° Non solum qui talia agunt digni sunt morte, sed qui consenciunt⁴³ facientibus, nec excusandi sunt domini aut domine propter ignoranciam, quoniam si cecus ceco ducatum prestet ambo in foueam cadunt etc.⁴⁷

[ENGLISH]

## ¶2 · 440.13–440.14

> [p. 440] dubium nemo peccat in spirit. s. etc.⁴⁸

[ENGLISH]

## Notes

## Transcription notes

- **Long s:** this tract is printed with long s, given here as s; the scans read it as f throughout, and the transcription, read against the plates of all four pages, stands.
- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 437: *religionis,* (print = bt (coordinator, plate 2026-12-29)) [SUB]
  - 437: *est sufficiens regula sue* (print = bt (coordinator, plate 2026-12-29)) [SUB]
  - 439: *petra, sicut nec cristus* (print = bt (coordinator, plate 2026-12-29)) [SUB]
  - 439: *cristiano, sed cristianus a cristo* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 437:
a [15°, l. 3]: v. 13
---
1 In order to give the reader an idea as to the quality of the Vienna copies, the following text has been closely copied from the codex A, with the punctuation, orthography and various errors of this codex. All abbreviations have been solved and written out in full, I having closely followed the usage of the MS. in its orthography; cp. for instance words as cristus instead of Christus. The fragment is copied by the same hand that wrote the whole codex and is corrected throughout with red ink. I have observed that all the commas which were originally in black ink, have been gone over with red (with the exception of the comma after Augustinus p. 439 l. 7; dicit 439 l. 15); all the capital letters (with the exception of Mt. above l. 3; Unusquisque 438 l. 9; Apollo 438 l. 16; Jesus 439 l. 4; Non 439 l. 7; Augustinus 439 l. 14; Roman. 440 l. 9; Non 440 l. 9) and the b occuring twice in beatus before August. are in red ink. My other observations are given in the notes
2 this title in red ink | no title in CH | De Religionibus vanis monachorum D | Explicit hoc (before the present Tract comes De Diabolo et Membris eius) De fundacione

p. 438:
b [dicens, l. 8]: I Cor. 1, 12—13
c [dicens, l. 14]: I Cor. 3, 6—8
---
religionis J | no heading in Ol, the piece has been written, without separation, together with Quatuor imprecaciones
3 C fol. 145ᵃ lin. 1 | D fol. 166ᵃ lin. 1 | H fol. 83ᵇ lin. 24 | J fol. 29ᶜ lin. 31 | Ol Stück 25, there are no numbers on the pages, lin. 36
4 this stroke is in red ink and is of no consequence
5 est ACDJOl | est est H
6 Mt 15° in A underlined in red ink | 15° ACDJ | III° HOl, there is an erasure in Ol
7 quelibet ACDHOl | quedam J, but dam is underlined, and libet is add. in mar. by J¹
8 aut ACDHJ | vel (ud.) above it aut by the texthand Ol
9 inventa ACDHJ | adinventa Ol
10 the t corr. into the text with red ink | sonat CDHJOl
11 patronus ACDHJ | pronus (cr. out) below it patronus by J¹
12 in A corr. into the text with black ink | sic CDH Ol,J here the c is added later by J²
13 sive ACHJOl | seu D
14 Ideo AJ | Igitur CDHOl
15 ipsos A | eos CDHJOl
16 vestrum ACDHOl | om. J
17 quidem ACHJ | om. DOl
18 q. d. non(sic)AHOl | quasi diceret non C | quasi d. non (sic) DJ
19 quoniam ACDHJ | quando Ol
20 apostolus ACHJOl | paulus D
21 confitetur ACDJ | profitetur HOl
22 subsequenter ACDHOl | subsequens J
23 neque ACDHOl | nec J
24 plantat ACDHOl | plantavit J
25 scilicet AD HJOl | sed C
26 s. o. ACDHOl | o. s. J

p. 439:
d [sequitur, l. 2]: I Cor. 3, 10—11
e [ewangelio, l. 5]: Matth. 16, 18
f [Augustinus, l. 7]: cp. Augustini Opp. tom. I Retract. lib. I cap. XX p. 32 B; tom. V, Sermo LXXVI: quia enim Christus petra, Petrus populus Christianus. Petrus enim principale nomen est. Ideo Petrus a petra, non petra a Petro: quomodo non a Christiano Christus, sed a Christo Christus vocatur; ibid. Sermo CCXLIV 1017 A; Sermo CCLXX p. 1097; Sermo CCXCV p. 1194 D: Tu enim Petrus. A petra Petrus, non a Petro petra. Sic a petra Petrus, quando a Christo Christiani
g [supra, l. 12]: cp. note b
h [dicit, l. 15]: cp. August. Opp. tom. I De vera relig. § 108 p. 786 B; W. here quotes verbatim
---
27 vere AD | vero CHJOl
28 the second comma is in red, the first in black ink
29 d. b. (sic) A | dicens beato CDJ | d. beato (sic) H | dicens Beato Ol
30 beat. Aug. ACDHJ in A underlined with red ink | Aug. Ol | in C in mar.: Augustinus with a ☛
31 autem ACDHOl | quidem J
32 hoc ACDJ hoc hec HOl
33 possunt esse AJ | essent CDHOl
34 beatus Aug. — relig. in A underlined with red ink
35 honores ACHJOl | honorem D
36 volunt CDHJOl valunt A
37 hec ille in A underlined with red ink
38 acceptacio ACDHOl accepcio J

p. 440:
i [1°, l. 9]: v. 32
---
39 igitur ACJ | ergo D | om. HOl
40 sive ACDHOl | sunt J
41 vel alii aliqui AJ | vel aliqui alii CH | aut aliqui alii DOl
42 igitur ACDJ | ergo HOl
43 approbant ACDHOl | p (cr. out) approbant J
44 apostolum ACDJOl | apostolos H
45 Roman. ACDHJ | ad Rom. Ol
46 consenciunt CDHJOl | conseciunt A, (compend. om.)
47 ambo in foveam cadunt etc. A | ambo in foveam cadunt CDHOl | ā i fo. ca. etc. (sic) J
48 thus in A | Deo Gracias, Nota 6 species consensus Consentit cooperans. defendens. consilium dans Ac auctorizans. non iuvans. nec reprehendens. Epistola ad simplices sacerdotes CD | Nota VI species consensus Consentit cooperans defendens consilium dans Ac auctorisans non rimans (sic) nec reprehendens H | Litera parva ad quendam socium J | Johannes Magister Wyk(lif) by the texthand Ol
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01** (pp. 437–440): p. 437 *SIVE*; p. 437 *RELIGIONIS.*; p. 437 *suo*; p. 437 *secta*; p. 437 *sonat*; p. 438 *secte*; p. 438 *est*; p. 438 *expressa*; p. 438 *sum*; p. 438 *est,*; p. 438 *estis,*; p. 438 *sed*; p. 438 *est*; p. 438 *est*; p. 438 *sed*; p. 438 *ipse est ecclesie*; p. 439 *est*; p. 439 *est*; p. 439 *sed*; p. 439 *sed*; p. 439 *sum*; p. 439 *sic*; p. 439 *sed*; p. 439 *sunt*; p. 439 *sancti*; p. 439 *sunt*; p. 439 *sit*; p. 440 *Augustinum,*; p. 440 *secte*; p. 440 *sunt scismatici*; p. 440 *sectas*; p. 440 *religiosos*; p. 440 *sunt*; p. 440 *sed*; p. 440 *consenciunt*; p. 440 *prestet*


# ===== NEXT TRACT: `duobus-haereticis` (ledger prefix QP) =====

## The tract

*De duobus generibus haereticorum*, "On the Two Kinds of Heretics", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* II (Wyclif Society, 1883; paging runs on from volume I), tract XVI, pp. 431–432, from archive.org `latinworks29wycl` (**leaf = page − 371**); p. 431 = n0060.
First printed there. One short piece. Volume I's eleven tracts (`chunks/fundatione-sectarum/` … `detectione-perfidiarum/`) go before it: same opponents, same words, same renderings.

- **The argument** (p. 429): two kinds of heretic must be cleared out of England, simoniacs (popes, bishops, curates) and apostates (all clergy,
  prelates first, who disbelieve half the faith: that Christ lived poor). Heretics are lepers and must live outside the camp; whoever keeps
  silent consents; only a miracle can do it.
- **The date and origin** (pp. 429–430): with Arnold (*S. E. W.* III, 211) "before 1380"; "probably an extract from one of W.'s sermons" or "perhaps"
  part of *Opus evangelicum* IV (*De Antichristo*), ch. 11. ⭐ The opening agrees with the English tract *Of two heresies* (Arnold III, 211 ff.); then
  they part. Each is `editor`, his opinion. The ledger checker tests the *Opus evangelicum* claim.
- The last line *Incipit tractatus de trinitate* belongs to the next piece in the manuscript: say so in a note.
- **Tone:** polemic. Never soften or heighten it, never endorse it in a note.

**One manuscript**: **E** = Vienna 1337, fol. 181c–d, uncorrected. *cod.* at the foot = E. Where the text halts, say so rather than mend it silently.


## Further glossary rows

| viator | wayfarer | One still on the road, not yet in the homeland. Loserth: "a traveller on earth". Pilot. |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| regnum | kingdom | Every sense: the political state as well as the kingdom of God and scripture's kingdoms. Not "realm". Wilson, Ruled 2026-09-28 (27 sites). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| temporalia | temporal goods | |
| prelatus | prelate | |
| curatus | curate | In the old sense: a priest with the cure of souls. Note at first occurrence per work. *Blasph.*: bare *curatores* (the parish clergy) are the same office, "curates", tagged here; the *curator* row is kept for *curator domorum* / *curatoris officium* (close-out 2026-12-25). |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| collegialiter | collegially | the community-as-owner of a college. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| penaliter | in hardship | The adverb of *penalitas*. Ruled 2026-10-02 (76.29, 76.34). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). Ruled 2026-11-28 (coordinator, *Off. reg.* wave 6). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| collecta / colleccio | collection | 1 Cor. 16:1 Douay collections; Rom. 15:26 colleccionem in Douay is contribution (kept inside the verse). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| collectim / collective | collectively | one rendering for both, against divisim (dividedly); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| tenentes (imperatoris) | tenants | those who hold of the emperor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| prodicio | treason | the noun beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| proditorie | traitorously | the adverb beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| episcopium | bishopric | the see as an office, beside status episcopalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| episcopari | be made a bishop | friars raised to bishoprics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| perfidia | perfidy | the second attack; A reads blasfemia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| symoniace hereticus | simoniacal heretic | the adverb renders as the adjective; under the simonia row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| villa | estate | Augustine's hec villa mea est and Peter's purchase; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| occupator | occupier | agent noun of the occupare row; tagged there. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| clericaliter | clerically | as clerics; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| contractus | contract | the agreement joining two givings. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| precium | price | the price of buying and of redemption. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| castrimargia | gluttony of the belly | Greek gastrimargia, kept apart from gula (gluttony) in the same sentence. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| extravagantes | extravagants | John XXII's constitutions outside the collections. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| communitas (bonorum) | community | the twofold community of the church's goods. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| purgatorium | purgatory | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| servicior | more serving | the comparative of service against the comparatives of rank. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| servitus (deo) | servitude | the secular lord's principal service owed to God. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| invalitudo (legis) | invalidity | the result of ch. VIII. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| societas | fellowship | of king, lords and people once the patrimony is in lay hands; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| subtriplum | a third part | the ratio term; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| curator (domorum; curatoris officium) | curator | kept for the play with curatus; only curatores animarum has a row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| patria (of a limiter) | district | not homeland; contracta has the same English. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| propinare | give to drink | the poisoned cup. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| anticristivus | antichristian | adjective of the anticristus row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| miraculum | miracle | kept apart from mirabile wonder (251.2). Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| collegium | college | the endowed houses of the universities; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| nostrates | our countrymen | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| purgacio, expurgare | purging, purge | of a sect; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| decrescere (decrevit) | dwindle | of the church's unity; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | Ruled 2026-09-28 (*prevaricacio* 2026-10-08, *Pot. pape* 155.10). *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| mundialis (noun) | worldly man | Beside *mundialitas*. Ruled 2026-10-02 (*Eccl.* 14). |
| clericatus | clerical state | Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). Ruled 2026-10-02 (*Eccl.* 16, 373–374). |
| collegiatus | collegiate | Ruled 2026-10-02 (*Eccl.* 16, 16-d/16-e). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| criminosus | criminous man | Ruled 2026-10-07 (*Pot. pape* 06-c). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 280.20). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| obviare; obvia (logical) | meet; meeting | Of a case or argument. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 383). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |

## Chunk 01: write to `/Users/wilsonpruitt/wyclif/chunks/duobus-haereticis/wyc-duobus-haereticis-01.md`

### Scaffold

````markdown
---
chunk_id: wyc-duobus-haereticis-01
work_la: De duobus generibus haereticorum
work_en: On the Two Kinds of Heretics
volume_slug: duobus-haereticis
editor: Rudolf Buddensieg
year: 1883
pages: "431.1–432.20"
divisions: "cap. 1 (unheaded in print)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "298 words; 294 confirmed by Fordham or the vote; 3 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n60–n61 (printed p. = leaf + 371)"
status: draft
---

# *De duobus generibus haereticorum*, chapter 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 431.1–432.2

> [p. 431] Duo sunt genera hereticorum, de quibus foret Anglia ex purganda. Primi sunt symoniaci, qui sunt omnes pape, episcopi, curati vel prebendarii, qui occupant symoniace patrimonium crucifixi. Secundi sunt apostatici, qui sunt omnes clerici, sed prelati precipue, qui discredunt medie parti fidei catholice, qua cristianus credit, quod Cristus viavit in terris secundum vitam summe pauperem et penalem. In illa autem vita si sit¹ fidelitas, debent quicunque episcopi propinquius sequi Cristum. Cum autem omnes heretici sunt leprosi, qui debent secundum ewangelium Luc. 14 stare a longe et vivere extra castra, quia nephandum foret, reges et seculares dominos habere tales leprosos consiliarios vel eis in tali duplicitate consentire,² non dubium, quin contingit³ regnum per tales leprosos consiliarios contaminari generaliter et perturbacione secundum deum et hominem irremediabiliter irretiri. Et idem est iudicium de consensu cleri, sive fuerint episcopi sive presbyteri sive [p. 432] fratres. Omnes enim illi, qui tacent propter lucrum seculi vel salvacionem corporis temporalem, sunt domini proditores.

[ENGLISH]

## ¶2 · 432.3–432.7

> [p. 432] Et idem est iudicium de dominis temporalibus, qui debent sub pena prodicionis perpetue hereticos predictos destruere et servire in fide domino nostro Iesu Cristo. Nam secundum decreta sanctorum non caret scripulo societatis occulte, qui manifesto facinori desinit obviare. —

[ENGLISH]

## ¶3 · 432.8–432.19

> [p. 432] Has autem hereses tenentur omnes fideles niti destruere; primo clerici, sed precipue prelati ac fratres, cum aliter forent fugiendi heretici ex consensu; secundo mundi principes cum suo consilio et Cristi milicia saltem fomentum huius criminis subtrahendo et proditores domini non fovendo; et tercio, cum huius destruccio non perficeretur⁴ sine grandi dei miraculo, tota communitas tenetur rogare, ut deus adiuvet in hac parte. Sed heu! ad tantum invaluit pars principis huius mundi, quod vix reperietur hodie civitas, villa vel viatoris colleccio, quin tenentes eius in potencia et in certitudine prevalerent⁵ contra Cristum. Sed sciat pars anticristi, quod finaliter oportet, ut deo observiat paciendo, Amen.

[ENGLISH]

## ¶4 · 432.20–432.20

> [p. 432] Incipit tractatus de trinitate.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 431: *14* (print = bt (coordinator, plate 2026-12-29)) [BT-ONLY]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 431:
a [pauperem, l. 7]: This is the view of the Franciscans of the stricter observance, cp. Milman, Lat. Christianity VII, cap. 6
b [14, l. 9]: v. 21 ff.
---
1 si as. sit (sic) cod.
2 between duplicitate and consentire the scribe has left a blank space; I believe, he could not read duplicitate in his original and left, a space too large for the word which had to be added afterwards
3 contingit or convenit, the abbreviation is not clear

p. 432:
c [sanctorum, l. 6]: cp. Atto Episc. Vercell. (in Du Cange) Ep. 10 apud eund. Acher. tom. 8. spicil. p. 131: Negligere enim, qui potest deturbare perversos, nihil aliud est, quam fovere. Nec caret screpulo etc. Cp. also Corp. iur. can. (ed. Richter-Friedberg, Leipzig 1880) Decr. II P. II. Qu. c. 55: negligere, perversos cum possis perturbare, nichil est aliud quam fovere. Nec caret scrupulo etc. wie oben.
---
4 pficeretur cod., the stroke through the lower part of the p is omitted
5 prevaleret cod.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01** (pp. 431–432): p. 431 *ex purganda.*; p. 432 *enim*; p. 432 *Iesu*


# ===== NEXT TRACT: `mendaciis-fratrum` (ledger prefix QM) =====

## The tract

*De mendaciis fratrum*, "On the Lies of the Friars", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* II (Wyclif Society, 1883; paging runs on from volume I), tract XIII, pp. 405–406, from archive.org `latinworks29wycl` (**leaf = page − 371**); p. 405 = n0034.
First printed there. One short piece, no chapters. Volume I's eleven tracts (`chunks/fundatione-sectarum/` … `detectione-perfidiarum/`) go before it: same opponents, same words, same renderings.

- **The argument** (p. 403): it is a lie that priests may not preach the gospel without the bishop's licence; Paul preached before he saw Peter.
  ⭐ Buddensieg thinks it "a paragraph, or extract" from another work of Wyclif's: headnote says so as his opinion.
- **The date** (p. 404): about 1382, after Archbishop Courtenay's mandate of 30 May 1382 against unlicensed preachers. `editor`.
- **Tone:** polemic. Never soften or heighten it, never endorse it in a note.

**Four manuscripts**: **A** = Vienna 3929, **C** = 4527, **J** = 1338, **K** = 1387; A–C and J–K go in pairs, J–K the worse; A or C the base.


## Further glossary rows

| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| pseudofrater; pseudofratres | false friar; false friars | Kept apart from *pseudomonachus* "false monk". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 139.13). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| practizare | to put into practice | Ruled 2026-09-28 (coordinator, delegated) (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| practica / praxis | practice | against contemplacio / speculacio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| pseudosentencia | false teaching | pairs with sentencia (teaching). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| pseudocristiani | false Christians | the print's word, kept apart from pseudochristus false christ. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| pseudopropheta | false prophet | Douay, 2 Pet. 2:1. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| pseudosatellites | pseudo-satellites | Antichrist's false henchmen; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| pseudoapostoli | pseudo-apostles | against veri Christi apostoli. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| practisare | practise | regula humilitatis docta et practisata; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| omnivolens | all-willing | beside omnipotens, omnisciens. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| pseudodoctor | pseudo-doctor | beside pseudopropheta; doctor kept as doctor. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| pseudoantichristi | pseudo-antichrists | so printed. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| practisare | reckon with | literally put into practice; C note. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| pseudo-episcopi | pseudo-bishops | beside the ruled pseudocardinales (pseudo-cardinals). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| rector | rector | the beneficed curate, set against the simple priest; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| pseudo-officiarius | pseudo-officer | beside the officiarius row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| specificacio | specification | no row. Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| dyaconatus; dyaconus | diaconate; deacon | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| seminarium (dissensionis) | seed-bed | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| omnivolus | all-willing | variant form of the ruled omnivolens. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| legittimus (heres) | legitimate | no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| eleccio (presumpta) | presumptuous choice | under the eleccio (ceca) row; C note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| pseudomonachus | false monk | Kept apart from *pseudofrater* if it appears. Ruled 2026-10-02 (*Eccl.* 13). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| pseudoprepositi | false superiors | Ruled 2026-10-02 (*Eccl.* 15, 358.24). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| pseudocardinales | pseudo-cardinals | Ruled 2026-10-02 (*Eccl.* 18, 426.32). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| pseudoclerici | false clerics | Cf. *pseudomonachus*. Ruled 2026-10-02 (*Eccl.* 21, 511.17). |
| pseudochristus | false christ | Matt. 24:24 (DR "false Christs"). Ruled 2026-10-07 (*Pot. pape* 28.32). |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which. Ruled 2026-10-07 (*Pot. pape* 41.21); qualified 2026-10-12 (close-out R1).|
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| Pseudo (as a noun) | the Pseudo | Wyclif's name for the false pope of the eleven conditions (ch. 6). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| pseudopapa | pseudo-pope | Cf. *pseudocardinales*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 180.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| pseudopontifices | false pontiffs | Cf. *pseudoclerici*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 335.1). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |

## Chunk 01: write to `/Users/wilsonpruitt/wyclif/chunks/mendaciis-fratrum/wyc-mendaciis-fratrum-01.md`

### Scaffold

````markdown
---
chunk_id: wyc-mendaciis-fratrum-01
work_la: De mendaciis fratrum
work_en: On the Lies of the Friars
volume_slug: mendaciis-fratrum
editor: Rudolf Buddensieg
year: 1883
pages: "405.1–406.6"
divisions: "cap. 1 (unheaded in print)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "148 words; 145 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n34–n35 (printed p. = leaf + 371)"
status: draft
---

# *De mendaciis fratrum*, chapter 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 405.1–405.4

> [p. 405] Pseudofratres² publicant,³ quod non licet sacerdotibus predicare, nisi ad hoc habuerint specialiter licenciam ab episcopo vel papa, quia, ut false asserunt, omnes alii apostoli habuerunt licenciam sic a Petro.

[ENGLISH]

## ¶2 · 405.5–405.9

> [p. 405] Falsum quidem est utrumque⁴ medium; primum ex hoc, quod⁵ dyaconus, in quantum huiusmodi, et sacerdos specialiter habet licenciam⁶ ewangelium predicandi, quod iniciative⁷ practizant⁸ fratres in suis capitulis, licet ab episcopo non ad hoc licenciam habuerunt⁹ specialem.

[ENGLISH]

## ¶3 · 405.10–405.13

> [p. 405] Secundum autem est manifeste falsum ex hoc, quod vas eleccionis sepe predicavit populo, antequam vidit¹⁰ Petrum¹¹ ad Gal. 2, Act. 9. Nec alius¹² apostolorum legitur a Petro habere specialem licenciam ad hoc opus.

[ENGLISH]

## ¶4 · 406.1–406.6

> [p. 406] Quis igitur¹³ licenciavit pseudofratres sic seminare mendacia inter gentes? Revera, nullus nisi pater mendacii, qui est specialis patronus omnium talium pseudofratrum. Patet auctoritas Marc. ultimo, Luc. 10, XXI¹⁴ dist. cap.: Clericos Gregorii, XLIII¹⁵ dist. cap.: Sit¹⁶ rector, XCV¹⁷ dist. cap.: Ecce, ego, Hieronymus et Gregorii omelia VI in fine etc.¹⁸

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 405: *5* (print = bt (coordinator, plate 2026-12-29)) [BT-ONLY]
  - 405: *10* (print = bt (coordinator, plate 2026-12-29)) [BT-ONLY]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 405:
a [specialem, l. 9]: As to this, cp. Fest. Serm. No. 8, cod. 3928, fol. 17ᵇ: videtur ergo etc., see above Introd. p. 404; also below De Daem. merid. p. 424
b [eleccionis, l. 11]: St. Paul
c [2, l. 12]: v. 1 ff.
d [9, l. 12]: v. 15—16; 20
e [opus, l. 13]: cp. below De Christo et s. Adv. cap. VI
---
1 Expl., Inc. and Title not given in AC | de mendaciis fratrum JK
2 cod. A fol. 208ᶜ lin. 3 cod. J fol. 30ᵇ lin. 16 cod. K fol. 107ᵃ lin. 12
3 publicant AC | replicant JK
4 utrumque AC | utrimque J | utrinque K
5 quod ACJ quia K
6 ha. lic. AC | om. JK
7 iniciative ACK | imitative J
8 practizant AC | om. JK
9 habuerunt AC | habuerint JK
10 vidit AC | om. JK
11 petrum ACK | petrus J
12 alius ACJ | aliquis K

p. 406:
f [pseudofratrum, l. 3]: a reproach frequently made by W. to the Mendicants on account of their lies
g [ultimo, l. 4]: v. 15—16
h [10, l. 4]: v. 2 ff.
i [Gregorii, l. 4]: cp. Corp. iur. can. (ed. Richter-Friedberg, Leipzig 1880) tom. I Decr. II. P. p. 853
k [rector, l. 5]: cp. ibidem Decr. I. P. p. 153
l [Hieronymus, l. 5]: cp. ibid. Decr. I. P. p. 333
m [fine, l. 6]: cp. Gregorii Opp. (Edit. of the Bened., Paris 1705) tom. I p. 1455
---
13 igitur C | ergo A | autem JK
14 XXI AC | 441 JK
15 XLIII AC XLIIII JK
16 sit AC | sic JK
17 XCV AC | et V J | CV K
18 without Explicit C | Epistola ad lincolniensem A | Descripcio fratris i. e. monachi mendicantis JK
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01** (pp. 405–406): p. 405 *publicant,*


# ===== NEXT TRACT: `descriptio-fratris` (ledger prefix QN) =====

## The tract

*Descriptio fratris*, "A Description of a Friar", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* II (Wyclif Society, 1883; paging runs on from volume I), tract XIV, p. 409, from archive.org `latinworks29wycl` (**leaf = page − 371**); p. 409 = n0038.
One sentence, first printed there with no introduction. The Latin's rubric *Descripcio fratris i. e. monachi mendicantis*, "that is, of a mendicant monk";
the closing line *Conclusio de officio regis* announces the piece that follows it in the manuscripts, not this one (C or T note).
Volume I's eleven tracts (`chunks/fundatione-sectarum/` … `detectione-perfidiarum/`) go before it: same opponents, same words, same renderings.

- *dis-/discordias* (p. 409): a doubled syllable at the line break, the printer's slip for *discordias*: T note.
- The headnote is three or four sentences. ⭐ *desponsatus* wedded to · *suis signis sensibilibus* his sensible signs (the habit and rites: GLOSSARY
  *signum*) · *machinatus* construe carefully (devised / contrived by Satan's utmost cunning): C note.
- **Tone:** polemic. Never soften or heighten it, never endorse it in a note.

**Two manuscripts**: **J** = Vienna 1338, **K** = 1387, with no difference between them.


## Further glossary rows

| ecclesia militans / triumphans / dormiens | the church militant / triumphant / sleeping | *Dormiens* = the souls in purgatory. Not "dormant". |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| machina (*mundi*) | frame | "The frame of the world". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 35.1). |
| significatum | significate | Kept apart from *signatum* "thing signified". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 111). |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sensibilis | perceptible | "sensible" (T. p. 362) |
| cautela | wile (CONTEXTUAL: "safeguard" where it is a defence against evil, *Blasph.* 173.6 *triplex cautela contra istud demonium*) | Not "caution"; *cautela diaboli*, the devil's wile. Ruled 2026-09-28 (8 sites); CONTEXTUAL added 2026-12-25 (coordinator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| conclusionaliter | by way of conclusion | registrum formula. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| cauterium / cauterisare | cautery / cauterize | excommunication as the last medicine. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| incarceracio | imprisonment | the subject of the chapter's close; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| significancia (panis et vini) | signifying | beside signancia (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| militantes | the militant (the church militant) | beside the ecclesia militans row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| officiare | officiate | the verb the official is named from; C officere (hinder). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| officiarius | officer | singular of the officiarii row; any office-holder. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| desponsari cum | be wedded to | of the sects and lying; also in the sentence MS alpha adds at 16.17. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| sathan / sathanas | Satan | the adversary, set apart from dyabolus; no row. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| desponsare, desponsacio (Christ and the church; kindred) | espouse, espousal | the ruled desponsari cum be wedded to is of the sects and vices. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| dyabolus incarnatus | a devil incarnate | of a bad superior; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |

## Chunk 01: write to `/Users/wilsonpruitt/wyclif/chunks/descriptio-fratris/wyc-descriptio-fratris-01.md`

### Scaffold

````markdown
---
chunk_id: wyc-descriptio-fratris-01
work_la: Descriptio fratris
work_en: A Description of a Friar
volume_slug: descriptio-fratris
editor: Rudolf Buddensieg
year: 1883
pages: "409.1–409.5"
divisions: "cap. 1 (unheaded in print)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "28 words; 26 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n38–n38 (printed p. = leaf + 371)"
status: draft
---

# *Descriptio fratris*, chapter 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 409.1–409.3

> [p. 409] Pseudofrater² degens in seculo est dyabolus incarnatus cum adinventis suis signis sensibilibus, desponsatus ad seminandum disdiscordias in militante ecclesia, ex summa cautela sathane machinatus.

[ENGLISH]

## ¶2 · 409.5–409.5

> [p. 409] Conclusio de officio regis.³

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 409: *dyabolus incarnatus cum* (print = bt (coordinator, plate 2026-12-29)) [BT-ONLY]
  - 409: *ad seminandum disdiscordias* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 409:
1 This in red ink (K¹) in K, likewise in J (J¹)
2 J fol. 30ᵇ lin. 45
3 this in red ink (K¹) in K, likewise in J (J¹); there is no variation occurring in the two codices which contain this short fragment.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01** (pp. 409–409): p. 409 *e. monachi mendicantis.*


# ===== NEXT TRACT: `quattuor-imprecationes` (ledger prefix QZ) =====

## The tract

*Quattuor imprecationes* (*Quatuor imprecaciones*), "Four Imprecations", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* II (Wyclif Society, 1883; paging runs on from volume I), tract XXVI, pp. 713–714, from archive.org `latinworks29wycl` (**leaf = page − 371**); p. 713 = n0342. First printed there
without an introduction. Four demands, each opening *Quod* with a subjunctive ("That the clergy … be ruled"). Volume I's eleven tracts (`chunks/fundatione-sectarum/` … `detectione-perfidiarum/`) go before it: same opponents, same words, same renderings.

- *imprecacio* here is a prayer or demand, not a curse: C note once; keep "imprecation" in the title.
- 714.6 *Anglie*: the Olomouc manuscript (Ol) has *bohemie*, and in H another hand filled a blank: the tract was turned to Bohemian use. A **T/R** note.
- Headnote: three or four sentences. Date: none given by the editor.
- **Tone:** polemic. Never soften or heighten it, never endorse it in a note.

**Seven manuscripts** (foot of 713): **C** = Vienna 4527, **E** = 1337, **F** = 3927, **H** = 4515, **J** = 1338, **K** = 1387, **Ol** = Olomouc I. V. 34. In K the text runs straight on into
*De religionibus vanis monachorum* (tract XVII).


## Further glossary rows

| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| regnicole | inhabitants of kingdoms | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| vendicio (venditio) | sale, selling | not vendicacio (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| testificacio (gracie) | testimony | the three signs of grace. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| instinctus | instinct | special promptings of those who hold primacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| satisfactor | satisfier | the one who makes satisfaction, God and man. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| pertinax | pertinacious | adjective of the pertinaciter row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| extollencia | exaltation | Self-exaltation of the proud. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.5). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |

## Chunk 01: write to `/Users/wilsonpruitt/wyclif/chunks/quattuor-imprecationes/wyc-quattuor-imprecationes-01.md`

### Scaffold

````markdown
---
chunk_id: wyc-quattuor-imprecationes-01
work_la: Quattuor imprecationes
work_en: Four Imprecations
volume_slug: quattuor-imprecationes
editor: Rudolf Buddensieg
year: 1883
pages: "713.11–714.7"
divisions: "cap. 1 (unheaded in print)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "109 words; 109 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n342–n343 (printed p. = leaf + 371)"
status: draft
---

# *Quattuor imprecationes*, chapter 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 713.11–713.13

> [p. 713] Quod² clerus regni Anglie³ secundum ordinacionem, quam Cristus clero suo instituit,⁴ reguletur; aliter enim non⁵ foret dictus clerus ecclesia Cristi, sed sinagoga sathane.

[ENGLISH]

## ¶2 · 713.14–713.17

> [p. 713] Quod⁶ dictus clerus nec pape⁷ nec alicui⁸ prelato obediat, nisi de quanto consonat legi Cristi. Patet, quia⁹ Cristus non potuit aliam obedienciam vendicare; et qui in hoc¹⁰ extollitur super¹¹ Cristum, est patulus anticristus.

[ENGLISH]

## ¶3 · 714.1–714.4

> [p. 714] Quod¹² nullus clerus de Anglia¹³ habeat pertinens¹⁴ suo statui dominium seculare in proprio vel in communi. Patet, quod¹⁵ Cristus sic ordinavit pro suo clero, ut patet ex testimonio duplicis testamenti.

[ENGLISH]

## ¶4 · 714.5–714.7

> [p. 714] Quod¹⁶ fratres non defendantur a dominis¹⁷ regni tamquam eius incole, antequam pro suo peccato in regnum¹⁸ Anglie¹⁹ satisfiat.²⁰ Patet racionabilitas²¹ ex fide scripture.²²

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 713:
3 alradat quia MS.
1 Quat. imprec. CHOl | de quatuor imprecacionibus EJK | Explicit responsio ad argucias monachales Sequitur de 4 imprecacionibus F. | As to the genuineness of this short fragment, cp. Shirley, Catal. p. 29 No. 93
2 cod. E fol. 96ᵈ | F fol. 24ᵇ | H fol. 83ᵇ | J fol. 30ᶜ | K fol. 107ᵇ | Ol Tract No. 25
3 Anglie CEFJK | cuiuscunque HOl
4 cl. s. instituit CFHOl | cl. s. instituerit E | instituit c. s. J,K transposed by marks
5 non CFHJKOl,E¹ in mar. | om. E
6 Quod CEFJK | Item quod Ol | Item quod . . . . Item quod (sic) H
7 pape CEHJKOl | papa F
8 alicui CEFJK | alteri HOl
9 quia CFHJKOl,E¹ in mar. | quod (cr. out) E
10 hoc CEFHOl | hac JK
11 super CEFHK | supra JOl

p. 714:
12 Quod CEFJK | Item quod HOl
13 de Angl. CEFJKOl | om. H
14 pertinens CFHJOl | impertinens EK
15 quod CEFJK | quia HOl
16 Quod CEFK | Item quod HOl
17 a dominis FHJKOl | ad onus (?)CE
18 regnum CHJKOl | regno EF
19 Anglie CEFJK | bohemie Ol | Raᵉ (not boᵉ i. e. bohemie) H¹, is filled by another hand into the blank which first had been left
20 satisfiat CEFHJOl | satisfiant K | satisfaciant J in mar. without a mark of ref.
21 rac. CFHOl,E, but in mar. huius E¹ | huius rac. JK
22 scripture CFHJOl | scripture etc. E | scripture Salvator noster diligens etc. K, the text runs on without being interrupted, as though this new Tract (De Relig. Vanis Monach., cp. above p. 437) were part of the preceding.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01** (pp. 713–714): none


# ===== NEXT TRACT: `dissensione-paparum` (ledger prefix QV) =====

## The tract

*De dissensione paparum* (also *De schismate*), "On the Schism of the Popes", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* II (Wyclif Society, 1883; paging runs on from volume I), tract XXII, pp. 570–576, from archive.org `latinworks29wycl` (**leaf = page − 371**); p. 570 = n0199. First printed
there. One piece, eight numbered points; the print leaves the numbers *Primo … Octavo* in the text. Volume I's eleven tracts (`chunks/fundatione-sectarum/` … `detectione-perfidiarum/`) go before it: same opponents, same words, same renderings.

- **The argument** (p. 568): the schism is a sign of the end (Matt. 24); its cause is greed for worldly honour and goods, so the emperor and kings who
  endowed the Church should take them away again; whoever fights this is a heretic; the crusade indulgence is a lie; Urban may be misled by
  the friars; the poisoned bone (*os venenatum*) of endowment.
- **What it is** (pp. 567–568): the manuscripts C and α close *Explicit epistola missa ad episcopum Nortwicensem propter cruciatam*, and Shirley called it a letter to
  Bishop Despenser; Buddensieg says no: no address, no farewell, no word to a bishop, and a marginal gloss *hic non est finis*. He calls it a fragment
  and a pamphlet. ⭐ Much of it returns word for word in *Cruciata* ch. I (588 ff.), and there is an English version (Arnold, *S. E. W.* III, 242 ff.).
- **The date** (p. 568): end of 1382 or early 1383. `editor`. The title lines *Iste sunt sex raciones …* belong to the piece before it in α.
- *elevacio / ereccio crucis* the raising of the cross = the crusade (C note) · *a pena et a culpa* from punishment and from guilt (its row).
- **Tone:** polemic. Never soften or heighten it, never endorse it in a note.

**Four manuscripts** (p. 569): **A** = Vienna 3929, **C** = 4527, **E** = 1337 (careless), **α** = Prague X. E. 9 (the base). A–E and C–α go in pairs.


## Further glossary rows

| predestinatus, -i | the predestinate (sg. "a predestinate [person]") | Never "the elect", which is *electi* and gets "the elect". |
| prescitus, -i | **the foreknown** | ⭐ Wyclif's technical term for those God foreknows will be damned. It is **not** "the reprobate" (*reprobi* → "the reprobate"). Explain it in a note at its first occurrence in **each work**. The English word misleads on its own and Penn explains it only once (T. p. 361 n. 12). Pilot. |
| presciencia | foreknowledge | |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. Ruled 2026-09-28 (10 sites). |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. Ruled 2026-09-28 (11 sites). |
| suffragari | to aid by intercession | The verb of *suffragia*. Ruled 2026-09-28 (2 sites). Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. Ruled 2026-10-01 (≈22 sites in *De ecclesia*; first *Eccl.* 10.12). |
| missantes | mass-priests | Priests hired to say masses; pejorative. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 15.25). |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| titulus | title | As in title to property. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| dotacio | endowment | |
| clerus cesareus | the caesarean clergy | Wyclif's term for clergy in secular office. |
| brachium seculare | the secular arm | Ruled 2026-09-28 (coordinator, delegated) (7 sites). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). Ruled 2026-09-28 (coordinator, delegated). |
| indulgencie | indulgences | Ruled 2026-09-28 (7 sites). |
| blasphemia | blasphemy | With simony and apostasy the three sins against the Trinity (*Apost.* 1.2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). Ruled 2026-10-02 (145.19). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| adiacencia (civilis) | attachment; *adiacens sibi civiliter* attached to him civilly | Goods lying beside a man by civil title, outside him. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| lex caritatis | the law of charity | recurring; no row yet. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. Ruled 2026-10-02 (149.29, 152.8). |
| falsigraphus | false writer | The one who sets out false figures or texts. Ruled 2026-10-02 (*Eccl.* 9). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| regnacio | reigning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30). |
| spoliare / spoliacio | despoil / despoiling | Of hell. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 31–32). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 60.13). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| passionatus | subject to passion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| passibilis | passible | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.12). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.25). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| partes proporcionales | proportional parts | The halving division of a continuum. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 194.24). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| substancia | substance | Beside *substancia prima / secunda*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.14). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.7). |
| utrobique | on both sides | In citation formulae and argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 148.21). CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| affectare | to desire | Kept apart from *affeccio*, affection. Ruled 2026-09-28 (3 sites). |
| thezaurizare | lay up in store; lay up treasure | Douay–Rheims in 1 Tim. 6:19 and Matt. 6:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| maxima | maxim | recurring; Poole reads maxime as the noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| thezaurarius | treasurer | beside the ruled custos custodian. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| portancitas | burden-bearing | non-classical; the ass and camel figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| titulus acquirendi | title of acquiring | the title of ch. 21, beside titulus caritatis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| filii populi | sons of the people | children born out of wedlock in English law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| ficticie | by a fiction | second-hand marginal adverb, sense uncertain. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| periculositas | perilousness | paired with the onustas row (burden). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honor vicarius | vicarial honour | after potestas vicaria. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| intoxicare | poison | of the church infected by the excommunicate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| impertibilis | indivisible | the liege cannot be parted between two lords. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| luciferinus | luciferine | pattern of Lucifer's pride. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| excomunicacio passiva | passive excommunication | excommunication as undergone, against the excommunicator's act. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| contestacio | attestation | the bishops' confession turned into witness to the world. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| comitiva | company | the honest company an alleged apostate keeps. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| libertas merendi | liberty of meriting | what the vow of obedience takes away. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| demonium meridianum; spiritus meridianus | the noonday devil; the noonday spirit | Ps. 90:6 (Douay). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| adversancie | oppositions | iurgia et adversancie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitales ecclesie | heads of the church | the great men of the church. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| suffragium (spirituale) | spiritual suffrage | the church's suffragia, not the aid of the suffragium row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| firmarius | farmer | one who holds land at farm, among those who owe human debts. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| curiales | courtiers | the pope's household in Bernard; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| pericio | trial | uncommon; Latin doubt in the note. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| sollicitudo (mundana) | solicitude | civil lordship inseparably implies it. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| laboricium | labour | Paul's handiwork; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| sollicitudo, sollicitus inside scripture | solicitude, solicitous (Douay care, careful in the S/G note) | the argument of 09-e–09-f turns on the word, and 147.28 sets sollicitudo against cura (the second half of 1 Pet. 5:7); same exception as 1 Tim. 6:17 prestat; Matt. 6:34 a. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| venena (proprietatis) | poisons | Wyclif's word for the canon's cavenda; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| suffragium (venale) | vote | Augustine's polity; not the suffrage or aid rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| futuricio | being future | the pair of the pretericio row (being past). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| condignitas | worthiness | the preacher's claim by desert on his hearers. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| potestas exortativa | exhortative power | against coactive power. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| suffragatores | supporters | Augustine; not the suffragium rows. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| titulus gracie | title of grace | the just man's title, against civil title. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| firma | farm | the fixed rent (editor's foot, Stubbs); beside the firmarius row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| discoliter | frowardly | adverb beside the discolisare row (turn froward). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| procerus (corpore) | tall of body | from Bede's young nobles. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| filius predestinacionis | son of predestination | beside filius adopcionis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iracundia | wrath | capital sin; kept apart from ira. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccatum nature | the sin of nature | against the first man's personal sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| dimittere (peccata) | forgive | kept apart from remittere remit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| filius regni / filius dyaboli / filii gehenne / filii amicicie | son of the kingdom / son of the devil / sons of Gehenna / sons of friendship | recurring set beside filius predestinacionis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| esse effectuale | effectual being | pair of the esse intelligibile row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| ira | anger | the iracundia row (wrath) says kept apart from ira; ira has no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| executores (testamenti) | executors | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| suffragator | intercessor | the one who aids by intercession (verb row suffragari); the suffragatores row (supporters) is Augustine's political sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| thezaurus ecclesie | the treasury of the church | the merit of the church as a common treasury; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| multiplicacior | more manifold | the more double. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| discolus | froward | beside the ruled discolisare (turn froward); Douay 1 Pet. 2:18. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| meridiana seduccio | the noonday seduction | after the ruled demonium meridianum (Ps. 90:6). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| condicionaliter | conditionally | paired with reputative in absolution. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| proselitus | proselyte | Douay Matt. 23:15; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| temptativus (presumpcio) | that tempts God | beside temptare Deum; the argumentum temptativum row is the logical sense. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| proceres | great men | kept apart from the magnates row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| falsi fratres | false brethren | beside pseudofratres (false friars) in one list; 2 Cor. 11:26, Douay; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| ut est bona | as it is good | the measure of ordered love. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| valencia | worth | of the sects' claims. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). Ruled 2026-12-29 (coordinator, delegated; *Detect.* wave 1, proposed by the translator). |
| spiritus dyabolus | spirit devil | against dyabolus incarnatus. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| simulari (for assimilari) | be made like | C note; not simulare, feign. Ruled 2026-12-29 (coordinator, delegated; *Diab.* wave 1, proposed by the translator). |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| prioratus | priorate | the office of prior; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| seduccio | seduction | of the secular lords; the rows have only seductor and meridiana seduccio. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| brachium militare | the military arm | beside brachium seculare. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| satisfaccionem restituere | restore satisfaction | to king and kingdom; by the satisfaccio row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| irritare (votum) | annul | law of vows, Num. 30; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 4, proposed by the translator). |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| facere fidem | produce faith | carry conviction; C note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| seducere (seduxisti) | seduce | parody of redemisti, Ps. 30:6; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| culpabiliter | blameworthily | adverb of the culpabilis row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 3, proposed by the translator). |
| spoliativus | given to despoiling | adjective of the ruled spoliare. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| culpabilis | blameworthy | kept apart from culpa fault. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). Ruled 2026-09-28 (coordinator, delegated). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| ablatarius | the one from whom it is taken | Beside *ablacio* "taking-away". Ruled 2026-10-02 (*Eccl.* 15, 343.7). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. Ruled 2026-10-02 (*Eccl.* 20, 481.14). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| oracio absoluta / condicionata | absolute / conditional prayer | Ruled 2026-10-02 (*Eccl.* 22). |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`). Ruled 2026-10-02 (*Eccl.* 22); merged 2026-11-24 (*Civ. dom.* review). |
| affeccio naturalis / deliberativa | natural / deliberative affection | Ruled 2026-10-02 (*Eccl.* 22). |
| indulgere | to indulge | The etymology (*inde* + *algere*) turns on the verb. Ruled 2026-10-02 (*Eccl.* 23, 549). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| impertinens; impertinencia | irrelevant; irrelevance | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 179–180). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 263.2). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| papatus; racio papatus | papacy; the nature of the papacy | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 365.17). |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 403.25). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 316.12). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| absolvere; absolucio | absolve; absolution | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 337.22). |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 340.1–25). |
| salutare (arguments) | greet | Ironic: to touch on in passing. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.1). |
| infideliter | faithlessly | Ruled 2026-11-09 (coordinator, delegated; *Quest.* 347.17). |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## Chunk 01-a: write to `/Users/wilsonpruitt/wyclif/chunks/dissensione-paparum/wyc-dissensione-paparum-01-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-dissensione-paparum-01-a
work_la: De dissensione paparum
work_en: On the Schism of the Popes
volume_slug: dissensione-paparum
editor: Rudolf Buddensieg
year: 1883
pages: "570.1–574.21"
divisions: "cap. 1 (unheaded in print); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "635 words; 634 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n199–n203 (printed p. = leaf + 371)"
status: draft
---

# *De dissensione paparum*, chapter 1, part 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 570.1–571.3

> [p. 570] Quia²³ ista monstruosa⁴ dissensio inter papas videtur significare⁵ tempora periculosa, que secundum apostolum novissimis temporibus sunt futura, et in prophecia⁶ Cristi Matth. 24 expresse [p. 571] videtur esse, secundum declarata alibi prophetata, ideo ad generalem⁷ sentenciam, dictam alibi, videtur sentencia specialis addenda more nature, que⁸ a communiori ad particularius procedit.

[ENGLISH]

## ¶2 · 572.1–572.19

> [p. 572] Primo igitur⁹ videtur¹⁰ supponendum tamquam probabile, quod ista dissensio propter cupiditatem mundani honoris et temporalium adiacencium papatui est causata.¹¹ Nam supposita in papa, sicut fuit in Petro dotacione pura, quam ex Cristo habuit, videtur, quod supra bona virtutum et gracie non sonabit, nisi¹² laborem et sollicitudinem in statu pauperi addidit;¹³ sed propter ista numquam fuisset talis contencio. Ideo relinquitur, quod propter honores mundanos et secularia dominia, que sunt adiecta papatui, ista contencio est exorta. Et cum causa efficiens sit istius condicionis, quod illa posita effectus ponitur, et illa ablata effectus tollitur, videtur, quod ablata ista cupidine temporalis dominii et honoris ista contencio¹⁴ sedaretur. Et cum pertinet ad imperatorem et alios reges, qui contra legem domini ecclesiam stulte dotaverunt,¹⁵ sibi satisfacere, videtur,¹⁶ quod ad illos pertinet prudenter auferre hoc dissensionis seminarium, tum¹⁷ quia propter hanc causam gladium portant, tum eciam, quia eorum interest bona sua a deo eis data potestative restituere brachio seculari. Sic enim sedaretur in ecclesia luciferina dissensio, et quod maius est, defenderetur utrobique lex dei, et destrueretur heretica presumpcio anticristi.

[ENGLISH]

## ¶3 · 572.20–573.8

> [p. 572] Tercio¹⁸ videtur, quod, quicunque papa vel prelatus ecclesie [p. 573] isti restitucioni dissenserit, est manifestus hereticus legi¹⁹ Cristi et caritati ecclesie contrarius et per consequens tamquam perturbator pacis ecclesie a fidelibus renuendus. Talis enim plus affectat²⁰ temporalium dominium²¹ et honores adversus legem domini, quam dilatacionem caritatis in ecclesia vel salutem propriam, quod esset²² expressa condicio meridiani demonii. Non igitur²³ noceret, sed prodesset ecclesie carere tali demonio, et ad eius destruccionem in causa dei ecclesia²⁴ sollicite laboraret.

[ENGLISH]

## ¶4 · 573.9–573.16

> [p. 573] Quarto²⁵ videtur, quod, quecunque communitas laborat alterum istorum paparum restituere ad priorem cesaream dignitatem, laborat in causa dyaboli contra Cristum. Cristus enim dedit legem²⁶ multiplicem suis sacerdotibus, quod non taliter dominentur, et pro defensione huius legis et aliarum monuit suos fideles sub obtentu beatitudinis laborare et²⁷ ab infidelibus sustinuit durissimam²⁸ passionem. Quis igitur²⁹ presumeret talem radicem venenosam firmare in ecclesia contra pacem eius titulo ministerii anticristi?

[ENGLISH]

## ¶5 · 573.17–574.2

> [p. 573] Et ex istis quinto³⁰ videtur probabile, quod manifestum mendacium sit et abhominacio desolacionis, quod Cristus concedat indulgenciam a pena et a³¹ culpa, vel quodcunque aliud spirituale suffragium cuicunque in hac causa dyaboli contra se ipsum assidue laboranti. Tunc enim Cristus foret sibi ipsi contrarius, peccator maximus et pacis ecclesie maxime turbativus; que cum sint manifesta blasphemia, nec sine concessione et auctoritate triumphantis ecclesie valent talia nominata suffragia, cum Ioh. quinto dicat de se ipso, quod non potest filius facere, nisi quod viderit patrem facientem, patet, quam vera est negativa, quam sepe exposui, quod [p. 574] non est de substancia fidei, quod talis absolucio vel indulgencia a capite triumphantis ecclesie sit concessa.

[ENGLISH]

## ¶6 · 574.3–574.9

> [p. 574] Et³² cum tota hec militans multitudo in filios dei, qui sunt ex deo, et filios dyaboli, qui sunt ex parte sua, licet abscondite sit³³ divisa, ex isto tamen facto potest capi manifestum iudicium, qui sunt servi³⁴ Cristi et qui servi illius in execucione illius ministerii, cum manifestum³⁵ videtur,³⁶ quod illi sunt servi dyaboli, qui execuntur hanc crucis elevacionem contra caritatis regulam expensis, opere vel consensu.

[ENGLISH]

## ¶7 · 574.10–574.21

> [p. 574] Et³⁷ cum supponi potest, quod Urbanus noster non auctorizat hoc facinus, licet a pseudofratribus sit³⁸ seductus, videtur probabile, quod fratres promoventes hanc causam in suis predicacionibus et spoliantes ecclesiam suis falsis colleccionibus³⁹ sunt precipui hostes ecclesie et debent sibi tam fraudulenter ablata restituere, antequam deus dimittat crimen, vel antequam ecclesia debeat ipsos recipere ut fideles. Et eadem videtur sentencia contra pseudocardinales et nostrates stantes in curia, qui regnum nostrum incolorate spoliant multis viis.⁴⁰ Non enim videtur tali comitive suspecte credendum in fide, nec supponendum tamquam probabile, quod non errant, quod⁴¹ in isto facto contra fidem, spem et caritatem tam notabiliter erraverunt.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 570:
a [PAPARUM, heading]: The Tract bears also the title: De Schismate, cp. Shirley, Catal. p. 25 No. 74, and the Explicit by James, who in the seventeenth century made extracts of a number of MSS. in the Bodleyan and Old Royal Collection at Oxford, see Shirley, Catal. p. XI; the Explicit here runs thus, p. 228: Explicit tractatus Magistri Johannis W. de cismate et Deo gratias. According to Bale, Ill. Scrip. Summ. fol. 156ᵃ, the title is either: De Papa Romano, since Bale in his list gives this Tract the Incipit: ‘Pro eo, quod haec insolita dissensio’ or: De Ponti-
---
1 This is the Explicit of preceding Tract in cod. α fol. 207ᵇ
2 cod. C fol. 66ᵃ lin. 1 | cod. A fol. 217ᶜ lin. 25 | cod. E fol. 67ᵃ lin. 36
3 Via C, the initial Q has been omitted by the scribe | Quia AEα | in E opposite the first line cor. (correctus) i. e. the Tract, after having been finished by the first copier, has undergone a correction
4 monstruosa αCE | monstrosa A
5 significare ACE | signare α
6 prophecia α | prophetia ACE

p. 571:
ficum romanorum Schismate, with the Incipit: Ob inauditas lites inter hos duos; From a mere glance at these two Incipits it is clear that they are Bale’s Latin translations of the commencement of the corresponding English Tract: For þis uncouþe discencioun þat is bitwixe þes popes semeþ to signyfie þe perillous tyme þat Poul seiþ schulde come in þes laste dayes, cp. T. Arnold, S. E. W. III, 242. In Arnold’s volumes the title of the (English) Tract corresponds to this: De Pontificum romanorum Schismate. Shirley’s supposition, cp. Catal. p. 24, that the Tract De Papa (quoted by Walden, Doctrinale fidei, II c. 49. III, Prol. IV 39, 45) is identical with Bale’s is not correct; for W. wrote, indeed, a Tract with this title; Matthew has printed it, E. W. h. u. (Nro. XXVIII) p. 458—482. Likewise Arnold’s opinion S. E. W. III, 242) that the Latin Vienna Tract De Dissensione Paparum, printed below, is not identical with his English one, the Latin tract being much shorter than the English version, is not correct. Comparing both Tracts we perceive at once that both are parallel versions. The Vienna Tract which I print below is merely a fragment of the english one, being the first chapter of the whole work (which had 8 chapters). This is evident from the marginal gloss in C at the closing of the Tract: non est hic finis, quia deberent esse 8 capitula. The two catalogues of the Wiclifiana in the Vienna codices 4514, fol. 102 ff. and 3933, fol. 195 ascribe, indeed, eight chapters to the present Tract with the Incipit as given below and the Explicit: est in clericis iam perversis. which in this form in both Indices is given. From these few words it is difficult to decide whether the English version printed by Arnold, which likewise contains eight chapters is the same as the work of the two catalogues. I have not been so fortunate as to discover the whole Latin parallel version in any of the Vienna MSS.; I believe, however, that in the English Tract the whole matter of W.’s original work is given. — A short Summary of Contents is given by Vaughan, Tracts and Treat., p. 64—65. As to the inner relation of the Latin to the English version, cp. below note f
b [apostolum, l. 2]: cp. I Tim. 4, 1—2; II Tim. 3, 1—8; I Thess. 5, 1—3 etc. etc.
c [24, l. 3]: v. 11; 24
d [alibi, l. 1]: for instance in the Sermo de Matth. XXIV
e [alibi, l. 2]: im Sermo de Matth. XXIV
---
7 ideo generalem ACα, but in A in mar. is add. ad | ideo ad (ud.) gener. E, but in mar. is add. post E¹
8 more nat. que α | que more nat. que ACE

p. 572:
f [Primo, l. 1]: The English version is no close literal translation, but a free transformation of the Latin matter, as will be seen from the following: and firste it semeþ, þat discencioun of þis popehede is for covetise of worschipe and wynnynge of þis world, þat bi cautele of þe fende is knytted to þis office. Cp. this very passage in Cruciata cap. I note d
g [Et, l. 12]: In the English text this runs so: and so emperour and kyngis, þat synneden in þis dowynge, schulde restore to seculer men þat þei bi foly alyende; ne þe graunt was nouȝt leeful on neiþer on nor þe oþer partye, siþþe hem wanted leeve of Good þe cheif Lord, and bi title of þis office þei holden
---
9 igitur Cα | ergo AE
10 in A is add. below the col.: Quare dissensio est inter papas | in CE is add. in mar.: Prima conclusio
11 causata ACα,E¹ in mar. | tanta E
12 gracie non son. nisi Cα | gracie nisi AE | non sonabat E¹ in mar. nisi
13 addidit A in mar. | addi (ud.) dicit E | om. Cα
14 contencio ACE | condicio α
15 dotaverunt Cα | dotaverant AE
16 in CE is add. in mar.: Secunda conclusio
17 tum Cα | cum (?) AE
18 in CE is add. in mar.: Tercia conclusio

p. 573:
h [renuendus, l. 3]: cp. below Cruciata cap. II p. 591 and with ref. to the following ibidem p. 591
i [demonii, l. 6]: cp. Ps. 91, 6
k [quinto, l. 24]: v. 19
l [exposui, l. 26]: for inst. Trial. 358 ff.
---
19 legi α | et legi ACE
20 affectat Cα | affectaret E | affecta A corr. later into affectaret
21 dominium α | dominia AE | domini C
22 esset ACE | esse α
23 igitur Cα | ergo AE
24 ecclesia Cα | ecclesiam AE
25 in CE is add. in mar.: Quarta conclusio
26 legem ACEα | longe (ud.) E¹ in mar.
27 et ACα | om. E
28 durissimam CEα | diversissimam (?) A
29 igitur Cα | ergo AE
30 in CE is add. in mar.: Quinta conclusio
31 a Cα | om. AE

p. 574:
m [consensu, l. 9]: the English Mendicant Friars are meant here who made the Crusade of Urban against Clement the special subject of their sermons, cp. Walsingham, H. A., II, 72 ff.; Wilkins, Conc. M. Brit. III, 159
n [viis, l. 18]: cp. Cruciata cap. I p. 590; Curia wlt marcas, bursas exhaurit et arcas; Si burse parcas, fuge papas et patriarchas, runs a ludicrous verse known at the time, cp. cod. (Vienna) CCCCXVIII, fol. 181 in the „Curia Christi, modus curie Rome“.
---
32 in E is add. in mar.: Sexta conclusio | om. in C, where all the preceding glosses of this kind are to be found
33 sit Cα | sunt AE
34 servi AEα | secundum C, but in mar. by the texthand servi
35 manifestum ACα | mamanifestum E
36 videtur Cα | est AE
37 in E is add. in mar.: Septima conclusio
38 sit CEα | sic A
39 colleccionibus AE, in C col. is covered with an ink blot, therefore illegible, in α it is added later by another hand into the blanc space
40 viis AE | hiis Cα
41 quod Cα | cum AE
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 01-b: write to `/Users/wilsonpruitt/wyclif/chunks/dissensione-paparum/wyc-dissensione-paparum-01-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-dissensione-paparum-01-b
work_la: De dissensione paparum
work_en: On the Schism of the Popes
volume_slug: dissensione-paparum
editor: Rudolf Buddensieg
year: 1883
pages: "575.1–576.4"
divisions: "cap. 1 (unheaded in print); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [11663456bsb, johnwiclifspole00wyclgoog, johnwiclifspole02wyclgoog, johnwiclifspolem02wycluoft, latinworks29wycl, polemicalworksin02wycl]
check: "253 words; 253 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks29wycl, leaves n204–n205 (printed p. = leaf + 371)"
status: draft
---

# *De dissensione paparum*, chapter 1, part 2: [TITLE]

## ¶1 · 575.1–576.2

> [p. 575] Et ex istis potest octavo⁴² fidelis colligere, quod sicut sathan⁴³ per inieccionem unius ossis venenati intoxicavit clerum et populum, ac iracundos⁴⁴ ad bella et discordias irritavit,⁴⁵ sic per apercionem unius mendacii de⁴⁶ thezauro sue ficticie, quem habet de suis absolucionibus et indulgenciis, totam ecclesiam discrasiat. Nam eius vicarius nescit discernere inter quod⁴⁷ debet credere et sperare. Spem enim debet fidelis habere, quod post dolorem de crimine sit contritus, et post absolucionem presbiteri sit a domino absolutus. Sed nec papa nec peccator debet credere, quod sit simpliciter absolutus, sicut non debet credere, quod sit predestinatus, vel credere, quod ad dampnacionem perpetuam sit prescitus, sed primum debet sperare, quia nisi homo speraret, quod salvabitur, periret excitacio ad merendum, et breviter quecunque virtus viantis et rethe dyaboli ad libere peccandum in tota viante ecclesia panderetur. Videtur enim sathan innuere, quod causa dei de reduccione sue ordinacionis, in qua clerum instituit, cessare⁴⁸ debuit et illud os venenatum, quod est cleri dotacio, sub obtentu absolucionis a pena et a culpa debet defendi. Et sic⁴⁹ more suo, quo temptavit Cristum Matth. quarto, promittit suo vicario mendaciter per talem fictam absolucionem omnia regna mundi. Facile quidem esset ad quecunque regna mittere mendacia tamquam fidem et succedente opportunitate movere suos filios ad mendacem perfidiam prosequendum,⁵⁰ ut si excommunicat quemcunque impedientem suum propositum in ista crucis ereccione, faciliter posset multipliciter suis filiis populum et thezaurum de regno Anglie exhaurire, et sic quecunque [p. 576] regna de manu mundi principum sibi acquirere per simulata mendacia tamquam fidem.⁵¹

[ENGLISH]

## ¶2 · 576.3–576.4

> [p. 576] Explicit epistola missa ad episcopum Nortwicensem propter cruciatam.⁵²

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 575:
o [ficticie, l. 4]: English text: so by on openynge of tresour of his lesyngis
p [solutus, l. 10]: cp. for instance Trial. 356—57
q [quarto, l. 19]: v. 8—9
r [mundi, l. 20]: English text: but as þe fend byhiȝte to Crist falsly al rewmes, so myȝte falsehede walken in purchas of þis lordschipe. The following conclusion of the Tract is very freely translated from the latin. With ref. to the remaining chapters, cp. Arnold, S. E. W. III, 244—266
---
42 in CE is add. in mar.: Octava conclusio
43 sathan CEα | sathanas A
44 iracundos ACα | iracundas E
45 irritavit AEα | irratavit C
46 de Cα | om. AE
47 quod Cα | quod (ud.) A | quid (?) E
48 cessare AEα | cesare C, an s is add. later with pale ink
49 sic Cα | om. AE
50 prosequendum Cα | persequendum AE

p. 576:
s [fidem, l. 2]: cp. Cruciata cap. II p. 596
---
51 here in A is added in mar.: Non est hic finis quia deberent esse octo capitula
52 without an Explicit A | pliᵗ laēp̄ Smias da peipūsco Nortcenwisem ꝑ h̄a Wi ꝑꝑ Tamcircua C i. e. Explicit epistola missa ad episcopum Nortwicensem per Johannem Wiclif propter cruciatam | explicit de dissensione pape Incipit tractatus de oracione et ecclesie purgacione E
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01-a** (pp. 570–574): p. 572 *presumpcio anticristi. Tercio*
- **01-b** (pp. 575–576): p. 576 *cruciatam.*
