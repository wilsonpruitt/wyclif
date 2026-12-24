# Translation brief: civ-dom-3b 21-d–21-g

You translate these 4 chunk(s) of Wyclif's *Tractatus de civili dominio, liber tercius* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-3b/wyc-civ-dom-3b-21-d.md chunks/civ-dom-3b/wyc-civ-dom-3b-21-e.md chunks/civ-dom-3b/wyc-civ-dom-3b-21-f.md chunks/civ-dom-3b/wyc-civ-dom-3b-21-g.md` once and fix what it reports.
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

# TRANSLATOR CARD — one *De civili dominio* III chunk (tome 2)

This card replaces reading CONVENTIONS, the pilot and Thakkar in full: it is their working core.
Adapted from the reviewed *De apostasia* card (2026-12-01). Read it, then `GLOSSARY.md`,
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

*Tractatus de civili dominio, liber tercius*, ed. Johann Loserth (Wyclif Society): **tome 2 (1904)**, which also carries
Loserth's Introduction. Plates: archive.org `latinworks07wycl` (**leaf = page − 355**: p. 377 = n0022, p. 598 = n0243;
leaf images in `text/civ-dom-3b/raw/leaves/`). Book III of *De civili dominio* = the fifth book of Wyclif's *Summa
theologie* (LEDGER E19a-1). Book I is translated on this site (`chunks/civ-dom-1/`, ledger prefix `L`), and so is **tome 1
of this book, chapters I–XVIII** (`chunks/civ-dom-3a/`, pp. 1–376, ledger prefix `B`, site `/civ-dom-3a/cap/N/x/`): your
predecessor chunks. No English translation of Book III is known.

**Scope: the whole of tome 2, chapters XIX–XXVII, pp. 377–647, then the manuscript's own table of chapters,
*Incipiunt capitula libri quinti* (pp. 648 ff., chunk ids `reg-*`), which summarises all 27 chapters and is translated
like the body.** Chunk ids `19-a` … `27-x`; headings `CAPITULUM NONUMDECIMUM.` … `CAPITULUM VICESIMUM SEPTIMUM.` as printed.
Only `19-a` carries a `## Headnote` (for tome 2: see Model of register); every other chunk opens with its title line only.
Ledger ids stay `B<chunk>-<n>` (`B19a-1`): tome 1's ids run 01–18, so they cannot collide.
Chapter XIX opens *Decimo nono arguitur sic*: it carries on the count of the arguments for clerical civil lordship
that tome 1's last chapters set out and answer (the MS table: ch. XVIII *respondet ad undeviginti argumenta*): read `chunks/civ-dom-3a/wyc-civ-dom-3a-18-f.md` (and 18-a's
opening) before 19-a, and keep its rendering of the arguments' frame.

- **The treatise.** Book III turns from the law of Christ in general to religion: *religio* and *ordo*, Christ's
  religion as the one perfect order, the "private religions" measured against it; then endowment, tithes, the clergy's
  civil lordship. Tome 2 carries the last arguments for clerical civil lordship and Wyclif's replies (ch. XIX: the Magi,
  the pope over the emperor, clerics and secular honour, dispensing temporal goods …), then the second "little fox"
  that spoils the vineyard (ch. XX, *Secunda vulpis*), *civilitas* as the difference between clergy and laity (XXI),
  and the chapters on prayer, almsgiving, suffrages and the merit of the church for the dead that close the book
  (XXII–XXVII). Check every summary against the Latin: these lines are the coordinator's from the MS table of chapters.
  A **treatise** in the first person: suppositions, conclusions, objections, answers.

**One manuscript: Vienna, Court (now National) Library cod. 1340** (Loserth, Introduction, vol. IV pp. xix–xx: "Codex
1340 … contains De Civili Dominio fol. 1–266"; Book III's incipit *Ut supradicta de lege Christi in genere plus
lucescant*). Early 15th century, written in part on scraped parchment; probably at one remove from the copy made
in England by the Bohemian students Faulfiš and Kněhnice (1407). Loserth: "There is not a page of the MS. on which
there are not one or more such mistakes" (miscopied words, omitted words and sentences). The MS also carries
marginal contents notes (not by Wyclif), absent from the transcript Loserth worked from.

**The editor's text** is Loserth's emended text. **The page foot** (in your brief as "apparatus", by page) is keyed by
**line number**, two tiers: (1) `Cod.: discupulos.` = the manuscript reads so where Loserth prints a correction;
`Cod.: prior deest.` = the MS lacks a word Loserth supplies; `Hic locus corruptus est` = he despaired; (2) his source
notes (`5 et 17. De Civili Dominio I, capp. XLIII et XLIV, p. 399`; `11. Jac. I, 26.`): use those for the LEDGER
(`editor`). His Introduction lists early emendations he made (p. 3.1 *vana* for MS *varia*; 4.12 *forcium* for
*tercium*; 6.27 *sua*; 7.38 *quod*; 8.29 *ergo* for *ego*; 11.4 *caritative* for *caritatem*): the print stands.

**Variants: list, don't note.** A *Cod.* reading that is a mere slip of the copyist goes in the Transcription notes'
variant list only; a **T** note only where Loserth's correction or supply changes the sense (a supplied word, a
corrupt place). Target ≤ 1 note per 70 Latin words.

**The printed line numbers count the chapter heading** (p. 377: heading = line 1, *regalie* = 5). A variant keyed to
line N may sit on the line next to it: find it by its words.

**Side-notes: not reproduced.** The margin is Loserth's short English abstract (*Of orders.*, *Christ is the head of
every order.*): not translated or shown; the headnote says so once. ⛔ Never cite it as the text; it may be cited as
the editor's construal ("the editor's margin").

**Transcription notes, margin matter:** never copy raw margin OCR. ONE clean line: "**Margin matter not
reproduced:** the editor's English abstract; the folio sigla (152ᵇ, 153ᵃ …) and section letters (A)."
⚠ **Canon-law citations name the chapter by its incipit**: after a title or *capitulo*, two or three words that look
like a clause are usually the canon's opening words: italicise them as a title and say so in the note.
⚠ **Wyclif's own cross-references count the books of the *Summa*:** *De mand. div.* = 1, *De statu innoc.* = 2,
*De civ. dom.* I = 3, II = 4, III = 5 (LEDGER E19a-1, E02f-2). So *duobus ultimis capitulis tercii huius* (1.5, 1.17)
= the last two chapters of the third book, *De civ. dom.* I capp. XLIII–XLIV, as Loserth's foot says (p. 399 = Poole's
page). Book I is translated in `chunks/civ-dom-1/` (chapter N = `wyc-civ-dom-1-NN-x.md`, Poole's pages in the front
matter): cite our chunk in the S note. Check any other *capitulo N* of his own before glossing it.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against a four-scan OCR vote throughout (no Fordham for this volume); residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/civ-dom-3b/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/civ-dom-3b/raw/leaves/nLEAF.jpg`,
  LEAF = page − 355 padded to four digits: p. 377 = `n0022.jpg`). **The editor's printed text governs** (as for the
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
   (earlier volumes) Wave 2: *traditor* traitor (not *proditor*) · *iuste moraliter / naturaliter* justly, morally / naturally
   (never merged) · *possidere / possessio* possess / possession · *pena dampni / sensus* the penalty of loss / of
   sense · *mundani* worldly men · *pedum posicio* the placing of feet (seisin).
   (earlier volumes) Wave 3: *acomodare* loan, lend for use (not *prestare*) · *tyrannus* tyrant · *donatorius* donee ·
   *simulacrum* idol · *prescius* foreknowing (not *prescitus*) · *vendicacio* claim · *conquestus* conquest.
   (earlier volumes) Wave 4: *fama* reputation (*infamis* disreputable, *famatus* reputed) · *diffamare* defame / spread
   abroad, by sense · *condonacio* joint bestowal (not pardon, here) · *esse existere* existing-being ·
   *terminative* terminatively · *burdacio* jesting · *ususfructus* usufruct · *scandalizari* be scandalized.
   (earlier volumes) Wave 5: *liberi tenentes* free tenants · *donarium* gift (as *donum*) · *rebellio penalis* penal rebellion.
   (earlier volumes) Wave 6: *servus* servant (not *servitus* / *servicium*) · *minister / ministrare / ministerium* minister /
   minister (to) / ministry · *ballivus* bailiff · *regimentum / regimen* governance / rule · *regulus* kinglet ·
   *virga / baculus* rod / staff · *dives in Deum / in mundum* rich toward God / toward the world.
   (earlier volumes) Wave 7 (the community of goods, chs. 13 ff.): *communicacio / communicare* sharing / share (not
   "communicate") · *proprietas* ownership · *communia* common [things] · *procuracio* stewardship · *amicicia*
   friendship · *benivolencia* benevolence · *usibile* usable thing · *rapina / furtum / latrocinium* robbery /
   theft / brigandage · *servitor / ministrator* server / one who ministers · full list in GLOSSARY.
   ⚑ Stage 9: *communicare / communicacio* CONTEXTUAL — of goods → share; of church communion (excommunication,
   chs. 38–43) → communicate (with) / communion.
   (earlier volumes) Wave 8: *vindicare / vindicta* avenge / vengeance (not *vendicacio*) · *iniuria / iniuriari* wrong / to wrong
   (not injury) · *condicio (caritatis)* condition · *caritas obiectiva / subiectiva* · *sompnus / sompnium* sleep /
   dream · *accidia* sloth · *intelleccio* understanding (not *intellectus*) · full list in GLOSSARY.
   (earlier volumes) Wave 9: *particula* clause · *abdicare / alienare* abdicate / alienate · *ex equo* on equal terms ·
   *communicans / incommunicans* sharing / not sharing · *proprietarius* (noun) proprietor · *civiliter / ewangelice*
   civilly / evangelically · *lex caritatis* the law of charity · *ius divinum / canonicum / civile / humanum* ·
   *appreciari* value (not appreciate) · full list in GLOSSARY.
   (earlier volumes) Wave 10: *villicus* steward (Luke 16) · *custos* custodian / keeper · *vinculum* bond · *interesse* (noun) interest, a stake · *appellacio* appeal · *rectificacio* rectification · 1 Tim 6:17 *prestat* "lends" (not Douay "giveth": Wyclif's *prestarius* argument; G note) — ONLY where Wyclif argues from *prestat* (ch. 20); a bare quotation of the verse elsewhere keeps Douay "giveth" · full list in GLOSSARY.
   (earlier volumes) Wave 11: *politici* = *pollitici* (politic men; both spellings) · Douay wording kept inside scripture even against a ruled term (Num 23:21 *simulacrum* image god; G note) · *civilitas* civil standing (the civil order itself where so; C note) · full list in GLOSSARY.
   (earlier volumes) Wave 12: *vita activa / contemplativa* active / contemplative life · *vita neutra / media* · *speculativi* speculative men (not *contemplativi*) · *bigamia* bigamy (here also two wives at once, Lamech; C note) · full list in GLOSSARY.
   (earlier volumes) Wave 13: *radius (textoris)* shuttle · *licium* thread · *iusticia regitiva / punitiva* ruling / punitive justice · *iustificare* (subjects) bring to justice, not justify · *plebs / populus* the commons / the people · *legifer* lawgiver · full list in GLOSSARY.
   (earlier volumes) Wave 14: *regalia* (here) kingship as a polity · *munus* gift ("bribe" only where the sense is corrupt giving; Douay inside scripture) · full list in GLOSSARY.
   (earlier volumes) Wave 15: *expectancia* expectancy · *suecio* habituation · *secundogenitus / postgenitus* second-born / later-born · *proprietas* (of a divine person) property, kept apart from ownership · (in *De civ. dom.*) Poole's English side-notes were cited as his construal; here the editors' margin may be cited the same way ("the editors' margin") · full list in GLOSSARY.
   (earlier volumes) Wave 16: *mancipium / mancipare* chattel-slave / enslave · *addicio (addictio)* consignment to servitude (not addition) · *manumittere* manumit · *conservi* fellow servants · *civiliste* civilians (civil lawyers) · full list in GLOSSARY.
   (earlier volumes) Wave 17: *generositas* high birth · *ingenuitas* freeborn dignity · *nativus* born bondman · *ancilla* maidservant · (1 Cor 7:21 Douay "bondman" for *servus*, G note) · full list in GLOSSARY.
   (earlier volumes) Wave 18: *datarius* CONTEXTUAL giver / the one given to (251.6, 253.21) · *elemosinarius* CONTEXTUAL almsman / almoner (God's almoner, 259.15) · *ministratorie* ministerially (condemned art. 5); *administratorie* administratively · full list in GLOSSARY.
   (earlier volumes) Wave 19: *excommunicacio / malediccio / interdictum* excommunication / cursing / interdict · *penalis* CONTEXTUAL penal / hard · *peyoracio / deterioracio* kept apart · *exaccio* exaction · *collecta* levy · *clavis consciencie* key of conscience · *potestas instrumentalis* instrumental power · full list in GLOSSARY.
   (earlier volumes) Wave 20: *martirium* martyrdom · *persecucio* persecution · *edificacio* building up (GLOSSARY governs; *Off. reg.* W23) · *reservacio* reservation · *utrobique* CONTEXTUAL on both sides / in both cases / in every case (by the range) · full list in GLOSSARY.
   (earlier volumes) Wave 21: *contumacia* contumacy · *invidia* ill-will · *excommunicacio maior / minor* · *absolucio iuridica / sacramentalis* · *monicio* admonition · *mors civilis / politica / ecclesiastica / spiritualis* · *probatur / confirmatur* it is proved / it is confirmed · full list in GLOSSARY.
   (earlier volumes) Wave 22: *procuracio* (the archdeacon's visitation charge) procuration, not stewardship · *decime prediales / personales* praedial / personal tithes · *simpliciter viventes* those living plainly · *naulum* fare · *forum contenciosum* the contentious court · *oblacio* offering · full list in GLOSSARY.
   (earlier volumes) Wave 23: *yconomus* household manager · *correptor* reprover · *anathema* anathema · *communicaciones* (sacramental) communions · *fucus* disguise · *repetere* reclaim · full list in GLOSSARY.
   (earlier volumes) Wave 24: *deobligare* release from obligation · *attricio* attrition · *inficiari* deny · *ydolatra* idolater · *correlarium* corollary · *descriptive* by description · *licium* CONTEXTUAL thread (loom) / *lis* lawsuits — keep the keys apart · full list in GLOSSARY.
   (earlier volumes) Wave 25: *aggregatum* aggregate (also the aggregate person) · *ecclesiastici* (plural) under the *ecclesiasticus* key, C note only where the sense is 'anyone of the church' · 364.15 *nullum* translated as printed; *nomen* stays our conjecture in the note · full list in GLOSSARY.
   (earlier volumes) Wave 26: *speculum* mirror (Douay 'glass' kept inside 1 Cor 13:12, G note) · *narrare / narracio* relate / relation · *eutrapelia* · full list in GLOSSARY.
   (earlier volumes) Wave 27: *redarguere* CONTEXTUAL refute (arguments) / rebuke (persons) (tag keys: `redarguere` refute, `redarguere-of` rebuke) · *legista* legist · *demultare* mulct · *iniquus* wicked (kept even where Douay shifts it) · *condere leges* make laws · *frater* (44-b) brother, any Christian (friar in the note) · full list in GLOSSARY.
   (earlier volumes) Wave 28: *quidditas* quiddity · *esse primum / secundum* first / second being · *codices* copies · *pseudosentencia* false teaching · *putative* putatively · full list in GLOSSARY.
   (earlier volumes) Wave 29: *correpcio* CONTEXTUAL reproof (*lex correpcionis* the law of reproof) / *correpcio fraterna* fraternal correction · *extraneus* strange · *respublica* commonwealth · *collacio* comparison · *postilacio* postilling · *moralia / iudicialia / cerimonialia* moral / judicial / ceremonial [precepts] · *massa sancta* the holy mass (lump) · full list in GLOSSARY.
   (earlier volumes) Wave 30: see GLOSSARY (registrum and ch. 44 end).
   (earlier volumes) Wave 1 (01-a, *Off. reg.*): *vicarius dei* vicar of God · *racio* aspect (CONTEXTUAL) · *honorificare* honour, Latin kept where the argument turns on it · *sinkategoremata* syncategoremata · *reputativus* reputed · full list in GLOSSARY.
   (earlier volumes) Wave 2 (01-b–01-e): *tradicio* (of an office) appointment · *servus a condicione / a ministracione* servant by condition / by ministering · *prestare* lend where argued (Douay pay inside Rom. 13:6) · *prefectura* command · *fabrica Dei* handiwork · *potestas informis* unformed power · *honor vicarius* vicarial honour · full list in GLOSSARY.
   (earlier volumes) Wave 3 (01-f): *discolisare* turn froward · *bone fidei possessor* possessor in good faith · *presul* bishop · *sacralia* sacred things · *arguere* (of persons) argue against · full list in GLOSSARY.
   (earlier volumes) Wave 4 (02-a–02-b): *honorancia* honour-giving (≠ *honorificencia* honouring) · *inhonorare / dehonorare* dishonour · *conneccio* (of offices) conjunction · *latitudo* latitude · *antistes* bishop · *dotacio cesarea* caesarean endowment · *lex gratitudinis* law of kindness received (by the *gratitudo* row) · full list in GLOSSARY.
   (earlier volumes) Wave 5 (02-c–03-a): *previndicare* forestall · *vir duplex* a double man · *parvipensio* slighting · *prefectus* (of an assembly) the one in charge · *edificatorius* that builds up · *cultores legis* cultivators · *timor filialis* filial fear · full list in GLOSSARY.
   (earlier volumes) Wave 6 (03-b–03-c): *baiulus* agent · *ierarchia* hierarchy · *prodicio / proditorie* treason / traitorously · *proditor* traitor (CONTEXTUAL; Judas = the traitor) · *satrapa* satrap (CONTEXTUAL: neutral of the king's great men) · *fructuarius* usufructuary · full list in GLOSSARY.
   (earlier volumes) Wave 7 (04-a): *prefeccio* headship where it is the office held (CONTEXTUAL; appointment = the act) · *sciencie lucrative* the lucrative sciences · *romepete* Rome-runners · *simultas* oneness · *versibilia* movable · full list in GLOSSARY.
   (earlier volumes) Wave 8 (04-b): *consensus quintuplex* the five kinds of consent · *consiliacio* counselling · *ob audiencia* obedience as a hearing (Latin kept) · *exonerare / sarcina* unburden / load · *comunio sanctorum* the communion of saints · *fautores* abettors · *tiro* recruit · *claustraliter* in the cloister · *inydoneus* unfit · full list in GLOSSARY.
   (earlier volumes) Wave 9 (05-a–05-c): *maioritas / minoritas obediencie* the greater / lesser degree of obedience · *manus mortua* mortmain · *abieccio persone* abjection · *homo legalis* the lawful man (liege) · *prolificus* begetter · *sellarius* saddler · full list in GLOSSARY.
   (earlier volumes) Wave 10 (05-d–05-g): *inclaustraliter* outside the cloister · *religiosiarche* religion-founders · *epieikeia* (Greek kept) · *inperficere* make imperfect · *lex privata / comunis* private / common law · *libertas contradiccionis* liberty of contradiction · *preewangelicus* before the gospel · full list in GLOSSARY.
   (earlier volumes) Wave 11 (06-a–06-d): *procuracio* (pape) procurement · *de possibili* in possibility · *gradus* (of office) rank · *taciturnitas* silence · *heresiarcha* heresiarch · *inpropriare* appropriate · *apostasia monastica* monastic apostasy · Rom. 12:19 inside the canon at 06-a: 'not defending yourselves' (the canon argues from *defendentes*; Douay in the S note) · full list in GLOSSARY.
   (earlier volumes) Wave 12 (06-e–06-f): canon incipits italicised as titles throughout · see GLOSSARY for the wave's terms.
   (earlier volumes) Wave 13 (06-g): *presulatus* presidency · *iusticiarius* justiciar · *camerarius* chamberlain · *dormicio* sleeping (≠ *sompnus*) · *exsors* without a lot · *pars (domini)* portion (Douay) · *vicaria servitus* vicarial servitude · full list in GLOSSARY.
   (earlier volumes) Wave 14 (07-a–07-c): *exacciones* exactions · *census* tax · *corrodium* corrody · *manerium* manor · *ordinarii* ordinaries · *tabellio* notary · *lixa* camp-follower · *residencia procuratoria* residence by proxy · full list in GLOSSARY.
   (earlier volumes) Wave 15 (07-d): *fulmen* thunderbolt · *officiositas* dutifulness · *habilitas* fitness · *infamia* ill fame · canon incipits italicised (*Illud plane*, *A nobis*, *Cum medicinalis* …) · full list in GLOSSARY.
   (earlier volumes) Wave 16 (07-e–07-g): *facultas* faculty · *patronatus* patronage · *presentacio* presentation · *vacacio* vacancy · *sacra pagina* sacred scripture (the faculty) · *doctorari* take the doctorate · *christus Domini* the Lord's anointed · full list in GLOSSARY.
   (earlier volumes) Wave 17 (07-h–08-b): *lex armorum* law of arms · *rex armorum* king of arms · *proheresis* choice · *subregulus* under-kinglet · *diffidare* defy · *cliens* client · full list in GLOSSARY.
   (earlier volumes) Wave 18 (08-c–08-e): *donarium* (*donanti obligatum*) the recipient (CONTEXTUAL; else gift) · Mal. 2:3 *brachium* arm and Num. 18:7 *administrabuntur* administered where Wyclif argues from the word (Douay in S notes) · full list in GLOSSARY.
   (earlier volumes) Wave 19 (09-a–09-c): *leges cesaree* imperial laws (in *Super specula*; ≠ the pejorative *lex cesarea*) · *penaliter* (of a killing) penal · *carceri mancipare* consign to prison · *iuramentum sensibile confusum / distinctum* · full list in GLOSSARY.
   (earlier volumes) Wave 20 (10-a–10-e): see GLOSSARY for the wave's terms · *plebs Dei* God's commons (its row; Douay's people inside Prov. 14:28).
   (earlier volumes) Wave 21 (11): see GLOSSARY for the wave's terms.
   (earlier volumes) Wave 22 (12-a–12-c): *gwerra / gwerrare* war / wage war · *emplastrum* plaster · *scola Cristi* the school of Christ · *facula* little torch · *incomunicabilis* (of the excommunicate) not to be communicated with · *carnifex* butcher (its GLOSSARY row) · full list in GLOSSARY.
   (earlier volumes) Wave 23 (12-d–12-e): *bellum / bellare* war / wage war (≠ *gwerrare* make war) · *prelium* battle · *stipendiarius* hired soldier · *phalsigrafus / veridicus* false writer / truth-teller · full list in GLOSSARY.
   Wave 2 (01-b–01-d): *professio* profession · *dispendium* loss (Latin kept for the *dispensacio* pun) · *episcopium* bishopric · *vitulamina* slips (Wis. 4:3) · *libertas merendi* liberty of meriting · *vasallus* vassal · F's omission of *cui* at 9.22 adopted (T note) · full list in GLOSSARY.
   Wave 3 (02-a–02-c): *fratrifactor* friar-maker · *religio communis* the common religion · *in seculo* (vs the cloister) in the world · *species* (of an order) outward form · *mendacium iocosum / officiosum* jocose / officious lie · E ends at 30.13 · full list in GLOSSARY.
   Wave 4 (02-d–02-f): *incepcio* (university) inception (CONTEXTUAL with beginning) · *littere fraternitatis* letters of fraternity · *confederacio* confederacy · *fratrifactus* the man made a friar · *oratrix* bedeswoman · 2 Tim. 3:6 *penetrant* penetrate (not Douay creep) where the simile turns on it, G note · full list in GLOSSARY.
   Wave 5 (03-a–04-b): *perfidia* perfidy · *figura distancialis / presencialis* distant / present figure · *typus / antitypus* type / antitype · *subiectum predicacionis / mutacionis / veneracionis* subject of predication / change / veneration · *accidentari* be subject to accidents · *glossa extraordinaria* the extraordinary gloss · *confessus* (noun) penitent · *pater spiritualis* spiritual father · full list in GLOSSARY.
   Wave 6 (05-a–06-a): *consideracio (fidelium)* consideration · *ciliada* chiliad (the first thousand years) · *docma* dogma · *modus sacramentalis essendi* the sacramental mode of being · *vita animalis / spiritualis* the animal / spiritual life · *hesterni doctores* the doctors of yesterday · *ydemptitas* identity · full list in GLOSSARY.
   Wave 7 (06-b–07-b): *socii* fellows · *forma verborum* the form of words · *genus generalissimum* the most general genus · *dimensiones interminate* indeterminate dimensions · *tallagia* tallages · *oracio dominica* the Lord's Prayer · full list in GLOSSARY.
   Wave 8 (07-c–08-c): *azimitas* unleavenness · *repati* be acted on in return · *modus essendi* mode of being · *cum istis paribus* other things being equal (Aristotle's ceteris paribus; ≠ 'with his peers') · *liripipium* liripipe · emendations *relaciones* 101.18, *corpora* 102.3 (ours, T notes) · full list in GLOSSARY.
   Wave 9 (09-a–09-c): *signancia* signifying · *accidentacio* accidentation · *problema neutrum* a neutral problem · *triplex veritas* threefold truth · *lex imperialis* imperial law · *occupacio* (a pursuit) untagged · full list in GLOSSARY.
   Wave 10 (09-d–10-c): *figurancia* figuring · *ubicacio* whereness · *agregacio (accidencium)* aggregation · *signative* significatively · *species* (taken on fast days) spices (cf. ST II-II q. 147 a. 6 ad 3) · *nimis* exceedingly · full list in GLOSSARY.
   Wave 11 (10-d–11-c): *panitas / vinitas* breadness / wineness · *vacuum* void · *compendiose* economically · *doctor communis* the Common Doctor (Thomas), *doctor subtilis* (Scotus) · emendations *accidentalis* 140.3, *raritate* 141.16, supply 136.4 (ours) · full list in GLOSSARY.
   Wave 12 (11-d–12-a): *fundamentum / fundamentaliter* foundation / as foundation, against *subiectum / subiective* subject / as subject (the reply in 12-a turns on it) · emendation *relacionis* 151.31 (the print strikes *religionis* through; ours) · full list in GLOSSARY.
   Wave 13 (12-b–13-a): *intendi / remitti* be intensified / be remitted · *partes intensive* intensive parts · *coextendi* be coextended · *pyramis visualis* the visual pyramid · *oppositum in adiecto* opposite in the adjunct · Ps. 73:4–5 *signa* signs (not Douay ensigns) where the argument turns on the doubling, G note · supply 161.30 [is false] (ours) · full list in GLOSSARY.
   Wave 14 (13-b–14-a): *ewum* aevum (untagged) · *assistere sacramentaliter* be sacramentally present · *iudaisare* judaize · *Christianismus* Christianity · *difficultare* make difficult · full list in GLOSSARY.
   Wave 15 (14-b–15-a): *actus exercitus / signatus* the act exercised / the act signified · *desperatus* (logic) disparate · *ydemptificari* be identified · *enquesta* inquest · *conficere* confect (beside *consecrare*) · full list in GLOSSARY.
   Wave 16 (15-b–16-a): *undena* a band of eleven · *interpres* interpreter · *construccio intransitiva* intransitive construction · *translacio* translation · *terminus a quo / ad quem* · *yle* hyle (matter) · full list in GLOSSARY.
   Wave 17 (16-b–16-d): see props-17 · *septipedalis* (of a man) seven feet tall · full list in GLOSSARY.
   Wave 18 (16-e–16-g): *accepcio* taking · *binio* doublet · *intercisus* broken off · *spissim* thickly · supply 233.2 [what is] (ours, after Ambrose) · full list in GLOSSARY.
   Wave 19 (17-a–17-c): *sub signo patente* under an open seal (letters patent; ≠ *signum* sign) · emendations *vivum … vivo* 235.3, *Christi* 235.7 (ours) · full list in GLOSSARY.
   Wave 20 (17-d–17-e): *centonisare* make a cento · *cathegorice / sincathegorice* categorematically / syncategorematically · *reduplicare* reduplicate · *magnitudo virtutis* greatness of power · emendations after Rupert/Prudentius 248.26, 249.11, 249.33–34 (ours) · full list in GLOSSARY.
   Wave 1 (01-a–01-c, *Civ. dom.* III): *ordo* (religious) order · *codices* (signs of religion) books · *insinuativus / declamativus / innuitivus* (peticio) by suggestion / by outcry / by intimation · *mendicancia* mendicancy · *subprior* subprior · *periodicus* (votum) for life · *desidia* slackness · *firmarius* farmer · *collecta* collection (GLOSSARY governs) · full list in GLOSSARY.
   Wave 2 (02-a–02-c): *seculum* (against the cloister) the world · *specifice / in specie / differencia specifica* (logical) specifically / in species / specific difference · *stat* + inf. it is possible · *mediocritas* the mean · *institutor* founder · *recidivacio* relapse · *timor servilis* servile fear · full list in GLOSSARY.
   Wave 3 (02-d–03-b): *connexio virtutum* the connection of the virtues · *fundator* (of a house) founder · *oculus simplex* a single eye · *racio meriti* the ground of merit · *precepcio / consulcio* precept / counsel · *vecorditer* faint-heartedly · *discrecio* (of goods) dividing · *quasi possessio* quasi-possession · full list in GLOSSARY.
   Wave 4 (03-c–03-e): *agencia* doing · *obaudire*, *theosebia* (Latin kept) · *supra / secundum / preter racionem* above / according to / beside reason (Hugh) · *trahere in consequenciam* draw into a precedent · *cenobite / heremite / anachorite* · *irregularis* irregular · emendation *perceperunt* 49.3 (ours, MS *percepero*) · full list in GLOSSARY.
   Wave 5 (04-a–04-c): *status innocencie* the state of innocence · *metrum* standard · *diversorium* inn · *mundo pauper* poor to the world · *theoreuma* theorem · *seculum* against religion the world, beside *mundus* the age · emendation *autem* 57.12 (ours) · full list in GLOSSARY.
   Wave 6 (05-a–05-c): *ducatus* generalship · *debellare* war down · *equiparancia* equalling · *dominacio pretensa* claimed exercise of lordship (*pretensus* claimed) · *conregnacio* co-reigning · *pena voluntaria* voluntary penalty · *elongari* be removed · supply [not] 61.2 (ours) · book names modern (see Scripture) · full list in GLOSSARY.
   Wave 7 (05-d–06-b): *volicio* volition (≠ *voluntas*) · *connotare* connote · *medium* (of virtue) the mean · *pedagium* toll · *octonarius* set of eight · *leccio* lesson · *summus pontifex* (Christ) high priest · *disciplinatus* discipleship · *gradus religionis* degrees of religion · *birrus* cloak · emendation *esce* 82.6 (ours, after Augustine's Rule) · full list in GLOSSARY.
   Wave 8 (06-c–07-c): *abrenunciare* renounce · *contrectare* handle · *status viandi* the state of wayfaring · *carencia* lack · *temptare Deum* tempt God · *vendicare* claim · *persecucio* of a counsel = pursuing (split by referent from persecution) · *parsimonia* thrift · *parcitas* scantiness · *reclinatorium* resting-place · *incapacitas* incapacity · supplies 86.16, 92.14, 93.29 (ours) · full list in GLOSSARY.
   Wave 9 (07-d–08-b): *reliccio* leaving · *dimissio* giving-up · *inops* destitute / *egenus* needy · *materialiter / formaliter* materially / formally · *ius utendi* right of using (≠ *dominium civile*) · *dominium originale* original lordship · *pauperies* = *paupertas* poverty · *strictitudo usus* strictness of use · *pugil* champion · emendation *pre inedia* 103.17, supply [and not] 113.11 (ours) · full list in GLOSSARY.
   Wave 10 (08-c–08-e): *inopia* destitution · *tropologicus* tropological · *fontaliter / rivaliter* as from the fountain / as by streams · *tardativus / distractivus* that holds back / that draws away · *commissarius* commissary · *conditor* (iuris) maker · *paupertas vie* the poverty of the way · *adventicius* adventitious · *exemplar* exemplar · emendation *proporcionaliter* 120.6 + supplies 115.26, 118.15, 118.17, 120.1, 120.27 (ours) · full list in GLOSSARY.
   Wave 11 (09-a–09-c): *philargus* a lover of money · *possessio civilis / viantis / celestis* civil possession / the wayfarer's / the heavenly · *usus sensibilis* sensible use · *fallacia consequentis* the fallacy of the consequent · *dominium gracie* the lordship of grace · *capitaliter* in chief · *involucrum* wrapping · *infule* fillets · *prothoplasti* the first-formed · emendation *aperiens* 137.36 (ours) · full list in GLOSSARY.
   Wave 12 (09-d–10-a): *sollicitudo* solicitude (kept inside the verses Wyclif argues from, against Douay care; G note) · *cura* care · *anima* soul in Luke 14:26, John 12:25 (Douay life, G note) · *sculptura* cut · *partes subiective / integrales* subjective / integral parts · *praxis* practice · *felicitas* happiness · *virtutes consuetudinales* the customary virtues · *incomposibilis* incompossible · emendations *voluit* 140.32, *decere* 142.15, *Indie* 143.35 (ours) · full list in GLOSSARY.
   Wave 13 (10-b–10-d): *cilliba* table · *procuratorie* as stewards · *autonomatice* by antonomasia · *seculariter* in a secular way · *mititas* mildness · *fomes peccati* the tinder of sin · *pronitas* proneness · *inmeritum* demerit · *nuditas* (evidencie) bareness · readings 162.8 Cod. *si quis*, 162.16 *homo* (editor's), emendation *ex possessione* 160.22 + supply 162.38 (ours) · full list in GLOSSARY.
   Wave 14 (10-e–11-a): *instinctus* instinct · *argucia* subtlety · *forma subiectalis* the subject's form · *perfectiorare* perfect · *reclamacio* protest · *defecare* refine · *satagere* busy oneself · *domina paupertatis* the lady of poverty · *caput virtutum* the head of the virtues · *pigricia* idleness (≠ *accidia*) · *pure clericus* purely a cleric · *officium laycale* lay office · *coronati* the crowned · *semiviri* half-men (editor's correction) · supplies 165.5, 165.16; *non* 165.18 (ours) · full list in GLOSSARY.
   Wave 15 (11-b–11-d): *dominium communicativum* sharing lordship · *condominari* be co-lord · *conductorius* hirer · *proprietas* in the Porphyrian passage kept ownership (C note on the pun) · *villa* estate · *mutuare* lend on loan · *locare / conducere* let / hire · *occupator* occupier · *clarius* left in Latin (unidentified) · *radicalis auctoritas* radical authority · *lex positiva* positive law · *prepositura* (Christ's) preferment · emendations *inedia* 182.29, *seiungit* 183.38 (ours) · full list in GLOSSARY.
   Wave 16 (11-e–12-b): *principatus ecclesiasticus* ecclesiastical princedom (own row, ≠ *principatus* principalities) · *habicio exproprietaria* 196.20 holding by ownership (CONTEXTUAL, C note) · *preponderare* give the greater weight to · *cassacio* quashing · *servificare* make serve · *demonstracio potissima* the most perfect demonstration · *affeccio proprietatis* affection for ownership · *erarium* treasury · *abdicacio civilitatis* abdication of civil standing · *degradari* be degraded · emendations 190.10, 191 *convicia*, 192.17, 192.27, supply 198 (ours; the *Opus imperfectum* fills the lacunae) · full list in GLOSSARY.
   Wave 17 (12-c–12-e): *ingratus* (of God) ungracious · *palea* chaff (pun) · *necessitas ultima* last necessity · *expropriata* expropriated · *venena* poisons · *locus a minori* the topic from the lesser · *suspensio a seculo* suspension from the world (under *suspencio*) · *recompensa* recompense · *septenarium* the set of seven · *pena talionis* pain of retaliation · *amphisonia* kept in Latin · emendations *hec* 203.15, *deobligat* 204.29, readings *existo* 209.9, *lendes* 213.37 (ours) · full list in GLOSSARY.
   Wave 18 (13-a–13-c): *accepcio* (of a bestowal) acceptance · *semiclerici* half-clerics · *comitatus* company (≠ county) · *dominacio naturalis* natural exercise of lordship · *militaris feodus* a knight's fee · *clericarii* kept in Latin · emendation *imminuens* 221.11 (after FitzRalph), reading *infidelibus* 215.27 (ours) · full list in GLOSSARY.
   Wave 19 (13-d–14-a): *domigerium* mastery · *dominium proprietarium* proprietary lordship · *talliare* entail · *calculantes* the calculators · *intensio* intension · *caristia* dearth · *status primevus* the first state · *cronicantes* the chroniclers · *donatum / donator* the thing bestowed / bestower · *rite* duly · *res sacre / religiose / sancte* sacred / religious / holy things · *sensus misticus* the mystical sense · emendations *discrete* 231.19, *vestit* 233.37, *dominari* 237.1, *canere* 239.13, supply 237.21 (ours) · full list in GLOSSARY.
   Wave 20 (14-b–14-d): *plebs* (canon law) parish churches (split from commons) · *fama* (a rumour) report (CONTEXTUAL) · *facultates* (ecclesie) resources · *honestas* (clericorum) decency · *dominari pretense* exercise lordship by claim · *clericaliter* clerically · 242.3 *II° capitulo* = Book I ch. 11 (card rule) · emendation *minime* 246.19 (after Gratian, ours) · full list in GLOSSARY.
   Wave 21 (14-e–14-g): *predo* and *raptor* both robber by their rows; where they stand together the Latin is shown after each (258.2–3) · 252.22 *capitulo II* = ch. 11; 260.5 stays ch. 2 (tested) · emendation *eius* 255.6 (ours) · 258.22 print *incendi* kept (Cod. *intendi* in the note) · full list in GLOSSARY.
   Wave 22 (15-a–15-d): *offendiculum* stumbling block · *inhercia* unskilfulness · *persecucio / persequi* (of a lawsuit) pursuit / pursue · *empcio* buying · *translacio* (of lordship) transfer · 1 Tim. 6:17 *prestat* = lendeth where Wyclif argues from lending (G note; extends the *Civ. dom.* I ch. 20 ruling) · emendations *enim dacio* 265.13, *[in]conveniens* 276.12 (ours) · full list in GLOSSARY.
   Wave 23 (15-e–15-h): *mercator / mercacio* trader / trading (≠ *institor* merchant, *negociator* dealer, *commercium* trade) · *merces* hire (≠ *premium* reward) · *iusticia commutativa / distributiva* commutative / distributive justice · *turpe lucrum* filthy lucre · 286.14 Cod. *Et credo* (§ 5.2), emendation *hominem* 284.22, supplies 281.14, 283.14 (ours) · full list in GLOSSARY.
   Wave 24 (15-i–16-b): *sacculus* sack · *tiriaca* theriac · *castrimargia* gluttony of the belly · *locatorius / locator* lessee / lessor · *convincere* (at law) compel at law · *deponere* deposit · *forum consciencie* the court of conscience · emendation *conduccionem* 297.14, supplies 303.9, 304.16 (ours) · full list in GLOSSARY.
   Wave 25 (16-c–16-e): *merces* (goods) wares, beside *merces* (pay) hire · emendations ours: *usuarius* 310.12, *docere* 311.23, *vindictam* 311.26, *permittentes* 313.20, Augustine's *perdidit … sine lucro* 317.3 · *Omelia nona* (309.3, 317.1) = Aug. *Tract. in Ioh.* 10.9 · full list in GLOSSARY.
   Wave 26 (16-f–17-a): *deponere / deposicio* CONTEXTUAL — depose / deposition (of persons, testimony) · deposit (of goods) · *pignus* pledge · *vadium* gage · *arra* earnest (kept apart) · emendation 325.27 *honores* (Augustine; ours) · Scripture numerals with a lost X (Matt. 6:22, Luke 19:23) noted · full list in GLOSSARY.
   Wave 27 (17-b–17-d): emendations ours: *declinacione* 331.27, *quamvis* 337.10 and *transigimus* 337.36 (after FitzRalph), *utitur* 339.5; supply 331.6 · 1 Tim. 6:17 *prestat* = giveth where the argument rests on *ad fruendum* (the lending sense only where Wyclif argues from lending) · full list in GLOSSARY.
   Wave 28 (17-e–18-a): *prefeccio* (God's setting man over things) setting-over, untagged · *victularius* victualler · *celeste commercium* heavenly commerce · *usus iuris / facti* use of right / of fact · *gladius bis acutus* two-edged sword · supply 350.1 (ours) · full list in GLOSSARY.
   Wave 29 (18-b–18-d): *usurarius* = user (of a law, or the civil user of goods beside the civil lord), never usurer: this book's form of *usuarius* · supply [not] 362.37 (ours; the proof at 362.41 requires it) · full list in GLOSSARY.
   Wave 30 (18-e–18-f): *predia* estates · *proprietas evangelica* evangelical property · *potestas civiliter / evangelice coactiva* power coercive civilly / evangelically · *tradicio sathane* delivering to Satan · 369.6 follows Cod. *sequitur* against the editor's supplied *non* (§ 5.2, T) · full list in GLOSSARY.
   Wave 31 (19-a–19-c, tome 2): *magi* the Magi · *regaliter* royally · *dispensacio (temporalium)* dispensing (≠ papal dispensation) · *luxuria* lechery · *avaricia* avarice (Douay covetousness inside scripture) · *cupiditas* (vice) cupidity, tag `cupido` (row of 2026-11-09; the good-desire row is Bede's only) · *exproprietas* civil propertylessness · *convincere* (logical) prove · full list in GLOSSARY.
   Wave 32 (19-d–19-f): *gladius spiritualis / materialis* the spiritual / material sword · *particulatim / collectim* one by one / collectively · *nuda potestas* bare power · *potestas formata* power formed (by virtue) · *primi fructus* first fruits · *columpne ecclesie* pillars of the church · emendation ours 397.19 *simpliciter* (accepted) · full list in GLOSSARY.
   Wave 33 (19-g–20-b): *inpossessionatus* possessioned (in- intensive: the second fox is the endowed clergy, 405.20, confirmed by *ipsi possessionati* below) · *in proprio* as one's own · *ius nature / ius gracie* right of nature / of grace · *titulus gracie* title of grace · *sensus litteralis / spiritualis* literal / spiritual sense · *firma* farm · *tenentes* tenants · full list in GLOSSARY.
   Wave 34 (20-c–20-e): emendations ours accepted: 415.31 *nisi*, 419.12 *deserentes* (+ 419.9 *manenti*), 419.35 *dante Deo*, 422.20 *ordinate* (*inordinate* contradicts *via recta*), 424.33 *prioritate* · 1 John 4:3 Douay dissolve kept against the *solvere* row (G note) · full list in GLOSSARY.
   Wave 35 (21-a–21-c): *ius nature / ius naturale* in the Decretum's division of law = the law of nature / natural law (the law sense); the W33 *ius nature / ius gracie* = right of nature / of grace stays for the title sense (20-a) · *ius gencium* the law of nations · *civilitas* civil order where it names the polity (C note) · supplies ours 428.32 [not], 428.4 [folly] (editor) · 433.33 MS *ut plures* followed · bt 427.4 *alicui* joined · full list in GLOSSARY.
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
  pass memory off as verified. Id `B<chunk>-<n>` (`B01a-1`; ⚠ `B` for Book III, since `A` is *De apostasia*, `D` the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*, `L` *De civ. dom.* I, `O` *De off. reg.*), cited
  in the note: "(LEDGER B01a-1)". Give canon law in modern form (C. 23 q. 7 c. 1) and say the form is ours.
  Expect above all: Scripture (Jas. 1:26–27 expounded clause by clause; Col. 1:18; Rom. 8:15; John 1:15; Luke 22:27);
  Gratian and the Decretals on religious and vows; Augustine, Jerome, Gregory, Bernard; the Rules (Benedict) and the
  friars' privileges; Grosseteste ("Lincolniensis"); Aristotle; and Wyclif's own works (*De civ. dom.* I, which
  Loserth's foot cites at 1.5 and 1.17; *De mand. div.*; *De ecclesia*; `sources/ia-ocr/`). Each is `to-verify` until
  read. ⭐ The LEDGER already holds rows citing *De civ. dom.* III (grep `civ. dom.* III` in LEDGER.md; the E rows from
  the *De ecclesia* close-out, A01a-5 from *De apostasia*): reuse them.

## Model of register

`pilots/wyc-ecclesia-01a.md` (De ecclesia pp. 1–5) is a reviewed model of register and note style: read
it for that only (it predates some GLOSSARY rulings; **GLOSSARY governs**). The reviewed model for THIS book is tome
1's first chunk, `chunks/civ-dom-3a/wyc-civ-dom-3a-01-a.md`. **The first chunk of tome 2, `19-a`**, carries a short
`## Headnote` for tome 2 (≤ 200 words): that this is the second tome of Book III (chapters XIX–XXVII and the manuscript's
table of chapters), the first tome being on this site (link `/civ-dom-3a/`, where the book's full headnote stands: do not
repeat it); what these chapters do and how they close the book (the move, from the Latin, not the card's summary);
Loserth 1904, the single Vienna MS, his emended text, the side-notes not reproduced. Each unverified claim marked
`[verify]`. ⛔ Not the card's summary: "the move" is how the
treatise *builds* its case.

## Transcription notes

The variant list is either complete against the page-foot apparatus or headed "selected"; none that affects the
English may be left out. A run the front matter says "stood by rule" is identified here (page.line and the printed words), never "not identified": the coordinator lists them in your brief's header or you find it by the Latin. Plate readings and fixes to the Latin (stray stops that were ink flecks) are recorded
there.

## Side-notes

None: the editor's English margin is not reproduced (see The volume).

## Finish

1. `status: translated` in the front matter (nothing else changes there).
2. `.venv/bin/python scripts/w3/lint.py chunks/civ-dom-3b/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 1433 rows these chunks use; the full file is GLOSSARY.md)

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
| articulus fidei | article of faith | Ruled 2026-09-28 (4 sites). |
| sacerdotes vulgares | common priests | The adjective; kept apart from *vulgares*, "the common people". Ruled 2026-09-28 (2 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). Ruled 2026-10-02 (46.21). |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). Ruled 2026-10-02 (*Eccl.* 55.16). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | Ruled 2026-10-02 (85.8). |
| iuvencula | young girl | The church militant as Christ's young bride; kept apart from the Song's *adolescentula* "young maiden" (DR). Ruled 2026-10-02 (*Eccl.* pp. 23, 37, 94.27). |
| adolescentula | young maiden | Song 1:2, 6:7 (DR "young maidens"). Ruled 2026-10-02. |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. Ruled 2026-10-02 (89.27, 90.7). |
| regalia | regality | The king's royal right. Ruled 2026-10-02 (*Eccl.* 148.3, 151.12, 152.12). *Civ. dom.* I chs. 27–28: kingship as a polity (against the judges); same word (2026-11-24, wave 14). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| exempcio | exemption | Ruled 2026-10-02 (*Eccl.* 9). |
| expropriacio | renunciation of property | Never "expropriation" (seizure). Ruled 2026-10-02 (*Eccl.* 9). |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. Ruled 2026-10-02 (*Eccl.* 13). |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.3, 3.30). |
| panis / vinum | bread / wine | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.8). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| novella ecclesia / antiqua ecclesia | the newer church / the ancient church | The pair of 3.3; cf. *novelli*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.3). |
| cultores accidencium / signorum | worshippers of accidents / of signs | Wyclif's name for the defenders of the accident without a subject. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 6.15, prol-c 10.2). |
| claritas (of the glorified body) | clarity | The dowry of the glorified body (with agility, subtlety, impassibility); not "brightness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c). |
| sumpcio | reception | Of the sacrament; *sumere* "receive". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.2). |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 14.29, 15.17). |
| fractio; fractura (of the host) | breaking | *Lauda Sion* *signi tantum fit fractura*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13; 21.31). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 29.23). |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.23–25). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| curia Avinonica | the Avignon curia | Beside *curia romana*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 107). |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 116.28). |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.1). |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.27). |
| provecciores doctores | more advanced doctors | Beside *moderni doctores*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 130.3). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 177.3–9). |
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
| familia | household | A great man's retinue. Ruled 2026-09-28. |
| magnates | magnates | Ruled 2026-09-28. |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| titulus | title | As in title to property. |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. Ruled 2026-09-28 (coordinator, delegated) (2 sites). |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| decime; pars decima | tithes; the tenth part | |
| dotacio | endowment | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| sacramentalia | sacramentals | Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| beneficium ecclesiasticum | ecclesiastical benefice | Ruled 2026-09-28 (coordinator, delegated). |
| patronus | patron | Of a benefice. Ruled 2026-09-28 (coordinator, delegated) (13 sites). |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. Ruled 2026-09-28 (coordinator, delegated) (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| castra caynitica | Caim's castles | The friars' houses; the Wycliffite English name (CAIM = the four mendicant orders' initials). Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). Ruled 2026-09-28 (coordinator, delegated). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| commercium; commercari | trade; to trade | Ruled 2026-09-28 (21 sites). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 4.2). |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| curia romana | the Roman curia | Ruled 2026-09-28 (*Dial.* 7.8; 5 sites). |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. Ruled 2026-09-28 (*Dial.* 7.5, 7.8). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). Ruled 2026-10-02 (*Eccl.* 128.3). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). Ruled 2026-10-02 (*Eccl.* 162–165; as earlier chunks). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| privilegiandus | the one to be privileged | Ruled 2026-10-02 (*Eccl.* 12). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| leges ecclesie | the laws of the church | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.20, 1.23). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| politici | politic men | The spelling variant of *pollitici*; same row, same key. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| donarium | gift | As *donum*; no separate word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| adiacencia (civilis) | attachment; *adiacens sibi civiliter* attached to him civilly | Goods lying beside a man by civil title, outside him. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| felicitas vie | the happiness of the way | Paired with *via / patria*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| clarivisio | clear vision | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| nomina transcendencia | transcendent names | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| caritas obiectiva / subiectiva | objective / subjective charity | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| esse essenciale | essential being | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| sompnus / sompnium | sleep / dream | Kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| alienare / alienacio | alienate / alienation | the third verb of the series abdicare / alienare / extraneare. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ex equo | on equal terms | Wyclif defines the qualifier at 127.31 ff.; one rendering needed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum creatum | created divine law | against the law eternal in God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| lex caritatis | the law of charity | recurring; no row yet. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| architectorius (potestas) | architectonic (power) | Poole suspects autocraticam. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| signanter | pointedly | as earlier chunks; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dux (exercitus) | general | the pope as general of the church militant. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). Ruled 2026-09-28 (3 sites). |
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). Ruled 2026-09-28 (11 sites). |
| argumentum topicum | topical argument | Merely probable, not demonstrative. Ruled 2026-09-28 (4 sites). |
| medium inductivum | a middle term that leads on | Ruled 2026-09-28 (*Dial.* 25.5). |
| ars obligacionis | the art of obligation | The disputation genre *de obligationibus*. Ruled 2026-09-28 (2 sites). |
| assumptum | the assumption | The premiss taken for the argument. Ruled 2026-09-28 (3 sites). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). Ruled 2026-09-28 (coordinator, delegated). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | Ruled 2026-09-28 (coordinator, delegated) (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. Ruled 2026-09-29 (coordinator, delegated, close-out). |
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
| contingens ad utrumlibet | contingent either way | T. p. 364. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| propositio copulativa / disiunctiva | conjunction / disjunction | Not "copulative proposition" (T. p. 365). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| instancia; objectum | objection | ⛔ Not "instance" (T. p. 373). Also "urgency" (*ad instanciam*, at someone's urging, *Eccl.* 154.16), with a **C** note (2026-10-02). |
| tollere (instanciam, argumentum) | to dispose of, demolish | T. p. 373. |
| redarguere | to refute | T. p. 365. |
| proponere | to propose | Against *postponere* (put after), "put forward" may keep the pair visible, with a note (*Dial.* 74.25–26). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| glosare | to gloss | Interpret so as to remove the difficulty (T. p. 366). |
| argucie; argucia | stratagems, quibbles; a quibble | T. p. 367. |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). Ruled 2026-09-28 (*Dial.* 4.15). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| citra fidem | short of faith | The contrast with *ex fide*: held on evidence, not as faith teaches. Ruled 2026-09-28 (4 sites). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. Ruled 2026-09-28 (41 sites). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| exproprietarii / exproprietarie | the propertyless / without property | The friars who profess to own nothing. Ruled 2026-09-28 (6 sites); the adverb 2026-10-02 (*Eccl.* 169.6); the adjective (*status exproprietarius*) "propertyless", 2026-10-08 (*Pot. pape* 146.25). |
| reditus | revenue(s) | Ruled 2026-09-28 (23 sites). Exception: *Dial.* 18 (ch. 9 n5), *reditus* = the clergy's "return" (to wealth), on *revertatur* 15.9 / *redire* 15.21; the note gives "revenue" as the alternative. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| formido (*sine / cum formidine*) | misgiving | The scholastic "fear of the opposite" that qualifies assent; "fear" only where it is plainly the emotion. Ruled 2026-10-01 (19 sites in *De ecclesia*; first 5.24). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. Ruled 2026-10-01 (*Eccl.* 21.27). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| citra Christum | short of Christ | As *citra fidem*. Ruled 2026-10-02 (45.8). |
| glosa | gloss | The noun beside *glosare*. Ruled 2026-10-02 (52.10). |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. Ruled 2026-10-02 (60.18). |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). Ruled 2026-10-02 (73.11). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). Ruled 2026-10-02 (*Eccl.* 104.23 ff., 107.23). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| distribucio accomoda | accommodated distribution | The logicians' term. Ruled 2026-10-02 (268.19). |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.3–4). |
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
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 13.3). |
| abstractive | abstractively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 10.6). |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 14.11). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 16–17). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| paralogismus | paralogism | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| protervus | obstinate | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21). |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 24). |
| nedum | not only | "Let alone" where the sense is a fortiori. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21, 24). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| regnacio | reigning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30). |
| immediate | without intermediary | The scholastic sense, ⛔ not "at once". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30.30). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 31). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| unio | union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 39). |
| universitas creaturarum | the totality of creatures | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| diccio (logical) | word | A single term in a proposition. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.3). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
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
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| peiorare / peioracio | make worse / worsening | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65–68). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| comprehensor | comprehensor | The blessed, against *viator*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.23). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| mobilis / mobilitas | movable / movability | Of Christ's humanity (ch. 7). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.11). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| predicacio synecdochica | synecdochic predication | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.27). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| faccio | making | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.6). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 107, 116). |
| immobilis / immobilitas | immovable / immovability | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| significatum | significate | Kept apart from *signatum* "thing signified". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 111). |
| sermo vocalis | the spoken word | Against *Sermo* "Speech", the divine title. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 113). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| exclusiva | the exclusive [proposition] | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 116–117). |
| redarguere / redargucio | refute / refutation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| reputacio | estimation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habicio | holding | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 119.7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| incepcio | beginning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 121.16). |
| exceptiva | exceptive [proposition] | Beside *exclusiva*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.31). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| deduccio | deduction | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.21). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| exemplaria / exemplata | exemplars / things exemplified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.6). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| materia proxima / remota | proximate / remote matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137.1). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 145.23). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 142.10). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 146.33). |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 151.17). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| concretum / abstractum | concrete [term] / abstract [term] | *Homo* the concrete, *humanitas* the abstract. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| nativitas | nativity | Christ's twofold birth. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| doctores signorum | the doctors of signs | The logicians who reason from terms, not things. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.26). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| posicio anime | the laying-down of the soul | John 10:17–18; not the logical *posicio* "position", C note. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 183.3). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| peticio (principii) / petitur | begging [of the question] / is begged | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.23). |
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
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| nomen appellativum | appellative name | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.29). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 216.14). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 221.20). |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 225.6). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| mixtim (bare) | in a mixed way | Beside *predicacio mixtim*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 230.21). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 1.4–2.5, review b1). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| predicacio ydemptica / tropica | identical / tropical predication | The treatise's key pair; *tropica* kept apart from *figurative*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.21). |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.21). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.5). |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.4). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.16). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| sensacio | sensation | One of the five. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 20.18). |
| conus (of the visual cone) | apex | The point of the visual triangle in the eye. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 20.21). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| loyca (of speaking about the sacrament) | logic | The manner of speaking, as against the teaching (*sentencia*); the argument of ch. 2 turns on it. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 38.28, 47). |
| mixtum; mixta | mixed body; mixed bodies | The compounds of the elements. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 42.23, 44.10). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| elicere | elicit | Of an act of will or judgement. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 44.5). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 55.11, 56.15). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 78.10, 79.10–12, 85.27). |
| armatura | armament | Both weapon and armour. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 78.6). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| insensibiliter | imperceptibly | Beside *insensibilis*; the opposite of *sensibiliter* "perceptibly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| essencialiter | essentially | A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.32). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| dogmatisare | teach as dogma | Of the *moderni*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 120.13, 124.2). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| ponderacio | weighing | Beside *ponderositas* "heaviness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.17). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| visio intuitiva / abstractiva / enigmatica | intuitive / abstractive / enigmatic vision | The schools' kinds of cognition; *enigmatica* after 1 Cor 13:12. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| sensus tropicus | tropical meaning | As *sensus* (of words) "meaning". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 217.22). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| verba adiectiva | adjectival verbs | Grammar: set against the substantive verb *est*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 230.22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| predicatum infinitum / finitum | infinite / finite predicate | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 235.29). |
| immediatus; immediacio | immediate; immediacy | With nothing between; the adjective and noun of *immediate* "without intermediary". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 240.14, 247.6). |
| dos subtilitatis | dower of subtlety | Beside *dos immortalitatis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 243.28). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.9–10). |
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
| insensibilis | imperceptible; of a thing that cannot feel, without sensation | Two senses by referent: what cannot be perceived / what cannot perceive (*lapis insensibilis*, *Dial.* 56.3). Kept visibly paired with *sensibilis*. Ruled 2026-09-28 (3 sites). |
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| sub divo | in the open air | The refrain of cap. 21. Ruled 2026-09-28 (10 sites). |
| affectare | to desire | Kept apart from *affeccio*, affection. Ruled 2026-09-28 (3 sites). |
| mixtim dominantes | those exercising lordship in a mixed way | the greater part of the church, civil and evangelical at once; the mixtim (bare) row covers the adverb. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| racio vitalis / raciones vitales | living reason / living reasons | God's eternal reasons as living, against dead money; kept apart from raciones exemplares / seminales. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| maxima | maxim | recurring; Poole reads maxime as the noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| portancitas | burden-bearing | non-classical; the ass and camel figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| distrasie | distractions | non-classical, from distrahere. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| inpertinens | irrelevant | recurring in the argument on succession and dignity. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| politici (spelling) | politic men | the ruled row is spelled pollitici; add politici as a key form. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| practica / praxis | practice | against contemplacio / speculacio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| policia iudicialis / regalis | the judicial polity / the regal polity | the two polities of chs. 26–28, rule by judges against rule by kings; adjective kept literal so the pair reads as one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| regalia (as a polity) | regality, with a C note: kingship as a form of rule | the ruled row is the king's royal right (De eccl.); here the kingly polity set against the aristocratica, so a sense line may be wanted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| reatus (ultimati supplicii) | liability (to the last punishment) | follows the ruled reatus pene, liability to punishment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| primi gradus fructus | first degrees of fruits (first-fruits) | the annates; C note, print possibly corrupt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| multatus | the one fined | participle of the ruled multacio, fine. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| lis, litium (licium) | lawsuits | genitive plural spelled licium; kept apart from the ruled licium thread (wave 13). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| munus a manu / a ministerio aligena | a gift from the hand / a gift from a foreign service | Gregory's kinds of simoniacal gift; ledger L28b-2. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| divisio immediata | immediate division | a division without a middle; beside the ruled immediatus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filii imitatorii | imitating sons | the adjective beside the ruled filii imitacionis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| titulus acquirendi | title of acquiring | the title of ch. 21, beside titulus caritatis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| ex traduce | by descent | transmission from parent to child. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| regnicole | inhabitants of kingdoms | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| sors | lot | the chance of birth set against election. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| manumittere | manumit | the release of a servant; legal term kept. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| nativus | born bondman | the villein by birth (neif) of English law, turned by Wyclif to the bondage of sin. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| filii populi | sons of the people | children born out of wedlock in English law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| vendicio (venditio) | sale, selling | not vendicacio (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| hereditas talliata | entailed inheritance | the English fee tail. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| heredes quoad corpus | heirs as to the body | the fee-tail formula, set by Wyclif against inhabiles quoad Deum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| excipere (bona fortune) | take out | the lord takes the goods off the ecclesiastic; not except or receive. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| clavis consciencie | the key of conscience | the first of the two parts of the judicial power, in the court of penance. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| clavis non errans | the key not erring | the schoolmen's clave non errante. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| virtus regitiva / custodia regitiva | ruling power / ruling custody | the king as the heart of the body politic; virtus by its power row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| alienigena (beneficed) | foreigner | the alien holder of an English benefice (cardinal or other); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| media allectiva / exactiva | alluring / exacting means | exactiva tied to the exaccio row (exacting). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| sors Domini (sacerdotes de sorte Domini) | the Lord's lot | the clericus etymology; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| oblacio / oblaciones | oblation(s) | paired with decime throughout; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| correptor | reprover | agent noun of corripere (reprove); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| attricio / attritus | attrition / attrite | the imperfect sorrow set against contricio (row: contrition) in the Peter and Paul case; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| egere (for egerere) | to void | the laxative image; C note 42-e n. 6; Latin doubt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ostensive | ostensively | by direct demonstration; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| conus (fidei) | cone (of faith) | the optics' radial pyramid; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| mediamen | means | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ex certa sciencia | of certain knowledge | papal formula; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| redarguere (of persons) | rebuke | the row gives refute (of arguments); Grosseteste rebuking the friars is not a refutation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| theologus | theologian | recurs as the denominated title; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| occidui (nos) | we westerners | the Latin church against the Greeks. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| testium deposicio | the deposition of witnesses | ch. 4's first claimed ground of lordship. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| divitas | riches | the noun of dives in Deum / in mundum (riches toward God / toward the world). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| periculositas | perilousness | paired with the onustas row (burden). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| trimembris (supposicio) | three-membered | the second hand's marginal word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| hortacio (prudens) | exhortation | registrum's name for the chapter's prudens fraterna correccio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificencia | honouring | effectual honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| potestas informis | unformed power | after fides informis; power without lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor vicarius | vicarial honour | after potestas vicaria. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| antistes | bishop | Ambrosiaster's word; as presul, kept apart from episcopus only by a note if needed. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| glosatores | glossators | the canonists who gloss the decretal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| vir duplex | a double man | the prelate with order and without virtue; kept literal for the play on dupliciter. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| edificatorius | that builds up | adjective of the ruled edificacio building up. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| timor filialis | filial fear | the son's fear against servile fear. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| defensores | defenders | the second estate beside the ruled seculares domini. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| pugnatores | fighters | the second estate in the closing sentence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| exproprietare (exproprietati) | take out of ownership | revenues taken out of the clergy's ownership; beside exproprietarie. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| architectonice | architectonically | adverb beside architectorius (potestas). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| versibilia (bona) | movable | temporal goods movable against adiacencia, goods attached by civil title; B visibilia. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| signare (logical) | designate | naming the subject of an argument. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| inydoneus | unfit | of a man provided to a cure. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| apostasia monastica | monastic apostasy | founded on the monk's vow, Wyclif's charge. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| commilitans | that fight together | the members of the church militant. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| camerarius | chamberlain | the third example; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| animus (of a sentence) | intention | the third of ex causa, ex ordine, ex animo; kept apart from mind and will. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| facultas (theologica, philosophica) | faculty (of theology, of philosophy) | the university faculty; the third law's term. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| patronatus | patronage | the thing held, beside ius patronatus (right of patronage). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| vacacio / vacare (with dative of a study) | spell [of study] / give [time] to | the two-months argument. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| primi fructus | first fruits | annates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| argucia imperialis | imperial quibble | a quibble in the form of a command (imperium). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| sacra pagina | the sacred page | scripture, in the decretal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| prohibens (noun) | what hinders | the removens prohibens sense. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| castrum spirituale | spiritual castle | the parish in the kingdom's defence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| lex armorum | law of arms | the customs of war; Wyclif's three laws from scripture. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| rex armorum | king of arms | David as king in war; also the herald's title, so kept literal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| usurpative | by usurpation | the devil lord by usurpation, beside nuncupative. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| impertibilis | indivisible | the liege cannot be parted between two lords. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gracia ambasiandi | by grace of an embassy | foreign envoys as lieges while in the land. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| vescibilia | eatables | what foreigners are licensed to have of the kingdom. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| conventiculum | conventicle | the houses of the orders; not pejorative here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| donarium (of a person) | the one given to | donarium donanti obligatum cannot be the gift; beside the ruled donarium gift. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| porisma luciferinum | Luciferian porism | the friars' principle that a community is not punished for one member's sin. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| lex papalis | the papal law | set against the law of Christ as a third law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| consilium reputacionis cum formidine | a counsel of estimation with misgiving | counsel resting on opinion, built from the reputacio and formido rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| in neutris | in neutral things | things neither commanded nor forbidden by God. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| monarchia quadruplex | the fourfold monarchy | the four kingdoms of the statue as one series. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| circumpalpitare | flutter about | of seduced seculars. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| emplastrum (stercorum) | plaster (of dung) | temporal goods as a dressing for the wound of sin. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| scola Cristi | the school of Christ | suffering wrongs as Christ's lesson; recurs. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| facula | kindling (little torch) | the fuel temporal goods give the flame of greed. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| contestacio | attestation | the bishops' confession turned into witness to the world. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| precepta neutra | neutral precepts | under the in neutris row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| professio | profession | the vow of an order, recurring through the book. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| subtilizacio | refinement | beside variacio, the added rites. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| episcopium | bishopric | the see as an office, beside status episcopalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| vitulamina | slips | Wis. 4:3 (Douay bastard slips), the orders as grafts on the holy root. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| libertas merendi | liberty of meriting | what the vow of obedience takes away. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| excusacio | excuse | the friars' three excuses for silence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| demonium meridianum; spiritus meridianus | the noonday devil; the noonday spirit | Ps. 90:6 (Douay). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| religio communis | the common religion | Christ's religion against the private religions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| episcopari | be made a bishop | friars raised to bishoprics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| incepcio (university) | inception | the row gives beginning; here the master's inception feast: CONTEXTUAL sense wanted. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitales ecclesie | heads of the church | the great men of the church. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subieccio | subjection | Peter's subjection against Porphyry's subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pulsio / traccio / veccio / vertigo | pushing / pulling / carrying / whirling | Aristotle's four kinds of motion by another. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| sanguisuga | horseleech | Douay, Prov. 30:15. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| confessus (noun) | penitent | the one who confesses to the friar. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| abstraccio ultimata (termini ultimate abstraccionis) | the last abstraction (terms of the last abstraction) | the most abstract terms used to defend Firmiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| modus sacramentalis essendi | the sacramental mode of being | Damascene's inexplicable mode. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| ligacio / solucio sathane | the binding / the loosing of Satan | Apoc. 20; the time of the loosing is Wyclif's frame for the sign-worshippers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| corporaliter motiva | bodily moving | sense doubtful (moving the senses bodily?); a ruling would fix it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| vocabulum (rerum) | name (of things) | the canon's vocabula; kept apart from nomen only if a ruling wants it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| ecclesie extere | foreign churches | presumably the alien priories (note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| oracio dominica | the Lord's prayer | fixed phrase. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| raritas / densitas | rarity / density | the qualities that savour of privation; physical sense, not "rareness". Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| septipedalis | seven feet tall | the editor: a stock expression for a definite size. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| modus essendi (extensivus, multiplicatus, materialis) | mode of being | the second way's argument turns on separable modes. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| status exproprietarius | the propertyless state | under the exproprietarii row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| subtiliacio (situs) | thinning | the spirit's site drawn out to a line; kept apart from subtiliare and subtilizacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| evidencie arundinee | reed-like evidences | the devil's three frail proofs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| rima (rime doctorum) | chinks | the doctors' weak places, palliantur; rhymes possible (C note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| deteccio (predicacionis formalis) | stripping bare | sense uncertain; the editor's margin reads an abstract predication of the form. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| per se notum | known of itself | under the per-se row; the self-evident principle. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| trimembre genus | threefold kind | the three opinions on the sacrament (quantity, quality, aggregate). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| materiatum | what is made of matter | the effect of the material cause. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| significancia (panis et vini) | signifying | beside signancia (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| oppositum in adiecto | an opposite in the adjunct | the qualifier contradicting what it qualifies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| Christianismus | Christendom | the whole body of Christian peoples. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| inpeticio (heresis) | impeachment (of heresy) | the commons' accusation. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| solucio declarativa | declarative solution | beside the solucio row (resolution). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| faccio duplex | twofold making | under the faccio row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| virtus regitiva (sangwinis) | ruling power | beside iusticia regitiva ruling justice. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| percuntacio | question | Arnulf's five questions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| construccio intransitiva | intransitive construction | beside the intransitive row and predicacio ydemptica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| donare (iniuriam) | forgive (a wrong) | the classical sense remit; kept apart from the donare bestow row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| generacio signorum | the generation of signs | the sect of the signs (16-a: generacio signa querencium, the generation of those who seek signs). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| adorare condicionaliter | adore conditionally | the religious adore the host on the condition that it is consecrated. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| vox (propria) | term | the heretic does not know his own term and fails in grounding it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| religio primeva | the first religion | Christ's religion before the orders; primeva (BCD primitiva) first, primitivus early. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| onus ecclesie | burden of the church | the added rites and offices; beside the onustas row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| speculativa eucaristia | the speculative Eucharist | the Eucharist as a matter of speculation (ABC eukaristie). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| distraccio | distraction | from the greater good. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| periodus / periodicus (votum) | term of life / for life | the friars' and monks' lifelong vow against the collegiate clergy's resignable office. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| firmarius | farmer | one who holds land at farm, among those who owe human debts. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| evangelici (noun) | evangelical men | those living by the gospel's poverty (the friars' claim). Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| timor servilis | servile fear | beside the ruled timor filialis (filial fear); serviliter servilely at 16.32. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| correccio ab extrinseco | correction from outside | kept apart from correpcio (reproof) under the corripere row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| caracter (of a rule) | character | Comestor's mark distinguishing each order's rite; tagged under the caracter row, which is ruled for the perceptible character. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| recidivacio | relapse | relapse into sin, every one an apostasy; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| viri Belial | men of Belial | the opposite degrees to the sons of God; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| curiales | courtiers | the pope's household in Bernard; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| correpcio triplex | threefold reproof | Matt. 18:15–17. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| quasi possessio | quasi-possession | Grosseteste's pair with possessio; the lawyers' holding of a right. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| opus supererogacionis | a work of supererogation | by the supererogacio row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| architector / rudis artifex | architect / rough craftsman | the finishing and the preparing workman. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| regimina palliata | cloaked regimens | physician's regimen; regimen keeps its row (rule) elsewhere. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| actus neutri | neutral acts | under the neutra / in neutris rows; tagged neutra. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| pericio | trial | uncommon; Latin doubt in the note. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| irregularis (of the professed religious) | irregular | the regular called irregular because his rule stands outside Christ's (as 01-a n. 15). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| paupertas | poverty | the chapter's subject; no row (paupertas spiritus poverty of spirit; paupertas evangelica evangelical poverty). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| status innocencie | the state of innocence | recurring; untagged. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| questus / fastus (seculi) | gain / pomp | the pair recurs against evangelical poverty. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| natus in utero | born in the womb | Wyclif's phrase for Christ before his birth. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| ducatus | generalship | beside dux (exercitus) general. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| debellare | war down | Gregory's word; kept apart from bellare wage war. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| distribucio pro generibus singulorum | distribution for the kinds of singulars | the logicians' sense of omnis in Matt. 28:18; against pro singulis generum. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| disciplinatus (Christi) | discipleship | hapax-like abstract. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| status viandi | the state of wayfaring | beside status vie and viantes; the state of those on the way. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| commentacio (paupertatis) | reasoning | as printed; perhaps commendacio (97.28 commendans). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| pauper evangelicus | the evangelically poor man | beside paupertas evangelica, its definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| duplicitas (doctrine) | doubleness | teaching one thing and living another; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| discipulatus | discipleship | as the disciplinatus row (the MS reading here). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dignacio tua | your Worthiness | Jerome's form of address. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| testificacio (gracie) | testimony | the three signs of grace. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| equivocaciones paupertatum | equivocations of poverties | plural kept: the senses of the word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| mixtim | mixedly | the third way of saying rich and poor. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| natura ditabilis | a nature that can be enriched | FitzRalph's definition of poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paupertas habitualis | habitual poverty | the five degrees. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| ius utendi (civile) | right of using | kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| pauperies | poverty | FitzRalph's word beside paupertas; one English. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| status ingenuus | the freeborn state | tagged under ingenuus. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| questionaliter | by way of question | FitzRalph holds the decretal's teaching as argued, not defined; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| commissarius / commissarie | commissary / as a commissary | judging by delegated civil authority, beside ballivus; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| paupertas vie | the poverty of the way | poverty in the state of wayfaring, against perfect poverty in patria; via/patria rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| usus sensibilis | sensible use | the bodily use of goods against the use by grace; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| peculiaritas (titulus peculiaritatis) | peculiarity | the household's particular claim; peculiaris communicacio peculiar sharing 132.22. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| error in ianuis | an error at the doors | after Matt. 24:33 in januis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| laboricium | labour | Paul's handiwork; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| cura | care | kept apart from sollicitudo solicitude, by Wyclif's own distinction. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| anima inside Luke 14:26 and John 12:25 | soul (Douay life, in the G note) | Augustine's exposition to Laetus that follows turns on the soul. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| praxis | practice | the active pursuit against contemplation. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| felicitas | happiness | beside the ruled felicitas vie; kept apart from beatitudo blessedness, which alternates with it in the same sentences. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| canonisacio | canonization | the noun beside the canonizare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| instinctus | instinct | special promptings of those who hold primacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| argucia | subtlety | the opponents' arguments, slightly pejorative. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| excepcio (dominati) | exception | the reserving of part of what is held. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| forma subiectalis | the subject's form | set against forma accidentalis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| distribucio elemosinaria | the distributing of alms | echoes 1 Cor 13:3 distribuero; manuscript elcaria. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| defecare | refine | charity cleared of its dregs in purgatory. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| pure clericus | purely a cleric | the defining adverb of the chapter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| officium laycale | lay office | what a cleric in sacred orders may not return to. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| terminus magistralis | a term used in the masters' way | a school term. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| vestibilia | things to wear | no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| occupator | occupier | agent noun of the occupare row; tagged there. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| clarius | left in Latin | unknown word, so the MS (the editor); a coordinator ruling wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| lex politica | the politic law | adjective of the politici row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| demonstracio potissima | the most perfect demonstration | the schools' strictest demonstration (of a geometrical conclusion); G note; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| practisare | practise | regula humilitatis docta et practisata; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| habicio exproprietaria | holding by ownership | the exproprietarii row (without property) reverses the sense here; C note; flag whether ex proprietate is meant. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| palea (pun) | chaff | non tanquam palea abrogandum; the pun on the paleae of the Decretum; C note; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| expropriare (expropriata) | expropriated | quoad civilitatem expropriata, beside the expropriacio row (renunciation of property); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| clericarius | left in Latin | tanquam laycorum clericariis, so the MS; not a known word (perhaps cellerariis, cellarers); C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| voluntas exproprietaria | propertyless will | Augustine's will to give up the church's estates; tagged under exproprietarii. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dimidius usus | half use | contentatus est dimidio usu; so printed, perhaps for nudus usus bare use; Latin doubt, C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| pro nitente ad temporalia | for one straining after temporal goods | so printed; the editor queries prompte. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| militaris feodus | a knight's fee | among the dominia (barony, county, duchy, kingdom, empire); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| philosophia politica | politic philosophy | beside politici politic men. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| intensio | intension | the degree of a quality, beside intendi be intensified. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| caristia | dearth | against fertilitas and copia. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| rite (adverb) | duly | Wyclif argues from each rite in the Institutes; beside ritus rite. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| philosophi morales | the moral philosophers | here the civil jurists. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| facultates (ecclesie) | resources | the church's means; the facultas rows are the university faculty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| clericaliter | clerically | as clerics; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| formido servilis | servile dread | the formido row (misgiving) is the formula cum formidine; servile fear is timor servilis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| scindula (potestatis coactive) | blade | paired with manubrium handle; the editor's margin construes the blade coercive power. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| litera impetrata (ab ordinato) | a letter obtained (by an ordained man) | impetrare has its row; the letter itself (a papal letter of provision) has none. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| opinio veridica | a truthful opinion | veridicus has the row truth-teller (a person); of an opinion, truthful. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| occupare se (circa) | occupy oneself (about) | reflexive, a pursuit; kept apart from the occupare row (holding in fact). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| recepcio (celestis, evangelica, civilis) | receiving | the pair of dacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| placitum | plea, pleading | the noun beside the placitare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| deducere ad inconveniens | lead to an absurdity | the print has ad conveniens (our emendation). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| in peculium | as a peculiar possession | Christ's acquisition of mankind by a new mode of having. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| mercacio / mercandia / mercancia | trading | the activity, kept apart from commercium (trade) and negociacio (dealing). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| mercator | trader | kept apart from institor (merchant) and negociator (dealer). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| contractus | contract | the agreement joining two givings. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| correlarie | correlatively | adverb from correlarium; sense obscure here. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| status medius clericalis | the middle clerical state | between innocence and blessedness. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| beneficiati | those benefited | the poor who receive alms and repay in the homeland. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| precium | price | the price of buying and of redemption. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| cessio | yielding up | the giving up of a thing in exchange. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| planacio (pene) | easing (of the penalty) | the lightening of punishment. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| castrimargia | gluttony of the belly | Greek gastrimargia, kept apart from gula (gluttony) in the same sentence. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| proporciones testamentorum | the portions of testaments | the shares left by will. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pro modo | for the present | modo, now; not by measure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| pars actrix | the plaintiff party | the party suing in the founder's case. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| commestio | eating | the eating of Ps. 68:10; Latin shown. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| spondere | pledge | the act of the surety (spondet satisfaccionem); kept apart from pignus pledge only by context: propose pledge (verb) beside the fideiussio row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| arra | earnest | beside the arraliter row (by way of earnest). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| incidencia (of laws) | clash | the decretal and the extravagants falling against each other; kept apart from angulus incidencie. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| extravagantes | extravagants | John XXII's constitutions outside the collections. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| magistratus | magistrates | Augustine's two laws. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| prerogativa dominii | prerogative of lordship | the pope's above other protectors. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| futuricio | being future | the pair of the pretericio row (being past). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dispensarius | the one dispensed | the person a dispensation releases. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| minutalia | small things | the friars' petty goods John XXII would not hold (grains, cheese). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| actus neuter (between eating and drinking) | neutral act | a part of eating or drinking that is neither; tag under neutra if the actus neutri row is to cover it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| per reduplicativam legem | by a reduplicative law | the non ut papa sed ut frater reduplication; beside the reduplicative row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| usus iuris / usus facti | use of right / use of fact | John's pair; beside simplex usus facti. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| proprietas ministrandi et gubernandi | ownership of ministering and governing | tagged under proprietas; cf. proprietas usus / ministerii. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| actus reflexi | reflexive acts | comparing oneself with others. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| gladius bis acutus | a sword twice sharpened (two-edged) | the priest's double sword; acucies edge. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| vescibilia | eatables | beside vestimenta; plural noun. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| iudicium mentale | mental judgement | judgement by the law of nature alone (MS m^le, perhaps intellectuale). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| natura infecta | infected nature | fallen nature, from which polity is brought in. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| potestas exortativa | exhortative power | against coactive power. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| perfeccio regalia | regal perfection | Christ's kingly perfection, beside the regalia row (regality). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| discipulatus laycalis | lay discipleship | under the discipulatus row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| ordo dignitatum iuridiccionalis / evangelicus | the jurisdictional / the evangelical order of dignities | the two orders of dignity in the church. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| proprietas usus ac ministerii | ownership of use and of ministry | Wyclif's sense of the apostles' ownership, under the proprietas row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| tradicio sathane | delivering to Satan | 1 Cor. 5:5; kept apart from the tradicio rows (appointment, handing-on, traditions). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| verbalis dissensio | a verbal disagreement | beside equivocacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| regaliter | royally | adverb beside the regalia row; the argument claims more than civiliter. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| civilis gentilitas | civil paganism | the gentilitas row applied; C note: the civil order the gentiles introduced. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| libri laycorum | the books of laymen | pictures as laymen's books (Gregory); kept literal. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| reatus (consimilis) | liability | the reatus pene row extended to the bare noun (a like liability). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| laboricium mechanicum | mechanical labour | beside the laboricium row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| exproprietas (civilis) | civil propertylessness | the noun beside the exproprietarii row; set against proprietas civilis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| notative | expressly | set against affirmative; print possibly for negative (Latin doubt). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| duplices legiste | double legists | after vir duplex a double man. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| iurisdiccionaliter | jurisdictionally | adverb beside the iurisdiccio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| iurisdiccio civiliter coactiva | civilly coactive jurisdiction | beside the potestas civiliter coactiva row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| primi fructus | first fruits | annates; the payment refused for an undue end. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| regnacio civilis | civil reigning | under the regnacio row; Israel's kingship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| indisponere | indispose | civil lordship unfits the cleric for the offices of Jer. 1:10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| pressure (in seculo) | distresses | John 16:33 Douay distress. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| methanomice | metonymically | this book's spelling of the methonomatice row; tag as a variant form or add the spelling. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| liber vite | the book of life | the first sense of sacred scripture. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dotes beatitudinum | the dowries of beatitude | under the dotes row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| gentilis curiositas | pagan curiosity | beside the gentilitas row (paganism). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| titulus gracie | title of grace | the just man's title, against civil title. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| cum paribus | other things being equal | the cum istis paribus row without istis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| firma | farm | the fixed rent (editor's foot, Stubbs); beside the firmarius row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| gens sine capite / magna comitiva | a nation without a head / the great company | the routier bands; comitiva has its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| persona parcialis | partial person | a member of the aggregate convent, against the convent taken categorematically. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| ius gencium | the law of nations | the canonists' middle law; gencium kept as one word with the Gentiles of Luke 22:25 (21-b n. 6). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| civiliter conversari | live one's life civilly | the conversari row plus civiliter; Aristotle's politic life. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| civis / civitas | citizen / city | the grammarians' root of civilis; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| terminus iuris | a term of law | the chapter's question. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| ethimologia / derivacio | etymology / derivation | the grammarians' method the chapter rejects. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| idiota | unlearned man | Not "idiot". Ruled 2026-09-28 (coordinator, delegated). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| subtiliare | to lighten; to refine (argue subtly) | CONTEXTUAL. "Lighten" provisional in *Dial.* 67.19, 68.11 (C note); "refine, argue subtly" of argument (*Pot. pape* 260.8, 2026-10-08). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| recencius | more freshly | Pilot (*Dial.* 2.10) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). Ruled 2026-09-28 (8 sites). |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | Ruled 2026-09-28 (*prevaricacio* 2026-10-08, *Pot. pape* 155.10). *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| carecter, caracter (sensibilis) | (perceptible) character | "reputation". The mark of orders. Ruled 2026-09-28 (*Dial.* 5.7). |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| elemosina cartalis | charter alms | Alms granted by charter. Ruled 2026-10-02 (*Eccl.* 13). |
| elemosinator | almsgiver | Agent noun beside *elemosinans* (same English); *elemosinatus* "almsman" (the 09-28 row governs; conformed 2026-10-02, *Eccl.* 16). Ruled 2026-10-02 (*Eccl.* 13). |
| elemosinacio | almsgiving | *Temporalis elemosinacio* "almsgiving from time to time" against perpetual alms. Ruled 2026-10-02 (*Eccl.* 13). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. Ruled 2026-10-02 (*Eccl.* 14). |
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
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". Ruled 2026-10-02 (*Eccl.* 16, 366.29). |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). Ruled 2026-10-02 (*Eccl.* 16, 373–374). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| potencia absoluta | absolute power | Ruled 2026-10-02 (*Eccl.* 16, 375). |
| presbiteri conducticii | hired presbyters | Ruled 2026-10-02 (*Eccl.* 16, 374). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| dotes (docium) beatorum; dotes corporis | the dowries of the blessed; the dowries of the body | Ruled 2026-10-02 (*Eccl.* 17, 396.6). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| argumentum ad hominem | argument to the man | Ruled 2026-10-02 (*Eccl.* 17, 405.13). |
| habitus fidei | habit of faith | Ruled 2026-10-02 (*Eccl.* 17, 407–408). |
| pars quantitativa | quantitative part | Ruled 2026-10-02 (*Eccl.* 17, 406–407). |
| ecclesia nuncupativa | the church in name only | Ruled 2026-10-02 (*Eccl.* 17, 408.27). |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). Ruled 2026-10-02 (*Eccl.* 18, 415–416). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| unum per accidens | one by accident | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| persona successiva | successive person | Ruled 2026-10-02 (*Eccl.* 17, 414.1). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| circumscriptive | circumscriptively | Ruled 2026-10-02 (*Eccl.* 18, 423.24). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| summi pontifices | highest pontiffs (of popes); high priests (of the Jewish priesthood) | Split by referent. Ruled 2026-10-02 (*Eccl.* 18, 424.19, 425.20). |
| equivoce | equivocally | Ruled 2026-10-02 (*Eccl.* 19, 444; as in 05-a, 06-b, 06-f). |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". Ruled 2026-10-02 (*Eccl.* 19, 445). |
| gracia gratificans | grace that makes pleasing | Ruled 2026-10-02 (*Eccl.* 18, 441.8). |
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
| caracter in actu | character in act | Ruled 2026-10-02 (*Eccl.* 21, 513.18). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| sacerdotes annales | annual priests | Priests hired to say masses for a year. Ruled 2026-10-02 (*Eccl.* 22). |
| perfeccio secunda (mundi) | second perfection | Ruled 2026-10-02 (*Eccl.* 22). |
| oracio absoluta / condicionata | absolute / conditional prayer | Ruled 2026-10-02 (*Eccl.* 22). |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`). Ruled 2026-10-02 (*Eccl.* 22); merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | Ruled 2026-10-02 (*Eccl.* 22). |
| liga | league | Ruled 2026-10-02 (*Eccl.* 22). |
| memoriale | memorial | Ruled 2026-10-02 (*Eccl.* 22). |
| affeccio naturalis / deliberativa | natural / deliberative affection | Ruled 2026-10-02 (*Eccl.* 22). |
| beatitudo circularis | circular blessedness | Hostiensis's term. Ruled 2026-10-02 (*Eccl.* 22). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| reatus pene | liability to punishment | Ruled 2026-10-02 (*Eccl.* 23, 552.4). |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. Ruled 2026-10-02 (*Eccl.* 23, 563.10). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| iurisdiccio | jurisdiction | Cf. *potestas iurisdiccionis*. Ruled 2026-10-07 (*Pot. pape* 23.17). |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". Ruled 2026-10-07 (*Pot. pape* 29.26). |
| Ardmacanus; dominus Ardmacanus | Armachanus; the lord of Armagh | Richard FitzRalph. The bare name stays "Armachanus" (as in *De ecclesia*); with *dominus* "the lord of Armagh" (card). Ruled 2026-10-07. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| archivicarius | archvicar | Ruled 2026-10-07 (*Pot. pape* 62.20). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| correpcio fraterna | fraternal correction | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-i). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| generalis attornatus | general attorney | Legal term (a proctor with general powers). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 140.10). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| suppeditacio (temporalium) | treading (temporal goods) underfoot | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 142.21). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| sessiva / sesina | seisin | *Sesina* the spelling at *Incarn.* 33. So the manuscripts (Loserth 170.8, *ita cod.*); feudal possession that perfects a title. Ruled 2026-10-08 (coordinator, delegated). |
| heresis realis | real heresy (heresy in deed) | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 159.13). |
| impertinens; impertinencia | irrelevant; irrelevance | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 179–180). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| irregularitas | irregularity | Canonical impediment to orders or office. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 190.30). |
| infundabilis; infundabiliter | without foundation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 195–196). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| memorativa potencia | memorative power | A faculty of the soul (the "power" sense of *potencia*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 219.27). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| policia | polity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 174.30). |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| replicatur; replicatum | it is rejoined; rejoinder | A further objection against an answer; kept apart from *respondetur* "the reply is" (so 04-b). Ruled 2026-10-08 (coordinator, delegated; conformed 10-e, 10-g). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| eleccio passiva / activa | passive / active election | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 254.31). |
| equivocacio | equivocation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.1). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 263.2). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| cultus Dei | worship of God | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-d). |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* ch. 11). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| episcopus Nullatensis | a bishop "of Nowhere" | Ruled 2026-10-02 (*Eccl.* 23). |
| questores | questors | Kept apart from *perdoniste* "pardoners". Ruled 2026-10-02 (*Eccl.* 23, 584). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 300.17). |
| correptibilis | open to reproof | Beside *corripere* "reprove". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 301.3). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| sacramentum cesareum | caesarean sacrament | Ironic. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 320.23). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). Ruled 2026-10-12 (coordinator, delegated). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| patronus (a saint) | patron | A second sense beside the benefice row; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.17–19). |
| evangelizans | preacher of the gospel | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-g). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| proventus | proceeds | Kept apart from *redditus* "revenues". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 353.25). |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.31). |
| decimacio | tithing | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.26). |
| decimantes | tithe-payers | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.24). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| papatus; racio papatus | papacy; the nature of the papacy | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 365.17). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| diccio procuratoria | proctorial pronouncement | C note gives *dicio* "authority" as the alternative. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 386). |
| specularis prudencia | the prudence of a watchman | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| ars cesarea | the caesarean art | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| servitus ydolorum | servitude of idols | Beside *servitus laboris*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.28). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| postponere | set aside | "put after". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.8). |
| recitare | recite | To report, rehearse. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.4, 3.10, 4.18). |
| narrare | relate | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.9). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| adopcio (positus in adopcione) | choice | The root sense *adoptare* "choose"; not "adoption". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 175.27, 176.17). |
| cordatus | stout-hearted | Not "wise" (C note where it leans). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.6). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| rima | chink | Wyclif's figure for a loophole. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.21). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| vertibilis | turnable | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291.6). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| melioracio | betterment | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 293.13). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| septipedalis; septipedalitas | seven feet long; seven-foot length | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 301.7, 302.1). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| evangelisacio | preaching of the gospel | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 315.31). |
| verbum substandi | the verb of being | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 314.23). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| doctor decretorum | doctor of decrees | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| mercari | trade | Beside *commercium*. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 339.3). |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 340.1–25). |
| reditus (a coming back) | return | Apart from the *reditus* "revenue(s)" row. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.29). |
| exemplari | be modelled | Beside *exemplaria / exemplata*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.15). |
| cessio (quoad locum) | giving-way | The noun of *cedere* "give way". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.20). |
| concordancie (legum) | concordances | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.29). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 21-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3b/wyc-civ-dom-3b-21-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3b-21-d
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3b
editor: Johann Loserth
year: 1904
pages: "435.36–439.37"
divisions: "cap. 21 (heading 'CAPITULUM VICESIMUM PRIMUM.' at 425.0); part 4 of 8, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against the two-scan vote; no Fordham)
witnesses: [decivilidominio04wycl, latinworks07wycl]
check: "1179 words; 1156 confirmed by the vote; 19 runs stood by rule (both witnesses garbled); 4 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks07wycl, leaves n80–n84 (printed p. = leaf + 355)"
status: draft
---

# *De civili dominio III*, chapter 21, part 4: [TITLE]

## ¶1 · 435.36–436.31

> [p. 435] Ex istis dictis huius sancti cum declaracione decima quarta Vᵗⁱ huius de incertitudine iudicii secundum leges humanas satis docetur quod est illicitum sacerdoti advocare vel iudicare in causa civili; debet enim omnis [p. 436] clericus esse eroycus, ut loquitur Aristoteles VII Ethic. primo capitulo, bestialitatem laycorum circa temporalium affeccionem excuciens, ut probatur capitulo XII huius V ex dicto Origenis de sacerdotibus Egipti, et meminit Aristoteles primo Methaphisicorum primo capitulo. Unde VII Politicor. V capitulo dicit Aristoteles quod sex sunt partes civitatis principales, quarum quinta est precipue circa divinam curam quam vocant sacerdocium. Si igitur secundum philosophum ethnicum sex partes civitatis sunt agricole, artifices, pugnatores, opulentes, sacerdotes et iudices, quas oportet in recta policia esse inpermixtas, ut patet proximo capitulo eiusdem septimi, quanto magis oportet in lege Christi iudices et sacerdotes esse inpermixtos; nam magis eroyci et mundum deserentes debent esse sacerdotes Christi, quibus caracter et potestas clavium regni. celorum inprimuntur, quam sacerdotes quos populus gentilis instituit. Cum igitur secundum Aristotelem ibidem bellatores constituendi sunt in iuvenili etate, quando viget fortitudo, consiliativi et iudicativi in provecta etate, quando viget prudencia, sed honorabilissimi viri in ultima etate, quando non possunt vacare nisi contemplacioni, instituendi sunt sacerdotes ne officia sint commixta; sed procedendo ab inperfecto ad perfectum, illis qui bene se gesserint in militari et in iudicativo officio attribuendum est ultimo sacerdocium tanquam proximum felicitati; multo magis debet hoc observari de sacerdotibus Christi, quod habeant officia inpermixta cum seculo. Unde secundum Aristotelem ibidem ista lex de constituendo civitatem principaliter in sacerdotibus non est nunc recens, cum Egypcii, Cretes et Ytalici ipsam invenerant.

[ENGLISH]

## ¶2 · 436.32–436.36

> [p. 436] Ex quo processu philosophico videtur primo quod policia stat primo et principaliter in sacerdocio seculari, hoc est in personis laycis honorabilioribus et eroycis docentibus sacras leges; tales enim vocant iura civilia sacerdotes, ut patet F in principio.

[ENGLISH]

## ¶3 · 437.1–437.6

> [p. 437] Secundo patet, si sacerdotes layci debent inpermixte intendere contemplacioni divini cultus, multo magis sacerdotes legis Christi, et per consequens non debent mercari, pugnare, operibus civilibus intendere, vel civiliter iudicare. Ideo dicit Aristoteles quod neque agricolam neque banausum licet constituere sacerdotem.

[ENGLISH]

## ¶4 · 437.7–438.5

> [p. 437] Tercio patet si populus gentilis in quo regnat optima policia, aristocratica vel regalis tantum fuit solicita circa sacerdocium gracia felicitatis et regiminis popularis, multo magis populus christianus post doctrinam summi sacerdotis Christi, quando sacerdocium est magis necessarium et solemne. Tres enim sunt gradus sacerdocii ex scriptura electi: primus confusus, quo omnes venerabiles seniores docentes cultum Dei et dantes benedicciones populo fuerant sacerdotes, ut patet tam de gentibus quam Hebreis. Sic enim Melchisedech rex Salem erat Dei sacerdos, Genes. XIV. Sic iterum erat sacerdos Madyan Exodus III. Sic Egiptus habuit sacerdotes, ut patet Genes. XLVII, 22; ymmo inter Hebreos usque ad tempus adoracionis vituli erant primogeniti Hebreorum sacerdotes, ut patet de iure primogeniture, que consistebat in sex, ut meminit Magister Historiarum super illo Genes. XXVII, 36: Primogenita mea antetulit, et est capitulo LXVII libri sui super Genesim primo in prerogativa vescione, secundo in sacrificii oblacione, tercio in prima benediccionis patris recepcione, quarto in solemnisacionibus et conviviis benediceret inferioribus; quinto duplam cibi porcionem reciperet, et sexto haberet duplicem hereditatis porcionem quoad alios fratres suos. Unde Christus qui secundum Apostolum ad Rom. VIII, 29, est primogenitus ex multis fratribus habuit graciam unionis pro dispari vescione iuxta illud Psalmi XLIV, 3: Speciosus forma pre filiis hominum; diffusa est gracia in labiis tuis; quoad oblacionem Hebr. IX, 14: semetipsum in oblacionem obtulit; quoad tercium Joh. I, 14: Cuius gloriam vidimus quasi unigeniti a patre plenum gracia et veritate; quoad quartum Psalmo... Etenim benediccionem dabit legislator; quoad quintum simul viator et comprehensor [p. 438] habuit duplicem visionem Joh. IV, 32: Ego cibum habeo manducare quem vos nescitis; quoad sextum habet duplicem beatitudinem, increatam scilicet et creatam Hebr. I, 4: Tanto melior effectus angelis, quanto differencius nomen pre illis hereditavit.

[ENGLISH]

## ¶5 · 438.6–438.14

> [p. 438] Secundus gradus sacerdocii distinccior fuit post prevaricacionem aliarum tribuum ad tribum Levi derivatum, ubi tamen Aaron et primogeniti sui ac suorum fungerentur sacerdocio coram Deo, ut patet Exod. XXVIII, et in quibus fuit rituum multiplex distinccio sacerdotum ab hiis, ut patet ibidem Exod. XXVIII et in processu Levitici. Illis tamen licuit pugnare et filios procreare, ut patet libro Machabeorum, et Levit. XXI narratur quomodo virginem ducerent in uxorem.

[ENGLISH]

## ¶6 · 438.15–438.26

> [p. 438] Tercius gradus distinctissimus est sacerdotum Christi tempore gracie, ubi debet esse maxima distinccio inter sacerdotem et populum quoad mores, sicut recipit potestatem ministrandi sacramenta ultra sacerdotes ante legem vel sacerdotes sub lege, et gracia infusa supplere debet senectutem in moribus iuxta illud I. Thim.... Nemo adolescenciam tuam superat; sicut enim homo carnaliter procreatus primo habet membra confuse limata et per processum temporis inter se invicem et a rebus aliis distinguuntur, ita genus sacerdotis processu temporis succedens oportet in virtute distingui ab aliis et plus postponendo seculum ad celestia instar capitis aspirare.

[ENGLISH]

## ¶7 · 438.27–439.4

> [p. 438] Sed contra arguitur philosophice et theologice; philosophice in hoc, quod Aristoteles III Politic. capitulo I excipit senes a civilitate, in septimo autem ponit sacerdotes quos docet debere esse in ultima etate esse partem precipuam civitatis; sed vel intelligit senes insensatos vel laborat in equivocis de civitate et civibus. Sicut enim est dare in viatore felicitatem duplicem scilicet practicam et speculativam, sic est dare cives et civitatem duplicem correspondentem. Felicitas enim ex VIIᵐᵒ Politicor. est per se finis civitatis; in congregacione itaque civium qui sunt active vite vel praxi intendentes, non sunt sacerdotes vel prophete partes integrantes. In civitate vero speculativorum vel mixtim ex speculativis et practicis sunt sacerdotes et prophete precipue, ideo sepe in [p. 439] scriptura veteri sacerdotes prophete et populus ex opposito distinguuntur, ut patet Jerem. XXIII, multo magis igitur debet esse distinccio sacerdotis a populo tempore legis Christi.

[ENGLISH]

## ¶8 · 439.5–439.17

> [p. 439] Secundo obicitur theologice per hoc quod Act. XXII, 25 capitulo querit Paulus pro se ipso: Si hominem Romanum et indampnatum licuit taliter flagellare, et postquam centurio intimavit tribuno quod fuit civis Romanus, postea concessit tribuno, quod fuit Romanus. Et postquam tribunus dixit quod multa summa hanc civilitatem consecutus est; Paulus ait: ego autem et natus sum. Ex quo processu videtur innui quod Paulus nedum fuit civis Romanus sed civilitati Romane subiectus, et cum tunc fuit episcopus Christi precipuus et per consequens pure clericus, sequitur quod licet pure clericis civiliter conversari; non enim credendum est Paulum pro timore mortis finxisse mendacium.

[ENGLISH]

## ¶9 · 439.18–439.37

> [p. 439] Hic dicitur suppositis verbis textus quod Paulus fuit natus in oppido Galilee nomine Giscallo; quo capto a Romanis inde translatus est Tharsum a parentibus et ibi educatus; et ideo dicitur Tarsiensis Act. IX, licet nativitate fuit Galileus, sicut Christus natus in Bethleem propter nutricionem eius in Nazareth dicitur Nazarenus, ut patet Math. II. Postea vero missus est Paulus a patre in Judeam pro studio scripture quod ibi viguit; nec fuit Paulus multum morans in Tarso sed in eius municipiis id est castris vel opidis Tharsum adiacentibus civitati illi tributariis. Unde pater Pauli potens pecunia dicitur inpetrasse privilegium et libertatem civitatis Romane pro se et suis heredibus. Totum illud narrat Magister Historiarum; utrum autem Paulus nascebatur in Tharso prima nativitate vel secunda, ut sonat textus Act. XXII, est nobis impertinens; sed constat quod Paulus non asserit se esse hominem Romanum tunc, cum querit solummodo questionem, nec asserit se subiectum civilitati Romane, cum nude dicit: ego autem et natus sum, suple, ad evadendum periculum per privilegium civium Romanorum.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 436: *Christi,* (print = bt) [SUB]
  - 436: *etate,* (print = bt) [SUB]
  - 438: *Christi* (print = bt) [SUB]
  - 439: *25* (Act. XXII, 25 is text (Paul verse), partly outside box) [BT-ONLY]
- **Omitted per §3.5 / kept in the English** (margin matter): reference born Hebrew (437.23).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 435:
18. Cod.: sapientis. 27. Cod.: peccali twice. 33. Cod.: sacer-
dotalem.
6. Gratianus ad dist. III. 32. Cap. X.

p. 436:
3i. Cod.: Ytalicii. 36. Cod.: saccrdotis. 38. Cod. : diminui cultus.
i. Aristotcles 1. c. 3. Vide supra pag. 208. 5. Rectius
VII Politic. VII: Tls\ntTov ds zcd tcqcotov xiqv nsQt rb dslov
sm,[i8%st,ccv tjv zcdovaiv isqcctslkv. 36. F = FF === Pandectis.
Tit. I. Dc iustitia ct iure: Cuius merito quis nos sdcerdotes
appellet.

p. 437:
22. Magister Historiarum, i. e. Petrus Comestor. Vide Pol.
Works II, 404. Cf. Com. Historia Scholastica I, cap. LXVIII.
37. Psalm LXXXIII, S.

p. 438:
21. I. Tim. IV, 14. 28. Cap. VIII et X.

p. 439:
ai. inde. Cod.: \ = id est. 27. Cod. : opidibns. 3g. pocius ;
COd.: post.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 435: constitucio cirilis forense vel cirile | ius appellatur; ecclesiastica constitucio canonis nomine, id | est regula nuncupatur; | In causis, | pecuniariis non est intervenire sacerdotale in quibus non potest feri, quin frequenter alter ledatur; | sacerdotis autem est nulli nocere, prodesse velle omnibus.
p. 436: quarum quinta est precipuc circa divinam curam quam vocant sacerdocium.
p. 437: Primogenita mea antetulit, | primo in prerogatira | vescione, secundo in sacrificii oblacione, tercio in prima benediccionis patris recepcione, quarto in solemnisacionibus et conviviis benediceret inferioribus; quinto duplam cibi '> porcionem reciperet, et sexto haberet duplicem | hereditatis porcionem quoad alios fratres suos. | primogenitus ex multis fratribus | Speciosus forma pre filiis hominum; diffusa est gracia in labiis tuis; | semetipsum in obla- | cionem obtulit; | Cuiits gloriam vidimus quasi unigeniti a patre plenum gracia et veritate; | Etenim benediccionem dabit legislator; | quarto ut.
p. 438: Ego cibum habeo | manducare quem vos nescitis; | Tanto melior effectus angelis. quanto differencius nomen pre illis hereditavit. | Nemo adolescenciam tuam superat;
p. 439: Si hominem Romamim | et indampnatum licuit taliter flagellare, | multa summa hanc civilitatem consecutus est; Paulus ait: ego autem et natus sum. | ego autem et natus sum,
```

---

## Chunk 21-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3b/wyc-civ-dom-3b-21-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3b-21-e
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3b
editor: Johann Loserth
year: 1904
pages: "439.39–442.26"
divisions: "cap. 21 (heading 'CAPITULUM VICESIMUM PRIMUM.' at 425.0); part 5 of 8, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against the two-scan vote; no Fordham)
witnesses: [decivilidominio04wycl, latinworks07wycl]
check: "800 words; 784 confirmed by the vote; 15 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks07wycl, leaves n84–n87 (printed p. = leaf + 355)"
status: draft
---

# *De civili dominio III*, chapter 21, part 5: [TITLE]

## ¶1 · 439.39–440.9

> [p. 439] Verum est quod pocius habitacione non civilitate fuit Romanus; nec obest sanctum equivocare cum perversis [p. 440] quibus communicat servando undique veritatem. Cum Christus dixit Joh. II, 19: Solvite templum hoc et in tribus diebus suscitabo illud, indubie ad sensum eis equivocum, ita Paulus certus fuit quod erat civis ecclesie future Romane et quod natus fuit in gracia predestinacionis preordinatus protegi per Romanos, sed ut dicit, quod fuit civis Romanus nec quod natus fuit in illa civilitate, non igitur sine ministerio cameravit secundum illud scema sanctus apostolus verba sua.

[ENGLISH]

## ¶2 · 440.10–441.11

> [p. 440] Redeundo igitur ad propositum relinquendo aliis equivocacionem signorum, cum ex una parte antiquitus terminus civitatis fuit ad circumstanciam laycam limitatus, in tantum quod panes sacerdotum exclusi sunt a panibus laicis, ut patet Rom. XXI, ex alio latere adhuc manet religio Christi de dominacione et conversacione licitis laycis et illicitis clericis, ac tercio, cum nomen sit vox significativa ad placitum, supponatur quod dominari vel conversari civiliter dicat appropriate illam dominacionem ac conversacionem licitam laycis que in clericis foret illicita. Quod autem talis modus vivendi sit dandus patet ex allegatis XI huius V et sepe inferius; per hoc enim solvuntur scripture, ut Luc. XXII, 26: Reges gencium dominantur eorum, vos autem non sic, et Petri V, 3: Neque dominantes in cleris, et dicta sanctorum negancium ad hunc sensum clericos esse dominos. Unde videtur michi quod decretiste necessitati sunt intendere isti sentencie, cum aliter non concordabunt decretalem Nicolai III dicentis Christum et apostolos nichil habuisse in proprio vel communi et constitucionem Johannis dicentis hoc esse hereticum, ut patet XVII huius V. Non enim est opus decretiste afferre quod dominus Nicolaus fuit votifractor, false cronicando quod fecit frater minor, cum hoc primo compeciit Nicolao III vel quod constitucio sua fuit heretica scripture sacre contraria; cum enim in equivocis non sit contradiccio, non repugnat Christum et eius discipulos nichil habuisse in proprio vel communi, supple civiliter, et tamen quod discipulis illis erant omnia communia, ut dicitur Act. IV, 32. Nam habere bona ex titulo civilitatis et ex puro tytulo gracie [p. 441] vel elemosina sunt modi habendi equivoci, et sic intelligendi sunt doctores iuris canonici, ut XII, questione prima Expedit, querit Johannes de Deo, quis sit dominus bonorum ecclesie et recitatis multis opinionibus dicit quod dominium eorum est aput clericos sicut dominium rerum universitatis est aput cives. Et eandem sentenciam dicit Archidiaconus in VI De rebus ecclesie non alienandis capitulo II super verbo Ipsarum. Ista autem dubitacio sicut et eius solucio foret inpertinens, si clerici dominarentur omnimode super bonis ecclesie, sicut layci bonis suis.

[ENGLISH]

## ¶3 · 441.12–442.26

> [p. 441] Ideo ad distinguendum istos modos dominandi dico quod layci dominantur civiliter, clerici vero evangelice, cum primi habent proprietatem civilem, alii autem occupant bona communia ecclesie, ut dicunt quotlibet leges; et sic concordandi sunt doctores per distinccionem proprietatis atque dominii. Nam Archidiaconus in Rosario XII questione I Episcopi super illo verbo In iure: Usus, inquit, tantum et non proprietas rerum ecclesiasticarum tam mobilium quam immobilium conceditur clericis, XXIII Decretalium de testamentis Quia nos. Super testamentacione dicit Bernhardus: Clerici de rebus ecclesie nullum possunt facere testamentum, cum earum proprietas non sit sua, cum solum usum habeant. Et Innocencius libro II decretalium capitulo Cum super verbo Secundum: Nota, inquit, quod non prelatus, sed Christus dominium et possessionem rerum ecclesie habet. Quotlibet sunt talia dicta sanctorum legum dictorum, que sine repugnancia possunt solvi modificando negativas ad dominium et proprietatem civilem. Dominacio enim secularis est proprietaria, ut patet de meo et tuo gentiliter introductis, sed dominacio ecclesiastica consistit in communicacione bonorum ecclesie, que ut sic debent esse communia quod fundatur ex illo Math. XX, 27: Quicumque voluerit inter vos primus esse, erit vester servus. Si igitur superior [p. 442] est servus cuilibet subdito et omne bonum servi constat domino, patet quod non omnia ecclesie debent esse communia. Notat igitur scolasticus que dominacio vel que proprietas est clericis prohibita et tamen laicis licita; et illam intelligo per dominacionem et proprietatem civilem et (si non fallor) nemo inveniet apciorem, breviorem et conformiorem terminum ad exprimendum hanc differenciam quam civilem. Nam XI, questione I Nullus, sic loquitur Silvester papa: Nullus, inquit, clericus, presbiter vel dyaconus propter quamlibet causam intret curiam nec ante civilem iudicem causam suam dicere presumat; licet enim dictum illius pape a modernis false fingatur palea, tamen modus loquendi de civili stat aput peritos et servata religione Christi staret sentencia. Secularitas enim sacerdotum subvertit gramaticam, loycam, leges, mores et ordinem christianum; nec dubium christiano quin aliqua sit talis proprietas vel dominacio, ut patet ex auctoritatibus allegatis. Quia (ut allegavi superius) beatus Bernhardus Florum capitulo XVIII vere dicit, quod possidere propria seculari homini est medium, quia et licet sibi propria possidere, et licet sibi nichil proprium possidere; monacho autem quia possidere non licet, purum malum est. Licet igitur sacerdoti Christi habere uxorem, liberos atque familiam, sed dominari civiliter non licet, cum omnia bona sua debet occupare exproprietarie tanquam bona ecclesie, ut dictum est capitulo huius...V.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 442: *ut* (print = bt) [SUB]
- **Omitted per §3.5 / kept in the English** (margin matter): reference 3o Ecclesiastical (441.30).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 439:
ai. inde. Cod.: \ = id est. 27. Cod. : opidibns. 3g. pocius ;
COd.: post.

p. 440:
3o. Vide supra pag. 336. 33. Exiit qui seminat. Sexti
Decret. lib. V, tit. XII, cap. III.

p. 441:
21. Cod.= lestamentaciom. 25. Secundum. Cod. : Sciendum.
?>. Cap. XIII, sed non est Johannis de Deo sed Prosperi De
Vita Contemplativa II, cap. IX. 5. Loosely quoted. 8. Archid.
sup. Sexto Decret. ubi supra, pag. 97 (ed. Venet. ibjj). 18. Fol.
226b. 21. Decret. Gregorii IX, tit. XXVI, cap. IX. \'idetur
esse decretalis Quia ingredientibus, Causa XIX; qu. III, cap. VII.
22. Hunc locum apud St. Bernardum invenire non potui.
Hic sine dubio false citatur. Est poeius Innocentius III in Decr.
Greg. IX lib. III tit. V, cap. XVI.

p. 442:
8. Cap. XXXIII. 19. Tn cap. XVIII Florum hic locus non
extat, scd ct in aliis capp. Florum non invenitur. 36. Cap. V
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 439: Si hominem Romamim | et indampnatum licuit taliter flagellare, | multa summa hanc civilitatem consecutus est; Paulus ait: ego autem et natus sum. | ego autem et natus sum,
p. 440: Solvite templum hoc et in tribus diebus suscitabo illud, | Reges gencium dominantur eorum, vos autem | non sic, | ]\ r eC j lie dominantes in cleris. | Christum et apostolos nichil habuisse in proprio vel communi | discipulis illis erant omnia communia, | NicohTO IV.
p. 441: dominium eorum est aput clericos sicut dominium rerum universitatis est aput cives. | In iure: Usus, | tantum et non proprietas rerum ecclesiasticarum tam | mobilium quam immobilium conceditur clericis, | Qitia nos. | Clerici de rebus ecclesie nullum possunt facere testamentum, cum earum proprietas non sit sua, cum solum usum habeant. | Secundum: Nota, | quod non prelatus, sed Christus dominium et possessionem rerum ecclesie habet. | Quicumque voluerit | inter vos primus esse, erit vester servus.
p. 442: clericus, presbiter vel dyaconus propter quamlibet causam intret curiam nec | ante civilem iudicem causam suam dicere presumat; | possidere propria seculari homini est medium, quia et | licet sibi propria possidere, et licet sibi nichil proprium possidere; monacho | autem quia possidere non licet, purum | malum est. | clericus extra Deum nichil habere potest quod si quicquam aliud habuerit preter Dominum, pars eius non erit Dominus; verbi gracia, si aurum vel argentum, si possessiones, si variam suppellec- ■J4. | votis sivc vocis.
```

---

## Chunk 21-f: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3b/wyc-civ-dom-3b-21-f.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3b-21-f
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3b
editor: Johann Loserth
year: 1904
pages: "442.27–446.35"
divisions: "cap. 21 (heading 'CAPITULUM VICESIMUM PRIMUM.' at 425.0); part 6 of 8, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against the two-scan vote; no Fordham)
witnesses: [decivilidominio04wycl, latinworks07wycl]
check: "1263 words; 1238 confirmed by the vote; 20 runs stood by rule (both witnesses garbled); 5 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks07wycl, leaves n87–n91 (printed p. = leaf + 355)"
status: draft
---

# *De civili dominio III*, chapter 21, part 6: [TITLE]

## ¶1 · 442.27–444.2

> [p. 442] Et ex istis quasi peticione notis terminis patenter colligitur quod nulli pure clerico pro tempore legis gracie que est huiusmodi licet civiliter dominari. Nam sancti doctores linguarum peritissimi ut sanctus Jeronimus, Augustinus, Ysidorus et eos sequentes intellexerunt per clericum (quod sonat sors vel hereditas) hominem a seculari vita seclusum cultui divino pure deditum, quantum ad bona adiacencia de puris Dei carismatibus contentum; ideo dicit Jeronimus Epistola XXXIV ad Nepocianum, ut recitatur XII, questione I, quod clericus extra Deum nichil habere potest quod si quicquam aliud habuerit preter Dominum, pars eius non erit Dominus; verbi gracia, si aurum vel argentum, si possessiones, si variam suppellectilem, [p. 443] cum istis partibus Dominus non dignatur fieri pars eius. Et quia iste sermo videtur durus et incultus in loyca, cum oportet omnem hominem habere aliquid contra Deum, ideo specificavi dictum huius sancti de habicione civili; licet enim clericus potest esse non clericus et habere ex titulo gracie omnia bona mundi, tamen repugnat clericatui quod illo modo aliquod temporale possideat, quia secundum Augustinum, si prius clericus communem vitam deservierit, eciam manens in gracia dimidius cecidit et per consequens non remanet ut sic pure clericus; debent enim clerici tanquam cives celestes habendo supereminenter dominium habere omnia in communi, licet autem dominus non sit, tamen modus loquendi scripture verissimus est quod ille cui deserto seculo dominus dignatur partiri sua carismata habet Dominum partem suam non in sua essencia, sed in divisionibus graciarum. Unde quando fui iunior, ignorans equivocacionem scripture et timens elacionem sophisticam ac siciens redargucionem auditorii apparentem, reputavi pro magna victoria deducere quod dominus est pars clerici, et tamen idem dominus non est pars clerici. Postea autem quando detecta est loyca Christi, Apostoli, Augustini et aliorum sanctorum, humiliter et subtiliter asserencium quod in equivocis non est contradiccio stabat Johannes confusus et ignarus idiota, quid ulterius replicaret, quando detecta equivocacione scripture deduxerat quod repugnaretur inconveniens, sed verecunde deficiens pre ignorancia fecit finem. Nec licet sic respondere destruendo scolam arguendi in concedendo contradicenda preter signa sed solum quando sufficienti auctoritate scripture equivocacio tollens repugnanciam est fundata; et istum sensum explanat sanctus Thomas secunda secunde questione CLXXXV articulo V in fine exponens dicta verba Jeronimi sub hiis verbis: Dicendum, inquit, quod omnis pars est minor suo toto. Ille igitur cum Deo alias partes habet, cuius studium diminuitur circa ea que sunt Dei, dum intendit hiis que sunt mundi; sic autem non debent nec clerici nec episcopi proprium possidere, [p. 444] ut dum curant proprium, defectum faciant in hiis que pertinent ad cultum divinum.

[ENGLISH]

## ¶2 · 444.3–444.21

> [p. 444] Et consequenter questione proxima articulo III, determinando quod paupertas requiritur ad perfeccionem religionis stantis in quodam exercicio et disciplina vivendi ad perfeccionem caritatis: Necessarium, inquit, est quod religiosus affectum suum totaliter abstrahat a rebus mundanis. Dicit enim Augustinus X Confessionum ad Deum loquens: Minus te amat qui tecum aliquid amat quod non propter te amat. Unde in libro Octoginta trium Questionum dicit quod nutrimentum caritatis est imminucio cupiditatis; ex hoc autem quod aliquis res mundanas possidet allicitur animus eius ad eorum amorem. Unde Augustinus in epistola ad Paulinum dicit, quod terrena diliguntur arcius adepta quam concupita; nam unde iuvenis tristis discessit nisi quia magnas habebat divicias? Aliud est enim nolle incorporare que desunt ad iam incorporata divellere; illa enim velud extranea repudiantur, ista velud membra prescinduntur. Et Crisostomus dicit super Math. quod apposicio diviciarum maiorem accendit flammam et vehemencior fit cupido.

[ENGLISH]

## ¶3 · 444.22–446.14

> [p. 444] Et inde est quod ad perfeccionem caritatis acquirendam primum fundamentum est voluntaria paupertas, ut aliquis absque proprio vivat, dicente Domino Math. XIX, 21: Si vis perfectus esse, vade et vende omnia: et da pauperibus et veni, sequere me. Et consequenter dicit quod facientes elemosinas corporales offerunt Deo sacrificium; sed simul offerentes se et sua offerunt holocaustum. Unde Jeronimus in epistola ad Vigilancium asserentem eos melius vivere qui suis utentes pauperibus bona distribuunt. Non a me, inquit, sed a Deo respondetur eis? Si vis perfectus esse etc. Ideo dicit in libro de dogmatibus ecclesiasticis bonum est facultates cum dispensacione pauperibus erogare, melius est pro intencione sequendi Dominum omnia in simul donare et absque solicitudine egere cum Christo. Ex istis videri potest quod nedum clerico illicitum est civiliter dominari, sed nec donacionem [p. 445] ultra necessaria vite recipere, cum necesse est ipsum ut sic a statu perfeccionis excidere et turpi lucro ex ultimo quarti huius intendere. Sed quomodocunque sit de hoc, certum videtur quod illicitum est clerico usque ad Romanum pontificem inclusive dominari civiliter, quod beatus Bernhardus libro II ad Eugenium paulo post principium notabiliter ostendit: Dic, inquit, papa, quid aliud tibi dimisit sanctus apostolus? Quod habeo, inquit, hoc tibi do. Quod illud? Unum scio. Non est aurum neque argentum, cum ipse dicat: argentum et aurum non est michi. Si habere contingat, utere non pro libitu sed pro tempore. Sic eris utens illis quasi non utens, ipsa quidem que non ad animi bonum spectant, nec bona sunt nec mala; usus tamen bonus, abusio mala, solicitudo peior, questus turpior. Et quia post dotacionem ecclesie papa vendicat temporalia nedum ex elemosina imperatoris et aliorum secularium dominorum, sed coniectores iurium sompniant, faciendo episcopos insanire, quod Christus, Petrus et omnes eorum successores habuerunt ius ad monarchie civiliter dominandum, sed illud ius iacuit sopitum usque ad tempus beati Silvestri et sic non recepit imperium a Constantino, ut sonat decretum distinccione XCVI Constantinus sed immediate a Deo; ad quod imperator instrumentaliter iuvit ponendo eum in possessionem illius quod prius iniuste detinuit; periculosum sompnium et infundabile, cum predictum decretum sonat in oppositum. Iterum distinccione VIII sub verbis Augustini super Johannem Omelia VI docetur quod non iure divino quod in scripturis inseritur sed iure humano defendit episcopus proprium dominium. Iterum beatus Bernhardus ubi supra tractans illam materiam usque ad fundamentum in ea: Esto, inquit, ut alia quacunque racione hec tibi vendices, sed non apostolico iure. Nec enim tibi dare quod non habuit potuit; quod habuit hoc dedit solicitudinem super ecclesias. Numquid dominacionem? Audi ipsum: Neque dominantes ait in clero sed forma facti gregis. Et ne dictum sola humilitate putes ne eciam veritate vox Domini est in evangelio: Reges gencium dominantur eorum etc. et infert: [p. 446] vos autem non sic. Planum est apostolis interdicitur dominatus; quomodo igitur tu tibi usurpare audes aut dominus apostolatum aut apostolicus dominatum. Planum ab utroque prohiberis. Si utrumque simul habere voles, perdes utrumque, alioquin non te exceptum de illorum numero putes de quibus queritur Dominus: Ipsi regnaverunt et non ex me, principes extiterunt et non cognovi eos. Iam si regnare sine Deo iuvat, habes gloriam sed non aput Deum; ac si interdictum tenemus audiamus edictum; qui maior est vestrum fiet sicut minor, et qui precessor est sicut qui ministrat; forma apostolica hec est: dominacio interdicitur, indicitur ministracio. Que et commendatur exemplo ipsius legislatoris qui secutus adiungit: Ego autem in medio vestrum sum tanquam qui ministrat.

[ENGLISH]

## ¶4 · 446.15–446.29

> [p. 446] Ecce plana sentencia de dominacione Christi et suorum sacerdotum, ut exposui capitulo XI huius quinti. Possunt enim dominari evangelice ex puro tytulo gracie ac elemosine gubernando, ministrando et mediocriter ac paupere ad vite necessaria assumendo. Et incredibile est quod tam sanctus, tam subtilis, tam devotus et tam insuspectus in hoc seminaret heresim vel errorem; tunc enim non tam canonice approbaretur eius beatitudo ab ecclesia, stante isto errore scripture sacre que foret heresis, quem non legitur revocasse. Docet autem decretum XXIV questione III Heresis quod aliter exponens scripturam sacram quam spiritus sanctus flagitat iuncta pertinacia est hereticus. Ideo est ludus puerilis scripturam ipsam ad votum exponere, ideo oportet exposicioni subtilium sanctorum credere.

[ENGLISH]

## ¶5 · 446.30–446.35

> [p. 446] Subtilitas autem huius sancti tam in theologia quam philosophia patet respicientibus eius libros in tantum quod omnes nos nedum iuriste sed theologi indigni et inydonei foremus nedum corrigere sed intelligere dicta sua. Ideo est michi verisimile ecclesiam non presumere hereticare eius sentenciam in hac parte.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 442: *suppellectilem,* (print = bt; suppellec- completes on next line, not seen) [SUB]
  - 444: *te* (print = bt) [SUB]
  - 444: *me,* (print = bt) [SUB]
  - 445: *Quod* (print = bt) [SUB]
  - 445: *infert:* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 442:
8. Cap. XXXIII. 19. Tn cap. XVIII Florum hic locus non
extat, scd ct in aliis capp. Florum non invenitur. 36. Cap. V

p. 443:
17. Cod.: elacione sovhistica. 18. Cod.: auditorie. 26. scnpture ;
sequituc.: nauci; quid sibi vclit hoc verbum haud apparet.
23. Johannes sc. Wyclif. 32. Non est articulus V sed VI.
Vide Opp. tom. X, pag. 480.

p. 444:
1. Cod.: dum crrant ; ib. Cod : defeclum dejiciant. n, 12. Cod.:
est in inicio cupiditas. 16, 17. di/igenter apcius. 18, 19, Rcctius :
llli velut cibi repudiantur, illa velut membra preciduntur. 19. Cod.:
valde membra.
8. St. Augustini Opp. tom. I, 184 (cap. XXIX). 11. Opp.
tom. VI, i3. 14. Opp. tom. II, bj. 20. In Matth. Hom. XX,
Opp. tom. VII, 261. 26. (Jt vkletur sec. Matth. VI, 2—4.
28. Opp. tom. U, 1 65.

p. 445:
6. De Considerationc II, cap. VI. 23. Dist. XCVI, cap. XIII
et X[V. 29. Cap. I, Quo iure. 32. Dc Considcrationc II,
cap. VI.

p. 446:
3. Cod.: aut apostolatus. 14. Cod.: medio patrum. 16. Cod.:
exposui a capitulo. 17. dominare. 25. Cod.: q. IV. 28. Cod.:
oportet non.
25. Cap. XXVII.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 442: clericus, presbiter vel dyaconus propter quamlibet causam intret curiam nec | ante civilem iudicem causam suam dicere presumat; | possidere propria seculari homini est medium, quia et | licet sibi propria possidere, et licet sibi nichil proprium possidere; monacho | autem quia possidere non licet, purum | malum est. | clericus extra Deum nichil habere potest quod si quicquam aliud habuerit preter Dominum, pars eius non erit Dominus; verbi gracia, si aurum vel argentum, si possessiones, si variam suppellec- ■J4. | votis sivc vocis.
p. 443: tiletrtj cum istis partibus Dominus non dignatur Jicri pars eius. | quando fui iunior, | Johannes confusus et ignarus idiota, | quod omnis pars est minor suo toto. Ille igitur cum Deo alias partes habet, cuius studium diminuitur circa ea que sunt Dei, dum intendit hiis que sunt mundi; sic autem non debent nec clerici nec episcopi proprium possidere,
p. 444: ut duni curant proprium, defectum faciant in hiis que pertinent ad cultum divinum. | est quod religiosus affectum suum totaliter abstrahat a rebus mundanis. | Minus le amat qui tecum aliquid amat quod non propter te amat. | nutrimentum caritatis est imminucio cupiditatis; | terrena diliguntur arcius adepta quam concupita; nam | unde iuvenis tristis discessit nisi quia magnas habebat divicias? Aliud est enim nolle incorporare que desunt ad iam incorporata divellere; illa enim velud extranea repudiantur, ista vehid membra prescinduntur. | apposicio diviciarum | maiorem accendit flammam et vehemencior fit cupido. | Si vis perfectus esse, vade el vende omnia: et da pauperibus et veni, sequere me. | quod facientes elemosinas corporales offerunt Deo sacrificium; sed simul offerentes se et sua offerunt holocaustum. | Non a ?ne, | sed a Deo respondetur eis? Si vis perfectus esse etc. | bonum est facultates cum dispensacione pauperibus erogare, melius est pro intencione sequendi Dominum omnia in simul donare | et absque solicitudine | egere cum Christo.
p. 445: papa, quid aliud tibi dimisit sanctus apostolus? Qiiod habeo, | hoc tibi do. Quod illud? Unum scio. Non est aurum nequc | argentum, cum ipse dicat: argentum et aurum non est michi. Si Jiabere contingat, utere non pro libitu sed pro tcmpore. Sic eris utens illis quasi non utens, ipsa quidem que non ad animi bonum spectant, nec bona sunt nec mala: usus tamen bonus, abusio mala, solicitudo peior, | questus turpior. | non iure dirino | iure humano defendit episcopus proprium dominium. | ut alia quacunque racione hec tibi vendices, sed non apostolico iure. Nec enim tibi dare quod non habuit | quod habuit hoc dedit solicitudinem super ecclesias. Numquid dominacionem? Audi ipsum: Neque dominantes ait in clero sed forma facti gregis. Et ne dictum sola humilitate putes ne eciam veritate vox Domini est in evangelio: Reges gencium dominantur eorum etc. et in- | dist. IX. | ad quos. | facti Gregorii.
p. 446: fert: vos autem non sic. Planum est apostolis interdicitur dominatus; quomodo igitur tu tibi usurpare audes aut dominus apostolatum aut apostolicus dominatum. Planum ab utroque prohiberis. Si utrumque simul habere voles, perdes utrumque, alioquin non te exceptum de illorum | putes de quibus queritur Dominus: Ipsi regna- | verunt et non ex me : principes extiterunt et non cognovi eos. Iam si regnare sine Deo iuvat, habes gloriam sed non aput Deum; ac si interdictum tenemus audiamus edictum; qui maior est vestrum fiet sicut minor, et qui | precessor est sicut qui ministrat; forma apostolica hec est: dominacio interdicitur, indicitur ministracio. Qiie et commendatur exemplo ipsius legislatoris quisecutusadiungit: Ego autem in medio vestrum sum tanquam qui ministrat. | Heresis quod aliter exponens 20 scripturam sacram quam spiritus sanctus flagitat iuncta pertinacia est hereticus.
```

---

## Chunk 21-g: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3b/wyc-civ-dom-3b-21-g.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3b-21-g
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3b
editor: Johann Loserth
year: 1904
pages: "446.36–450.7"
divisions: "cap. 21 (heading 'CAPITULUM VICESIMUM PRIMUM.' at 425.0); part 7 of 8, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against the two-scan vote; no Fordham)
witnesses: [decivilidominio04wycl, latinworks07wycl]
check: "996 words; 978 confirmed by the vote; 13 runs stood by rule (both witnesses garbled); 5 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks07wycl, leaves n91–n95 (printed p. = leaf + 355)"
status: draft
---

# *De civili dominio III*, chapter 21, part 7: [TITLE]

## ¶1 · 446.36–447.34

> [p. 446] Est tercio insuspectus, quia religiosus possessionatus scribens pape sui ordinis atque discipulo quem animaret ad dominandum civiliter, si crederet esse bonum; nec dicetur que dominacio interdicitur, nisi secularis que ex supposicione nominatur civilis. Unde quia iste sanctus [p. 447] scivit fucum sophisticum tactum superius de Jeremia constituto super gentes et regna, ideo subdit: Disce, inquit, tibi sarculo opus esse, non sceptro ut opus facias prophete. Et ille quidem non regnaturus ascendit sed extirpaturus. Et demonstrat consequenter illam sentenciam per hoc quod non licet clericum ascendere ad dignitatem ecclesiasticam, ut fiat inperfeccior quoad Deum, sed dominari sic seculariter est status inperfeccior quam status evangelice paupertatis, igitur non licet sibi a gradu monachatus ad talem ascendere. Illud, inquit, dico indignum tibi citra perfectum agere de tanta assumpta perfeccione, et evidencius est argumentum de fratribus ascendentibus ad papatus. Movent igitur exproprietarii post dignitatem adeptam (ut VI libro propono diffusius exponere) quod si quis remanet civilis proprietarius occupando beneficium de patrimonio carnali sub forma clerici, videtur michi quod nedum dimidius recidit, sed totus, ut nec sit civilis dominus nec clericus dum sic vivit. Patet ex dictis... capitulo huius quinti, nam fundans pauperes de bonis ecclesie tanquam ypocrita damnabilis non est pars populi nisi finaliter resipiscat et per consequens permanens nec clericus nec laicus sine ordine punietur. Si enim layos grece sit populus latine, solum illa persona et quelibet talis est laici, que est pars populi civiliter conversantis. Confirmatur enim: liceret homini dominari civiliter nisi posset cum statu habito ad quemcunque magnum gradum civilitatis ascendere et per consequens actus civiles in quibus incurreretur irregularitas exercere; sed hec repugnant statui clericali, ergo et civiliter dominari. Assumptum patet ex hoc quod iuxta principia policie quecunque pars populi cuius statui non repugnat minuta dominacio civilis, non repugnat quantumlibet maior per adquisicionem, adopcionem vel ad medium civile.

[ENGLISH]

## ¶2 · 447.35–449.2

> [p. 447] Idem est iudicium de toto et parte quoad repugnanciam status. Si igitur licet pape civiliter dominari in minimo, licet sibi regnare et imperare super quotlibet regna civiliter et per consequens bellare, homines suspendere, vel aliter occidere secundum omnem formam mortis civilis, et multo magis quemlibet magnum patronum reservare civiliter cum papatu. Quod autem predicti actus [p. 448] ex irregularitate sequente repugnant clericis, patet per quotlibet leges. Nam in veteri testamento David fuit prohibitus edificare templum Domino, quia vir sanguinum fuit, ut patet II Paralip. Cum igitur in novo testamento sacerdotes debent esse spiritualiores quia clerici non layci, et plus est edificare templum spirituale conficiendo corpus Christi quam templum materiale Salomonis, multo magis illicitum est sacerdoti illud officium. Unde in canone XXIII questione VIII ex multis conciliis sunt quotlibet decreta ad illud sonancia. Nam in concilio Tribueriensi statutum sic loquitur: Quicunque clericus aut in bello aut in rixa aut in ludis gentilium mortuus fuerit neque in oblacione neque in oracione pro eo postuletur, sed in manus incidat iudicis. Et sequitur ex concilio Tholetano: Clerici qui in quacunque faccione arma volentes sumpserint reperti, amisso ordinis sui gradu in monasterio perhenniter detrudantur. Et ex concilio Meldensi sequitur: Quicunque ex clero videntur esse arma militaria non sumant nec armati incedant sed professionis sue vocabulum religiosis moribus et religioso habitu prebeant. Quod si contempserint tanquam sacrorum canonum contemptores et ecclesiastice auctoritatis prophanatores proprii gradus amissione multentur, quia non possunt simul Deo et seculo militare. Item secundum Apostolum I. Thim. III, 3: Oportet episcopum esse non percussorem, igitur multo magis non hominis occisorem. Unde XXIII questione VIII ex concilio Tholetano sic scribitur: Hiis a quibus Domini sacramenta tractanda sunt iudicium sanguinis agitare non licet; et ideo magno opere talibus excessibus prohibendum est, ne indiscrete presumpcionis motibus agitati aut quod morte plectendum est sentencia propria iudicare presumant aut truncaciones quibuslibet personis per se inferant aut inferendas precipiant. Quod si quisquam horum immemor preceptorum aut in ecclesie sue famulis aut quibuslibet personis tale aliquid fecerit, concessi ordinis honore privetur et loco, sub perpetuo quoque dampnacionis teneatur ergastulo religatus. Item omnes sacerdotes Christi et specialiter episcopi debent observare Christi consilia de paciendo iniurias, cum debent esse proximi imitatores Christi, qui secundum beati Petri testimonium cum pateretur [p. 449] non comminabatur; ergo non debent esse executores severissime cause civilis, que est hominem occidere.

[ENGLISH]

## ¶3 · 449.3–449.23

> [p. 449] Unde XXIII, questione VIII in principio, sic dicitur: De episcopis vero vel de quibuslibet clericis, quod nec sua auctoritate nec auctoritate Romani pontificis arma arripere valeant, facile probatur. Cum enim Petrus qui primus apostolorum a Domino fuerat electus materialem gladium exerceret, ut magistrum a Judeorum iniuria defensaret, audivit: Converte gladium tuum in vaginam, omnis enim qui gladium acceperit gladio peribit, ac si aperte diceretur ei: actenus tibi et tuis successoribus inimicos Dei gladio corporali licuit persequi, deinceps in exemplum paciencie gladium tuum actenus concessum in vaginam converte et spiritualem tuum gladium quod est verbum Dei in mactacione veteris vite exerce; omnis enim preter illum, vel auctoritate eius, qui legittima potestate utitur, qui, ut ait Apostolus, non sine causa gladium portat, cui et omnis anima subiecta esse debet: omnis, inquam, qui preter auctoritatem huius gladium acceperit gladio peribit. Item Ambrosius: Arma episcopi lacrime et oraciones. Item Apostolus: Non vosmet ipsos defendentes, carissimi, quamvis omnibus generaliter dicatur, specialiter tamen prelatis dictum intelligitur.

[ENGLISH]

## ¶4 · 449.24–449.26

> [p. 449] Quotlibet sunt talia dicta sanctorum et raciones, ut patet capitulo XVII et ultimo IV libri huius, que confirmant istam sentenciam.

[ENGLISH]

## ¶5 · 449.27–450.3

> [p. 449] Sed in excusacionem peccati fingitur triplex glosa, prima quod non per se sed per ministros pugnant clerici; unde XXIII, questione VIII, Quicunque post predicta decreta allegata sic scribitur: Hiis itaque respondetur: Sacerdotes propria manu arma arripere non debent, sed alios ad arripiendum ad oppressorum defensionem, ad inimicorum Dei oppugnacionem eis licet hortari. Et probat hoc per leges multiplices. Quod si addatur sentencia dicta XVIII quarti huius, quod nemo in causa propria sed in pure causa Dei debet sic pugnare, quin pocius omnia temporalia mundi relinquere et specialiter clericus [p. 450] qui non debet civiliter dominari nec debet procreare nec consulere ad bellandum, tunc foret sensus clarior, ut et diffuse exponitur in ultimo IV huius.

[ENGLISH]

## ¶6 · 450.4–450.7

> [p. 450] Secundo dicitur quod opus debellandi inimicos ecclesie est meritorium in causa Dei, quare ergo non est licitum sacerdoti, specialiter cum leges humane auctorisant episcopos vel abbates licite suspendere fures?

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 446: *ad* (print = bt) [SUB]
  - 448: *Quod* (print = bt) [SUB]
  - 448: *Quod* (print = bt) [SUB]
  - 448: *cum pateretur* (print = bt; pa- completes on next line, not seen) [SUB]
  - 450: *vel* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 446:
3. Cod.: aut apostolatus. 14. Cod.: medio patrum. 16. Cod.:
exposui a capitulo. 17. dominare. 25. Cod.: q. IV. 28. Cod.:
oportet non.
25. Cap. XXVII.

p. 447:
19, 20. fundans ; lege fraudans. 26. Cod.: licet. 3i. Cod.: quem-

p. 448:
9. Dccrcti sccunda pars, causa XXIII, q. VIII, cap. IV.
14. Cap. V. 17. Cap. VI. 26. Cap. XXX. 40. I. Pclri II, 23.

p. 449:
1. Cod.: exactores; corr. in marg. 8. Cod.: exercere. 11. Cod.:
diceret. 14. Cod. : convertere. 27. triplex (sic). Recte: duplex.
3. Gratianus ad q. VIII. 9. Matth. XXVI, 52. 17. Rom.
XIII, 4. 20. Ep. contra Auxentium. 21. Rom. XII, 19.
25. De Civili Dominio II, pag. 233, 258. 3o. Gratianus ad
cap. VI. Quicunque. 35. De Givili Dominio II, pag. 267.
De Civili Dominio. III. ,Q

p. 450:
5. Cod. : et causa. 11. Cod.: occasione. 18. Cod.: possidet.
20. Cod.: dixerit. 24. Cod. : possunt. 33. Cod.: ad eius diccionem.
11. Hugo de St. Victore De Sacr. lib. II, p. II, c. VII, p. 419.
27. I. c. pag. 420.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 446: fert: vos autem non sic. Planum est apostolis interdicitur dominatus; quomodo igitur tu tibi usurpare audes aut dominus apostolatum aut apostolicus dominatum. Planum ab utroque prohiberis. Si utrumque simul habere voles, perdes utrumque, alioquin non te exceptum de illorum | putes de quibus queritur Dominus: Ipsi regna- | verunt et non ex me : principes extiterunt et non cognovi eos. Iam si regnare sine Deo iuvat, habes gloriam sed non aput Deum; ac si interdictum tenemus audiamus edictum; qui maior est vestrum fiet sicut minor, et qui | precessor est sicut qui ministrat; forma apostolica hec est: dominacio interdicitur, indicitur ministracio. Qiie et commendatur exemplo ipsius legislatoris quisecutusadiungit: Ego autem in medio vestrum sum tanquam qui ministrat. | Heresis quod aliter exponens 20 scripturam sacram quam spiritus sanctus flagitat iuncta pertinacia est hereticus.
p. 447: tibi sarculo opus esse, non sceptro ut opus facias prophete. Et ille quidem non regnaturus ascendit sed | dico indignum tibi citra perfectum agere de tanta assumpta perfeccione, et evidencius est argumentum de fratribus ascendentibus ad papatus.
p. 448: vir sanguhuun fuit, | Quicunque clericus aut in bello aut | in rixa aut 111 ludis gentilium mortuus fuerit neque in oblacione neque in oracione pro eo postuletur, sed in manus incidat iudicis. | Clerici qui in quacunque faccione arma volentes sumpserint | reperti, amisso ordinis sui gradu in monasterio perhenniter detrudantur. | Qiiicunque ex clero videntur esse arma militaria non sumant nec armati incedant sed professionis sue vocabulum religiosis moribus et religioso habitu prebeant. Qiiod si con- | tempserint tanquam sacrorum canonum contemptores et ecclesiastice auctoritatis prophanatores proprii gradus amissione multentur, quia non possunt simul Deo et seculo militare. | Oportet episcopum esse non percussorem, | Hiis a quibus Domini sacramenta tractanda sunt iudicium sanguinis agitare non licet; et ideo magno opere talibus excessibus prohibendum est y ne indiscrete presumpcionis motibus agitati aut quod | morte plectendum est sentencia propria iudicare presumant aut truncaciones quibuslibet personis per se inferant aut inferendas precipiant. Qiiod si quisquam horum immemor preceptorum aut in ecclesie sue famulis aut quibuslibet personis tale aliquid fecerit. concessi ordinis \ Jionore pri- | vetur et loco, sub perpetuo quoque dampnacionis teneatur ergastulo religatus. | cmn pa-
p. 449: teretur non comminabatur; | De episcopis vero vel de quibuslibet clericis, quod nec | sua auctoritate nec auctoritate Romani pontijicis arma arripere valeant, facile probatur. Cum enim Petrus qui primus apostolorum a Domino fuerat electus materialem gladium exerceret, ut magistrum a Judeorum iniuria defensaret, audivit: Converte gladium tuum in vaginam, | omnis enim qui gladium acceperit gladio peribit, ac si aperte diceretur ei: actenus tibi et tuis successoribus inimicos Dei gladio corporali licuit persequi, deinceps in exemplum paciencie gladium tuum actenus concessum in vaginam converte et spiritualem tuum gladium quod est | verbum Dei in mactacione veteris vite exerce; omnis enim preter illum, vel auctoritate eius, qui legittima potestate | utitur, qui f ut ait Apostolus, non sine causa | gladium portat, cui et omnis anima subiecta esse debet: omnis, inquam, qui preter auctoritatem huius gladium acceperit | gladio peribit. Item Ambrosius: Arma episcopi lacrime et oraciones. Item Apostolus: Non vosmet ipsos defendentes, carissimij quamvis omnibus generaliter dicatur, specialiter tamen prelatis dictum intelligitur. | Hiis itaque respondetur: | Sacerdotes propria manu arma arripere non debent, sed | alios ad arripiendum ad oppressorum defensionem, ad bQ G ^s ]y inimicorum Dei oppugnacionem eis licet hortari. | nemo in causa propria sed in pure causa Dei debet sic pugnare,
p. 450: De temporalibus, | que possident prelati, quedam ecclesiis Christi | devocione fidelium concessa sunt possidenda, salvo tamen | iure terrene potestatis. Si enim racionabile est et bonum | quod Deus noster pacis amator est et nichil inordinatum | approbare potest vera iusticia: spiritualis potestas non ideo praesidet ut terrene potestati preiudicet, sicut ipsa terrena potestas quod spirituali debetur nunquam sine culpa usurpat; | quod principes terreni in terrenis possessionibus quas in subiectis vel sine subiectis possident aliquando concedunt ecclesie solam utilitatem, aliquando | et utilitatem et potestatem; utilitatem sine potestate con- | cedunt, quando fructum possessionis ad usum ecclesie transferre discernunt; sed potestatem iusticie exercende in ipsa possessione ad eius iurisdiccionem transire non permittunt, aliquando et utilitatem et potestatem simul tribuunt. Ubi tamen diligenter attendendum quod ecclesia | licet fructum terrene possessionis in usum accipiat, potestatem tamen exercende iusticie per ecclesiasticas personas aut iudicia secularia exercere non potest, potest tamen ministros habere laycas personas per quas iura ac iudicia
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **21-d** (pp. 435–439): p. 435 *civilis*; p. 435 *civile*; p. 435 *Officiis:*; p. 435 *Vᵗⁱ*; p. 436 *clericus*; p. 436 *precipue*; p. 436 *inperfecto*; p. 436 *seculo.*; p. 437 *sacerdocium*; p. 437 *populo fuerant*; p. 437 *Exodus*; p. 437 *ut*; p. 437 *capitulo*; p. 437 *libri*; p. 437 *prerogativa*; p. 437 *secundum*; p. 437 *Cuius*; p. 438 *duplicem*; p. 438 *precipue,*; p. 439 *obicitur theologice*; p. 439 *Romanum*; p. 439 *processu*
- **21-e** (pp. 439–442): p. 439 *obicitur theologice*; p. 439 *Romanum*; p. 439 *processu*; p. 440 *Cum*; p. 440 *equivocacionem*; p. 440 *laicis,*; p. 440 *Christi*; p. 440 *illicitis clericis,*; p. 440 *Neque*; p. 440 *negancium*; p. 440 *clericos*; p. 440 *videtur*; p. 441 *civiliter, clerici*; p. 441 *evangelice,*; p. 441 *Quia*; p. 442 *fallor)*; p. 442 *inveniet*; p. 442 *huius...V.*
- **21-f** (pp. 442–446): p. 442 *fallor)*; p. 442 *inveniet*; p. 442 *huius...V.*; p. 443 *fieri*; p. 443 *clericus*; p. 443 *loquendi*; p. 443 *Christi,*; p. 444 *dum*; p. 444 *velud*; p. 444 *21:*; p. 444 *et*; p. 445 *et*; p. 445 *de*; p. 445 *usque*; p. 445 *Romanum*; p. 445 *neque*; p. 445 *habere*; p. 445 *tempore.*; p. 445 *faciendo*; p. 445 *Silvestri*; p. 445 *recepit*; p. 445 *divino*; p. 446 *Que*; p. 446 *interdicitur,*
- **21-g** (pp. 446–450): p. 446 *Que*; p. 446 *interdicitur,*; p. 447 *Deum,*; p. 448 *clericis,*; p. 448 *sanguinum*; p. 448 *Cum*; p. 448 *illicitum*; p. 448 *in*; p. 448 *Quicunque*; p. 448 *est,*; p. 448 *honore*; p. 449 *pontificis*; p. 449 *qui,*; p. 449 *carissimi,*
