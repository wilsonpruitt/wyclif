# Translation brief: civ-dom-3a 01-a–01-c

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-3a/wyc-civ-dom-3a-01-a.md chunks/civ-dom-3a/wyc-civ-dom-3a-01-b.md chunks/civ-dom-3a/wyc-civ-dom-3a-01-c.md` once and fix what it reports.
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

# TRANSLATOR CARD — one *De civili dominio* III chunk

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

*Tractatus de civili dominio, liber tercius*, ed. Johann Loserth (Wyclif Society, 1903: Book III, tome 1; tome 2,
1904, carries Loserth's Introduction), from the plates of archive.org `latinworks06wycl` (**leaf = page + 11**; leaf
images in `text/civ-dom-3a/raw/leaves/`). Book III of *De civili dominio* = the fifth book of Wyclif's *Summa
theologie* (LEDGER E19a-1). Book I is already translated on this site (`chunks/civ-dom-1/`, ledger prefix `L`).
No English translation of Book III is known (Society catalogue: "extracts only").

**Scope (2026-12-01): chapter I only, pp. 1–13.13**, translated first because *De apostasia* c. 1 sends the reader
to it for the definition of *religio* (LEDGER A01a-5: "ut alias diffuse exposui", Jas. 1:27). Chunk ids `01-a`,
`01-b` … The chapter is headed `CAPITULUM PRIMUM.`; p. 13's running head already reads `CAP. II.]`.

- **The treatise.** Book III turns from the law of Christ in general to religion: *religio* and *ordo*, Christ's
  religion as the one perfect order, and the "private religions" (possessioners, then the mendicants) measured
  against it; then (later chapters) endowment, tithes, the clergy's civil lordship. Chapter I lays the suppositions:
  every good order is the Christian religion; an order is a multitude of rational creatures keeping the rule of one
  head; Christ is head (*Abba*, *Prior*, *minister*) of every order; *religio* is the form by which a person of an
  order is called religious, in habit or in act, and its act is Jas. 1:27, expounded at length. A **treatise** in
  the first person: suppositions, conclusions, objections, answers.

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

**The printed line numbers count the chapter heading** (p. 13: 13 body lines, heading = 14). A variant keyed to
line N may sit on the line next to it: find it by its words.

**Side-notes: not reproduced.** The margin is Loserth's short English abstract (*Of orders.*, *Christ is the head of
every order.*): not translated or shown; the headnote says so once. ⛔ Never cite it as the text; it may be cited as
the editor's construal ("the editor's margin").

**Transcription notes, margin matter:** never copy raw margin OCR. ONE clean line: "**Margin matter not
reproduced:** the editor's English abstract; the folio sigla (1ᵃ, 1ᵇ …) and section letters (A)."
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
  (`text/civ-dom-3a/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/civ-dom-3a/raw/leaves/nLEAF.jpg`,
  LEAF = page + 11 padded to four digits: p. 1 = `n0012.jpg`). **The editor's printed text governs** (as for the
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
it for that only (it predates some GLOSSARY rulings; **GLOSSARY governs**). **The first chunk, `01-a`**,
carries the `## Headnote` for Book III (CONVENTIONS §12 order: occasion, text, the work's move, where it
is answered; date, editor, the single Vienna MS and its state, Loserth's emended text, the side-notes not reproduced;
that only chapter I is translated so far, and why: *De apostasia* c. 1 cites it), each unverified claim marked
`[verify]`; ~300 words at most. Date: usually put c. 1377–78 `[verify]`; Book I is on this site (link
`/civ-dom-1/`). ⛔ Not the card's summary: "the move" is how the
treatise *builds* its case.

## Transcription notes

The variant list is either complete against the page-foot apparatus or headed "selected"; none that affects the
English may be left out. A run the front matter says "stood by rule" is identified here (page.line and the printed words), never "not identified": the coordinator lists them in your brief's header or you find it by the Latin. Plate readings and fixes to the Latin (stray stops that were ink flecks) are recorded
there.

## Side-notes

None: the editor's English margin is not reproduced (see The volume).

## Finish

1. `status: translated` in the front matter (nothing else changes there).
2. `.venv/bin/python scripts/w3/lint.py chunks/civ-dom-3a/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 1028 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| sponsa / sponsus | bride / bridegroom | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | Ruled 2026-09-28 (4 sites). |
| sacerdotes vulgares | common priests | The adjective; kept apart from *vulgares*, "the common people". Ruled 2026-09-28 (2 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. Ruled 2026-09-28 (11 sites). |
| suffragari | to aid by intercession | The verb of *suffragia*. Ruled 2026-09-28 (2 sites). Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| viantes | those on the road | The participle beside *viator* (wayfarer); kept distinct so the reader sees which word Wyclif used. Ruled 2026-10-01 (≈22 sites in *De ecclesia*; first *Eccl.* 10.12). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| matrix ecclesia | mother church | The local mother church (cathedral or metropolitan); a **C** note at the first occurrence in each chunk, to keep it apart from the church as *mater nostra*. Ruled 2026-10-01 (*Eccl.* 23.12). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| elemosinarius | almsman | The one who receives alms (cf. *elemosinatus*). Ruled 2026-10-02 (46.21). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. Ruled 2026-10-02 (89.27, 90.7). |
| forisfacere | commit forfeiture | Ruled 2026-10-02 (152.13). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| orator | CONTEXTUAL: bedesman / advocate / suppliant | Plural *oratores* "bedesmen" (Dialogus ruling); of one who pleads the church's cause (*orator ecclesie*, *Eccl.* 165.25, 166.4) "advocate", with a **C** note. Ruled 2026-10-02. Of one who prays to God himself (*devotus Dei orator*, *Pot. pape* 68.17) "suppliant", with a **C** note; ruled 2026-10-07. |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| elemosinans | almsgiver | The participle of *elemosinare*: the donor. Ruled 2026-10-02 (*Eccl.* 13). |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.3, 3.30). |
| hostia; hostia consecrata | host; consecrated host | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.22). |
| sumpcio | reception | Of the sacrament; *sumere* "receive". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.2). |
| missantes | mass-priests | Priests hired to say masses; pejorative. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 15.25). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 29.23). |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| baptiste signorum | baptizers of the signs | Not "Baptists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.29). |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.23–25). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| dies artificialis | the artificial day | Sunrise to sunset, against the natural day. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 95.2). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| commenta scripture | commentaries on scripture | Kept apart from *commentum (mendacii)* "fabrication". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 116.28). |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.27). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 177.3–9). |
| usus (ecclesie) | use | A church's customary practice or way of speaking, and by play its liturgical Use. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.25 ff.). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |
| proditorius seductor | traitorous seducer | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 223.25). |
| glossa; glossator | gloss; glossator | The ordinary gloss on the canon law and its authors. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 07-j passim). |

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
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| titulus | title | As in title to property. |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| vicarius deitatis / vicarius humanitatis Christi | vicar of the Godhead / vicar of Christ's humanity | King and priest respectively (*Dial.* 2.14–16; *Off. reg.* 13, 137). Pilot. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| elemosina | alms | |
| elemosinare; elemosinatus | to give alms to; almsman | The almsman is the beneficiary of an endowment. Ruled 2026-09-28 (coordinator, delegated) (2 sites). |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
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
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| sacramentalia | sacramentals | Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| mortificacio | amortization | Land put into mortmain; with *manus mortua*. Ruled 2026-09-28 (coordinator, delegated) (2 sites). Of a privilege that dies by abuse (*mortificacio privilegii*, *Eccl.* 200.17): "mortification", with a G note (2026-10-02). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| censura | censure | Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| citare; citacio | to cite; citation | Summons to a church court. Ruled 2026-09-28 (coordinator, delegated) (12 sites). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| oratores | bedesmen | Those bound or paid to pray for a benefactor; Pollard's side-note word. Not "those who pray". Ruled 2026-09-28 (5 sites). |
| commercium; commercari | trade; to trade | Ruled 2026-09-28 (21 sites). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 4.2). |
| redditus elemosinarii | revenues of alms | As *redditus* "revenues" (§C *proventus* row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 3.22). |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. Ruled 2026-09-28 (*Dial.* 7.5, 7.8). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| distrahens | diminishing qualifier | The logicians' *determinacio distrahens*, which takes away from what it qualifies ("a dead man"). Ruled 2026-10-02 (*Eccl.* 128.3). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). Ruled 2026-10-02 (*Eccl.* 162–165; as earlier chunks). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| franchisia | franchise | Ruled 2026-10-02 (*Eccl.* 239.22). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| leges ecclesie | the laws of the church | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.20, 1.23). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| mundani (noun) | worldly men; *mundani domini* worldly lords | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| dives in Deum / dives in mundum | rich toward God / rich toward the world | Luke 12:21. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| adiacencia (civilis) | attachment; *adiacens sibi civiliter* attached to him civilly | Goods lying beside a man by civil title, outside him. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| felicitas vie | the happiness of the way | Paired with *via / patria*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| nomina transcendencia | transcendent names | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| caritas obiectiva / subiectiva | objective / subjective charity | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| esse essenciale | essential being | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| accidia | sloth | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| abdicare / abdicabilis / abdicacio | abdicate / abdicable / abdication | the mark of civil lordship against natural; keep apart from alienare and extraneare (ruled "estrange"). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ex equo | on equal terms | Wyclif defines the qualifier at 127.31 ff.; one rendering needed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| collegialiter | collegially | the community-as-owner of a college. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum creatum | created divine law | against the law eternal in God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| lex caritatis | the law of charity | recurring; no row yet. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| signanter | pointedly | as earlier chunks; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| occupare; occupacio | occupy; occupation | Holding in fact, title not implied: *iuste / iniuste occupat* says which. Kept apart from *habere* "have" and *possidere* "possess". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| inconveniencia; inconveniens | CONTEXTUAL: an absurdity (in argument) · troubles, ill consequences (in affairs) | One word for what does not fit: the absurd consequence of a premiss, and the disorder that follows from an act. Dikaiosune rule: English by context, **C** note at first occurrence in each chunk and wherever it leans the other way (*Dial.* 22.16 troubles; 23.2, 23.16 absurdities). Ruled 2026-09-28 (3 sites). |
| medium inductivum | a middle term that leads on | Ruled 2026-09-28 (*Dial.* 25.5). |
| ars obligacionis | the art of obligation | The disputation genre *de obligationibus*. Ruled 2026-09-28 (2 sites). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). Ruled 2026-09-28 (coordinator, delegated). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| respectus; respectivus | relation; relational | Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| insinuativus | implied | Paired with *expressus*, express. Ruled 2026-09-28. |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| famosior | best-known [sense] | Pilot. |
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
| descripcio | definition | Not "description" (T. p. 363). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| philosophia sermocinalis / realis | the philosophy of language / the philosophy of reality | T. pp. 364–5. |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| citra fidem | short of faith | The contrast with *ex fide*: held on evidence, not as faith teaches. Ruled 2026-09-28 (4 sites). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| aggregative | aggregatively | The church taken as an aggregate of its members. Ruled 2026-10-02 (26.21). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| citra Christum | short of Christ | As *citra fidem*. Ruled 2026-10-02 (45.8). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). Ruled 2026-10-02 (73.11). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| suffragium sensus | aid of sense | As *suffragium* "aid"; not the church's *suffragia*. Ruled 2026-10-02 (97.22). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). Ruled 2026-10-02 (*Eccl.* 104.23 ff., 107.23). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| inobedienciarius | disobedient man | The negative of *obedienciarius*. Ruled 2026-10-02 (146.11). |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. Ruled 2026-10-02 (149.29, 152.8). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| impetrare | obtain (by request) | Ruled 2026-10-02. |
| falsigraphus | false writer | The one who sets out false figures or texts. Ruled 2026-10-02 (*Eccl.* 9). |
| distribucio accomoda | accommodated distribution | The logicians' term. Ruled 2026-10-02 (268.19). |
| compossibilis | compossible | Ruled 2026-10-02 (271.13). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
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
| copulative (adv.) | conjunctively | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 9.23). |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 16–17). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| regnacio | reigning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| suscipere / suscepcio (of the soul, the nature) | take up / taking-up | Kept apart from *assumere* "assume". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 31). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| individuum | individual | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 35.7). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| communicacio ydiomatum | communication of idioms | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.1). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| forma totalitatis | form of totality | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.7). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| moderniores loquentes | the more modern speakers | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 59.21). |
| ampliativus | ampliative | Beside *ampliacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 57.29). |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 60.13). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). Ruled 2026-11-28 (coordinator, *Off. reg.* wave 6). |
| peiorare / peioracio | make worse / worsening | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65–68). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.23). |
| passionatus | subject to passion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| intricaciones sophistice | sophistical entanglements | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 82). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| passibilis | passible | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.12). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| predicacio synecdochica | synecdochic predication | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.27). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| sermo vocalis | the spoken word | Against *Sermo* "Speech", the divine title. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 113). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| exclusiva | the exclusive [proposition] | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 116–117). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| reputacio | estimation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| figura / figuratum | figure / thing figured | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 121.23). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| complexio | complexion | The mixture of qualities. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137–138). |
| materia proxima / remota | proximate / remote matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137.1). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 145.23). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| moderni (bare) | the moderns | Beside *moderni doctores* "the modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 142.10). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| subsistencia | subsistence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 148.10). |
| moderniores (bare) | the more modern | Beside *moderniores doctores* "the more modern doctors". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 151.17). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| filiacio | sonship | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 154–155). |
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
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.23). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| nomen appellativum | appellative name | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.29). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| moderni loquentes | the modern speakers | Beside *moderniores loquentes*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 221.20). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| infirmitas (of Christ's flesh) | weakness | Ruled 2026-10-22 (Wilson; *Incarn.* 5.31–6.11). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| realiter | really | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "actually". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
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
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.5). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| figurare | figure | Both senses: to prefigure (the lamb figured Christ) and to shape (*figurare Deum nostrum*), which Wyclif plays on; one English word keeps the pun. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c 10; 21.29). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| describere | define | The verb of *descripcio* "definition". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.9). |
| elicere | elicit | Of an act of will or judgement. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 44.5). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.1). |
| irregulariter | irregularly | Against the rule of nature; kept apart from *irregularitas* (canonical). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 55.11, 56.15). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| famosius | as best known | The adverb of *famosior*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 90.15). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| suscipere magis et minus | admit of more and less | Aristotle's test of a quality. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.32). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| figuracio | figuration | Beside *figura / figurare*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 131.16). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| actuacio | actuation | Of a form actuating matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.25). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| visio intuitiva / abstractiva / enigmatica | intuitive / abstractive / enigmatic vision | The schools' kinds of cognition; *enigmatica* after 1 Cor 13:12. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.4). |
| sensus tropicus | tropical meaning | As *sensus* (of words) "meaning". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 217.22). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| predicatum infinitum / finitum | infinite / finite predicate | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 235.29). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.9–10). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| mora | abiding | Kept apart from *duracio* "duration" and *diuturnitas* "length". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 257–258). |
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
| sub divo | in the open air | The refrain of cap. 21. Ruled 2026-09-28 (10 sites). |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| racio vitalis / raciones vitales | living reason / living reasons | God's eternal reasons as living, against dead money; kept apart from raciones exemplares / seminales. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| datarius | giver | those who give the word (Gal. 6:6), with whom the rich share. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). CONTEXTUAL in *Civ. dom.* I chs. 35–36: the one given to (the recipient), 251.6, 253.21 (2026-11-24, wave 18). |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| maxima | maxim | recurring; Poole reads maxime as the noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| renuncciacio civilitatis | renunciation of civil standing | recurring remedy beside caritativa administracio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| mundo dives | rich to the world | the dative pair of the ruled dives in mundum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| distrasie | distractions | non-classical, from distrahere. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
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
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| iustificacio impii pro munere | the justifying of the wicked for a gift | Isa. 5:23; iustificare here is to declare the guilty just, against the ruled bring to justice. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| reatus (ultimati supplicii) | liability (to the last punishment) | follows the ruled reatus pene, liability to punishment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| passio (of the one who obeys) | suffering | undergoing, set against action; kept apart from the ruled being-acted-on (against accio, metaphysics) and attribute (against subiectum). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| connexio (amoris) | attachment | the bond of the affections, not the ruled logical conditional. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| primi gradus fructus | first degrees of fruits (first-fruits) | the annates; C note, print possibly corrupt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| multatus | the one fined | participle of the ruled multacio, fine. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| lis, litium (licium) | lawsuits | genitive plural spelled licium; kept apart from the ruled licium thread (wave 13). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| munus a manu / a ministerio aligena | a gift from the hand / a gift from a foreign service | Gregory's kinds of simoniacal gift; ledger L28b-2. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| divisio immediata | immediate division | a division without a middle; beside the ruled immediatus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filii imitatorii | imitating sons | the adjective beside the ruled filii imitacionis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| titulus acquirendi | title of acquiring | the title of ch. 21, beside titulus caritatis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| ex traduce | by descent | transmission from parent to child. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| animositas | spirit | the ruler's zeal to procure goods for his lordship. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| accidens respectivum | relative accident | right, merit, sin as relative accidents identical in number by time, matter, or both; beside the ruled accidens absolutum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| baptismus fluminis | baptism of the river | water baptism as figure; kept apart from the ruled baptismus flaminis (baptism of the Spirit). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| ingenuitas / ingenuus | freeborn dignity / freeborn | the dignity of free birth, kept apart from nobilitas (nobility) and generositas (high birth). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| nativus | born bondman | the villein by birth (neif) of English law, turned by Wyclif to the bondage of sin. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| catheticus (noun) | cathetus | Witelo's perpendicular from the thing seen; Poole notes the original's perpendicularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| filii populi | sons of the people | children born out of wedlock in English law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| vendicio (venditio) | sale, selling | not vendicacio (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| datarius (receiver sense) | the one given to | the ruled row is giver (Gal. 6:6); here the datarius receives (ab ipsa receperit; ministrat datario): a CONTEXTUAL row giver / recipient is needed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| elemosinarius (almoner sense) | almoner | the officer who hands out a lord's alms (Poole's margin: the almoner of God); the ruled almsman kept for the receiver (35-a 249.8, 36-a 258.11): CONTEXTUAL almsman / almo. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| dancia | act of giving | kept apart from dacio (giving) where Wyclif sets dancia against recepcio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| accomodarius | loanee | beside prestarius (borrower) and balivus (bailiff); the one lent to for use (acomodare). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| distrahere (divicias) | sell off | the third of acquiring, keeping and disposing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| collecta / colleccio | collection | 1 Cor. 16:1 Douay collections; Rom. 15:26 colleccionem in Douay is contribution (kept inside the verse). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| virtus regitiva / custodia regitiva | ruling power / ruling custody | the king as the heart of the body politic; virtus by its power row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| persecucio / persequi | persecution / persecute | Douay's word in Matt. 5:10; fixed so persequens reads as the persecutor. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| media allectiva / exactiva | alluring / exacting means | exactiva tied to the exaccio row (exacting). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| domestici | those of the household | taken as the parish clergy among their own people, against the friars; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| desides (desidium, 331.16) | the idle | Poole's desidium for cod. desiderium; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| onustas | burden | the burden of service attached to God's gift (sine onustate sui servicii); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| descriptive | by definition | adverb of descripcio (row: definition); tagged with descripcio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| egere (for egerere) | to void | the laxative image; C note 42-e n. 6; Latin doubt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| collectim / collective | collectively | one rendering for both, against divisim (dividedly); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ostensive | ostensively | by direct demonstration; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| mediamen | means | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ex certa sciencia | of certain knowledge | papal formula; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| suffragari (of privileges) | aid | the row has to aid by intercession; here a legal sense, aligned with suffragium (legis, privilegii) aid. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| fabulacio | fable | Douay's word; Wyclif applies it to unjust human laws, fabulaciones iniquas. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| codex, codices (nostri correcti) | copy, copies | Augustine's mendosum codicem and Wyclif's corrected codices; "manuscript" would anachronize. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| putative (papa) | putatively | beside nominetenus, pope in name only. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| fides media inter opinionem et scienciam | a faith midway between opinion and knowledge | the schools' definition; should be stable across volumes. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| extraneus (leges extranee) | strange | the adjective of the extraneare row (estrange); "strange" keeps the family visible, against alienus "alien" at 426.12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| distribucio (Scripture's distributions) | distribution | the logicians' universal sign, beside the distribucio accomoda row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| quadrimembris | fourfold | after the quintimembris row (fivefold). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| divitas | riches | the noun of dives in Deum / in mundum (riches toward God / toward the world). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| completivus | completive | the law of Christ completive of all laws. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| conclusionaliter | by way of conclusion | registrum formula. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| hortacio (prudens) | exhortation | registrum's name for the chapter's prudens fraterna correccio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| reputativus | reputed (in men's estimation only) | against real pre-excellence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificencia | honouring | effectual honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| prestare (Rom. 13:6, argued) | lend, Latin kept | as the 1 Tim. 6:17 ruling: Douay pay inside the quoted verse, lend where Wyclif argues from the word. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| potestas informis | unformed power | after fides informis; power without lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor vicarius | vicarial honour | after potestas vicaria. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| inhonorare / dehonorare | dishonour (both) | Wyclif uses them as one verb; Douay dishonoured for inhonorastis (John 8:49). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| conneccio (of offices) | conjunction | the joining of clerical and lay office in one man; the rows connexio attachment and conditional do not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| antistes | bishop | Ambrosiaster's word; as presul, kept apart from episcopus only by a note if needed. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| dotacio cesarea | caesarean endowment | of the clerus cesareus family; no row of its own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| tenentes (imperatoris) | tenants | those who hold of the emperor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| vir duplex | a double man | the prelate with order and without virtue; kept literal for the play on dupliciter. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| parvipensio | slighting | making little of (the dignity of the order). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| edificatorius | that builds up | adjective of the ruled edificacio building up. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| pugnatores | fighters | the second estate in the closing sentence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| prodicio | treason | the noun beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| proditorie | traitorously | the adverb beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| colare | strain out | picking from each testament what pleases. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| versibilia (bona) | movable | temporal goods movable against adiacencia, goods attached by civil title; B visibilia. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| signare (logical) | designate | naming the subject of an argument. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| manus mortua | the dead hand (mortmain) | the legal term for perpetual alienation to the church. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| maioritas (obediencie) | the greater degree (of obedience) | under the ruled prioritas; majoritas row (greatness), kept for the whole debate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| minoritas (obediencie) | the lesser degree (of obedience) | the existing minoritas row is lesser standing; here the degree of obedience. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| homo legalis | the lawful man (the liege) | set against the monk; kept apart from legius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 9, proposed by the translator). |
| religiosiarche | religion-founders | Wyclif's coinage on heresiarcha, the founders of the private orders. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| inperficere / imperficere | make imperfect | Wyclif's verb set against perficere; three times in one sentence group. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| lex privata / lex comunis | private law / common law | Urban's pair in C. 19 q. 2 c. 2, the private law = the impulse of the Spirit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 10, proposed by the translator). |
| de possibili | as a possibility | the modal pair of de inesse (its row): Gregory condemned the conclusion even as possible. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| apostasia monastica | monastic apostasy | founded on the monk's vow, Wyclif's charge. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| mammonicus | mammonish | mammonica racionis depressio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| census | tax | tribute paid to rulers, beside tributum tribute (Matt. 17). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| manerium | manor | kept apart from maneries kind. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| residencia procuratoria | residence by proctor | under the procurator row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| ordo (of a sentence) | order | the judicial order of the canon's triad; not the clerical order. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| officiositas | dutifulness | the superior's doing of his office, judged by the layman. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| presentacio / presentare | presentation / present | to a benefice. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| primi fructus | first fruits | annates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| sacra pagina | the sacred page | scripture, in the decretal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| prohibens (noun) | what hinders | the removens prohibens sense. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| lex armorum | law of arms | the customs of war; Wyclif's three laws from scripture. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| rex armorum | king of arms | David as king in war; also the herald's title, so kept literal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| autonomastice | by antonomasia | lord as the proper name of God. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| impertibilis | indivisible | the liege cannot be parted between two lords. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gentiliter | in heathen fashion | ownership brought into the clergy after the gentiles' manner. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gracia ambasiandi | by grace of an embassy | foreign envoys as lieges while in the land. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| foris factura | forfeiture | a crime that forfeits life or goods. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| conventiculum | conventicle | the houses of the orders; not pejorative here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| porisma luciferinum | Luciferian porism | the friars' principle that a community is not punished for one member's sin. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| lex papalis | the papal law | set against the law of Christ as a third law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| leges cesaree (of the Roman civil law) | the imperial laws | the ruled lex cesarea (caesarean law, pejorative) does not fit Super specula. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| consilium reputacionis cum formidine | a counsel of estimation with misgiving | counsel resting on opinion, built from the reputacio and formido rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| in neutris | in neutral things | things neither commanded nor forbidden by God. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| particio triplex | the threefold distribution | David's three gifts of 2 Kgs 6:19. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| obediencia generalis | general obedience | obedience owed by equal to equal and greater to lesser, against Christ's service. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 20, proposed by the translator). |
| imperator aggregatus | aggregate emperor | by the aggregatus row; the emperor as many lords taken together. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| dominacio testea | the clay exercise of lordship | the clergy's lordship as the clay of the statue's feet. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| articuli (pedum) | joints (of the feet) | kept apart from digiti toes; the joints carry the division. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| descendere a (imperio) | withdraw from | descendunt a romano imperio, secession, not descent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| circumpalpitare | flutter about | of seduced seculars. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 21, proposed by the translator). |
| scola Cristi | the school of Christ | suffering wrongs as Christ's lesson; recurs. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| carnifex | butcher | the warrior who kills without authority. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| contestacio | attestation | the bishops' confession turned into witness to the world. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| precepta neutra | neutral precepts | under the in neutris row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| professio | profession | the vow of an order, recurring through the book. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| obligacio (of an order) | obligation | what distinguishes the orders in species. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| strictitudo | strictness | the founders' particular austerities. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| episcopium | bishopric | the see as an office, beside status episcopalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| baptisare (of names) | baptize (christen) | the orders give their names to religion, obedience, profession. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| edificativus | that builds up | adjective beside the ruled edificatorius and edificacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| demonium meridianum; spiritus meridianus | the noonday devil; the noonday spirit | Ps. 90:6 (Douay). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| religio communis | the common religion | Christ's religion against the private religions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| defectus mendicandi / utendi / retinendi | defect in begging / in using / in retaining | the friars' three faults in temporal goods. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| innuitive | by intimation | the apostles' begging, against the friars' clamour. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| episcopari | be made a bishop | friars raised to bishoprics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendici validi | sturdy beggars | the able-bodied beggars of the statutes; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| parcitas | sparingness | parce vescatur, parcitas limitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| littere / carta fraternitatis | letters / charter of fraternity | the friars' confraternity letters. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitales ecclesie | heads of the church | the great men of the church. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| perfidia | perfidy | the second attack; A reads blasfemia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| figuracio | figuration | Augustine's per figuracionem, beside figura. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subieccio | subjection | Peter's subjection against Porphyry's subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| accidentari | be subject to accidents | the verb beside the accidentatus row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| figura levitatis | figure of smoothness | levitas from smooth, the clean break at Emmaus. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| glossa extraordinaria | the extraordinary gloss | Wyclif's jibe at the glossa ordinaria. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| opponere (ordinandis) | examine | to put questions to ordinands. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| compares (cumparibus) | fellows | the disputant's peers; dare = grant. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| cocus corporis / anime | cook of the body / of the soul | Wyclif's figure for the priest. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| extraneare | estrange itself | of a sense of scripture departing from the early doctors. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| modus sacramentalis essendi | the sacramental mode of being | Damascene's inexplicable mode. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| corporaliter motiva | bodily moving | sense doubtful (moving the senses bodily?); a ruling would fix it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| respectus (genera respectuum) | respects (kinds of respects) | the seven categories beside substance, quantity and quality. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| ecclesie extere | foreign churches | presumably the alien priories (note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| modus essendi (extensivus, multiplicatus, materialis) | mode of being | the second way's argument turns on separable modes. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| status exproprietarius | the propertyless state | under the exproprietarii row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| signancia | signifying | the act of signifying, beside signacio (signification); kept apart. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| accidentacio | accidentation | the heresy that the accident is of itself the sacrament; beside transaccidentacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| occupacio (a pursuit) | occupation | an activity or employment, not the holding of the lordship row; left untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| figurancia | figuring | the act of figuring, kept apart from figura (its row) and figuracio (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| signative | significatively | predicacio signativa; beside significative, not merged with figurative (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| rima (rime doctorum) | chinks | the doctors' weak places, palliantur; rhymes possible (C note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| nimis (nimis heretica) | exceedingly | medieval intensive, not too. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| per se notum | known of itself | under the per-se row; the self-evident principle. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| accomodacio (earum) | lending | beside acomodare (loan, lend for use). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| ultimum singulare | last singular | the very individual; beside ultimum individuum (136.3). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| materiatum | what is made of matter | the effect of the material cause. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| cathechizacio | catechizing | the teaching the priest owes the secular before alms. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| elemosina corporalis | bodily alms | against the spiritual alms of teaching; under the elemosina row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| descensivus | descending | tending downward, of a heavy body. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| inopinabilis | unthinkable | with hereticum, of a consequence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| oppositum in adiecto | an opposite in the adjunct | the qualifier contradicting what it qualifies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| assistere (sacramentaliter) | be present (sacramentally) to | Christ's presence to the earthly substance, which remains. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| Christianismus | Christendom | the whole body of Christian peoples. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| virtus regitiva (sangwinis) | ruling power | beside iusticia regitiva ruling justice. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| duodena | dozen | the twelve witnesses. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| suffragium (spirituale) | spiritual suffrage | the church's suffragia, not the aid of the suffragium row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| assistencia / assistere (Christi, to the pope) | standing by / stand by | Christ's aid to the pope, kept apart from the assistere (sacramentaliter) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| generacio signorum | the generation of signs | the sect of the signs (16-a: generacio signa querencium, the generation of those who seek signs). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| religio primeva | the first religion | Christ's religion before the orders; primeva (BCD primitiva) first, primitivus early. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| onus ecclesie | burden of the church | the added rites and offices; beside the onustas row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| obediencia ficta | feigned obedience | the obediences vowed in the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| distraccio | distraction | from the greater good. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| cathegorice / sincathegorice | categorematically / syncategorematically | the logicians' pair, beside the sinkategoremata row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. Ruled 2026-09-28 (coordinator, delegated). |
| indebitare se | to make oneself a debtor | Sense doubtful; C note (*Dial.* 85.15). Ruled 2026-09-28 (coordinator, delegated). |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). Ruled 2026-09-28 (coordinator, delegated). |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| autonomatice / antonomastice | by antonomasia (pre-eminently) | Pilot (*Eccl.* 1.16) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| mendicacio; mendicare; mendicitas | begging; to beg; beggary | Kept apart; *mendicitas* is DR's "beggary" (Prov. 30:8). Ruled 2026-09-28. |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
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
| clericatus | clerical state | Ruled 2026-10-02 (*Eccl.* 14). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| ritus | rite | Any usage or observance, not only liturgical. Ruled 2026-10-02 (*Eccl.* 14). |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". Ruled 2026-10-02 (*Eccl.* 15). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| legii | lieges | Ruled 2026-10-02 (*Eccl.* 15, 343–344). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). Ruled 2026-10-02 (*Eccl.* 16, 373–374). |
| collegiatus | collegiate | Ruled 2026-10-02 (*Eccl.* 16, 16-d/16-e). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. Ruled 2026-10-02 (*Eccl.* 17, 403.25). |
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
| quadriga diaboli | the devil's four-horse chariot | Ruled 2026-10-02 (*Eccl.* 18, 427.12). |
| equivoce | equivocally | Ruled 2026-10-02 (*Eccl.* 19, 444; as in 05-a, 06-b, 06-f). |
| gracia gratificans | grace that makes pleasing | Ruled 2026-10-02 (*Eccl.* 18, 441.8). |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). Ruled 2026-10-02 (*Eccl.* 19, 445.23). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| porisma | porism | A consequence drawn from a principle; kept apart from *corollarium* "corollary". Ruled 2026-10-02 (*Eccl.* 19, 462.22). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| rectiloqui | those who speak correctly | Ruled 2026-10-02 (*Eccl.* 19, 468.15). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. Ruled 2026-10-02 (*Eccl.* 20, 481.14). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| commentum (mendacii) | fabrication | Wyclif numbers the opponent's fabrications. Ruled 2026-10-02 (*Eccl.* 21, 498.31). |
| signaculum | seal | Ruled 2026-10-02 (*Eccl.* 21, 500.21). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pars integralis | integral part | Ruled 2026-10-02 (*Eccl.* 21, 514.15). |
| res sacramenti | reality of the sacrament | Ruled 2026-10-02 (*Eccl.* 21, 511.8). |
| gracie gratis date | graces freely given | Kept apart from *gracia gratificans*. Ruled 2026-10-02 (*Eccl.* 21, 512.13). |
| baptismus flaminis | baptism of the Spirit | Ruled 2026-10-02 (*Eccl.* 21, 514.24). |
| ordo per accidens | order by accident | Ruled 2026-10-02 (*Eccl.* 21, 514.29). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| sacerdotes annales | annual priests | Priests hired to say masses for a year. Ruled 2026-10-02 (*Eccl.* 22). |
| perfeccio secunda (mundi) | second perfection | Ruled 2026-10-02 (*Eccl.* 22). |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`). Ruled 2026-10-02 (*Eccl.* 22); merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | Ruled 2026-10-02 (*Eccl.* 22). |
| liga | league | Ruled 2026-10-02 (*Eccl.* 22). |
| memoriale | memorial | Ruled 2026-10-02 (*Eccl.* 22). |
| affeccio naturalis / deliberativa | natural / deliberative affection | Ruled 2026-10-02 (*Eccl.* 22). |
| beatitudo circularis | circular blessedness | Hostiensis's term. Ruled 2026-10-02 (*Eccl.* 22). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| reatus pene | liability to punishment | Ruled 2026-10-02 (*Eccl.* 23, 552.4). |
| copia / habundancia | plenty / abundance | Ruled 2026-10-02 (*Eccl.* 23, 553.15, 555.20). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| venia | forgiveness | Kept apart from *condonacio* "pardon". Ruled 2026-10-02 (*Eccl.* 23, 573.4). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. Ruled 2026-10-02 (*Eccl.* 23, 575.31). |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). Ruled 2026-10-02 (*Eccl.* 23). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| gentilitas | paganism | Kept apart from *infidelitas* "heathenism, unbelief". Ruled 2026-10-07 (*Pot. pape* 29.26). |
| Ardmacanus; dominus Ardmacanus | Armachanus; the lord of Armagh | Richard FitzRalph. The bare name stays "Armachanus" (as in *De ecclesia*); with *dominus* "the lord of Armagh" (card). Ruled 2026-10-07. |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| trahere in consequenciam | draw into a precedent | The legal idiom; *consequencia* stays "inference". Ruled 2026-10-07 (*Pot. pape* 94.13). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| maneries | kind | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.17). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dileccio | love | Kept apart from *caritas* "charity". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| generalis attornatus | general attorney | Legal term (a proctor with general powers). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 140.10). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| sessiva / sesina | seisin | *Sesina* the spelling at *Incarn.* 33. So the manuscripts (Loserth 170.8, *ita cod.*); feudal possession that perfects a title. Ruled 2026-10-08 (coordinator, delegated). |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 154–155). |
| impertinens; impertinencia | irrelevant; irrelevance | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 179–180). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| connexio | conditional (proposition) | Logic: the "if … then" proposition. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 189.1). |
| irregularitas | irregularity | Canonical impediment to orders or office. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 190.30). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| memorativa potencia | memorative power | A faculty of the soul (the "power" sense of *potencia*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 219.27). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| eleccio passiva / activa | passive / active election | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 254.31). |
| equivocacio | equivocation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.1). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 263.2). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| cultus Dei | worship of God | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-d). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| episcopus Nullatensis | a bishop "of Nowhere" | Ruled 2026-10-02 (*Eccl.* 23). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| sacramentum cesareum | caesarean sacrament | Ironic. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 320.23). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| evangelizans | preacher of the gospel | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-g). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.31). |
| decimacio | tithing | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.26). |
| decimantes | tithe-payers | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 359.24). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| papatus; racio papatus | papacy; the nature of the papacy | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 365.17). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| ars cesarea | the caesarean art | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| servitus ydolorum | servitude of idols | Beside *servitus laboris*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| ingeniacio | wit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 394). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.28). |
| suadere | make the case | To persuade, not to prove. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.2). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. Ruled 2026-10-12 (close-out R2; *Pot. pape* 169.2). |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.14). |
| fingere (a miracle) | feign | "imagine". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.14). |
| recitare | recite | To report, rehearse. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.4, 3.10, 4.18). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| cordatus | stout-hearted | Not "wise" (C note where it leans). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.6). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| rima | chink | Wyclif's figure for a loophole. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.21). |
| duodena | jury | The jury of twelve; Loserth's side-note "jury". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 286–287). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| evangelisacio | preaching of the gospel | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 315.31). |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 316.12). |
| verbum substandi | the verb of being | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 314.23). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| penitencia (the sacrament) | penance | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.12). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| cupido; cupiditas | cupidity | Synonyms in Wyclif, as *solvere / dissolvere* (Wilson's ruling, prol-a): one rendering. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 340.1–25). |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". Ruled 2026-11-09 (coordinator, delegated; *Pen.* 342.17). |
| anterioracio | putting before | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.27). |
| famose | in the well-known way | The positive beside *famosius*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.24). |
| cessio (quoad locum) | giving-way | The noun of *cedere* "give way". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.20). |
| infecte (loquendo) | imperfectly | C *logice* in another hand. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 51.27). |
| concordancie (legum) | concordances | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.29). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 01-a: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3a/wyc-civ-dom-3a-01-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3a-01-a
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3a
editor: Johann Loserth
year: 1903
pages: "1.2–5.22"
divisions: "cap. 1 (heading 'CAPITULUM PRIMUM.' at 1.0); part 1 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [bwb_S0-DFL-028, iohanniswyclifd00mattgoog, latinworks06wycl]
check: "1232 words; 1229 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks06wycl, leaves n12–n16 (printed p. = leaf − 11)"
status: draft
---

# *De civili dominio III*, chapter 1, part 1: [TITLE]

## Headnote

[HEADNOTE: see pilots/wyc-ecclesia-01a.md]

## ¶1 · 1.2–1.4

> [p. 1] Ut supradicta de lege Christi in genere plus lucescant, oportet ordiri secundum aliam formam, tractando de religione vel ordine.

[ENGLISH]

## ¶2 · 1.5–1.10

> [p. 1] Supponendum igitur est ex duobus ultimis capitulis tercii huius quod sicut omnis bona lex Christi sic omnis bonus ordo vel religio sit religio christiana; patet ex eo quod solum ordo observans caritatem est bonus ordo, omnis huius est religio christiana, ergo supposicio vera.

[ENGLISH]

## ¶3 · 1.11–1.27

> [p. 1] Et secundo, licet ordo et religio dicantur equivoce, suppono quod ordo in proposito sit multitudo creaturarum racionalium observancium secundum instruccionem unius capitis regulam capitis et hominum. Unde aliquis est ordo parcialis et aliquis generalis, ut ordo a primo capite usque ad novissimam personam illius ordinis inclusive; et sic ecclesia catholica, de qua duobus ultimis capitulis tercii huius, continet in se omnem particularem ordinem humani generis. Et miro modo caput cuiuscunque ordinis est Christus, ut declarat Apostolus Coloss. I, 18: Ut sit, inquit, ipse in omnibus primatum tenens. Unde vocatur Abba, id est Pater, Rom. VIII, 15: in quo clamamus: Abba pater. Vocatur eciam Prior Joh. I, 15: Post me venit vir qui ante me factus est, qui prior me erat, id est, ante me, qui prior me dignitate, non tempore. Si ergo fuit prior Baptista in dignitate, per idem est prior cuiuscunque alterius subprioris.

[ENGLISH]

## ¶4 · 1.28–2.6

> [p. 1] Unde Johannis XV, 18 animans discipulos ad suum ordinem dicit: Si mundus vos odit, scitote quia me priorem vobis odio habuit. Est enim minister tocius ordinis christiani. Luc. XXII, 27 scribitur: Ego autem in medio [p. 2] vestrum sum, sicut qui ministrat. Et Apostolus explanans expressius Rom. XV, 8: Dico enim Jesum Christum ministrum fuisse circumcisionis. Nam formam servi accepit secundum quam servivit omni ecclesie plus quam alius servire potuit; ideo merito minister, maior vel prior dicitur.

[ENGLISH]

## ¶5 · 2.7–2.8

> [p. 2] Tercio suppono quod religio ad propositum sit forma secundum quam persona ordinis dicitur religiosa.

[ENGLISH]

## ¶6 · 2.9–2.26

> [p. 2] Unde cum religio personarum quedam sit simplex et quedam aggregata, ut quelibet multitudo personarum cuiusvis ordinis, patet quod de religione proporcionabiliter est dicendum. Potest autem forma religionis notari dupliciter: scilicet in habitu vel in actu. Actum autem religionis describit Jacobus primo capitulo sub hac forma: Religio munda et inmaculata aput Deum et patrem hec est: visitare pupillos et viduas, in tribulacione eorum et inmaculatum se custodire ab hoc seculo. Est enim conclusio huius sancti, ut patet II. capitulo, quod actus est dignior, utilior et nocior quam suus habitus. Ad quod allegat Gen. XV, 6: Credidit Deo et reputatum est ei ad iusticiam. Videtis, inquit, quoniam ex operibus iustificatur homo et non ex fide tantum. Cui non repugnat conclusio Apostoli Gal. III quod ritus circumcisionis non per se iustificat sicut fides. Nam habitu fidei est actus prestancior, licet habitus fidei infusus precedat actum et sit actu circumcisionali perfeccior.

[ENGLISH]

## ¶7 · 2.27–2.33

> [p. 2] Unde Philosophus I. Ethicorum ponit felicitatem actum non habitum. Est ergo sentencia sancti apostoli quod religio sit servare iusticiam. Cuius duo sunt membra, scilicet declinare a malo et bonum facere; cuius partem positivam beatus Jacobus pertinenter ad suam sentenciam anteponit, licet pars privativa secundum ordinem Ps. XXXIII sit naturaliter prior sed dignitate posterior.

[ENGLISH]

## ¶8 · 2.34–3.4

> [p. 2] Vocando autem pupillos quoscunque regimine matris ecclesie quoad peccata anime destitutos et viduas personas viantes racione sui peccati a sponso ecclesie viduatas, patet quod quicunque iuvat partem peccatricem ecclesie spirituali suffragio, visitat pupillos et viduas in tribulacione eorum; a quo quicunque in necessitate tam [p. 3] instanti deficeret, huius vana religio, quia aliter Deum suum inhonorificat, cum torperet ab edificancia matris sue. Seminare autem verbum Dei ad edificacionem ecclesie est authonomatice christiana religio.

[ENGLISH]

## ¶9 · 3.5–3.11

> [p. 3] Sed quia non sufficit bonum facere nisi quod bene fiat, quod non convenit nisi faciens inmunis fuerit a peccato, ideo subicitur secunda descripcionis particula: et inmaculatum se custodire ab hoc seculo; sicut enim virtutes connexe sunt, sic peccata carnis, diaboli atque mundi. Quicunque ergo inmaculatus fuerit ab hoc seculo, est inmaculatus simpliciter a peccato.

[ENGLISH]

## ¶10 · 3.12–3.21

> [p. 3] Sed quia ad religiosum maxime spectat mundum relinquere, ideo signanter ponit Jacobus custodiam mundicie a peccato mundi, quod est mater omnium malorum cupiditas. Qui ergo preservat se ab illa et edificat quomodocunque ecclesiam, perficit religionem christianam pro statu vie et aliter non; quod si placet intelligere religionem christianam, ut dicit conversacionem completam pro statu vie et statu patrie, tunc prima pars spectat ad meritoriam consolacionem membrorum ecclesie que ab hostibus invadentibus tribulantur.

[ENGLISH]

## ¶11 · 3.22–3.24

> [p. 3] Secunda pars spectat ad statum alterius seculi, quia quam diu sumus in hoc seculo, non sumus inmunes simpliciter ab eius macula.

[ENGLISH]

## ¶12 · 3.25–3.34

> [p. 3] Ex istis igitur intelligatur perpetua et perfecta christiana religio tamquam ex materia et forma. Et patet quod habitus religionis inclinans ad complementum predicte iusticie.... quomodo loquitur Augustinus in De Vera Religione Iº capitulo: Religio nichil aliud est, nisi cultus Dei. Et X De Civitate Dei, I. capitulo dicit idem: Est enim religio vera qua mediate anima unitur Deo a quo peccato originali vel alio se seiunxerat; quod fit, dum baptismo vel penitencia Deo se religat. Et omnis talis religio est indivisibilis subiective in anima.

[ENGLISH]

## ¶13 · 3.35–4.5

> [p. 3] Et patet in quantum christianus est ecclesie Christi utilior, in tantum est religio sua maior. Patet Luc. XXII, 27 ubi Christus docet quod quilibet discipulorum [p. 4] suorum est eo maior, quo est ecclesie sue ministrativior: sic igitur religio christiana inchoans in baptismo et consumata in patria; codices aut habitus corporales vel ritus sensibiles non sunt christiana religio, licet sint quandoque per accidens eius signa.

[ENGLISH]

## ¶14 · 4.6–4.12

> [p. 4] Per hoc autem quod Apostolus singulariter dicit in tribulacione eorum, notatur quod domestici fidei qui uniuntur in matre ecclesia principaliter sint iuvandi. Unde non oportet ad complendum religionem Christi abire ad gentes, que foris sunt, cum subest tanta materia in hiis qui baptisati sunt christiani et post peccatis forcium hostium multipliciter tribulati.

[ENGLISH]

## ¶15 · 4.13–4.20

> [p. 4] Sunt ergo tres partes famose ordinis, scilicet seculares possessionati, regulares et fratres mendicantes, que membra aliqui sic distinguuntur: Seculares sunt religiosi paupertatem, castitatem et obedienciam matri ecclesie et non conventuali preposito profitentes, regulares vero sunt religiosi has tres particulas religionis conventuali preposito extra sacramenta ecclesie pro suo perpetuo profitentes.

[ENGLISH]

## ¶16 · 4.21–4.28

> [p. 4] Inter possessionatos vero et mendicantes videtur hec differencia, quod primi viventes monastice requirunt vel tollerant quod temporalia toti conversacioni sue sufficiencia secundum leges hominum eis adiaceant; mendicantes vero volentes striccius sequi Christum, profitentur se non habere hic manentem civitatem vel redditum, sed abdicant omnem civilem proprietatem, tam toti persone sui collegii quam cuilibet sue parti.

[ENGLISH]

## ¶17 · 4.29–4.36

> [p. 4] Nec dicat aliquis quod nulli conversantes in seculo preter vitam monasticam sunt religiosi, quia indubie si sint christiani observant Christo capiti predictam regulam christianam. Illa autem est optima religio. Unde in veteri testamento fuit iniunctum filiis Israhel observare mandata, cerimonias et iudicia Domini religione perpetua, ut patet Exod. XII, Levit. VIII, Num. XIX, Esdre VIII, Act. IX.

[ENGLISH]

## ¶18 · 4.37–5.2

> [p. 4] Religio eciam quam describit beatus Jacobus convenit sanctis apostolis cum omnibus ceteris Christi [p. 5] fidelibus per quadringentos annos et amplius, antequam fuit religio irregularis monastica introducta.

[ENGLISH]

## ¶19 · 5.3–5.8

> [p. 5] Unde non est racio, quin observantes regulam Christi, obediendo suis prepositis ut papis, episcopis et aliis sunt vere religiosi, quia abbati primo secundum perfectissimam regulam religati. Unde in baptismate profitentur solemniter sancte matri ecclesie predictorum observanciam in abrenuncciando dyabolo et pompis eius.

[ENGLISH]

## ¶20 · 5.9–5.17

> [p. 5] Est enim divisio inmediata cuiuscunque hominis citra Christum vel servire Christo vel dyabolo. Ideo dicit Math. XII, 30: Qui non est mecum, contra me est; servire vero dyabolo ex connexione peccaminum est maculari quolibet trium generum peccatorum; ideo quilibet christianus in baptismate abrenunciando superbie vite, que cum tribus filiabus est peccatum dyabolicum, profitetur solemniter obedienciam priori sui ordinis domino Jesu Christo.

[ENGLISH]

## ¶21 · 5.18–5.22

> [p. 5] Obediencia enim directe istis peccatis opponitur, et cum illa obediencia non inest nisi assistente sanctimonia quoad cibaria et actus venereos, patet quod oportet omnem christianum profiteri tam anime quam corporis castitatem.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 2: *III* (plate: Gal. III = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 1:
27. Cod. : prior deest. 28. Cod.: discnpidos.
5 et 17. De Civili Dominio I, capp. XLIII et XLIV, p. 399 et
saepe alibi.
De Civili Dominio. III. x

p. 2:
14. Jacoh. I, 27. iS. Jacob. II, 17 seqq. 21. Jacob.
II, 24. 23. Recte: II, i<>. 27. Aristoteles Ethica Nicomachea I,
cap. VIII, IX.

p. 3:
1. Vana. God. : varia. 2. God.: suadentibus. 28. iusticie. Hic
aliquot verba excidisse apparet.
14. I. Tim. VI, 10. 29. S. Augustini Opp. tom. I, 747
(loosely quoted); rectius X, De Civ. Dei 1. Opp. VII, 2 38: reli-
gionem non esse nisi Dei cultum. 3i. S. Augustini Opp.
tom. I, 787. Non cap. I, sed LV (112). Sic et Retract. I, cap. XIII.

p. 4:
1. Cod.: ministrativior. Lucae XXII, 27 : Namquismaior est, qui recumbit
an qui ministrat. Galat. VI, 10. 12. forcium; Cod : tercium. i5. Cod.:
disdinguunt.
26. Hebr. XIII, 14.

p. 5:
7. Cod.: cum predictorum. 3i. Cod.: De dccst.
23. Cf. Trialogum III, cap. 23, p. 208, Scrmon. I, io(», II, 1 5o.
26. S. Augustini Opp. tom. VI, p. 338. 3o. Ibid. p. 336:
Obediencia bonum maius quam continencia. 32. De Sancta
Virginitatc, ib. p. 344. 36. Matth. VI, 24.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 1: Ut sit, | ipse in omnibus primatum tenens. | in quo clamamus: Abba pater. | Post me venit vir qui ante me factus est, qui prior me | Si mundus vos odit, scitote quia me priorem | vobis odio habuit. | Ego autem in medio | quelibet talis est detestanda mendicacio, paicperum vero evangelicorum peticio est vere suorum bonorum accepcio, quia (ut dicit) avarus iniuste 3o occupat quitquid habet, sed iusti sunt omnia; | Sed etiam inprimitiva ecclesia pauperes illos sanctos, qui pro Christo rapinam bonorum suorum perpessi fuerant vel omnia reliquerant . . quanta pietate sancti apostoli alendos a fidelibus procurabant . . . Paulus in suis epistolis mani/este demonstrat. | compositum; compd | quinlum gradum. | quartus quin quin. | conformi contentus. | homo sit naturaliter animal politicum, | sumus filii ire, | Expedit quod scandalisans | fratrem suum suspenso molari ad collam demergatur in mari. | Nunc qui habet sacculum, tollat similiter et | sum homines. | que est. | ergo nam sumus. | av&Qconog cpvGSL noliTinbv ^oiov.
p. 2: vestrum sum, sicut qui ministrat. | Dico enim Jesum Christum ministrinn fuisse circumcisionis. | Religio munda et inmaculata aput Deum et patrem hec | est: visitare pupillos et viduas, in tribulacione eorum et inmaculatum se custodire ab hoc seculo. | Credidit Deo et reputatum est ei ad | iusticiam. Videtis, | quoniam ex operibus iustificatur homo et non ex fide tantum. | ritus circumcisionis non per se iustificat sicut fides. | non habitum. | religio sit servare iusticiam. | visitat pupillos et viduas in tribulacione eorum; | sepulto divite in inferno, | radix omnium malorum cupiditas | ampliores; cod.gc; | in infernum. | Inpossibile est ut iste qui habet usum cum possessione eque perfecte utatur rebus temporalibus sicut ille qui tantum vult habere usum; | Christus nichil accepit de natura humana, quod racione peccati inest nisi penalitatem, cum ergo dominacio civilis racione peccati inest nature humane et non sapit penalitatem, sed gloriam mundanam quam Christus non | quesivit, talis dominacio non sibi infuit. Et cum antecedens sit necessarium, sequitur quod et consequens. | non eget mundana proprietate, quia divicie habite non tollerent eius miseriam cum nulla est, nec facerent eum beaciorem, quia pocius adversitates sunt sapienti divicie, quia in hiis gloriatur in quantum iuste sunt bone evidentes et purgative. | sed quod; | nam ideo (sive immo).
p. 3: huius vana religio, | et inmaculatum se custodire ab hoc seculo; | est mater omnium malorum | Religio nichil aliud est, | nisi cultus Dei. | Est enim religio vera qua mediate anima unitur Deo a quo peccato originali vel alio se seiunxerat; quod fit, dum baptismo vel penitencia Deo se religat. | vana est religio. | si quod. | argumentum declaratum. | in omnibus divites facti, cum sint omnia possidentes. | Ecce rex iuus venit tibi iustus et salvator, et ipse pauper. | Christus factus est pro nobis egenus et inops; | Filius hominis non habet ubi caput suum reclinet. | Unde idem | Christus fecit quedam ut imperator, quedam ut sacerdos; ut imperator eiecit ementes et vendentes in templo. | eciam Christi. | nobis acceplavii. | Unde idem | Quoniam iJem. | Cum ad verum
p. 4: tribulacione eorum, | se non habere hic manentem civitaiem | quis eorum videretur esse maior | sit inter vos ^elus et contencio, nonne carnales estis et secundum hominem ambulatis? Cum enim quis dicit: ego quidem sum Pauli, aliusautem: ego sum Apollo, nonne homines estis | 20 gracias agit Deo quod neminem illorum bapti^avit nisi Crispum et Gayum, ne quis, | dicat quod in nomine meo bapti^ati estis | Dies formabuntur et nemo in eis; | Dies diei eructat verbum. | solemmus. \\. meus. | pauperior apostolis nemo fuit, | Christus fuit pauperrimus; | huius vite quia consistunt in defeccione et privacione bonorum que congruunt homini secundum statum glorie in quantum huiusmodi paupertates dicuntur et secundum hunc modum tanto quis est pauperior, quanto hiis penalitatibus plenior. | Ego vir videns paupertatem meam. | est dogma falsum, scripture sacre contrarium, pertinaciter defensatum. | XLIV sc. dicto. | Nolite possidere aurum | Conlra Donatistas | se non. | Decimo sic arguit sic.
p. 5: Qiii non est mecum, contra me est; | obedienciam matrem virtutum | castimonia prepollere, | Sicut nemo inpudice utitur corpore nisi spiritu prius concepta nequicia, sic nemo pudiciciam servat in corpore nisi spiritui prius insita castitate. | nemo potest simul servire Deo et mammone, | Anthiochie discipuli christiani. | unctus pre regibus et prophetis, | habitantes fratres in unum | ui = utinam. | didicit ab eis illam sentenciam | Cum vera ipsa regula dicat, quod fratres sibi nichil approprient, nec domum nec locum | nec aliquam rem, sitque declaratum per vredecessorem | nostrum Gregorium nonum et nonnullos alios hoc servari | debere tam in speaali quam in communi; quam sic artam | abdicacionem venenosis obtrectacionibus aliquorum insensata depravat astucia: ne fratrum eorum perfeccionis claritas in talium inperitis sermonibus laceretur, dicimus quod abdicacio proprietatis huiusmodi omnium rerum tam in speciali quam in communi propter Deum est meritoria | et sancta; quam eciam revera Christus viam perfeccionis ostendens verbo docuit et exemplo firmavit, quamque primi fundatores militantis ecclesie prout ab ipso fonte hauserant volentes perfecte vivere per doctrine ac vite exempla in eos derivarunt. | Cum in rebus temporalibus | sit considerare doni proprietatem } possessionem, usum fructum, ius utendi et simplicem usum facti, et ultimo tamquam necessario, licet primis carere possit vita mortalium, nulla prorsus potest esse professio que a se usum | necessarie sustentacionis ex | cludat. Verum condecens est | professioni, que sponte dicit Christum pauperem in tanta paupertate sectari, omnium a se abdicare dominium simplici usu necessariorum contenta. | Hii sunt, | illius sancte regule professores, que evangelico fundatur eloquio, vite Christi | rem sic declaraium que. | dicimus que. | ac vite ipsorum alutos | facti cum ultimo non potest carere vita mortalium. | Verum condentes. | sponte devovit. | Vos autem non sic | Qitoniam rir reprobus. | Reges gencium dominantur seculariter, ros autem non sic. | habentes alimenta et quibus tegamur, hiis contentiy? simus.
```

---

## Chunk 01-b: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3a/wyc-civ-dom-3a-01-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3a-01-b
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3a
editor: Johann Loserth
year: 1903
pages: "5.23–9.20"
divisions: "cap. 1 (heading 'CAPITULUM PRIMUM.' at 1.0); part 2 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [bwb_S0-DFL-028, iohanniswyclifd00mattgoog, latinworks06wycl]
check: "1140 words; 1136 confirmed by Fordham or the vote; 4 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks06wycl, leaves n16–n20 (printed p. = leaf − 11)"
status: draft
---

# *De civili dominio III*, chapter 1, part 2: [TITLE]

## ¶1 · 5.23–6.15

> [p. 5] Est igitur triplex castitas: virginalis, matronalis et coniugalis, vocando matronalem castitatem omnem virtuosam continenciam extra virginitatem atque coniugium. Unde secundum Augustinum in De Bono Coniugali patriarche veteris testamenti casti habuerunt multas uxores quam plerique modernorum unam tantum; licet autem obedienciam matrem virtutum dicit Augustinus ibidem castimonia prepollere, tamen mentis castitas est necessaria cuilibet christiano. Unde in De Bono Virginitatis: Sicut nemo inpudice utitur corpore nisi spiritu prius concepta nequicia, sic nemo pudiciciam servat in corpore nisi spiritui prius insita castitate. Oportet ergo quemlibet christianum contra peccatum carnis quod est gula atque luxuria pudiciciam profiteri Domino. Et ultra, cum nemo potest simul servire Deo et mammone, patet quod oportet [p. 6] omnem professorem christiane religionis profiteri priori sui ordinis paupertatem. Unde Luc. XIV, 33 dicit Christus: Omnis ex vobis qui non renunciat omnibus que possidet, non potest meus esse discipulus. Quicunque ergo imperator, rex vel dominus secularis, si non fuerit saltem in mortis articulo pauper in animo, indubie non habet partem cum Christo paupere conregnando: oportet ergo omnem christianum profiteri contra peccatum mundi quod est avaricia voluntariam paupertatem. Unde I. Cor. VI, 9 dicit Apostolus: Nolite errare; et post enumerat decem vicia reducta ad incontinenciam, ad inobedienciam, ad variciam; que regnum Dei non possidebunt. Hoc est substancia illis peccatis finaliter irretita; oportet ergo quemlibet christianum esse religiosum quoad observanciam istorum trium.

[ENGLISH]

## ¶2 · 6.16–6.23

> [p. 6] Sed viventes vitam monasticam sub conventuali preposito dicuntur autonomatice religiosi. Distinguuntur autem ab anacoretis et heremitis vel monachis non conventualibus et a noviciis in hoc quod professi vivunt socialiter sub uno ministro et socio eis preposito, ut eos perpetuo conveniat ad observanciam legis Christi. Et in comparacione ad seculares debet esse monastica, sicut oratorium eorum dici debet monasterium.

[ENGLISH]

## ¶3 · 6.24–6.34

> [p. 6] Differunt autem a secularibus collegiatis, a sacerdotibus vicariis vel canonicis in collegio vel ecclesia cathedrali, eo quod ipsi non profitentur regulam humanam suo conventuali preposito, a qua non licet pro sua periodo resilire; possunt enim gratis renuere vel resignare officium, cum votum eorum non sit periodicum, sicut votum religiosorum preposito intrinseco professorum. Et sic primi sunt filii Dei cari, secundi cariores et tercii filii carissimi, quia imitatores Dei rectissimi, ambulantes in dileccione, sicut Christus dilexit nos, sicut Apostolus precipit omnibus christianis I. Cor. IV°.

[ENGLISH]

## ¶4 · 6.35–6.40

> [p. 6] Et hinc sumunt autonomatice nomen Fratris; licet vero omnes christiani sint confratres, quia de Deo patre Christo et eadem matre ecclesia spiritualiter geniti, tamen illis qui plus laborando religione Christi honorant plus patrem Christum et matrem ecclesiam, plus sunt fratres, quod modo de illis supponitur.

[ENGLISH]

## ¶5 · 7.1–7.7

> [p. 7] Quoad sexum vero femineum non facio differenciam, quia religionis habitus consistit in interiori homine, in quo secundum Apostolum Gal. III, 28 non est distinccio maris a femina aput Deum. Nec sollicitor circa differenciam religionum captam ex differencia subpriorum sub Christo, ex differencia vestimentorum vel aliorum rituum, que sunt accidencia ad observanciam legis Christi.

[ENGLISH]

## ¶6 · 7.8–7.19

> [p. 7] Contendunt autem magno spiritu, stomachantur non solum seculares sed regulares possessionati contra differenciam mendicandi, qua fratres distinguuntur ab aliis, suadendo quod sit tam scripture sacre contraria quam racioni scripture, quia Deuter. XV, 4 scribitur: Omnino indigens et mendicus non erit inter vos. Item Actuum IV, 34, 35, quando discipuli purissime tenebant religionem Christi, scribitur: Nec quisquam egens erat inter illos. Et sequitur pro causa: Dividebatur autem singulis prout cuique opus erat. Item Job XXIX, 2: Quis michi tribuat, ut sim iuxta menses pristinos, ubi patet quod iste sanctus opulenciam adoptavit.

[ENGLISH]

## ¶7 · 7.20–7.24

> [p. 7] In illo dubio stat maior pars difficultatis in equivocacionibus terminorum: quod quidam enim intelligunt mendicare dupliciter, vel spiritualiter vel corporaliter. Omnis creatura vocalis orando Deum impetrans bonum quodcunque mendicat ipsum a Domino.

[ENGLISH]

## ¶8 · 7.25–9.3

> [p. 7] Sed ad propositum loquendo de mendicacione corporali respectu hominis dicitur quod mendicare est egenum ad relevamen sui elemosinam corporalem a proximo suo in nomine Domini expetere. Per hoc autem quod egenus petit, excluduntur discoli validi mendicantes, qui ociantes ab occupacione utili perturbant rempublicam. Per hoc quod petit in nomine Domini, notatur quod petit secundum racionem elemosine et non ex titulo humani debiti, nec alii petunt debita a suis firmariis, accomodatariis vel aliter obligatis humanitus. Ulterius notandum quod triplex potest esse talis peticio, scilicet vel innuitiva vel insinuativa vel declamativa; innuitiva quando sine vocibus egenus ostendit alteri propriam egenciam, ad finem quod alius pie ipsam relevet. Cum enim quelibet res dicit se ex XV De Trinitate capitulo V°, quod tales realiter dicentes summam egenciam [p. 8] indigenciam petunt elemosinam. Unde in quibusdam patriis egeni sine voce porrigunt manus. Et concordat huic actui quedam ethimologia huius termini mendicare, qua dicitur mendicare est omnem pauperem manu dicere suam egenciam. Unde mendicus dicitur quasi mandicus, vel consonancius mendicus dicitur quasi defectum suum dicens. Mene enim grece dicitur defectus latine, et illo modo non video quin Christus mendicavit, cum fuit summe pauper, ostendens se divitibus ad finem quod elemosinarie ipsum relevent, cum secundum Apostolum II. Cor. VIII, 9 propter nos egenus et inops factus est. Et sic potest intelligi de veritate sermonis illud Ps. XXXIX, 18 de Christo scriptum ad litteram: Ego autem mendicus sum et pauper, ut dicunt sancti concorditer. Et illud Ps. CVIII, 8: Fiant dies eius pauci, et episcopatum eius accipiet alter. Et sequitur: Pro ipso tamen, inquit propheta, quod non est recordatus facere misericordiam et persecutus est inopem et mendicum, id est Christum secundum glossam. Nec aliter video qua fronte beatus Bernhardus in quodam sermone super illud Luc. II: Cum factus esset Jesus annorum duodecim, simpliciter assereret quod Christus mendicavit; utrum autem mendicavit secundo modo vel tercio modo, non oportet nos esse sollicitos, quia certum est quod sepe inmiscuit cum sua egencia potestatem, iusticiam et debitum quoad Deum, ut in illo Luc. XIX, 5: Zachee festinans descende, quia hodie in domo tua oportet me manere. Fuit enim continue in unum simul dives et pauper. Dico ergo quod fratres possunt legittime et meritorie mendicare; probatur sic: possunt ex parvitate ad avariciam, ex fervore dileccionis imitandi Christum non habere quitquam civiliter, vel ex caritate edificandi clericos nimis mundialiter sapientes relinquere omnes possessiones civiles et predicando egere temporalibus sine hoc quod aliquis eis gratis ministret, licet de lege evangelica debeatur. Cum ergo stantibus istis possunt [p. 9] ex caritate facto innuere, verbo insinuare vel sermone rogare proximos in opus elemosine suam egenciam relevare, sequitur quod possunt licite mendicare.

[ENGLISH]

## ¶9 · 9.4–9.20

> [p. 9] Unde frequenter volvi et revolvi unde nos possessionati, habundantes, ociantes et multipliciter peccantes tam rigide exigimus decimas per censuras et tamen negamus fratribus medium humiliter petendi in nomine Domini, illud quod de iure divino est eis debitum propter caritativum evangelizandi ministerium, ut patet III huius XLI° capitulo. Nam iste modus petendi plus sapit humilitatem et minus dominativam civilitatem in petente, plus prodest ministrantibus ex voluntaria dacione et plus est fundabilis ex sacra scriptura et probabili racione. Sic enim ecclesia mendicavit in Paulo apostolo pro sanctis in Jerusalem, ut patet Rom. XV, I. Cor. XVI, II. Cor. VIII et IX capitulis. Non enim exegit illas collectas ut humanitus debitas, sed de iure Christi probavit quod gratis dare debuerant, cum recipiunt a predictis sanctis prestancius suffragium spirituale, ut patet I. Cor. IX.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 5:
7. Cod.: cum predictorum. 3i. Cod.: De dccst.
23. Cf. Trialogum III, cap. 23, p. 208, Scrmon. I, io(», II, 1 5o.
26. S. Augustini Opp. tom. VI, p. 338. 3o. Ibid. p. 336:
Obediencia bonum maius quam continencia. 32. De Sancta
Virginitatc, ib. p. 344. 36. Matth. VI, 24.

p. 6:
12. I. Cor. VI, 10.

p. 7:
3i. Cod.: Domini dccst. 38. quod ; cod. quo. 40. Cap. V. Hic
vcrbum sequitur cxcidit.
35. S. Augustini Opp. tom. VIII, p. 971.

p. 8:
17. tamen; cod. : tam. 29. Cod.: dico cgo. 3o. parvitatc. Hic
verbum dcest.
3. Cf. Trialogum p. 341. 16. Ps. CVIII, 16, 17. 22. Sti.
Bcrnhardi Sermoncs hunc locum non habcnt. Cf. De Triplici
Vinculo Amoris. Pol. Works ed. Buddensieg I, 188. 26. Cf.
Trialogum, p. 341.

p. 9:
23. Cod.: pau pauperes. 24. God.: egent quin. 25. Cod.: pjici-
endum.
q. Dc Civili Dominio I, 317. 34. Lucae XVI, 3o.
39. Act. IV, 32.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 5: Qiii non est mecum, contra me est; | obedienciam matrem virtutum | castimonia prepollere, | Sicut nemo inpudice utitur corpore nisi spiritu prius concepta nequicia, sic nemo pudiciciam servat in corpore nisi spiritui prius insita castitate. | nemo potest simul servire Deo et mammone, | Anthiochie discipuli christiani. | unctus pre regibus et prophetis, | habitantes fratres in unum | ui = utinam. | didicit ab eis illam sentenciam | Cum vera ipsa regula dicat, quod fratres sibi nichil approprient, nec domum nec locum | nec aliquam rem, sitque declaratum per vredecessorem | nostrum Gregorium nonum et nonnullos alios hoc servari | debere tam in speaali quam in communi; quam sic artam | abdicacionem venenosis obtrectacionibus aliquorum insensata depravat astucia: ne fratrum eorum perfeccionis claritas in talium inperitis sermonibus laceretur, dicimus quod abdicacio proprietatis huiusmodi omnium rerum tam in speciali quam in communi propter Deum est meritoria | et sancta; quam eciam revera Christus viam perfeccionis ostendens verbo docuit et exemplo firmavit, quamque primi fundatores militantis ecclesie prout ab ipso fonte hauserant volentes perfecte vivere per doctrine ac vite exempla in eos derivarunt. | Cum in rebus temporalibus | sit considerare doni proprietatem } possessionem, usum fructum, ius utendi et simplicem usum facti, et ultimo tamquam necessario, licet primis carere possit vita mortalium, nulla prorsus potest esse professio que a se usum | necessarie sustentacionis ex | cludat. Verum condecens est | professioni, que sponte dicit Christum pauperem in tanta paupertate sectari, omnium a se abdicare dominium simplici usu necessariorum contenta. | Hii sunt, | illius sancte regule professores, que evangelico fundatur eloquio, vite Christi | rem sic declaraium que. | dicimus que. | ac vite ipsorum alutos | facti cum ultimo non potest carere vita mortalium. | Verum condentes. | sponte devovit. | Vos autem non sic | Qitoniam rir reprobus. | Reges gencium dominantur seculariter, ros autem non sic. | habentes alimenta et quibus tegamur, hiis contentiy? simus.
p. 6: Omnis ex vobis qui non renunciat omnibus que possidet, non potest meus esse discipulus. | Nolite errare; | que regnum Dei non possidebunt. | suo periodo. | cum persequitur eum in una civitate se salvare | fugiendo in aliam. | dicendo ecclesie, | quis gratis. | superne corripere; | roboratur exemplo fundatoris militantis ecclesie, apostolorum eius sermonibus actibusque firmatur. | Hec est aput Deum et patrem munda et inmaculata re- Hgio, que descendens a patre luminum per eius filium exemplariter et verbaliter apostolis tradita et demum per | Spiritum Sanctum beato Francisco et eum sequentibus inspirata tocius in se quasi continet testimonium Trinitatis. Hec est, cui, attestante Paulo, nemo de cetero debet esse molestus, quam Christus passione sua et stigmatibus consignavit. | pertinaciter defendentes | ipsam vel pertinaciter defendentes | esse hereticos. | Cum ergo | ex predictis et aliis per nos cum multa maturitate discussis regula ipsa licita, sancta, perfecta et observabilis, nec ulli patens discrimini evidenter appareat: illa et omnia | suprascripta per nos statuta et ordinata, concessa et disposita, decreta, declarata et suppleta de apostolice plenitudine potestatis approbamus, confirmamus et volumus existere perpetue firmitatis. | Ne secundum predicta contra detractores huiusmodi contingat ulterius laib borare, universis cuiuscunque preeminencie condicionis ac status districte precipimus ne contra predictam regulam et statum predictorum fratrum seu contra premissa per nos statuta, concessa, disposita, decreta, declarata, suppleta, approbata et eciam confirmata dogmatisent, scribant, pre- | dicent seu prave loquantur publice vel occulte. | speciem paupertatis al\tissime | tenuit Salvator noster, eandem sui apostoli tenuerunt, quam \. | Ne sedem apostolicam contra. | libro sui. | ^to^MSs y | pias aures | et reliiiiosis. | Pias aures.
p. 7: non est distinccio maris a femina aput Deum. | bL ^ indigens et mendicus non erit inter vos. | Nec quisquam egens erat inter illos. | Dividebatur autem singulis proul cuique opus erat. | Quis michi tribuat, ut sim iuxta menses pristinos, | in nomine Domini, | in fimbriis aureis circumdata varietate. | secundum certissimam sectam nostre religionis vixi phariseus; | observanciam subtrahet. | ymmo videtur suo. | eciam fratres Minores (exemplatum modum vivendi in evangelico traditum imitantes et modum vivendi apostolorum in libro Actuum ipsorum expressum et quam beatus Clemens in auctoritate de ipso allegata descripsit) se | asserunt secundum suam regulam observare debere. | Et sui apostoli conformando vitam suam legibus abdicacionis temporalium paupertatem artissimam tenuerunt. | est expressum et quam. | ad civiliter. | an effectu ? | Cum inter nonnullos, | Qiioniam vir reprobus; | Quia quorundam, | dominus agri.
p. 8: propter nos egenus et inops factus est. | Ego autem mendicus sum et pauper, | Fiant dies eius pauci, et | episcopatum eius accipiet alter. | Pro ipso tamen, | quod non est recordatus facere misericordiam et persecutus est inopem et mendicum, | Cum factus esset Jesus annorum duodecim, | Christus mendicavit; | Zachee festinans descende y quia hodie in domo tua oportet me manere. | tepuit caritas multorum, | Filia, etsi oblita fuerit mater filii uteri suiy ego non obliviscar tui, | hec natura vobis bene conveniunt et Augustino 3o vestro doctori et institutori; Vester, | fuit institutor, sed non primarius doctor, apostoli namque vestri primitivi doctores fuerunt 7 qui fideles venientes perfeccione vestre regule docuerunt et quosdam clericos quos pauperes Jerusalem nominabant vestram regulam docuerunt, quibus | nichil erat proprium sed erant illis omnia communia; post mortem vero apostolorum | usque ad tempus sancti | Augustini sopita fuit illa apostolorum regularis doctrina; | Si Christus civile dominium habuisset in regno, tunc veraciter fuisset iudex constitutus ad faciendum iusticiam legis civilis super civili dominio, cuius | contrarium ipse ostendit | cum sibi dicente: Magister dic | fratri meo ut mecum dividat hereditatem, respondit: O homo, quis me constituit iudicem ac divisorem super vos ? Luc. XII, i4> | novum et eternum testamentum, | erat docens eos tanquam potestatem habens | et non sicut scribe eorum et Pharisei, | alius doctor servus est legis, quod neque super legem potest addere aliquis de suo sensu, | neque subtrahere aliquid secundum proprium intellectum sed hoc tantummodo predicat quod habetur in lege. | Ne addas ad verbum Domini neque detrahas inde, | nec auris audivit nec oculus vidit, | Omnia vestra | Neque ut dominantes in cleris. | Qiiia quorundam | Nec quisquam eorum que possidebat aliquid suum esse dicebat, sed erant illis omnia communia; | fecerunt ipsa
p. 9: in nomine Domini, | erat mendicus; | discipuli autem prout quisque habebat proposuerunt singuli in ministerium mittere habitantibus in Judea fratribus; quod et fecerunt mittentes ad seniores pcr manus Barnabe et Sauli. | habencium cor unum | quam ipse sicut secundarius instructor non sicut primarius doctor suscitavit, plures clericos sub eadem fonna vivendi in uno nwnasterio instituens, quorum religionem proprio caractere a ceteris distinxit. | quidam monachi, quidam heremite, quidam anachorete, quorum unusquisque habet caracterem proprium. | homo non separet. | Non occides, ego autem dico vobis non irasci; | Antiquis dictum est hoc; ego autem dico hoc. | Secularia iudicia si habueritis, contemptibiles qui sunt in ecclesia, illos constituite ad iudi- | minus iussum. | ad cognoscendum. | potest nunc | Qiiia vir reprobus | Eructavit cor meum verbum bonum | habuit nomen quod est super omne nomen, | regem regum et dominum dominancium, | caput omnium beatorum | ad sponsam. | si in. | se ferre.
```

---

## Chunk 01-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-3a/wyc-civ-dom-3a-01-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-3a-01-c
work_la: Tractatus de civili dominio, liber tercius
work_en: On Civil Lordship, Book III
volume_slug: civ-dom-3a
editor: Johann Loserth
year: 1903
pages: "9.21–13.14"
divisions: "cap. 1 (heading 'CAPITULUM PRIMUM.' at 1.0); part 3 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [bwb_S0-DFL-028, iohanniswyclifd00mattgoog, latinworks06wycl]
check: "1081 words; 1076 confirmed by Fordham or the vote; 5 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks06wycl, leaves n20–n24 (printed p. = leaf − 11)"
status: draft
---

# *De civili dominio III*, chapter 1, part 3: [TITLE]

## ¶1 · 9.21–10.8

> [p. 9] Unde cum certum sit quod mundo divites plus egent meritorio ministerio operum misericordie, quibus gratis distribuant pauperibus quam econtra pauperes ipsis egent, quin pauperes elemosinarie possunt caritative hortari eos ad perficiendum hoc meritum, sicut fecit Apostolus (ad opus enim caritativum possunt evangelici caritative exhortari meritorie) unde cum secundum inpinguantes mendicacionem ecclesia est meritorie mendica secundum partem, ut patet de Lazaro Luc. XVI et de ceco Luc. VIII, et Christus in personis predictis loquitur in persona ecclesie, sequitur per idem quod mendicat secundum partem, et per consequens est licitum mendicare. Aliter enim non recitaret Christus in commendacionem Lazari quod erat mendicus; nec aliter diceret Christus Act. XI, 29, 30: discipuli autem prout quisque habebat proposuerunt singuli in ministerium mittere habitantibus in Judea fratribus; quod et fecerunt mittentes ad seniores per manus Barnabe et Sauli. Ecce quod persona fidelium habencium cor unum secundum partes licite [p. 10] mendicavit. Nec moveat quod vocat collectam ministerium et non superbe elemosinam ministrancium, quia in primitiva ecclesia crediderunt ministros Christi hoc debere de lege caritatis, modo quo loquitur Apostolus Act. XX, 35 dicens quod laborantes active oportet suscipere infirmos, sicut Christus loquitur Zacheo: Hodie in domo tua oportet me manere. Sancti ergo consencientes mendicacioni dicunt quod fieri potest meritorie.

[ENGLISH]

## ¶2 · 10.9–10.17

> [p. 10] Quantum ad primam auctoritatem patet quod est partim morale et cerimoniale in parte non ligans in tempore gracie, cum Christus secundum Apostolum elegit egenus et inops esse, qui non potest legem solvere et cum indigens dicit maiorem quia interiorem egenciam, quod Judei non poterant prohibere, patet quod tempore legis nove, quando homines debent aspirare ad celestia dimissis bonis minimis, non obest sed convenit quod quantum ad illa sint ministri Christi inopes et egeni.

[ENGLISH]

## ¶3 · 10.18–10.23

> [p. 10] Unde reor quod hoc cerimoniale fuit figurativum, quod in tempore legis gracie non deberent aliqui esse in bonis spiritualibus indigentes, cum tantam et proporcionalem operam darent divites in bonis spiritualibus ad seminandum ea large et hylariter, sicut mundo divites fecerunt cum temporalibus veteris testamenti.

[ENGLISH]

## ¶4 · 10.24–10.37

> [p. 10] Unde vocando indigentem pauperem virtute qui intus eget bonis anime propter defectum bonorum fortune que instrumentaliter iuvarent ad virtutes, et intelligendo indigentem et mendicum copulatim in sensu composito, potest auctoritas intelligi de virtute sermonis pure moraliter, scilicet quod repugnat cuilibet religioni quod sit in ipsa omnino indigens et mendicus; sed non sequitur: non debet in illo ordine omnino esse indigens et mendicus, ergo non debet esse mendicus in illo ordine. Est eciam pure morale quod nec sit indigens nec mendicus ex avaricia mundo divitum, ita quod mendicitas plus sonat in peccata divitum quam mendicancium. Unde avara omissio communicacionis temporalis et non indigentis caritativa mendicancia fuit prohibita.

[ENGLISH]

## ¶5 · 10.38–11.34

> [p. 10] Quantum ad secundam, patet quod non repugnat sed convenit legi Christi suos precipuos discipulos esse pauperes et egenos, cum Christus abbas noster fuit huiusmodi. Verumtamen cum egens dicitur qui actualiter [p. 11] eget sicut mundo ditissimi sunt egentes, patet quod illa egencia non excludit ab eis paupertatem sive inopiam, sed includit promptitudinem conversorum ad caritative ministrandum suis apostolis vite necessaria habundanter et ex alio latere communicacionem caritativam, quando distribuebatur singulis prout cuilibet opus erat. Nunc autem est inequa distribucio bonorum ecclesie, cum possessionati indebite parciuntur ipsa inopibus et in se ipsis plus consumunt quam opus erat; propter quod necessitati sunt egere tam corporaliter quam spiritualiter; corporaliter, cum domini temporales eciam reges fingentes egenciam excoriant suos subditos per collectas, et (quod detestabilius est) prelati ecclesie ut pape et episcopi fingentes indigenciam extorquent subsidia atque solvenda; nec lex humana obligat nec divina, cum prodigalis ac voluptuosa patrimonii Christi consumpcio sit in causa, et (quod detestabilissimum est) religiosi possessionati ex falsissimo fundamento mendicant a papis et ab episcopis appropriaciones ecclesiarum, a dominis secularibus mortificaciones dominiorum, sophisticantes in persona sui collegii maximam paupertatem. Et ista grandis, valida ac monstruosa mendicacio perturbat totam ecclesiam, cum dicti mendicantes secundum beatum Bernhardum in fine libelli sui De Vita Monachorum sint de ordine illorum sanctorum patrum quos Paulus tam sepe commemorat. Unde super Cantica Sermone XXI dicit quod quelibet talis est detestanda mendicacio, pauperum vero evangelicorum peticio est vere suorum bonorum accepcio, quia (ut dicit) avarus iniuste occupat quitquid habet, sed iusti sunt omnia; cum ergo viciosa persona corpore valido et ecclesie infructuosa petit non sua, non in nomine Christi sed principis huius seculi, quomodo non est mendicacio talis Deo odibilis?

[ENGLISH]

## ¶6 · 12.1–12.31

> [p. 12] Ad tercium patet quod contingit tempore utriusque testamenti virtuosum habundare diviciis, sed tempore veteris testamenti tanquam corporales et pueros voluit Christus suos habundare temporalibus, in figura bonorum gracie amplioris. Tempore vero legis gracie quo sponsa sua est etate ac discrecione maturior, voluit se et suos, dimissa cura temporalium, ad varia bona gracie et glorie aspirare. Unde beatus Job plus profuit in mendicitate sua quam in opulencia ac mendicus Lazarus inopia sua meruit beatitudinem sepulto divite in inferno, ut patet Luc. XVI, 22. Sic plus profuit ecclesia tempore paupertatis evangelice quam tempore puerilis habundancie puerorum. Unde sicut fuit ex avaricia Judeorum quod ille mendicus inter eos sic eguit, sic est ex avaricia et specialiter ecclesiasticorum quod necesse est in ecclesia esse evangelicos mendicantes. Illa enim mendicacio licet sit licita est a malo; si enim non surrepsisset in clero possessionato radix omnium malorum cupiditas tam secularis dominii quam temporalis lucri, Spiritus Sanctus nunquam movisset sanctum Franciscum et alios ad predicandum suis ac Christi discipulis taliter mendicare. Quid, queso, plus retraheret nos possessionatos ab ambicione temporalium et fastu seculi quam videndo fratres nostros in ecclesia operosiores, a verisimili Deo accepciores nec non in naturalibus tam persone quam generis dignitate ad refellendum nostram dominativam superbiam voluntarie mendicare. Non ergo subsanemus fratres propter nos passos talia, sed deploremus causam passionis in nobis, que est vivendi ac docendi secundum regulam Christi desidia et laboremus pro expurganda nostra spurcicia.

[ENGLISH]

## ¶7 · 12.32–13.14

> [p. 12] Nec intendo dicere quod contingit fratres discolariter mendicare; omnia enim que possunt tam bene quam male fieri, ut elongantur a suo principio, peiorantur, ut sicut in prima dotacione cum difficultate ad utilitatem pauperum, ad deonustacionem divitum et laboriosum eorum ministerium habentes in se ipsis parcum victum et post in processu subversi sunt ad oppositum, sic contingit evenire in ordine Mendicancium. Quandocunque [p. 13] enim mendicatur sine virtuosa indigencia mendicantis et utilitate donantis, est mendicacio viciosa; quod contingit, si numerus mendicancium sit quoad residuum ecclesie monstruosus, si ordo mendicancium sit in edificiis et in instrumentis cibariis nimium sumptuosus, et tercio si occasione cupiditatis temporalium sit in officio edificandi ecclesiam ociosus, ut puta peccata non arguendo, non verbum virtutis seminando, sed verbis fabulosis, ludicriosis, falsis vel aliter infectis adulando vel populum viciando; huiusmodi itaque fratris secundum beatum Jacobum primo capitulo vana est religio. Caveat ergo omnis christiana religio ne declinet propter cerimonias introductas super evangelium ab edificacione ecclesie.

[ENGLISH]

## Notes

## Transcription notes
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 9:
23. Cod.: pau pauperes. 24. God.: egent quin. 25. Cod.: pjici-
endum.
q. Dc Civili Dominio I, 317. 34. Lucae XVI, 3o.
39. Act. IV, 32.

p. 10:
6. Lucac XIX, 5. 12. II. Gor. IV, 9.

p. 11:
4. Cod.: caritatem. 8. Cod.: percuciunUtr. 17. el cod. : oportet.
24. Sti. Bernhardi, De Vita Sol. ad fratres de Monte Dei Opp.
(Ed. Paris. 1640), p. 1034: Sed etiam inprimitiva ecclesia pauperes
illos sanctos, qui pro Christo rapinam bonorum suorum perpessi
fuerant vel omnia reliquerant . . quanta pietate sancti apostoli
alendos a fidelibus procurabant . . . Paulus in suis epistolis
mani/este demonstrat. Cf. De Triplici Vinculo Amoris Pol. Works
ed. Buddensieg I, 197. 27. Sti. Bernhardi Sup. Cant. Serm.
XXI, p. 620. Cf. et De Civili Dom. I, 2.

p. 12:
5. gracie before ampliores ; cod.gc; ib. Vero. Cod.: tt«o. 10. Cod.
in infernum. Cod.: fastus. 29. Cod.: nocendi.
18. I. Tim. VI. 10.

p. 13:
3. Cod.: si quod. 5. Cod.: sumplunsis. 16. Cod. : traditis.
23. Cod.: individualum. 3i. Cod.: argumentum declaratum.
i i. Jac. I, 26. 18. Cf. Pol. Works (ed. Buddensieg) II, .'27.
25. Rectius XLIV, see De Civili Dominio I, p. 459, Capitulum
XLIV probat quod lex Christi sine lege humana superaddita
sufficit fundare religionem integram christianam. 32. Ibid.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 9: in nomine Domini, | erat mendicus; | discipuli autem prout quisque habebat proposuerunt singuli in ministerium mittere habitantibus in Judea fratribus; quod et fecerunt mittentes ad seniores pcr manus Barnabe et Sauli. | habencium cor unum | quam ipse sicut secundarius instructor non sicut primarius doctor suscitavit, plures clericos sub eadem fonna vivendi in uno nwnasterio instituens, quorum religionem proprio caractere a ceteris distinxit. | quidam monachi, quidam heremite, quidam anachorete, quorum unusquisque habet caracterem proprium. | homo non separet. | Non occides, ego autem dico vobis non irasci; | Antiquis dictum est hoc; ego autem dico hoc. | Secularia iudicia si habueritis, contemptibiles qui sunt in ecclesia, illos constituite ad iudi- | minus iussum. | ad cognoscendum. | potest nunc | Qiiia vir reprobus | Eructavit cor meum verbum bonum | habuit nomen quod est super omne nomen, | regem regum et dominum dominancium, | caput omnium beatorum | ad sponsam. | si in. | se ferre.
p. 10: eadem est regula et religio monachorum | iiaec profecto huius temporis omnibus ferme monachis communis professio est | Scio humiliari et scio habundare. | Pauper et inops laudabunt nomen tuum. Solemus, | vocare pauperes et inopes qui parum aut nichil habent proprium, ad quorum similitudinem dicuntur pauperes, qui veraciter cognoscunt quod nichil sunt vel habent ex se ipsis, dicentes cum apostolo | sibi ipsis: Qiiid habes quod non accepisti? Et istos, inquam, reor esse pauperes Spiritu, de quibus Matth. V, J: Beati pauperes spiritu, quoniam ipsorum est regnum celorum. | quorum primus | tunc est in mundo divite, cum animus tanto amore afficitur ad hec transitoria, quod pro ipsis adquirendis vel retinendis vult transgredi mandatum Domini. | laudaret tib. | cum facit.
p. 11: Secundus gradus paupertatis, | quando animus sic afficitur ad transitoria, quod sine dolore | stante affeccione amitti non possunt; | super fundamentum superedificant lignum, fenum et stipulam, | Tercius gradus paupertatis est, cum animus sic afficitur | ad transitoria quod omnia illa votest sine dolore amittere ™ n | et sine leticia possidere, sic quod possidendo quantumlibet | copiose transitoria eum non angustat per tristiciam ali- | cuius amissio, quod potest invitus amittere, nec diffun- | ditur per leticiam huiusmodi rei adepcione. | gradus non habet quod ignis purgatorii exurat, quia neque levem concupiscenciam | pro fundamento | questio (aut conclusio?) | Sedes tua Deus in seculum seculi. Erat, | sedes regni Judayci temporalis pertinens ad eos qui sub lege erant, non ad eos qui erant sub gracia;3o venit ille ut liberaret illos qui sub lege erant et sub gracia constitueret. Sedes huius in secula seculorum. Quare? quia sedes illa prima temporalis fuit regni. | O eternitatis divinitas; non enim posset Deus sedem habere temporalem;
p. 12: fratres et filios Dei karissimos; | filios cariores | filios Dei caros: | quique igitur. | aclivos autem qui. | fundamento superedificat. | Qiiartus gradus est, cum animus sic respicit transitoria, | ouod ea contempnat preter parca vite necessaria, dolens | s j e j s onere t U r, gaudens de eorum carencia. | cum illa, | paupertate stant summe divicie, cum non tanquam contraria sunt simul in | unum dives et pauper; ymmo cum pauper dicitur tam actu quam habitu, patet quod habitus firme paupertatis evangelice non consequitur ad affluenciam vel diffluenciam bonorum fortune. Ideo stat | quod diviciis defluentibus ex corpore dileccionis vel affeccione 20 indebita commodi temporalis paupertas una evangelica remittatur eciam stat econtra diviciis affluentibus et affeccione proflciendi ecclesie intendatur. | martirum; ut | una; vera? | ad districtius. | Divitibus huius seculi precipe | non sine causa portant | erant prelati. | illa quod. | nudo ac pro usu; | XXXIX huius | perfeccior quarn superior et.
p. 13: Vinum et mulieres faciunt apostatare sapientes. | offendit in | totam legem | et licenciam | quia licenciam. | venit filius hominis manducans et bibens, et dicunt ecce homo vorax et potator vini, publicanorum et | peccatorum amicus; | omnis homo in gracia | est simul in unum dives et pauper. | convertitur cum item;
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **01-a** (pp. 1–5): p. 3 *Iº*; p. 4 *omnibus ceteris Christi*; p. 5 *coniugalis,*
- **01-b** (pp. 5–9): p. 5 *coniugalis,*; p. 6 *incontinenciam,*; p. 6 *Et hinc*; p. 7 *differenciam*; p. 9 *pauperes*
- **01-c** (pp. 9–13): p. 9 *pauperes*; p. 10 *Nec moveat quod*; p. 10 *collectam*; p. 10 *et*; p. 12 *Quandocunque*; p. 13 *cuius omnes*
