# Translation brief: septem-donis 06–09

You translate these 4 chunk(s) of Wyclif's *De septem donis spiritus sancti* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/septem-donis/wyc-septem-donis-06.md chunks/septem-donis/wyc-septem-donis-07.md chunks/septem-donis/wyc-septem-donis-08.md chunks/septem-donis/wyc-septem-donis-09.md` once and fix what it reports.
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

# TRANSLATOR CARD — *De septem donis Spiritus sancti* (Polemical Works I, tract 1)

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

*De septem donis spiritus sancti*, "On the Seven Gifts of the Holy Spirit", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in
Latin* I (Wyclif Society, 1883), tract V, pp. 208–230, from archive.org `latinworks28wycl` (**leaf = page + 119**; p. 208 = n0327).
First printed there. Nine chapters. No English translation is known. Tracts I–IV of the same volume (`chunks/fundatione-sectarum/`,
`ordinatione-fratrum/`, `nova-praevaricantia/`, `triplici-vinculo/`) go before it: same opponents, same words, same renderings.

- **The argument** (Buddensieg, pp. 201–203): I, the seven gifts (Isa. 11:2–3) are needed for a Christian life; II–VIII, each gift is
  defined and the four sects are measured against it: wisdom (II), understanding (III), counsel (IV), might (V), knowledge (VI),
  piety (VII), fear of the Lord (VIII, with the poisoned emperor and the friars' conspiracy against the Duke of Lancaster, p. 227);
  IX, answer to the objection that on these grounds guilds, communities and states should go too.
- ⭐ **The seven gifts, fixed** (Douay, Isa. 11:2–3): *sapiencia* wisdom · *intellectus* **understanding** (the gift; its GLOSSARY row
  governs elsewhere) · *consilium* counsel · *fortitudo* **fortitude** · *sciencia* knowledge · *pietas* **godliness** in the verse,
  **piety** as the gift in the comment (tract 1's ruling; G note once) · *timor domini* the fear of the Lord.
- *consilium* counsel against *preceptum* precept (ch. IV: the counsels of perfection). The definitions repeat those of the *Trialogus*
  (Buddensieg's letters give the pages): ledger rows, `editor`.
- **The date** (p. 204): the end of 1383 or the beginning of 1384, because p. 230 cites *De fundatione sectarum* (*ut patet alibi de
  Fratrum Fundacione*).
- **The colophon** on p. 230 (*Plexitic tustatarc ed temsep snido Spc Sti* = *Explicit tractatus de septem donis Spiritus sancti*, foot
  n. 36) is translated as a last paragraph with a T/R note.
- **Tone:** polemic, by name and with heat. Render its edge; never soften or heighten it, and never endorse it in a note.

**Eight manuscripts** (pp. 204–206): Vienna **A** = 3929, **B** = 3933, **C** = 4527 (its folios stand in the margin), **D** = 3930, **E** = 1337, **H** =
4515; Prague University Library **α** = X. E. 9, **β** = III. G. 11. Raised figures are hands (correctors and glossers). E was copied from A
(Buddensieg, p. 206), so its readings are mostly left out of the foot. The foot abbreviates words to their first letters (*se. su.*):
an order-of-words variant, listed at most.

**The page foot** (in your brief as "apparatus", READ FROM THE PLATE) has two tiers. Letters: Buddensieg's sources and notes,
in English, with the word and line each is keyed to (`a [acute, l. 8]: see Matthew, E. W. h. u. 313`): use them for the
LEDGER (`editor`). Figures: readings, keyed to the raised figure in the Latin (`micius³`): the FIRST reading in an entry is
normally the one printed. *om.* omits; *mar.* margin; *ud.* underdotted. His abbreviations: *E. W. h. u.* = Matthew's *English
Works of Wyclif hitherto unprinted* (1880); *S. E. W.* = Arnold's *Select English Works*; *Trial.* = Lechler's *Trialogus*
(1869) with its *Supplementum*; *Fasc. Ziz.* = Shirley. Figures in the Latin stay in the Latin; never carry them into the English.

**Variants: list, don't note.** A variant that does not change the English goes in the Transcription notes' list only
(selected: this apparatus records every slip); a **T** note only where a reading changes or sharpens the sense. **The printed
text governs**: `(italics in brackets)` are Buddensieg's own conjectures (say so in a T note where one matters).
**No side-notes:** this edition prints none; its English summary (pp. 201–203) is the editor's, not reproduced; it may be cited as his
construal ("Buddensieg's summary").
⚠ **Canon-law citations name the chapter by its incipit**: italicise it as a title.

## Settled in this tract, wave by wave

   Wave lines (added by coord.py):
   **Wave 1 (01–05):** the gifts as fixed above; *fortis* strong beside *fortitudo* fortitude; *clemencia* clemency; *noticia* knowledge (*sciencie* in the plural sciences); *gravedo* gravity of sin, heaviness of hearts; *carneus* (pleasures) fleshly; *universitates* totalities; emendations, each with its T note: 209.4 *dirivatum*, 216.8 *consuleret*, 219.6 *avis*.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against two scans' OCR and a fresh Tesseract reading; residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/septem-donis/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/septem-donis/raw/leaves/nLEAF.jpg`,
  LEAF = page + 119 padded to four digits: p. 208 = `n0327.jpg`). **The editor's printed text governs** (as for the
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
   *ordo* order · *fratres* friars / brethren (CONTEXTUAL; C note) · *pseudofratres* false friars (its row;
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
  pass memory off as verified. Id `QE<chunk>-<n>` (`QE01-1`; ⚠ `QE`: `Q` alone is *De fundatione sectarum*, and `F` is *De blasphemia*, `A` is *De apostasia*, `B` *De civ. dom.* III, `D` the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*, `L` *De civ. dom.* I, `O` *De off. reg.*), cited
  in the note: "(LEDGER QE01-1)". Give canon law in modern form (C. 23 q. 7 c. 1) and say the form is ours.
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
2. `.venv/bin/python scripts/w3/lint.py chunks/septem-donis/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 872 rows these chunks use; the full file is GLOSSARY.md)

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
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. Ruled 2026-09-28 (11 sites). |
| suffragari | to aid by intercession | The verb of *suffragia*. Ruled 2026-09-28 (2 sites). Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. Ruled 2026-10-01 (≈22 sites in *De ecclesia*; first *Eccl.* 10.12). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). Ruled 2026-10-02 (*Eccl.* 55.16). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| hostia; hostia consecrata | host; consecrated host | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.22). |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.3). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 177.3–9). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |
| proditorius seductor | traitorous seducer | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 223.25). |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
| dominacio | exercise of lordship | Kept apart from *dominium*. Ruled 2026-09-28 (6 sites). |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Ruled 2026-09-28 (22 sites). Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| magnates | magnates | Ruled 2026-09-28. |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| dotacio | endowment | |
| temporalia | temporal goods | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| patronus | patron | Of a benefice. Ruled 2026-09-28 (coordinator, delegated) (13 sites). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). Ruled 2026-09-28 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| commercium; commercari | trade; to trade | Ruled 2026-09-28 (21 sites). |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 4.2). |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| claustrales | cloisterers | Ruled 2026-09-28 (20 sites). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). Ruled 2026-10-02 (*Eccl.* 215.4). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum creatum | created divine law | against the law eternal in God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| signanter | pointedly | as earlier chunks; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| practizare | to put into practice | Ruled 2026-09-28 (coordinator, delegated) (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| metaphisica | metaphysics | *Inter omnes metaphisicas* → "among all the metaphysics": he counts the doctrine of the church as one (T. p. 368). Pilot. |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. Ruled 2026-09-28 (41 sites). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. Ruled 2026-10-01 (*Eccl.* 21.27). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| viacio | wayfaring | The state of the *viator*. Ruled 2026-10-02 (42.30). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| penaliter | in hardship | The adverb of *penalitas*. Ruled 2026-10-02 (76.29, 76.34). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). Ruled 2026-10-02 (*Eccl.* 104.23 ff., 107.23). |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. Ruled 2026-10-02 (149.29, 152.8). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| novelli | the newer [doctors] | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 13.7). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 16–17). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| paralogismus | paralogism | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| universitas creaturarum | the totality of creatures | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37). |
| intransitive | intransitively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 45.28). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| ampliativus | ampliative | Beside *ampliacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 57.29). |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). Ruled 2026-11-28 (coordinator, *Off. reg.* wave 6). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| Donum | the Gift | The Holy Spirit. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.21). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| deduccio | deduction | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.21). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| analogicari | be said analogically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 131.27). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| complexio | complexion | The mixture of qualities. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137–138). |
| materia proxima / remota | proximate / remote matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137.1). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 142.10). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 151.17). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| filiacio | sonship | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 154–155). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.1). |
| transsubstanciacio | transubstantiation | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.10). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 197.1–7). |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 196.18). |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.14). |
| proporcio racionalis | rational proportion | The mathematical ratio. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 207.7). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 214). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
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
| sentire (an opinion: sensit quod) | hold | Of a doctor's or church's opinion; the "perceive" row is the sacrament sensed. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 30.30, 31.18). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 78.10, 79.10–12, 85.27). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| analogum | analogous term | Beside *analogicari*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 118.25). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| utrobique | on both sides | In citation formulae and argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 148.21). CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.9). |
| ponderacio | weighing | Beside *ponderositas* "heaviness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.17). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| qualitas prima | first quality | Hot, cold, wet, dry. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 197.24). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| qualitas secunda | second quality | Beside *qualitas prima*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 236.11). |
| infinicies | infinitely many times | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 237.10). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 257–258). |
| punctale (noun) | punctual | A point-like thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 253.10). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
| punctalitas | punctuality | Beside *punctale*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 269.25). |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| cautela | wile (CONTEXTUAL: "safeguard" where it is a defence against evil, *Blasph.* 173.6 *triplex cautela contra istud demonium*) | Not "caution"; *cautela diaboli*, the devil's wile. Ruled 2026-09-28 (8 sites); CONTEXTUAL added 2026-12-25 (coordinator). |
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| illabi | to flow into | Ruled 2026-09-28. |
| vecors; vecorditer; vecordia | faint-hearted; faint-heartedly; faint-heartedness | The medieval sense, not classical "senseless". Ruled 2026-09-28 (5 sites). |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| provocacio | provocation (appeal) | the canonists' synonym for appeal, set beside attestaciones and appellaciones. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| portancitas | burden-bearing | non-classical; the ass and camel figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| viacio | wayfaring | noun of viare (Christ's wayfaring); tagged g:viator. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| practica / praxis | practice | against contemplacio / speculacio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| multatus | the one fined | participle of the ruled multacio, fine. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| ingenuitas / ingenuus | freeborn dignity / freeborn | the dignity of free birth, kept apart from nobilitas (nobility) and generositas (high birth). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| filii populi | sons of the people | children born out of wedlock in English law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| mediamen | means | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| occidui (nos) | we westerners | the Latin church against the Greeks. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| periculositas | perilousness | paired with the onustas row (burden). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| completivus | completive | the law of Christ completive of all laws. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| conclusionaliter | by way of conclusion | registrum formula. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| tenentes (imperatoris) | tenants | those who hold of the emperor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| timor filialis | filial fear | the son's fear against servile fear. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| defensores | defenders | the second estate beside the ruled seculares domini. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| prodicio | treason | the noun beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| proditorie | traitorously | the adverb beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| sciencie lucrative | the lucrative sciences | the two laws against theology; recurs in Wyclif. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| signare (logical) | designate | naming the subject of an argument. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| claustraliter | in the cloister | adverb of claustrales. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| taciturnitas | silence | silence as a species of consent, the canonists' maxim. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| ordo (of a sentence) | order | the judicial order of the canon's triad; not the clerical order. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| cauterium / cauterisare | cautery / cauterize | excommunication as the last medicine. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| intoxicare | poison | of the church infected by the excommunicate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| patronatus | patronage | the thing held, beside ius patronatus (right of patronage). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| conventiculum | conventicle | the houses of the orders; not pejorative here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| febricitans | a man in fever | the sick judge of food, applied to the clergy's judgement of its endowment. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| professio | profession | the vow of an order, recurring through the book. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| religio communis | the common religion | Christ's religion against the private religions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| sciencia experimentalis | experimental science | the editor ties it to the charge of sorcery. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| confessus (noun) | penitent | the one who confesses to the friar. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| expergefacere | awaken | the accidents awaken the soul to consider the sign. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| millenarius (sextus millenarius) | millennium (the sixth millennium) | Augustine's reckoning of the thousand years; recurs through ch. 6–7. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| oracio dominica | the Lord's prayer | fixed phrase. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| globus (corporum) | mass | of things, per the globus row's note; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| appetitus (proprius) | appetite | the natural appetite of a separable form for its own being. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| materiatum | what is made of matter | the effect of the material cause. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| percuntacio | question | Arnulf's five questions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| suffragium (spirituale) | spiritual suffrage | the church's suffragia, not the aid of the suffragium row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| signum patens | open seal | sub signo patente sui capitanei: the head of the order's sealed answer, as letters patent; kept apart from the signum row (sign). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| onus ecclesie | burden of the church | the added rites and offices; beside the onustas row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| signum (tercium) | stage | in tercio signo, the third stage of the sects' teaching; kept apart from signum sign. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| ordo (a religious order, or the order of the church) | order | the existing ordo rows are the order of a sentence, ordo generalis / privatus, per accidens, cesareus; the plain religious sense recurs through Book III and has no row. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| experimentatores | those who try them | those who make trial of the private orders; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| vecorditer | faint-heartedly | of cloisterers withdrawing from the fight. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| theosebia | theosebia (Latin kept; the worship of God in the note) | Greek θεοσέβεια, kept as Wyclif writes it. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| pericio | trial | uncommon; Latin doubt in the note. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| status innocencie | the state of innocence | recurring; untagged. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| claustralis (singular noun) | cloisterer | beside the claustrales row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| status ingenuus | the freeborn state | tagged under ingenuus. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| laboricium | labour | Paul's handiwork; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| praxis | practice | the active pursuit against contemplation. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| canonisacio | canonization | the noun beside the canonizare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| curiositas superflua | superfluous curiosity | the civil lord's venial sin. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| defecare | refine | charity cleared of its dregs in purgatory. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| terminus magistralis | a term used in the masters' way | a school term. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| occupator | occupier | agent noun of the occupare row; tagged there. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| practisare | practise | regula humilitatis docta et practisata; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| intensio | intension | the degree of a quality, beside intendi be intensified. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| philosophi morales | the moral philosophers | here the civil jurists. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| contractus | contract | the agreement joining two givings. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| precium | price | the price of buying and of redemption. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pro modo | for the present | modo, now; not by measure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| suffragium (venale) | vote | Augustine's polity; not the suffrage or aid rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| magistratus | magistrates | Augustine's two laws. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| hostia (pro peccato) | victim | not the eucharistic host row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| tradicio sathane | delivering to Satan | 1 Cor. 5:5; kept apart from the tradicio rows (appointment, handing-on, traditions). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| indisponere | indispose | civil lordship unfits the cleric for the offices of Jer. 1:10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| suffragatores | supporters | Augustine; not the suffragium rows. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| socius (cuius est socius) | fellow | the socii row is Wyclif's colleagues in the schools. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| patrocinium | protection | Hugh's protection owed by the royal power in return for service. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| apostemare | fester (over) | the verb of the apostema row (abscess). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| omnivolens | all-willing | beside omnipotens, omnisciens. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| conventuales | conventuals | against exclaustrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| communitas (bonorum) | community | the twofold community of the church's goods. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| gravedo (peccati) | gravity | with gravis graver; of a person (24-m 558.37) weightier, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| peccatum culpe | sin of fault | the sin as fault against the penalty (cf. malum culpe). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| privacio | privation | scholastic term; carencia stays lack. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| convertibilitas | convertibility | against priority quoad causam. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccabilitas | peccability | beside the pronitas row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccatum nature | the sin of nature | against the first man's personal sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccata personalia | personal sins | added to original sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| indisposicio quintuplex | fivefold unfitness | under the indisposicio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iusticia creata / increata | created / uncreated justice | equivocal pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| caritas momentanea / gracia momentanea / iniquitas momentanea | momentary charity / grace / iniquity | the foreknown's state, beside gracia secundum presentem iusticiam. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| pura creatura | a mere creature | beside purus homo mere man. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| signum (pro signo dato) | instant | the schools' signum naturae; against the signum row (sign). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| esse effectuale | effectual being | pair of the esse intelligibile row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| executores (testamenti) | executors | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| militantes | the militant (the church militant) | beside the ecclesia militans row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| superedificare | build upon | Douay's verb; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| suffragator | intercessor | the one who aids by intercession (verb row suffragari); the suffragatores row (supporters) is Augustine's political sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| vecorditer | in cowardice | keeping silent about the truth; classically senselessly. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| practisare | reckon with | literally put into practice; C note. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| logica baptiste / logica divina | the logic of the Baptist / the divine logic | Wyclif's name for tropical predication: John denies he is Elias in person, Christ grants he is Elias in figure. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| regularius | more by rule | comparative of regulariter (as a rule). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| indisponere (se) | make oneself unfit | the vicar of Christ limed in the devil's net. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| servicior | more serving | the comparative of service against the comparatives of rank. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| multiplicacior | more manifold | the more double. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| servitus (deo) | servitude | the secular lord's principal service owed to God. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| superintendens | superintendent | the bishop as overseer (episkopos). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| consensus sextuplex | the six kinds of consent | beside consensus quintuplex. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| patencia | plainness | the plainness of the danger; A potenciam. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| confessor | confessor | friars as confessors of lords and kings; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| religio simplex cristiana | the simple Christian religion | Christ's religion without the orders' additions; beside religio communis and religio primeva. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| conventiculares | men of conventicles | beside the conventiculum row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 22, proposed by the translator). |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| exhorbitare a | stray from | as in De blasphemia 73.2; no row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| patronus (of an order) | patron | the founder whom the order follows; third sense beside the benefice and the saint. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| speculatores (discreti) | observers | those who reckon the friars' cost; not the bishop as watchman. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| novelle secte | the newer sects | under the novelli row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| obsequium (deo) | service | John 16:2, Douay; a third English beside duty and obeisance, G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| patria (of a limiter) | district | not homeland; contracta has the same English. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| analogice | analogically | adverb beside analogicari; T note on the reading by antonomasia. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| pietas (against Douay godliness) | piety | the comment turns on what is owed to a mother; G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| signum claustrale | sign of the cloister | feigned perceptible sign beside the dress. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| appetere | crave | kept apart from affectare desire. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| ut est bona | as it is good | the measure of ordered love. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| intencio communis | common intention | the common concept; no bare intencio row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| curiositas (sciencie) | curiosity | beside the curiositas superflua row; no bare row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| subintrare | enter in | of statutes and of the sects; one word for the echo. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| moraliter | morally | no row but the pair iuste moraliter; untagged. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| occisor | killer | agent noun of the ruled occisio (killing); interemptor is slayer. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| facinorosus | criminal | adjective beside facinus (misdeed), which gives no English adjective; untagged. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| frivolus | frivolous | the standing epithet of the friars' rule. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| culpabilis | blameworthy | kept apart from culpa fault. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| integrare; integritas (ecclesie) | make whole; wholeness | the three-part church. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| globus | band | Derogatory collective (*globus reprobus*, *globos claustralium*). Ruled 2026-09-28 (coordinator, delegated) (2 sites). Of things (*globus temporalium*): "mass", untagged with a note (2026-10-02). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). Ruled 2026-09-28 (8 sites). |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| falsarius | falsifier | The opponent's epithet. Ruled 2026-10-02 (*Eccl.* 17, 414.6). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| responsalis | the respondent | Ruled 2026-10-02 (*Eccl.* 19, 445.24). |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). Ruled 2026-10-02 (*Eccl.* 19, 445.23). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| indisposicio | unfitness | Noun of *indispositus*. Ruled 2026-10-02 (*Eccl.* 19). |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. Ruled 2026-10-02 (*Eccl.* 19, 463.15). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| rectiloqui | those who speak correctly | Ruled 2026-10-02 (*Eccl.* 19, 468.15). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. Ruled 2026-10-02 (*Eccl.* 21, 498.31). |
| signaculum | seal | Ruled 2026-10-02 (*Eccl.* 21, 500.21). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| perfeccio secunda (mundi) | second perfection | Ruled 2026-10-02 (*Eccl.* 22). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | Ruled 2026-10-02 (*Eccl.* 22). |
| obsequium | CONTEXTUAL: duty / obeisance | "Obeisance" where it is homage paid to a lord (*Incarn.* 35.2, beside *omagium*), with a **C** note; ruled 2026-10-22 (coordinator, delegated). For the dead, "duty": Kept apart from *servicium* "service", *officium* "office". Ruled 2026-10-02 (*Eccl.* 22). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| copia / habundancia | plenty / abundance | Ruled 2026-10-02 (*Eccl.* 23, 553.15, 555.20). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 265.20). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-c, 11-d). |
| cultus Dei | worship of God | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-d). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 280.20). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.28, 331.12). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| patronus (a saint) | patron | A second sense beside the benefice row; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.17–19). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| provisio (papal) | provision | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* ch. 12). |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.31). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| specularis prudencia | the prudence of a watchman | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| ingeniacio | wit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 394). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.28). |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 403.25). |
| sentire (the sacrament, the body) | perceive | "sense". As *sensibilis* "perceptible". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.10, 1.17). |
| pictacia | patchwork | BCD *pictancia*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 150.15). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| sectivagus | sect-roving | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 266.5). |
| salubriter | wholesomely | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 285.22). |
| melioracio | betterment | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 293.13). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| septipedalis; septipedalitas | seven feet long; seven-foot length | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 301.7, 302.1). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 340.1–25). |
| signum materiale | material sign | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 49.13). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 06: write to `/Users/wilsonpruitt/wyclif/chunks/septem-donis/wyc-septem-donis-06.md`

### Scaffold

````markdown
---
chunk_id: wyc-septem-donis-06
work_la: De septem donis spiritus sancti
work_en: On the Seven Gifts of the Holy Spirit
volume_slug: septem-donis
editor: Rudolf Buddensieg
year: 1883
pages: "220.4–223.7"
divisions: "cap. 6 (heading 'CAP. VI. 1' at 220.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "570 words; 557 confirmed by Fordham or the vote; 12 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n339–n342 (printed p. = leaf − 119)"
status: draft
---

# *De septem donis Spiritus sancti*, chapter 6: [TITLE]

## ¶1 · 220.4–220.8

> [p. 220] Quintum vero donum sancti spiritus est donum sciencie.² Cum enim secundum philosophos sciencia est noticia conclusionum, sive speculativa sive practica, ex sapiencia et intellectu tamquam principiis deductarum,³ patet, quod spiritus sanctus ecclesie sue deficeret, nisi sibi de tali sciencia provideret.

[ENGLISH]

## ¶2 · 220.9–220.11

> [p. 220] Debet autem fidelis cognoscere, qua arte sua proximo suo secundum caritatem proficeret, et ista⁴ mensura doni sciencie, que sit conclusio practica operandi, est necessaria⁵ viatori.

[ENGLISH]

## ¶3 · 220.12–220.17

> [p. 220] Ex fide quidem⁶ capimus, quod tota viacio momentanea nostra est⁷ propter beatitudinem acquirendam, ideo necessarium est nobis breve tempus nostrum redimere et conclusiones tales, de quanto ad beatitudinem proficiunt, secundum hoc donum spiritus sancti addiscere. Et hoc foret scire,⁸ quomodo possumus in caritate dei et proximi habundare.

[ENGLISH]

## ¶4 · 220.18–221.6

> [p. 220] Et patet, quantum in⁹ isto dono sciencie ordines novelli degenerant, cum intendunt precipue illi praxi, secundum quam in dotacione et aliis temporalibus poterint¹⁰ habundare, ut monachi dicuntur artibus humanis, iuri civili atque canonico patenter vel private intendere. [p. 221] Cuius causa videtur, quia ipsa est¹¹ sciencia lucrativa, et cupido temporalium ex malicia consequente¹² hoc exigit, quod,¹³ de quanto magis imbibitur, de tanto dyabolus magis¹⁴ provocat, ut¹⁵ ardencius¹⁶ multitudo temporalium appetatur, quia viator exhorbitans ex continuacione devii¹⁷ necessario continue a rectitudine itineris plus declinat.

[ENGLISH]

## ¶5 · 221.7–221.9

> [p. 221] Consideret ergo viator prudenter, quomodo dotacio et ista temporalium possessio a statu innocencie deviant,¹⁸ et a statu, quem Cristus elegerat¹⁹ cum suis apostolis.

[ENGLISH]

## ¶6 · 221.10–222.2

> [p. 221] Ideo necesse est, quod status istarum religionum, que²⁰ sic in temporalibus immerguntur, de quanto plus biberint, de tanto plus siciant habere temporalia.²¹ Cuius racio est secundum philosophos, quod anima humana naturaliter appetens beatitudinem et sic deum, non habet istud analogum boni simpliciter executum. Ideo cum caret hoc bono animi,²² naturaliter appetit magis bonum, et cum per²³ appetitum temporalium sic indisponitur, appetit impossibiliter in istis temporalibus saciari. Ideo si per impossibile infinitos mundos posset acquirere,²⁴ adhuc bona appeteret²⁵ ampliora, quia deficit anime summum bonum, in quo solo²⁶ anima disposita naturaliter quietatur. Et hoc²⁷ videtur psalmista sentire Psal. 16:²⁸ ego autem in iusticia apparebo,²⁹ saciabor, cum apparuerit gloria [p. 222] tua,³⁰ et Augustinus libro Confessionum:³¹ fecisti nos, domine, ad te, et inquietum est cor nostrum, donec requiescat in te.

[ENGLISH]

## ¶7 · 222.3–222.13

> [p. 222] Et in isto devio humanarum tradicionum hii ordines novi exhorbitant a religione domini nostri³² Iesu Cristi. Unde fratres dicuntur infinitum³³ sitire numerum³⁴ sociorum et³⁵ temporalium, cum quibus globus huiusmodi sustentetur. Et hinc dicuntur vendere sermones suos frivolos, literas fraternitatum, suffragia oracionum et huiusmodi, cum quibus dyabolus³⁶ docet eos³⁷ cum fidelibus commercari.³⁸ Nec dubium, quin sicut³⁹ habent sciencias se ipsos secundum suos⁴⁰ ordines perornandi, sic⁴¹ habent vocatas sciencias temporalia ab egenis fidelibus⁴² perquirendi. Sed indubie illa sciencia non est habitus, qui graciose⁴³ a sancto spiritu est infusus.

[ENGLISH]

## ¶8 · 222.14–222.17

> [p. 222] Sicut ergo trinitas posuit cuncta sua opera in mensura, numero et pondere, sic ponit⁴⁴ et totam noticiam, quam graciose⁴⁵ tribuit viatori. Quid ergo profecissent⁴⁶ antiquis patribus conclusiones huiusmodi in ecclesia primitiva?

[ENGLISH]

## ¶9 · 222.18–222.21

> [p. 222] Et⁴⁷ idem videtur de⁴⁸ deviis in grammatica,⁴⁹ in logica et metaphysica, et in⁵⁰ aliis scienciis, in quibus moderni⁵¹ exhorbitant a via ad beatitudinem,⁵² que tamen beatitudo foret finis,⁵³ qui omnia media ad ipsum⁵⁴ tendencia mensuraret.

[ENGLISH]

## ¶10 · 222.22–223.7

> [p. 222] Et illud donum sciencie propter peccata et alias curiositates [p. 223] humanas rarenter acquiritur.⁵⁵ Et hoc est signum evidens, quod spiritus sanctus in viatoribus parum illabitur. Que, rogo, necessitas occupandi⁵⁶ tempus et ingenium humanum, ut homo sciat fratrem succingere⁵⁷ et in aliis pictaciis, quas vane religiones nove⁵⁸ invenerant, se ipsum vel socium perornare? Revera sicut corpora per tradiciones huiusmodi deturpantur, sic mentes per istas vocatas sciencias amplius viciantur. Et ex isto errore nigromancia,⁵⁹ philomancia⁶⁰ et alie artes dyaboli prodierunt.⁶¹

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 222: *a* (print = bt (coordinator, plate 2026-12-29)) [BT-ONLY]
- **Omitted per §3.5 / kept in the English** (margin matter): reference h Ps. 17, (221.21).
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 220:
i [corporali, l. 1]: From the above may be inferred, the that Crusade to Flanders (1383) has neither begun, nor is at the time of writing thought of.
CAP. VI.
a [deductarum, l. 7]: cp. a similar definition of the sciencia Trial. 129
---
56 sunt A,B¹ in mar., β¹ has corr. it into the text | om. BCDHαβ
CAP. VI.
1 the number of the chap. not given in ACDHαβ | sextum B
2 in C is add. above the chap.: Donum sciencie in β in mar.: Sciencia
3 deductarum ABCDHβ | deducta α (after a there is an erasure)
4 ista C (the s is corr. above ita) | ita Aα | illa BDβ | igitur H
5 on necessaria, tanea (of momentanea l. 12 above) and bre (of breve l. 14 above) there is in H an big ink blot
6 quidem ABCHαβ | quippe D
7 est ABCHαβ | necessaria est D
8 scire ACDHαβ, B¹ in mar. | om. B
9 in ABCDHβ,α² corr. into the text | de (ud.) α
10 poterint CDHα | poterit A | potuerit B | poterunt (? potuerunt) β

p. 221:
b [16, l. 20]: Ps. 17, 15
---
11 est is in H crossed out by strokes (H¹)
12 cons. ABCDHαβ,E² in mar. | om. E
13 quod CDHαβ | et AB | in C in mar.: Roma
14 magis ABCDαβ | plus H
15 ut ABCDHβ | vel (corr. by α¹) α
16 ardencius ABCHβ | candencius DC¹,α, but above the a an r by α¹
17 devii BCHβ,α² in mar. | devii deum A (E: devii deum [deum ud.]) | deum α | devij D
18 deviant Cα | deviat ABDHβ
19 elegerat ABCDHβ | elegererat α
20 que ABCDHα | qui β
21 in C is add. in mar.: Roma
22 animi ABCαβ | tamen D | cum H
23 per in C corr. into the text
24 posset acquirere BCDαβ | infinitos mundos (cr. out) possit acquirere H | acquireret A,E here ret is erased, and in mar. posset is supplied by E²
25 appeteret BCDHαβ | appetet AE
26 solo B | sola ACDHαβ
27 hoc ABCDHβ | hoc modo α
28 in H is added: 16 quere verte duo folia post; here ends fol. 207ᵇ; on 208ᵃ a new hand begins a new Tract, Incip.: Utrum potestas clavium ecclesie extendit etc., Explicit at the end of fol. 209ᵇ: accusacio sui ipsius aput post duo folia verte, then follows on fol. 210ᵃ the remainder of the present Tract: ego autem etc.
29 app. ABCDαβ | tua app. H

p. 222:
c [Confessionum, l. 1]: Augustinus, Confess. lib. I, 1
d [oracionum, l. 8]: as to this, cp. above De tripl. Vinc. Am. p. 193; also p. 143; 35; again Trial. 349 ff.
---
30 tua ABCDαβ | om. H
31 confessionum ACDHαβ | confessionis B
32 nostri ACDHαβ | om. B
33 inf. ABCDαβ | in inf. H
34 numerum ABCDHβ,α² in mar. | om. α
35 et BCDHαβ | om. A
36 dyabolus ABCDαβ,H¹ in mar. | om. H
37 eos ABCHαβ | nos (ud.) eos D
38 commercari ACDHαβ | quietari B
39 sicut ABCDHβ | sic α, α¹ has added ut
40 suos ABCHαβ | om. D
41 per sic BCHαβ | per et sic D | perornande sic AE
42 fidelibus ACDHαβ | om. B
43 graciose ABCDHα | gloriose β
44 ponit ABCDHα | posuit β
45 gr. in α a corr. word (by α¹)
46 profecissent BCDHαβ | profecisset A
47 et ABCDHα, corr. into the text by β¹ | sed β
48 de ACHαβ,B¹ in mar. | om. BD
49 grammatica ABCDHβ | gramaca (compend. om.) α
50 in ACDHαβ | om. B
51 moderni ABDHαβ | mordeni C
52 beatitudinem BCH | habitudinem ADαβ
53 fi. in α a corr. word
54 ipsum BCDα | ipsam (?) AHβ

p. 223:
CAP. VII.
a [deo, l. 10]: cp. another definition of pietas Trial. 186.
b [prius, l. 16]: cp. above cap. VI conclusion; cap. I conclusion (p. 209)
---
55 in A (E) is add. below the col.: Donum sciencie propter peccata raro acquiritur A¹ (E¹)
56 occ. ACDHαβ | foret occ. B
57 succ. ACDHαβ | suum succ. B
58 nove BCDHαβ,E² a.R. | non AE
59 nigromancia ABCHαβ | nigromantici D
60 philomancia ABCHαβ | philomantici D
61 prodierunt ABDHαβ | perdierunt C
CAP. VII.
1 the number of the chap. not given in ACDHαβ | Capᵐ septimum B
2 sa. sp. ACDαβ | sp. sa. BH
3 subd. in β a corr. word (β¹)
4 in C | om. ABDHαβ
5 in C is add. in mar.: Theosebia, Eusebia, above the chap.: Pietas | in β in mar.: Pietas | in A (E) above the col.: Quid sit theosebia et eusebia A¹ (E¹)
6 theos. in α a corr. word
7 car. trib. CDHαβ | trib. c. A | trib. car. tribuit B
8 car. dil. ABCHαβ | dil. car. D
9 ipsa ACDHαβ | om. B
10 homini BCD | hominum AHαβ
11 vanas ABCDHβ,α² in mar. | bonas α
12 donum ABCDHβ,α² in mar. | om. α.
13 do. pi. ACHαβ | pi. do. BD
14 alios ABCDHα | aliquos β
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 07: write to `/Users/wilsonpruitt/wyclif/chunks/septem-donis/wyc-septem-donis-07.md`

### Scaffold

````markdown
---
chunk_id: wyc-septem-donis-07
work_la: De septem donis spiritus sancti
work_en: On the Seven Gifts of the Holy Spirit
volume_slug: septem-donis
editor: Rudolf Buddensieg
year: 1883
pages: "223.8–225.20"
divisions: "cap. 7 (heading 'CAP. VII. 1' at 223.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "481 words; 477 confirmed by Fordham or the vote; 3 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n342–n344 (printed p. = leaf − 119)"
status: draft
---

# *De septem donis Spiritus sancti*, chapter 7: [TITLE]

## ¶1 · 223.8–223.16

> [p. 223] Sextum donum sancti spiritus² vocatur pietas, que subdividitur³ in theosebiam et in⁴ eusebiam.⁵ Theosebia⁶ autem dicitur donum sancti spiritus, quo homo caritative tribuit⁷ cultum deo, eusebia autem dicitur obsequium, quo homo caritative diligit⁸ proximum sicut debet. Et istud donum pietatis signanter consequitur ad donum sciencie, cum sciencia debeat pietate huiusmodi mensurari. Nullam quidam scienciam debemus addiscere vel curare, nisi ipsa⁹ profecerit ad pietatem homini¹⁰ acquirendam. Ideo debemus vanas¹¹ sciencias, quas prius didicimus, suspendere vel curtare.

[ENGLISH]

## ¶2 · 223.17–224.4

> [p. 223] Et istud donum¹² pietatis¹³ movet alios¹⁴ niti reducere ordines [p. 224] istos novellos ad¹⁵ puram sectam domini Iesu Cristi, quia ista pietas sonaret in amorem eorum et fidelium, quos fatigant. Sed sicut ordo donorum spiritus sancti iuxta dicta superius transformatur, sic et donum pietatis, cum impietas vocatur pietas et e contra.

[ENGLISH]

## ¶3 · 224.5–224.8

> [p. 224] Nunc enim vocatur pietas tribuere temporalia conviventi,¹⁶ licet ipsa sibi noceant et ecclesie militanti, ac¹⁷ si diceretur, quod pietas magna est tribuere furioso¹⁸ acutum gladium et febricitanti potum calidum.

[ENGLISH]

## ¶4 · 224.9–224.13

> [p. 224] Et in ista pietate fratres laborant, cum volunt ordinem suum, in quo a religione Cristi¹⁹ degenerant, dilatare. Ideo quidquid persona talis ordinis fecerit, dum in laudem vel proprium lucrum sonuerit, factum²⁰ illius persone tribuunt²¹ toti ordini, et si²² sonet²³ in vituperium, e contrario.²⁴

[ENGLISH]

## ¶5 · 224.14–224.19

> [p. 224] Unde dubitatur²⁵ communiter, quid²⁶ in puncto proposito²⁷ sit²⁸ tenendum. Et dicunt quidam, quod sicut deus ex quolibet facto laudabili persone private principaliter²⁹ est laudandus, sic ex quolibet culpabili facto³⁰ persone private istorum ordinum ordo integer est culpandus, et specialiter, si ordo ille privatus sit causa vel consenciens illi facinori perpetrato.³¹

[ENGLISH]

## ¶6 · 224.20–224.24

> [p. 224] Sed contra illud quidam obiciunt, quod per idem quecunque persona peccaverit, puniri debet tota religio cristiana. Sed quid iniquius, cum deus, qui est prima³² iusticia, contradicit faciendo unumquemque portare onus proprium, quia aliter iustus propter dyabolum puniretur.

[ENGLISH]

## ¶7 · 224.25–225.5

> [p. 224] Hic³³ dicunt quidam, quod isti ordines, non fundati in domino, debent participare adiutorio ecclesie propter culpam unius persone, cum³⁴ tota ecclesia debet niti totum ordinem illum ad [p. 225] puram religionem Cristi reducere. Nam religio Cristi docet bonum pro malo reddere. Igitur cum totus dictus novellus ordo consentit privato facinori, quia error peccati communicatur toti ordini, religio Cristi exigit propter pietatem ad deum et totam suam ecclesiam,³⁵ quod error tocius novi ordinis corrigatur.

[ENGLISH]

## ¶8 · 225.6–225.9

> [p. 225] Ideo sicut percuciens proximum suum³⁶ cum pugno non solum est in pugno ex pietate domini puniendus, sed bonum penalis³⁷ iusticie debet ad totum hominem dilatari, sic videtur in maliciis istorum ordinum.

[ENGLISH]

## ¶9 · 225.10–225.20

> [p. 225] Et quantum³⁸ ad racionem in contrarium, dicitur, quod omnes isti novi ordines sunt participes in errore. Sed secus est de filiis dei predestinatis ad gloriam et de filiis dyaboli prescitis ad penam. Utrobique³⁹ tamen est pietas exercenda, quia, nisi foret pietas in istis novis ordinibus in claustris, consentirem, quod⁴⁰ propter culpam unius persone foret totum conventiculum dissolutum. Sed illa dissolucio proficeret cuilibet persone illorum⁴¹ ordinum et toti ecclesie militanti; non tamen consencio, nisi habuero revelacionem divinam, quod persona aliqua occidatur. Sed ad illud, quod⁴² sonat in utilitatem⁴³ cuiuslibet illarum⁴⁴ et tocius ecclesie, potest catholicus securus operari.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 224: *ad* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 223:
CAP. VII.
a [deo, l. 10]: cp. another definition of pietas Trial. 186.
b [prius, l. 16]: cp. above cap. VI conclusion; cap. I conclusion (p. 209)
---
55 in A (E) is add. below the col.: Donum sciencie propter peccata raro acquiritur A¹ (E¹)
56 occ. ACDHαβ | foret occ. B
57 succ. ACDHαβ | suum succ. B
58 nove BCDHαβ,E² a.R. | non AE
59 nigromancia ABCHαβ | nigromantici D
60 philomancia ABCHαβ | philomantici D
61 prodierunt ABDHαβ | perdierunt C
CAP. VII.
1 the number of the chap. not given in ACDHαβ | Capᵐ septimum B
2 sa. sp. ACDαβ | sp. sa. BH
3 subd. in β a corr. word (β¹)
4 in C | om. ABDHαβ
5 in C is add. in mar.: Theosebia, Eusebia, above the chap.: Pietas | in β in mar.: Pietas | in A (E) above the col.: Quid sit theosebia et eusebia A¹ (E¹)
6 theos. in α a corr. word
7 car. trib. CDHαβ | trib. c. A | trib. car. tribuit B
8 car. dil. ABCHαβ | dil. car. D
9 ipsa ACDHαβ | om. B
10 homini BCD | hominum AHαβ
11 vanas ABCDHβ,α² in mar. | bonas α
12 donum ABCDHβ,α² in mar. | om. α.
13 do. pi. ACHαβ | pi. do. BD
14 alios ABCDHα | aliquos β

p. 224:
---
15 ad ABCDαβ | reducere ad H
16 conviventi CDHαβ | convincenti AB, β¹ corr. from conviventi
17 ac BCDHαβ | et A
18 fur. ABCDHβ | virtuoso (cr. out) fur. α
19 r. Cr. ABCDαβ | Cr. r. H
20 factum BCDHβ | fratrum Aα
21 tribuunt ABCDαβ | tribunt H
22 si ACDHαβ | sic B
23 sonet ACDHαβ | sonat B
24 e contrario ACHαβ | e converso (?) BD
25 dubitatur BCDHαβ,E² in mar. dicuntur A(ud.E)
26 quid CD quod ABHαβ
27 proposito ABCDαβ,H¹ in mar. om. H
28 sit ACDHαβ | sic B
29 princ. ABDHαβ | istorum ordinum (ud.) princ. C
30 cul. fa. ACHαβ | fa. cul. BD
31 perpetrato BCDHαβ,E corr. from -ti | perpetrati A
32 prima ABCDαβ | persona (? p̱ᵃ) H
33 hic ACDHαβ | Septimum donum et ultimum (cr. out & up.) hic B
34 cum ABCDHα | om. β

p. 225:
c [occidatur, l. 18]: as to this milder attitude of W. towards the Orders, cp. Trial. 349; also cod. 1343 (Imper. Libr., Vienna), fol. 51ᵃ in the Tract De Apostasia; Lechler, I, 590 has printed the passage in question
---
35 eccl. in β a corr. word
36 suum ABCHαβ | om. D
37 penalis B (?), CDHαβ | penale A
38 qua. BCDHαβ | ad (cr. out) quan. A | ad quan. E
39 utrob. ABCDHβ | ubique (cr. out) utrob. α
40 consentirem quod ACHαβ,E, in mar. is added quod | consenti racio quod D | quod consentiret B
41 illorum ABCDHα | istorum β
42 quod ACDHαβ | quidem B
43 utilitatem ABCHαβ | inutilitatem (? motitatem) D
44 illarum BCDHαβ | illorum A
CAP. VIII.
1 Number of chap. not given in ACDHαβ | 8ᵛᵘᵐ B
2 sa. ABCDH om. αβ
3 in C is add. above the chap.: Timor domini in β in mar.: Timor domini
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 08: write to `/Users/wilsonpruitt/wyclif/chunks/septem-donis/wyc-septem-donis-08.md`

### Scaffold

````markdown
---
chunk_id: wyc-septem-donis-08
work_la: De septem donis spiritus sancti
work_en: On the Seven Gifts of the Holy Spirit
volume_slug: septem-donis
editor: Rudolf Buddensieg
year: 1883
pages: "225.21–228.23"
divisions: "cap. 8 (heading 'CAP. VIII. 1' at 225.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "570 words; 565 confirmed by Fordham or the vote; 4 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n344–n347 (printed p. = leaf − 119)"
status: draft
---

# *De septem donis Spiritus sancti*, chapter 8: [TITLE]

## ¶1 · 225.21–226.17

> [p. 225] Septimum donum et ultimum spiritus sancti² est timor domini,³ quod est basis omnium aliorum. Qui enim debite timet dominum, [p. 226] conservat se ab omni nequicia, quantum potest. Ideo dicit Augustinus, quod, sicut seta inducit filum⁴ in durum corium, sic timor domini inducit virtutes alias tempore vel ordine abscondito consequentes. — Et de timore filiali videtur,⁵ quod spiritus sanctus hic loquitur. Timor autem naturalis non est pertinens virtutibus sive viciis, cum Cristus naturaliter timebat, sed timor servilis sapit peccatum ex inexistente vecordia. Et timor filialis vocatur timor sanctus, permanens in seculum seculi et ille⁶ timor sive pena inferens⁷ beatitudinem, cum ad deum secundum quantitatem sui dominii terminatur, et includit horrorem peccati persone proprie et amorem persone divine,⁸ propter quam peccatum in persona propria sic abhorret. Et istum⁹ timorem domini¹⁰ pauci vel nulli viantes possident, cum plus timent temporalem dominum,¹¹ quam dominum deum suum, et plus abhorrent offense sue¹² temporalis gravedinem, quam gravedinem culpe, propter quam homo ex divina iusticia¹³ est dampnandus. Bene ergo foret¹⁴ illi homini, qui perfecte haberet istum timorem domini et sex dona alia, que precedunt.

[ENGLISH]

## ¶2 · 226.18–226.22

> [p. 226] Et hic notant fideles, quomodo isti novelli ordines et omnes iste secte quatuor timuerunt,¹⁵ ubi non erat timor, quia plus amant ordinem suum mardosum, quam sectam vel ordinem cristianum, et plus timent carenciam vocati commodi temporalis, quam carenciam boni patrie, ex peccato in spiritum sanctum insurgente.

[ENGLISH]

## ¶3 · 226.23–227.2

> [p. 226] Et ad hoc seducit eos dyabolus huiusmodi¹⁶ paralogismo: ordo suus est melior quam persona aliqua in eodem, sed pro magis bono amplius est zelandum, ergo pro salvacione sui ordinis plus quam [p. 227] pro aliqua persona eiusdem vel persona aliqua militantis ecclesie est zelandum.

[ENGLISH]

## ¶4 · 227.3–227.6

> [p. 227] Et iste¹⁷ paralogismus dicitur movisse fratres ad intoxicacionem cesaris in hostia consecrata¹⁸ et fratres alios pro nostro tempore ad occisionem domini Ducis Lancastrie, quia noluit¹⁹ sacerdotes fideles punire, secundum quod pro defensione sui ordinis cupiebant.

[ENGLISH]

## ¶5 · 227.7–228.8

> [p. 227] Et istorum ordinum introduccio habet istud periculum in eis absconditum, quod²⁰ dyabolus potest ipsos ad tantum seducere, quod conspirent in mortem cesaris,²¹ regum vel²² principum, ymo communitatum²³ propter inordinatum amorem, quem habent ad talem mardosum ordinem conservandum. Veritas quidem est, quod²⁴ foret utile et salubre a fideli ecclesia observandum, quod ordines tales desistant, cum non habent²⁵ in domino fundamentum. Nam fides ewangelii dicit Ioh. 10:²⁶ qui non intrat²⁷ per ostium in [p. 228] ovile ovium, sed ascendit aliunde,²⁸ fur est et latro. Omnes autem isti²⁹ novelli ordines non intrant in ecclesiam per ostium Iesum Cristum, sed super tectum ecclesie per cautelam dyaboli subintraverunt.³⁰ Ideo certum est, quod sunt fures et latrones, qui, ut furentur,³¹ mactent³² et perdant,³³ per dyabolum subintrarunt.³⁴ — Et si intrarunt³⁵ per ostium, reseret quicunque eorum, ubi, quando et qualiter ex auctoritate domini subintrarunt. Quod cum nesciunt, apud fideles prudentes isti ordines ex furto et latrocinio sunt suspecti.

[ENGLISH]

## ¶6 · 228.9–228.15

> [p. 228] Sed respondendo sophismati illius dyaboli concedendum est, quod isti ordines materialiter sunt plus amandi quoad³⁶ creaturas istas, que dicuntur esse in istis ordinibus, quam persona aliqua eorum,³⁷ verumtamen tam³⁸ persone quam virtutes eorum³⁹ sunt plus amate a domino, quam⁴⁰ mille tales ordines formaliter intellecti salva implicacione falsa, quod tales ordines intellecti⁴¹ formaliter⁴² sunt amandi.

[ENGLISH]

## ¶7 · 228.16–228.20

> [p. 228] Ideo amemus personas et odiamus habitudines glomeratas, et tunc nec frater nec persona aliqua istorum novorum ordinum seducetur sophismate⁴³ dyaboli, occidendo in carcere fratrem suum, vel magnatem aliquem vel communitatem, cum vita naturalis persone sit pocior quam glomeracio talis per dyabolum introducta.

[ENGLISH]

## ¶8 · 228.21–228.23

> [p. 228] Ideo dissipando tales ordines nature et⁴⁴ opera dei in illis ordinibus salvarentur; virtutes autem morales sunt infinitum⁴⁵ istis ordinibus meliores. Ideo homo debet mori pro illis virtutibus paciendo.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 225: *VIII.* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 225:
c [occidatur, l. 18]: as to this milder attitude of W. towards the Orders, cp. Trial. 349; also cod. 1343 (Imper. Libr., Vienna), fol. 51ᵃ in the Tract De Apostasia; Lechler, I, 590 has printed the passage in question
---
35 eccl. in β a corr. word
36 suum ABCHαβ | om. D
37 penalis B (?), CDHαβ | penale A
38 qua. BCDHαβ | ad (cr. out) quan. A | ad quan. E
39 utrob. ABCDHβ | ubique (cr. out) utrob. α
40 consentirem quod ACHαβ,E, in mar. is added quod | consenti racio quod D | quod consentiret B
41 illorum ABCDHα | istorum β
42 quod ACDHαβ | quidem B
43 utilitatem ABCHαβ | inutilitatem (? motitatem) D
44 illarum BCDHαβ | illorum A
CAP. VIII.
1 Number of chap. not given in ACDHαβ | 8ᵛᵘᵐ B
2 sa. ABCDH om. αβ
3 in C is add. above the chap.: Timor domini in β in mar.: Timor domini

p. 226:
CAP. VIII.
a [Augustinus, l. 1]: W., perhaps, had in his mind August. Opp. (Benedict. Edition) tom. V Sermo XLVI de Pastor. p. 224 B: homo non perficit sanctificationem etc. I have failed to ascertain the quotation verbatim
---
4 filum ABCDHα | filium β
5 in A (E) is add. in mar. (above the col.): Timor filialis non naturalis est timor dei et donum spiritus sancti A¹ (E¹)
6 ille ACDHαβ | iste B
7 inferens ACD | inserens Hαβ | in sanctis B
8 in D there is a blank space instead of div., the copier, I believe, could not read his original
9 istum BCHβ | cum AE | itum α | iterum D
10 domini ABCHαβ | istum D
11 temporalem dominum ACDHαβ | temporale dominium B
12 sue ABCDαβ | om. H
13 iust. ABCDHβ | clemencia (ud.) iust. α
14 foret BE² in mar. faceret ACDHαβ,E (ud.)
15 timuer. in β corr. from timerunt
16 huiusmodi ABCDHα | huius β

p. 227:
b [consecrata, l. 4]: Either Günther of Schwarzenburg is meant (compare Uetterodt, G. v. Schw., Lpz. 1862, p. 79 ff.) or Henry VII of Germany. According to the most credible contemporaries the latter died August 24ᵗʰ 1313 (shortly after he had received the Holy Sacrament from a Dominican, Bernardino), from the effects of exertions he had undergone in his campaigns, or from the poisonous air of the Maremna. The unknown author of a Brevis hist. ord. Praedic. remarks that the Cistercian monk, John, a chaplain of H.’s, first made the accusation of murder by poison, because he coveted the Dominican’s post of confessor to H., see Pöhlmann, Römerzug Heinrichs VII, 1876; also Wenk, Allg. D. Biogr. XI, 448.
c [cupiebant, l. 6]: cp. Chron. Adae de Usk 4; Wals. I, 325 ff. The addition quia noluit etc. probably refers to the famous scene in St. Paul’s Church on Feb. 19ᵗʰ 1377, cp. Lechler, I, 370. This notice contradicts what is known of Lancaster’s connection with the Mendicant Friars, compare Lechler, I, 369, Note. On account of Wiclif’s repeated notices of the scandalous plot and the remark of Wals. II, 112 ff., I am not so entirely convinced that Lancaster „was as declared a friend to the Mendicant Friars“, as he was a sworn foe to the prelates.
d [10, l. 15]: v. 1
---
17 iste ABCHαβ | dicitur D
18 in A (E) is add. in mar. (above the col.): Quare fratres intoxicarunt cesarem A¹ (E¹)
19 noluit ABCDHα | volunt β, above the v an n by β²
20 quod CDHαβ | quia AB
21 cesaris ABCHαβ | om. D
22 vel ABCHα | cesaris vel Dβ
23 communitatum BCH | comitatum ADαβ,C¹ above commun.
24 quod ABCHαβ | om. D
25 habent ABCDHα | habeant β
26 10 ABCDHα,β² above 1° | 1° β
27 intrat ABCDαβ,H¹ in mar. om. H

p. 228:
e [subintraverunt, l. 4]: a reproach advanced frequently against the Sects by W.
f [morales, l. 22]: cp. Trial. 128: iustitia, fortitudo, prudencia, temperancia; generally they are called cardinales, sometimes morales to distinguish them from the virt. intellectuales: sapientia, intellectus, sciencia, ars, prudencia, cp. Trial. 129
---
28 aliunde BCDHαβ | aliude A (compendium om.)
29 isti ABCHαβ | tales D
30 subintraverunt ACDHαβ | subintrarunt B
31 furentur ABCDHα | finientur β
32 mactent BCDHα | mactant A | et mactent β
33 perdant ABCDHα | deperdant β
34 subintrarunt BCHα | subintraverunt Aβ | subintrant D
35 intrarunt ACDHα | intrant B | intraverunt β
36 quoad ABCDαβ | qua ad H
37 eorum B | earum ACDHαβ
38 tam CDHαβ | om. AB
39 eorum B | earum ACDHαβ
40 quam BCDHαβ,E, corr. later above quod | quod AE
41 intellecti ACDαβ,H(?) om. B
42 i. f. ACHβ | f. i. D | int. sunt (su. cr. out) for. α | f. B, cp. note 41
43 sophismate BCDHαβ | sophismati (? sompniati) AE
44 et ABCDHα | ut β
45 infi. ABCHαβ | in inf. D
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 09: write to `/Users/wilsonpruitt/wyclif/chunks/septem-donis/wyc-septem-donis-09.md`

### Scaffold

````markdown
---
chunk_id: wyc-septem-donis-09
work_la: De septem donis spiritus sancti
work_en: On the Seven Gifts of the Holy Spirit
volume_slug: septem-donis
editor: Rudolf Buddensieg
year: 1883
pages: "229.1–230.21"
divisions: "cap. 9 (heading 'CAP. IX. 1' at 229.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "344 words; 341 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n348–n349 (printed p. = leaf − 119)"
status: draft
---

# *De septem donis Spiritus sancti*, chapter 9: [TITLE]

## ¶1 · 229.1–229.6

> [p. 229] Sed contra illud obicit anticristus, quod iuxta hanc evidenciam artes confederate, gilde,² ville, patrie non sese amarent³ reciproce, cum⁴ ex istis oriri possent pugne⁵ et bella, multi⁶ populi destructiva. Non ergo sequitur, ex istis poterunt⁷ oriri multa mala,⁸ ergo sunt a populo destruenda, cum ex qualibet creatura, ymo, ut quibusdam placet, ex deo oriri poterunt⁹ multa mala.

[ENGLISH]

## ¶2 · 229.7–230.4

> [p. 229] Hic dicitur, quod fidelis non quiescit super istam evidenciam, sed pocius super istam: Cristus, dominus noster omnipotens, omnisciens et omnivolus,¹⁰ fuit in lege et ordinacione sua completissimus, compendiosissimus et nullo modo a deo vel creatura aliqua¹¹ culpabilis vel eciam defectivus.¹² Sed ipse in toto corpore legis sue non docuit explicite vel implicite, quod ad regendum ecclesiam suam oriri debeant tales secte. Ideo catholicus debet quiescere in mensura ordinante¹³ Iesu Cristi¹⁴ sui. Maior patet ex fide, minor¹⁵ ex hoc evidet, quod secta Cristi compendiosissima sit¹⁶ per se sufficiens, ergo superflueret¹⁷ addere novas sectas. Universitas enim creata¹⁸ tendit ad dei¹⁹ similitudinem, quantum permittit [p. 230] racio, et sic de quolibet membro suo. Ecclesia ergo Cristi propter unitatem patroni et propter unitatem regule²⁰ secte Cristi appetit unitatem, et quando post mille annos sathanas est solutus et inducta est de fratribus secta novissima, tunc decrevit.

[ENGLISH]

## ¶3 · 230.5–230.10

> [p. 230] Ideo quidam capiunt ab effectu experienciam, quod tam Cristus quam racio secundum doctrinam apostoli Eph. 4²¹ talem appetit unitatem. Et racio tercia stat in isto,²² quod Cristus racioni plus consone potuit ecclesiam suam in unitate huiusmodi ordinare. Nec racio vel²³ auctoritas isti repugnat, sed consonat, ideo istud catholice est tenendum.

[ENGLISH]

## ¶4 · 230.11–230.20

> [p. 230] Ideo si alique persone de hiis sectis, ut²⁴ fratres²⁵ vel²⁶ alii, fingant, quod Cristus confuse vel sentencialiter²⁷ innuat sectam suam,²⁸ dicant, ubi sit,²⁹ per que media.³⁰ Et induat catholicus prudenter habitum responsalem. Et notet fidelis, quomodo Cristus³¹ quandoque per verba, quandoque per opera et quandoque per taciturnitatem locutus fuit absconsius vel expressius, secundum quod fuit expediens sue ecclesie, veritatem. Ubi ergo innuit Cristus istas sectas, dicant fratres, si sciverint.³² Et ideo³³ videtur, quod Cristus ipsas approbative et explicite non curavit, sed, ut patet alibi de Fratrum Fundacione, illarum³⁴ errorem multipliciter prophetavit.³⁵

[ENGLISH]

## ¶5 · 230.21–230.21

> [p. 230] Plexitic tustatarc ed temsep snido Sp̄c St̄i.³⁶

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 230: *tam* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 229:
CAP. IX.
a [quibusdam, l. 6]: Th. Bradwardin, De Causa Dei I cap. 32 fol. 282 (edit. by H. Savile, Lond. 1618); as to this, cp. Lechler I, 236 ff.; 504 ff. According to Thom. Aquin., Summa I qu. 49 art. 2, Deus est causa mali per accidens, cp. J. Müller, Sünde (1853) p. 307 ff.
b [secte, l. 13]: to make good this reproach, W. wrote De Fund. Sect., cp. above p. 13 ff. and below p. 230 l. 18
---
CAP. IX.
1 Number of chap. not given in ACHαβ, in D the text is not interrupted | Capᵐ novum B
2 in D there is a blank space instead of gilde; the bohemian copier could not, I presume, make out this uncommon word of his text
3 amarent ACDHαβ | armarent B
4 cum BCDHαβ | nam A
5 poss. pug. ACDHαβ | poss. possent pug. B
6 mul. ABCHαβ | et mul. D
7 ex istis poterunt ACDHα | ex (cr. out) poterunt B | ex istis potuerunt (? poterunt) β
8 p. or. mu. ma. ABCHαβ | p. mu. ma. o. D
9 or. poterunt BCHα | or. poterant A | poterunt or. D | or. potuerunt (? poterunt) β, cp. n. 7
10 omnivolus ABCDHα | omnibenivolus β
11 cr. al. ABCHαβ | al. cr. D
12 defectivus ACDHαβ | defanus B
13 ordinante Cβ | et ordinacione A | ordinacione BHα | ordinancie D
14 Cristi ACDHαβ | vm. B
15 minor ACDHαβ | et minor B
16 sit ACDHαβ | fuit B
17 superflueret ABCDHβ,α² in mar. sufficeret (cr. out) α
18 cr. ABCHαβ | dei cr. D
19 dei ACDHαβ | om. B

p. 230:
c [decrevit, l. 4]: as to this, cp. below the Tract De Solut. Sat.
d [4, l. 6]: v. 3 ff.
e [media, l. 13]: these slight hints are explained more fully in De Fundat. Sect., cp. above p. 13 ff.
---
20 regule ABCHαβ | om. D
21 4 ACDHαβ | 9 B
22 in C is add. in mar.: Racio
23 vel CDHαβ | nec AB
24 ut ACDHβ,α² in mar. ut (corr. by B¹ from nec) B | per (cr. out) α | ut, above it nec E
25 fratr. ABCDαβ | per fratres H
26 vel ACDHαβ | vel (corr. by B¹ from nec) B
27 sentencialiter ACDHα | finaliter Bβ
28 se. su. ABCDαβ | su. se. H
29 sit ABCDHα | sint β
30 media BCDHαβ | om. A
31 quom. Cr. ABCDαβ,H¹ in mar. om. H
32 here ends in H the col. (211ᵇ); the closing words of the Tract are added above the text of col. 212ᵃ, which is written by a different hand (that of fol. 208 and 209, see above cap. VI note 28)
33 ideo ACDHαβ | ideo (cr. out) omnino B
34 illarum BCα | illorum ADHβ
35 prophetavit BCDHα | proph. etc. A | prophetavit amen β
36 i. e. Explicit tractatus de septem donis Spiritus sancti | Explicit tractatus de VII donis spiritus sancti AH | Explicit tractatus de septem donis spiritus sancti secundum doctorem ewangelicum | De triplici vinculo amoris Cap. primum B | Tractatus de VII donis spiritus sancti D | without Explicit αβ
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **06** (pp. 220–223): p. 220 *VI.*; p. 221 *est*; p. 221 *que*; p. 221 *temporalia.*; p. 221 *animi,*; p. 221 *appetitum*; p. 221 *acquirere,*; p. 221 *psalmista*; p. 221 *16:*; p. 221 *apparebo,*; p. 221 *apparuerit*; p. 222 *tua,*; p. 222 *Iesu*; p. 222 *commercari.*; p. 223 *acquiritur.*; p. 223 *philomancia*; p. 223 *VII.*
- **07** (pp. 223–225): p. 223 *acquiritur.*; p. 223 *philomancia*; p. 223 *VII.*; p. 224 *Iesu*; p. 225 *novis*
- **08** (pp. 225–228): p. 225 *novis*; p. 227 *propter*; p. 227 *Nam*; p. 227 *ewangelii*; p. 228 *Iesum*
- **09** (pp. 229–230): p. 229 *CAP. IX.*; p. 229 *Iesu*; p. 230 *4*; p. 230 *St̄i.*
