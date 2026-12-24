# Translation brief: civ-dom-3b 25-d–25-f

You translate these 3 chunk(s) of Wyclif's *Tractatus de civili dominio, liber tercius* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-3b/wyc-civ-dom-3b-25-d.md chunks/civ-dom-3b/wyc-civ-dom-3b-25-e.md chunks/civ-dom-3b/wyc-civ-dom-3b-25-f.md` once and fix what it reports.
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
   Wave 36 (21-d–21-g): *mors civilis* stays civil death (the row) also where the civil power inflicts it, with a C note — not CONTEXTUAL · *multare* of loss of rank = mulct (the fine sense stays for money) · 441.22 *Bernhardus* on testaments = Bernard of Parma, the canonist (ledger to confirm) · supplies ours 440.6 [not], 447.26 [not], 443 [his portion]; 450.2 *procurare* (ours) · 440.33 MS *Nicolao IV* followed · Rom. 12:19 per the 06-a ruling · full list in GLOSSARY.
   Wave 37 (21-h–22-b): 456.27 MS *volo* followed against the print's *ergo* (matches Augustine; ours, T) · 455.6 *II capitulo huius* read as XX (*Si episcopus* is quoted at 421.13; note, ledger to confirm) · 449.27 *triplex glosa* leans to the editor's *duplex* (no third gloss follows; noted, not emended) · *mahemium* mayhem · *patrocinium* patronage · full list in GLOSSARY.
   Wave 38 (22-c–22-e): 470.23 MS *in sanis* followed (who that is not mad; print *insons* gives no sense) · 470.37 *sompnum* = summoner (Loserth: *citatorem*, ME *sompnour*), not the *sompnus* row · *orator* bedesman; *elemosinarius orator* almsman bedesman (C note) · 465.7 editor's *falsam* adopted; 464.24 *ablacionis*, 467.14–15 Gregory's *adhuc*/*accendens* (ours, T) · 468.8 print misprint *tn* = *in* · full list in GLOSSARY.
   Wave 39 (22-f–23-a): emendations ours accepted: 476.25 *sub divo* in the open air (the two feedings), 483.34 *perceptum* · *exclaustrales / inclaustrari* · *famulus / famula* · *summus pontifex* (Abiathar) highest pontiff · *peccatum veniale / mortale* venial / mortal sin · 486.24 *Allegans …* taken as Wyclif's words, not an incipit · full list in GLOSSARY.
   Wave 40 (23-b–23-d): emendations ours accepted: 489.7 *deserit*, 491.30 *in India* (against *in Anglia*; cf. tome 1 *Indie* 143.35), 495 *decurtatum*, 500 *exornandas*; 492.3 editor's *preciosorum* · *abieccio temporalium* casting away of temporal goods · *nuncupative* so called · *corona* crown (the tonsure) · *attendere ab* beware of · *pseudodoctor* · stops at 497, 499 are the print's (editor's punctuation, kept) · full list in GLOSSARY.
   Wave 41 (23-e–23-g): *solitudo* = solitude also inside Hos. 2:14 and Job 39:6 where the argument turns on the word (G note against Douay wilderness, as the penetrate ruling) · *usus sensibilis* sensible use; *insensibilis* imperceptible (their rows) · 505.11 *quid*, 510.19 *preferendus*, 511.39 *notior* (ours); supplies 508.14, 509.34 · 506.21 MS doubling dropped by the editor, print stands · full list in GLOSSARY.
   Wave 42 (24-a–24-c): emendations ours accepted: 520.6 *dissuasa* for *diffusa* (Lincoln's pair *prohibitum / dissuasum*, as Wyclif states it 522.38), 518.28 Augustine's *disceptacio*, 520.39 *antecedens*, 518.36 *se curiosus* (print one word; Latin kept, T) · *prohibitum / dissuasum* forbidden / dissuaded · *inpenitencia finalis* final impenitence · *peccatum in Spiritum Sanctum* sin against the Holy Spirit · *malum pene / culpe* evil of penalty / of fault · 514.1 *ignominie* (*ignorancie*?) left to the ledger against Augustine · full list in GLOSSARY.
   Wave 43 (24-d–24-g): *languor inercie* (Bernard) = inertness, kept apart from *accidia* sloth and *pigricia* idleness (the *inercia* row's ineptitude stays elsewhere) · *transgressio* against *prevaricacio* (Bernard's pair) = breach / transgression · 536.8 *presbiterorum* → five [psalms] (ours; ledger to confirm against De cons. D. 5 c. 24) · 527.1 *Enchiridion III* for Luke 3 (print, note) · 535 *Christis* print misprint, kept · bt 530.4 *aliquo* joined · full list in GLOSSARY.
   Wave 44 (24-h–24-j): *ociositas* idling (apart from *ocium* leisure) · *simplicitas* singleness · *oculus nequam* the evil eye · *ignorancia crassa et supina* gross and supine ignorance · *mora* abiding (anger, as the Euch. row) · *pro semper obligans* binding for always · *studium / industria* of set purpose / on purpose · 542.34–35 editor's *facere* supplied · full list in GLOSSARY.
   Wave 45 (24-k–24-n): *dignitas* = worthiness where it is the noun of *dignum est* (the worthiness of punishment), untagged; dignity of office elsewhere; *condignitas* keeps its row · *decor* (vindicte, universi) = beauty · 557.11 Cod. *convenit* and 558.13 *severitatem* accepted (ours) · Rom. 12:19 Douay Revenge kept (G note) · full list in GLOSSARY.
   Wave 46 (25-a–25-c): emendations ours accepted: 564.13 *delecionem* the blotting out (print and MS *dileccionem*), 565.1 *migraret* (an accident does not pass from subject to subject) · *peccatum originale* original sin · *culpa* fault · *delictum* offence · *flagicium* shameful deed · *vicium* vice · *subiectari* have its subject in · *pena essencialis* essential penalty · print kept at 569.4 and 573.12 (MS in notes) · full list in GLOSSARY.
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

## Glossary (the 1219 rows these chunks use; the full file is GLOSSARY.md)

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
| sponsa / sponsus | bride / bridegroom | |
| corpus Christi misticum | the mystical body of Christ | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | Ruled 2026-09-28 (4 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. Ruled 2026-10-01 (≈22 sites in *De ecclesia*; first *Eccl.* 10.12). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| placitare | plead at law | Ruled 2026-10-02 (85.8). |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. Ruled 2026-10-02 (89.27, 90.7). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| exempcio | exemption | Ruled 2026-10-02 (*Eccl.* 9). |
| hostia; hostia consecrata | host; consecrated host | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.22). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| cultores accidencium / signorum | worshippers of accidents / of signs | Wyclif's name for the defenders of the accident without a subject. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 6.15, prol-c 10.2). |
| claritas (of the glorified body) | clarity | The dowry of the glorified body (with agility, subtlety, impassibility); not "brightness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| baptiste signorum | baptizers of the signs | Not "Baptists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.29). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| pena talionis | penalty of retaliation | The accuser's penalty in canon law. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 156.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 177.3–9). |
| suscepcio (sacramenti) | receiving | Of the sacrament; kept apart from *accepcio* "reception" and from *suscepcio* of the nature "taking-up". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 179.20–23). |

## B. Lordship, law, office

| Latin | English | Note |
|---|---|---|
| dominium | **lordship** | Not "dominion". Titles: *De civili dominio* → *On Civil Lordship*; *De dominio divino* → *On Divine Lordship*. |
| dominus; dominari | lord; to exercise lordship / to lord it | Pick by context (neutral vs. pejorative) and note the pejorative. |
| dominium civile / naturale / evangelicum | civil / natural / evangelical lordship | |
| regnum | kingdom | Every sense: the political state as well as the kingdom of God and scripture's kingdoms. Not "realm". Wilson, Ruled 2026-09-28 (27 sites). |
| dominacio | exercise of lordship | Kept apart from *dominium*. Ruled 2026-09-28 (6 sites). |
| ordinacio; ordinancia | ordinance; of the sacrament, ordination | Two senses by referent (not CONTEXTUAL): the sacrament (*clericorum ordinacio*, *Dial.* 50.21) is "ordination"; everywhere else "ordinance". Ruled 2026-09-28 (22 sites). Third referent, the logician's arrangement of terms in a proposition (*Incarn.* 49.10): "ordering", with a **C** note; ruled 2026-10-22 (coordinator, delegated). |
| magnates | magnates | Ruled 2026-09-28. |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| citare; citacio | to cite; citation | Summons to a church court. Ruled 2026-09-28 (coordinator, delegated) (12 sites). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 4.2). |
| redditus elemosinarii | revenues of alms | As *redditus* "revenues" (§C *proventus* row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 3.22). |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| humidum radicale / fluens | radical / flowing moisture | The physicians' terms. Ruled 2026-10-02 (75.19). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| insolubilia | insolubles | The logicians' paradoxes of self-reference. Ruled 2026-10-02 (*Eccl.* 175.11). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| rebellio penalis | penal rebellion | The flesh's rebellion as the penalty of sin (Rom 7); a C note at first use. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| clarivisio | clear vision | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| nomina transcendencia | transcendent names | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| rapina / furtum / latrocinium; predo / fur / latro | robbery / theft / brigandage; robber / thief / robber | The three kinds of taking, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| caritas obiectiva / subiectiva | objective / subjective charity | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| esse essenciale | essential being | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| accidia | sloth | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| sompnus / sompnium | sleep / dream | Kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ex equo | on equal terms | Wyclif defines the qualifier at 127.31 ff.; one rendering needed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum creatum | created divine law | against the law eternal in God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| lex caritatis | the law of charity | recurring; no row yet. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| signanter | pointedly | as earlier chunks; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dux (exercitus) | general | the pope as general of the church militant. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). Ruled 2026-09-28 (3 sites). |
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). Ruled 2026-09-28 (11 sites). |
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
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| descripcio | definition | Not "description" (T. p. 363). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). Ruled 2026-09-28 (*Dial.* 4.15). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| reditus | revenue(s) | Ruled 2026-09-28 (23 sites). Exception: *Dial.* 18 (ch. 9 n5), *reditus* = the clergy's "return" (to wealth), on *revertatur* 15.9 / *redire* 15.21; the note gives "revenue" as the alternative. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| influxus / influere | inflow / flow in | The head's inflow of grace into the members; not "influence" (which renders *influencia*). Ruled 2026-10-02 (33–34). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. Ruled 2026-10-02 (60.18). |
| penaliter | in hardship | The adverb of *penalitas*. Ruled 2026-10-02 (76.29, 76.34). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. Ruled 2026-10-02 (146.11). |
| ingratitudo | ingratitude | Toward a person. Ruled 2026-10-02 (156.8). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| indispensabilis | not to be dispensed | Ruled 2026-10-02. |
| ociatores | men of leisure | Ruled 2026-10-02 (201.27). |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| incommunicans / incommunicantes (*nature*) | that do not communicate (with one another) | None predicated of, or shared with, another (Godhead, body, soul). Not "incommunicable": keep the participle. Ruled 2026-10-22 (Wilson; *Incarn.* 1.4). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). Ruled 2026-10-22 (Wilson; *Incarn.* 5.15). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| moderni doctores / moderniores doctores | the modern doctors / the more modern doctors | Ockham and the *moderni*, usually unnamed. Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.1). |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). Ruled 2026-10-22 (Wilson; *Incarn.* 7.1) as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| copulative (adv.) | conjunctively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 9.23). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| nedum | not only | "Let alone" where the sense is a fortiori. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21, 24). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| immediate | without intermediary | The scholastic sense, ⛔ not "at once". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30.30). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 31). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| unio | union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 39). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| diccio (logical) | word | A single term in a proposition. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.3). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| communicacio ydiomatum | communication of idioms | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.1). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| denominativum | denominative | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.30). |
| Doctor Subtilis | the Subtle Doctor | Scotus. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.24). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| forma totalitatis | form of totality | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.7). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| carneus / carnalis | fleshy / carnal | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.21). |
| moderniores loquentes | the more modern speakers | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 59.21). |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 60.13). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| insolubilitas | inextricability | As *insolubiliter*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.23). |
| Donum | the Gift | The Holy Spirit. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.21). |
| passionatus | subject to passion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| passibilis | passible | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.12). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| predicacio synecdochica | synecdochic predication | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.27). |
| paranymphus | paranymph | The bridegroom's friend (Gabriel). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 93.3). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 107, 116). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| exclusiva | the exclusive [proposition] | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 116–117). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| denominacio respectiva | relational naming | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.17). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| exemplaria / exemplata | exemplars / things exemplified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.6). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| complexio | complexion | The mixture of qualities. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137–138). |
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
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| negacio (constituent of the person) | negation | The moderns' account: a person = nature + negation of dependence. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161–162). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.25). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| doctores signorum | the doctors of signs | The logicians who reason from terms, not things. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.26). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| accidens absolutum | absolute accident | Quantity and quality, against relative accidents. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| posicio anime | the laying-down of the soul | John 10:17–18; not the logical *posicio* "position", C note. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 183.3). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| peticio (principii) / petitur | begging [of the question] / is begged | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.23). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.1). |
| transsubstanciacio | transubstantiation | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.10). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| habitudo relativa | relative respect | The "respect" sense of the CONTEXTUAL *habitudo* row. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.19). |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 197.1–7). |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 196.18). |
| partes proporcionales | proportional parts | The halving division of a continuum. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 194.24). |
| multiplicacio dimensionalis | dimensional multiplication | One body in several places by its dimensions. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.6). |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.14). |
| proporcio racionalis | rational proportion | The mathematical ratio. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 207.7). |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.5). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| incommunicabilis existencia | incommunicable existence | Richard of St Victor's definition of person. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.11). |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 221.20). |
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 225.6). |
| temperancia (of a complexion) | temperance | The medical balance of qualities; with *complexio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 226.16). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| negacio preposita toti | a negation placed before the whole | The negation governing a whole proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 103.21). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| infirmitas (of Christ's flesh) | weakness | Ruled 2026-10-22 (Wilson; *Incarn.* 5.31–6.11). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 1.4–2.5, review b1). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| predicacio ydemptica / tropica | identical / tropical predication | The treatise's key pair; *tropica* kept apart from *figurative*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.21). |
| accidens sine subiecto | accident without a subject | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.19). |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.21). |
| substancia | substance | Beside *substancia prima / secunda*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.14). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| incompetens; incompetencia | unfitting; unfittingness | Not "incompetent". Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 5.17, 5.26). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.16). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| loyca (of speaking about the sacrament) | logic | The manner of speaking, as against the teaching (*sentencia*); the argument of ch. 2 turns on it. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 38.28, 47). |
| describere | define | The verb of *descripcio* "definition". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.9). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| elicere | elicit | Of an act of will or judgement. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 44.5). |
| anichilacio; anichilare | annihilation; annihilate | The key term of ch. 3. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 03-a passim). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| informacio; informare | informing; inform | Of a form in its subject; not "information". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.13). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.1). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| essencialiter | essentially | A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.32). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| actuacio | actuation | Of a form actuating matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.25). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| insolidus | unsolid | Of the modern doctors' fantasy. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 143.20). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| ponderacio | weighing | Beside *ponderositas* "heaviness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.17). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.4). |
| sensus tropicus | tropical meaning | As *sensus* (of words) "meaning". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 217.22). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| predicatum infinitum / finitum | infinite / finite predicate | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 235.29). |
| immediatus; immediacio | immediate; immediacy | With nothing between; the adjective and noun of *immediate* "without intermediary". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 240.14, 247.6). |
| infinicies | infinitely many times | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 237.10). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.9–10). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 257–258). |
| creancia | creating | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 256.18). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| sub divo | in the open air | The refrain of cap. 21. Ruled 2026-09-28 (10 sites). |
| affectare | to desire | Kept apart from *affeccio*, affection. Ruled 2026-09-28 (3 sites). |
| ingratus | displeasing (to God) | *Ingratus deo*: unpleasing to God. "Ungrateful" only where a person is ungrateful to someone. Ruled 2026-09-28 (5 sites). |
| racio vitalis / raciones vitales | living reason / living reasons | God's eternal reasons as living, against dead money; kept apart from raciones exemplares / seminales. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| inpertinens | irrelevant | recurring in the argument on succession and dignity. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| iustificacio impii pro munere | the justifying of the wicked for a gift | Isa. 5:23; iustificare here is to declare the guilty just, against the ruled bring to justice. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| reatus (ultimati supplicii) | liability (to the last punishment) | follows the ruled reatus pene, liability to punishment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| connexio (amoris) | attachment | the bond of the affections, not the ruled logical conditional. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| primi gradus fructus | first degrees of fruits (first-fruits) | the annates; C note, print possibly corrupt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| multatus | the one fined | participle of the ruled multacio, fine. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| lis, litium (licium) | lawsuits | genitive plural spelled licium; kept apart from the ruled licium thread (wave 13). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| munus a manu / a ministerio aligena | a gift from the hand / a gift from a foreign service | Gregory's kinds of simoniacal gift; ledger L28b-2. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filii imitatorii | imitating sons | the adjective beside the ruled filii imitacionis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| ex traduce | by descent | transmission from parent to child. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| mancipium / mancipare | bondman / consign as a bondman | the civil servant as property, kept apart from the ruled servus (servant) and servitus (servitude). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| manumittere | manumit | the release of a servant; legal term kept. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| accidens respectivum | relative accident | right, merit, sin as relative accidents identical in number by time, matter, or both; beside the ruled accidens absolutum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| baptismus fluminis | baptism of the river | water baptism as figure; kept apart from the ruled baptismus flaminis (baptism of the Spirit). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| ingenuitas / ingenuus | freeborn dignity / freeborn | the dignity of free birth, kept apart from nobilitas (nobility) and generositas (high birth). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| filii populi | sons of the people | children born out of wedlock in English law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| penalis (of a penalty) / penalia (noun) | penal / penal measures | the ruled row (hard, of hardship) does not fit excommunicacionem penalem or penalia sunt stringenda; CONTEXTUAL penal / hard wanted (38-a 277.17 penalem nuditatem kept as. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| mancipacio | consignment as bondmen | the noun of the ruled mancipare; Christ's law as bondage. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| virtus regitiva / custodia regitiva | ruling power / ruling custody | the king as the heart of the body politic; virtus by its power row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| temperamentum | temper | the physicians' pair with discrasia (distemper). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| invidia (fraterna) | ill-will | set against caritas fraterna as its opposite; not envy, which narrows it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). CONTEXTUAL (stage 9): the vice of 1 Cor 13:4 (Douay "envieth"), as in *Civ. dom.* I chs. 15–16 → envy; the hostility of ch. 40 → ill-will. |
| sacrilegium | sacrilege | violare sacrum, kept beside the ruled sacer. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| monicio | admonition | the triple monition before excommunication. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| media allectiva / exactiva | alluring / exacting means | exactiva tied to the exaccio row (exacting). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| correptor | reprover | agent noun of corripere (reprove); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| descriptive | by definition | adverb of descripcio (row: definition); tagged with descripcio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| inpeccabilitas | impeccability | noun of inpeccabilis (unable to sin); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ostensive | ostensively | by direct demonstration; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| mediamen | means | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ternarius | threesome | beside quaternarius (the four). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ex certa sciencia | of certain knowledge | papal formula; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| occidui (nos) | we westerners | the Latin church against the Greeks. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| completivus | completive | the law of Christ completive of all laws. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| pene addicio | consignment to a penalty | the addicio row (consignment) extended from servitude to penalty; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| potestas informis | unformed power | after fides informis; power without lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| conneccio (of offices) | conjunction | the joining of clerical and lay office in one man; the rows connexio attachment and conditional do not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| vir duplex | a double man | the prelate with order and without virtue; kept literal for the play on dupliciter. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| parvipensio | slighting | making little of (the dignity of the order). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| pugnatores | fighters | the second estate in the closing sentence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| paranimphus | paranymph | John at the cross, the bridegroom's friend. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| inficere (inficiunt, inficiant) | infect | kept apart from the ruled inficiari (deny). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| sacrilegus | sacrilegious | beside the ruled sacrilegium. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| versibilia (bona) | movable | temporal goods movable against adiacencia, goods attached by civil title; B visibilia. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| sciencie lucrative | the lucrative sciences | the two laws against theology; recurs in Wyclif. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| signare (logical) | designate | naming the subject of an argument. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| prolificus | begetter | the objection's list of low trades; one who produces offspring. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| libertas contradiccionis | liberty of contradiction | the freedom to do or not, which increases merit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| gradus (of office) | rank | the degree of a prelate, kept apart from gradus (of belief). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| inpropriare (improperare) | reproach | the abbot's reproach of seculars' ignorance. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| apostasia monastica | monastic apostasy | founded on the monk's vow, Wyclif's charge. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| dormicio | sleeping | kept apart from the ruled sompnus sleep, as the passage alternates them. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| animus (of a sentence) | intention | the third of ex causa, ex ordine, ex animo; kept apart from mind and will. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| presentacio / presentare | presentation / present | to a benefice. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| primi fructus | first fruits | annates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| lex armorum | law of arms | the customs of war; Wyclif's three laws from scripture. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gracia ambasiandi | by grace of an embassy | foreign envoys as lieges while in the land. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| armonia politica | politic harmony | adjective beside the ruled politici. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| conventiculum | conventicle | the houses of the orders; not pejorative here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| porisma luciferinum | Luciferian porism | the friars' principle that a community is not punished for one member's sin. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| deus mixtus | a mixed god | the curialists' claim for the pope, turned by Wyclif. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| lex papalis | the papal law | set against the law of Christ as a third law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| incarceracio | imprisonment | the subject of the chapter's close; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| penaliter (of a killing) | penal(ly) | the penaliter row (in hardship) does not fit penaliter fratres occisio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| consilium reputacionis cum formidine | a counsel of estimation with misgiving | counsel resting on opinion, built from the reputacio and formido rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| in neutris | in neutral things | things neither commanded nor forbidden by God. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| emplastrum (stercorum) | plaster (of dung) | temporal goods as a dressing for the wound of sin. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| scola Cristi | the school of Christ | suffering wrongs as Christ's lesson; recurs. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| incomunicabilis (of the excommunicate) | one not to be communicated with | Matt. 18:17; communion sense, not the unshareable row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| bellum / bellare | war / wage war | kept apart from gwerra / gwerrare make war and pugna fight; Job 40:27 Douay battle inside the verse. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| contestacio | attestation | the bishops' confession turned into witness to the world. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| precepta neutra | neutral precepts | under the in neutris row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| professio | profession | the vow of an order, recurring through the book. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| obligacio (of an order) | obligation | what distinguishes the orders in species. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| comitiva | company | the honest company an alleged apostate keeps. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| libertas merendi | liberty of meriting | what the vow of obedience takes away. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| excusacio | excuse | the friars' three excuses for silence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| demonium meridianum; spiritus meridianus | the noonday devil; the noonday spirit | Ps. 90:6 (Douay). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| insolubile (singular) | an insoluble | tagged under the insolubilia row; the row could list the singular. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| sciencia experimentalis | experimental science | the editor ties it to the charge of sorcery. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| typus / antitypus (tipus, antitipa) | type / antitype | Damascene's terms, kept as words. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| denominacio principalissima | the most principal naming | under the denominacio row; the bread remains, named chiefly from the body. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subieccio | subjection | Peter's subjection against Porphyry's subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| accidentari | be subject to accidents | the verb beside the accidentatus row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pulsio / traccio / veccio / vertigo | pushing / pulling / carrying / whirling | Aristotle's four kinds of motion by another. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| incarcerati in claustro | imprisoned in the cloister | beside claustrales, of doctors bound by human traditions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| corporaliter motiva | bodily moving | sense doubtful (moving the senses bodily?); a ruling would fix it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| ecclesie extere | foreign churches | presumably the alien priories (note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| oracio dominica | the Lord's prayer | fixed phrase. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| status exproprietarius | the propertyless state | under the exproprietarii row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| oracionaliter | as a sentence | beside nominaliter: cecitas a name, cecum esse a sentence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| rima (rime doctorum) | chinks | the doctors' weak places, palliantur; rhymes possible (C note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| separabilitas | separability | of an accident from its subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| per se notum | known of itself | under the per-se row; the self-evident principle. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| materiatum | what is made of matter | the effect of the material cause. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| descensivus | descending | tending downward, of a heavy body. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| oppositum in adiecto | an opposite in the adjunct | the qualifier contradicting what it qualifies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| Christianismus | Christendom | the whole body of Christian peoples. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| plurificacio | plurification | one thing made many. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| virtus regitiva (sangwinis) | ruling power | beside iusticia regitiva ruling justice. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| generacio signorum | the generation of signs | the sect of the signs (16-a: generacio signa querencium, the generation of those who seek signs). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| sacrificium | sacrifice | beside sacramentum (hoc sacrificium sive sacramentum); intransitive in Fulgentius. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| paritas | parity | sufficient parity between Paul's collections and alms to the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| novitas (privata) | novelty | the founders' and Peter's private novelties. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| incomposite | incompositely | the sacrament without composition, pure nothing. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| obediencia ficta | feigned obedience | the obediences vowed in the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| carnales (noun) | the carnal men | the objectors; tagged under the carneus / carnalis row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| innuitivus (peticio) | by intimation | adjective of the ruled innuitive; tagged at that row. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| abbas (Christ) | abbot | Christ as first abbot, from Abba (Rom. 8:15). Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| firmarius | farmer | one who holds land at farm, among those who owe human debts. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| correccio ab extrinseco | correction from outside | kept apart from correpcio (reproof) under the corripere row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| mediocritas | the mean | the canons' character, between austerity and superfluity; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| viri Belial | men of Belial | the opposite degrees to the sons of God; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| connexio virtutum | the connection of the virtues | the scholastic doctrine; neither connexio row (logical conditional; attachment of the affections) fits. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| correpcio triplex | threefold reproof | Matt. 18:15–17. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| mors vie | the death of the way | bodily death, by the via row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| opus supererogacionis | a work of supererogation | by the supererogacio row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| regimina palliata | cloaked regimens | physician's regimen; regimen keeps its row (rule) elsewhere. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| actus neutri | neutral acts | under the neutra / in neutris rows; tagged neutra. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| status innocencie | the state of innocence | recurring; untagged. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| passio (civilis vel proprietaria terrenorum) | passion | attachment to earthly goods; neither passio row (being-acted-on, suffering) fits. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| diversorium | inn (Douay guest chamber inside Luke 22:11) | Wyclif derives it from diversa bona communitatis. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| natus in utero | born in the womb | Wyclif's phrase for Christ before his birth. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| elongari / elongacio | be removed / removal | distance from the state of innocence and from the heavenly life. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| dispositiva commutacio | a disposing exchange | Comestor; obscure, Latin doubt. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| status viandi | the state of wayfaring | beside status vie and viantes; the state of those on the way. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| carencia (temporalium, civilis dominii) | lack | the bare lack that is not evangelical poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| persecucio (divini consilii) | pursuing | following a counsel through; the persecucio row (persecution) would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| cupiditas (sequendi Dominum) | desire | Bede's good sense; a vice row cupidity would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| sciencie subalterne (theologie) | sciences subaltern to theology | the sciences that serve theology. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| equivocaciones paupertatum | equivocations of poverties | plural kept: the senses of the word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| natura ditabilis | a nature that can be enriched | FitzRalph's definition of poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| ius utendi (civile) | right of using | kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| status ingenuus | the freeborn state | tagged under ingenuus. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| anima inside Luke 14:26 and John 12:25 | soul (Douay life, in the G note) | Augustine's exposition to Laetus that follows turns on the soul. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| incomposibilis | incompossible | the consummate happiness cannot stand with riches. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| cilliba | table | Varro's word for a dining table; the contrast of Abraham's meal with Pharaoh's butlers and bakers (C note). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| signans (pro significato) | the thing signifying | beside the ruled significatum significate and signum / signatum. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| fomes peccati | the tinder of sin | the standard scholastic term for the inclination left by original sin. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| pronitas (peccandi) | proneness (to sin) | the ground of the infant's venial defect. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| instinctus | instinct | special promptings of those who hold primacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| forma subiectalis | the subject's form | set against forma accidentalis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| summus modus | the supreme mode | Augustine; the pun with ad modum respicit wants one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| defecare | refine | charity cleared of its dregs in purgatory. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| fide iubere | stand surety | no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| clarius | left in Latin | unknown word, so the MS (the editor); a coordinator ruling wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| lex politica | the politic law | adjective of the politici row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| gentilitas (gentilitatis dominium) | paganism | row applied; flag whether the gentiles' world is better than paganism here. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| ingratus (of God) | ungracious | Deus ingratus et inprovidus; the ingratus row (displeasing to God) cannot stand with God as subject; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| pena talionis | pain of retaliation | the pledge in a disputed proof; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| elongacio (equivoca) | removal | tagged under elongari / elongacio; the Trinity removed from the created totality. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| voluntas exproprietaria | propertyless will | Augustine's will to give up the church's estates; tagged under exproprietarii. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| media dotacio | a middle endowment | the editor's mediam (MS meam): between no endowment and civil endowment. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| pro nitente ad temporalia | for one straining after temporal goods | so printed; the editor queries prompte. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| militaris feodus | a knight's fee | among the dominia (barony, county, duchy, kingdom, empire); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| philosophia politica | politic philosophy | beside politici politic men. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| rite (adverb) | duly | Wyclif argues from each rite in the Institutes; beside ritus rite. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| philosophi morales | the moral philosophers | here the civil jurists. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| litera impetrata (ab ordinato) | a letter obtained (by an ordained man) | impetrare has its row; the letter itself (a papal letter of provision) has none. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| opinio veridica | a truthful opinion | veridicus has the row truth-teller (a person); of an opinion, truthful. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| recepcio (celestis, evangelica, civilis) | receiving | the pair of dacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| persecucio / persequi (of a lawsuit) | pursuit / pursue | legal sense; the persecucio row gives persecution and (of a counsel) pursuing. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| placitum | plea, pleading | the noun beside the placitare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| offendiculum | stumbling block | Douay stumblingblock at 1 Cor. 8:9; Douay hindrance kept inside 1 Cor. 9:12. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| contradiccio / repugnancia | contradiction / repugnance | Aristotle's definition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| in figura (stare opposite / contrarie) | in the figure | the square of opposition. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| translacio (dominii) | transfer | the translacio row is sacramental (transferring). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| in peculium | as a peculiar possession | Christ's acquisition of mankind by a new mode of having. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| superplenissime | more than most fully | FitzRalph's argument against new lordship in God. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| iusticia commutativa / distributiva | commutative / distributive justice | the Aristotelian pair; iusticia stays justice. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| contractus | contract | the agreement joining two givings. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| correlarie | correlatively | adverb from correlarium; sense obscure here. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| status medius clericalis | the middle clerical state | between innocence and blessedness. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| precium | price | the price of buying and of redemption. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| cessio | yielding up | the giving up of a thing in exchange. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| functorie (for perfunctorie) | perfunctorily | so printed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| inconvictus | unsettled | not brought to rest; the classical sense unconvicted does not fit. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| emissarii | stallions | horses kept for breeding (equi emissarii). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| locacio | letting | the noun of the locare row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| proporciones testamentorum | the portions of testaments | the shares left by will. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pro modo | for the present | modo, now; not by measure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pars actrix | the plaintiff party | the party suing in the founder's case. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| spondere | pledge | the act of the surety (spondet satisfaccionem); kept apart from pignus pledge only by context: propose pledge (verb) beside the fideiussio row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| extravagantes | extravagants | John XXII's constitutions outside the collections. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| magistratus | magistrates | Augustine's two laws. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| hostia (pro peccato) | victim | not the eucharistic host row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| placencia (divina) | the divine pleasure | the implied condition si Deo placuerit of every vow. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| futuricio | being future | the pair of the pretericio row (being past). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| simplex usus facti | the simple use of fact | Exiit's term for the friars' use without right; to keep apart from usus simplex (339.33), Wyclif's simple use of the just. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| actus neuter (between eating and drinking) | neutral act | a part of eating or drinking that is neither; tag under neutra if the actus neutri row is to cover it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| per reduplicativam legem | by a reduplicative law | the non ut papa sed ut frater reduplication; beside the reduplicative row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| proprietas ministrandi et gubernandi | ownership of ministering and governing | tagged under proprietas; cf. proprietas usus / ministerii. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| actus reflexi | reflexive acts | comparing oneself with others. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| substancia operis viciosi | the substance of a vicious work | the act God approves apart from the sin. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| datum (divinum) | gift | God's gift against the potentate's approval. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| furtum civile / dyabolicum | civil / devilish theft | Wyclif's distinction answering the sixth argument. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| natura infecta | infected nature | fallen nature, from which polity is brought in. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| potestas exortativa | exhortative power | against coactive power. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| perfeccio regalia | regal perfection | Christ's kingly perfection, beside the regalia row (regality). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| proprietas usus ac ministerii | ownership of use and of ministry | Wyclif's sense of the apostles' ownership, under the proprietas row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| separabilia | separable things | goods that can be parted from their holder. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| tradicio sathane | delivering to Satan | 1 Cor. 5:5; kept apart from the tradicio rows (appointment, handing-on, traditions). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| nomine procuratorio | in the name of stewards | beside procuratorie as stewards. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| reatus (consimilis) | liability | the reatus pene row extended to the bare noun (a like liability). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| luxuria | lechery | set against avaricia throughout ¶¶6–9. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| avaricia | avarice (Douay covetousness inside scripture) | one word outside the verses. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| primi fructus | first fruits | annates; the payment refused for an undue end. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| indisponere | indispose | civil lordship unfits the cleric for the offices of Jer. 1:10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| liber vite | the book of life | the first sense of sacred scripture. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| gentilis curiositas | pagan curiosity | beside the gentilitas row (paganism). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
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
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| scolasticus | the schoolman | untagged; recurs as a type. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| mors civilis (as execution) | civil death | the row's civil death, here death inflicted by the civil power; flag whether the row should be CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| infirmacio / incarceracio | sickness / imprisonment | the two accidental bodily harms; incarceracio has its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| inpertinens (nobis) | does not belong to us | the irrelevant row does not fit forgiveness that is God's. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| grato animo | with a pleasing mind | keeps gratus pleasing through the gracior / gratitudo family. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| apostemare | fester (over) | the verb of the apostema row (abscess). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| discoliter | frowardly | adverb beside the discolisare row (turn froward). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| omnivolens | all-willing | beside omnipotens, omnisciens. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| milites sive comites | knights or companions | Bede's thegns and gesiths; milites by its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| procerus (corpore) | tall of body | from Bede's young nobles. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| potencia indebilitabilis | a power that cannot be weakened | Aristotle, De anima III. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| cultus (clericorum) | bearing | beside vestis and habitus; not the cultus Dei row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| vita socialis | the social life | set against the solitary life; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| conventuales | conventuals | against exclaustrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| communitas (bonorum) | community | the twofold community of the church's goods. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| inperticio / inpertiri | imparting / impart | the distribution of goods. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| venialitas | veniality | abstract beside peccatum veniale. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| potencie assensitive | the powers of assent | print confirmed on the plate; editor's margin inward assent. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| filius predestinacionis | son of predestination | beside filius adopcionis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| malum pene / malum culpe | evil of penalty / evil of fault | scholastic pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| proporcio maioris inequalitatis | proportion of greater inequality | mathematicians' term, under proporcio racionalis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| verbum ociosum / ocium | idle word / idleness | Matt. 12:36 and Bernard's play on ocium. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| racio venie | the ground of forgiveness | by the racio meriti row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| conneccio (Gregory, of the wicked) | union | the conneccio row (of offices, conjunction) does not fit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia crassa et supina | crass and supine ignorance | the schools' affected ignorance; Wyclif plays on fat and on one's back. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| mora (in ira) | abiding | the mora row (Euch.) applied to dwelling in anger; confirm the extension. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia disposicionis / actualis apprehensionis | ignorance of disposition / of actual apprehension | the philosophers' pair, habit against act. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| invidia (capital sin) | envy | the CONTEXTUAL row's envy sense among the seven capital sins; C note given. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| miserator | pitier | kept apart from misericors merciful for the miser / misericors / miserator play. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| gravedo (peccati) | gravity | with gravis graver; of a person (24-m 558.37) weightier, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| remissibilitas | remissibility | against perpetuitas. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| peccatum culpe | sin of fault | the sin as fault against the penalty (cf. malum culpe). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| gratificare (ad denarium) | favour (make pleasing) | the householder does not favour the idlers with the penny; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| originaliter | originally | the adverb of peccatum originale. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| vicium | vice | the habit, set apart from peccatum the act. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| privacio | privation | scholastic term; carencia stays lack. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| ens loycum | a being of logic | a being of reason; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| subiectari | have its subject (in) | the verb of subiectum. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| ex traduce / traducere | by transmission / transmit | the passing of justice or sin from the parent. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| pena essencialis | essential penalty | beside beatitudo essencialis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| convertibilitas | convertibility | against priority quoad causam. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. Ruled 2026-09-28 (coordinator, delegated). |
| indebitare se | to make oneself a debtor | Sense doubtful; C note (*Dial.* 85.15). Ruled 2026-09-28 (coordinator, delegated). |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). Ruled 2026-09-28 (coordinator, delegated). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| laude digni | worthy of praise | (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| indispositus; (se) indisponere | unfit; to make (oneself) unfit | "indisposed" (now "unwell"). Ruled 2026-09-28 (8 sites). |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | Ruled 2026-09-28 (*prevaricacio* 2026-10-08, *Pot. pape* 155.10). *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| penalitas | hardship | "penalty". Ruled 2026-09-28. |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. Ruled 2026-10-02 (*Eccl.* 14). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| dii subterranei | gods beneath the earth | Ruled 2026-10-02 (*Eccl.* 15, 357.30). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| potencia absoluta | absolute power | Ruled 2026-10-02 (*Eccl.* 16, 375). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| denominacio; denominare | naming; to name | The argument turns on it. Ruled 2026-10-02 (*Eccl.* 17, 391.17, 398.2). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. Ruled 2026-10-02 (*Eccl.* 17, 403.25). |
| habitus fidei | habit of faith | Ruled 2026-10-02 (*Eccl.* 17, 407–408). |
| pars quantitativa | quantitative part | Ruled 2026-10-02 (*Eccl.* 17, 406–407). |
| ecclesia nuncupativa | the church in name only | Ruled 2026-10-02 (*Eccl.* 17, 408.27). |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). Ruled 2026-10-02 (*Eccl.* 18, 415–416). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| unum per accidens | one by accident | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| persona successiva | successive person | Ruled 2026-10-02 (*Eccl.* 17, 414.1). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| equivoce | equivocally | Ruled 2026-10-02 (*Eccl.* 19, 444; as in 05-a, 06-b, 06-f). |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". Ruled 2026-10-02 (*Eccl.* 19, 445). |
| gracia gratificans | grace that makes pleasing | Ruled 2026-10-02 (*Eccl.* 18, 441.8). |
| responsalis | the respondent | Ruled 2026-10-02 (*Eccl.* 19, 445.24). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| indisposicio | unfitness | Noun of *indispositus*. Ruled 2026-10-02 (*Eccl.* 19). |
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
| signaculum | seal | Ruled 2026-10-02 (*Eccl.* 21, 500.21). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pars integralis | integral part | Ruled 2026-10-02 (*Eccl.* 21, 514.15). |
| res sacramenti | reality of the sacrament | Ruled 2026-10-02 (*Eccl.* 21, 511.8). |
| gracie gratis date | graces freely given | Kept apart from *gracia gratificans*. Ruled 2026-10-02 (*Eccl.* 21, 512.13). |
| baptismus flaminis | baptism of the Spirit | Ruled 2026-10-02 (*Eccl.* 21, 514.24). |
| incompossibilis | incompossible | Beside *compossibilis*. Ruled 2026-10-02 (*Eccl.* 22, 522.1). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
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
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| premium accidentale | accidental reward | Ruled 2026-10-02 (*Eccl.* 23, 565.6). |
| venia | forgiveness | Kept apart from *condonacio* "pardon". Ruled 2026-10-02 (*Eccl.* 23, 573.4). |
| casus calculatorii | calculatory cases | Ruled 2026-10-02 (*Eccl.* 23, 574.32). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). Ruled 2026-10-02 (*Eccl.* 23). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". Ruled 2026-10-07 (*Pot. pape* 29.26). |
| Ardmacanus; dominus Ardmacanus | Armachanus; the lord of Armagh | Richard FitzRalph. The bare name stays "Armachanus" (as in *De ecclesia*); with *dominus* "the lord of Armagh" (card). Ruled 2026-10-07. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which. Ruled 2026-10-07 (*Pot. pape* 41.21); qualified 2026-10-12 (close-out R1).|
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| criminosus | criminous man | Ruled 2026-10-07 (*Pot. pape* 06-c). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| correpcio fraterna | fraternal correction | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-i). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| generalis attornatus | general attorney | Legal term (a proctor with general powers). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 140.10). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| influencia (celestis) | (celestial) influence | Astrological sense. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 172.1). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| connexio | conditional (proposition) | Logic: the "if … then" proposition. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 189.1). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| eleccio passiva / activa | passive / active election | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 254.31). |
| equivocacio | equivocation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.1). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 265.20). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-c, 11-d). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| cultus Dei | worship of God | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-d). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| penalis (hard) | hard, of hardship | Beside *penalitas*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 280.20). |
| demereri | to demerit | Ruled 2026-10-02 (*Eccl.* 23). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| correptibilis | open to reproof | Beside *corripere* "reprove". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 301.3). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 328.18). |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). Ruled 2026-10-12 (coordinator, delegated). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| gravandi | those to be charged | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 360.24). |
| indiffinite | without fixed bounds | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.3). |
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
| suadere | make the case | To persuade, not to prove. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.2). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| insolubiliter | inextricably | Kept apart from *insolubilia* "insolubles". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 404). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.14). |
| fingere (a miracle) | feign | "imagine". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.14). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| ineptus | inept | Kept apart from *indispositus* "unfit". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 188.28). |
| rima | chink | Wyclif's figure for a loophole. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.21). |
| cilba; cilliba | board | Loserth's *rectius*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 231.30). |
| inpeccabilis | unable to sin | The pair of *peccabilis*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 276.17). |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 284.17). |
| vertibilis | turnable | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291.6). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| doctor decretorum | doctor of decrees | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.12). |
| absolvere; absolucio | absolve; absolution | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 337.22). |
| obiectus (noun) | objection | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.28). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 340.1–25). |
| reditus (a coming back) | return | Apart from the *reditus* "revenue(s)" row. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.29). |
| exemplari | be modelled | Beside *exemplaria / exemplata*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.15). |
| cessio (quoad locum) | giving-way | The noun of *cedere* "give way". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.20). |
| infecte (loquendo) | imperfectly | C *logice* in another hand. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 51.27). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 25-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3b/wyc-civ-dom-3b-25-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3b-25-d
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3b
editor: Johann Loserth
year: 1904
pages: "574.1–578.29"
divisions: "cap. 25 (heading 'CAPITULUM VICESIMUM QUINTUM.' at 562.0); part 4 of 11, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against the two-scan vote; no Fordham)
witnesses: [decivilidominio04wycl, latinworks07wycl]
check: "1518 words; 1487 confirmed by the vote; 29 runs stood by rule (both witnesses garbled); 2 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks07wycl, leaves n219–n223 (printed p. = leaf + 355)"
status: draft
---

# *De civili dominio III*, chapter 25, part 4: [TITLE]

## ¶1 · 574.1–576.4

> [p. 574] Ex quibus patet quod primo deceptus fuerat intelligencia; et sic vere dicunt philosophi quod omnis malus ignorans. Sed est dare in homine ignoranciam negacionis in qua non est peccatum formaliter, et ignoranciam affectatam; primo sequitur ex natura creature intellectualis, qua Deus ordinavit tam angelum quam hominem in principio plurima ignorare, ut vel sic innitendo prime sapiencie usque ad summum in ipsa proficiat; quando igitur animus ociatur a colendo Deo, quando debuit in sapiencia profuisse ignorancia sequens ex illa omissione dicitur ignorancia affectata. Illa autem ignorancia culpabilis inseparabiliter consequitur ad peccatum. Et patet (ut sentenciat Augustinus I De Libero Arbitrio) quod omne malum culpe processit a natura bona et inculpabili ignorancia naturali et sic non habet per se causam efficientem sed deficientem, ut dicit Augustinus. Unde querenti que fuit causa primi peccati, dicitur quod primus angelus malus, quia Joh.... dicit Veritas, quod mendax est et pater eius; et si queritur quare pocius pro illo instanti quam antea dicitur quod quia ille vult tunc primo apostatare. Unde creditur quod Veritas in verbis istis innuit nobis quod causa prima illius mali sit natura creata bona, et reciproce illud peccatum facit naturam malam; et sic non est dare Deum malum ut sic sompniaverant Manichei sed naturam creatam bonam in qua sit de facto ex se; et sic dico non est causa illius mali, licet causa inter causam illius mali, quia causacio peccati est extra ordinem causandi qui potest Deo competere; nec sequitur: si Deus causat penam peccati et bonum quod convertitur, inde sequitur quod causat illud peccatum, quia tunc causaret illud quoad suum deesse quod Lyncolniensis vocat esse principium peccati et penas ac profectus convertibiliter ex peccato sequentes dicit placere Deo; et sic peccata secundum suum esse secundum; et iuxta illud esse est verum ipsa esse et per consequens bonum utile ac Deo placitum; et tamen Deus non est causa eorum, quia causare rei fertur super suum esse primum, sed velle fertur indifferenter super esse primum vel esse secundum. Unde Deus vult consequenciam in signo et [p. 575] suo signato esse bonam et vult antecedens et consequens converti et esse, et tamen non vult primum illius antecedentis, ut patet de ista consequencia: Petrus peccat, ergo punitur; Deus enim vult peccatum Petri quod est antecedens sed non vult Petrum peccare, licet velit peccatum suum esse et informare, quia quoad esse secundum, et sic hec proposicio: Deus vult peccatum Petri est equivoca ad istum sensum: Deus vult quod Petrum peccare sit bonum. Primus sensus est falsus, quia aliter Deus necessitaret totum corpus dyaboli ad peccandum et ordinaret eternaliter ut totus dyabolus sic peccaret, qui in quantum sic peccat non facit contra Dei beneplacitum vel preceptum, cum tunc preciperet et vellet contradiccionem; et sic de multis aliis inconvenientibus que reduxi contra opinionem quam videtur Doctorem Profundum debere. Secundus autem sensus est verus, cum Deus eternaliter ordinat omne peccatum proficere et sic esse; nec aliter posset hominem permittere peccare, nisi placuerit sibi peccatum esse, ymmo non foret verum vel a Deo cognitum quod quis peccat, nisi peccatum haberet esse secundum quod est proficere a Deo ordinatum eternaliter atque placens. Unde vani sunt casus quibus ponitur quod peccatum servetur in esse suo, primo quod est deficere sine esse suo, secundo quod est proficere, quia esse illud non est esse, sed peccatum esset et non esset, prevaleret eciam contra Deum. Unde logici contendunt circa dictum domini Lyncolniensis de esse primo peccati. Videtur enim quod non sit esse sed deesse et sic illud quod vocatur esse secundum peccati foret eius esse primum. Et iterum videtur utile fore peccatum deesse sive deficere. Tales sunt multi obiectus incertantes tam scolastice quam moraliter, quia materia peccati est magis insolubilis inter omnes. Dicitur igitur quod esset equivocum primum esse et deesse peccati; et sic illud primum esse peccati non est esse, sed deesse sive deficere, et ita est unum esse prius ante profectum peccati, de quo sine contradiccione conceditur quod est non esse; et sic deesse vel deficere peccati potest intelligi transitive ut est peccatum vel subiectum deficere vel a subiecto ordinem deesse, vel potest proposicio [p. 576] asserta intelligi transitive ut dicat subiecto deesse vel deficere peccatum, quod fit quando subiectum caret peccato; et sic ad utrumque sensum est utile peccatum deesse sive deficere.

[ENGLISH]

## ¶2 · 576.5–576.30

> [p. 576] Sed licet sit utile quod quis peccet, tamen Deus non vult nec facit quod peccet sed facit illud expediens quod inde sequitur, et sic nec Deus nec raciones exemplares in Deo causant peccatum, cum nullas habeat; nec videtur quod veritates eterne ut futuricio peccati, possibilitas loyca ad peccandum et alie veritates consimiles causant peccatum, cum Deus non requirit ipsas ut homo peccet, sed bene causat cum Deo esse secundum peccati. Verum tamen natura culpabilis et omnia eius accidencia que inficit, ut pronitas ad peccandum, peccabilitas et similia fuerunt causa peccati non Deus, quia tunc posset licenciare hominem ad peccandum et beatificare eum quia peccavit. Mereri quidem potest homo in serviendo Deo et eius beneplacitum adimplendo. Dimissis autem istis dicitur utrumque parentem gravasse peccatum in hoc quod culpam suam nitebatur in Deum retorquere, quia Deus creavit eos liberos et potentes ad resistendum peccato cuilibet et temptacioni cuilibet ad hoc facto; non enim necessitat Deus hominem ad peccandum nec voluit quod serviret sibi secundum racionem qua peccat, licet voluit quod peccando serviret sibi paciendo quod debuit et peccanti atque ecclesie prodessendo. Oportet enim omnem hominem servire Deo vel agendo vel paciendo quod debet sed non in quantum peccat, licet eo ipso quo peccat secundum racionem aliam servit Deo.

[ENGLISH]

## ¶3 · 576.31–577.29

> [p. 576] Sed quarto ulterius dubitatur, quis fiat primus actus peccati in quo Adam vel Eva peccaverat; ab actibus enim sumuntur species peccatorum, et videtur sapientem dicere Eccli. X, 15 quod sit actus superbiendi: Inicium, inquit, peccati omnis est superbia, sed videtur Apostolum I. Thim. VI, 10 dicere quod sit cupiditas: Radix, inquit, cupiditas est omnium malorum. Verumtamen ante istos actus peccabiles est apostasia, que est a bono aversio, quam oportet fieri omissione Deo debite adherendi. Ideo Eccli. X, 14 prius dicitur inicium superbie hominis est apostatare a Deo; et ista vocatur pes superbie. Psalmo [p. 577] XXXV, 12 petitur: Non veniat michi pes superbie. Generaliter ergo loquendo, quicunque actus quo quis primo criminaliter averterit a bono incommutabili ad bonum commutabile, est primus actus quo peccat mortaliter; et omnis talis actus potest vocari actus superbie atque cupiditatis; actus superbie, quia illo actu supergreditur limites creature que (in quantum huiusmodi) debet Deo servire ante omnia et sibi subici, finaliter pro se ipso in quo deficit quicunque in servicio vel affeccione preponit bonum aliquod ante Deum; et omnis talis actus potest vocari inordinata cupiditas. Sic igitur quicunque actus, quem primi parentes elicuerant deficiendo culpabiliter ab adhesione Deo suo fuit primus actus quo peccarunt mortaliter. Patet ex dicto sepe exposito quod existens in peccato mortali quodcunque cum hoc fecerit peccat mortaliter, quod peccatum per Augustinum super Joh. Omelia XXVII: Omnibus, inquit, bonis Dei ut per singula currere longum sit, male utitur malus et si male utitur substancia actus et quolibet alio bono quod cum malicia morali habuerit, tunc male et culpabiliter facit eciam quantumcunque bonum de genere. Et eadem est sentencia Augustini super Psalmum CXLVI satis diffuse, ubi postremo sic loquitur: Si modum nature debitum inmoderacione voracitatis excedis et vinolencia te ingurgitas, quantaslibet laudes de lingua tua sonat, vita blasfemat. Et racio sua est, quia omnis homo tenetur laudare Deum in perfecta caritate a qua omnis criminosus in quantum talis deficit, ideo oportet defectum huiusmodi esse crimen.

[ENGLISH]

## ¶4 · 577.30–578.2

> [p. 577] Ex istis colligitur quod primi parentes primo peccaverant omni genere peccatorum; sicut enim est connexio virtutum, sic est connexio peccatorum. Ideo Jac. II, 10 dicitur: Qui offenderit in uno factus est omnium reus. Pro cuius declaracione suppono quod omnis virtus vel culpa sit originaliter in voluntate. Secundo suppono quod alia sit volucio confusa et inplicita, alia autem distincta et explicita, et patet tercio quod omnis criminosus est superbus, quia supergreditur limites suos per [p. 578] obedienciam Deo suo, et sic est invidus, quia nedum vult inordinate malum proximo sed eciam sibi ipsi.

[ENGLISH]

## ¶5 · 578.3–578.29

> [p. 578] Ex quibus sequitur quod inordinata volucio sapit saltem implicite iracundiam; accidiam oportet necessario inesse, cum pro tempore peccati negligit in divino servicio mancipari. Inordinata vero affeccio boni commutabilis inducit avariciam; pastus eciam quo anima ingurgitatur circa temporalium amorem causat gulam ad quam oportet spiritualem luxuriam cum hoste sponsi ecclesie comitari et sic primi parentes erant omni genere peccatorum irretiti. Nec oportet nos solicitare quis actus anime fuit in eis primo illicitus, sed satis est generaliter opinari quod fuit quidam inordinatus amor ad bonum commutabile, ut puta ad sciendum vel placendum homini contra Deum. Credo tamen quod uterque parens habuit obiectum aut quod errando cepit occasionem ad peccandum, et quod illud obiectum cum vicit racionem clariorem in illis quam iam est in nobis multo forcius quam posteri sunt temptati; verumtamen ante illam temptacionem quoad ocium culpabile fuit eis facillimum declinare. Ideo necesse fuit eos primo peccasse mortaliter, cum declinando a mandato dominico necesse fuit quod defecissent a gracia. Ex quibus sequitur quod necessitati erant se corrigere divina influencia. Deus enim est lux que ex se non potest occidere, sed necessario irradiat omnem hominem secundum sui capacitatem; homo igitur aversus a Deo necessario indisponitur ad recipiendum ab eo influencias quoad animum et consequenter quoad omnes alias potencias animales.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 576: *peccati in quo* (print = bt) [SUB]
  - 577: *10* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 574:
(none)

p. 575:
27. Cod.: logice. 34. esset. Cod.: csse. 35. primum csse (sic).
Cod.: p'ofim.

p. 576:
3g. Cod. : adherendo.

p. 577:
l5. Cod.: quicunque. 17. Omelia XXVII deest verbum. 3i. omni.
Cod.: cum. Vide pag. 578, I. 10.
17. Non est Omel. XXVII, sed comp. Ennar. in Psalm CIV
Opp. tom. IV, pag. 11 84 et Serm. XV, Opp. tom. V, pag. 87,
et in Psalm. CCCII. 23. Opp. tom. IV, pag. i638.
De Civili Dominio. III. 37

p. 578:
16. quod. Cod. : quo. 17. Hic locus corruptus esse videtur. 21. Cod.
declarare. 24. Cod.: se deest; ib. corrigere. Cod. : corrc. 3y. Cod.
indicta. 40. corpori. Cod.: corr* disposita.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 574: omnis malus | omne mahtm culpe processit a natura bona et inculpabili ignorancia naturali et sic non Jiabet per se 1 | causam efficientem sed deficientem, | mendax est et pater eius; | quoad; ad
p. 576: peccati omnis est superbia, | cupiditas est omnium malorum. | inicium superbie hominis est | apostatare a Deo;
p. 577: Non veniat michi pes superbie. | bonis Dei ut per singula currere longum sit, male utitur malus et si male utitur substancia actus et quolibet alio bono quod cum | malicia morali habuerit, tunc male et culpabiliter facit eciam quantumcunque bonum de genere. | Si modum nature debitum inmoderacione voracitatis excedis et vinolencia te ingur- | gitas, quantaslibet laudes de lingua tua sonat, vita blasfemat. | Qui offen derit in uno factus est omnium reus.
```

---

## Chunk 25-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3b/wyc-civ-dom-3b-25-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3b-25-e
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3b
editor: Johann Loserth
year: 1904
pages: "578.30–582.30"
divisions: "cap. 25 (heading 'CAPITULUM VICESIMUM QUINTUM.' at 562.0); part 5 of 11, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against the two-scan vote; no Fordham)
witnesses: [decivilidominio04wycl, latinworks07wycl]
check: "1227 words; 1215 confirmed by the vote; 9 runs stood by rule (both witnesses garbled); 3 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks07wycl, leaves n223–n227 (printed p. = leaf + 355)"
status: draft
---

# *De civili dominio III*, chapter 25, part 5: [TITLE]

## ¶1 · 578.30–579.36

> [p. 578] Ex quibus sequitur quod ob defectum regiminis corporis per animam secundum armonicam proposicionem quam Deus instituit necessitati sunt mori, et secundum carnem anime rebellare, nam discrasia proporcionis inducitur, secundum quam proporcionem partes corporis respicerent sese et celum ut in esse perpetuo servarentur, et lex nature dissolvitur, secundum quam corpus anime inpeccabiliter ministraret; et sic rebellio, fomes peccati, corrupcio nature vel quomodocunque aliter nominetur inducta est, racione cuius necesse est animam deficere a lege regiminis et potencia sibi data primarie ut corpori sic disposito necessario insit mortalitas, nam regnum [p. 579] corporis in statu immortalitatis dependebat a celesti influencia, ab anima et a corpore, cum acciones activorum recipiuntur in passivis secundum disposiciones eorum; cum igitur corpus ex rebellione ad animam frustratum est ab eius naturali regimine, patet quod necessario tam quoad corpus quam quoad animam sequitur in corpore perpetuo discrasia; aliter enim ageret utrumque in corpus tam continue quam egisset in statu innocencie racione varie disposicionis subiecti, sed tunc quomodo regulassent secundum remississimum gradum immortalitatis corporis; igitur oportet quod nunc regulent indisposicius quam tunc racione indisposicionis subiecti, et sic in via generacionis oportet propter variacionem tam agentis quam passivi quod indisposicius continue generentur semina et corpora filiorum; et sic ex rebellione corporis ad animam dissolvitur armonia secundum quam continue servierunt Domino inculpate; nec restat ab ista discrasia evasio nisi vel reducendo principia ad statum innocencie, faciendo quod sit defectus huiusmodi, vel secundo variando genus accionis nature, vel tercio creando unum novum hominem qui sit principium generis humani spiritualis per graciam; quod est eidem magis conveniens, quia tollere totum genus hominis cum lege agendi et procreandi instinctis non convenit auctori; et cum remanet remissibilitas peccati, necesse est sapienciam incarnari ut sit abbas generacionis spiritualis, ut patet alibi; et sic licet Christus nunquam infirmaretur vel moreretur ex inobediencia corporis ad animam, vel excessu alimenti aut eius carencia, tamen necesse fuit ipsum occidi; et creditur quod corpus eius ex dislocacione a paradiso, ubi susciperet influenciam plus congruam, ex suscepcione aure et cibarii disconvenientis susciperet discrasiam, sed quoad Deum et regimen anime habuit indefectibiliter, ut parentes in statu innocencie, regimen corporale et a regimine spirituali non posset deficere.

[ENGLISH]

## ¶2 · 579.37–581.2

> [p. 579] Quinto dubitatur si peccatum originale magis et minus suscipiat; et videtur quod sic. Nam ipsum peccatum est originalis defectus sed aliquis magis et alius minus deficit originaliter in moribus, igitur aliquod peccatum originale est reliquo inequale. Minor suadetur [p. 580] ex hoc, quod ille qui habet naturalia indisposiciora et plus elongatur a cultu quem in statu innocencie Deo persolveret, magis deficit in moribus, sed homo in pluribus a sua origine multipliciter variatur; licet enim homo non meretur actualiter pro primo instanti esse sui, tamen tam meretur quam demeretur a particulariter pro illo instanti; Christus enim tunc meruit propter aptitudinem unionis; et sic creditur de primis parentibus, licet non tunc elicuerint actum meritorium deliberativum; ille ergo qui habet maiorem ineptitudinem ex naturalibus in factis parencium ad promerendum, tunc videtur in hoc habere maiorem defectum. Confirmatur: Unus parens sufficit inducere talem defectum in prolem, ut patet de primis parentibus; nec precluditur sed aperitur via posteris ad inficiendum suas posteras proles, ergo quilibet talis adderet ad infeccionem prolis sue; peccata enim concurrencia non excludunt suas infecciones, sed promovent vel adaugent. Similiter, stat de Dei potencia absoluta prolem descendere ab infectis parentibus sine macula originalis peccati, ut patet de matre Domini, quam omnes dicunt Deum potuisse preservasse ab originali peccato, licet parentes proximi sint infecti. Sicut ergo Deus potuit simpliciter preservasse, sic potuit secundum plus vel minus preservasse a gravedine quod non fingeretur apcius quam secundum ineptitudinem contractam a parentibus; quia maior carnalis contagio magis inficeret. Et hoc foret patens eis qui dicunt peccatum originale esse fomitem peccati; similiter Augustinus Enchiridion XXXIV videtur movere hoc dubium, ubi primo ostendit quod in peccato primi hominis erant omnia genera peccatorum, scilicet superbia, sacrilegium, homicidium, fornicacio, furtum, avaricia et si quod aliud sit peccatum; parentum, inquit, peccatis parvulos obligari non solum primorum hominum sed eciam suorum de quibus ipsi nati sunt, non inprobabiliter dicitur. Illa quippe divina sentencia: Reddam peccata patrum in filios tenet eos utique, antequam per generacionem ad testamentum novum incipiant pertinere. Cum ergo peccata parentum traducta in filios non possunt [p. 581] dici in illis nisi originalia, videtur quod ex multitudine parentum sint originalia cumulata.

[ENGLISH]

## ¶3 · 581.3–581.7

> [p. 581] In oppositum sunt doctores multi et specialiter illi qui dicunt quod peccatum originale est pura privacio. Nam nec privacio nec negacio potest magis et minus suscipere, ut omnes qui carent vel non habent iusticiam, cum aliter foret medium inter contradicta.

[ENGLISH]

## ¶4 · 581.8–581.16

> [p. 581] Similiter, iuxta hanc viam sequeretur, quod genus humanum continue in processu peccaret gravius vel aliter quod proles posset naturaliter non peccare, ymmo nati de adulterio vel incestu propter maioritatem bonitatis complexionis parentum peccarunt minus graviter in sua origine, cum tam peccatum parentum et prolis videntur habere maiorem connexionem quam parentis complexio et prolis peccatum. Ex quo videtur, quod ubi est maior culpa in procreando, foret originalis culpa gravior in procreato.

[ENGLISH]

## ¶5 · 581.17–581.31

> [p. 581] Similiter, captis duobus infantibus qui nunquam addiderunt ad peccata originalia sic defunctis, videtur quod pariter punientur et per consequens eque graviter peccaverunt et per idem omnia originalia forent eque gravia. Nam nullum peccatum est grave nisi de quanto fuerit voluntarium; sed utrumque istorum peccatorum habet tantum de voluntario, ergo et tantum de gravedine pene. Nam omnino est extra potestatem prolis complexio vel peccatum parentum. Deus ergo qui non potest personas accipere differenter, non puniret pariter sibi ingratos dispariter, nec pariter sibi ingratos puniret tam dispariter; ad quid ergo crearet summe iustus et misericors animas tanquam creaturas suas ad tam differenter dampnandum, specialiter cum naturaliter diligunt Deum et nullam actualem ingratitudinem addiderunt?

[ENGLISH]

## ¶6 · 581.32–582.15

> [p. 581] In ista materia stat magna nominis variacio in diversitate opinionis de quantitate originalis peccati. Ideo supposita descripcione predicta, videtur michi probabile quod unum peccatum originale sit reliquo maius. Pro quo notandum quod primum peccatum hominis fuit sic voluntarium quod precessit peccatum nature, ut tota culpa redundet in creaturam, Deo manente inseparabiliter inculpato, et omne sequens peccatum hominis et ex infeccione nature necessitatum voluntarium dicitur, sicut opus hominis voluntarie inchoatum quantumcunque successerit dicitur voluntarium; quia aliter nullum opus [p. 582] extrinsecum fuerit voluntarium. Et patet eis qui noscunt quod aput Deum sunt omnia preterita vel futura presencia quomodo a voluntate inordinata primi hominis est omne peccatum originale voluntarium, quia illa voluntas que olym non est causat mediate hoc peccatum, et sic hoc peccatum est nunc voluntarium a voluntate que non nunc causat hoc peccatum, quia illa non nunc est sed prius pro suo tempore causat hoc peccatum et sic denominacio passiva nunc est a denominacione activa que olym desiit esse. Et cum peccatum nature sequitur totum genus peccatorum descendencium ab illo stipite, patet quomodo ex peccato nature et triplicis hostis suggestione necessitati sunt ad peccandum; necessitatem dico ex supposicione non absolutam tollentem libertatem arbitrii.

[ENGLISH]

## ¶7 · 582.16–582.30

> [p. 582] Ad primam instanciam negatur assumptum, cum peccatum sit defectus et non privacio; multa autem que includunt privacionem formaliter suscipiunt magis et minus, ut patet de parvitate et remissione, de tarditate et eis similibus; et sic est de defectibus vel peccatis. Aliter enim nullum peccatum foret reliquo maius, cum secundum hanc viam omne peccatum foret privacio, ut omne crimen foret carencia iusticie et, sicut omnes carentes iusticia vel gracia eque carent, sic omne peccatum mortale foret eque grave peccatum, sicut est eque grave mortale; mors enim non suscipit magis et minus, cum omnes mortui sunt eque mortui. Ideo loquendum est de peccato, ut dicit defectum in moribus, licet carencia virtutum vel non habere graciam consequatur vel precedat eternaliter.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 578: *a* (print = bt) [BT-ONLY]
  - 579: *infirmaretur* (print = bt) [SUB]
  - 581: *illi* (print = bt) [BT-ONLY]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 578:
16. quod. Cod. : quo. 17. Hic locus corruptus esse videtur. 21. Cod.
declarare. 24. Cod.: se deest; ib. corrigere. Cod. : corrc. 3y. Cod.
indicta. 40. corpori. Cod.: corr* disposita.

p. 579:
1. Cod.: immortaliter. 3. Cod. : possis. 7. Cod. : aget. q. Cod.:
tunc quo. 12. Cod. : et dic. 14. Cod. : passi. 32. Cod. : aure et cibari.

p. 580:
6. a particitlariter ita cod.: (a ptti ).
29. Opp. tom. I, 2, pag. i3; non cap. XXXIV sed XLIV,

p. 581:
39, 40. Cod.: hominis et dicitur voluntarium.

p. 582:
9. Cod.: a denominancia. 16. negaiur. Cod.: nature.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 580: peccatis parvulos obligari non solum primorum hominum sed eciam suorum de quibus ipsi nati sunt, non inprobabiliter | dicitnr. Illa | quippe divina sentencia: Reddam peccata | patrum in filios tenet eos utique, antequam per generacionem ad testamentum novum incipiant pertinere.
```

---

## Chunk 25-f: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3b/wyc-civ-dom-3b-25-f.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3b-25-f
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3b
editor: Johann Loserth
year: 1904
pages: "582.31–585.38"
divisions: "cap. 25 (heading 'CAPITULUM VICESIMUM QUINTUM.' at 562.0); part 6 of 11, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against the two-scan vote; no Fordham)
witnesses: [decivilidominio04wycl, latinworks07wycl]
check: "1028 words; 1011 confirmed by the vote; 14 runs stood by rule (both witnesses garbled); 3 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks07wycl, leaves n227–n230 (printed p. = leaf + 355)"
status: draft
---

# *De civili dominio III*, chapter 25, part 6: [TITLE]

## ¶1 · 582.31–583.3

> [p. 582] Ad secundum dicitur quod prima pars assumpti non sequitur, quia sicut sepe contingit filium esse maiorem et melius complexionatum parente proximo, sic et contingit quod sit corpore disposicior ad serviendum Deo et preveniente gracia de facto addat mentis diligenciam ad perfeccius serviendum; nam naturalis disposicio vel indisposicio non est per se sufficiens ad causandum meritum sive demeritum actuale, sed requiritur gracia et operacio, ad quam disposicio vel indisposicio nature facilitat vel difficultat, sed non per se necessitat; nec indisposicio pro primo instanti prolis per se necessitat ad maioritatem peccati originalis, sed cum hoc peccatum [p. 583] primi hominis quotlibet, cum habet disposicionem naturalem, secundum quam salvari poterit secundum libertatem arbitrii unus facilius et alius difficilius.

[ENGLISH]

## ¶2 · 583.4–583.18

> [p. 583] Ulterius concedendo quod licet proles post lapsum posset necessario non peccare, tamen necessitatur contingenter ad peccandum, cum iam sit indisposicio posita cum qua non stat quin nascamur filii ire. Sed disposicio alia posset inesse; ideo ut noverunt loyci, quamvis omne quod evenit necessario eveniet, omne tamen quod eveniet contingenter eveniet, quia posset non fore, et sic licet Deus posset eciam post lapsum reducere prolem ad temperamentum in natura et moribus, sicut in statu innocencie, hoc tamen foret supra naturam grande miraculum, sic quod discrasia parentum in natura nec in moribus absolute necessitat filium ad peccandum, ut patet Ezech. XXXIII. Utraque tamen parentum indisposicio sepe gravat peccatum originale in filio et continue est ac nobis incongruum que indisposicio magis gravat.

[ENGLISH]

## ¶3 · 583.19–583.30

> [p. 583] Ad tercium dicitur quod pro primo instanti producti ex traduce est peccatum originale minus vel maius secundum indisposicionem quintuplicem; et illud est peccatum levissimum in illo supposito, cui videtur michi continue superaddi alia peccata personalia, dum homo deficit continue a cultu quem in statu innocencie Deo impenderet; quando autem elicit actum vel opus inordinatum, tunc peccat actualiter; ideo non admittam casum hic positum nisi probatur michi, quia cum anima potest sub remissiori gradu perseverare in subiecto quam noviter copulari, difficile videtur quod homo solum hoc duret per instans.

[ENGLISH]

## ¶4 · 583.31–584.10

> [p. 583] Sed hoc dato dico quod uterque puniretur in genere suo mitissime et cum hoc unus in casu reliquo gravius; aliis autem prescitis superaddentes nova peccata instantanea oportet superaddere penas sensus, nemo quidem dampnabitur nisi pro peccato proprio quod hic fecit; nec sequitur per locum a simili quod omnia originalia forent eque gravia. Infantes igitur qui gravius peccarunt originaliter gravius punientur, non solum quia perpetuo deerit eis maior originalis iusticia, sed quia perpetuo habebunt sensus vivaces qui dolebunt perpetuo de suo dampno; nec aliter video quod dampnacio foret illis penalis, eciam non tantum quantum [p. 584] penalitas dormientis. Oportet ergo sensus tam vigiles elicere actum complacendi vel displicendi, sed quomodo non langueret concupiscibilis et doleret de perdicione tanti gaudii, quantum scit saltem confuse inesse beatis; aliter enim foret viante beacior habendo quicquid voluerit et nichil mali vellet nisi peccaret actualiter infinite. Volunt igitur doctores, quod non per se pro originali infligitur perpetua pena sensus sed oportet omnem dampnatum habere gravissimam penam omnium sensuum aliunde.

[ENGLISH]

## ¶5 · 584.11–584.20

> [p. 584] Unde ad concipiendum quomodo una iusticia vel iniusticia sit maior reliqua, oportet notare quomodo equivoce alia est creata iusticia, alia increata, et utraque dicitur relative ad reliquam. Ille igitur qui complecius reddit Deo quod debet est iustior, et sic oportet notare datum tempus et habitum in comparando iusticiam Domini, sic quod correspondenter ad receptum a Deo reddat sibi pro quolibet plenam laudem, sive fuerit donum naturale sive superadditum, sic quod iusticia consistit in reddicione debiti quoad Deum.

[ENGLISH]

## ¶6 · 584.21–584.25

> [p. 584] Secundo oportet notare de tempore iusticie per intercisionem temporum: sunt ut pannus menstruate plurimum maculate, sic quod aliqui habent plus de continuitate temporum et aliqui minus, interpolando plures iusticias.

[ENGLISH]

## ¶7 · 584.26–584.41

> [p. 584] Tercio vero oportet notare firmitatem habitus quem homo habet ad servandum iusticiam et quolibet istorum trium modorum est unus reliquo iustior; et sic Christus est infinitum iustior humanitus quam aliquis frater suus, cum sit tam plene, tam continue et tam firme iustus quod in eo non potest aliquo istorum modorum reperiri defectus. Quilibet autem nostrum deficit pro primo instanti sui a reddicione Deo laudis debite preceptis et post, quando fit particeps meriti Christi, incorporatus ecclesie crebro deficit. Aliter autem est homo indebitatus pro statu innocencie et aliter pro statu lapsus, cum minus habet de donis naturalibus et magis de donis superadditis et omnino oportet computare Jesum fratrem nostrum ad suplecionem nostre iusticie. Nec repugnat sed consonat quod ad complementum iusticie caveamus iniurias quoad proximum.

[ENGLISH]

## ¶8 · 585.1–585.38

> [p. 585] Unde manifestum est quod sicut non possumus habere iusticiam nisi ex gracia, sic habemus inperfecte iusticiam hic in via; unde solet esse contencio inter loycos, si quis simul sit peccator et iustus; sed patet ex fide scripture quod multi sunt iusti viatores, ut patet de Job, de parentibus Christi et Baptiste; et iterum certum est quod cum hoc peccarunt venialiter. Ideo patet quod iusticia et peccatum veniale compaciuntur se simul in eodem subiecto et, cum iniusticia sit contraria iusticie, patet ex regulis philosophicis (quas hic suppono) quod peccatum veniale non infert subiectum suum tunc esse iniustum; tunc enim idem foret simul iustum et iniustum moraliter, simul virtuosum et viciosum, simul dignum et indignum eodem premio. Ideo solet dici quod iniusticia et peccatum mortale consecuntur se et iusticiam; gracia et peccatum veniale stant simul et suscipiunt magis ac minus sine participio sui contrarii, nec est peccatum veniale iusticia vel iniusticia, cum illi sint habitus et peccatum defectus; nec est iustum quod Petrus sic peccat nec iniustum quod sic peccat, sed non est iustum quod sic peccat; ex quo non sequitur quod sit iniustum, cum multa sint neque iusta neque iniusta moraliter, nam secundum Boetium iniusticia non privative sed contrarie apponitur iusticie; et sic malum culpe sed veniale est quod Petrus sic peccat. Sed sicut non omnis recessus a medio facit hominem viciosum secundum philosophos, sic non omne peccatum inducit crimen vel iniusticiam; iustum enim et iniustum sunt contraria immediata sicut virtus et vicium; et sic iustus peccando male sed non viciose nec dampnabiliter nec virtuose peccat, non enim oportet immediate quod virtuose aut viciose faciat leve malum, et tale malum remittit iusticiam; nec est iustum nec iniustum moraliter, sicut oportet omnem hominem esse. Sophista autem arguit, cum solum quomodo iustus est peccat, et solum iuste est, videtur quod solum iuste peccat; sic enim iuste et meritorie facit malum de genere; quare igitur non excusat gracia ne male faciat?

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 583: *genere* (print = bt) [SUB]
  - 584: *iniusticia* (print = bt) [SUB]
  - 585: *Christi* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 582:
9. Cod.: a denominancia. 16. negaiur. Cod.: nature.

p. 583:
i—3. Hic locus corruptus esse videtur. 26. Cod.: admittantur.

p. 584:
20. in. Cod.-. et. 21. Cod.: de deest. 22. Hic locus corruptus essc
videtur. 33. Cod.: laudis.

p. 585:
4. Cod.: similis sit. 9, 10. Cod.: contrarie iniusticiae. 14. Cod.
et deest. 36, 3y. solum iuste; ita cod.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 583: omne quod evenit necessario eveniet,
p. 584: panmts menstruate
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **25-d** (pp. 574–578): p. 574 *proficiat;*; p. 574 *malum*; p. 574 *habet*; p. 574 *Veritas,*; p. 574 *illius*; p. 574 *licet*; p. 574 *inter*; p. 575 *primum illius*; p. 575 *peccatum*; p. 575 *secundum,*; p. 575 *Petrum*; p. 575 *aliter*; p. 575 *beneplacitum*; p. 575 *peccatum*; p. 575 *illud*; p. 575 *peccati*; p. 576 *fit*; p. 576 *vult*; p. 576 *facit*; p. 576 *quod*; p. 576 *culpam*; p. 576 *fiat*; p. 576 *I. Thim.*; p. 576 *fieri*; p. 577 *peccaverant omni*; p. 577 *connexio*; p. 577 *offenderit*; p. 578 *implicite iracundiam;*; p. 578 *necessario*; p. 578 *quam*; p. 578 *corporis*
- **25-e** (pp. 578–582): p. 578 *implicite iracundiam;*; p. 578 *necessario*; p. 578 *quam*; p. 578 *corporis*; p. 579 *ipsum*; p. 580 *fomitem*; p. 580 *dicitur.*; p. 581 *vel*; p. 581 *originale*; p. 582 *includunt privacionem formaliter*; p. 582 *eternaliter.*
- **25-f** (pp. 582–585): p. 582 *includunt privacionem formaliter*; p. 582 *eternaliter.*; p. 583 *lapsum*; p. 583 *minus*; p. 583 *solum hoc*; p. 583 *in*; p. 583 *forent*; p. 583 *Infantes igitur*; p. 583 *originaliter*; p. 584 *Ille igitur*; p. 584 *pannus*; p. 584 *firme*; p. 585 *suum*; p. 585 *contrarii,*; p. 585 *vicium;*; p. 585 *de genere;*; p. 585 *ipse*
