# Translation brief: quattuor-sectis 10–12-b

You translate these 4 chunk(s) of Wyclif's *De quattuor sectis novellis* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/quattuor-sectis/wyc-quattuor-sectis-10.md chunks/quattuor-sectis/wyc-quattuor-sectis-11.md chunks/quattuor-sectis/wyc-quattuor-sectis-12-a.md chunks/quattuor-sectis/wyc-quattuor-sectis-12-b.md` once and fix what it reports.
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

# TRANSLATOR CARD — *De quattuor sectis novellis* (Polemical Works I, tract 1)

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

*De quattuor sectis novellis*, "On the Four New Sects", ed. Rudolf Buddensieg, *John Wiclif's Polemical Works in Latin* I (Wyclif
Society, 1883), tract VI, pp. 241–290, from archive.org `latinworks28wycl` (**leaf = page + 119**; p. 241 = n0360). First printed there.
Twelve chapters. No English translation is known. Tracts I–V of the same volume (`chunks/fundatione-sectarum/`, `ordinatione-fratrum/`,
`nova-praevaricantia/`, `triplici-vinculo/`, `septem-donis/`) go before it: same opponents, same words, same renderings.

- **The argument** (Buddensieg, pp. 233–236): I–IV, the four sects one by one, each with the harm it does to the kingdom, reckoned in
  money: the endowed (caesarean) clergy (I), the monks (II), the canons and Augustine's name (III), the friars and their four lies (IV).
  V–X, objections answered: without the pope the church would lack a head (V); without bishops (VI); the sects are not named in
  scripture (VII); then the Hospitallers, the university colleges and the chantries should go too (VIII); the king should choose
  priests (IX); then the lords could lose their goods as well (X). XI–XII, remedies, and an offer to recant if refuted.
- ⭐ **The four sects, fixed** (as in tract 1): *clerus cesareus* the caesarean clergy · *monachi* monks · *canonici* canons · *fratres*
  friars. *Secta* sect, always. *Tres partes regni* / *ecclesie*: priests, lords, commons (*wlgares*).
- **Money and tenure:** marks and pounds as the Latin has them; check every sum against the Latin twice. Colleges, chantries (*cantarie*),
  Hospitallers: one C note each, `editor` or `to-verify`.
- **The date** (p. 236): early summer (June–July) 1383: the schism and Despenser's crusade in Flanders have begun (250.5, 265.6 ff.),
  its outcome is not yet known (281.4), and the eclipse of 17 August 1383 is still to come (280.19–20). `editor` for all of it.
- **Where it is answered:** Buddensieg lists Netter, *Doctrinale* II c. 57 (p. 237). We have not read it: say so, no `[verify]` mark left.
- **Tone:** polemic, by name and with heat. Render its edge; never soften or heighten it, and never endorse it in a note.

**Four manuscripts** (pp. 237–240): Vienna **A** = 3929, **C** = 4527 (Buddensieg's base; its folios stand in the margin), **E** = 1337;
Prague University Library **γ** = XI. E. 3. Raised figures are hands (correctors and glossers). Two families, A–E and C–γ. The foot
abbreviates words to their first letters (*r. b.* against *b. r.*): an order-of-words variant, listed at most.

**The page foot** (in your brief as "apparatus", READ FROM THE PLATE) has two tiers. Letters: Buddensieg's sources and notes,
in English, with the word and line each is keyed to (`a [acute, l. 8]: see Matthew, E. W. h. u. 313`): use them for the
LEDGER (`editor`). Figures: readings, keyed to the raised figure in the Latin (`micius³`): the FIRST reading in an entry is
normally the one printed. *om.* omits; *mar.* margin; *ud.* underdotted. His abbreviations: *E. W. h. u.* = Matthew's *English
Works of Wyclif hitherto unprinted* (1880); *S. E. W.* = Arnold's *Select English Works*; *Trial.* = Lechler's *Trialogus*
(1869) with its *Supplementum*; *Fasc. Ziz.* = Shirley. Figures in the Latin stay in the Latin; never carry them into the English.

**Variants: list, don't note.** A variant that does not change the English goes in the Transcription notes' list only
(selected: this apparatus records every slip); a **T** note only where a reading changes or sharpens the sense. **The printed
text governs**: `(italics in brackets)` are Buddensieg's own conjectures (say so in a T note where one matters).
**No side-notes:** this edition prints none; its English summary (pp. 233–236) is the editor's, not reproduced; it may be cited as his
construal ("Buddensieg's summary").
⚠ **Canon-law citations name the chapter by its incipit**: italicise it as a title.

## Settled in this tract, wave by wave

   Wave lines (added by coord.py):
   **Wave 1 (01–03):** *wlgares* the commons; *distemperancia* ill-tempering, *discrasiare* distemper; *extravagans* straying out of bounds; *forisfacere* + object make forfeit; *vicaria* vicarship; *fratres sui* (of all the sects) their brethren; *participacio* sharing-out; emendations, each with its T note: 246.16, 249.5 *concessio* for *confessio*, 249.7 *domino*, 249.11 *licenciam* for *scienciam*.
   **Wave 2 (04–06):** *acephala* acephalous; *stipendia* (masses) wages; *collacio ordinum* conferral; *pontificale* pontifical (book); *superaltare* portable altar; *hillaratores* merrymakers; *illibertare* rob of liberty; *difficultare* encumber / *facilitare* make things easy for; *racio vivax* living reason; emendations 255.22 *fratres*, 260.3 *discuti*, 263.19 *hillaratores … divitis*, 256.20 *tunc* with Cγ.
   **Wave 3 (07–09):** *studium generale* general school; *patronus / patronissa* patron / patroness; *arcere* constrain; *securitas* (temporal) security; *donare iniuriam* forgive a wrong; *elemosina perpetua* perpetual alms; *invisc(er)atas* knit inwardly, as in *De nova praevaricantia* 131.4; emendations 270.8 *reportet* + [fructum], 272.21 *quantum ad*.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against two scans' OCR and a fresh Tesseract reading; residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/quattuor-sectis/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/quattuor-sectis/raw/leaves/nLEAF.jpg`,
  LEAF = page + 119 padded to four digits: p. 241 = `n0360.jpg`). **The editor's printed text governs** (as for the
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
  pass memory off as verified. Id `QF<chunk>-<n>` (`QF01-1`; ⚠ `QF`: `Q` alone is *De fundatione sectarum*, and `F` is *De blasphemia*, `A` is *De apostasia*, `B` *De civ. dom.* III, `D` the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*, `L` *De civ. dom.* I, `O` *De off. reg.*), cited
  in the note: "(LEDGER QF01-1)". Give canon law in modern form (C. 23 q. 7 c. 1) and say the form is ours.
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
2. `.venv/bin/python scripts/w3/lint.py chunks/quattuor-sectis/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 1136 rows these chunks use; the full file is GLOSSARY.md)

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
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. Ruled 2026-09-28 (10 sites). |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | Ruled 2026-10-02 (85.8). |
| iuvencula | young girl | The church militant as Christ's young bride; kept apart from the Song's *adolescentula* "young maiden" (DR). Ruled 2026-10-02 (*Eccl.* pp. 23, 37, 94.27). |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| exempcio | exemption | Ruled 2026-10-02 (*Eccl.* 9). |
| hostia; hostia consecrata | host; consecrated host | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.22). |
| panis / vinum | bread / wine | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.8). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.3). |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 14.29, 15.17). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.23–25). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.27). |
| pseudofrater; pseudofratres | false friar; false friars | Kept apart from *pseudomonachus* "false monk". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 139.13). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |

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
| potencia regulata racione | power regulated by reason | Pilot. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| dotacio | endowment | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| brachium seculare | the secular arm | Ruled 2026-09-28 (coordinator, delegated) (7 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. Ruled 2026-09-28 (coordinator, delegated) (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| conducentes | those who hire them | Ruled 2026-09-28. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| blasphemia | blasphemy | With simony and apostasy the three sins against the Trinity (*Apost.* 1.2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| possessionati | the possessioners | Endowed religious. |
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| plenitudo potestatis | plenitude of power | The canonists' term for papal power. Ruled 2026-10-01 (6 sites in *De ecclesia*; first 13.6). |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). Ruled 2026-10-02 (*Eccl.* 128.3). |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). Ruled 2026-10-02 (145.19). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| insolubilia | insolubles | The logicians' paradoxes of self-reference. Ruled 2026-10-02 (*Eccl.* 175.11). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| conquestus | conquest | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| nomina transcendencia | transcendent names | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| caritas obiectiva / subiectiva | objective / subjective charity | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| accidia | sloth | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). Ruled 2026-09-28 (11 sites). |
| assumptum | the assumption | The premiss taken for the argument. Ruled 2026-09-28 (3 sites). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). Ruled 2026-09-28 (coordinator, delegated). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| argucie; argucia | stratagems, quibbles; a quibble | T. p. 367. |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. Ruled 2026-09-28 (41 sites). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. Ruled 2026-10-01 (*Eccl.* 21.27). |
| aggregative | aggregatively | The church taken as an aggregate of its members. Ruled 2026-10-02 (26.21). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). Ruled 2026-10-02 (73.11). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| impetrare | obtain (by request) | Ruled 2026-10-02. |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.3–4). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). Ruled 2026-10-22 (Wilson; *Incarn.* 5.15). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.1). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). Ruled 2026-10-22 (Wilson; *Incarn.* 7.1) as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| novelli | the newer [doctors] | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 13.7). |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 14.11). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| paralogismus | paralogism | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| protervus | obstinate | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21). |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 24). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| regnacio | reigning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| intransitive | intransitively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 45.28). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| Doctor Subtilis | the Subtle Doctor | Scotus. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.24). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| ampliativus | ampliative | Beside *ampliacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 57.29). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| insolubilitas | inextricability | As *insolubiliter*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| intricaciones sophistice | sophistical entanglements | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 82). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| exclusiva | the exclusive [proposition] | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 116–117). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| reputacio | estimation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| figura / figuratum | figure / thing figured | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 121.23). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| exemplaria / exemplata | exemplars / things exemplified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.6). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| complexio | complexion | The mixture of qualities. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137–138). |
| materia proxima / remota | proximate / remote matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137.1). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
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
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| peticio (principii) / petitur | begging [of the question] / is begged | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.23). |
| transsubstanciacio | transubstantiation | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.10). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 197.1–7). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| accidens sine subiecto | accident without a subject | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.19). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| figurare | figure | Both senses: to prefigure (the lamb figured Christ) and to shape (*figurare Deum nostrum*), which Wyclif plays on; one English word keeps the pun. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c 10; 21.29). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| cedere (in) | give way (into) | Of the bread passing into the body. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 58.3, 60.9). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.1). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 78.10, 79.10–12, 85.27). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 128.24). |
| figuracio | figuration | Beside *figura / figurare*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 131.16). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| fantasiare | fancy | The verb beside *fantasia* "imagination". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 143.16). |
| insolidus | unsolid | Of the modern doctors' fantasy. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 143.20). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| utrobique | on both sides | In citation formulae and argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 148.21). CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| yronice | ironically | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.4). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| punctale (noun) | punctual | A point-like thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 253.10). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
| punctalitas | punctuality | Beside *punctale*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 269.25). |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| villicus | steward | Douay–Rheims word in Luke 16:1–2, which Wyclif cites; kept apart from ballivus (bailiff) and custos (custodian). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| conducere / conductus | hire / one hired | the hired keeper against the civil lord deputed by God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| maxima | maxim | recurring; Poole reads maxime as the noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| portancitas | burden-bearing | non-classical; the ass and camel figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| distrasie | distractions | non-classical, from distrahere. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| multatus | the one fined | participle of the ruled multacio, fine. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| titulus acquirendi | title of acquiring | the title of ch. 21, beside titulus caritatis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| regnicole | inhabitants of kingdoms | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| manumittere | manumit | the release of a servant; legal term kept. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| nobilitas / ignobilitas / nobilis / ignobilis | nobility / ignobility / noble / ignoble | the chapter's key pair; ignobility kept as a noun for the argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| catheticus (noun) | cathetus | Witelo's perpendicular from the thing seen; Poole notes the original's perpendicularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| malediccio / maledicere | curse / to curse | Wyclif's second sense of excommunication (precans malediccionem); Ps. 108:28 Douay curse. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| clavis consciencie | the key of conscience | the first of the two parts of the judicial power, in the court of penance. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| contumacia | contumacy | the canonists' ground of excommunication, the argument of 40-b/c turns on it; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| yconomus | household manager | the oeconomus beside the merchant in Paul's third argument; kept apart from villicus (steward, Luke 16); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| adinvenciones hominum | the contrivances of men | human additions profiting per accidens; beside the ruled adinvencio Quirina. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| nobilis / marca (coins) | noble / mark | a mark is two nobles; C note 43-c n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| mediamen | means | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| habilitacio | qualifying | noun of habilitare (to qualify). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| fabulacio | fable | Douay's word; Wyclif applies it to unjust human laws, fabulaciones iniquas. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| ficticie | by a fiction | second-hand marginal adverb, sense uncertain. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| quidditas (ecclesie) | quiddity | the scholastic term; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| pseudosentencia | false teaching | pairs with sentencia (teaching). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| occidui (nos) | we westerners | the Latin church against the Greeks. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| periculositas | perilousness | paired with the onustas row (burden). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| completivus | completive | the law of Christ completive of all laws. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| hortacio (prudens) | exhortation | registrum's name for the chapter's prudens fraterna correccio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificencia | honouring | effectual honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor vicarius | vicarial honour | after potestas vicaria. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| tenentes (imperatoris) | tenants | those who hold of the emperor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| defensores | defenders | the second estate beside the ruled seculares domini. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| pugnatores | fighters | the second estate in the closing sentence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| conquestor | conqueror | beside the ruled conquestus. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| saltus (romepetarum) | rush | a leap; woodland also possible beside seminarium; C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| obviare sibi ipsi | run against itself | self-contradiction of a position, not the logical meet of the obviare row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| taciturnitas | silence | silence as a species of consent, the canonists' maxim. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| commilitans | that fight together | the members of the church militant. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| habilitas | fitness | the qualification that shows in work; beside the inhabilis row (unqualified). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| presentacio / presentare | presentation / present | to a benefice. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| castrum spirituale | spiritual castle | the parish in the kingdom's defence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| rex armorum | king of arms | David as king in war; also the herald's title, so kept literal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| tenere in capite | hold in chief | tenure in chief; the king as the pope's tenant. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| incarceracio | imprisonment | the subject of the chapter's close; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| dotator | endower | the agent of dotacio endowment. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| pseudocristiani | false Christians | the print's word, kept apart from pseudochristus false christ. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| carnifex | butcher | the warrior who kills without authority. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| professio | profession | the vow of an order, recurring through the book. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| obligacio (of an order) | obligation | what distinguishes the orders in species. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| subtilizacio | refinement | beside variacio, the added rites. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| insolubile (singular) | an insoluble | tagged under the insolubilia row; the row could list the singular. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| inhabilitare | disqualify | inhabilitantes ad merendum. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| adversancie | oppositions | iurgia et adversancie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitales ecclesie | heads of the church | the great men of the church. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| perfidia | perfidy | the second attack; A reads blasfemia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| figuracio | figuration | Augustine's per figuracionem, beside figura. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subieccio | subjection | Peter's subjection against Porphyry's subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| accidentari | be subject to accidents | the verb beside the accidentatus row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pseudopropheta | false prophet | Douay, 2 Pet. 2:1. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| ecclesie extere | foreign churches | presumably the alien priories (note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| figurancia | figuring | the act of figuring, kept apart from figura (its row) and figuracio (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| per se notum | known of itself | under the per-se row; the self-evident principle. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| materiatum | what is made of matter | the effect of the material cause. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| cathechizacio | catechizing | the teaching the priest owes the secular before alms. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| percuntacio | question | Arnulf's five questions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| construccio intransitiva | intransitive construction | beside the intransitive row and predicacio ydemptica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| religio primeva | the first religion | Christ's religion before the orders; primeva (BCD primitiva) first, primitivus early. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| distraccio | distraction | from the greater good. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| cathegorice / sincathegorice | categorematically / syncategorematically | the logicians' pair, beside the sinkategoremata row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| contubernium | comradeship | soldiers' tent-fellowship, in the milites figure. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| pericio | trial | uncommon; Latin doubt in the note. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| status innocencie | the state of innocence | recurring; untagged. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| pseudosatellites | pseudo-satellites | Antichrist's false henchmen; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| pedagium | toll | friars' exemption; beside tributum tribute, vectigal custom (Douay, Rom. 13:7). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| pseudoapostoli | pseudo-apostles | against veri Christi apostoli. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| disciplinatus (Christi) | discipleship | hapax-like abstract. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| conducticius (domus) | hired | beside presbiteri conducticii hired presbyters. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| conduccio | hire | beside prestacio lending (prestare row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| laboricium | labour | Paul's handiwork; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| canonisacio | canonization | the noun beside the canonizare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| instinctus | instinct | special promptings of those who hold primacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| argucia | subtlety | the opponents' arguments, slightly pejorative. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| forma subiectalis | the subject's form | set against forma accidentalis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| defecare | refine | charity cleared of its dregs in purgatory. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| pure clericus | purely a cleric | the defining adverb of the chapter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| conductorius | hirer | the tenant who hires a house, owner of its use without civil lordship; beside the conducere / conducticius rows; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| locare / conducere (pair) | let / hire | the letting and hiring pair; conducere has its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| conquirere | acquire | kept apart from conquestus (conquest); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| occupator | occupier | agent noun of the occupare row; tagged there. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| coniuges (in Clement's letter) | spouses | the community of spouses in the canon Dilectissimis; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| intensio | intension | the degree of a quality, beside intendi be intensified. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| fama (rumour) | report | fama sinistra in Gregory VII; the row's reputation does not fit a rumour; CONTEXTUAL sense wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| clericaliter | clerically | as clerics; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| litera impetrata (ab ordinato) | a letter obtained (by an ordained man) | impetrare has its row; the letter itself (a papal letter of provision) has none. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| placitum | plea, pleading | the noun beside the placitare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| yconomia | household management | beside the existing yconomus row (household manager). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| contractus | contract | the agreement joining two givings. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| status medius clericalis | the middle clerical state | between innocence and blessedness. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| precium | price | the price of buying and of redemption. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| castrimargia | gluttony of the belly | Greek gastrimargia, kept apart from gula (gluttony) in the same sentence. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pro modo | for the present | modo, now; not by measure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| magistratus | magistrates | Augustine's two laws. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| hostia (pro peccato) | victim | not the eucharistic host row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| futuricio | being future | the pair of the pretericio row (being past). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dispensarius | the one dispensed | the person a dispensation releases. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| condignitas | worthiness | the preacher's claim by desert on his hearers. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| potestas exortativa | exhortative power | against coactive power. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| verbalis dissensio | a verbal disagreement | beside equivocacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| duplices legiste | double legists | after vir duplex a double man. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| nuda potestas | bare power | set against potestas formata virtute, cf. potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| titulus gracie | title of grace | the just man's title, against civil title. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| deteriorare | worsen | kept apart from peiorare make worse, beside the deterioracio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| inimicus capitalis | mortal enemy | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| apostemare | fester (over) | the verb of the apostema row (abscess). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| omnivolens | all-willing | beside omnipotens, omnisciens. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| pseudodoctor | pseudo-doctor | beside pseudopropheta; doctor kept as doctor. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| pseudoantichristi | pseudo-antichrists | so printed. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| votum | vow | only votum fatuum / periodicus have rows; the plain word recurs through the vow discussion. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| votum providum / improvidum | provident / improvident vow | Wyclif's division. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| privacio | privation | scholastic term; carencia stays lack. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| subiectari | have its subject (in) | the verb of subiectum. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| comminatorie | by way of threat | the precept as a threat only. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccabilitas | peccability | beside the pronitas row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| pes superbie | the foot of pride | Ps. 35:12 Douay, carried into Wyclif's prose. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccata personalia | personal sins | added to original sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iusticia creata / increata | created / uncreated justice | equivocal pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| liber carcer | free prison | the fallen state, in which the will stays free. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| caritas consummata | consummated charity | charity with final perseverance. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| dimittere (peccata) | forgive | kept apart from remittere remit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| satisfactor | satisfier | the one who makes satisfaction, God and man. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| pure homo | mere man | as pure clericus purely a cleric. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| libertas primeva | the first liberty | beside status primevus; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| militantes | the militant (the church militant) | beside the ecclesia militans row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| superedificare | build upon | Douay's verb; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| ius vicarium | the vicarial right | beside honor vicarius vicarial honour; the claim of the pope's place. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| discipulatus | discipleship | Anselm's pair with monachatus. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| coniuracio | conspiracy | the third of the devil's meanders, in malo sub apparencia boni coniuracio. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| regularius | more by rule | comparative of regulariter (as a rule). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| servicior | more serving | the comparative of service against the comparatives of rank. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| coniugacio | coupling | the pairing of the horseleech's daughters; the earthly marriage to perpetual temporal goods, beside dotari and dotes. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| consulere (with dative) | care for | kept apart from counselling at 66.1. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| multiplicacior | more manifold | the more double. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| tortor | torturer | Wyclif's name for the ranks of the clergy as the church's torturers (the third, the bishops); C's margin Tortor tercius. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| servitus (deo) | servitude | the secular lord's principal service owed to God. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| superintendens | superintendent | the bishop as overseer (episkopos). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| legius | liege man | the tyrant's proscribed liege; kept apart from homo legalis. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| protelacio (vite) | prolonging | the accessory cause of Paul's appeal. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| patencia | plainness | the plainness of the danger; A potenciam. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| pseudo-episcopi | pseudo-bishops | beside the ruled pseudocardinales (pseudo-cardinals). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| invalitudo (legis) | invalidity | the result of ch. VIII. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| condicionaliter | conditionally | paired with reputative in absolution. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| confitibile | what is confessable | beside detegendum; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 13, proposed by the translator). |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 14, proposed by the translator). |
| rector | rector | the beneficed curate, set against the simple priest; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| cristicole | worshippers of Christ | the plural of the *cristicola* row (wave 9), tagged under it; "Christians" (wave 15) conformed at close-out 2026-12-25. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 15, proposed by the translator). |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| fratrifaccio | friar-making | the noun beside fratrifactor / fratrifactus; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 16, proposed by the translator). |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| religio simplex cristiana | the simple Christian religion | Christ's religion without the orders' additions; beside religio communis and religio primeva. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 17, proposed by the translator). |
| interregna | interregnums | among the signs of Matt. 24; untagged. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 18, proposed by the translator). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| acceptor personarum | respecter of persons | agent noun of the accepcio personarum row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 19, proposed by the translator). |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| clericus parochialis | parish cleric | the parish clerk; keeps the clericus row's cleric because the argument is the name; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| pseudo-officiarius | pseudo-officer | beside the officiarius row; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 20, proposed by the translator). |
| parliamentum | parliament | first occurrence in this volume as far as the rows show; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 21, proposed by the translator). |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 22, proposed by the translator). |
| secta; secta Cristi | sect; the sect of Christ | CONTEXTUAL only inside Douay (Gal. 5:20). The word is Wyclif's own for Christ's following and the four orders alike (his etymology from *sequi*, *Fund. sect.* 3): never "following" for the one and "sect" for the other. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* card). |
| ypocrisis; ypocrita | hypocrisy; hypocrite | a standing charge of the tract; no row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| anticristi (plural) | antichrists, lower case | the capital of the anticristus row is for the name; the plural is a common noun. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| demonium | demon | kept apart from dyabolus devil; Douay devils at 1 Tim. 4:1, G note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 1, proposed by the translator). |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| participem se constituere | make oneself a partaker | the common saying on consent. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| persona sectaliter sequens | follow after the manner of a sect | adverb of secta; keeps the word visible. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| coniurator | conjurer | one who conjures by holy names; not coniuracio conspiracy. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| figura (of a habit or the host) | shape | not figure, the thing prefigured. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| novelle secte | the newer sects | under the novelli row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 2, proposed by the translator). |
| legius homo | liege man | under the legii row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| protervire | be stubborn | with protervus stubborn, Douay at 2 Tim. 3:4; the protervus row has obstinate, which is kept here for obstinatus 44.23. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 3, proposed by the translator). |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| propinare | give to drink | the poisoned cup. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| ut est bona | as it is good | the measure of ordered love. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 4, proposed by the translator). |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. Ruled 2026-12-29 (coordinator, delegated; *Fund. sect.* wave 5, proposed by the translator). |
| dimittere, dimissio (oracionem, Usum) | lay aside, the laying aside | kept apart from omittere omit (350.1); the rows cover only the nature and the forgiving of sins. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| stolidus | dolt | kept apart from stultus fool (346.12, 348.14); no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| operacio ewangelica | evangelical operation | the operacio row, set against the prayer of a Use. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| securare | assure | verb beside securus secure; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| larvacio | masking | the canons' varied dress; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. Ruled 2026-12-29 (coordinator, delegated; *Orat.* wave 1, proposed by the translator). |
| ecclesia malignancium | the church of the malignant | already the rendering in nine places of the corpus, against Douay's assembly at Ps. 25:5; no row found. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| fides militans | the faith militant | after the church militant; C note. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| remurmuracio | murmuring back | noun of the remurmurare contra row. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| exteri | outsiders | those outside the order who defend it; T note. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| placide | pleasingly | so as to please; C note. Ruled 2026-12-29 (coordinator, delegated; *Novis ordinibus* wave 1, proposed by the translator). |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| secta cristiana | the Christian sect | beside secta Cristi; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 1, proposed by the translator). |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| hostis principalis | chief foe | the pope, beside inimicus capitalis mortal enemy. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| coniuracio (dyaboli, armorum) | conjuration | with coniurator conjurer, against the coniuracio conspiracy row; untagged; C note. Ruled 2026-12-29 (coordinator, delegated; *Purgatorium sectae Christi* wave 2, proposed by the translator). |
| wlgares | the commons | the third part of the church and foundation of the kingdom; plebs has the commons, wlgares no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| anticristivus | antichristian | adjective of the anticristus row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| onerosus, onerare, onustacio | burdensome, burden, burdening | beside the onustas and onus ecclesie rows. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| monachus | monk | the second sect; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| vicaria | vicarship | the king's office under God; noun beside the vicarius dei row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| opera viva, vivacia | living works | against dead signs; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| catheclismus fidei | cataclysm of faith | the overwhelming of trust in hired witnesses; C note. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| seduccio | seduction | of the secular lords; the rows have only seductor and meridiana seduccio. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 1, proposed by the translator). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| error patulus | open error | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| superaltare | portable altar | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| coniuracio (with the holy name) | conjuring | beside the coniurator conjurer row; not the coniuracio conspiracy row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 2, proposed by the translator). |
| exemplificare (deus) | give an example | beside exemplare exemplify. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| nostrates | our countrymen | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| secures armorum | axes of war | no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| stolidi | blockheads | of the private founders; no row. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| brachium militare | the military arm | beside brachium seculare. Ruled 2026-12-29 (coordinator, delegated; *Quattuor sectis novellis* wave 3, proposed by the translator). |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| fortitudo (the gift, the cardinal virtue) | fortitude | card ruling; fortis stays strong. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| figuralis (dogma) | figural | adjective beside the figuraliter row. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 1, proposed by the translator). |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| omnivolus | all-willing | variant form of the ruled omnivolens. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| decrescere (decrevit) | dwindle | of the church's unity; C note. Ruled 2026-12-29 (coordinator, delegated; *Septem donis spiritus sancti* wave 2, proposed by the translator). |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| cognatorum coniugacio, coniugium | marrying, marriage of kindred | the coniugacio row has coupling, for the horseleech's daughters. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| dispensare cum | dispense with | verb of the dispensacio row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| legittimus (heres) | legitimate | no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| paulative | little by little | no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| facere fidem | produce faith | carry conviction; C note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| remurmurare contra | murmur back against | as in De fundatione sectarum 74 and 77. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 1, proposed by the translator). |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| demonstracio sensualis | demonstration to the senses | not demonstracio ostensiva; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| finalis gracia | final grace | the grace of final perseverance; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| pertinax | pertinacious | adjective of the pertinaciter row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| obligari, obligatus (to a superior) | be bound, the one bound | verb beside obligacio obligation; the obligaciones row keeps obligation in the comment. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| dyabolus incarnatus | a devil incarnate | of a bad superior; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| seducere (seduxisti) | seduce | parody of redemisti, Ps. 30:6; no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 2, proposed by the translator). |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 3, proposed by the translator). |
| oneracio, onerosus | burdening, burdensome (Douay chargeable, burthensome inside 2 Cor. 11:9) | no row. Ruled 2026-12-29 (coordinator, delegated; *Triplici vinculo amoris* wave 3, proposed by the translator). |
| servancia | keeping | kept apart from observancia (observance); no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| obligaciones (Ps. 124:5) | bonds inside Douay, obligations in the comment | G note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 1, proposed by the translator). |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| fantastice | fancifully | adverb; the fantasticus row (imaginary, phantastic) has none. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| pausacio; pausare | pause | the rest of souls in purgatory; kept apart from requies rest and dormicio sleeping. Ruled 2026-12-29 (coordinator, delegated; *Nova praevaricantia mandatorum* wave 2, proposed by the translator). |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| subtiliare (partes, fideles) | refine | third shade of the CONTEXTUAL row: make fine by dividing; C note. Ruled 2026-12-29 (coordinator, delegated; *Ordinatione fratrum* wave 1, proposed by the translator). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| inhabilis | unqualified (to hold office) | "unwieldy" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | Ruled 2026-09-28 (*prevaricacio* 2026-10-08, *Pot. pape* 155.10). *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| pseudomonachus | false monk | Kept apart from *pseudofrater* if it appears. Ruled 2026-10-02 (*Eccl.* 13). |
| mundialis (noun) | worldly man | Beside *mundialitas*. Ruled 2026-10-02 (*Eccl.* 14). |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Ruled 2026-10-02 (*Eccl.* 14). Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | Ruled 2026-10-02 (*Eccl.* 14). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| ritus | rite | Any usage or observance, not only liturgical. Ruled 2026-10-02 (*Eccl.* 14). |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| legii | lieges | Ruled 2026-10-02 (*Eccl.* 15, 343–344). |
| pseudoprepositi | false superiors | Ruled 2026-10-02 (*Eccl.* 15, 358.24). |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". Ruled 2026-10-02 (*Eccl.* 16, 366.29). |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). Ruled 2026-10-02 (*Eccl.* 16, 373–374). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| presbiteri conducticii | hired presbyters | Ruled 2026-10-02 (*Eccl.* 16, 374). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| pars quantitativa | quantitative part | Ruled 2026-10-02 (*Eccl.* 17, 406–407). |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). Ruled 2026-10-02 (*Eccl.* 18, 415–416). |
| falsarius | falsifier | The opponent's epithet. Ruled 2026-10-02 (*Eccl.* 17, 414.6). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| persona successiva | successive person | Ruled 2026-10-02 (*Eccl.* 17, 414.1). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| pseudocardinales | pseudo-cardinals | Ruled 2026-10-02 (*Eccl.* 18, 426.32). |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". Ruled 2026-10-02 (*Eccl.* 19, 445). |
| responsalis | the respondent | Ruled 2026-10-02 (*Eccl.* 19, 445.24). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| habilis / habilitas; habilitare | qualified / qualification; to qualify | The positive of *inhabilis* "unqualified". Ruled 2026-10-02 (*Eccl.* 19, 469.4). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. Ruled 2026-10-02 (*Eccl.* 20, 481.14). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pseudoclerici | false clerics | Cf. *pseudomonachus*. Ruled 2026-10-02 (*Eccl.* 21, 511.17). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| oracio absoluta / condicionata | absolute / conditional prayer | Ruled 2026-10-02 (*Eccl.* 22). |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`). Ruled 2026-10-02 (*Eccl.* 22); merged 2026-11-24 (*Civ. dom.* review). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. Ruled 2026-10-02 (*Eccl.* 23, 575.31). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| pseudochristus | false christ | Matt. 24:24 (DR "false Christs"). Ruled 2026-10-07 (*Pot. pape* 28.32). |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which. Ruled 2026-10-07 (*Pot. pape* 41.21); qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| Pseudo (as a noun) | the Pseudo | Wyclif's name for the false pope of the eleven conditions (ch. 6). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| fantasia | imagination | The faculty (scholastic *phantasia*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 147.11). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| pseudopapa | pseudo-pope | Cf. *pseudocardinales*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 180.33). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| infundabilis; infundabiliter | without foundation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 195–196). |
| fantasticus | CONTEXTUAL: imaginary / phantastic (of the faculty) | Cf. *fantasia* "imagination". "Phantastic" where it names the power (*estimative fantastice … organice*, *Euch.* 208.27, coordinator 2026-11-07). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 203.4). |
| extollencia | exaltation | Self-exaltation of the proud. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.5). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* ch. 11). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| questores | questors | Kept apart from *perdoniste* "pardoners". Ruled 2026-10-02 (*Eccl.* 23, 584). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| inhabilitas | lack of qualification | Beside *inhabilis* "unqualified". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 316.9). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| pseudopontifices | false pontiffs | Cf. *pseudoclerici*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 335.1). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.31). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| inhabilitare | disqualify | Beside *inhabilis* "unqualified", *inhabilitas*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.4). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| obviare; obvia (logical) | meet; meeting | Of a case or argument. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 383). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 403.25). |
| insolubiliter | inextricably | Kept apart from *insolubilia* "insolubles". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 404). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. Ruled 2026-10-12 (close-out R2; *Pot. pape* 169.2). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| sectivagus | sect-roving | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 266.5). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| melioracio | betterment | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 293.13). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 316.12). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| doctor decretorum | doctor of decrees | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 331). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 340.1–25). |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". Ruled 2026-11-09 (coordinator, delegated; *Pen.* 342.17). |
| salutare (arguments) | greet | Ironic: to touch on in passing. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.1). |
| infideliter | faithlessly | Ruled 2026-11-09 (coordinator, delegated; *Quest.* 347.17). |
| exemplari | be modelled | Beside *exemplaria / exemplata*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.15). |
| infecte (loquendo) | imperfectly | C *logice* in another hand. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 51.27). |
| concordancie (legum) | concordances | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.29). |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 10: write to `/Users/wilsonpruitt/wyclif/chunks/quattuor-sectis/wyc-quattuor-sectis-10.md`

### Scaffold

````markdown
---
chunk_id: wyc-quattuor-sectis-10
work_la: De quattuor sectis novellis
work_en: On the Four New Sects
volume_slug: quattuor-sectis
editor: Rudolf Buddensieg
year: 1883
pages: "278.1–281.7"
divisions: "cap. 10 (heading 'CAP. X. 1' at 278.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "699 words; 692 confirmed by Fordham or the vote; 6 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n397–n400 (printed p. = leaf − 119)"
status: draft
---

# *De quattuor sectis novellis*, chapter 10: [TITLE]

## ¶1 · 278.1–278.7

> [p. 278] Ulterius obicitur, quod publicando istam materiam homo non solum loquitur contra has sectas quatuor, sed contra salutem anime secularium dominorum. Multi enim eorum per mundanas divicias et affluenciam² seculi a salute³ anime seducuntur. Tenentur⁴ ergo specialiter clero moderno⁵ in hoc, quod ipsos exhonerant⁶ a mundi diviciis et dominio seculari. Quid ergo secundum⁷ Cristi regulam de omnibus istis bonis?

[ENGLISH]

## ¶2 · 278.8–278.17

> [p. 278] Hic videtur sophisma anticristi⁸ intendere, quod non sunt reges vel seculares domini et omnino, quod non habeant gladium temporalem, sed quod in papa resideat utriusque gladii plenitudo iuxta illud Luc. 22: ecce, duo gladii hic, quod⁹ veritas dicendo: satis est, patule confirmavit. Sed apostolus ad Roman. 13 plane docuit dicendo:¹⁰ non enim sine causa gladium portant, quod ad coactive castigandum¹¹ rebelles fidei sunt seculares domini ordinati. Et hinc Cristus docuit tam verbo quam opere, quod tributum sit dandum cesari, non Petro vel pape alii,¹² sed omnino, quod ipsi teneant vitam pauperem et humilem instar sui.¹³

[ENGLISH]

## ¶3 · 278.18–279.2

> [p. 278] Et quantum ad primum assumptum patet, quod derisorie loquitur sine efficacia fundamenti. Et cum domini multipliciter ad istud consenciunt et istud blasphemum dominium¹⁴ foret adeo contra deum, patet, quod continuacio consensus huius¹⁵ maledicti¹⁶ in seculari brachio¹⁷ est magna causa deterioracionis ecclesie militantis. [p. 279] Unde in lege veteri de Maccabeis legitur, quod fuerunt¹⁸ in tali seculari dominio plus potentes.

[ENGLISH]

## ¶4 · 279.3–279.7

> [p. 279] Et continuacio istius dominii per tempus notabile parturivit, quod sacerdotes sic dominantes Iesum nostrum et dominum occidunt. Non ergo est evidens, quod seculare¹⁹ dominium continuatum in prima harum sectarum prodest corporaliter vel spiritualiter brachio seculari.

[ENGLISH]

## ¶5 · 279.8–279.17

> [p. 279] Et quantum ad ista dominia per anticristum hodie occupata est triplex responsio, prima, quod istud dominium sit manibus secularium, ut antea,²⁰ restitutum, nec²¹ negabit fidelis, quin tale dominium et longe amplius potest meritorie occupari per dominos seculares, ut patet de David et multis aliis regibus, quorum aliquem fides ecclesie canonizat. Plus enim credit fidelis beatitudinem sancti David, quam credit beatitudinem omnium illorum, quos papa a dotacione ecclesie canonizavit, quia fides scripture sonat multipliciter ad primam sentenciam, sed solum wlgaris opinio ad secundam.

[ENGLISH]

## ¶6 · 279.18–279.24

> [p. 279] Quod autem seculares domini sunt modo sic cupidi atque ceci, hoc facit defectus predicacionis scripture et exemplar pessimum captum ex operibus sacerdotum. Sed quomodocunque sit de hoc, est credibile multis, quod non plus faceret²² dominacio sacerdotum. Ipsa enim preter alia mala, que impetrat, imponit Cristo blasphemiam,²³ ut, quod in vita sua et doctrina fuerunt²⁴ est et²⁵ non, quoad tale dominium seculare.

[ENGLISH]

## ¶7 · 279.25–280.3

> [p. 279] Secunda responsio dicit subtiliter, quod post dotacionem secularium dominorum quantum eis sufficit, tenuandi sunt redditus accipiendi ab eis de suis pauperibus tenentibus. Et hoc videtur propinquius statui innocencie, supposito, quod wlgares non prorumpant [p. 280] in insolenciam²⁶ vel peccata alia propter istud. Et omnino videtur, quod acquisito isto dominio de manu dyaboli non oporteret posterius onerare pauperes pedagiis insuetis.²⁷

[ENGLISH]

## ¶8 · 280.4–280.21

> [p. 280] Tercia²⁸ vero responsio dicit, quod per illos redditus sunt marchie²⁹ vel confinia regni nostri fortificanda cum castris, villis muratis, et fortaliciis ac hominibus armorum ipsa incolentibus ad defendendum regnum ab exteris inimicis. Tunc enim posset regnum libere servire deo et intendere actibus yconomicis in pace Cristi securius utrobique. Nec scio efficaciter³⁰ improbare hanc³¹ viam terciam specialiter servata pace tam intrinsecis³² quam extrinsecis,³³ quod si hec via tercia pacem diruperit,³⁴ catholicus, ut videtur, non debet ad ipsam consulere. Ideo sanum videtur hanc viam terciam cum condicionibus personarum et temporis³⁵ moderare, quia pax et caritas sunt tam intrinsecus quam extrinsecus³⁶ preponende.³⁷ Nec credatur pseudoloquentibus in ista materia, ut victoria regnis et regibus sicut antea³⁸ ascribebatur, quia iuxta fidem pax et caritas sunt deo plus placite quam dominacionis acquisicio, fame, victorie vel honoris, et profitendo, quod nec sum³⁹ astrologus nec propheta, ignoro, si istorum planetarum coniunccio, que⁴⁰ proximo est futura, sit benevola regno nostro, cum luna, que est planeta infimus,⁴¹ dicitur super Anglicos dominari.

[ENGLISH]

## ¶9 · 280.22–280.25

> [p. 280] Sed dimittendo istam materiam michi incognitam consulo secundum fidem scripture, quod regnum nostrum inquirat pacem et sequatur eam, licet exinde perdiderit temporalia, honorem mundanum, antiquam victoriam, vel famam nominis secularis.

[ENGLISH]

## ¶10 · 281.1–281.7

> [p. 281] Ideo in ista materia videtur non esse credendum omni spiritui, sed fidei scripture et spiritui⁴² domini Iesu⁴³ Cristi, quia constat, quod multi pseudo in ista materia in mundum exeunt⁴⁴ et multos seducunt per fabulas infundatas. Nec scimus, si iste ultimus transitus nostratum in Flandriam, quem fratres multi istarum sectarum quatuor regularunt, sit a deo punitus ad regulam, vel adhuc eius punicio sit futura.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 280: *extrinsecis,* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 278:
CAP. X.
a [22:, l. 11]: v. 38
b [est,, l. 12]: cp. Luc. 22, 38
c [13, l. 12]: v. 4
d [cesari,, l. 16]: cp. Matth. 22, 21; Marc. 12, 17; Matth. 17, 25; 27; also Rom. 13, 7
---
CAP. X.
1 10 C in mar. the number of the chap. not given in AEγ
2 affluenciam ACE | affluencia γ
3 a salute ACγ | ad salutem (m ud.) E
4 te. ACγ | et te. E
5 mo. ACγ,E ud. | mundano E¹ in mar.
6 exonerant Cγ | exonerat AE
7 sec. ACE | fieret sec. γ
8 anticristi ACE | om. γ
9 quod Aγ,C (? quoque) quoque, above it quod E
10 dicendo Cγ | docendo AE
11 ad coactive castigandum Cγ | ad coactive instigandum A | a deo active castigandum E
12 in A is add. below the col.: Non pape sed cesari tributum est solvendum A¹
13 sui ACE | Cristi (cr. out) sui γ
14 dominium Aγ | dictum E | om. C, but filled later into the blank space by another hand, also in mar. (here not clear) by C¹
15 c. h. AEγ | h. c. C, but transposed by marks
16 maledicti ACγ | malicie E
17 brachio Cγ | brachie AE

p. 279:
e [potentes., l. 2]: cp. I Macc. 13 ff.
f [sectarum, l. 6]: viz. in the clerus cesareus
---
18 fuerunt ACγ | fuerint E
19 seculare CEγ | seculariter A | in A is add. in mar.: Triplex responsio pro dominiis clero auferendis, cui debeantur A¹
20 antea AE,C¹ in mar. | anna (ud.) C | ante ea γ
21 nec AEγ | ut (ud., above it nec) C
22 faceret Cγ | fecerit AE
23 blasphemiam ACγ | basfemiam E
24 fuerunt Cγ | fuerit AE
25 in E there is a blank space before e, fuerit est appear to be added later, the blank space is not quite filled up by them

p. 280:
g [coniunccio,, l. 19]: on Aug. 17ᵗʰ, 1383, cp. Chronic. Angl. (edit. Thompson, London 1874) 360
---
26 insolenciam ACγ | insolencia E
27 insuetis AC | inconsuetis γ | plethami vel laqueis inconsuetis E
28 te. ACγ | te. ut E | in AC is add. in mar.: 3ᵃ
29 marchie ACγ | marchio E
30 efficaciter CEγ | faciliter A
31 hanc ACγ | et hanc E
32 intrinsecis ACγ | intrinsecus E
33 extrinsecis ACγ | extrinsecus E
34 dirruperit γ | dirumpit AE | dirumperit C
35 temporis ACγ | ipsis E
36 quam extr. ACE | om. γ
37 in A is add. above the col.: Pax et caritas victoriis fami (?) et honoribus regnorum preponende sunt A¹
38 antea ACE | ante ea γ
39 sum ACγ | sim E
40 que ACγ | quod E
41 infimus ACE | infimius γ

p. 281:
h [Flandriam,, l. 5]: In May 1383 the Bischop Spenser left Norwich by sail, cp. Wals. II, 88
i [futura., l. 7]: from this it appears that news of a definitive result of the Crusade had not yet reached England. The first news of the Bishops successful campaign came to England before the middle of the summer of 1383; it allured numberless multitudes of the laity as well as of of the clergy — the latter „petita licencia sed non obtenta“ (cp. Walsingham, II, 95) — under the command of John Philpot to Flanders; these arrived just in time for the siege of Ypres, which took place „in ipso fervore dierum“ (Walsingham II, 98). These new men were not at all welcome to the Bischop: „ad [not ‘ut’ as Riley reads] quid ergo venistis? ad consumendum victum, qui vix sufficiet bellaturis?“ etc. Walsingham, II, 95
---
42 spiritui ACγ | spiritum E
43 Ie. AC | nostri Ie. Eγ
44 exeunt CEγ | exiunt A
CAP. XI.
1 11 C in mar. | the number of the chap. not given in AEγ
2 spiritualius ACγ | specialius E
3 tam ACE | causa γ
4 attemptata CEγ | acceptata A
5 et ACγ | ac et E
6 in C add. in mar.: 1ᵃ | in A is add. below the col.: Media per que anticristus paulative est spoliandus, tria, cave omnia A¹
7 posse ACγ,E, but E¹ has added a t (therefore posset)
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 11: write to `/Users/wilsonpruitt/wyclif/chunks/quattuor-sectis/wyc-quattuor-sectis-11.md`

### Scaffold

````markdown
---
chunk_id: wyc-quattuor-sectis-11
work_la: De quattuor sectis novellis
work_en: On the Four New Sects
volume_slug: quattuor-sectis
editor: Rudolf Buddensieg
year: 1883
pages: "281.8–284.22"
divisions: "cap. 11 (heading 'CAP. XI. 1' at 281.0)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "740 words; 737 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n400–n403 (printed p. = leaf − 119)"
status: draft
---

# *De quattuor sectis novellis*, chapter 11: [TITLE]

## ¶1 · 281.8–281.11

> [p. 281] Sequitur videre media, per que ista sentencia est complenda, et eo spiritualius,² quo hec pars cleri est tam³ fortis hodie, quod attemptata⁴ hac causa invalesceret contra multos de secta Cristi et⁵ nimis regnum Anglie perturbaret.

[ENGLISH]

## ¶2 · 281.12–282.9

> [p. 281] Ideo tacta sunt multa media, per que paulative conquestus iste ab anticristo et suis complicibus est complendus,⁶ primo per hoc, quod mortuo prelato dotato et cadentibus suis temporalibus in manum regis, non forent temporalia reddenda, antequam per regem et suum consilium hoc posse⁷ fieri sine periculo foret doctum. [p. 282] Et certum est, quod pausantibus⁸ illis dominiis in manibus capitalis domini usque illuc, numquam de cetero redirent ad manum mortuam. Et cum responsio sit tam⁹ racionabilis¹⁰ et pars adversa sit¹¹ tam parva¹² atque invalida, redire possunt ad manum vivam omnia mortificata dominia infra breve tempus,¹³ ymo cum ius¹⁴ regis in talibus non exspirat, et ius¹⁵ regis fuit ad quodcunque tale mortificatum¹⁶ dominium retinendum, rex posset prudenter et paulative repetere¹⁷ hec perdita dominia, secundum quod sanum suum consilium viderit expedire.

[ENGLISH]

## ¶3 · 282.10–283.7

> [p. 282] Secundum medium¹⁸ foret istud, quod rex omnibus¹⁹ hiis²⁰ sectis quatuor mandaret sub universali edicto, quod scribant ad instruccionem regni sui fidem orthodoxam de quidditate hostie consecrate et fundent se ex lege domini in sufficiencia dicti sui. Et non dubium, quin omnes hee secte quatuor eciam usque ad papam in isto deficerent, quia negando, quod sit corpus Cristi vel panis, contradicerent antique fidei orthodoxe et concedendo, quod²¹ sit accidens sine subiecto, non dubium, quin omnes hee secte quatuor verbum, quod balbuciunt, non fundabunt, et deus ex gracia sua permisit, quod tamdiu in ista heresi perdurabunt, ut convicti²² ex ista infidelitate contra fidem antiquam servatam in populo in dominio, in quo prevaricati sunt, taliter puniantur. Quid enim iustius, quam convincere has sectas de hac infidelitate vel percepto ipsos ab doctrina catholica (et) regno deficere, quod non gaudeant de cetero commodo²³ regni nostri, et deficiente quacunque persona vel domo usque ad finem temporis racionabilis limitati²⁴ temporalia sua et bona, que de regno occupat, sint interim confiscata, quousque satisfaccio [p. 283] pro dampno sit regi et regno secundum racionabile iudicium et sufficiens restituta. Nec dubium, quin stante opinione pape in suis decretalibus et istarum sectarum, que indigne²⁵ regnum nostrum incolunt, non possunt facere satisfaccionem pro ista perfidia, ut temporalia licite rehabeant²⁶ sicut prius, nec dubium, quin omnes homines non possunt defendere, quin uterque istorum modorum sit licitus a rege suis legiis racionabiliter iniungendus.

[ENGLISH]

## ¶4 · 283.8–283.19

> [p. 283] Tercium medium stat in isto, quod in parliamento publico referendarius regis discretus dicat, quod de fide oportet obedire deo magis quam homini. Sed notificatum est regi, istam dotacionem esse contra legem domini nec esse licitam²⁷ nisi ad hoc prehabita sit a deo²⁸ licencia specialis. Rex wlt propter²⁹ periculum anime sue confiscare de istis temporalibus, quantum placet, quousque veritas istius materie sit edocta. Et quicunque legius regis isti sentencie catholice contradicit, eo ipso cadat a proteccione regis, cum rex et regnum non debent defendere³⁰ talem adversarium legis dei, nec debet aliqua pars de hiis³¹ sectis contradicere isti sentencie, quod non sapiat caritatem, quia est manifeste racionabilis³² et consona legi dei.

[ENGLISH]

## ¶5 · 283.20–284.12

> [p. 283] Cum ergo rex sepe cepit in manus suas temporalia sui cleri sine causa tam patenter racionabili, videtur, quod pro tali confiscacione rex non debet ab aliquo vel tacite increpari. Et ad evellendam³³ istam radicem funditus consideranda est quecunque secta in regno, que secundum tradiciones humanas commiscet fantastica legi³⁴ Cristi. Et³⁵ temporalia regni atque regis proteccio³⁶ debent talibus derogari,³⁷ ut secta novella, que dicitur Bonorum Hominum, [p. 284] secta monachorum Carthusiensium³⁸ et secta Sanctimonialium cum eis similibus. Omnes enim tales sine dei licencia obligant se ad ritus privatos,³⁹ racione cuius sunt inhabiliores servire deo et tenere plenius legem suam. Cum ergo deus obligavit totam capacitatem istorum hominum ad serviendum sibi et legem suam secundum ultimum sue potencie conservandum, quis est iste anticristus, qui privatim sine Cristi licencia obligat ad eius iniuriam⁴⁰ suos servos? Nec dubium racionabili homini, quin private obligaciones huiusmodi, de quanto obligant ad ipsas⁴¹ secundum tradiciones hominum adimplendas, de tanto minuunt capacitatem hominum et libertatem ac ordinacionem, quam Cristus instituit ad legem, quam ipse edidit, observandum.⁴²

[ENGLISH]

## ¶6 · 284.13–284.15

> [p. 284] Sed quis vel temporalis dominus non offenderetur ex tali prevaricancia servi sui? Teneamus itaque libertatem, quam Cristus nobis contulit, et non simus sic talibus tradicionibus hominum obligati!

[ENGLISH]

## ¶7 · 284.16–284.22

> [p. 284] Et multi reputant, remurmurantes contra hanc Cristi sentenciam et volentes extollere⁴³ tradiciones hominum supra liberam legem Cristi habere in hoc⁴⁴ condiciones dampnabiles anticristi. Ideo quecunque pars ecclesie, eciam ordines isti novelli, seculares domini et wlgares, defenderent istam sentenciam tamquam caram, cum tam⁴⁵ quoad temporalia quam spiritualia toti generi hominum profecisset.⁴⁶

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 284: *Sanctimonialium* (print = bt (coordinator, plate 2026-12-29)) [SUB]
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 281:
h [Flandriam,, l. 5]: In May 1383 the Bischop Spenser left Norwich by sail, cp. Wals. II, 88
i [futura., l. 7]: from this it appears that news of a definitive result of the Crusade had not yet reached England. The first news of the Bishops successful campaign came to England before the middle of the summer of 1383; it allured numberless multitudes of the laity as well as of of the clergy — the latter „petita licencia sed non obtenta“ (cp. Walsingham, II, 95) — under the command of John Philpot to Flanders; these arrived just in time for the siege of Ypres, which took place „in ipso fervore dierum“ (Walsingham II, 98). These new men were not at all welcome to the Bischop: „ad [not ‘ut’ as Riley reads] quid ergo venistis? ad consumendum victum, qui vix sufficiet bellaturis?“ etc. Walsingham, II, 95
---
42 spiritui ACγ | spiritum E
43 Ie. AC | nostri Ie. Eγ
44 exeunt CEγ | exiunt A
CAP. XI.
1 11 C in mar. | the number of the chap. not given in AEγ
2 spiritualius ACγ | specialius E
3 tam ACE | causa γ
4 attemptata CEγ | acceptata A
5 et ACγ | ac et E
6 in C add. in mar.: 1ᵃ | in A is add. below the col.: Media per que anticristus paulative est spoliandus, tria, cave omnia A¹
7 posse ACγ,E, but E¹ has added a t (therefore posset)

p. 282:
CAP. XI.
a [consecrate, l. 13]: W. began to publish his heterodox views on the Eucharist during the summer of 1381, cp. Fasci. Ziz. 104
---
8 pausantibus ACE | pensantibus γ
9 tam Aγ,C (?) | causa E
10 racionabilis CE | racionalis Aγ
11 sit γ,C add. later in mar. | om. ACE
12 parva ACE | perversa γ
13 te. Cγ | om. AE
14 ius A | vis CEγ
15 ius A | vis CEγ
16 mortificatum ACE | om. γ
17 rep. ACγ | sibi rep. E
18 medium ACE | remedium γ | in C is add. in mar.: 2ᵐ
19 om. ACγ | in om. E
20 hiis ACE | om. γ
21 et conc. quod ACγ | et sic conc. quot E
22 convicti ACγ | coniuncti E
23 commodo ACγ | om. E, but quomodo in mar. E¹
24 limitati ACγ | limitata E

p. 283:
b [radicem, l. 23]: i. e. the temporalities of the clergy
c [Hominum, l. 26]: viz. the Cathari, who were divided in Crezentz (credentes) and bos homes (boni homines), cp. C. Schmidt, Hist. des Cath., Par. 1849 and Hase, Kirchen Gesch. (10ᵗʰ ed.) 274
---
25 indigne Cγ | indigene AE
26 rehabeant ACγ | rehabebant E
27 licitam CEγ | licita A
28 a deo ACE | om. γ, but in mar. a deo γ¹ (?)
29 propter ACE | semper γ, but in mar. propter γ¹ (?)
30 def. ACE | protegere def. γ
31 hiis ACγ | istis E
32 manifeste racionabilis ACE | manifesta γ
33 ev. in A a corrected word (by A¹)
34 legi Cγ lege AE
35 et Cγ | om. AE
36 regni atque regis proteccio Cγ | regni atque regis E | regis atque regni A
37 derogari Cγ | denegari AE

p. 284:
d [Carthusiensium, l. 1]: founded by Bruno of Cologne
e [Sanctimonialium, l. 1]: viz. of pious women who formed a religious society, bound „certis, saepe nullis votis“; they are mentioned already by Augustine De Mor. Eccl. cap. 31; Hieron. Ep. 22, 48; Basil. De Virg. and Gregor Dial. I, 4; II, 19; 23; 32.
---
38 in A is add. in mar.: Secta novella Carthusiensium A¹
39 privatos ACγ | privatus E
40 iniuriam ACE | iuriam γ
41 ipsas ACE | ipsos γ
42 observandum Cγ | observandam AE
43 extollere CEγ | excellere A
44 hoc CEγ | hac A
45 tam ACγ | causa E
46 profecisset CEγ | proficisset A
CAP. XII.
1 XII C in mar. | the number of the chap. not given in AEγ
2 servari CEγ | servare A
3 poterunt AC | poterint γ | potuerunt E
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 12-a: write to `/Users/wilsonpruitt/wyclif/chunks/quattuor-sectis/wyc-quattuor-sectis-12-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-quattuor-sectis-12-a
work_la: De quattuor sectis novellis
work_en: On the Four New Sects
volume_slug: quattuor-sectis
editor: Rudolf Buddensieg
year: 1883
pages: "284.23–288.20"
divisions: "cap. 12 (heading 'CAP. XII. 1' at 284.0); part 1 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "895 words; 889 confirmed by Fordham or the vote; 6 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n403–n407 (printed p. = leaf − 119)"
status: draft
---

# *De quattuor sectis novellis*, chapter 12, part 1: [TITLE]

## ¶1 · 284.23–285.2

> [p. 284] Restat finaliter tangere media, per que iste secte novelle servari² poterunt,³ etsi tradiciones hominum derelinquant. Non enim [p. 285] consonat legi Cristi, ut nobis videtur, homines occidere vel incarcerare, cum hoc, quod ex lege dei possent apcius castigari.

[ENGLISH]

## ¶2 · 285.3–285.9

> [p. 285] Ideo sepe dictum est, quod isti carceres, a principibus concessi⁴ istis ordinibus, iudicant, quod declinando a lege Cristi summe civilitati intendunt et suis fratribus faciunt sepe⁵ manifestam iniuriam. Ideo felix foret condicio, quod principes incarceracionem huiusmodi⁶ revocarent, cum sufficienter aliunde sint regna hominum carnifices, licet sine fructu religiosi huiusmodi ex falsa ypocrisi non taliter⁷ occidantur.

[ENGLISH]

## ¶3 · 285.10–285.22

> [p. 285] Debent itaque omnes hii novi ordines imprimis cognoscere,⁸ quod deus dispensat et precipit, quod sine consciencia dirumpant cathenas hominum et intendant libere secte Cristi.⁹ Quis, rogo, nisi stolidus anticristi discipulus haberet conscienciam super isto, quod cxcuciendo a se presumptam stulticiam vivat Cristo placencius secundum meliorem regulam? Et sic mutando votum in melius Cristus dispensat, sicut dispensat cum homine, qui vovit fratrem suum occidere et dimittit. Habiliores ergo de istis ordinibus possent secundum formam prehabitam admitti ad curam parochie, sic videlicet,¹⁰ quod expuant vestem tortoris et larvam dyaboli¹¹ et instruant populum pure secundum legem domini Iesu Cristi; in quo si defecerint vel in alio peccato¹² notabili, sunt cum moderamine expellendi.

[ENGLISH]

## ¶4 · 285.23–285.28

> [p. 285] Et istum punctum de prudencia rectorum¹³ huiusmodi debent domini regnorum notare eo diligencius, quo rectores¹⁴ illi sunt quasi anima populo ad ipsum secundum deum et hominem instruendum. Tales autem faciunt populum¹⁵ cristianum, excludunt perturbacionem regnorum et faciunt partes eorum secundu racionemm et humilitatem domini concordare.

[ENGLISH]

## ¶5 · 285.29–286.3

> [p. 285] Alii autem de istis ordinibus possunt esse inferiores presbiteri, alii iuvenum instructores et alii operatores, secundum quod deus [p. 286] ipsos moverit ad agendum. Paulus enim, qui fuit melior omnibus hiis,¹⁶ pro¹⁷ se et suis fratribus propriis manibus laboravit, ut patet Act. 20.¹⁸

[ENGLISH]

## ¶6 · 286.4–286.17

> [p. 286] Unde audivi de quodam fratre nobili remurmurante contra quendam doctorem de labore manuum et querente,¹⁹ cui laboricio secundum legem Cristi intenderet; alius autem refertur taliter yronice respondisse, quod vendat tunicam et emat gladium et hortando dominos²⁰ et²¹ sacerdotes ad pugnam aggrediatur cum illis et usque ad interfeccionem destruat cristianos. Michi autem videtur, quod querenti talem questionem particulariter falsam est taliter respondendum, quod servando religionem Cristi in principio vivat iuste et pulsando spiritum devotis²² precibus petat suum consilium, quomodo in humanis actibus est vivendum. Et si recte istam regulam²³ observasset, numquam talem privatum ordinem intrasset. Qui enim spiritu dei aguntur, in talibus unus vivit sic et alius sic, secundum quod deus eos limitaverit ad vivendum. Unde illud quod²⁴ est uni utilius, est alteri nocivius.²⁵

[ENGLISH]

## ¶7 · 286.18–286.23

> [p. 286] Et istud cognoscerent isti novi ordines introducti, quia per suas adinvenciones²⁶ novas sepe sunt contrarii voluntati et ordinacioni domini Iesu Cristi, cum sepe carent revelacione et racione, quando fratres suos obligant ad vivendum secundum suam privatam regulam, per quod ipsos sepe²⁷ privant gracia pro presenti et titulo beatitudinis pro futuro.

[ENGLISH]

## ¶8 · 286.24–287.2

> [p. 286] Ideo talia privata consilia sunt sepe contraria racioni.²⁸ Unde talis, de quo²⁹ petitur tale privatum consilium, non erubescat deo differre in³⁰ talibus et propriam ignoranciam humiliter confiteri, addendo, quod vivat iuste servando mandata³¹ et vivendo vitam [p. 287] sufficienter meritoriam petat a deo suo consilium, sic, quod ubique dei spiritu fiat ductus.

[ENGLISH]

## ¶9 · 287.3–287.7

> [p. 287] Unde speratur, quod persona hec³² disserens fundetur in lege dei et sua gracia ad dicendum talia agitetur. Quod si erraverit,³³ humiliter wlt corrigi et dei spiritu agitari, reputat autem, quod omnes persone harum sectarum quatuor nesciunt istam sentenciam impugnare.

[ENGLISH]

## ¶10 · 287.8–287.14

> [p. 287] Dicitur autem, quod secularis dominacio maxime pertinet³⁴ capiti³⁵ secte prime,³⁶ ad quod figuratur evidencia ex hoc, quod apostoli dixerunt Luc. 22: ecce, duo gladii hic³⁷ et Cristus respondit: satis est. Cum inquiunt: isti duo gladii sunt figuraliter due potestates,³⁸ scilicet secularis et spiritualis, manifestum est, inquiunt, quod utraque pertinet sancto Petro et per idem³⁹ cuicunque pape, Petri legittimo successori.

[ENGLISH]

## ¶11 · 287.15–288.2

> [p. 287] Sed contra hec nuda verba audivi instancias primo per hoc, quod secundum Augustini regulas non valet saltus a literali sensu scripture ad sensum misticum,⁴⁰ nisi ille⁴¹ sensus misticus sit alicubi⁴² fundatus. Cum igitur⁴³ iste sensus misticus de duplici potestate clavium sancti Petri nullibi sit fundatus, videtur, quod iste sit⁴⁴ paralogismus⁴⁵ sophisticus false dictus. Similiter non dicitur in ewangelio, quod Petrus sit succinctus duplici gladio, sed ‘duo gladii sunt hic’,⁴⁶ quod est probabile esse de uno⁴⁷ vel utroque gladio in⁴⁸ manu secularis persone. Quis ergo saltus,⁴⁹ si duo gladii sic sunt ibi, quod⁵⁰ uterque fuit pertinens sancto Petro, et sic potest dici, quod Petrus percuciens cum gladio accepit illum ad tempus a ministro aliquo, qui cum apostolis [p. 288] est coniunctus, et sic fuit suus ad usum, sicut equs conductus dicitur esse ad tempus equs hominis conducentis.

[ENGLISH]

## ¶12 · 288.3–288.8

> [p. 288] Et hoc videtur Cristum docere, quando docuit Petrum ponere gladium suum in vaginam. Si autem hii duo gladii ad sensum expositum sint gladii sancti Petri, hoc videtur esse maxime⁵¹ pertinens, quod sint sui ad ipsos⁵² secundum legem ewangelii regulandum. Et notaret⁵³ papa non movens homines ad taliter pugnandum.

[ENGLISH]

## ¶13 · 288.9–288.15

> [p. 288] Similiter Petrus et ceteri apostoli ex hac levi evidencia huius textus non fuerunt moti ad sic exercendum post instruccionem spiritus sancti gladium temporalem. Ideo videtur, quod iste sensus ab instruccione maligni spiritus sit exortus.⁵⁴ Cum ergo Petrus sepe figuravit totam personam militantis ecclesie, que⁵⁵ argucia dyabolica, eciam si Petrus habuit duos gladios, quod ipse habuit temporalem huiusmodi⁵⁶ potestatem!

[ENGLISH]

## ¶14 · 288.16–288.20

> [p. 288] Notum quidem est logicis, quod sicut iste pater est tuus⁵⁷ et tamen non est tuus pater, sic hec potestas est tua, cum omnia sint iustorum, et tamen non est potestas tua. Et ewangelium non dicit: iste est gladius tuus, hoc est, hec potestas tua,⁵⁸ demonstrando potestatem brachii secularis.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 284:
d [Carthusiensium, l. 1]: founded by Bruno of Cologne
e [Sanctimonialium, l. 1]: viz. of pious women who formed a religious society, bound „certis, saepe nullis votis“; they are mentioned already by Augustine De Mor. Eccl. cap. 31; Hieron. Ep. 22, 48; Basil. De Virg. and Gregor Dial. I, 4; II, 19; 23; 32.
---
38 in A is add. in mar.: Secta novella Carthusiensium A¹
39 privatos ACγ | privatus E
40 iniuriam ACE | iuriam γ
41 ipsas ACE | ipsos γ
42 observandum Cγ | observandam AE
43 extollere CEγ | excellere A
44 hoc CEγ | hac A
45 tam ACγ | causa E
46 profecisset CEγ | proficisset A
CAP. XII.
1 XII C in mar. | the number of the chap. not given in AEγ
2 servari CEγ | servare A
3 poterunt AC | poterint γ | potuerunt E

p. 285:
---
4 concessi ACγ | concessis E
5 f. s. ACE | s. f. γ
6 i. h. ACγ | h. i. E
7 taliter ACE | om. γ
8 cognosere CEγ | om. A
9 in A is add. in mar.: Modus deserendi sectam A¹
10 videlicet C | valet AEγ
11 in A is add. in mar.: Cappe sunt vestes tortoris et larve dyaboli A¹
12 peccato AE,C¹ (?) in mar. | precio Cγ
13 in γ there is a correction before rect.
14 rectores AEγ | rectiores C
15 populum ACE | mo. γ

p. 286:
CAP. XII.
a [20, l. 3]: v. 33—35; cp. also I Cor. 4, 12; I Thess. 2, 9; II Thess. 3, 8; Act. 18, 3
b [gladium, l. 7]: cp. Luc. 22, 36
---
16 om. h. E | om. hiis omnibus ACγ
17 pro ACE | per γ
18 20 ACγ | 2 E
19 querente Cγ | querenti AE
20 dominos CEγ | dominas A
21 et ACE | ac γ
22 dev. ACE | sanctum dev. γ
23 i. r. ACγ | r. i. E
24 qu. CEγ | idem qu. A
25 est un. ut. e. al. noc. ACγ | uni melius est alteri nocivius E
26 adinvenciones CE | advenciones Aγ
27 sepe ACE | se γ
28 racioni ACγ | racione E
29 quo ACγ | qua E
30 in ACE | de (cr. out & ud., above it in by γ¹) γ
31 mandata is in γ corrected at by γ¹

p. 287:
c [disserens, l. 3]: viz. Wiclif, the author, cp. below note i
d [prime, l. 9]: i. e. to the Pope, cp. above p. 173 and 243
e [22, l. 10]: v. 38
---
32 hec ACE | om. γ
33 erraverit ACγ | erraverunt E
34 pertinet CEγ | competit A
35 capiti ACγ | om. E
36 s. p. ACE | p. s. γ
37 in the margin of C there are at this place a hand-mark and the numbers 144 56
38 due pot. ACγ | due potestates due E
39 idem ACE | consequens γ
40 in A is add. below the col.: Non valet saltus a literali sensu ad misticum A¹
41 ille C | iste AEγ
42 s. a. AE,C (here transposed by marks) | a. s. Cγ
43 igitur Cγ | ergo AE
44 sit ACγ | om. E
45 paralogismus ACE | paraloismus γ
46 sed d. g. s. hic ACγ | sunt duo gladii (ud.) E, but in mar. sed duo gladii sunt hic E¹
47 e. de u. CEγ | de u. e. A
48 ut. gl. in ACγ | de ut. gl. esse in E
49 saltus CEγ | status A
50 ibi quod ACγ | ibique om. E

p. 288:
f [docuit, l. 3]: cp. John 18, 11; Matth. 26, 52
g [3, l. 26]: c. 5
---
51 e. m. ACγ | m. e. E
52 ipsos ACγ | tempus E
53 notaret AE | vocaret (?) Cγ
54 exortus AC | extortus Eγ
55 que ACE | qua γ
56 ha. te. hu. AE,C (here transposed by marks) | hu. ha. te. γ
57 tuus AEγ | tuuus C
58 tua ACγ | est tua E
59 si ACγ | ipsam si E
60 dyabolus ACE | dyabolicus γ
61 vic. CEγ | sit (cr. out & ud.) vic. A
62 ante ea Cγ | annea E | antea A
63 reliquerat C | relinquerat AE | relinquerit γ | in A is add. without a mark of ref. below the col.: Paulus sine licencia pape deserit (?) sectam suam phariseorum A¹
64 adh. pure simpl. AC | simpliciter adh. pure E
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 12-b: write to `/Users/wilsonpruitt/wyclif/chunks/quattuor-sectis/wyc-quattuor-sectis-12-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-quattuor-sectis-12-b
work_la: De quattuor sectis novellis
work_en: On the Four New Sects
volume_slug: quattuor-sectis
editor: Rudolf Buddensieg
year: 1883
pages: "288.21–290.6"
divisions: "cap. 12 (heading 'CAP. XII. 1' at 284.0); part 2 of 2, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [johnwiclifspole01wyclgoog, latinworks28wycl, tesseract]
check: "267 words; 265 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks28wycl, leaves n407–n409 (printed p. = leaf − 119)"
status: draft
---

# *De quattuor sectis novellis*, chapter 12, part 2: [TITLE]

## ¶1 · 288.21–289.5

> [p. 288] Ideo hec evidencia huius textus est nimis stulta, eciam si⁵⁹ dyabolus⁶⁰ ipsam fecit. Ideo studere debent catholici, si quilibet papa sequens sit legittime vicarius⁶¹ sancti Petri. Ideo non obstantibus talibus fictis evidenciis oportet sensum domini semper stare. Ideo est maior evidencia, cum Paulus fuit ante ea⁶² phariseus, ut patet Philipp. 3 et sine dispensacione papali sectam illam reliquerat,⁶³ adherens pure simpliciter⁶⁴ secte Cristi, quod licitum est [p. 289] phariseis nostris hodie sic⁶⁵ facere ex auctoritate domini Iesu Cristi, non petita⁶⁶ a romano pontifice alia licencia speciali. Et confirmatur per hoc, quod sponsa vovens votum, quod nec sibi ad commodum nec sponso cederet⁶⁷ ad honorem, debet votum illud auctorizante sponso statissime⁶⁸ irritare.

[ENGLISH]

## ¶2 · 289.6–289.10

> [p. 289] Cum ergo quilibet cristianus debet esse sponsa Cristi, nec votum tale sibi privatum cedat ad⁶⁹ commodum nec sponso ecclesie ad honorem, videtur, quod auctorizante domino debet citissime irritari, et specialiter ex hoc, quod diminuit caritatem ad Cristum et ecclesiam, sponsam suam, sic superflue onerare.

[ENGLISH]

## ¶3 · 289.11–289.16

> [p. 289] Similiter, ut patet ex fide scripture ad Gal. ceremonie legis veteris, que sunt longe maioris auctoritatis, cessare debuerunt,⁷⁰ ut cedant ewangelio Iesu Cristi, ergo multo magis tradiciones ceremoniales hominum cessare debent propter hoc ewangelium, cum plus ab ipso distrahunt, quam⁷¹ observancie⁷² legis veteris, que ordinate sunt a deo, ad sensum ewangelicum preparandum.

[ENGLISH]

## ¶4 · 289.17–289.19

> [p. 289] Et sic obviandum⁷³ est aliis erroribus contra fidem scripture, dato⁷⁴ tamen semper,⁷⁵ quod si⁷⁶ hic obvians erraverit, wlt errorem suum humiliter revocare.

[ENGLISH]

## ¶5 · 289.20–289.21

> [p. 289] Et ista indigesta materia balbutita⁷⁷ potest movente dei gracia esse medium ad ecclesie prodessendum, etc.⁷⁸

[ENGLISH]

## ¶6 · 290.1–290.6

> [p. 290] De quatuor sectis novellis et de eorum erroribus ecclesie infectivis.⁷⁹ Pilexct sutrcatat de orquaut Seicts livenols& ed oeurm buerirros eclsiece feinticuis diesut mgiastaro haionem Wcliffe.⁸⁰

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, read from the plate; line numbers are the printed page's)

```
p. 288:
f [docuit, l. 3]: cp. John 18, 11; Matth. 26, 52
g [3, l. 26]: c. 5
---
51 e. m. ACγ | m. e. E
52 ipsos ACγ | tempus E
53 notaret AE | vocaret (?) Cγ
54 exortus AC | extortus Eγ
55 que ACE | qua γ
56 ha. te. hu. AE,C (here transposed by marks) | hu. ha. te. γ
57 tuus AEγ | tuuus C
58 tua ACγ | est tua E
59 si ACγ | ipsam si E
60 dyabolus ACE | dyabolicus γ
61 vic. CEγ | sit (cr. out & ud.) vic. A
62 ante ea Cγ | annea E | antea A
63 reliquerat C | relinquerat AE | relinquerit γ | in A is add. without a mark of ref. below the col.: Paulus sine licencia pape deserit (?) sectam suam phariseorum A¹
64 adh. pure simpl. AC | simpliciter adh. pure E

p. 289:
h [Gal., l. 11]: cp. cap. 3, 25; 4, 3; 10—11; 5, 1
i [obvians, l. 18]: i. e. Wiclif, the Author, cp. above, note c p. 287
---
65 sic ACγ | est E
66 petita E | petito ACγ
67 cederet ACγ | cederent E
68 statissime Cγ | strictissime AE
69 s. p. c. ad AC | p. s. c. ad E | p. c. s. ad γ
70 debuerunt Cγ | debuerant AE
71 quam AE | quoniam Cγ
72 observancie CEγ | abservancie A
73 obv. AC | humiliter obv. Eγ
74 dato Cγ,E, but. in mar. is add. docto E¹ | docto A | in C is add. in mar.: Protestacio
75 t. s. ACγ | s. t. E
76 si CE | om. Aγ
77 balbutita C | balbucita AEγ
78 prodessendum etc. CE | prodessendum, Amen Aγ, in A is add. in mar.: hic deest capitulum. This notice is not correct: (1) in all the codd. only these 12 chapp. are given, (2) cp. the beginning of chap. XII, p. 284: restat finaliter tangere; cp. the same form, for instance, De nova Praev. Mand. cap. VIII above, p. 145 and in some other places, (3) cp. the concluding words: Et sic obviandum est aliis erroribus contra fidem scripture, which by sic and aliis reproduce the total impression, and are meant as the conclusion of the piece. I believe A was deceived by its original, in which, as in E, another shorter work was closely connected with the present Tract (in E the short Sermo pulcher: Dominus vobiscum follows).

p. 290:
---
79 this note only in C
80 i. e. Explicit tractatus de quatuor sectis novellis et de eorum erroribus ecclesie infectivis editus a magistro Johanne Wicleff | Explicit tractatus de quatuor sectis novellis et eorum erroribus ecclesie infectivis A | Sermo pulcer E (here the text goes on without any interruption) | without Expl. γ., here after leaving a small blanc space | De Fundacione Sectarum follows.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **10** (pp. 278–281): p. 278 *X.*; p. 278 *Luc.*; p. 279 *Unde*; p. 279 *Iesum*; p. 281 *in*; p. 281 *Iesu*; p. 281 *infundatas.*; p. 281 *XI.*
- **11** (pp. 281–284): p. 281 *in*; p. 281 *Iesu*; p. 281 *infundatas.*; p. 281 *XI.*; p. 284 *Carthusiensium*; p. 284 *XII.*
- **12-a** (pp. 284–288): p. 284 *Carthusiensium*; p. 284 *XII.*; p. 285 *Iesu*; p. 286 *laboricio*; p. 286 *Iesu*; p. 287 *duo gladii*; p. 287 *Petri nullibi sit fundatus,*
- **12-b** (pp. 288–290): p. 289 *Iesu*; p. 289 *Iesu*; p. 289 *etc.*
