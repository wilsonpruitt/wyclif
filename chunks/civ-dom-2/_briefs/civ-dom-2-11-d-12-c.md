# Translation brief: civ-dom-2 11-d–12-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-2/wyc-civ-dom-2-11-d.md chunks/civ-dom-2/wyc-civ-dom-2-12-a.md chunks/civ-dom-2/wyc-civ-dom-2-12-b.md chunks/civ-dom-2/wyc-civ-dom-2-12-c.md` once and fix what it reports.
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
   Wave 7: animalis homo (secular judge) = sensual man · prodere / prodicio (a prelate's sin) = betray, against accusare accuse · devolvi ad iudices = devolve upon · emulacio (Bernard) = jealousy · oleum peccatorum = the oil of sinners · arguere sacerdotes = rebuke · iudices seculi = judges of the age · politici sensus = politic minds · communio sanctorum = the communion of saints · before supplying a lost *non*, try the clause where one word mends it.
   Wave 8: ministeria / vasa (ecclesiastica) = vessels · iniciatus = hallowed · fabrica ecclesie = fabric (building fund) · sartatecta = the upkeep of roofs · insolubilitas scripture = indissolubility (play with dissolvere, undo) · connexio civilis dominii = attachment · perturbativum, turbativus = what disturbs, disturbing · incestus spiritualis = spiritual incest · dandus = one may posit · imitatorie / signative = by imitation / by way of sign.
   Wave 9: deprehendere / deprehensio (canon Si papa) = find / being found out, reprehendere beside it = blame · peccabilitas / correptibilitas = peccability / openness to reproof · patricius = patrician · authonomatice = by antonomasia · defecare fontem = cleanse · gradus heretici = degrees · modificare = modify · protestor = I declare solemnly · 121.31 the MS's *non* is restored: Loserth's deletions of a *non* and his 'corrections' of the MS are to be tested against the argument before they are followed.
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

## Glossary (the 1676 rows these chunks use; the full file is GLOSSARY.md)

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
| viare; vians | to be a wayfarer; [one] on the way | The verb of *viator*; tag `g:viator`. |
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. |
| forisfacere | commit forfeiture | With an object, "make forfeit" (*Quatt. sect.* 249.7, 249.12). |
| ecclesia laycalis / secularis | the lay church / the secular church | |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). |
| canoniste | canonists | Beside *decretiste* "decretists". |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. |
| decretalis | decretal | Kept apart from *decretum* "decree". |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. |
| divinitus | divinely | The pair of *humanitus* "humanly". |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. |
| transaccidencia | transaccidents | In the *transaccidentacio* series. |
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
| regnum | kingdom | Every sense: the political state as well as the kingdom of God and scripture's kingdoms. Not "realm". Wilson, |
| dominacio | exercise of lordship | Kept apart from *dominium*. |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| consuetudo | custom | |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. (2 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. (4 sites). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| curatus | curate | In the old sense: a priest with the cure of souls. Note at first occurrence per work. *Blasph.*: bare *curatores* (the parish clergy) are the same office, "curates", tagged here; the *curator* row is kept for *curator domorum* / *curatoris officium* (close-out 2026-12-25). |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". |
| coactivus; cohercere, cohersitivus | coactive; coerce, coercive | Kept apart: *potencia coactiva* "coactive power" (the ruler's), *cohercere* "coerce". |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. |
| ius patronatus | right of patronage | |
| sacramentalia | sacramentals | |
| secularitas | worldliness | Kept apart from *secularis*, a secular. |
| patronus | patron | Of a benefice. (13 sites). |
| procurator; procuratrix | proctor | Pollard's word. |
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
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). |
| insolubilia | insolubles | The logicians' paradoxes of self-reference. |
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
| tyrannisare | tyrannize; play the tyrant | |
| dotarius | the endowed holder | A person endowed (with church goods), not the endowment. |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). |
| possidere / possessio | possess / possession | |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). |
| tyrannus | tyrant | |
| donatorius | donee | The recipient of a *donacio*. |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. |
| vendicacio | claim | |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). |
| rebellio penalis | penal rebellion | The flesh's rebellion as the penalty of sin (Rom 7); a C note at first use. |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. |
| regulus | kinglet | |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. |
| contemplativi / activi | contemplatives / actives | |
| superlucrari | gain over and above | Matt 25:20. |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. |
| nomina transcendencia | transcendent names | |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). |
| caritas obiectiva / subiectiva | objective / subjective charity | |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. |
| sompnus / sompnium | sleep / dream | Kept apart. |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. |
| ius divinum creatum | created divine law | against the law eternal in God. |
| lex caritatis | the law of charity | recurring; no row yet. |
| architectorius (potestas) | architectonic (power) | Poole suspects autocraticam. |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. |
| curatores animarum | curators of souls | beside prepositi animarum (rendered with the prepositi row, superiors of souls). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. |
| signanter | pointedly | as earlier chunks; no row. |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). |
| medium inductivum | a middle term that leads on | |
| assumptum | the assumption | The premiss taken for the argument. |
| sentenciare | to pronounce | The verb of *sentencia*. |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. |
| sophisticari | to play the sophist | |
| insinuativus | implied | Paired with *expressus*, express. Ruled 2026-09-28. |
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
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). |
| respondetur | the reply is | |
| glosare | to gloss | Interpret so as to remove the difficulty (T. p. 366). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. |
| concessio | grant | Of property or privilege. |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. |
| citra Christum | short of Christ | As *citra fidem*. |
| glosa | gloss | The noun beside *glosare*. |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). |
| capitaliter | as head (as chief lord) | Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| penaliter | in hardship | The adverb of *penalitas*. |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. |
| tyriaca | theriac | The medieval antidote to poison; a recurring medical figure, with *apostema*. |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. |
| minoritas | lesser standing | Beside *maioritas* "greatness". |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. |
| laureola | aureole | The theologians' special crown (of virgins, martyrs, doctors). Ruled 2026-10-02. |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| falsigraphus | false writer | The one who sets out false figures or texts. |
| satispassio | satispassion | Set against *satisfaccio*. |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. |
| incommunicans / incommunicantes (*nature*) | that do not communicate (with one another) | None predicated of, or shared with, another (Godhead, body, soul). Not "incommunicable": keep the participle. |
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
| abstractive | abstractively | |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". |
| sophistice | sophistically | |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". |
| natura specifica | the nature of the species | After *ydemptitas specifica*. |
| protervus | obstinate | |
| nedum | not only | "Let alone" where the sense is a fortiori. |
| materia prima | prime matter | |
| minoracio | lowering | |
| humiliacio | humbling | |
| humanitus | humanly | |
| spoliare / spoliacio | despoil / despoiling | Of hell. |
| suppositum | supposit | |
| in quantum (reduplicative) | insofar as | As *secundum quod*. |
| universitas creaturarum | the totality of creatures | |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. |
| diccio (logical) | word | A single term in a proposition. |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). |
| animare | animate | The argument turns on it (45.30–46.4). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. |
| convertibilis / converti | convertible / be convertible | Of terms. |
| previe requisitum | required beforehand | |
| quantus | quantified | The adjective beside *quantitas*. |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". |
| ampliativus | ampliative | Beside *ampliacio*. |
| supposibilis | that can be supposited | |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. |
| pretericio | being past | |
| libere contradictorie | freely, as between contradictories | |
| insolubilitas | inextricability | As *insolubiliter*. |
| peccabilis | able to sin | |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. |
| Donum | the Gift | The Holy Spirit. |
| capitales doctores | the chief doctors | |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). |
| principiari | be constituted from principles | |
| signum / signatum | sign / thing signified | |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | |
| conversari | live one's life (among men) | Beside *conversacio*. |
| esse intelligibile | intelligible being | |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". |
| ministerialiter | ministerially | |
| res racionis | thing of reason | |
| universitas creata | the created totality | Beside *universitas creaturarum*. |
| significatum | significate | Kept apart from *signatum* "thing signified". |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). |
| forma substancialis | substantial form | |
| concepcio (figure) | conception | The grammatical figure. |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). |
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
| distinccio racionis | distinction of reason | Beside *differencia formalis*. |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". |
| subsistencia | subsistence | |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. |
| concretum / abstractum | concrete [term] / abstract [term] | *Homo* the concrete, *humanitas* the abstract. |
| transsumpcio | transumption | Beside *transsumptive*. |
| personalitas | personality | The scholastic term: what makes a person a person, not character. |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. |
| negacio (constituent of the person) | negation | The moderns' account: a person = nature + negation of dependence. |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". |
| racio substancialis | substantial account | As *racio individui* "account". |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. |
| suppositalis | of a supposit | |
| beatificabilitas | beatifiability | |
| posicio anime | the laying-down of the soul | John 10:17–18; not the logical *posicio* "position", C note. |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". |
| transsubstanciacio | transubstantiation | |
| multiplicative | multiplicatively | |
| habitudo relativa | relative respect | The "respect" sense of the CONTEXTUAL *habitudo* row. |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. |
| partes proporcionales | proportional parts | The halving division of a continuum. |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". |
| proporcio racionalis | rational proportion | The mathematical ratio. |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". |
| communioritas | greater commonness | |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. |
| assertibile | assertible | The thing a proposition asserts. |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". |
| bonum de genere | good in its kind | Moral goodness by the kind of act. |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). |
| negacio preposita toti | a negation placed before the whole | The negation governing a whole proposition. |
| Magister | the Master | Peter Lombard. |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. |
| substancia | substance | Beside *substancia prima / secunda*. |
| quantitas / qualitas | quantity / quality | |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). |
| incompetens; incompetencia | unfitting; unfittingness | Not "incompetent". |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. |
| supponere pro | stand for | Supposition; with *supposicio*. |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. |
| aliquitas | somethingness | Being a something (*aliquid*). |
| revera | in truth | Kept apart from *vere* "truly". |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". |
| extense loquendo | speaking in an extended sense | Cf. *large / stricte loquendo*. |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. |
| quintimembris | fivefold | Cf. *trimembris*. |
| pertinenter | fittingly | Kept apart from *convenienter*. |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. |
| dogmatisare | teach as dogma | Of the *moderni*. |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. |
| insolidus | unsolid | Of the modern doctors' fantasy. |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. |
| conversivus | converting | As *verba sacramentalia conversiva*. |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. |
| generancia | begetting | |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". |
| qualitas prima | first quality | Hot, cold, wet, dry. |
| subiectare | be the subject of | Of a substance underlying accidents. |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). |
| visio intuitiva / abstractiva / enigmatica | intuitive / abstractive / enigmatic vision | The schools' kinds of cognition; *enigmatica* after 1 Cor 13:12. |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. |
| qualitas secunda | second quality | Beside *qualitas prima*. |
| non communicans (of times) | not communicating | Of times with no common part. |
| principative | principatively | Beside *principaliter*. |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". |
| quando (the category) | the when | Beside *ubi* "where". |
| quandalitas | whenness | The abstract of *quando*. |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| sensibilis | perceptible | "sensible" (T. p. 362) |
| apostema | abscess | A recurring medical figure. |
| villicus | steward | Douay–Rheims word in Luke 16:1–2, which Wyclif cites; kept apart from ballivus (bailiff) and custos (custodian). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. |
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. |
| predari / depredacio / predatum | plunder / plundering / what is plundered | kept apart from rapere / rapina (rob / robbery) and predo (robber), all three in one argument. |
| maxima | maxim | recurring; Poole reads maxime as the noun. |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. |
| tyrannis | tyranny | the noun beside the ruled tyrannus and tyrannisare. |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. |
| seculum | the age | kept apart from mundus the world in the same sentences. |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. |
| distrasie | distractions | non-classical, from distrahere. |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. |
| practica / praxis | practice | against contemplacio / speculacio. |
| animacio | animation | the giving of animal life in generation. |
| Beghardi | Beghards | the heretical sect named by Poole's note; proper name, not translated. |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. |
| multatus | the one fined | participle of the ruled multacio, fine. |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). |
| ex traduce | by descent | transmission from parent to child. |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. |
| regnicole | inhabitants of kingdoms | no row. |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. |
| manumittere | manumit | the release of a servant; legal term kept. |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. |
| ingenuitas / ingenuus | freeborn dignity / freeborn | the dignity of free birth, kept apart from nobilitas (nobility) and generositas (high birth). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. |
| catheticus (noun) | cathetus | Witelo's perpendicular from the thing seen; Poole notes the original's perpendicularis. |
| libertare / liberare | free | the act of manumission by charter; one verb in English. |
| vendicio (venditio) | sale, selling | not vendicacio (claim). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). |
| interdictum | interdict | the censure, beside excommunication and suspension. |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. |
| prefeccio | appointment (to office) | kept apart from prepositura and provisio. |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. |
| forum contenciosum | the contentious court | beside forum penitencie / consciencie; no row. |
| correptor | reprover | agent noun of corripere (reprove); no row. |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. |
| detencio (decimarum, temporalium) | detention | withholding of tithes due; no row. |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. |
| inpeccabilitas | impeccability | noun of inpeccabilis (unable to sin); no row. |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. |
| ostensive | ostensively | by direct demonstration; no row. |
| inferribiliter | in the order of inference | no row. |
| mediamen | means | no row. |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. |
| theologus | theologian | recurs as the denominated title; no row. |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". |
| deponens (noun, 410.31); deponentes | the deposing; deponents | witnesses' statement in a judgement. |
| occidui (nos) | we westerners | the Latin church against the Greeks. |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. |
| collacio (Scripturarum) | comparison | the comparing of texts; neither sense of the CONTEXTUAL row (conferral / collection). |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. |
| quadrimembris | fourfold | after the quintimembris row (fivefold). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. |
| periculositas | perilousness | paired with the onustas row (burden). |
| completivus | completive | the law of Christ completive of all laws. |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). |
| conclusionaliter | by way of conclusion | registrum formula. |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. |
| honorificencia | honouring | effectual honour. |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. |
| prefectura | command (the office of one set over others) | no row; paired with natura as a ground of love. |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. |
| plebs (fidelium, dei) | people | the faithful people, not the commons of the political row. |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. |
| tyriaca | treacle (theriac) | the medieval antidote. |
| tenentes (imperatoris) | tenants | those who hold of the emperor. |
| glosatores | glossators | the canonists who gloss the decretal. |
| previndicare | forestall | lay claim beforehand against (the royal majesty); B preiudicare. |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. |
| prefectus (of an assembly) | the one in charge | he who assigns seats; kept apart from the ruled prefectura command. |
| defensores | defenders | the second estate beside the ruled seculares domini. |
| pugnatores | fighters | the second estate in the closing sentence. |
| plebei | commoners | beside the ruled plebs, the commons. |
| prodicio | treason | the noun beside proditor. |
| proditorie | traitorously | the adverb beside proditor. |
| architectonice | architectonically | adverb beside architectorius (potestas). |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. |
| prefeccio (spiritual / secular) | headship, or keep appointment with a C note | the row's appointment fits awkwardly where two kinds of rule are contrasted. |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. |
| consensus (quintuplex) | consent | the five kinds of consent; no row. |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. |
| signare (logical) | designate | naming the subject of an argument. |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. |
| procuracio (pape) | procurement | the pope's asking and arranging; neither stewardship nor the archdeacon's procuration. |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. |
| commilitans | that fight together | the members of the church militant. |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. |
| autentica | the Authentic | the Authenticum inserted in the Code; kept apart from the autenticus row. |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. |
| excomunicator / excomunicans | excommunicator / the one who excommunicates | agent nouns beside the excommunicacio row. |
| denunciacio (sacerdotis) | denunciation | the public announcement of an excommunication; not a sacrament (174.20). |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. |
| infamia | ill fame | the noun beside the fama row (infamis disreputable); kept apart from diffamacio ill repute. |
| facultas (theologica, philosophica) | faculty (of theology, of philosophy) | the university faculty; the third law's term. |
| patronatus | patronage | the thing held, beside ius patronatus (right of patronage). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). |
| prohibens (noun) | what hinders | the removens prohibens sense. |
| castrum spirituale | spiritual castle | the parish in the kingdom's defence. |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. |
| impertibilis | indivisible | the liege cannot be parted between two lords. |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. |
| foris factura | forfeiture | a crime that forfeits life or goods. |
| conventiculum | conventicle | the houses of the orders; not pejorative here. |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. |
| excomunicatissimus | most excommunicate | Wyclif's mocking superlative of the canonists' excommunicatus. |
| in neutris | in neutral things | things neither commanded nor forbidden by God. |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. |
| dotator | endower | the agent of dotacio endowment. |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. |
| circumpalpitare | flutter about | of seduced seculars. |
| facula | kindling (little torch) | the fuel temporal goods give the flame of greed. |
| incomunicabilis (of the excommunicate) | one not to be communicated with | Matt. 18:17; communion sense, not the unshareable row. |
| carnifex | butcher | the warrior who kills without authority. |
| procuracio (martirii) | procurement | the seeking of martyrdom (Martin, Bernard); under the procuracio (pape) row, untagged. |
| contestacio | attestation | the bishops' confession turned into witness to the world. |
| precepta neutra | neutral precepts | under the in neutris row. |
| regulacio (ordinum) | regulation | the pope's claim over the orders. |
| comitiva | company | the honest company an alleged apostate keeps. |
| episcopium | bishopric | the see as an office, beside status episcopalis. |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. |
| religio communis | the common religion | Christ's religion against the private religions. |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. |
| episcopari | be made a bishop | friars raised to bishoprics. |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. |
| particularitas (ordinis) | particularity | the separateness of an order. |
| parcitas | sparingness | parce vescatur, parcitas limitata. |
| insolubile (singular) | an insoluble | tagged under the insolubilia row; the row could list the singular. |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. |
| adversancie | oppositions | iurgia et adversancie. |
| capitales ecclesie | heads of the church | the great men of the church. |
| perfidia | perfidy | the second attack; A reads blasfemia. |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. |
| subieccio | subjection | Peter's subjection against Porphyry's subject. |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. |
| glossa extraordinaria | the extraordinary gloss | Wyclif's jibe at the glossa ordinaria. |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. |
| pulsio / traccio / veccio / vertigo | pushing / pulling / carrying / whirling | Aristotle's four kinds of motion by another. |
| sanguisuga | horseleech | Douay, Prov. 30:15. |
| confessus (noun) | penitent | the one who confesses to the friar. |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. |
| abstraccio ultimata (termini ultimate abstraccionis) | the last abstraction (terms of the last abstraction) | the most abstract terms used to defend Firmiter. |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. |
| oracio dominica | the Lord's prayer | fixed phrase. |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. |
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
| procuracio (fratrum) | procurement | the friars' soliciting; under the procuracio (pape) row, untagged. |
| cathechizacio | catechizing | the teaching the priest owes the secular before alms. |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. |
| descensivus | descending | tending downward, of a heavy body. |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. |
| significancia (panis et vini) | signifying | beside signancia (its row). |
| Christianismus | Christendom | the whole body of Christian peoples. |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. |
| plurificacio | plurification | one thing made many. |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. |
| statuicio | statute | human statute or election, beside eleccio. |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. |
| contrata (contratta) | region | the lands converted by other apostles. |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). |
| vox (propria) | term | the heretic does not know his own term and fails in grounding it. |
| spissim | thickly | how many ways the worshippers of signs are heretics. |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. |
| religio primeva | the first religion | Christ's religion before the orders; primeva (BCD primitiva) first, primitivus early. |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). |
| novitas (privata) | novelty | the founders' and Peter's private novelties. |
| incomposite | incompositely | the sacrament without composition, pure nothing. |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. |
| distraccio | distraction | from the greater good. |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. |
| cathegorice / sincathegorice | categorematically / syncategorematically | the logicians' pair, beside the sinkategoremata row. |
| insinuativus (peticio) | by suggestion | the insinuativus row (implied, against expressus) would misread a request made in words; the triad is facto innuere, verbo insinuare, sermone rogare. |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). |
| desidia | slackness | kept apart from accidia sloth. |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. |
| correccio ab extrinseco | correction from outside | kept apart from correpcio (reproof) under the corripere row. |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. |
| correpcio triplex | threefold reproof | Matt. 18:15–17. |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. |
| opus supererogacionis | a work of supererogation | by the supererogacio row. |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. |
| actus neutri | neutral acts | under the neutra / in neutris rows; tagged neutra. |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. |
| trahere in consequenciam | draw into an inference (C note: make a precedent) | keeps the consequencia row (inference, never consequence). |
| pericio | trial | uncommon; Latin doubt in the note. |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. |
| mundo pauper | poor to the world | the pair of the mundo-dives row. |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. |
| conregnacio / conregnans | co-reigning / one reigning with | no row. |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. |
| volicio (Dei) | volition | kept apart from voluntas will. |
| renuncciacio (humana) | renunciation | beside the renuncciacio civilitatis row. |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. |
| detencio (tributi) | detention | tagged under the existing row; withholding. |
| disciplinatus (Christi) | discipleship | hapax-like abstract. |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. |
| parcitas (usibilium, alimentorum) | scantiness | the measure of evangelical poverty. |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. |
| reliccio (omnium) | leaving | the apostles' leaving of all things, kept apart from dimissio and renunciacio. |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. |
| testificacio (gracie) | testimony | the three signs of grace. |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. |
| paupertas habitualis | habitual poverty | the five degrees. |
| ius utendi (civile) | right of using | kept apart from dominium civile. |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). |
| status ingenuus | the freeborn state | tagged under ingenuus. |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. |
| renunciacio evangelica | evangelical renunciation | beside abdicacio; no row. |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. |
| dominium gracie | the lordship of grace | set against dominium civile; no row. |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). |
| specialitas | speciality | Peter's particular claim in the ship; no row. |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. |
| incomposibilis | incompossible | the consummate happiness cannot stand with riches. |
| procuratorie | as stewards | adverb beside the ruled procurare (bona pauperum) steward; the fathers held goods to minister them. |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. |
| canonisacio | canonization | the noun beside the canonizare row. |
| instinctus | instinct | special promptings of those who hold primacy. |
| forma subiectalis | the subject's form | set against forma accidentalis. |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. |
| insuffocari | be choked | by the world. |
| defecare | refine | charity cleared of its dregs in purgatory. |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). |
| officium laycale | lay office | what a cleric in sacred orders may not return to. |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. |
| occupator | occupier | agent noun of the occupare row; tagged there. |
| subministratorie | as under-ministers | beside the ministratorie / administratorie rows; no row. |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. |
| lex politica | the politic law | adjective of the politici row; no row. |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. |
| practisare | practise | regula humilitatis docta et practisata; no row. |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. |
| degradari (ab ordine clericali) | be degraded | put down from the clerical order; no row. |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. |
| intensio | intension | the degree of a quality, beside intendi be intensified. |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. |
| donatum | the thing bestowed | the participle of donare; kept apart from donarium gift. |
| donator | bestower | the giver, from donare bestow; beside donatorius donee and dotator endower. |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. |
| plebs (canon law, subiecte plebes) | parish churches | the baptismal churches under a bishop; the row's commons misleads; G note. |
| facultates (ecclesie) | resources | the church's means; the facultas rows are the university faculty. |
| honestas (clericorum) | decency | the seemliness required of clerics; no row. |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. |
| clericaliter | clerically | as clerics; no row. |
| castimonia | chasteness | beside castitas chastity in the same period (255.41); the two kept apart. |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. |
| mercacio / mercandia / mercancia | trading | the activity, kept apart from commercium (trade) and negociacio (dealing). |
| mercator | trader | kept apart from institor (merchant) and negociator (dealer). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. |
| contractus | contract | the agreement joining two givings. |
| nundine | fairs | the market days. |
| correlarie | correlatively | adverb from correlarium; sense obscure here. |
| status medius clericalis | the middle clerical state | between innocence and blessedness. |
| precium | price | the price of buying and of redemption. |
| supercilium | haughtiness | the Pharisees' supercilium. |
| castrimargia | gluttony of the belly | Greek gastrimargia, kept apart from gula (gluttony) in the same sentence. |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. |
| locacio | letting | the noun of the locare row. |
| deponere | deposit | the third of promittere, fide iubere, deponere; not depose (the deponens row). |
| proporciones testamentorum | the portions of testaments | the shares left by will. |
| pro modo | for the present | modo, now; not by measure. |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. |
| stipulacio / stipulari | stipulation / stipulate | the contract by question and answer; God's oath called stipulation, we stipulate God himself. |
| deponere | CONTEXTUAL depose / deposit | the row has deposit; Wyclif's three senses (degrade or testify; lay up treasure or give gage; the logicians' depositio) need depose beside deposit, C note. |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. |
| extravagantes | extravagants | John XXII's constitutions outside the collections. |
| magistratus | magistrates | Augustine's two laws. |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". |
| columba (the church) | the dove | Song 6:8; the editor glosses columbe i.e. ecclesie. |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. |
| prefeccio (God's setting man over things; the pair of utilitatis accepcio) | setting-over | neither the appointment nor the headship row fits; it answers to prefecerit at 340.42. |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. |
| negociator evangelicus | evangelical dealer | under negociatores; the cleric's trade. |
| substancia operis viciosi | the substance of a vicious work | the act God approves apart from the sin. |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. |
| condignitas | worthiness | the preacher's claim by desert on his hearers. |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). |
| discipulatus laycalis | lay discipleship | under the discipulatus row. |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. |
| irreligiosus | irreligious (not of an order) | beside religiosi; the editor's foot would add et religiosis. |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. |
| iurisdiccio civiliter coactiva | civilly coactive jurisdiction | beside the potestas civiliter coactiva row. |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. |
| indisponere | indispose | civil lordship unfits the cleric for the offices of Jer. 1:10. |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. |
| columpne ecclesie | pillars of the church | Peter and Paul (Gal. 2:9). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. |
| methanomice | metonymically | this book's spelling of the methonomatice row; tag as a variant form or add the spelling. |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. |
| obicere (sensum) / cointelligere | put forward / understand along with | the doctors' verbal dissension; not the objection formula obicitur. |
| liber vite | the book of life | the first sense of sacred scripture. |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. |
| persona parcialis | partial person | a member of the aggregate convent, against the convent taken categorematically. |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). |
| questus | gain | Bernard's questus turpior; kept apart from lucrum and turpe lucrum. |
| iurista | jurist | beside legista legist and decretista; one word each. |
| mors civilis (as execution) | civil death | the row's civil death, here death inflicted by the civil power; flag whether the row should be CONTEXTUAL. |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. |
| monachatus (gradus monachatus) | the rank of a monk | beside gradus (of office) rank. |
| patrocinium | protection | Hugh's protection owed by the royal power in return for service. |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. |
| collacio decima | the tenth collation | the Libri feudorum as the tenth collatio of the Authenticum; distinct from the collacio rows. |
| solercia | care | founders' watchful care; untagged. |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. |
| inimicus capitalis | mortal enemy | no row. |
| apostemare | fester (over) | the verb of the apostema row (abscess). |
| milites sive comites | knights or companions | Bede's thegns and gesiths; milites by its row. |
| procerus (corpore) | tall of body | from Bede's young nobles. |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. |
| conventuales | conventuals | against exclaustrales. |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. |
| communitas (bonorum) | community | the twofold community of the church's goods. |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). |
| distribuere (prepositos) | sort out | classing superiors as sheep or wolves; perhaps for discernere. |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. |
| noticia communis | common knowledge | set against distinct knowledge (cf. noticia confusa / distincta). |
| mundiales | worldly men | kept apart from mundani (row worldly men) only by the Latin; could merge under mundani. |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). |
| racio venie | the ground of forgiveness | by the racio meriti row. |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. |
| donatorie | by way of bestowal | debitor donatorie; the donare family. |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. |
| originaliter | originally | the adverb of peccatum originale. |
| privacio | privation | scholastic term; carencia stays lack. |
| subiectari | have its subject (in) | the verb of subiectum. |
| ex traduce / traducere | by transmission / transmit | the passing of justice or sin from the parent. |
| insuffragabilis | beyond aid | the devil's sin with no tempter; keeps the suffragari family. |
| convertibilitas | convertibility | against priority quoad causam. |
| comminatorie | by way of threat | the precept as a threat only. |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. |
| peccabilitas | peccability | beside the pronitas row. |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. |
| peccatum nature | the sin of nature | against the first man's personal sin. |
| peccata personalia | personal sins | added to original sin. |
| indisposicio quintuplex | fivefold unfitness | under the indisposicio row. |
| iusticia creata / increata | created / uncreated justice | equivocal pair. |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. |
| caritas consummata | consummated charity | charity with final perseverance. |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. |
| factibilitas | makeability | beside faccio. |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. |
| induracio / indurare | hardening / harden | Rom. 9:18 Douay hardeneth. |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. |
| satisfactor | satisfier | the one who makes satisfaction, God and man. |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. |
| verbum ampliatum | ampliated verb | beside the ampliacio and ampliativus rows; tagged ampliacio. |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. |
| libertas primeva | the first liberty | beside status primevus; untagged. |
| citra condignum | short of the condign | the schoolmen's formula for God's punishing. |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. |
| filius regni / filius dyaboli / filii gehenne / filii amicicie | son of the kingdom / son of the devil / sons of Gehenna / sons of friendship | recurring set beside filius predestinacionis. |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. |
| voluntas signi | the will of sign | the schools' term against the will of good pleasure; no row. |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. |
| ultimum potencie; ultimitas | the utmost of power; utmostness | recurring scale, no row. |
| esse effectuale | effectual being | pair of the esse intelligibile row. |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. |
| christicola | worshipper of Christ | no row. |
| executores (testamenti) | executors | no row. |
| probaciones testamentorum | probates of testaments | no row. |
| condicio testamenti | the making of a testament | noun of condere, not condition. |
| militantes | the militant (the church militant) | beside the ecclesia militans row. |
| superedificare | build upon | Douay's verb; no row. |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. |
| procuratorie (orare) | by proxy | praying through bought bedesmen; the procuratorie row (as stewards) does not fit; CONTEXTUAL split proposed. |
| incorrigibiliter | unerringly | of Christ the head intending suffrage; not incorrigibly. |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. |
| prepostere / preposterus | back to front | Wyclif explains it himself (preached before it was disputed); preposterous would mislead. |
| subtraccio (temporalium) | withdrawal | kept apart from ablacio taking-away and spoliacio despoiling. |
| decime, quindene (granted to the king) | tenths, fifteenths | royal taxes; the decime row has tithes. |
| corrigere | correct | beside the corripere row (reprove); no key of its own, so left untagged. |
| spirituales ecclesie | the spiritual men of the church | the clergy as souls. |
| christianismus (conversion to) | Christianity | the row's Christendom does not fit; as the christianismus (talis) row. |
| simulacrum imperatorium | imperial image | the simulacrum row's idol does not fit; sense uncertain. |
| superedificare | build upon | Eph. 2:20, by the existing row. |
| distractabilis | fit to be torn away | not known elsewhere; from distrahere. |
| approprietarie | by appropriation | adverb of appropriare; the opposite of exproprietarie without property. |
| bona minima / bona maxima | the least goods / the greatest goods | goods of fortune against goods of grace. |
| arbitrium (suum) | decision | not liberum arbitrium free choice. |
| fortuna (propria) | condition | a man's legal condition; kept apart from bona fortune goods of fortune. |
| donatarius | donee | beside the ruled donatorius, same English. |
| libertus | freedman | Roman law, then of every creature before God. |
| patronus (of a freedman) | patron | the former master; fourth sense of the row; G note. |
| potestas revocativa | power of revoking | the lords' reserved power over endowments. |
| in dominico | in demesne | held in one's own hands. |
| accio (competit accio) | action (an action lies) | legal sense; not accio the category. |
| districcio | distress | goods seizable to compel payment; G note. |
| arreragium / dampna | arrears / damages | legal pair; dampnum elsewhere loss. |
| consideracio (curie) | award (of the court) | the legal sense, not consideration. |
| bonum tercium | the third good | the goods of grace, after fortune and nature; doubtful, C note. |
| commutare / translacio (beneficii, curatus) | exchange / translation | of a cleric's benefice; the translacio rows are sacramental and of lordship. |
| rectificare (ecclesiam) | set right | verb beside the ruled rectificacio. |
| apostolicus (pope's title, pro apostolico) | pope | the apostolicus row allows the apostolic [lord]. |
| regulares | regulars | those under a rule, against seculares. |
| translacio (bonorum) | transferring, transfer | by the translacio (dominii) row. |
| primatus (canons' place) | first place | the row's primacy would mislead. |
| racio formalis (heretici) | formal account | what makes a heretic a heretic; racio as account, beside racio individui. |
| divisivus (medicina) | dividing | keeps the play with divisio and heresis. |
| inductivus (in heresim) | leading into | beside seductivus, leading astray into. |
| antecedenter comitari | accompany as something going before | error and sin precede heresy; antecedenter is elsewhere of the voluntary. |
| falsitas ex parte rei | falsity on the side of the thing | against the disposition in the man. |
| dissimulare (servire) | make a pretence of | beside dissimulacio (peccati) overlooking; C note n. 12. |
| signa (equivoca) | terms | neither signum sign nor signa stages. |
| tenuacio, perforacio, spissare (fidei) | thinning, piercing-through, thicken | the shield figure. |
| correpcio resistiva | resisting reproof | beside obediencia resistiva. |
| peccatum primarium | primary sin | of omission; C note n. 11. |
| prima veritas | the first truth | of Christ. |
| potestas sophistica (clericorum) | sophistical power | the claimed immunity. |
| turbativus | disturbing | paired with infectivus. |
| communicative (derivari) | by way of sharing | adverb of the share family. |
| avaricia proditoria | traitorous avarice | with the proditor row. |
| modus corripiendi (hortative, coactive) | manner of reproving (by way of exhortation, coactively) | the chapter's division. |
| autentice / principaliter (corripere) | authentically / principally | against ministracione et instrumentaliter. |
| auctoritative humanitus | authoritatively, humanly | the two adverbs kept, against auctoritative simpliciter. |
| contemptus (regis) | contempt | English law term; the contemptus row serves. |
| castigamen | chastisement | with castigacio. |
| convenire (debitores, clericum) | sue | at law; not the agree row. |
| superstes (pontifex, seculares) | now living | the living-man row, not superior nor surviving. |
| autenticare (seculares) | authenticate | verb of autenticus. |
| degradacio sensibilis | perceptible degradation | the bishop's rite, against degradation by sin. |
| sensibiles (men troubled in logic) | men given to the senses | not perceptible; beside proprietarii sensibiles. |
| animalis homo (the secular judge) | sensual man | Douay at 1 Cor. 2:14; no abuse; the animalis row extended. |
| spiritus (the physicians' bodily spirits) | spirits | not the gifts of the Spirit just above. |
| regnicole (sui) | inhabitants of his kingdom | the regnicole row, singular kingdom. |
| politici sensus | politic minds | sensus as mind, not sense or meaning. |
| iudices seculi | judges of the age | plays on secular judges; the seculum row. |
| communio sanctorum | the communion of saints | the creed's article. |
| obnoxius (recto iudicio) | hurtful to | subject to is possible; C note. |
| arguere (sacerdotes) | rebuke | Douay at Prov. 9:8; the arguere row has argue against. |
| prodere / prodicio (a prelate's sin) | betray / betrayal | set against accusare; not the prodere fidem row. |
| doctor (of a prelate) | teacher | Gratian's use; elsewhere doctor. |
| absit hec, nisi | far be these things, unless | C note. |
| insolubilitas (scripture sacre) | indissolubility | the row's inextricability misses the play with dissolvere (undo) and John 10:35. |
| insolubilis (conneccio) | insoluble | a bond that cannot be loosed; insolubile argumentum 106.12 the same word. |
| ministeria (ecclesiastica) | vessels | C. 12 q. 2 c. 16; not ministries. |
| casus (in casu) | case, in a case | the exceptional case assigned in law. |
| prima iusticia (arca prime iusticie) | the first justice | C note. |
| signative (sanctus) | by way of sign | with subjectively and by way of effect; the row's significatively is of predication. |
| alienata (hec temporalia, before Silvester) | alienated | kept apart from, not taken from; C note. |
| persone causa | the cause in the person | the reason in the donee for which a gift is made. |
| Qua consequencia supposita | this consequence supposed | a supposed case, no inference stated; T note. |
| perturbativum | what disturbs | beside turbativus. |
| deprehendere / deprehensio | find, find out, being found out | the condition of the canon Si papa. |
| protestor publice | I declare solemnly and publicly | the disputant's protestation. |
| peccabilitas / correptibilitas | peccability / openness to reproof | convertible attributes. |
| defecare (fontem) | cleanse | the row's refine does not fit a fountain. |
| casus (a gratificante gracia) | fall | apart from casus, case. |
| modificare (negacionem) | modify | of a negation in a law. |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. |
| posicio (at table) | position | the place taken at the wedding and a position held; the logic row's English fits both, untagged here. |
| practisare | reckon with | literally put into practice; C note. |
| monachatus (bare) | monkhood | Anselm's word for the monastic state beside discipulatus discipleship; the ruled row gives the rank of a monk (gradus monachatus). |
| discipulatus | discipleship | Anselm's pair with monachatus. |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. |
| negociacio | dealing | the mercacio row's note keeps negociacio apart as dealing, but there is no row of its own. |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. |
| regularius | more by rule | comparative of regulariter (as a rule). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. |
| officiales | officials | one of the twelve daughters of the horseleech; the bishops' judicial officers. |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. |
| indisponere (se) | make oneself unfit | the vicar of Christ limed in the devil's net. |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. |
| servicior | more serving | the comparative of service against the comparatives of rank. |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. |
| archicristiani | arch-Christians | those reputed the chief of Christians. |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. |
| consulere (with dative) | care for | kept apart from counselling at 66.1. |
| multiplicacior | more manifold | the more double. |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. |
| abuti | use (a thing not one's own) / misuse | the cleric's use of a wife or of secular lordship; the alms misused by the froward. |
| servitus (deo) | servitude | the secular lord's principal service owed to God. |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. |
| superintendens | superintendent | the bishop as overseer (episkopos). |
| castitas (spiritualis) | chastity; spiritual chastity | first of the three laws of religion. |
| archidiaconus | archdeacon | the fourth torturer; punned on archidiabolus arch-devil. |
| privilegialia | privilege-grants | C privilegiaciones. |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. |
| protelacio (vite) | prolonging | the accessory cause of Paul's appeal. |
| officialis | official | the bishop's or archdeacon's church-court judge; the fifth torturer. |
| officiare | officiate | the verb the official is named from; C officere (hinder). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. |
| penitencia pecuniaria | money penance | penance commuted for money; taxant plays on the canons' penitencie taxate. |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. |
| penitencialia | penitential | penal works are penitential; beside penalia. |
| dissimulacio (peccati) | overlooking | God's overlooking of sin, after Wis. 11:24. |
| facultas (si detur ydoneitas et facultas) | opportunity | not the faculty row; a CONTEXTUAL flag on facultas may be wanted. |
| condicionaliter | conditionally | paired with reputative in absolution. |
| officiarius | officer | singular of the officiarii row; any office-holder. |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). |
| confitibile | what is confessable | beside detegendum; no row. |
| idem in numero | the same in number | whether forgiven sins return; kept apart from the same in kind. |
| sequestrator | sequestrator | the court officer who sequestered goods, beside decanus; no row. |
| lex debiti | the law of debt | the rector's claim that the proceeds are owed him as a debt for service; no row. |
| lex elemosine | the law of alms | tithes owed only as alms, the chapter's thesis; beside lex caritatis. |
| questor | pardoner | the seller of indulgences, beside friar and ordinary; no row. |
| confessor | confessor | friars as confessors of lords and kings; no row. |
| causa privativa | privative cause | a cause by absence, the absent pilot; no row. |
| regnicola | native of the realm | the simoniacal native who poisons the kingdom; no row. |
| archidiabolus | arch-devil | pun on archidiaconus (AC so read); no row. |
| prepositus (royal officer) | officer | an officer of the king; the existing prepositus rows cover the parish superior and the participle only. |
| fraternitas (of the orders and the lay confraternities) | fraternity | no row beside litere fraternitatum. |
| consulibilis / consilibilis / consiliabilis | counsellable | the reply turns on what is counsellable per se and per accidens; no row. |
| occasio data / occasio accepta | occasion given / occasion taken | the distinction that answers the first objection; no row. |
| malum de genere | evil in its kind | the pair of the ruled bonum de genere; no row. |
| christianismus (talis) | Christianity (a form of Christian life) | the Christianismus row (Christendom) does not fit; CONTEXTUAL, untagged here. |
| voluntas dominativa (seculi) | the lordly will (of the world) | BC voluptatem; no row. |
| legislator | legislator | the founder of an order, kept apart from legifer (lawgiver, Christ); no row. |
| induicio / induccio (habitus) | putting on | the induicio row (clothing, a work of mercy) does not fit; untagged. |
| plebs extraordinaria | the extraordinary commons | the commons outside the order of the estates (the friars); no row. |
| institucio prima (primeva) / secunda | first / second institution | Christ's institution of bishops against the founding of the orders. |
| interregna | interregnums | among the signs of Matt. 24; untagged. |
| minister generalis | minister general | the Franciscan office; kept apart from the minister row. |
| presbiteratus | presbyterate | the state of presbiter (row presbyter), kept apart from sacerdocium. |
| sensualitas | sensuality | Augustine's lower appetite set beside racio; no row. |
| substernere | prop up | the curia's exaltation underlaid by the friars; doubtful (C note). |
| honoracio | honouring | no row; honorificencia (honouring) and honorancia (honour-giving) have rows: merge with honorificencia or keep apart?. |
| ministrallus | minstrel | the king's entertainer in the third folly; no row. |
| conventiculares | men of conventicles | beside the conventiculum row; no row. |
| regnum caritatis | the kingdom of charity | Augustine's phrase, under the regnum row (kingdom); confirm against "reign". |
| sanctitas (aque, mentis) | holiness | set against sanctificacio and the sacer / sacrare row; no row. |
| clerici extraordinarii | extraordinary clerics | clerics in lay service, beside the plebs extraordinaria row; no row. |
| proceres | great men | kept apart from the magnates row. |
| subtriplum | a third part | the ratio term; no row. |
| prepossessionatus | pre-possessioned (possessioned beyond measure) | beside possessionatus; no row. |
| mamona | mammon | Luke 16:9 (Douay); only mammonicus has a row. |
| pontifex animarum | the pontiff of souls | Christ, after 1 Pet. 2:25; under the pontifex row. |
| curator (domorum; curatoris officium) | curator | kept for the play with curatus; only curatores animarum has a row. |
| sacramentare | be the sacrament of | the body sacramentat se ipsum; 'sacramentalize' would mislead. |
| supernaturaliter | supernaturally | set against substancialiter of the bread that is Christ's body; no row. |
| fundacio; fundare (sectas in scriptura) | foundation; to found | The title word: both who set the sects up and what warrant they have in scripture. |
| originaliter (detegere) | from its origin | not the originaliter row (adverb of original sin); C note. |
| perversus | perverse | against fideles in domino. |
| contestari | take to witness | Douay at Acts 20:26; kept apart from protestari declare solemnly. |
| approbative; reprobative | by way of approval; by way of reproof | the two ways scripture speaks of a man. |
| cruciata | crusade | Despenser's, 1383; no row. |
| pugna | fight | the crusade; kept apart from bellum war and cruciata. |
| participem se constituere | make oneself a partaker | the common saying on consent. |
| patronus (of an order) | patron | the founder whom the order follows; third sense beside the benefice and the saint. |
| probabilis racio | probable reason | a reason that can be shown and commends assent; adjective beside probabiliter. |
| habitus (friars' dress, in the play with habitus mentis) | habit | one English word keeps the pun; G note. |
| illator | bringer-in | one who brings something in upon others; echoes introducti. |
| negociari de | make merchandise of | Douay at 2 Pet. 2:3, kept wherever the lemma returns; the row negociacio dealing stands for the noun. |
| redimere quoad sufficienciam / in effectu | redeem with respect to sufficiency / in actual fact | the scholastic distinction on the price of Christ. |
| limitator | limiter | friar licensed to beg in a set district (Chaucer's limitour); beside limitare assign. |
| pertinere (indirecte) | pertain | of a saying that touches the sects; no row. |
| sufficiens iniquitas | sufficient iniquity | the interpretation of the name demon. |
| dogma (novum) | dogma | beside dogmatisare teach as dogma. |
| frontose | brazenly | with sine verecundia without shame. |
| criminacio | slandering | answers criminatores, Douay slanderers, 2 Tim. 3:3. |
| verba adulterina; ordines adulterini | adulterous words; adulterous orders | one word with adulterare in 2 Cor. 2:17 and with the adulterous generation of ch. 4. |
| capitulum infame | disreputable chapter | a chapter of vices, as a convent's assembly; infamis by its row. |
| protervire | be stubborn | with protervus stubborn, Douay at 2 Tim. 3:4; the protervus row has obstinate, which is kept here for obstinatus 44.23. |
| pietas (against Douay godliness) | piety | the comment turns on what is owed to a mother; G note. |
| religiosarcha (James) | religion-founder | the religiosiarche row, here of an apostle; C note. |
| peccare in (fratrem) | offend against | Douay at Matt. 18:15, kept in the comment. |
| colligancia (ordinis) | bond | the tie of the vow that hinders help to parents. |
| animalis (James 3:15) | sensual | Douay; G note on the step from carnalis. |
| rex superbie | the king of pride | the devil as principal patron; Job 41:25. |
| doctorare, doctorari | make a doctor, be made a doctor | the friars' pursuit of degrees; beside graduare. |
| propinare | give to drink | the poisoned cup. |
| communicare (with a group shunned) | communicate | the church-communion sense; Douay at 2 John 11; C note. |
| impertinens (of a person) | one who belongs to none of them | the row has irrelevant; G note. |
| ut est bona | as it is good | the measure of ordered love. |
| colligacio, colligare | binding, bind together | kept apart from colligancia bond. |
| antiqui sacerdotes | ancient priests | the clergy before the sects; as at 28.12. |
| sensus (scripture, ch. 16) | sense | as sensus litteralis, not the sensus (of words) row's meaning; pairs with sensus dei 75.19. |
| ex pertinaci proposito | out of a pertinacious purpose | beside pertinaciter pertinaciously. |
| intencio communis | common intention | the common concept; no bare intencio row. |
| perfidus (gens perfida) | perfidious | adjective of perfidia perfidy. |
| prepositum (for propositum) | purpose | a spelling, not the superior of the prepositi row. |
| dum est subditus in ea | while he is a subject in it | recurring formula. |
| facilitare ad (observanciam) | make things easy for | the facilitare row with ad. |
| religio particularis | particular religion | wider than religio privata; may be blameless. |
| defectus (artis, sciencie) | defect | want of an art; same English kept, C note. |
| racio (regule, secundum racionem illam, qua) | aspect | the author's chief distinction; racio est, quia stays the reason is. |
| contempnere (with infinitive) | hold in contempt | keeps the tie with contemptus contempt. |
| partes extensive | extensive parts | pair of the partes intensive row. |
| perceptibilis, imperceptibilis | perceptible, imperceptible | a different word from sensibilis; shares its English. |
| promotiva, retractiva | things that move forward, things that draw back | of helps to good and from evil; no row. |
| antecedens probandum, assumptum probandum, maior probanda | the antecedent, assumption, major that was to be proved | closing formula. |
| status prelacie | the state of prelacy | the prelacia row is for caesarean prelacy only; left untagged. |
| status prelacie primo / secundo modo dictus | the state of prelacy as said in the first / second way | rank alone against rank with good life; the answer rests on it. |
| personaliter (capi) | personally | of the standing a person holds, against the aggregate. |
| alienus sacerdos | another priest | as in Blasph. 08-c, against one's own priest. |
| contempnere finaliter | hold finally in contempt | contempt kept until death. |
| de necessitate salutis | necessary to salvation | recurring formula. |
| denunciare, denunciacio (absolucionis) | announce, announcement | the priest declares God's absolution; the denunciacio row is of excommunication; declare not used because declarare is make clear. |
| status secularis | the secular state | against status claustralis the state of the cloister. |
| status supererogacionis | a state of supererogation | under the supererogacio row. |
| singularis (adversarius) | solitary | standing alone against the multitude; the singulariter row does not cover it. |
| homicida | homicide | kept apart from occisor killer and interemptor slayer. |
| neutri (homines) | men of neither side | belonging to neither pope; not the neutra row. |
| incorrigibilis (of a prelate) | beyond correction | ironic; the incorrigibiliter row's unerringly does not fit. |
| cum datis | with the things given | the granted premisses. |
| attemptare (ut fundamentum) | attempt | doubtful reading, T note. |
| citra deum | short of God | below God; beside the citra condignum row. |
| exemplari a | be modelled on | the exemplari row, with its preposition. |
| mandatorie | by way of mandate | no row. |
| dominatissime | in most lordly fashion | superlative beside the dominanter row. |
| conveccio | heaping-together | a carrying-together of lordship and honour; C note. |
| instinctus (romane curie) | prompting | an evil instigation; the instinctus row has instinct. |
| interpres (regni) | go-between | the interpres row has interpreter (of scripture); obscure, C note. |
| occiduus | western | the church and pope of the West; beside the occidui row (we westerners). |
| communicacio cum (rixantibus) | communion | church-communion sense of the CONTEXTUAL row. |
| obstare principiis | withstand the beginnings | a tag from Ovid. |
| adulterinus (signum) | adulterous | as the verba adulterina row; of the contrived sacraments. |
| necessitare (Cristum, homines ad) | put under the necessity of | by the necessitatus row. |
| modificacio, modificare (confessionis) | modification, modify | Innocent III's change to confession; no row. |
| absolutoria potestas | the absolving power | beside absolucio; no row. |
| exercitacio (mundana) | exercise | business or arms; C note. |
| regularitas | regularity | opposite of irregularitas; no row. |
| rex pacificus | the peaceful king | taken as Christ; C note. |
| communitas regni | the community of the kingdom | beside communitas (bonorum). |
| clerus intrinsecus / extrinsecus | the clergy within / without | home clergy and that of the curia; the caput intrinsecum row is another sense. |
| sonare (in caritatem, in iudicium) | sound of; accord with | no row. |
| privacio (a censure) | deprivation | the privacio row is the scholastic term; C note 03 n. 6. |
| instrumentum (the devil's) | tool | kept apart from organum instrument in the same sentences; G note 01 n. 5. |
| homines interiores | the inner men | against bodily persecution; no row. |
| inferioritas (of Christ) | lowliness | the row is for the inferiority of terms; C note. |
| condicio (Cristi, anticristi) | condition | Wyclif's count of the twelve; the condicio caritatis row extended. |
| scrinium pectoris | the shrine of his breast | the canonists' phrase. |
| communicacio (Cristi ad belial) | sharing | having part with; Vulgate conventio; C note. |
| limitacio (pope's, over others) | assignment | the assigning of duties to others, beside obediencia; C note. |
| penaliter (tractare) | penally | by the penaliter (of a killing) row, not in hardship. |
| ex non quantis | of things without quantity | as De ecclesia p. 69; Pot. pape p. 127 has non-quantities; one rendering should be ruled. |
| continuum | continuum | noun of the continuacio rows; no row. |
| pars numeralis | numerical part | an aliquot part in ch. 3, any countable part in ch. 4; C note. |
| quantitas discreta / continua; discrete / continue | discrete / continuous quantity; discretely / continuously | arithmetic against geometry; no row. |
| homo dominicus | lordly man | Augustine's phrase, customary English; the sense is man of the Lord; kept apart from corpus dominicum the Lord's body. |
| racio (corporis ecclesie) | aspect | what makes the church a body; C note. |
| racio (capitis) | account | as racio individui. |
| extrinsecus / intrinsecus capitare | head from without / from within | verb of the caput intrinsecum / extrinsecum row. |
| principalitas (Peter's) | principality | the row is of the body's presence; here a being first in ruling. |
| frontosus | brazen | adjective of the frontose row. |
| questus (Cristi) | gain | Christ's winning of the world, not the clergy's gain; C note. |
| sensum colligere | gather his wits | taking counsel possible; C note. |
| adversancia (singular) | opposition | the row has only the plural. |
| sciencia (of an art, against noticia) | science | noticia keeps knowledge; the gift stays knowledge. |
| operarius | workman | beside laborator, labourer. |
| raciones impermixtae | unmixed accounts | racio as account. |
| omnisciencia | omniscience | no row. |
| superfluitas (sectarum) | superfluity | noun beside superfluere. |
| limitare (ad sensum) | restrict | the limitare row's restricting sense, beside assigned at 453.9. |
| religancia | binding | noun beside religare and the etymology of religio; no row. |
| iudicium (ypocrisis) | token | indicium, as the iudicia caritatis row; C note 05-a n. 9. |
| apparencia, existencia | appearance, existence | the pair on which the argument about hypocrisy turns; no row. |
| interimere (mandatum) | destroy | of a commandment; no row. |
| dominati | masters | participle used as a noun in the toad's verse; the dominatus rows do not fit. |
| humana religio | human religion | translated as printed; cristiana may be meant; T note. |
| communicacio (fratribus negata) | communion | church-communion sense; C note 06-b n. 9. |
| legislatum | legislation | what Scotus laid down; sense not certain; C note. |
| insolencia, insolens | insolence, insolent | of sins and of mind; no row. |
| canonizacio | canonization | spelling of the canonisacio row; tagged there. |
| de quanto | so far as | the measure of obedience; no row. |
| racionabilitas | reasonableness | no row. |
| contencio | contention | no row. |
| sonare supra; sonare in | amount to; make for | what a thing comes to in sense or effect. |
| ecclesia vians | the church on the road | by the viantes row. |
| mendaciter | lyingly | no row. |
| dominus et domina | lord and lady | lay protectors, men and women; no row for the pair. |
| apostaticus | apostate | the noun apostata has a row; adjective used as a noun. |
| tenentes eius | those who hold with him | party, not the tenants row; C note. |
| pars (principis huius mundi, anticristi) | party | not the portion or part rows. |
| salvacio corporis | safety of the body | the salvacio row covers bodily salvation; safety is plainer beside silence for gain. |
| est et non | It is and It is not | Douay at 2 Cor. 1:18. |
| triplicitas | triplicity | of blasphemy (honours, possessions, feigned spiritual power), then of presbyters, curates and prelates; one word for both; C notes 06 n. 2, 08 n. 4. |
| remunerator adverbiorum | rewarder of adverbs | as in De potestate pape 12-g. |
| modus et medium | manner and means | the pair the answer turns on; medium is means throughout ch. 7, not the middle term or the mean. |
| legislator (Antichrist, Ps. 9:21) | lawgiver | Douay's word inside the verse, against the legislator row; S note 07 n. 2. |
| iusticie complementum | the full measure of justice | lawyers' phrase; C note 08 n. 1. |
| infidelis (refuga infidelis) | faithless | adjective, as infidele est it is faithless. |
| constanter, constans, constancius | steadfastly, steadfast, more steadfast | one word through the tract's close. |
| perfidia (title and 381.6) | treachery | the card's ruling for this tract; GLOSSARY row has perfidy, and the hover will say so: a contextual sense may be added. |
| declaracio (fidei) | clearing | of the faith by the lords' office; noun of the declarare row (make clear). |
| specificacio | specification | no row. |
| simulari (for assimilari) | be made like | C note; not simulare, feign. |
| particio (temporalium) | sharing-out | the particio triplex row has distribution; kept apart here from distribucio, which stands beside it. |
| propiciacio specialis | special propitiation | of the monks' prayer; no row. |
| mendacium in abstracto | a lie in the abstract | the logicians' abstract, said of the pope; no row. |
| prelatus, preferre (participle and verb, to a benefice) | set over | the participle beside the noun prelate; no row. |
| exercitus | army | kept in the comment beside Douay's Lord of hosts (dominus exercituum); G note. |
| opus apponere (apposito) | set beside | C note. |
| secundum partem | as to a part | after secundum deitatem / humanitatem; the argument's own formula. |
| participare, participacio, participancia | partake, partaking | verb beside participium participation; kept apart from communicacio sharing. |
| pena | punishment | one word with punire, as in De septem donis; the penalty of loss or sense row stands. |
| auctorizare (consensus) | authorize | fourth kind of consent; auctorisare row. |
| obediencia resistiva | resistive obedience | obeying God by withstanding a superior; the card's rendering, no row; tagged on "obedience" only. |
| sol iusticie | the Sun of justice | Mal. 4:2 (Douay); no row. |
| sonare in, sonare ad, sonare contra | sound to, sound toward, sound against | accord with or jar against; follows Apost. 17-a and Blasph. 02-b. |
| conservacio (mandatorum) | keeping | same English as servancia; the two do not meet here. |
| servacio (ordinum) | keeping | the orders' being kept; with servancia. |
| prioratus | priorate | the office of prior; no row. |
| beneplacitum | good pleasure | of God's will; no row. |
| approbare / reprobare (sectas) | approve / reprove | keeps the pair of the approbative / reprobative row. |
| capitaliter contrarius | capitally contrary | as a chief enemy; the capitaliter rows (as head, in chief) do not fit; C note. |
| capitalis (stulticia) | capital folly | adjective of the same sense; no row. |
| sonare (absolute) | sound forth | what words signify; beside sound to / toward / against. |
| consistencia (persone) | standing | the giver's standing possessed of what he gives; no row; C note. |
| transfundere (dominium) | transfuse | keeps the pouring figure of 308.4–5; no row. |
| illudere (with dative) | mock | second sense of the illudere row (delude); C note. |
| forinsecus / indigenus (curatus) | from abroad / native | a pair; no row; C note. |
| prelacia, prelacio (cesarea) | caesarean prelacy | of the prelatus cesarius family. |
| episcopatus (cesareus) | (caesarean) bishopric | same English as episcopium. |
| necessitatus (necessitate forent) | be compelled | participle of necessitare, not the noun; C note. |
| minorari (ecclesia) | be lessened | not minoracio lowering. |
| virtutes theologicas | the theological virtues | faith, hope and charity; no row. |
| consilium regis | the king's council | the body of advisers, not the consilium counsel rows. |
| extravagans (secta) | straying out of bounds | of the monks; not the extravagantes row (papal constitutions). |
| particule (of a sect) | sub-divisions | lesser bodies of monks; the particula rows have clause. |
| participacio (temporalium) | sharing-out | the giving of goods to the monks; participium has participation. |
| canonicus; canonicus regularis | canon; canon regular | the third sect; play on canones apostolicos; no row. |
| monachus | monk | the second sect; no row. |
| iustificacio (legum hominum) | justification | what the laws of men make just; not the iustificacio hominis row. |
| forisfacere (transitive) | make forfeit | with an object and a dative of the lord; the row has commit forfeiture. |
| opera viva, vivacia | living works | against dead signs; no row. |
| habitacula | dwellings | the friars' houses, nests of the devil; no row. |
| circumvencio | circumvention | fraud by getting round a person; no row. |
| superior ecclesia | the higher church | in the protestation; C note, may be a superior of the church. |
| subducere (tradiciones) | withhold | except from a submission; no row. |
| induccio (heresis) | bringing-in | not the induccio habitus row (putting on). |
| communis opinio | the common opinion | set against the faith; by the opinio row. |
| collacio (ordinum) | conferral | by the collacio row; dacio ordinis is giving of orders. |
| pontificale | pontifical | the bishop's book of rites; C note, may be the dignity. |
| superaltare | portable altar | no row. |
| facilitare (ecclesiam) | make things easy for | opposite of difficultare encumber. |
| sophisticari per | be met with sophistry by | of the devil outdone by Christ; not the play the sophist row. |
| via publica | the public way | against the way to the homeland; the broad way of Matt. 7:13. |
| exemplificare (deus) | give an example | beside exemplare exemplify. |
| evidencia (as an inference refuted) | evidence | kept by the evidencia row, though argument is the sense. |
| nostrates | our countrymen | no row. |
| patronissa | patroness | no row. |
| necessitatus (a Cristo) | put under a necessity | no row. |
| manus viva | the living hand | pair of manus mortua the dead hand. |
| defendere, quin | gainsay | medieval sense forbid; C note. |
| referendarius | referendary | the king's officer who lays business before him; no row. |
| Boni Homines (secta Bonorum Hominum) | the Good Men | the English Bonshommes; Dialogus 39.6. |
| Sanctimoniales | Nuns | no row for the noun; sanctimonia is holiness. |
| consilium privatum | private counsel | advice to one man on his way of life. |
| intellectus (the gift) | understanding | card ruling; the existing rows give the understanding of a proposition and intellect elsewhere; C note at 03 n. 1. |
| consilium (the gift; against preceptum) | counsel | card ruling; the existing rows are for special senses. |
| noticia | knowledge | one word with sciencia as the gift; science kept for other scienciae (210.7, 210.10); G note 02 n. 1. |
| universitates (the gifts as wholes) | totalities | under the universitas rows; each gift a whole of its kind; C note. |
| dona speculativa / practica | speculative / practical gifts | wisdom and understanding against counsel and fortitude. |
| pax corporalis / spiritualis | bodily / spiritual peace | the twofold peace that answers Antichrist. |
| limitata (pax corpori) | assigned | under the limitare row; restricted possible; C note. |
| facula (a dyabolo preparata) | little torch | the counterfeit of the fiery tongues; the row gives kindling (little torch). |
| sciencie (plural, the orders' arts) | sciences | the gift stays knowledge; G note 06 n. 6. |
| executum (bonum) | fulfilled | of a good attained; unusual, C note. |
| sonare in | tend to | of a deed or gift; no row. |
| compendiosissimus | most economical | tagged at the compendiose row. |
| habitus responsalis | the habit of a respondent | pun on the friars' habit; C note. |
| decrescere (decrevit) | dwindle | of the church's unity; C note. |
| sponsacio; sponsalia | betrothing; espousals | kept apart from desponsacio espousal. |
| originaliter (of the divine persons; of a vice in its source) | by way of origin; as in its origin | not the adverb of original sin; beside from its origin. |
| legittimus (heres) | legitimate | no row. |
| preponere, preposicio (personarum) | set before others, preferring | verb and noun beside preponderancia; not appointment to office. |
| exemplatum (vinculum a domino) | exemplified | beside the exemplare row. |
| predilexit | loved beforehand | of Christ's love of the predestined; no row. |
| conceptus (quinque: scire, ex fide credere, communiter credere, supponere, dubitare) | concept; know, believe as faith teaches, believe commonly, suppose, doubt | the frame of chapter 5; ex fide, credulitas and supposicio have rows, the set has none. |
| evidenter supponere | suppose on evident grounds | adverb of evidencia, against plus leviter. |
| finalis gracia | final grace | the grace of final perseverance; no row. |
| infidele est | it is faithless | the adjective beside infideliter; the infidelis row covers the person. |
| resipiscencia, resipiscere | repentance, repent | kept apart from penitencia; no row. |
| effectualiter | effectually | in effect if not in profession; the in effectu row is in actual fact. |
| pertinax | pertinacious | adjective of the pertinaciter row. |
| privatus (abbas, prior) | private | of the private religions; adjective of the religio privata row. |
| proprium, proprietates (of the private religions) | property, properties | distinguishing mark, not ownership; G note. |
| corrigendum secundum racionem hominis | to be corrected by a reason of man | no row. |
| elemosinaria libertas | freedom in almsgiving | liberality possible; C note; no row. |
| servancia | keeping | kept apart from observancia (observance); no row. |
| superstes (a living man) | living | neither the superior row nor papa superstes (surviving) fits; C note. |
| spoliativus | given to despoiling | adjective of the ruled spoliare. |
| citra honorem dei | short of God's honour | beside the citra fidem row; C note. |
| appropriator | appropriator | agent noun of appropriare; no row. |
| primitivus (monachi primitivi) | early | by the note in the religio primeva row. |
| forum (indulgenciarum) | market | not the court of the forum rows; C note. |
| mercandia (plural) | tradings | by the mercandia row (trading). |
| commissura | piece | Douay's word in Luke 5:36 and Matt. 9:16, kept in the comment. |
| emuli (Scripture's) | opponents | The opponents of Scripture (44-h). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| detegere | to expose | "wipe away" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| conversacio | manner of life | "conversation". |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". |
| irreligiositas | irreligion | Ruled 2026-10-02. |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. |
| mundialis (noun) | worldly man | Beside *mundialitas*. |
| clericatus | clerical state | |
| in capite (tenure) | in chief | Feudal tenure from the king directly. |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". |
| catholicare / hereticare | to declare catholic / to pronounce heretical | |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". |
| ablacio | taking-away | Set against *restituere*/*restitucio*. |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". |
| redempcio temporalium | redemption of the temporal goods | Chapters buying back seized goods. |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. |
| redempcio (of a sentence) | redemption | Buying off a penalty; kept apart from *redempcio temporalium*. C note at first use. |
| signa (of an argument) | stages | |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). |
| potencia absoluta | absolute power | |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". |
| collacio | CONTEXTUAL: conferral / collection | "Collection" in *collacio proprietatum* (the personal properties gathered, *Incarn.* 129.31; coordinator 2026-10-22). Of a gift or endowment "conferral"; paired with *ablacio* "taking-away". |
| amerciare; multacio | amerce; fine | Legal terms. |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | |
| argumentum ad hominem | argument to the man | |
| pars quantitativa | quantitative part | |
| falsarius | falsifier | The opponent's epithet. |
| species specialissima | most special species | |
| legiste | legists | Civil lawyers. |
| persona successiva | successive person | |
| capitales (noun) | chiefs | |
| proprietarius | proprietary | |
| transsumptive | transumptively | |
| circumscriptive | circumscriptively | |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". |
| quadriga diaboli | the devil's four-horse chariot | |
| summi pontifices | highest pontiffs (of popes); high priests (of the Jewish priesthood) | Split by referent. |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". |
| deputacio | deputation | |
| responsalis | the respondent | |
| continuacio | continuity | |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". |
| vir ecclesiasticus | churchman | |
| ecclesiasticus (sg. noun) | ecclesiastic | |
| indisposicio | unfitness | Noun of *indispositus*. |
| translative | by transference | Kept apart from *transsumptive* "transumptively". |
| rectiloqui | those who speak correctly | |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. |
| signaculum | seal | |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. |
| res sacramenti | reality of the sacrament | |
| incompossibilis | incompossible | Beside *compossibilis*. |
| beatificacio | beatification | |
| perfeccio secunda (mundi) | second perfection | |
| oracio absoluta / condicionata | absolute / conditional prayer | |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`).; merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | |
| beatitudo circularis | circular blessedness | Hostiensis's term. |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. |
| participative / iuvative | participatively / helpingly | |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. |
| potestas iudiciaria | judicial power | |
| papa superstes | the surviving pope | |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. |
| potestas ordinis | power of order | |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". |
| primitas | firstness | Being first in order, as against *primatus*. |
| auctoritas | authority | |
| procuratoria potestas | proctorial power | From *procurator* "proctor". |
| archivicarius | archvicar | |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". |
| decretiste | decretists | The commentators on Gratian. |
| officiarii | officers | |
| religiositas | religiousness | |
| negociatores | dealers | Kept apart from *mercantes* "traders" (*Eccl.*); the servants of the talents parable (Matt. 25). |
| trahere in consequenciam | draw into a precedent | The legal idiom; *consequencia* stays "inference". |
| primogenitura | primogeniture | |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". |
| criminosus | criminous man | |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". |
| potestas dominativa | lordly power | |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). |
| primas (noun) | primate | |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". |
| correpcio fraterna | fraternal correction | |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". |
| regulariter | as a rule | |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). |
| impertinens; impertinencia | irrelevant; irrelevance | |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. |
| negociacio | dealing | Pairs with *negociatores* "dealers". |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. |
| media (of an argument) | middle terms | |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". |
| ordo cesareus / divinus | the caesarean / divine order | |
| malum culpe / pene | the evil of fault / of penalty | |
| neutra | neutral things | Things neither commanded nor forbidden (obedience *in neutris*). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". |
| preponderancia; dispensacio | preponderance; dispensation | |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". |
| preternecessarius | beyond necessity | |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. |
| vians | wayfarer | As *viator*. |
| episcopus Nullatensis | a bishop "of Nowhere" | |
| questores | questors | Kept apart from *perdoniste* "pardoners". |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". |
| correptibilis | open to reproof | Beside *corripere* "reprove". |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". |
| necessarioritas | greater necessity | Non-classical comparative abstract. |
| interludium | interlude | |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. |
| sophisticacio | sophistry | Noun beside *sophisticare*. |
| procuratorium | proctor's mandate | |
| patronus (a saint) | patron | A second sense beside the benefice row; untagged. |
| spissius (vivere) | more closely | Of living to a rule. |
| evangelizans | preacher of the gospel | |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. |
| dominativa forma | lordly form | After *potestas dominativa*. |
| provisio (papal) | provision | |
| decimacio | tithing | |
| decimantes | tithe-payers | |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. |
| contracta / contrata | district | Loserth glosses "country". |
| dicere (logical use) | signify | Of a term or name. |
| diccio procuratoria | proctorial pronouncement | C note gives *dicio* "authority" as the alternative. |
| ingeniacio | wit | |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". |
| est dare | one may posit | |
| insolubiliter | inextricably | Kept apart from *insolubilia* "insolubles". |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). |
| recitare | recite | To report, rehearse. |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. |
| inpeccabilis | unable to sin | The pair of *peccabilis*. |
| vertibilis | turnable | |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. |
| quantificacio | quantification | |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). |
| potencialiter | potentially | |
| sentencialiter | by way of teaching | The adverb of *sentencia*. |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. |
| evangelisacio | preaching of the gospel | |
| verbum substandi | the verb of being | |
| indignificare | make unworthy | |
| preponderacio | overweighting | Kept apart from *preponderancia*. |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). |
| penitencia (the sacrament) | penance | |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). |
| confessio (oris) | (oral) confession | |
| doctor decretorum | doctor of decrees | |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). |
| illudere | delude | |
| absolvere; absolucio | absolve; absolution | |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | |
| mercari | trade | Beside *commercium*. |
| salutare (arguments) | greet | Ironic: to touch on in passing. |
| infideliter | faithlessly | |
| exemplari | be modelled | Beside *exemplaria / exemplata*. |
| concordancie (legum) | concordances | |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. |

---

## Chunk 11-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-11-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-11-d
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "125.36–127.9"
divisions: "cap. 11 (heading 'CAPITULUM UNDECIMUM.' at 114.0); part 4 of 4, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "408 words; 405 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n132–n134 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 11, part 4: [TITLE]

## ¶1 · 125.36–127.9

> [p. 125] Nam iuxta sentenciam decreti XVI, questione VII Et hoc diximus, capitur quod ab origine sic dicitur in sentencia: Templum Christi constructum de lapidibus [p. 126] inseratis, cum debet esse res sacra oracionibus deputata non debet esse pro mercacione, vendicione aut locacione exposita, sicut recte contingit in multis nundinis in Anglia; sed (quod plus est) templum Christi ex lapidibus vivis constructum, quod debet esse multitudo clericorum spiritualiter vivencium, factum est spelunca latronum, cum clerici corporaliter militantes arbitrantur questum esse pietatem, et dum deberent de evangelio vivere secundum quod decet servos Christi, hoc non faciunt, sed divicias, inquit, et multas possessiones acquirunt et per consequens bona pauperum in suis castris tamquam latrones rapiunt, sic quod Christus propter dissipacionem sue ecclesie posset dicere illud Psalmi XXIX, 10: Que utilitas in sanguine meo, dum descendo in corrupcionem, et illud Michee VII, 1 Ve michi, quia factus sum sicut qui colligit stipulam in messe et sicut racemum in vindemia, cum non sint botri primogenita ad manducandum; ve anime mee, quia periit timoratus a terra et qui corrigat in omnibus hominibus non est. Cum, inquit, intellexeris Jesum dicentem talia et legem, peccata nostra aspice, quomodo videns peccata et penas civitatis flevit super Jerusalem Luc. XIX. Et vides quod longe amplius fleret super ecclesiam, hoc est, illud quod est perfeccionis in fletu super illam ostenderet; et arbitror verbum Dei de venditoribus columbarum convenire illis qui tradunt ecclesias viris avaris et tyrannicis indisciplinatis et irreligiosis episcopis ac presbiteris. Tales enim sedent super dignitates ecclesie tamquam scribe et pharisei sedentes super cathedram Moysi, ut dicitur Math. XXIII. Cum ergo omnis Christi accio nostra sit instruccio, quid pertinencius significaretur per eversionem cathedrarum quam Christus manu sua perfecit, quam quod domini temporales apponant manus ad deponendum potentes tales de sede, specialiter dum non sit alius qui corrigat. Nam domini temporales habent a Deo potenciam coactivam, ut ecclesiam Christi ab inimicis extrinsecis protegant, ut subditos suos servituti subiciant et ut clericos deficientes in spirituali ministerio per penas proporcionales dirigant; et cum homo debet puniri in eo quo delinquit, non videtur pape micior vel dominis temporalibus [p. 127] pertinencior quam punire clericos abutentes diviciis per subtraccionem earum, cum sunt causa peccati, et ad finem ut Deo debite serviant et secularibus proficiant a dominis temporalibus sunt dotati. Si enim domini temporales habent istam potestatem datam a Deo, ut dicit Apostolus Rom. XIII et Ysidorus tercio De Summo Bono capitulo LIII, quomodo non peccarent, non utendo dicta potestate ad Dei honorem ministrata sibi notorie materia potenciam exercendi?

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 126: *1* (print = bt) [AGREE]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 125:
29. Cod.: ext͡es (exemplantes?)
---
36. Cap. IX.

p. 126:
---

p. 127:
3. Cod.: servant. Correxit in marg.
12. III. a. q. sic in cod.
21. Cod.: extedetem sic.
---
6. Isidorus l. c. (ed. Venet. 1483), fol. 26.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 125: Et hoc diximus,
p. 126: Qiie utilitas in sanguine meo, dum descendo in corrupcionem, | Ve michi, quia factus sum sicut | qui colligit stipulam in messe et sicut racemum in vindemia, cum non sint botri primogenita ad manducandum; ve anime mee y quia periit timoratus a terra et qui corrigat in omnibus hominibus non est. | Christi accio nostra sit instruccio, | Ecclesie materiales quomodo mercimonns exponunlur, sed plus spiritualis ecclesia. 21. | Christus quid dicere posset nota dili^enter.
```

---

## Chunk 12-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-12-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-12-a
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "127.11–131.28"
divisions: "cap. 12 (heading 'CAPITULUM DUODECIMUM.' at 127.0); part 1 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1349 words; 1349 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n134–n138 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 12, part 1: [TITLE]

## ¶1 · 127.11–128.29

> [p. 127] Ex istis patet per modum epylogi conclusio: capitulo III. a. q. dixi: quod domini temporales possunt legittime ac meritorie auferre divicias a quocunque clerico habitualiter abutente. Nam nec Deus foret aliter ordinator sufficiens sue ecclesie si non provideret pro casu valde possibili huiusmodi potestatem, nec habentes potestatem servarent caritatem fraternam si non imminente casu necessitatis corriperent, cum in vanum ad Dei iniuriam reciperent donum suum. Non ergo est sophisma insolitum dicere quod sic possunt, cum ad hoc habeant potestatem extendentem se ab infimo clerico usque ad Romanum pontificem; et de quanto hec potestas copiosius et extensius secundum caritatis regulas ponitur in effectu, de tanto est potentatui et ecclesie utilior. Et sic hec celestis tyriaca est vulpinorum sophismatum in ecclesia discurrencium destructiva, quam necesse est Deum ex veritatibus eternis conficere. Si enim Deus non potest deficere casu imminente alicui creature in sibi necessariis, quanto magis non deficiet suo sponse? Sed quomodo non sibi deficeret, si non imminente casu valde possibili de lapsu clericorum possessionatorum remedium provideret? Ideo non credo quod Deus posset auctorisare dominum secularem, nisi daret sibi huiusmodi potestatem. Oportet enim quodlibet membrum ecclesie Christi habere potestatem iuvandi, corripiendo vel alio modo quo expedit quodlibet membrum aliud sponse Christi. Et cum [p. 128] omnis talis potestas secundum Apostolum sit a Deo, quis dubitat quin omnis habens ipsam potest legittime ac meritorie uti illa? Nec video ordinaciorem modum utendi quam secundum regulam Christi, Math. XVIII corripere forma triplici, et peccato indurato in habitu et per consequens pertinaciter defensato negare tamquam tali ethnico vel publicano auxilium vel favorem; absit quod pretermittatur execucio huius legis quam Christus precipit, propter spem bonorum qui malis succederent. Ex hinc enim pocius forent boni nec potest Christus eis deficere in vite necessariis quam expedit, si ipsimet non ponant obicem. Cum ergo huiusmodi divicie a dominis temporalibus ex dictis V capitulo condicionaliter sunt donate, patet tota conclusio quam emuli sic impugnant, quod domini temporales habent potestatem ad auferendas divicias legittime ac meritorie eciam a tota ecclesia possessionatorum in casu quo eis habitualiter abutatur. Nam eo ipso quo habitualiter abutuntur diviciis datis temporalibus iniuste occupant aliena; et per consequens, cum dominis temporalibus infideliter ac proditorie iniuriantur ex dictis V capitulo, manifestum est quod ad eos maxime pertinet bona sua iniuste detenta repetere; debent enim in gracia et proporcionaliter ad peccatum notorium sui elemosinarii subtrahere medium peccandi quo sic abutitur. Non enim sic faciendo iniuriatur sibi, cum peccando cadit a iusticia nec ecclesie cum caritate prosunt universitati create distribuendo bona pauperibus, quibus sunt debita. Ideo toti mundo facerent complementum iusticie.

[ENGLISH]

## ¶2 · 128.30–129.38

> [p. 128] Nec est ille modus loquendi de posse insolitus, cum secundum glossam ordinariam Johannis XXII, questione II super isto verbo Augustinus in libro suo De Mendacio faciat homo et pro temporali salute anime quod potest etc. Ex hoc, inquit, capitulo habes quod solum illud dicimus posse facere quod iuste possumus facere, quandoque enim hec diccio posse denotat simul potenciam iuris et facti, ut Extra De Rescriptis sciscitatus, quandoque potenciam facti tantum ut VIII, questione I Moyses, quandoque [p. 129] refertur ad honestatem, De Penit. distinccione II Caritas, F. F. De Condicionibus Institucionum Filius, quandoque ad commoditatem, De Verborum Significacionibus Nepos. Cum ergo dictum posse sit tam iuris quam facti, honestatis quam commoditatis, quomodo non dicitur quod domini temporales possunt hoc facere? Nec obstat quod in casu preter ius ecclesie possunt hec facere, quia aliter non diceretur quod clerici possunt rebelles excommunicare vel penitentes absolvere aut religiosi quitquam facere, quod faciunt ex privilegio speciali, quia tunc non possent dotari; quod nimis foret absurdum. Quando enim imminet casus specialis, quo vel ex privilegio vel aliunde sit opus legitimum, certum est quod faciens potest illud facere, cum facit illud de iure; oracio enim capit ingenium quod quis facit hoc de iure speciali, et tamen non facit hoc de iure; aut quod facit hoc de Dei beneplacito instigante, et tamen non potest hoc facere. Omne quidem legitimum quod fit, fit de iure speciali et commissivo. Ymmo si diligenter attendimus, ex lege caritatis que est ius communissimum, possunt domini temporales defectus nominatos corrigere; nec est aliquis ita cecus ut dicat temporales dominos hec non posse nec habere istam potenciam nisi illa potestas vel potencia sit in actu. Nam secundum methaphysicos et politicos potestas et potencia in creaturis precedunt actum nedum naturaliter sed ut plurimum temporaliter. Aliter enim nemo posset quitquam facere quod non facit; sed certum est quod sic non loquitur quisquam rectiloquus. Sufficit ergo si domini habent potestatem sibi collatam a Deo, mediante qua possunt iuste sic facere, ad hoc quod possunt sic facere; possunt enim homines facere opus erogacionis, ut dare elemosinam ad hoc quod iura humana non necessitant, possuntque multa facere bona utilia, ut opera nature et negociacionis, que sunt opera neutra humanis iuribus; possunt eciam homines de facto facere opera inordinata que iura humana nedum non autenticant sed prohibent. Ideo signaliter ponunt politici quadruplex genus posse.

[ENGLISH]

## ¶3 · 129.39–130.4

> [p. 129] Sed patet theologis noscentibus quomodo quelibet divina volicio est ius quoddam, et quomodo regimen [p. 130] cuiuscunque actus humani Deus habet volicionem eternam quod solum illud possumus, quod de iure possumus, quia de volicione divina universali vel singulari procedit substancia cuiuscunque actus hominis boni vel mali.

[ENGLISH]

## ¶4 · 130.5–130.26

> [p. 130] Ulterius quantum ad verbum auferre patet quod est creberrimum in scriptura, sic quod qui aliquod ceperit ab aliquo iuste vel iniuste, violente vel voluntarie, ad sui comodum vel incomodum, auferre dicitur ab eodem: iuste, ut Luc. VIII, 18 quicunque non habet et quod putet se habere auferetur ab eo, et Math. XXI, 43: Auferetur a nobis regnum Dei; voluntarie subducta violencia, ut Marc. II, 20: Venient autem dies, cum auferetur ab eis sponsus; ad comodum pacientis, ut I. Cor. V, 13: Auferte malum ex nobis. Sic autem Spiritus Sanctus aufert obprobrium et contemptum et peccata mundi lenissime. Est eciam alia ablacio temporalis, ut Luc. XVI, 3 in parabola Salvatoris dicitur dominus villici ab eo auferre officium villicandi, alia autem perpetua, ut Luc. XIX, 24 in parabola Salvatoris: Auferte ab illo mnam. Unde miror qua fronte dicitur quod auferre sapit de virtute sermonis violenciam vel iniusticiam, cum hoc sit fundabile de grammatica vel scriptura; politici autem intelligunt auferre negative, quia iste aufert qui non dat, dum tamen in casu aliquo debet dare; et certum est quod non omnis talis ablacio sapit violenciam, ut patet ex natura negacionis.

[ENGLISH]

## ¶5 · 130.27–130.37

> [p. 130] Tercio notandum ex supradictis quod eo ipso quo homo quitquam occupat de bonis Domini, dum est in mortali peccato, abutitur isto bono. Et sic loquitur Apostolus I. Cor. IX de abusu potestatis et alibi de abusibus aliis sepius in scripturis. Patet ex hoc quod omnia dicta dona sunt data homini, ut serviat caritative Deo suo et sic serviendo mereatur finaliter beatitudinem. Quem ordinem homo pervertit, dum est in mortali peccato; ideo usum verum vertit in abusum, quia omni creature iniuriatur, dum sic tollit ab eis perfeccionem debitam et disciplinam creatori.

[ENGLISH]

## ¶6 · 130.38–131.4

> [p. 130] Sed iuxta modum loquendi Aristotelis XX Ethicorum sicut una irundo non facit ver, sic nec opera mala unum opus malum vel bonum per se inducit habitum vicii vel virtutis. Sed dum homo radicatur ad tantum [p. 131] in peccato mortali quod post triplicem correpcionem evangelicam permanet inobediens legi Christi; et tunc suppono ipsum notorie habituatum in malo et resipiscentem infra correpcionem evangelicam suppono dispositum.

[ENGLISH]

## ¶7 · 131.6–131.28

> [p. 131] Nec videtur michi ante talem correpcionem triplicem licere dominis temporalibus procedere clericum puniendo; sed post triplicem correpcionem, cum sit obstinatus, excommunicatus et hereticus, debet a quocunque potente secundum modum apcius castigari. Licet autem hec lex videtur universalis quoad omnes infames ex doctrina Christi, Math. XVIII, tamen specialiter respicit dominos temporales et suos promotos in casu quo eorum episcopi sint desides, ut notatur XVI, questione ultima: Filiis, inquit, nepotibus ac honestioribus propinquis eius qui construxit vel dotavit ecclesiam, licitum sit habere hanc solerciam, ut si sacerdotem aliquid ex collatis rebus defraudare previdit, aut honesta convencione compescant aut episcopo vel iudici corrigenda denuncient. Quod si talia episcopus agere contemptet, metropolitano suo hoc insinuari procurent. Si vero metropolitanus talia gerat, regis hoc auribus intimare non differant. Ipsis heredibus non liceat in eisdem rebus, quin si proprii iuris potestatem preferre, non rapinam, non fraudem ingerere, non violenciam quamcunque presumere, sed solum salutarem solicitudinem adhibere. Ecce lex canonica conformis legi Anglicane recitate quinto capitulo, iuxta quam conclusio mea debet esse legitime practisata.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 127:
3. Cod.: servant. Correxit in marg.
12. III. a. q. sic in cod.
21. Cod.: extedetem sic.
---
6. Isidorus l. c. (ed. Venet. 1483), fol. 26.

p. 128:
22. Cod.: pertinent.
23. Cod.: debent est enim.
33. Anime; in marg.: hominum.
---
1. Rom. XIII, 1.
9. I. Cor. XV.
32. Decret. Secunda Pars, Causa XXII, Quaest. II, cap. XV. Cf. Glossam ord. ad vocem Faciat, ubi locus plane explicatur.

p. 129:
15. ingenium; ita cod.
---
2, 3. Digg. XXVIII, 7, 15. L, 16, 125.

p. 130:
---

p. 131:
19. Cod.: torrida (= corriᵈᵃ) denunciet.
20. Cod.: temptet.
29. Recte: denuncient.
31. Cod.: super.
---
14. Decreti Sec. Pars, Quaest. VII, cap. XXXI.
29. Cf. Glossam ord. ad vocem Denuncient.
33. Recte: Idem credo facere patronum in ecclesia conventuali. Arg. LXIII dist. Reatina et capitulo Nobis.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 128: om nis talis potestas | sit a Deo, | faciat homo et pro temporali salute anime quod potest | Ex hoc, | capitulo habes qnod solum illud dicimus posse facere quod iuste possumus facere, quandoque enim hec | diccio posse denotat simul potenciam iuris et facti, ut Extra De Rescriptis sciscitatus, quandoque potenciam facti tantum ut VIII, questione I Moyses, quandoque
p. 129: refertur ad konestatem, DePenit.distinccione IICaritas, F.F. De Condicionibus fnstitucionum Filius, quandoque ad commoditatem, De Verborum Significacionibus Nepos.
p. 130: taking away. | quicunque non habet et quod putet se habere auferetur ab eo, | Aufereturxo a nobis regnum Dei; | Venient autem dies, cum auferetur ab eis sponsus; | Auferte malum ex nobis. | ab eo auferre officium villicandi, | Auferte ab illo mnam.
p. 131: nepotibus ac honestioribus pro- | pinquis eius qui construxit vel dotavit ecclesiam, licitum | sit habere hanc | solerciam, ut si sacerdotem aliquid ex collatis rebus defraudare previdit, aut honesta convencione compescant aut episcopo vel iudici corrigenda denuncient. 20 Qiiod si talia episcopus agere contemptet, metropolitano suo hoc insinuari procurent. Si vero metropolitanus talia gerat, regis hoc auribus intimare non differant. Ipsis heredibus non liceat in eisdem rebus, quin si proprii iuris potestatem preferre, non rapinam, non fraudem ingerere, non vi- | olenciam quamcunque presumere, sed solum salutarem solicitudinem adhibere. | patroni laici possunt accusare sacerdotem, | Constitutum, ymmo quilibet qui est de sua plebe. | De Testibus ex parle tua. | Et idem credo facere conventualem | patronum in ecclesia, Argumentum LXIII distinccione relativa et capitulo nobis, et capitulo lectis.
```

---

## Chunk 12-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-12-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-12-b
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "131.29–135.15"
divisions: "cap. 12 (heading 'CAPITULUM DUODECIMUM.' at 127.0); part 2 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1046 words; 1046 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n138–n142 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 12, part 2: [TITLE]

## ¶1 · 131.29–132.8

> [p. 131] Unde super illo verbo denunciet notat glossa ordinaria quod patroni laici possunt accusare sacerdotem, ut notatur supra eadem questione I Constitutum, ymmo quilibet qui est de sua plebe. Argumentum LXIII, distinccione Plebs. Extra. De Testibus ex parte tua. Et sequitur opinio doctorum extensior. Et idem credo facere conventualem patronum in ecclesia, Argumentum LXIII distinccione relativa et capitulo nobis, et capitulo lectis. Et dicit consequenter [p. 132] quod regis est talem corrigere, cum per ecclesiasticum iudicem cogi non potest. Unde XI, questione prima Petimus, XVII distinccione Nec licuit, vel eciam cum iudex ecclesiasticus deest, ut Extra de foro conpetenti, ex transmissa. Ecce quod in hiis duobus casibus licet clericum convenire coram iudice seculari. Et revera, si doctor non diceret, racio necessitat, quia aliter ex defectu divini remedii periret ecclesia.

[ENGLISH]

## ¶2 · 132.9–132.17

> [p. 132] Tercia practica et facillima foret ab indignis subtrahere prepositis bona aliis conferenda, ut notatur capitulo XL prime partis. Et talis non dacio dicitur esse ablacio, ut notat glossa XVI, questione I decime, probans ex multis legibus quod idem est auferre quod non dare; et sic patet conclusio ex sentencia doctorum iuris canonici. Si enim licet non dare tali indigno preposito, tunc liceret auferre ad modum loquendi eorum, et antecedens patet capitulo IV.

[ENGLISH]

## ¶3 · 132.18–132.26

> [p. 132] Sed contra istud ac supradicta VIII capitulo arguitur per Archidiaconum in Rosario super XI, questione I sicut enim neglectis, ubi postquam destruxerit conclusiones in partes, allegaverat premissa capitula, ita ex illis falsum concludit Hugucius et Laurencius in capitulo sequente; quia ergo ex falsis allegatis concludit falsum, econtra hec tercia pars conclusionis, in qua probatur quod in omni casu, sive civili sive criminali, per proprium episcopum clericus iudicetur.

[ENGLISH]

## ¶4 · 132.27–133.13

> [p. 132] Quantum ad istud sunt tria dicenda, primo quod iste doctor recitative secundum doctores quos nominat sic loquitur. In cuius evidenciam in neutra parte allegat pro se. Unde XI, questione III Nolite, super verbo audivit dicit idem Archidiaconus: Cuicunque, inquit, licet magno doctori non habeo credere nisi suum dictum per autenticam scripturam; et probat hoc spissim per iura canonica; cum ergo non allegat pro se, quod illa dicta sint falsa, videtur quod solum ex dictis duorum doctorum hec recitat; non enim est potestatis vel sciencie doctorum [p. 133] falsificare capitula precedencia sanctorum doctorum. Ex quibus concluditur quod licet in casu clericum coram iudice seculari convenire, sic quod iurisdicciones seculares et ecclesiastice sunt super clericis commixte. Unde XI, questione prima: Si que cause, sic dicitur: Hiis itaque respondetur, clerici ex officio episcopo sunt suppositi; ex possessionibus prediorum imperatoribus sunt obnoxii. Ab episcopo unccionem, decimaciones et primicias accipiunt; ab imperatore vero prediorum possessiones nanciscuntur. Nec dubium theologo cuius est concordare dicta sanctorum de correpcione et similibus ad suam facultatem spectantibus quin capitula precedencia illius questionis sint vera et a nemine abroganda.

[ENGLISH]

## ¶5 · 133.14–133.37

> [p. 133] Secundo dico quod non est de intencione huius doctoris nec alicuius sani capitis asserere, quod in nullo casu quitquid clericus vel religiosus fecerit debet puniri per iudicem secularem. Hoc enim foret tollere iura regnorum, ut patet specialiter de Francia et Anglia, ac hereticare consuetudines eorum de layco feodo, de iure patronatus et similibus, de causis civilibus que consequuntur forum rei eciam in clerico, et (quod maximum est), dare clericis audaciam ad spoliandum. Quis dubitat quin certi clerici possent resistere eciam pape in sua malicia? Et vox Dei testatur quod episcopus posset propter pecuniam esse segnis in corripiendo prelatos sue diocesis, ac papa ex causa consimili segnis in corripiendo episcopos, et sic si seculares non possunt manus apponere, periret ecclesia. Si ergo papa non potest ordinare talem legem quod quitquid fecerit non emendatur a laicis (ut patet capitulo proximo), quomodo potest universitas clericorum possessionatorum, cum sit eque peccabilis, illud statuere? Ideo sunt quotlibet regule canonice in quibus exprimitur quod clericus corrigatur a layco et (ut supra dixi) omnes negative canonis vel doctorum que videntur sonare oppositum debent modificari, quod hoc non licet nisi in casu et forma iuris, quia aliter ecclesia nimis perturbaret dominos seculares.

[ENGLISH]

## ¶6 · 134.1–134.27

> [p. 134] Unde sexto libro De Constitucionibus sic scribitur: Licet Romanus pontifex, qui iura omnia in scrinio pectoris sui censetur habere, constitucionem condendo posteriorem, priorem, quamvis de ipsa mencionem non facit, revocare noscatur; quia tamen locorum et personarum singularum consuetudines et statuta, cum sint facta et in facto consistant, potest probabiliter ignorare: ipsis, dum tamen sint racionabilia, per constitucionem a se noviter editam non expresse caveatur, in ipsa non intelligitur in aliquo derogare. Cum ergo consuetudines Anglie de conveniendo et puniendo clericos non sunt probate irracionabiles nec a sede apostolica revocate sed pocius confirmate, patet quod de intencione pape est quod non obstantibus legibus universalibus stent in suo robore sicut prius. Aliter enim iniuriatur dominis temporalibus non notatis. Unde Archidiaconus super verbo derogare sic scribit: Cum talia particularia papa presumitur ignorare, ista non nitetur revocare. Et XI, questione I Si que cause movet Archidyaconus dubium numquid sit appellandum in temporalibus ab episcopo ad regem. Et respondet: dic tu quod hodie certum est, quod in temporalibus appellatur ab episcopo ad archiepiscopum et non ad regem vel comitem, a quo temporalia illa tenentur; nisi aliud obtineat de antiqua et approbata consuetudine vel alio iure speciali aut feodali. Unde in regno Francie non audiuntur hodie prelati iura illa allegantes. Ecce exposicio et sensus Archidiaconi in hac parte.

[ENGLISH]

## ¶7 · 134.28–135.5

> [p. 134] Sed tercio accedendo ad mentem decreti, patet quod nec prius nec posterius allegatis sit contraria; volunt enim nonnulle constituciones quod clericis in quacunque causa contendentibus debent primo coram suo ordinario conveniri et ibi pacificari, nisi fuerint rebelles suo episcopo, vel episcopus desit vel approbata consuetudo regni opositum requirat. Unde XI, questione I de presbiteri persona, et est infra illa XIV capitula per Archidyaconum approbata, ubi sic scribitur: Si quis contra aliquem clericum vel monachum habet aliquam accusacionem, doceat prius suum episcopum cui horum unusquisque subiaceat. Ille [p. 135] vero causam inter eos diiudicet, et si quidem utraque pars hiis que iudicatur prius, dicit glossa ordinaria, dicas quod prius adeat clericus iudicem ecclesiasticum quam secularem. Et infra: Consuetudo tamen in talibus dat iurisdiccionem.

[ENGLISH]

## ¶8 · 135.6–135.15

> [p. 135] Ex istis colligitur quod non repugnat clericum conveniri in casibus limitatis in iure coram iudice seculari. Unde non dubium, quandocunque clericus convenitur coram iudice seculari, defectus est vel ex parte clerici vel episcopi vel utriusque, quia clericus non faceret enormia, unde debeat coram seculari iudice conveniri, et quoad lites civiles debet se episcopo suo submittere et renunciare civilitati, si oporteret, et episcopus debet partes ne ulterius prosiliant concordare, quia si ista deficiant, quis dubitat quin aliunde remedium sit querendum?

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 131:
19. Cod.: torrida (= corriᵈᵃ) denunciet.
20. Cod.: temptet.
29. Recte: denuncient.
31. Cod.: super.
---
14. Decreti Sec. Pars, Quaest. VII, cap. XXXI.
29. Cf. Glossam ord. ad vocem Denuncient.
33. Recte: Idem credo facere patronum in ecclesia conventuali. Arg. LXIII dist. Reatina et capitulo Nobis.

p. 132:
3. Cod.: vel secundo.
4. deest. Recte: deses est.
22. Cod.: et capitulo.
26. iudicetur; in marg.: In criminali.
32. dictum. Adde: probaverit.
---
1. Ibidem ad vocem Regis.
12. Glossa ord. ad decret. Decimae. Causa XVI, Quaest. I, cap. LXVI.
19. De Archidiacono, cf. De Ecclesia, p. 68.
20. Recte: Sicut enim tibi, cap. XXX.
22. De Hugutio vide De Ecclesia, p. 518. De Laurencio vide Schulte, Quellen und Litteratur des canonischen Rechtes, I, 191.

p. 133:
22. Spectandum in cod.
27. In marg.: Ecclesia periret, si manus secularium non apponeretur in certo casu.
---
5. Cap. XXVI.
19. Cf. Determ. Joh. Wycliff, De Dominio contra unum monachum, Lewis, The history of . . John Wicliffe (ed. 1720) p. 364: Unde hucusque non audebat ecclesia Romana dirumpere leges secularium dominorum . . antequam fuerat sic dotata de layco feodo, de jure patronatus et sibi similibus . . .

p. 134:
6. Cod.: facti.
7. propabiliter (sic) in marg.; in textu presbyt. extinct.
17. nitetur. Cod.: inteꝰ = intelligitur. In marg.: Clericus potest conveniri coram seculari iudice.
26. Cod.: sit deest.
33. Cod : regis.
---
2. Sexti Decret. lib. I, tit. II, cap. I.
34. Recte: De persona presbyteri. Cap. XXXVIII.

p. 135:
17. Cod.: intelligentes.
---
2. Recte: his que iudicata sunt non acquieverit et iubemus per loci iudicem execucioni perfecte mandari.
35. Decret. Greg., lib. V, tit. XXXIX, cap. XXXV.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 131: nepotibus ac honestioribus pro- | pinquis eius qui construxit vel dotavit ecclesiam, licitum | sit habere hanc | solerciam, ut si sacerdotem aliquid ex collatis rebus defraudare previdit, aut honesta convencione compescant aut episcopo vel iudici corrigenda denuncient. 20 Qiiod si talia episcopus agere contemptet, metropolitano suo hoc insinuari procurent. Si vero metropolitanus talia gerat, regis hoc auribus intimare non differant. Ipsis heredibus non liceat in eisdem rebus, quin si proprii iuris potestatem preferre, non rapinam, non fraudem ingerere, non vi- | olenciam quamcunque presumere, sed solum salutarem solicitudinem adhibere. | patroni laici possunt accusare sacerdotem, | Constitutum, ymmo quilibet qui est de sua plebe. | De Testibus ex parle tua. | Et idem credo facere conventualem | patronum in ecclesia, Argumentum LXIII distinccione relativa et capitulo nobis, et capitulo lectis.
p. 132: regis est talem corrigere, cum per ecclesiasticum iudicem cogi non potest. | distinccione Nec licuit, vel eciam cum iudex ecclesiasticus deest, ut Extra de foro conpetenti, ex transmissa. | idem est auferre quod non dare; | $icut enim neglectis, | Nolite, super verbo audivit | licet magno doctori non habeo credere nisi suum dictum per autenticam scripturam; | hoc spissim per iura canonica;
p. 133: Si que cause, | itaque respondetur, clerici ex ofjicio episcopo suut suppositi; | ex possessionibus prediorum imperatoribus sunt obnoxii. Ab episcopo unccionem, decimaciones et primicias accipiunt; ab imperatore vero prediorum possessiones nan-
p. 134: Licet Romanus pontifex, qui iura omnia in scrinio pectoris | su i censctur habcre, constitucionem condendo vosteriorem, | prwrem, quamvis de ipsa mcncionem non facit, revocare | noscatur; quia tamen locorum et personarum singularum | consuetudines et statuta, cum sint facta et in facto consistant, | potest probabiliter ignorare: ipsis, dum tamen sint racionabilia, per constitucionem a se noviter editam non expresse caveatur, in ipsa non intelligitur in aliquo derogare. | Cum taha particularia papa presumitur ignorare, ista non nitetur revocare. | Si que cause | dic tu quod | hodie certum est, quod in temporalibus appellatur ab episcopo ad archiepiscopum et non ad regem vel comitem, a quo temporalia illa tenentur; nisi aliud obtineat de antiqua et approbata consuetudine vel alio iure speciali aut feodali. Unde in regno Francie non audiuntur hodie prelati iura 2? illa allegantes. | de presbiteri persona, | Si quis contra aliquem clericum vel monachum habet aliquam accusacionem, doceat prius suiun episcopum cui horum unusquisque subiaceat. llle
p. 135: vero causam inter eos diiudicet, et si quidem utraque | pars hiis que iudicatur prius, | quod prius adeat clericus iudicem ecclesiasticum quam | Consuetudo tamen m talwus dat | Ut fame, | Laici vero citra excommunicacionis | sentenciam capere clericos et ad iudicium trahere | possunt si oporteat, eciam violenter, dum tamen illudde mandato faciant prelatorum quorum illi sunt iurisdiccioni subiecti,
```

---

## Chunk 12-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-2/wyc-civ-dom-2-12-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-2-12-c
work_la: Tractatus de civili dominio, liber secundus
work_en: On Civil Lordship, Book II
volume_slug: civ-dom-2
editor: Johann Loserth
year: 1900
pages: "135.17–139.36"
divisions: "cap. 12 (heading 'CAPITULUM DUODECIMUM.' at 127.0); part 3 of 5, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [decivilidominio0002ioha, fordham, latinworks05wycl]
check: "1320 words; 1320 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks05wycl, leaves n142–n146 (printed p. = leaf − 7)"
status: draft
---

# *De civili dominio II*, chapter 12, part 3: [TITLE]

## ¶1 · 135.17–136.28

> [p. 135] Et patet quod male intelligens dicta priora sanctorum, quod preter formam vel casum iuris in quacunque causa civili debet clericus coram seculari iudice conveniri, falsum intelligit et conclusionem ad sensum consimilem sophistice concludit; sed hoc non sonant dicta sanctorum. Et patet quomodo hoc verbum abbreviatum nisi in forma et casibus limitatis in iure contra omnes apparentes repugnancias dictorum vel iurium allegandas. Et si queratur ubi fundatur illius glosa, patet quod ubicunque iura ponunt particulares casus, in quibus licet clericum coram seculari iudice conveniri. Nec credat aliquis quod oportet in quocunque casu clericum puniendum a laicis prius per suum episcopum sensibiliter degradari, quia posset contingere quod episcopus suus foret insufficiens vel negligens, aut quod mora degradacionis huiusmodi periculum traheret tranquillitatis reipublice turbativum; nunquam tamen licet hoc facere nisi auctoritate episcopi. Unde Extra De Sentencia Excommunicacionis libro quinto Ut fame, sic dicit: Laici vero citra excommunicacionis sentenciam capere clericos et ad iudicium trahere possunt si oporteat, eciam violenter, dum tamen illud de mandato faciant prelatorum quorum illi sunt iurisdiccioni subiecti, [p. 136] quorum est corrigere criminosos, cum hoc non ipsi, sed illi quorum auctoritate hoc faciunt facere videntur; dum tamen non in amplius eorum violencia se extendit quam defensio vel rebellio exigit clericorum. Et revera nisi talis execucio posset fieri ante degradacionem faciendam per diocesanum, nimis perturbaretur ecclesia Anglicana Ideo non est credendum quod lex ecclesie nisi in casu et forma legitima hoc requirit; unde Extra De Sentencia Excommunicacionis libro quinto: In audiencia nostra talis fuit ex parte tua proposita consultacio, utrum clerici qui arma militaria eciam relicto habitu clericali gestare nullatenus erubescunt, si eis fuerit iniuria illata corporalis vel se a capcione redemerint, illa debeant clericorum inmunitate gaudere, qua pro temeraria manuum inieccione facta in clericum excommunicatus quis ipso iure notatur? Ad hoc tibi taliter respondemus, quod cum frustra ecclesie implorat auxilium qui committit in ipsam, et lex secularium principum hoc responso satis afferat efficax argumentum, qua manifestum cautum habetur matronam cuius pudicicia attemptata fuerit non posse iniuriarum agere, si in veste meretricali fuerit deprehensa: huiusmodi clerici si a prelatis suis tercio commoniti militaria arma noluerunt deponere, de privilegio clericorum subsidium aliquod habere non debent Et supra De Privilegiis et Excessibus privilegiorum eodem libro Ex parte tua scribit papa regine Anglie quod clerici forisfacientes pretextu privilegii clericalis debent saltem ex tollerancia ecclesie secundum iurisdicionem laycam castigari.

[ENGLISH]

## ¶2 · 136.29–137.14

> [p. 136] Ex istis videtur michi quod dogmatisare pertinaciter quod nulli domini temporales possunt iuste auferre a clericis vel monachis bona sua quomodocunque peccaverint est heresis non minus periculosa quam heresis Beghardorum. Patet sic: Ex uno latere oportet concedere omnes clericos esse incorrigibiles ex peccato in Spiritum Sanctum vel inpeccabiles, ut dicti heretici sompniant, et ex alio latere quod secularis potestas data a Deo non possit se extendere ad correccionem evangelicam [p. 137] clericorum, quod est contra scripturam sacram, Math. XVIII et Joh. XIII. Si enim clerici per seculares possent corripi efficaciter et puniri, hoc foret potissime per ablacionem bonorum temporalium, naturalium aut fortune, cum tales pene sint mitissime et propter timorem puerilem a peccatis maxime abstractive. Cum ergo utraque istarum parcium sit falsa, scripture sacre contraria, patet quod sapit heresim, dum fuerit pertinaciter edocta. Si enim est potestas dominorum temporalium quam Apostolus dicit datam a Deo, ut ministrent sibi per potenciam coactivam in eum qui male facit, videtur quod, sacerdote peius faciente quam laycus nec tunc exempto per dignitatem ordinis, potestas domini temporalis se extendit ad eius correpcionem efficacem.

[ENGLISH]

## ¶3 · 137.15–137.20

> [p. 137] Item, reges veteris testamenti habuerunt potestatem se extendentem ad castigacionem summi pontificis, ut patuit quinto capitulo. Sed reges novi testamenti debent esse caritativiores et sacerdotes eis obedienciores, ergo potestas regum novi testamenti sufficit ad castigandum eciam pontifices obvios legi Christi et cetera.

[ENGLISH]

## ¶4 · 137.21–137.26

> [p. 137] Item, iuxta dicta tercio capitulo quilibet christianus debet pugnare et resistere diabolo, licet sit superior in natura; sed omnis sacerdos obstinatus vians cum domino seculari est eiusdem nature cum eo: ergo nedum potest licere sibi resistere sed racione universalis mandati ipsum efficaciter et caritative corripere.

[ENGLISH]

## ¶5 · 137.27–138.7

> [p. 137] Item, quodlibet membrum ecclesie debet iuvare quodcunque, domini temporales sunt membra ecclesie cum sacerdotibus possessionatis, ergo debent iuvare eos; sed in casu possibili precipuum iuvamentum foret auferre ab illis bona sua: ergo in casu possibili hoc debent. Cum ergo potestas vel gladius de quo loquitur Apostolus possit ad hoc sufficere et per consequens superfluit eis aliam ponere, videtur quod habent potestatem que in casu ad correpcionem clerici se extendit. Si enim debeo dirigere iumentum inimici errans vel prostratum, ut patet Exod. XXIII, quanto magis in novo testamento debeo data michi oportunitate et potencia liberare animam curati mei illaqueati cum mamona iniquitatis de fauce diaboli? [p. 138] Unde Lyncolniensis epistola LXXI docet quod secundum species specialissimas, que divisiones ulteriores non capiunt, debemus et prelatos arguere: talis, inquit, malorum manifestacio aput eos qui bonum et verum diligunt est vera et pia verendorum occultacio, quia in numero bonorum posicio quorum tecta sunt peccata.

[ENGLISH]

## ¶6 · 138.8–138.31

> [p. 138] Item, cum quedam sit potencia facti et quedam iuris, ponitur quod rex Anglie de facto auferat temporalia, ut facit communiter ab ecclesiastico delinquente; et posito quod eorum subtraccio sit occasio ecclesiastico relinquendi seculum et religiose tendendi in Deum. Iste casus non negabitur a theologo vel catholico fimo temporalium non cecato. Nam secundum Augustinum expedit multos incidisse in manifesta peccata, ut cognoscentes propriam fragilitatem vivant humilius et dolendo peccatum caveant caucius peccare de cetero. Multo magis ergo expedit multos fuisse pauperes et caruisse civili dominio. Admisso ergo casu patet quod rex Anglie facit bonum opus de genere; sed omne tale potest bene fieri, ergo potest bene auferre ab ecclesiastico dicta bona. Si enim maior pars operum malorum de genere potest bene fieri, multo magis quodcunque opus bonum de genere. Non enim repugnat caritati vel gracie quod ab illa procedat huiusmodi opus bonum. Nec dubium quin Deus in tali casu daret regi Anglie potenciam, quam eternaliter ordinaret ad perficiendum eius beneplacitum. Posito ergo quod rex et dictus clericus conregnent in celo, foret noticia et gaudium de subtraccione tali temporalium, licet modo propter cecitatem puerilem appareat nobis animalibus esse dampniferum.

[ENGLISH]

## ¶7 · 138.32–139.8

> [p. 138] Item, iuxta proximo assumpta, omne opus humanum iustum potest iuste fieri ab eodem, sed iustum est quod quicunque habituati peccatis mortalibus priventur dominio temporalium que occupant; ergo cum multis operibus secularium dominorum ecclesiastici huiusmodi privantur talibus temporalibus, sequitur quod domini hec possunt iuste perficere. Si enim lex racionalis, ut patet de multis [p. 139] superius allegatis, dictat quod seculares domini sic auferant, indubie iuste possunt auferre. Ymmo lex eterna tunc dedit eis potestatem et auctoritatem ad taliter faciendum vel auferendum. Aliter enim defamaretur lex et quicunque ipsam autenticans, implens vel defendens, si non possit esse iusta eius execucio. Nullum enim opus iustum per se extinguit caritatem, cum tunc posset perdere caritatem invitus.

[ENGLISH]

## ¶8 · 139.9–139.21

> [p. 139] Pro declaracione minoris suppono ex dictis quod omnis habituatus in peccato mortali caret quocunque vero dominio et usu licito operis eciam boni de genere. Unde ad huius gignenda, suppono quod sicut malum de genere potest bene fieri, sic bonum de genere potest male fieri Prima pars patet de homicidio et quocunque opere extrinseco penali vel ex circumstancia iniusta, que omnia ex rectificante circumstancia possunt esse iusta, ut si carnifex occideret Petrum reum ex mandato et caritativa intencione pacificandi rempublicam, tunc illud homicidium foret iustum, et sic de actu adulterii et quacunque creatura Dei que non potest esse per se aut inseparabiliter viciosa.

[ENGLISH]

## ¶9 · 139.22–139.36

> [p. 139] Et secunda pars patet de sacerdotibus conficientibus et ministrantibus sacramenta qui licet faciant bona tamen male, quia ad sui dampnacionem, ut Extra De Collusione detegenda, capitulo primo in verbo qualitas, dicit glossa Bernhardi: Deus, inquit, non est remunerator nominum sed adverbiorum, hoc est, tantum dicere: non remunerat Deus bonum quod fit, sed quod bene fit. Unde non remunerat iudeos qui Christum crucifixerunt, licet mors Christi bona fuit, quia per illam de penis inferni nos redemit, ideo quod non remuneravit eos, quia non bene fecerunt; Deus enim cor interrogat non manum, ut XIV, questione IV Si quid invenisti; nec considerat que fiunt sed quo animo fiunt, ut XV, questione VII, capitulo I. Et eandem sentenciam dicit sanctus Thomas in summa sua De Compendio Theologie et alii doctores concorditer.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 135:
17. Cod.: intelligentes.
---
2. Recte: his que iudicata sunt non acquieverit et iubemus per loci iudicem execucioni perfecte mandari.
35. Decret. Greg., lib. V, tit. XXXIX, cap. XXXV.

p. 136:
13. Cod.: vel se accepcione.
19. Cod.: contra manifestum.
22. Cod.: militate; ib. Cod.: voluerunt.
24. Cod.: debet; in marg.: Frustra ecclesia implorat auxilium qui committit in ipsam.
25. Cod.: regno Anglie; in marg.: Dogmatizare pertinaciter hereticum constituit, secundum quid.
33. In marg.: Heresis Beghardorum.
---
8. Cap. XXV.
25. Decret. Greg. lib. V, tit. XXXIII, cap. XXVII.

p. 137:
---

p. 138:
14. Cod : Aug (sic).
23. Cod.: bonum deest.
---
14. Cf. Serm. IV, 383, I, 369.

p. 139:
8. Cod.: ex perdere.
35. Cod.: in sentencia.
---
25. In decretali supra laudata hic locus non extat. De Bernhardo glossatore cf. Schulte, l. c. pag. 175—182.
26. Cf. Op. Ev. II, cap. XXVIII, p. 346.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 135: vero causam inter eos diiudicet, et si quidem utraque | pars hiis que iudicatur prius, | quod prius adeat clericus iudicem ecclesiasticum quam | Consuetudo tamen m talwus dat | Ut fame, | Laici vero citra excommunicacionis | sentenciam capere clericos et ad iudicium trahere | possunt si oporteat, eciam violenter, dum tamen illudde mandato faciant prelatorum quorum illi sunt iurisdiccioni subiecti,
p. 136: quorum est corrigere criminosos, cum hoc non ipsi, sed illi quorum auctoritate hoc faciunt facere videntur; dum tamen non in amplius eorum violencia se extendit quam defensio vel rebellio exigit clericorum. | In audiencia noslra talis fuit ex parte tua proposita consultacio, utrum clerici | qui arma militaria eciam relicto habitu clericali gestare nullatenus erubescunt, si eis fuerit iniuria illata corporalis vel se a capcione redemerint, illa debeant clericorum inmunitate gaudere, qua pro temeraria manuum inieccione facta in clericum excommunicatus quis ipso iure notatur? | Ad hoc tibi taliter respondemus, quod cum frustra ecclesie implorat auxilium qui committit in ipsam, et lex secularium principum hoc responso satis afferat efficax argumentum, qua manifestum cautum habetur matronam cuius pudicicia attemptata fuerit non posse iniuriarum agere, si in veste | meretricali fuerit deprehensa: huiusmodi clerici si a prelatis suis tercio commoniti militaria arma noluerunt deponere, de privilegio clericorum subsidium aliquod habere | Ex parte tua
p. 138: quod se- | cundum species specialissimas, que divisiones ulteriores | iwn capiunt, | malorum manifestacio aput eos qui bonum et verum diligunt est vera et pia verendorum occultacio, | expedit multos incidisse in manifesta peccata, ut cog- | noscentes propriam fragilitatem vivant humilius et dolendo peccatum caveant caucius peccare de cetero.
p. 139: non est remunerator nomimun sed adverbiorum, | tantum dicere: non remunerat Deus bonum quod fit, sed quod bene fit. | Si quid invenisti; | ex perdere. | Bonum de genere potest malc tieri, malum de genere potest bene fieri, declaratur. | in scntencia.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **11-d** (pp. 125–127): p. 126 *vendicione*; p. 126 *temporalibus*
- **12-a** (pp. 127–131): none
- **12-b** (pp. 131–135): none
- **12-c** (pp. 135–139): none
