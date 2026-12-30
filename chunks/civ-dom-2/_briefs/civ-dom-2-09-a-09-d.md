# Translation brief: civ-dom-2 09-a–09-d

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-09-a.md chunks/civ-dom-2/wyc-civ-dom-2-09-b.md chunks/civ-dom-2/wyc-civ-dom-2-09-c.md chunks/civ-dom-2/wyc-civ-dom-2-09-d.md` once and fix what it reports.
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
   Wave 4: rectificare ecclesiam = set right · erarium regis = treasury · apostolicus (pope's title) = pope · regulares = regulars · vicarii chori = vicars · translacio bonorum = transferring · remissio (observance) = laxity · crapula = surfeit · firmarium = infirmary · gula (organ) = gullet · inbrigacio = embroiling · carta caritatis = charter of charity · Higden's book.chapter numerals are often corrupt: keep the print, give Loserth's volume and page in the note.
   Wave 5: racio formalis = formal account · signa (equivoca) = terms · tenuacio, perforacio, spissare (shield of faith) = thinning, piercing-through, thicken · ius omagii = the right of homage · peccatum primarium = primary sin · vindicare agros = claim · reductivus = which leads back · prima veritas = the first truth · institucio Cesaris / Christi = the institution of Caesar / of Christ · Wyclif's long quotations (Bernard, Higden, Gratian) are often damaged in this MS: where the source is in the local PL (grep -l a distinctive phrase in ~/patrologia/sources/pl/tei/*.xml), compare it before calling a place obscure; mend the English from the source with a T note.
   Wave 6: correpcio fraterna = fraternal correction, bare correpcio = reproof (side by side) · modus corripiendi hortative / coactive = by way of exhortation / coactively · accomodatorie = by way of loan · omagiarius = liegeman · contemptus regis = contempt · convenire (at law) = sue, inpetere = implead · castigamen, castigacio = chastisement · ianitor, lector, exorcista, acolitus = doorkeeper, reader, exorcist, acolyte · superstes = now living · purgacio = purgation · degradacio sensibilis = perceptible degradation · iudex secularis = secular judge.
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

## Glossary (the 1564 rows these chunks use; the full file is GLOSSARY.md)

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
| sponsa / sponsus | bride / bridegroom | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| universitas fidelium | the whole body of the faithful | |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| iuvencula | young girl | The church militant as Christ's young bride; kept apart from the Song's *adolescentula* "young maiden" (DR). |
| prepositura | office of superior | The abstract beside *prepositi*. |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| panis / vinum | bread / wine | |
| calix | chalice | The Douay word (1 Cor. 10:16). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| canoniste | canonists | Beside *decretiste* "decretists". |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| pseudofrater; pseudofratres | false friar; false friars | Kept apart from *pseudomonachus* "false monk". |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. |
| in circulo (of the host) | in a round | The round form of the host. |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. |
| sanctificacio | sanctification | |
| glossa; glossator | gloss; glossator | The ordinary gloss on the canon law and its authors. |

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
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| affeccio proprietaria | proprietary affection | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| curatus | curate | In the old sense: a priest with the cure of souls. Note at first occurrence per work. *Blasph.*: bare *curatores* (the parish clergy) are the same office, "curates", tagged here; the *curator* row is kept for *curator domorum* / *curatoris officium* (close-out 2026-12-25). |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| clerus cesareus | the caesarean clergy | Wyclif's term for clergy in secular office. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| prescripcio | prescription | The legal title by long use. |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| legalitas | legal standing | |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. (80 sites, *secular-*). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. |
| papa | pope | |
| commercium; commercari | trade; to trade | |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. |
| religiosi | the religious | Members of the orders. |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| perquisitum | acquisition | Property acquired, not inherited (the legal term). |
| contribules | countrymen | Lev. 25:17 (DR). |
| privilegiandus | the one to be privileged | |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. |
| leges ecclesie | the laws of the church | |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. |
| tyrannisare | tyrannize; play the tyrant | |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | |
| tyrannus | tyrant | |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. |
| conquestus | conquest | |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. |
| diffamare | defame; (of good report) spread abroad | By sense: ch. 8 uses both and the note at first use says so. |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. |
| rebellio penalis | penal rebellion | The flesh's rebellion as the penalty of sin (Rom 7); a C note at first use. |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regulus | kinglet | |
| virga / baculus | rod / staff | Wyclif contrasts them; where a Douay verse gives "staff" for *virga*, a note. |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| nomina transcendencia | transcendent names | |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| raptor | robber | With *predo*. |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| accidia | sloth | |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| ex equo | on equal terms | Wyclif defines the qualifier at 127.31 ff.; one rendering needed. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. |
| curatores animarum | curators of souls | beside prepositi animarum (rendered with the prepositi row, superiors of souls). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| dux (exercitus) | general | the pope as general of the church militant. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| sophisticari | to play the sophist | |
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
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| propositio copulativa / disiunctiva | conjunction / disjunction | Not "copulative proposition" (T. p. 365). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| formido (*sine / cum formidine*) | misgiving | The scholastic "fear of the opposite" that qualifies assent; "fear" only where it is plainly the emotion. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| incommunicans / incommunicantes (*nature*) | that do not communicate (with one another) | None predicated of, or shared with, another (Godhead, body, soul). Not "incommunicable": keep the participle. |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. |
| natura | nature | |
| persona | person | |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. |
| sancti | the saints | The fathers. |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. |
| copulative (adv.) | conjunctively | |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| sophistice | sophistically | |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| minoracio | lowering | |
| humiliacio | humbling | |
| regnacio | reigning | |
| humanitus | humanly | |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. |
| pars discretiva | discrete part | |
| animare | animate | The argument turns on it (45.30–46.4). |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| ampliativus | ampliative | Beside *ampliacio*. |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| peiorare / peioracio | make worse / worsening | |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| pretericio | being past | |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). |
| libere contradictorie | freely, as between contradictories | |
| peccabilis | able to sin | |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). |
| passionatus | subject to passion | |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| accidentatus | subject to accidents | |
| in recto / in obliquo | in the direct case / in an oblique case | |
| passibilis | passible | |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| significatum | significate | Kept apart from *signatum* "thing signified". |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| concepcio (figure) | conception | The grammatical figure. |
| reputacio | estimation | |
| accidens | accident | The category; *accidit* "befalls". |
| humanitacio | humanation | |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. |
| exemplaria / exemplata | exemplars / things exemplified | |
| res secunde intencionis | things of second intention | |
| complexio | complexion | The mixture of qualities. |
| materia proxima / remota | proximate / remote matter | |
| personari | be made a person | |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| negacio (constituent of the person) | negation | The moderns' account: a person = nature + negation of dependence. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| accidens absolutum | absolute accident | Quantity and quality, against relative accidents. |
| beatificabilitas | beatifiability | |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| nomen appellativum | appellative name | |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| incommunicabilis existencia | incommunicable existence | Richard of St Victor's definition of person. |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| accidens sine subiecto | accident without a subject | |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| incompetens; incompetencia | unfitting; unfittingness | Not "incompetent". |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| loyca (of speaking about the sacrament) | logic | The manner of speaking, as against the teaching (*sentencia*); the argument of ch. 2 turns on it. |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| accidentalitas | accidentality | Beside *substancialitas*. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| utrobique | on both sides | In citation formulae and argument. CONTEXTUAL in *Civ. dom.* I (wave 20): on both sides / in both cases / in every case, by the range. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| qualitas prima | first quality | Hot, cold, wet, dry. |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| qualitas secunda | second quality | Beside *qualitas prima*. |
| non communicans (of times) | not communicating | Of times with no common part. |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | |
| principative | principatively | Beside *principaliter*. |
| intuicio | intuition | Beside *visio intuitiva*. |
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
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| tyrannis | tyranny | the noun beside the ruled tyrannus and tyrannisare. |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. |
| diffamacio | ill repute | noun of diffamare; defamation suggests the act of slander. |
| portancitas | burden-bearing | non-classical; the ass and camel figure. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). |
| practica / praxis | practice | against contemplacio / speculacio. |
| animacio | animation | the giving of animal life in generation. |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| policia iudicialis / regalis | the judicial polity / the regal polity | the two polities of chs. 26–28, rule by judges against rule by kings; adjective kept literal so the pair reads as one. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| reatus (ultimati supplicii) | liability (to the last punishment) | follows the ruled reatus pene, liability to punishment. |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| filii imitatorii | imitating sons | the adjective beside the ruled filii imitacionis. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| filii populi | sons of the people | children born out of wedlock in English law. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tribuere | hand out | kept apart from dare and donare in the giving argument. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| malediccio / maledicere | curse / to curse | Wyclif's second sense of excommunication (precans malediccionem); Ps. 108:28 Douay curse. |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| clavis consciencie | the key of conscience | the first of the two parts of the judicial power, in the court of penance. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| prefeccio | appointment (to office) | kept apart from prepositura and provisio. |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| pseudosentencia | false teaching | pairs with sentencia (teaching). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| testium deposicio | the deposition of witnesses | ch. 4's first claimed ground of lordship. |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| completivus | completive | the law of Christ completive of all laws. |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. |
| honorificencia | honouring | effectual honour. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| prefectura | command (the office of one set over others) | no row; paired with natura as a ground of love. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| latitudo (dignitatis) | latitude | the schoolmen's range of degrees within a quality. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| prefectus (of an assembly) | the one in charge | he who assigns seats; kept apart from the ruled prefectura command. |
| edificatorius | that builds up | adjective of the ruled edificacio building up. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| conquestor | conqueror | beside the ruled conquestus. |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| prefeccio (spiritual / secular) | headship, or keep appointment with a C note | the row's appointment fits awkwardly where two kinds of rule are contrasted. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| inpropriare (improperare) | reproach | the abbot's reproach of seculars' ignorance. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| infamia | ill fame | the noun beside the fama row (infamis disreputable); kept apart from diffamacio ill repute. |
| presentacio / presentare | presentation / present | to a benefice. |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| tenere in capite | hold in chief | tenure in chief; the king as the pope's tenant. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| consilium reputacionis cum formidine | a counsel of estimation with misgiving | counsel resting on opinion, built from the reputacio and formido rows. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| circumpalpitare | flutter about | of seduced seculars. |
| pseudocristiani | false Christians | the print's word, kept apart from pseudochristus false christ. |
| incomunicabilis (of the excommunicate) | one not to be communicated with | Matt. 18:17; communion sense, not the unshareable row. |
| carnifex | butcher | the warrior who kills without authority. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| professio | profession | the vow of an order, recurring through the book. |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. |
| strictitudo | strictness | the founders' particular austerities. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| excusacio | excuse | the friars' three excuses for silence. |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. |
| religio communis | the common religion | Christ's religion against the private religions. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| parcitas | sparingness | parce vescatur, parcitas limitata. |
| palliator | cloaker | by the palliacio row. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| capitales ecclesie | heads of the church | the great men of the church. |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| accidentari | be subject to accidents | the verb beside the accidentatus row. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| glossa extraordinaria | the extraordinary gloss | Wyclif's jibe at the glossa ordinaria. |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. |
| pater spiritualis | spiritual father | ACD pater familias. |
| pseudopropheta | false prophet | Douay, 2 Pet. 2:1. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). |
| evidencie arundinee | reed-like evidences | the devil's three frail proofs. |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. |
| materiatum | what is made of matter | the effect of the material cause. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. |
| significancia (panis et vini) | signifying | beside signancia (its row). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| inpeticio (heresis) | impeachment (of heresy) | the commons' accusation. |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. |
| percuntacio | question | Arnulf's five questions. |
| conpalpitare | grope | of Guitmund's uncertain teaching. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| obmutescencia | silencing | the noun of obmutescere, after 1 Pet. 2:15. |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| novitas (privata) | novelty | the founders' and Peter's private novelties. |
| incomposite | incompositely | the sacrament without composition, pure nothing. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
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
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| trahere in consequenciam | draw into an inference (C note: make a precedent) | keeps the consequencia row (inference, never consequence). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| pseudosatellites | pseudo-satellites | Antichrist's false henchmen; untagged. |
| pseudoapostoli | pseudo-apostles | against veri Christi apostoli. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. |
| parcitas (usibilium, alimentorum) | scantiness | the measure of evangelical poverty. |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| testificacio (gracie) | testimony | the three signs of grace. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| strictitudo (penalis) | strictness | already ruled as strictitudo usus strictness of use; extend to strictitudo alone. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| palliatus (sollicitudo palliata) | cloaked | participle beside the ruled palliacio / palliare. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| incomposibilis | incompossible | the consummate happiness cannot stand with riches. |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| instinctus | instinct | special promptings of those who hold primacy. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| officium laycale | lay office | what a cleric in sacred orders may not return to. |
| semiviri (print semivoleros) | half-men | the editor's correction, translated. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| conquirere | acquire | kept apart from conquestus (conquest); no row. |
| subministratorie | as under-ministers | beside the ministratorie / administratorie rows; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| decertacio | contest | no row. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| degradari (ab ordine clericali) | be degraded | put down from the clerical order; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| muliebre consorcium | the company of women | the clergy's celibacy. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| rite (adverb) | duly | Wyclif argues from each rite in the Institutes; beside ritus rite. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| lucrum | profit | plain gain from trade, kept apart from questus (gain). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| zelus / zelare | zeal / be zealous | Augustine's zelus domus Dei; Douay zeal (Ps. 68:10, John 2:17). |
| perquisicio / perquirere | purchase / purchase | the land lawyers' perquisitum, acquisition other than by inheritance. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| commestio | eating | the eating of Ps. 68:10; Latin shown. |
| deposicio / depositor | deposition / deposer | the noun of all three senses (heavenly, evangelical, civil deposition); depositor of God and the devil. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| futuricio | being future | the pair of the pretericio row (being past). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. |
| columba (the church) | the dove | Song 6:8; the editor glosses columbe i.e. ecclesie. |
| prefeccio (God's setting man over things; the pair of utilitatis accepcio) | setting-over | neither the appointment nor the headship row fits; it answers to prefecerit at 340.42. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. |
| removens prohibens | what removes a hindrance | FitzRalph's term behind the corrupt ex remanente prohibens. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| natura infecta | infected nature | fallen nature, from which polity is brought in. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| discipulatus laycalis | lay discipleship | under the discipulatus row. |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| reatus (consimilis) | liability | the reatus pene row extended to the bare noun (a like liability). |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| columpne ecclesie | pillars of the church | Peter and Paul (Gal. 2:9). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| persona parcialis | partial person | a member of the aggregate convent, against the convent taken categorematically. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. |
| ethimologia / derivacio | etymology / derivation | the grammarians' method the chapter rejects. |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| scolasticus | the schoolman | untagged; recurs as a type. |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| deteriorare | worsen | kept apart from peiorare make worse, beside the deterioracio row. |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| discoliter | frowardly | adverb beside the discolisare row (turn froward). |
| exclaustrales | those outside the cloister | the opposite of claustrales; confessores exclaustrales. |
| omnivolens | all-willing | beside omnipotens, omnisciens. |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| pseudodoctor | pseudo-doctor | beside pseudopropheta; doctor kept as doctor. |
| pseudoantichristi | pseudo-antichrists | so printed. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| exclaustrales (verb vivere exclaustrales) | live outside the cloister | beside the exclaustrales row. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| fabrica (spiritualis) / edificium | building / edifice | the fabrica (Dei) row's handiwork does not fit Augustine's building figure; edificium kept apart. |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. |
| remissibilitas | remissibility | against perpetuitas. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. |
| delictum | offence | Douay's word at Rom. 5:18. |
| flagicium | shameful deed | Augustine's flagitium, beside the facinus row (misdeed). |
| subiectari | have its subject (in) | the verb of subiectum. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| peccabilitas | peccability | beside the pronitas row. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| concupiscibilis | the concupiscible [power] | faculty psychology. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| difficultacio | making-difficult | noun of the difficultare row. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. |
| voluntas signi | the will of sign | the schools' term against the will of good pleasure; no row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| christicola | worshipper of Christ | no row. |
| executores (testamenti) | executors | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| purgatorium | purgatory | no row. |
| conbeatificare / commereri | be blessed together / merit together | soul and body; no row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| fidelitas (to a king) | fealty | argument turns on fealty and faithfulness; G note. |
| concutere (clergy) | do grave violence to | Douay's word at Luke 3:14 turned against kings. |
| exponere (temporalia, vasa sancta) | lay out | spend or pledge; kept apart from exponere expound (23.28, 29.29). |
| libertus | freedman | Roman law, then of every creature before God. |
| in dominico | in demesne | held in one's own hands. |
| recuperare (noun) | recovery | what the buyer may get back at law. |
| accio (competit accio) | action (an action lies) | legal sense; not accio the category. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| purgative / invasive | by way of purging / by way of attack | the two defences against a charge of heresy. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| pax triplex / pax suprema | threefold peace / the highest peace | of the inhabitant with God, neighbour and self. |
| sacerdotes causa conquestus | priests the cause of a conquest | recurring argument from the Chaldeans. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| remissio (of observance) | laxity | not remission of sins or of a quality; C note. |
| crapula | surfeit | no row. |
| inprovide | without forethought | of his own conclusion; C note. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| tenuacio, perforacio, spissare (fidei) | thinning, piercing-through, thicken | the shield figure. |
| conpaccio (seminea) | compactness | faith without gaps. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| commendacio (retinenda) | a thing entrusted | not praise; C note n. 18, Latin doubt. |
| vindicare (agros) | claim | not the vindicare row (avenge). |
| reductivus (ecclesie ad statum) | which leads back | adjective of the lords' and preachers' work of reform. |
| prima veritas | the first truth | of Christ. |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| institucio Cesaris | the institution of Caesar | the endowment, against Christ's institution. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| de sorte Dei (clerici) | of God's portion | clerus from the Greek for lot. |
| avaricia proditoria | traitorous avarice | with the proditor row. |
| modus corripiendi (hortative, coactive) | manner of reproving (by way of exhortation, coactively) | the chapter's division. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| castigamen | chastisement | with castigacio. |
| inpetere (debitores) | implead | at law. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| purgacio (in capitulo, sinodo) | purgation | canonical purgation. |
| degradacio sensibilis | perceptible degradation | the bishop's rite, against degradation by sin. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| practisare | reckon with | literally put into practice; C note. |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| logica baptiste / logica divina | the logic of the Baptist / the divine logic | Wyclif's name for tropical predication: John denies he is Elias in person, Christ grants he is Elias in figure. |
| obieccior (deo) | more set against God | comparative of obiectus; sense uncertain. |
| electores | electors | the cardinals who elect the pope; recurs through ch. 3. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| inpetracio | impetration | grants obtained by petition at the curia. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| vocatus (vocato patrimonio, vocata membra, vocatos vicarios) | so-called | Wyclif's ironic participle. |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| obiective (pati) | as the object | suffer as the object of the stoning; A abiective. |
| accidentaliter | accidentally | set against substancialiter in the account of the Oxford condemnation. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. |
| consensus sextuplex | the six kinds of consent | beside consensus quintuplex. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| commenta (sua, of Antichrist) | fabrications | the commentum (mendacii) sense, not commenta scripture. |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| patencia | plainness | the plainness of the danger; A potenciam. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| penitencia pecuniaria | money penance | penance commuted for money; taxant plays on the canons' penitencie taxate. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| discolus | froward | beside the ruled discolisare (turn froward); Douay 1 Pet. 2:18. |
| pseudo-episcopi | pseudo-bishops | beside the ruled pseudocardinales (pseudo-cardinals). |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. |
| persecutor (peccati) | persecutor | agent noun beside the persecucio row; Grosseteste's argument turns on it. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| paternitas spiritualis / affinitas spiritualis | spiritual paternity / spiritual affinity | the canonists' impediment, asked of confessor and penitent. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| vindicacio | avenging | the noun beside the vindicare / vindicta row (A reads benediccio at 181.16); kept apart from vendicacio claim. |
| rector | rector | the beneficed curate, set against the simple priest; no row. |
| sacerdos parrochialis / simplex | parish priest / simple priest | the unbeneficed priest serving under the rector; no row. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| opera misericordie (spiritualia / corporalia) | works of mercy (spiritual / corporal) | the seven doubled; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| sortilegium / sortilegus | sortilege (lot-casting) / lot-caster | fraternities as a lot cast for salvation; no row. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| ecclesia popularis | the people's church | set against the clergy's tithes; no row. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| strictitas | strictness | BC strictitudinem both times; render as the strictitudo row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| convians (conviantes) | fellow wayfarers | beside viator (wayfarer) and viantes; no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| sacratores accidencium | hallowers of accidents | Wyclif's name for the priests of Baal; beside consecratores accidentis and the sacrare row. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| equivocantes | the equivocators | those who call the host bread only equivocally; beside equivoce and equivocacio. |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| pseudo-officiarius | pseudo-officer | beside the officiarius row; no row. |
| proceres | great men | kept apart from the magnates row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| implicacio (secularis) | entanglement | from 2 Tim. 2:4 implicat, Douay entangleth; no row. |
| lapsus cesareus | the caesarean fall | the church's fall by the caesarean endowment, beside tradicio cesarea; no row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| curator (domorum; curatoris officium) | curator | kept for the play with curatus; only curatores animarum has a row. |
| affabilitas | affability | Grosseteste's term for Christ's bearing; no row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| cum moderamine | with moderation | the manner of exposing vices; no row fits. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| subterfugere (dicere) | shrink from (telling) | Paul's non subterfugi is Douay have not spared; G note. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| patria (of a limiter) | district | not homeland; contracta has the same English. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| imposicio sophistica | sophistical imposition | the giving of a name; beside imposicio primaria. |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. |
| verba adulterina; ordines adulterini | adulterous words; adulterous orders | one word with adulterare in 2 Cor. 2:17 and with the adulterous generation of ch. 4. |
| capitulum infame | disreputable chapter | a chapter of vices, as a convent's assembly; infamis by its row. |
| pietas (against Douay godliness) | piety | the comment turns on what is owed to a mother; G note. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| concomitancia mulierum | company of women | not the eucharistic concomitancia concomitance. |
| infatuare, stultificare | turn foolish, make a fool of | kept apart, as Wyclif pairs them. |
| propinare | give to drink | the poisoned cup. |
| passio (1 Pet. 5:9) | affliction | Douay, carried into the comment; not suffering or being-acted-on. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| solvere Iesum | dissolve Jesus | Douay at 1 John 4:3, kept in the comment; the union row has loose. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| egestas | neediness | apart from paupertas poverty and inopia destitution. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| increpare in confuso | rebuke in an indistinct way | under confuse / confusus. |
| confundere (actum intellectus) | make indistinct | under confuse, not confound or trouble. |
| accusacio confusa | indistinct accusation | against a man named. |
| scolaris | scholar | apart from scolasticus the schoolman. |
| reatus (of the persons rebuked) | guilt | as at 24.13; the reatus rows have liability, so untagged. |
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
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| exclaustraliter, exclaustralis | outside the cloister | adverb and adjective beside the exclaustrales row. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| inconsentaneus | who does not consent to | opposite of the consentaneus row. |
| asinare | ride an ass | no row; T note. |
| equitatura | riding | the prelates' mounted state; no row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| similare excusacionem | feign an excuse | simulare, not assimilari. |
| capitale crimen | capital crime | the crime of the head; capitalis has several rows. |
| convincere (verba sophistica) | convict | the liar-shown-guilty sense of the convincere row, of words. |
| adulterinus (signum) | adulterous | as the verba adulterina row; of the contrived sacraments. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| absolutoria potestas | the absolving power | beside absolucio; no row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| magnanimitas (dei) | magnanimity | with our emendation misericordie. |
| magnificencia (inanis) | magnificence | no row. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| profectus (militancium) | progress | what torments Satan; no row. |
| prodere (fidem) | declare | not betray here. |
| instancia (multorum) | urgency | the row's second sense, C note 02 n. 11. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| pseudodiscipulus | false disciple | beside pseudoclerici. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| corpus iuris | the body of law | the legists' phrase as a parallel; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| predestinacio | predestination | only predestinatus and gracia predestinacionis have rows. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| fides historiaca | faith of the history | the narrative of Gal. 2 as a thing believed; C note. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| nominetenus fideles | faithful in name only | by the nominetenus clerici row; here of the Latins. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| futura contingencia | future contingents | the schools' term, here touching the pope himself; C note. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| pseudopredicantes | false preachers | no row. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| secunda pax, tercia pax | second peace, third peace | of man with himself, with God (Civ. dom. I, 436–437). |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| medicina | medicine | the remedy against the two popes; recurs, no row. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| sortes | Socrates | the logicians' stock individual; G note. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| compassibilis | compatible | of the two religions that can stand together; set against contrarie and repugnat. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| quidam dominus (dompnus) | a certain Dom | the unnamed opponent of *Rel. priv. II*, a monk: *dompnus* in the parallel text, *Sermones* III no. 29; under the dominus row; T note. Revised 2026-12-29, was "a certain lord". |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| licenciare | to license | verb of the licencia row. |
| comparere, comparicio | appear, appearance | answering a summons in person. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| formido (ad peccandum) | fear | the plain emotion, not the misgiving of the formido row; C note 07 n. 1. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| commercacio (symoniaca) | (simoniacal) trading | beside commercari trade. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| fides (dare fidem suam) | give one's faith | belief and pledge at once; C note. |
| sathan / sathanas | Satan | the adversary, set apart from dyabolus; no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| cantus, cantacio | chant, chanting | of the choir office; no row. |
| securare | assure | verb beside securus secure; no row. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| a pena et a culpa | from punishment and from guilt | The formula of the plenary indulgence. *culpa* is "guilt" in it, "fault" elsewhere. Volumes before *Pol. Works* II vary ("penalty", "fault"). |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| tribuere (opus corpori) | attribute | the hand out row belongs to giving. |
| tribuere (premia, vindictas) | render | of God's justice, after the Institutes row. |
| affeccio superaddita | affection added over and above | the second unity of a body; C note. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| scelus; sceleratissimus | villainy; most wicked | kept apart from crimen crime and facinus misdeed. |
| reprehendere | rebuke | sixth kind of consent; redarguere varies between rebuke and refute in the rows. |
| impossibilire | make impossible | rare verb. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| dantes fidem (evidencie) | that give faith | beside the facere fidem row (produce faith); C note. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| prioratus | priorate | the office of prior; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| securitas, securus | security, secure | assurance of salvation, third of the triad better, easier, more secure; no row. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| discrasiare | to distemper | verb of the discrasia and discrasiatus rows. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| dominus supremus | the supreme lord | beside capitalis dominus chief lord in the same sentence. |
| opera viva, vivacia | living works | against dead signs; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| perquirere (sibi) | acquire | of stipends and of the world; not the perquirere purchase row (land). |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| clerus sophisticus | sophistical clergy | with predicatores sophistici sophistical preachers (263.21). |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| purgacio, expurgare | purging, purge | of a sect; no row. |
| patrie (of college fellows) | countries | home districts; by the patrie plural row, note 8. |
| electi | the elect | beside predestinati; no row. |
| evidencia quietans | evidence that gives rest | no row. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| simpliciter (adherere) | plainly | by the simpliciter viventes row, not the logical one. |
| infectivus | which infect | by the inficere family. |
| sapiencia (the gift) | wisdom | fixed by the card from Isa. 11:2; no row. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. |
| clemencia (trinitatis, sancti spiritus) | clemency | kept apart from misericordia mercy and pietas piety. |
| derivare (humano generi) | pass down | our emendation dirivatum for divinatum; T note. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| sapiencialis (noticia) | that belongs to wisdom | adjective of the gift; no row. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| robustitas | robustness | kept apart from fortitudo, which it counterfeits. |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| conviventi (convivens) | one who shares the common life | C note 07 n. 3. |
| patrie (plural, communities) | countries | of peoples beside gilds and towns, not the heavenly *patria*; districts possible; C note. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| omnivolus | all-willing | variant form of the ruled omnivolens. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| extremum (relacionis) | extreme | either of the two terms of the espousal. |
| subintrare | enter in | of statutes and of the sects; one word for the echo. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| facere fidem | produce faith | carry conviction; C note. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| non est fides quod; tamquam fidem | it is not faith that; as faith | a thing held as of faith, against citra fidem; kept literal, no article. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| culpabiliter | blameworthily | adverb of the culpabilis row. |
| producere (a syllable) | lengthen | prosody; no row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| observancia | observance | beside servancia; observare = observe, servare = keep; no row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| suscitator (bellorum) | stirrer up | no row. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| consciencia (homines habent conscienciam) | scruple of conscience | beside habere conscienciam super; C note. |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| culpabilis | blameworthy | kept apart from culpa fault. |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| detegere | to expose | "wipe away" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| mulier aliena | strange woman | Proverbs' figure. Pilot |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). |
| pseudomonachus | false monk | Kept apart from *pseudofrater* if it appears. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| pseudoprepositi | false superiors | |
| dii subterranei | gods beneath the earth | |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| cantaria | chantry | |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| potencia absoluta | absolute power | |
| amerciare; multacio | amerce; fine | Legal terms. |
| monstracio | muster | |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. |
| argumentum ad hominem | argument to the man | |
| pars quantitativa | quantitative part | |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). |
| falsarius | falsifier | The opponent's epithet. |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| pseudocardinales | pseudo-cardinals | |
| equivoce | equivocally | |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| responsalis | the respondent | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| precaria | precarial grant | Wyclif defines it (*Eccl.* 453.21). |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| rectiloqui | those who speak correctly | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| pseudoclerici | false clerics | Cf. *pseudomonachus*. |
| incompossibilis | incompossible | Beside *compossibilis*. |
| beatificacio | beatification | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| liga | league | |
| affeccio naturalis / deliberativa | natural / deliberative affection | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| palliacio; palliare | cloaking; to cloak | |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| pseudochristus | false christ | Matt. 24:24 (DR "false Christs"). |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which.; qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| decretiste | decretists | The commentators on Gratian. |
| officiarii | officers | |
| religiositas | religiousness | |
| trahere in consequenciam | draw into a precedent | The legal idiom; *consequencia* stays "inference". |
| primogenitura | primogeniture | |
| criminosus | criminous man | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| Pseudo (as a noun) | the Pseudo | Wyclif's name for the false pope of the eleven conditions (ch. 6). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| sessiva / sesina | seisin | *Sesina* the spelling at *Incarn.* 33. So the manuscripts (Loserth 170.8, *ita cod.*); feudal possession that perfects a title. |
| pseudopapa | pseudo-pope | Cf. *pseudocardinales*. |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| discrasia | distemper | Physicians' term. |
| media (of an argument) | middle terms | |
| policia | polity | |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| eleccio passiva / activa | passive / active election | |
| equivocacio | equivocation | |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). |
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
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| pallium privilegii | cloak of privilege | Kept apart from *palliacio* "cloaking". |
| sacramentum cesareum | caesarean sacrament | Ironic. |
| interludium | interlude | |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. |
| pseudopontifices | false pontiffs | Cf. *pseudoclerici*. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| persona populi | the person of the people | |
| dominativa forma | lordly form | After *potestas dominativa*. |
| latitudo (of a quality) | latitude | The intension/remission term. |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| gravandi | those to be charged | |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| postponere | set aside | "put after". |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| fingere (a miracle) | feign | "imagine". |
| narrare | relate | |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| precavicio | precaution | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| evangelisacio | preaching of the gospel | |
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
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). |
| absolvere; absolucio | absolve; absolution | |
| obiectus (noun) | objection | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| infecte (loquendo) | imperfectly | C *logice* in another hand. |
| concordancie (legum) | concordances | |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 09-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-09-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-09-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "83.20–87.37"
divisions: "cap. 9 (heading 'CAPITULUM NONUM.' at 83.0); part 1 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1237 words; 1236 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n90–n94 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 9, part 1: [TITLE]

## ¶1 · 83.20–84.10

> [p. 83] Ex istis patet quomodo intelligendi sunt doctores, sive iuris divini sive canonici, in hac parte; dicit enim Hugo De Sacramentis libro, II parte II, capitulo penultimo quod iusticia illa que terrene potestati in subiectis data est, quinque modis determinatur, secundum personam, secundum causam, secundum modum, secundum locum et tempus. Secundum personam, ut seculari iudici in personam laycam, si peccaverit, manum mittere licet, in clericum non licet. Et sequitur: Si iudex secularis in personam ecclesiasticam manum mitteret, violaretur iusticia. Patet ex dictis quod intelligitur non licere iudici seculari mittere manum in clericum, nisi in causa civili vel in defectu iudicis ecclesiastici vel auctoritate ecclesie, modo et ordine puniendi limitato seculari iudici diligentius observato. Absit quod nude intelligatur tam eximium doctorem intelligere [p. 84] negative simpliciter quod non licet iudici seculari in aliqua causa vel casu possibili iudicare clericum vel punire. Sed oportet notare terciam circumstanciam, scilicet modum iudicandi et ordinem cause, et subintelligere quod non licet sibi punire clericum modo sibi limitato et ordine pretermisso, ut si episcopus conqueritur se non sufficere castigare rebellem vel ipsum esse hereticum ecclesie infectivum vel si deest propter accidiam, favorem sive pecuniam ipsum corripere, iudex secularis potest legitime ad punicionem illius procedere.

[ENGLISH]

## ¶2 · 84.11–84.29

> [p. 84] Alius tamen est modus et racio hic et ibi, quia iudex spiritualis punit eum secundum modum et racionem qua legi Christi contrarius, et sic ad Dei iniuriam vindicandum et pacem primariam reformandum. Iudex autem secularis punit eum secundum modum et racionem qua legi humane contrarius et pacis reipublice perturbator; et sic in eadem causa possunt hii iudices cognoscere secundum dispares raciones. Aliter enim non diceret decretum XXIII, questione V: Sunt quedam enormia flagicia que pocius per mundi iudices quam per ministros et rectores ecclesiarum vindicantur, sicut est, cum quis interficit pontificem apostolicum, episcopum, presbiterum sive diaconum: Huiusmodi reos reges et principes mundi dampnant; ergo non sine causa gladium portant, qui talia scelera diiudicant. Sunt enim maxime constituti propter homicidas raptores, ut et illos dampnent et alios suo timore compescant. Et sequitur: Rex debet furta cohibere, adulteria punire, impios de terra perdere, parricidas et periuros non sinere vivere, filios suos non sinere agere.

[ENGLISH]

## ¶3 · 84.30–85.13

> [p. 84] Ex quo patet quod rex habet universalem potestatem regnicolas suos corripere, servato tamen utroque modo et ordine castigandi, scilicet quod cognoscat causam prius quam iudicet, quod reguletur per sacerdotes iudicando, quod postposito fastu, invidia et avaricia iudicet pro honore Dei et bono publico; et servatis istis nulla iurisdiccio confunditur, sed utraque commixta cum alia roboratur. Sed ne sensibiles turbentur in loyca, et mundani clerici dicant cum Hebreo iniuriante proximo: Quis te constituit principem et iudicem super nos? Exod. [p. 85] II, 14, et sic inveniant excusaciones in peccatis, notanda est illa celestis loyca quod omnia que fuerunt vel erunt sunt aput Deum presencia, et tunc sine formidine inpugnacionis sophistice (ut proximo capitulo tangitur) est dicendum, quod Christus et sancti apostoli, sancti pape et doctores ecclesie, qui olim sunt mortui pro suo tempore, docent nos verbo, opere et exemplo quomodo debemus in iudiciis et correpcionibus nostris procedere. Ipsi enim nunc sunt de ecclesia triumphante, et habemus scripta eorum in quibus audimus voces, quas proferunt suo tempore; et auctoritate, doctrina et precepto eorum debent domini seculares causam et iura Christi defendere, licet omnes sacerdotes iam superstites obmutescant.

[ENGLISH]

## ¶4 · 85.14–86.5

> [p. 85] Unde ne videar illam sentenciam ex novitate logice sine auctoritate iuris confingere, ecce canon XXIV, questione I, ubi Leo papa sic loquitur: Manet igitur Petri privilegium, ubicunque ex ipsius equitate fertur iudicium, nec nimia est vel severitas vel remissio, ubi nichil mihi erit solutum vel ligatum, nisi quod Petrus beatus aut ligaverit aut solverit. Ex istis verbis patet mediatis implicari quod beatus Petrus est pro suo derivans mediate quicquid iam fecit ecclesia virtute clavium. Sancti igitur patres iam mortui instruunt ecclesiam in agendis, illi, inquam, docent quod iudices ecclesiastici debent inprimis Deo intendere, secundo veritatem cause cum suis circumstanciis diligenter discutere, et tercio ad eius honorem secundum dona spiritus diffinire. Alia autem accessoria vel consequencia debent intendere secundario vel confuse. Quocontra iudex secularis tamquam animalis homo debet post fidem primo omnium utilitatem reipublice distincte intendere; secundo probacionem et defensionem parcium diligenter discutere, sed tercio iuste ad utilitatem ecclesie iudicare. Et cum spiritus quieti secundum principia Aristotelis sunt sedes sensuum et sessione quieta disponunt animam ad scienciam et doctrinam, docentur iudices iudicare sedendo exemplo multiplici tam novi quam [p. 86] veteris testamenti, ut sic obiectum sue iusticie clare considerent. Unde cum suis circumstanciis prudenter examinent et tercio condicionaliter sine rancore, cupiditate vel personali differencia secundum instinctum iudicis supremi sentencient.

[ENGLISH]

## ¶5 · 86.6–87.9

> [p. 86] Unde si iudices nostri sequentes hanc regulam deposuissent debite dacionem subditis dominandi et cupiditatem questum temporalium cumulandi, nunquam surrepsisset in ecclesia pro iurisdicione tanta contencio. Sed quia clerici debent scire acute discutere et de spiritualibus se intromittere plus quam iudices seculares, ideo racionabiliter Christus ordinat hec duo in spiritualibus, licet concurrencia secundum modum, materiam et execucionem in ecclesia condistincta. Non enim potest esse iustum civile iudicium nisi concurrente vel precedente spirituali iudicio ecclesiastico regulante, sed e contrario bene potest, unde licet tam iudex ecclesiasticus quam civilis debet finaliter honorem Dei et edificacionem sponse Christi intendere; prior tamen tamquam intellectus non egens sensibus, ecclesiasticus tamquam ab istis consideracione distincta incidit et instar ordinis nature ad particularia et sensibilia condescendit; secundus vero econtra tamquam animalis homo adminiculo sensuum eliciens sensibiles veritates ad magis nota nature ascendit. Et patet quod in adulterio, heresi et quolibet tali crimine notorio possunt iudices seculares sine confusione iurisdicionem cognoscere. Sicut enim persone divine absolute necessario absque confusione propter raciones dispares debent cognoscere ecclesiasticos instruendo et iniuriam Dei cognoscendo et execucionem punicionis corporalis seculari iudici tribuendo, sic secularis in hiis que ad penam corporis pertinent ecclesie ministrando; utrobique tamen lucrum personale spirituale vel vindictam proprie iniurie precavendo. Et patet conclusio Apostoli I, Cor. II, 15: Spiritualis homo iudicat omnia, cum iudiciorum quoddam sit universale, quoddam particulare, quoddam propinquum et quoddam remotum, ut Aristoteles secundo Phisicorum III° distinguit de causa. [p. 87] Nam, Christus, Apostolus et ceteri sancti iudicaverunt iudicio universali remoto de quolibet causa futura, dantes iudicia que sunt nobis maxima iudicandi, ut dicitur Cor. V, 2: Auferte malum de medio vestri. Et ad Rom. I, 32: Qui talia agunt digni sunt morte, non solum qui faciunt ea, sed eciam qui consenciunt facientibus. Et ad Titum III, 10: Hereticum hominem post primam et secundam correpcionem devita; et sic de multis iudiciis similibus.

[ENGLISH]

## ¶6 · 87.10–87.37

> [p. 87] Ex quibus posteriores patres sumpserunt sua iudicia et hinc propter ista iudicia et que ex illis complebunt finaliter vocantur iudices seculi universitatem tribuum fidelium iudicantes. Licet autem politicis sensibus non sapiat ista sentencia, est tamen propria et exemplans sentenciam de suis iudiciis. Ista itaque iudicia, quia spiritualia sunt, nulli recto iudicio sunt obnoxia nec alicui iurisdiccioni contraria. Patet sic: Caritative corripere et evangelium predicare est per se bonum, sed omne tale de quanto fuerit multiplicius et copiosius, de tanto est melius, ergo nemo debet multiplicacionem huiusmodi boni prepedire. Confirmatur: Impediat Petrus racionaliter bonum huiusmodi propter iurisdicionem vel privilegium speciale. Contra: si bonum huiusmodi cum omnibus bonis iam positis procederet, tunc ex vi communionis sanctorum cuilibet bonum accresceret. Nemo debet impedire in se bonum huiusmodi, ergo Petrus non racionabiliter impediret bonum huiusmodi propter privilegium vel commodum personale. Quod si dicatur exinde correpcionem vel predicacionem hinc possibilem impedire, revera tunc repugnat casui, quod quis hec sciens caritative tunc predicet vel castiget, cum de lege caritatis sit humilitas, qua evangelicus honore preveniat et preferat digniorem. Tolle ergo ignoranciam pseudoapostolorum et cupiditatem pecunie et pone fraternam caritatem utrimque et hortentur atque ministrent utrobique christiani sine limitacione iurisdiccionis sicut fecerunt apostoli in ecclesia primitiva.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 86: *III°* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 83:
9. Cod.: clerus; correxit in marg.
9, 10. Textus: dedignatus; correxit in marg.
23. In marg.: Que.
33. In marg.: Hugo dicens laicum non posse mittere manum in clericum, quomodo intelligitur.
---
21. Cf. Hugonis de S. Victore Opp. pars II, De Sacramentis, lib. II, pars II (ed. Migne), pag. 420 et seqq.

p. 84:
20. In marg.: Flagicia enormia.
21. Cod.: iudicantur.
---
19. Decreti Secunda Pars, Causa XXXIII, Quaest. V, cap. XXXIX.
27. Ib. cap. XL.

p. 85:
1. In marg.: Mundani clerici.
18. Cod.: nimia sive. In marg.: Petrus beatus adhuc ligat aut solvit quomodo; ib. Cod.: nihil cum.
20. Hic locus corruptus esse videtur. Mediatis; cod.; meᵗⁱˢ.
---
2. De Dominio Divino, pp. 106, 128.
15. Decreti Secunda Pars, Causa XXIV, Quaest. I. cap. V.

p. 86:
31. sic. Cod.: et.
33. In marg.: personale.
---

p. 87:
25 In marg.: Bonum.
35. Cod.: utrumque.
---
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 83: quod iusticia illa que terrene potestati in subiectis data est, quinque modis determinatur, secundum personam, 2b secundum causam, secundum modum, secundum locum et tempus. Secundum personam, ut seculari iudici in personam laycam y si peccaverit, manum mittere licet, in clericum non licet. | Si iudex secularis in personam ecclesiasticam manum mitteret, violaretur iusticia. | Degradatur clericus per peccatum morlale. | Hugo dicens laicum non posse mittere manum in clericum, quomodo intelligitur.
p. 84: Sunt quedam enonnia | ot\'encGs.fl a g~ lcia aue pocnis per mundi ntdices quam per mnustros | et rectores ecclesiarum vindicantur, sicut est, cum quis interficit pontificem apostolicum, episcopum, presbiterum sive diaconum: Huiusmodi reos reges et principes mundi dampnant; ergo non sine causa gladium portant, qui talia scelera diiudicant. Sunt enim maxime constituti propter | homicidas raptores, ut et illos dampnent et alios suo timore compescant. | Rex debet furta cohibere, adulteria punire, impios de terra perdere, parricidas et periuros non | sinere vivere, filios suos non sinere agere. | Qjuis te constituit principem et iudicem super nos? | Flagicia enormia.
p. 85: Manet igitur Petri privi- | legium, \ ubicunque ex ipsius equitate fertur iudicium y nec nimia est vel severitas vel remissio, ubi nichil mihi erit solutum vel ligatum, nisi quod Petrus beatus aut ligaverit | aut solverit. | Judices ecclesiastici tria facere | Judex secularis similiter.
p. 86: Spiritaalis homo indicat omnia,3b | Seculares debent regulare seculare iudicium. | He that desires | the office of a • • , • btskop, | desir n*ork 8 °° d
p. 87: Auferte malum de medio vestri. | Qui talia agunt digni sunt morte, non solum qui faciunt ea, sed eciam qui consenciunt facientibus. | Hereticum hominem post primam et secundam correpcionem devita; | Aaron et Ur vobiscum, si quid natum fuerit questionis referetis ad eos. | te Crete ut ea que desunt corrigas et constituas per civitates presbiteros, sicut ego disposui tibi. | cum tn. | est ex.
```

---

## Chunk 09-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-09-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-09-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "87.38–91.4"
divisions: "cap. 9 (heading 'CAPITULUM NONUM.' at 83.0); part 2 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "870 words; 870 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n94–n98 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 9, part 2: [TITLE]

## ¶1 · 87.38–88.16

> [p. 87] Per hoc patet responsio ad argumenta capta ex operibus secularium dominorum. Narrat enim Gregorius [p. 88] in Registro libro V et Epist. XXIX et ponitur in canone XI, questione I, Sacerdotibus, ubi post evidenciam multiplicis reverencie sacerdotibus exhibende, cum vocantur dei et angeli in scriptura, narratur quomodo Constantinus libellos accusantes episcopos, coram eis vocatis incendit dicens: Ite et inter vos causam vestram disponite, quia dignum non est ut nos iudicemus deos. Et addit Carnotensis in suo Policronicon, libro IV, capitulo III, quod imperator verebatur patrum crimina, vel convicia publicare et Cham reprobi filii malediccionem incurrere, qui patris verenda non texit. Talia sunt multa dicta, ut quod Constantinus videns presbiterum feminam cognoscentem pallio suo subtegeret. Et Rabanus dicit quod si videris sacerdotem ponentem manum suam in gremio mulieris, debes supponere quod benedicendi gracia illud fecit.

[ENGLISH]

## ¶2 · 88.17–89.34

> [p. 88] Hic sunt pro ultimo tria dicenda per ordinem: Quod sicut sacerdotes sancti sunt precipue venerandi, sic sacerdotes perversi acutissime sunt arguendi. Patet de duobus senioribus presbiteris quos Daniel, nec episcopus nec presbiter, condempnavit Dan. XIII. Et in novo testamento de Petro, quem Christus vocavit Sathanam propter peccatum, quo contra voluntatem Dei pietate ceca consuluit, Math. XVI. Quia igitur nos miseri nullam vel modicam sanctitatem in nobis percipimus, ideo non debemus reverencias vel honores hominum ex dignitate sacerdocii affectare. Secundo patet quod huiusmodi dicta vel facta principum devotorum non sunt trahenda in consequenciam vel legem perpetuam; patet ex hoc quod quotlibet leges (ut patet de superius allegatis) docent quomodo seculares debent in quotlibet casibus sacerdotes eciam episcopos acutissime castigare, sicut et leges Constantini patenter edocent, et sacerdotes nostri iudices hoc practisant, cum ex deposicione laycorum inferiores [p. 89] presbiteros de lapsu carnis, ut clamat populus, stricte multant; quod non facerent per hec media, si omnis accusacio sacerdotis per laicum sit iniusta. Non ergo tenetur laicus de precepto Domini sic detegere hec peccata. Tercio dico quod hec dicta et facta doctorum et principum possunt bene et meritorie fieri ab eisdem. Patet, quia potest illis innotescere aliunde quod accusacio sacerdotum sit falsa, quod taccio et communicacio cum mulieribus sit pudica et quod castis et devotis sacerdotibus, sicut fuit in primitiva ecclesia, sit tractacio affabilis et commendacio laudabilis devocionis et virtutis incerte amplius nutritiva; sicut enim diversis complexionibus, etatibus et regionibus conpetunt dispares medicine, sic diversimode morigeratis oportet tractare, ut docet Augustinus IV De Doctrina Christiana et exemplificat Samaritanus noster qui infudit vinum et oleum vulneribus semivivi. Unde beatus Bernhardus super Cantica Sermone XL, declarans quomodo hoc vinum et oleum ex botro Cypri processerat, sic loquitur: Si amas dominum Jesum toto corde et tota anima tua et tota virtute tua: numquid si videris eius iniurias contemptumque terre, ullatenus equo animo pateris? minime, sed mox arreptus spiritu iudicii et spiritu ardoris tamquam potens crapulatus a vino repletus zelo Finees, dices cum David: Thabescere me fecit zelus tuus, quia obliti sunt verba tua inimici tui; et cum domino: zelus domus tue comedit me etcetera. Vinum ergo est fervidissimus zelus iste expressus de botro Cypri et calix inebrians Christi amor, denique Deus noster ignis consumens est et propheta ignem dicebat de excelso missum in ossibus suis, eo quod divino amore flagraret. Habens ergo ex superno amore oleum mansuetudinis et ex divino amore vinum emulacionis securus accede ad sanandum vulnera illius qui incidit in latrones, piissimi Samaritani optimus imitator.

[ENGLISH]

## ¶3 · 89.35–91.4

> [p. 89] Et ex istis patet quod proximi nec sunt oleo peccatorum liniendi nec zelo vindicte vel temporalibus commodis [p. 90] puniendi; et patet diffuse illa sentencia XXIII, questione IV, unde in fine concluditur: Ex hiis omnibus colligitur quod vindicta est inferenda, non amore vindicte sed zelo iusticie: non ut odium exerceatur sed ut pravitas corrigatur. Unde videtur michi hodie quod, mundo declinante ad avariciam et excusacionem consorcii in peccatis, acuendum sit vinum correpcionis exemplo Christi et sanctorum pro honore suo zelancium et non multiplicandum oleum peccatorum ex sinistro conceptu operum piorum principum. Quo supposito quod recte fierent non debent trahi in consequenciam exemplarem. Respiciat ergo christianus ad leges ecclesie a sanctis doctoribus congregatas et ista capiat pocius in exemplum quam facta particularium principum. Nam XXIII questione VIII narrat canon quomodo Johannes papa VIII sic scribit duci Demago de piratis: Licet, inquit, credi possit quod te nolente illi navigantibus insidientur, quia tamen a te posse conprimi dicuntur, nisi eos conpescueris, innoxius non haberis. Scriptum quippe est, qui crimina que potest emendare non corrigit, ipse committit. Numquid credimus, supposito quod aliqui predictorum piratarum fuerint sacerdotes, papa concesserit sibi licenciam puniendi. Verisimile est quod sic, ut papa hodie in causa propria concessit cuilibet potenti licenciam invadere et captivare singulos Florentinos. In omnibus istis consideremus dictum Crisostomi super Mathaeum Omelia XVII, ubi notat quomodo Finees non texit palio sed arrepto pugione perfodit Hebreum et Moabitiden coeuntes; patet historia Num. XXV. Et hinc dicit, ut meminit Psalmista CV, 30: Cessavit quassacio, et reputatum est ei ad iusticiam. Et post multa exempla vindicte finaliter concludit: Respiciamus ergo non solum ad operam sed ad tempus, ad causam, ad voluntatem, personarum quoque differenciam, et quantacunque alia illis accidunt diligentissime requiramus. Non enim possumus aliter ad veritatem pervenire; licet enim in novo testamento peccatores puniendi sunt micius quam [p. 91] in antiquo, tamen sicut non est fundabile quod in suo peccamine sunt fovendi, sic non est fundabile quin sint acute gracia vindicandi Dei iniuriam ad eorum medicinam et purgacionem ecclesie cum moderamine castigandi.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 87:
25 In marg.: Bonum.
35. Cod.: utrumque.
---

p. 88:
---
2. Decreti Secunda Pars, Causa XI, Quaest. I, cap. XLI.
8. Joannis Saresberensis, postea ep. Carnotensis, Polycrat. lib. IV, cap. III, (Opp. III p. 224 ed. Giles). Jnvenitur et in chronica Martini et in Decreto: Si invenirem clericum vel religiosum cum muliere turpiter agentem, ipsum, ne ab aliis videretur, mea chlamide cooperirem. M.M. Germ. S.S. XXII, 414.
14. Hunc locum in libris Rabani non inveni.

p. 89:
8. In textu: accio; correxit in marg.
---
15. S. Augustini Opp. tom. III, p. I, p. 71 et seqq.
17. S. Bernhardi Opp. p. 1512.

p. 90:
19. Recte: habeberis.
---
2. Decreti Secunda Pars, Causa XXIII, Quaest. IV, cap. LIV. Gratianus.
16. Ib. Quaest. VIII, cap. XII.
23. Cf. Cont. Eulogii Historiarum, a. 1374.
27. Joh. Chrysostomi super Matth. Omelia XVII. Decreti Secunda Pars, Causa XXIII, Quaest. VIII, cap. XIV.

p. 91:
25. Cod.: propalanda.
39. Secundum argumentum in cod. deest. Sed loco supra memorato Plerumque eadem exempla nec alia serie leguntur. Quare error pocius scribentis quam autoris suspicandus est.
---
21. Recte: Plerumque Causa II, Quaest. VII, cap. XXVII. Gratianus.
27. Ibidem.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 87: Auferte malum de medio vestri. | Qui talia agunt digni sunt morte, non solum qui faciunt ea, sed eciam qui consenciunt facientibus. | Hereticum hominem post primam et secundam correpcionem devita; | Aaron et Ur vobiscum, si quid natum fuerit questionis referetis ad eos. | te Crete ut ea que desunt corrigas et constituas per civitates presbiteros, sicut ego disposui tibi. | cum tn. | est ex.
p. 88: Ite et inter vos causam vestram disponite, quia dignum non est ut nos iudicemus deos. | imperator verebatur patrum crimina, vel convicia publicare et Cham reprobi filii malediccionem | incurrere, qui patris verenda non texit. | si videris sacerdotem ponentem manum suam in gremio mulieris, debes supponere quod benedicendi gracia | illud fecit. | amat filium | aut filiam super me, non est me dignus
p. 89: Si amas dominum | Jesum toto corde et tota anima tua et tota virtute tua: numquid si videris eius iniurias contemptumque terre, ullatenus equo animo pateris? minime y sed mox arreptus spiritu iudicii et spiritu ardoris tamquam potens crapulaius a vino repletus ^elo Finees, dices cum David: Thabes- | cere me fecit ^elus tuus, quia obliti sunt verba tua inimici tui; et cum domino: ^elus domus tue comedit me etcetera. Vinum ergo est fervidissimus ^elus iste expressus de botro Cypri et calix inebrians Christi amor, denique Deus noster ignis consumens est et propheta ignem dicebat | de excelso missum in ossibus suis, eo quod divino amore flagraret. Habens ergo ex superno amore oleum mansuetudinis et ex divino amore vinum emulacionis | securus accede ad sanandum vulnera illius qui incidit in Iatrones, piissimi Samaritani optimus imitator. | Principum devotorum facta et scripta de sacerdotali reverencia facienda tanguntur. | Aput homines impossibile est divitem regnum celorum intrare | Si quis | venit per Jidem ecclesie et non odit patrem et cetera, non potest esse meus discipulus. Illud enim odire | est affeccionem carnalem eorum postponere, de quanto impedirent a dileccione debita salvatori vel tardarent ab incessu in viis | domini.Et | Nota quod oporteat omnem discipulum Christi intrare religionem sensibilem, cum tunc nulli seculares fierent Christi discipuli et per consequens non salvandi. | Civile dominium quid esl. 16. | Ad discipulum Cliristi requisita.
p. 90: Ex hiis omnibus colligitur quod vindicta est inferenda, non amore vindicte sed ^elo iusticie: non ut odium exerceatur sed ut pravitas corrigatur. | possit quod te nolente illi navigantibus insidientur, quia tamen a te posse conprimi dicuntur, nisi eos conpescueris, innoxius non haberis. Scriptum quippe est, qui crimina que potest emendare non corrigit, ipse committit. | Finees non texit palio sed arrepto pugione perfodit Hebreum et Moabitiden coeuntes; | Cessavit quassacio, et reputatum est ei ad iusticiam. | Respiciamus ergo non solum ad operam sed ad tempus, ad causam, ad voluntatem, personarum quoque differenciam, et quantacunque alia illis accidunt diligentissime requiramus. Non enim possumus aliter ad veritatem pervenire; licet enim | in novo testamento peccatores puniendi sunt micins quam | Crisostomus ostendit factum Phinees cum declaracione. | Et qui non baiulat crucem suam et venit post me non potest esse meus discipulus, Crux enim | a cruciatu dicitur, | crucem Domini duobus modis baiulamus, aut cum per abstinenciam carnem affligimus aut per compassionem proximi necessitatem nostram effectualiter reputamus; | Qiii autem Christi sunt carnem suam crucifixerunt cum viciis et concupiscenciis. | turris est secura vite eminencia | terrenum edi- | ficium construendo expensas dispersas colligimus et | alienando consumimus, | damentum aliud nemo potest ponere preter id quod positum est) | Rursum iacientes | Crux a cruciatu. | exemplum secundus.
p. 91: peccamine suttt fovendi, sic non est fundabile quin sint acute gracia vindicandi Dei iniuriam ad eorum medicinam et purgacioncm ecclesie cum moderamine castigandi. | lte et inter vos | causas vestras disponite. | Spiritualis \bhomo iudicat omnia et ipse a nemine iudicatur. | non est ut nos iudicemus Deos; | Plerique ex hoc, | quod Cham patris pudenda non opperuit sed videndo monstravit, non prokibentur subditi ab accusacione prepositorum sed a prodicione. Aliud enim est prodere et aliud accusare; prodit | enim qui non probanda defert, accusat qui crimen reo presente iudici offert, probaturus quod intendit. | que post transitum maris rubri ympnum cantare meruit, | tamen quia murmuravit \ contra Moysen, eo quod Ethiopissam duxerat in uxorem, percussa est lepra a domino;
```

---

## Chunk 09-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-09-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-09-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "91.5–95.17"
divisions: "cap. 9 (heading 'CAPITULUM NONUM.' at 83.0); part 3 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1269 words; 1269 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n98–n102 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 9, part 3: [TITLE]

## ¶1 · 91.5–92.15

> [p. 91] Per hec patet responsio ad narracionem decreti dicta Constantini referentis; patet, inquam, quod asserunt: Judices ecclesiastici qui causas sacerdotum accusatorum sufficienter discernent, ideo (iuxta dicta proximo capitulo) principes et domini seculares debent in tali casu relinquere causam criminis iudicio sacerdotum. Et hoc innuitur cum dicitur: Ite et inter vos causas vestras disponite. Et quoad negacionem iudicii patet quod intelligit de presbiteris eroicis quos scriptura Deos appellat; et de illis intelligit Apostolus, I. Cor. II, 15 dicens: Spiritualis homo iudicat omnia et ipse a nemine iudicatur. Unde sic loquitur imperator: Dignum, inquit, non est ut nos iudicemus Deos; oportet enim ad hoc quod iudicium cause presbiteri sit devolutum ad iudices seculares quod excidat a moribus et condicione deorum. Et quoad verbum Carnotensis additum ad gravandum, respondit decretum II, questione VII Plerique ex hoc, inquit, quod Cham patris pudenda non opperuit sed videndo monstravit, non prohibentur subditi ab accusacione prepositorum sed a prodicione. Aliud enim est prodere et aliud accusare; prodit enim qui non probanda defert, accusat qui crimen reo presente iudici offert, probaturus quod intendit. Quod notatur ex hystoria Gen. IX; quod Cham solus vidit pudenda patris, cum magna quidem prudencia sufficienti certitudine criminis ac probacione legali testium et simplici corripiendi animo est presbiter a subditis accusandus. Et per hec respondet decretum ad alia quinque argumenta quibus obicitur prelatos non debere a subditis accusari vel corripi; primum est de Maria sorore Moysi, que post transitum maris rubri ympnum cantare meruit, ut patet Exod. XV, tamen quia murmuravit contra Moysen, eo quod Ethiopissam duxerat in uxorem, percussa est lepra a domino; patet historia Num. XII; patet responsio, eo quod Maria imposuit temere crimen prophete in quo non infuit sibi crimen. Tercium argumentum est quod [p. 92] David I. Reg. XXIV dum fugeret a facie Saul latitans in spelunca in quam, cum Saul divertisset ad purgandum ventrem, David precidit oram clamidis, quod se fecisse postea dolendo penituit. Cum ergo Saul fuit a domino reprobatus, ex invidia persequebatur David humilem electum in regem et unctum a Domino, et cum ora clamidis racione unccionis non debuit sic prescindi, videtur quod subditi eciam religiosi non debent superiores suos criminis accusare. Nam purgacio ventris Saul significat egestionem peccati in opere productam ex contemptu nequicie in anima prelatorum. Respondetur iuxta decretum, quod hinc docemur non inmedia post abditam noticiam peccati prelati aut prepositi, prodere ipsum ecclesie sine sufficienti probacione testium de peccamine geminato, ut docet Veritas, Math. XVIII.

[ENGLISH]

## ¶2 · 92.16–93.4

> [p. 92] Quartum argumentum est quod cum archa domini reduceretur de Gabaa in Jerusalem, bobus recalcitrantibus cum archa inclinata est ac Oza levites cum manum adhiberet ut eam erigeret a Domino percussus est et interiit; patet historia II. Reg. 6. Per archam intelliguntur prelati, per Ozam subditi, per inclinacionem arche casus intelligitur prelatorum; videtur ergo quod subditi manum mittentes, ut superiores suos corrigant percussi a Domino debeant interire. Respondet decretum, notans primo quod aliud est inclinari vel descendere et aliud cadere. Nam Salvator inclinavit se, quando salvavit mulierem Joh. VIII. Scribebat in terra; et sepe descendit de montibus quos prius ascenderat. Quod autem ceciderit, non legitur hic vel ibi. Quando autem prelati humiliter condescendunt compacientes subditis recalcitrantibus sicut boves, levitesque superbi atque robusti ut Oza, indignantes de eorum humilitate ac misericordia qua conpaciuntur subditis, et volentes eos ad culmen mundane dignitatis erigere, a domino sunt percussi; quia Jac. II dicitur: Judicium sine misericordia erit illis qui nolunt facere misericordiam. Et sic Moyses Ethiopissam duxit in uxorem, cum predicator humili caritate peccatorem sibi copulat, ut ex eo sobolem bonorum operum gignat. Non, inquit decretum, hiis auctoritatibus subditi prohibentur ab accusacione [p. 93] prelatorum sed monentur ne reprehendant inprovide, ut subditi, videntes maiores nequicias prelatorum, contempnunt corripere. Minima quidem et levia quasi extremam oram clamidis sathagunt lacerare.

[ENGLISH]

## ¶3 · 93.5–93.12

> [p. 93] Quintum argumentum decreti est hoc: Nemo debet et specialiter infamis doctorem proprium diffamare, sed hoc contingeret, si subditus suum prepositum accusaret, ergo conclusio. Infames, inquit decretum, sunt omnes, qui doctorum suorum vitam reprehendunt vel accusant. Hiis, inquit decretum, taliter respondemus, non omnes prelati pro prelatis habentur, nomen enim non facit episcopum sed vita.

[ENGLISH]

## ¶4 · 93.13–93.20

> [p. 93] Unde Jeronimus ad Heliodorum: Non omnes episcopi sunt episcopi: attende Petrum, Judam considera, Stephanum suscipe, Nicolaum respice; non facit ecclesiastica dignitas christianum. Cornelius centurio adhuc ethnicus dono Spiritus Sancti mundatur, presbiteros Daniel puer iudicat. Non est facile stare in loco Petri et tenere locum iam cum Christo regnancium. Infatuatum sal ad nichilum prodest nisi ut proiciatur foras et a porcis conculcetur.

[ENGLISH]

## ¶5 · 93.21–94.15

> [p. 93] Ex quibus verbis videtur michi quod sicut rex, princeps vel dominus pro tempore quo est in mortali non sortitur nomen illius officii nisi nominetenus et satis equivoce, sic nec papa, episcopus, sacerdos vel clericus dum lapsus fuerit in mortale. Patet sic: Deest cuicunque tali pro tempore dignitas istius nominis quoad Deum; sed si habet dignitatem huiusmodi, oportet quod a Deo habeat; ergo deest tali pro tunc dignitas simpliciter. Unde Augustinus Omelia: VI Non omnis qui dicit: Pax vobiscum quasi columba est audiendus. Corvi quidam de morticinio pascuntur. Hoc columba non habet que de frugibus bene vivit. Unde sicut domini temporales stante approbacione in facie ecclesie, resurgentes a mortali, recuperant consequenter ad graciam civile dominium: sic sacerdotes, pape et episcopi, resurgentes ad graciam a mortali recuperant ex gracia Dei pristinam dignitatem, et quidquid fecerint, licet non sit eis meritorium vite eterne, dum [p. 94] illud faciendo peccant mortaliter, tamen sacra que ministrant interim, cum non virtute propria sed Dei hoc faciunt, satis rite prosunt ecclesie. Potestas quidem clavium stans cum peccato mortali in illis remanet sacerdocio exspirante; sicut noverunt illi qui sciunt quomodo distinguitur potestas clavium et dignitas sacerdotis. Nec foret sacerdos vel dominus ex istis dictis, quitquid fecerit conscius sibi ipsi, quia quamvis quilibet nostrum ignorat utrum amore vel odio sit dignus quoad predestinacionem vel prescienciam ad gaudium vel ad penam, sicut intelligit scriptura, tamen multi sciunt se esse in amore Dei et gracia secundum presentem iusticiam, quia nisi hoc scirent presumptuose et male facerent quodlibet opus suum. Fides enim que in hoc titubat est quodammodo incompleta.

[ENGLISH]

## ¶6 · 94.16–94.33

> [p. 94] Per hoc patet responsio ad sextum argumentum decreti. Paulus dicit: Seniorem te non increpaveris. Et respondit: Sed hec eius regula in eo est servanda, cum culpa seniorum suo exemplo non trahit ad interitum iuniorum. Ubi autem senior iuvenibus exemplum ad interitum prebet, ibi districta increpacione feriendus est. Nam scriptum est: Laqueus iuvenum omnes vos; et rursus: Maledictus puer centum annorum. Ex istis dictis beati Gregorii patet quod non licet subditum superiorem corrigere, nisi dum fuerit in gracia, superiori peccante mortaliter, et per consequens correptore existente gracia et dignitate seniore. Et sic exponit sanctus Thomas concordias legum que videntur sibi contrarie in hac parte. Unde decretum II, questione VII sic loquitur: Quod dicitur maiorum quispiam nullius minorum accusacionibus inpetatur; minores intelligendi sunt non ecclesiastica dignitate sed vita, et sic eadem intencione Paulus Petrum reprehendit qui princeps apostolorum fuit.

[ENGLISH]

## ¶7 · 94.34–95.17

> [p. 94] Ex istis patet quod superiores, eciam Romanus pontifex, possunt legitime a subditis eciam laicis accusari et corripi. Unde Leo IV. sic scribit Lodwico Augusto: Nos [p. 95] si inconpetenter aliquid egimus, et in subditis iuste legis tramitem non servavimus, vestro ac missorum vestrorum cuncta volumus emendare iudicio, quoniam si nos, qui aliena peccata debemus corrigere, peiora committimus, certe non veritatis discipuli sed (quod dolentes didicimus) erimus pre ceteris erroris magistri. Inde magnitudinis vestre clemenciam magnopere imploramus, ut tales ad hec que diximus perquirenda missos in hiis partibus dirigatis, qui Deum per omnia timeant et cuncta quemadmodum si vestra fuisset presens imperialis gloria diligencius exquirant. Ecce quomodo sanctus Romanus episcopus se submittit imperatorum examini et probat decretum hoc esse debitum, eo quod Balaam propheta ab asina nedum resistitur, sed post viva voce arguitur; et notet homo hystoriam Num. 22 ad exposicionem Bede super II. ep. Petri, que ponitur in Canone II, questione II, et videbit illam sentenciam.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 91:
25. Cod.: propalanda.
39. Secundum argumentum in cod. deest. Sed loco supra memorato Plerumque eadem exempla nec alia serie leguntur. Quare error pocius scribentis quam autoris suspicandus est.
---
21. Recte: Plerumque Causa II, Quaest. VII, cap. XXVII. Gratianus.
27. Ibidem.

p. 92:
2. Cod.: in ante quam deest.
3. Cod.: horam. In marg.: Arguitur quod clerus non est corrigendus per laicos et solvit.
---
23. Very loosely quoted.

p. 93:
9. Cod.: vitam in marg.
---
13. Ibid. Causa II, Quaest. VII, cap. XXIX Non omnis episcopi.
29. S. Augustini tractatu VI in cap. I Joannis. Et ponitur in Decreto: Non omnis Secunda Pars Causa II, Quaest. VII, cap. XXX.

p. 94:
---
16. Decreti Secunda Pars, Causa II, Quaest. VII, cap. XXVIII.
22. Is. XLII, 2.
29. Decreti Secunda Pars, Causa II, Quaest. VII, cap. XXXII et XXXIII. Gratianus.
34. The seventeenth article in the Conclusiones condemned by Gregory XI. See above I, pag. 269.
36. Decreti Secunda Pars, Causa II, Quaest. VII. cap. XLI.

p. 95:
1. Cod.: agimus.
2. Cod.: servamus.
8. Cod.: dignitatis. In marg. Leo papa IV. submittit ‹se› correccioni. In red ink: Sacerdotes possunt legitime a subditis eciam a laicis accusari et corrigi.
33, 34. sicut — penas in marg.
---
15. Recte: Decreti Secunda Pars, Caussa II, Quaest. VII, cap. XXXI.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 91: peccamine suttt fovendi, sic non est fundabile quin sint acute gracia vindicandi Dei iniuriam ad eorum medicinam et purgacioncm ecclesie cum moderamine castigandi. | lte et inter vos | causas vestras disponite. | Spiritualis \bhomo iudicat omnia et ipse a nemine iudicatur. | non est ut nos iudicemus Deos; | Plerique ex hoc, | quod Cham patris pudenda non opperuit sed videndo monstravit, non prokibentur subditi ab accusacione prepositorum sed a prodicione. Aliud enim est prodere et aliud accusare; prodit | enim qui non probanda defert, accusat qui crimen reo presente iudici offert, probaturus quod intendit. | que post transitum maris rubri ympnum cantare meruit, | tamen quia murmuravit \ contra Moysen, eo quod Ethiopissam duxerat in uxorem, percussa est lepra a domino;
p. 92: dum fugeret a facie Saul latitans in spelunca in quam, cum Saul divertisset ad purgandum ventrem, David precidit oram clamidis, quod se fecisse postea dolendo penituit. Cum ergo Saul fuit a domino reprobatus, ex invidia persequebatur David humilem | electum in regem et unctum a Domino, | videlur quod subditi eciam religiosi non debent superiores suos criminis accusare. Nam purgacio ventris Saul significat egestionem peccati in opere productam ex contemptu | nequicie in anima prelatorum. | quod hinc docemur non inmedia post abditam noticiam peccati prelati aut prepositi, prodere ipsum ecclesie sine sufficienti probacione testium de peccamine geminato, | quod cum archa domini | reditceretur de Gabaa in Jerusalem, bobus recalcitrantibus | cum archa inclinata est ac O^a levites cum manum adhiberet ut eam erigeret a Domino percussus est et iuteriit; | Per archam inteliiguntur | prelati, per O^am | subditi y per inclinacionem arche casus | intelligitur prelatorum; videtur ergo quod subditi manum mittentes, ut superiores suos corrigant percussi a Domino debeant interire. | aliud est inclinari vel descendere et aliud cadere. Nam 20 Salvator inclinavit se, quando salvavit mulierem | Scribebat in terra; et sepe descendit de montibus quos prius ascenderat. Qitod autem ceciderit, non legitur hic vel ibi. Quando autem prelati humiliter condescendunt compacientes subditis recalcitrantibus sicut boves, Ievites-3o que superbi atque robusti ut O^a, indignantes de eorum humilitate ac misericordia qita conpaciuntur subditis, et volentes eos ad culmen mundane dignitatis erigere, a domino sunt percussi; quia Jac. II dicitur: Judicium sine misericordia erit illis qui nolunt facere misericordiam. | Et sic Moyses Ethiopissam duxit in uxorem, cum predicator humili caritate peccatorem sibi copulat, ut ex eo sobolem bonorum operum gignat. Non, | hiis auctoritatibus subditi prohibentur ab accusacione
p. 93: prelatorum sed monentur ne reprehendant inprovide. ut subditi, videntes maiores nequicias prelatorum, contempnunt corripere. Minima quidem et levia quasi extreinam orani clamidis sathagunt lacerare. | Nemo debet | et specialiter infamis doctorem proprium diffamare, | Iwc contingeret, si subditus suum prepositum accusaret, ergo conclusio. Infames, | sunt omnes, qui doctorum suoruni vitam reprehendunt vel accusant. ioHUs, | taliter respondemus, non omnes prelati pro prelatis habentur, nomen enim non facit episcopum sed vita. | Non omnes episcopi sunt episcopi: attende Petrum, Judam considera, Stephanum iS suscipe 9 Nicolaum respice; non facit ecclesiastica dignitas christianum. Cornelius centurio adhuc ethnicus dono | Spiritus Sancti mundatur, presbiteros Daniel puer iudicat. | Non est facile stare in loco Petri et tenere locum iam | cum Lhristo regnancium. Infatuatum sal ad mchilum | prodest nisi ut proiciatur foras et a porcis conculcetur. | Non omnis qui dicit: Pax vobiscum | quasi columba est audiendus. Corvi quidam de morticinio pascuntur. Hoc columba non habet que de frugibus bene
p. 94: Paulus dicit: Seniorem te non increpaveris. | Sed hec eius regula in eo est servanda, cum culpa seniorum suo exemplo non trahit ad interitum iuniorum. Ubi autem senior iuvenibus exemplum ad interitum | prebet, ibi districta increpacione \ feriendus esl. Nam sci~ip- | tum est: Laqueus iuvenum omnes vos; et rursus: Maledictus puer centum annorum. | Qiiod dicitur maiorum quispiam nullius minorum accusacionibus inpetatur; minores in- | telligendi sunt non ecclesiastica dignitate sed vita, et sic eadem intencione Paulus Petrum reprehendit qui princeps apostolorum fuit. | Scit se homo esse in gracia et ignorat eciam. Hec simal stant.
p. 95: si inconpetenter aliqnid egimus, et in subditis inste legis | tramitem non servavimus 9 vestro ac missoriun vestrorum | cuncta volumus emendare iudicio. quoniam si nos, qui | aliena peccata debemus comgere, peiora committnnus, | certe non veritatis discipuli sed (quod dolentes didicimus) erimus pre ceteris erroris magistri. Inde magnitudinis vestre clemenciam magnopere imploramus, ut tales ad hec que diximus perquirenda missos in hiis partibus dirigatis, qui Deum per omnia timeant et cuncta quemadmodum si | fuisset presens imperialis gloria diligencius exquirant. | Leo papa IV. submittit <se\ correccioni. | Sacerdotes possunt legitime a subditis eciam a laicis accusari et corrigi.
```

---

## Chunk 09-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-09-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-09-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "95.18–97.20"
divisions: "cap. 9 (heading 'CAPITULUM NONUM.' at 83.0); part 4 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "604 words; 604 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n102–n104 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 9, part 4: [TITLE]

## ¶1 · 95.18–96.3

> [p. 95] Ista iura canonica tam diffuse inserui propter tria, primo ut doctores nostri recolant quod de iure canonico subditi eciam layci possunt legittime ecclesiasticos quoscunque ut pontifices corripere et punire, et per consequens clerici possunt legittime iurisdicioni iudicum temporalium subiacere. Sic enim Christus tradebat se iudicanti iniuste, ut dicitur I. Petri II; Paulus appellavit cesarem, Act. XXV, et maior pars martirum voluntarie se supposuit iudicio seculari. Sed absit hec, nisi tam passiva quam activa foret subieccio iuste. Si ergo clerici, pape et martires erant subiecti meritorie tyrannis pro peccatis alienis, quare non econtra clerici nostri et solum nominetenus de sorte Domini possunt legittime puniri pro peccatis propriis per dominos christianos? Revera nos ipsos iurisdiccioni eorum subicimus, cum nos reatu proprio degradamus; debent ergo caritatis intuitu complere suum officium, sicut nos debemus gratanter penas et correpciones suscipere, dum fuerimus conscii nobis ipsis. Et patet quod supradicta conclusio iuxta iura canonica sit legalis. Nec valet dicere quod iura canonica [p. 96] abrogantur, nisi dicatur ubi, quando et qualiter, eo quod emanant ex scriptura sacra et in canone distinccione XII approbantur.

[ENGLISH]

## ¶2 · 96.4–96.21

> [p. 96] Secunda causa ut videatur quomodo glossa data superius in sacro canone sit fundata; cum enim canon spectat quotlibet casus, in quorum quolibet clerici a laicis corripi debeant non puniri, et sepe alibi dicit quod clerici a laicis corripi debeant, non superest concordancia, nisi quod ista non possunt preterquam in forma et ordine in canone limitatis, ut canon supra exposuit: Monentur, inquit, ne reprehendatur inprovide. Unde II, questione III scribitur: Sicut ex hiis omnibus datur intelligi quod illi ab accusacione removentur qui non affeccione caritatis sed pravitate sue accionis vitam eorum diffamare et reprehendere querunt. Et infra eadem questione: Ex hiis omnibus colligitur quod subditi possunt reprehendere et accusare prelatos, sed sicut Christus dixit Judeis: Si male locutus sum, testimonium perhibe de malo; ita de istis intelligendum est. Nunquam ergo nisi supposita causa notoria et observatis modo et casibus limitatis in iure debent prelati a subditis castigari.

[ENGLISH]

## ¶3 · 96.22–97.20

> [p. 96] Tercio videtur michi quod non est inter clericos patencior discolia quam fingere preter legem Christi vel iura canonica pro fovendis peccatis ecclesiasticas libertates. Constat quidem quod omnes christiani sunt Christi discipuli, cuius scola est magna domus Domini, de qua dicitur Baruch IV°: In qua domo sunt virga, baculus et gladius, hoc est leges triplices ad castigandum agnos, edos et thauros, proporcionaliter a delicto, Psalmo XXII, 4 dicit propheta: Virga tua et baculus tuus, ipsa me consolata sunt; quanto magis in eis debet clericus christianus consolari. Et Psal. LXVII, 31 dicit Spiritus Sanctus ecclesie: Increpa feras arundinis que sunt congregacio thaurorum, per quas secundum doctores intelliguntur heretici cum ventosis ad extra et intus vacuis baculis arundines decertantes. Isti inquam thauri sunt cum gladiis secularium principum feriendi, ut dicunt [p. 97] quotlibet canones capientes originem ex dicto Apostoli Rom. XIII, 4 dicentes quod non sine causa portant gladium. Idem est ergo viciosum clericum correpcionem limitatam iuribus recusare et instrumentum castigativum magistri docentis abscondere. Unde in Canone II, questione VII, sic scribitur: Laudabile discretumque est reverenciam et honorem exhibere prioribus, ita rectitudinis et Dei timoris est, si qua in eis indigeret correpcionis, nulla simulacione postponere, ne totum (quod absit) corpus morbus invadat, si languor non fuerit curatus in capite. Sicut igitur ista iura penalia sunt scripta, tamquam docenda et auctorisanda, ita sunt ab ecclesiasticis exclamanda et indubie quicunque ipsa celaverit pro loco et tempore opportunis, fovendo peccata oleo adulacionis, odit clerum; tercio dicit Christus: Ego quos amo, arguo et castigo, et Prov. IX: Argue sapientem et diliget te. Cum ergo domini temporales ad hoc portant gladium, ut puniant eciam clericos delinquentes, ut patet in sacris canonibus allegatis, quomodo non possunt punire in ablacione temporalium que est pena mitissima?

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 95:
1. Cod.: agimus.
2. Cod.: servamus.
8. Cod.: dignitatis. In marg. Leo papa IV. submittit ‹se› correccioni. In red ink: Sacerdotes possunt legitime a subditis eciam a laicis accusari et corrigi.
33, 34. sicut — penas in marg.
---
15. Recte: Decreti Secunda Pars, Caussa II, Quaest. VII, cap. XXXI.

p. 96:
4. In marg.: 2.
8. talia in textu; correxit in marg.: clerici.
12. Cod.: sicut ut.
22. In marg.: 3.
---
2. Cap. I et II Non decet et Praeceptis et alibi
12. Recte quaestione VII. Cf. cap. XIII, XXI, XLII huius quaestionis. Gratianus.

p. 97:
11. Cod.: sic igitur.
---
6. Recte: Sicut laudabile. Causa II, Quaest. VII, cap. XLVI.
15. Ap. III, 29.
16. Prov. IX, 7.
25. Recte: Nulli liceat. Causa XII, Quaest. II, cap. III.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 95: si inconpetenter aliqnid egimus, et in subditis inste legis | tramitem non servavimus 9 vestro ac missoriun vestrorum | cuncta volumus emendare iudicio. quoniam si nos, qui | aliena peccata debemus comgere, peiora committnnus, | certe non veritatis discipuli sed (quod dolentes didicimus) erimus pre ceteris erroris magistri. Inde magnitudinis vestre clemenciam magnopere imploramus, ut tales ad hec que diximus perquirenda missos in hiis partibus dirigatis, qui Deum per omnia timeant et cuncta quemadmodum si | fuisset presens imperialis gloria diligencius exquirant. | Leo papa IV. submittit <se\ correccioni. | Sacerdotes possunt legitime a subditis eciam a laicis accusari et corrigi.
p. 96: ne reprehendatur inprovide. | Sicut ex hiis omnibus datur intelligi quod illi ab accusacione removentur qui non affeccione caritatis sed pravitate sue accionis vitam eorum diffamare et reprehendere querunt. | Ex hiis omnibus colligitur quod subditi possunt reprehendere et accusare prelatos, sed sicut Christus dixit Judeis: Si male locutus sum, testimonium perhibe de malo; | In qua domo sunt virga, baculus et gladius, | Virga tua et baculus tuus, ipsaZo me consolata sunt; | Increpa feras arundinis que sunt congregacio thaurorum,
p. 97: non sine causa portant gladium. | Laudabile discretumque est reverenciam et honorem exhibere prioribus, ita rectitudinis et Dei timoris est, si qua in eis indigeret correpcionis, nulla simulacione postponere, ne totum (quod absit) corpus io morbus invadat, si languor non fuerit curatus in capite. | Ego quos amo, arguo et castigo, | Argue sapientem et diliget te. | Non liceat | ignorare omne quod Domino consecratur, sive fuerit homo | sive animal, sive ager, sive quitquid fuerit semel con- | secratum, sanctum sanctorum est dommo et ad ms per- | tinet sacerdotum; propter quod inexcusabilis erit omn's, ^oqui ci Domino et ecclesia, cui competunt, aufert, vastat, invadit vel eripit, et usque ad emendacionem ecclesie que satisfaccionem tamquam sacrilegus iudicatur.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **09-a** (pp. 83–87): none
- **09-b** (pp. 87–91): none
- **09-c** (pp. 91–95): none
- **09-d** (pp. 95–97): none
