# Translation brief: blasphemia 11-a–11-c

You translate these 3 chunk(s) of Wyclif's *Tractatus de blasfemia* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/blasphemia/wyc-blasphemia-11-a.md chunks/blasphemia/wyc-blasphemia-11-b.md chunks/blasphemia/wyc-blasphemia-11-c.md` once and fix what it reports.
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

# TRANSLATOR CARD — one *De blasphemia* chunk

This card replaces reading CONVENTIONS, the pilot and Thakkar in full: it is their working core.
Adapted from the *De apostasia* card (2026-12-24; first-chunk review on `01-a` pending). Read it, then `GLOSSARY.md`,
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

*Tractatus de blasfemia*, ed. Michael Henry Dziewicki (Wyclif Society, 1893), from the plates of archive.org
`latinworks02wycl` (**leaf = page + 43**; leaf images in `text/blasphemia/raw/leaves/`). The twelfth book of
Wyclif's *Summa theologie* (MS C's rubric, p. 1 foot: *Incipit liber de blasfemia duodecimus in ordine*); it follows
*De apostasia* (book XI), which it quotes (pp. 48, 202, 220, 224: the English of that work is on this site at
`/apostasia/`). Dziewicki first put it in late 1383 and then settled on the **latter half of 1381** (Introduction,
pp. vii–viii): a long digression pleading for the rebels of the Peasants' Revolt as recent (pp. 190–200), *hoc anno*
at p. 267, and the recent Oxford condemnation of Wyclif's eucharistic teaching (pp. 89, 247). He calls *cruciatum
langwidum infinitum* (pp. 156, 191) meaningless and the text corrupt there: translate what is printed and note it.
Modern accounts date the work 1381–82: the headnote gives the editor's date, the modern one `[verify]`. No English
translation is known.

Chunk ids: `01-a …`, eighteen chapters, each headed `CAPITULUM PRIMUM.` … `OCTAVUMDECIMUM.` Some chunks are long
because the edition prints long unbroken paragraphs: never split one. p. 270 prints an italic rubric inside the
column (*Septem inprecaciones ad tutelam regni Anglie per eius proceres exequende*): a sub-heading of its chapter,
translated as such. p. 288 ends with the scribe's colophon (*Explicit hoc opusculum circa penthecostes sub anno domini
1432° …*): translate it, and say in a **T** note that it is the copyist's, not Wyclif's.

- **The treatise.** Blasphemy (with simony and apostasy, the three sins against the Trinity) as "foolish detraction
  of the Lord's honour", and its root placed in the Roman curia and the higher clergy: the pope as antichrist, the
  twelve "daughters of the horseleech" in the clergy (p. 54), the friars; the sacrament of penance and auricular
  confession (chs. VIII–XI); excommunication and the "tortores" of the Church; the Peasants' Revolt and the rich
  clergy's taxes; the friars' eucharistic teaching; seven petitions for the defence of the realm (p. 270). A
  **treatise** in the first person, polemical and often sharp: render its edge, never soften or heighten it.

**Five manuscripts collated, sigla A–E** (Introduction, pp. v–vi, read on the plates 2026-12-24). ⚠ **The sigla are
NOT those of *De apostasia*:**
- **A = Vienna cod. 4514** (described in Pollard's *De off. reg.*, Int. p. XXIX): the MS **copied for the text**, and
  "the worst of all"; the copy needed "a complete revision", and Dziewicki "very often" adopts the readings of B and C.
- **B = Trinity College Dublin C. 1. 24** (= F of *De apostasia*): "a very good MS."; collated by the editor himself.
- **C = Vienna cod. 1343** (= A of *De apostasia*): at least as good as B, by the end of the work.
- **D = Vienna cod. 3933**, **E = Vienna cod. 3935** (= B of *De apostasia*): collated for **chapters I–II only**, then
  set aside as unimportant (the foot carries D and E only to chapter III).
- Two Prague MSS (Chapter Library C 73; University III F 11) were not collated.

**The editor's text** is a revision of A against B and C. He did not record differences of spelling or word order,
nor *igitur* for *ergo*, *et* for *atque*: "I drew the line only at the smallest difference of sense." In the margin:
folio sigla (`29ᵃ`, `37ᵇ`) and his scripture references; in the text, `|` bars at folio changes. None of these is in
the Latin.

**Variants: list, don't note** (the *De apostasia* first-chunk ruling). A variant that does not change the English goes
in the Transcription notes' variant list only; a **T** note only where a reading changes or sharpens the sense. Target
≤ 1 note per 70 Latin words.

**The page foot** (in your brief as "apparatus", by page) is keyed by **line number** (`2. succincte C.`;
`21—23. et per consequens … A.`), not by figures: count the line in your scaffold's `page.line` ranges. Tiers: the
readings, then Dziewicki's notes, in English (`3. I should have preferred the other reading …`) or naming sources
(`12. St. Aug. Enarratio in Ps. CXLVI (Migne, t. XXXVII, p. 1899).`): use the sources for the LEDGER (`editor`) and the
English notes as the editor's judgement (quote or summarise them where they bear on the English). `deest` = omitted
by; `pro` = reads instead; `corr.` = corrected.
⭐ **The OCR of the foot lost or garbled 460 entries on 116 pages.** They were read from the plates and stand in your
brief under each page's OCR, after the line "[Read from the plate …]": **where the two differ, the plate-read entry
governs.** Never write that a page "has no foot" or "no entry" for a line without looking at the plate foot.
⚠ The printed line numbers count the heading line on chapter-opening pages (the 5 stands beside the fourth body line):
the Latin's line numbers follow the print, and a variant keyed to line N may sit on the line next to it: find it by
its words.

**Side-notes: not reproduced.** The margin is a running English abstract by the editor (~11,700 OCR lines), as
on every B+ volume: not translated or shown; the headnote says so once. ⛔ Never cite it as the text; it may be cited
as the editor's construal ("the editor's margin").

**Transcription notes, margin matter:** never copy raw margin OCR. ONE clean line: "**Margin matter not
reproduced:** the editor's scripture references (Matt. 9:3; Acts 12:23) and English abstract; the folio sigla
(29a)."
**A variant that reads like garbage is usually the manuscript's own misreading**: read the plate foot before
calling the OCR garbled.
⭐ **Wyclif's *De divinis officiis*** (if cited) is usually Rupert of Deutz (PL 170), sometimes the pseudo-Alcuin text
(PL 101): check both (the *De apostasia* finding).
⚠ **Canon-law citations name the chapter by its incipit** (*capitulo X: Si quis*; *Inter querelas, 23, 9, 4*): after
a title or *capitulo*, two or three words that look like a clause are usually the canon's opening words: italicise
them as a title and say so in the note.
⚠ **Wyclif's book and chapter numbers for his own works** (the *Summa*: *De blasphemia* is book XII, *De apostasia* XI)
may count on from earlier books (as in *De off. reg.*, where his chapter = this book's + 32): check a "capitulo N" of
his own before glossing it, and give the book's own chapter in the note.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against the Fordham e-text and a three-scan OCR vote; residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/blasphemia/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/blasphemia/raw/leaves/nLEAF.jpg`,
  LEAF = page + 43 padded to four digits: p. 1 = `n0044.jpg`). **The editor's printed text governs** (as for the
  Loserth and Poole volumes; the manuscripts-outrank-the-print rule is Harris's volumes only): translate it
  unless it will not construe; then the manuscript reading (A–F) at the foot that gives the sense → translate it + **T**
  note; a compelling emendation → translate it + **T** note "(our emendation)"; a needed word → `[supply]` +
  **T** note "our supply" (standing rule, 2026-10-02); neither → translate the print and flag it. Never smooth
  nonsense into sense. Report every such case. ⚠ Where the print follows B against A (or the reverse) and the
  other reading changes the English, give it in a **T** note. *in marg. alia manu* = a later hand: **T** if it
  touches the English.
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
   Wave 1 (01-a, first-chunk review): *anticristus* Antichrist (capital) · *carte plumbate* leaden charters (bulls) · *complices* accomplices · *effeminati* the effeminate (Isa. 3:4) · *costree* = Chosroes (editor) · 4.33 B *20°* read (T note) · full list in GLOSSARY.
   Wave 2 (01-b–01-e): *fideles fratres* faithful friars (C note: brethren) · *Ecclesiastici 5* = Eccles. 5:3 (English keeps Wyclif's title, note) · 16.8 stray ‘ removed (ink fleck, plate) · full list in GLOSSARY.
   Wave 3 (02-a–02-c): *grossus decretista* crude decretist · *logica baptiste* (see GLOSSARY) · *cantus novellus* new chant · editor's emendations *numinis* 25.31, *obiurgavit* 23.18 kept as printed (T notes) · full list in GLOSSARY.
   Wave 4 (02-d–03-a): *blaterator* babbler · *tradicio cesarea* the Caesarean tradition (endowment) · *defalcare* cut down · emendation *Cristus* 42.13 (ours) · editor's readings against all MSS kept (36.1, 38.10, 39.21, 45.8; T notes) · full list in GLOSSARY.
   Wave 5 (03-b–04-b): *refuga* deserter · *affidacio* pledge · *patrimonium crucifixi* the patrimony of the Crucified · *calende diaboli* the devil's calends · 51.9 *directicare* = set straight (our conjecture, T note) · 49.24–25 Jerome without *non facit* in the print (plate), translated as printed · full list in GLOSSARY.
   Wave 6 (04-c–05-b): *coniugacio* coupling · *interpellacio* plea · *vocatus* so-called · *archicristiani* arch-Christians · *maioritas* greatness (row; wave 5's 'caesarean superiority' a contextual exception) · 71.10 B *6°* = the Sext read (T note) · full list in GLOSSARY.
   Wave 7 (05-c–06-b): *tortor* torturer · *simialis* apish · *angariare* compel (Douay 'force') · emendation *abbatis* 78.35 (ours; editor's margin, cf. 88.2) · 82.33 *elacionem* kept (BC *eleccionem*, T note) · full list in GLOSSARY.
   Wave 8 (06-c–07-b): *peripsimata* offscourings (Douay) · *superintendens* overseer · *legius* liege · *consensus sextuplex* sixfold consent · 98.10 [excommunicates] supplied (ours, T note) · 101.18 *prescitus ignorat* = plate · full list in GLOSSARY.
   Wave 9 (07-c–08-a): *penitencia* penance throughout chs. VIII–XI (sacrament and sorrow alike; C note at 111.6) · *auriculacio* whispering in the ear · bt slips fixed on the plate 106.11, 107.30 *seduccione*, 107.31 *maledicciones* · full list in GLOSSARY.
   Wave 10 (08-b–08-d): *penitenciarius* penitentiary · *penitencia pecuniaria* money penance · *discolus* froward (Douay) · emendation *ecclesia* 126.32 (ours) · 122.5 BC *5°* read (T note) · full list in GLOSSARY.
   Wave 11 (09-a–09-c): *coaccio / cogere* compulsion / compel · *de bene esse* of well-being · *parificacio* putting on a level · Ps. 36:5 *revela* = Reveal (against Douay, the argument turns on it; G note) · 131.33 BC *22°* read · full list in GLOSSARY.
   Wave 12 (10-a–10-d): *descriptibilis* definable · *propositi* provosts · *generacio localis* local generation · *penitere* repent (merged row) · 149.1 *penitenciarius* (ours), 147.5 B *dolere*, 156.4 BC *123* read (T notes) · full list in GLOSSARY.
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
  Wyclif's doctrine of the eucharist or his judgement of the religious orders is right.
- **Every identification** other than scripture checked with bible.py gets a ledger row in your report
  with a status: `editor` (a source the editors name), `to-verify` (from memory: every
  patristic, scholastic or canon-law identification you did not read in this session), `verified` (you
  read the source text this session: say where; local PL at `~/patrologia/sources/pl/tei/`). ⛔ Never
  pass memory off as verified. Id `F<chunk>-<n>` (`F01a-1`; ⚠ `F`, since `A` is *De apostasia*, `B` *De civ. dom.* III, `D` the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*, `L` *De civ. dom.* I, `O` *De off. reg.*), cited
  in the note: "(LEDGER F01a-1)". Give canon law in modern form (C. 23 q. 7 c. 1) and say the form is ours.
  Expect above all: Scripture; **Gratian** (the *De penitencia* distinctions on confession, D. 1 and D. 5–6; the
  excommunication causes C. 11 q. 3, C. 24 q. 3; D. 40 c. 6 *Si papa*) and the Decretals (*Omnis utriusque sexus*, X
  5.38.12, on annual confession; *Inter querelas*; appeals); the *Glossa ordinaria* (on *De pen.* D. 5: its five opinions
  on the institution of confession, p. 128); Augustine (*Enarrationes in Psalmos*, *In Ioh.*), Chrysostom (and the
  *Opus imperfectum in Matthaeum*), Gregory, Jerome, Bede, Bernard, Anselm, Grosseteste ("Lincolniensis"), Richard
  FitzRalph ("Ardmachanus", against the friars), Possidius' *Life of Augustine*, Higden, Aristotle; and Wyclif's own works
  (*De apostasia*, cited pp. 48, 202, 220, 224, live at `/apostasia/` with its page anchors; *De ecclesia*; *De
  potestate pape*; *De civ. dom.*; *De simonia*; `sources/ia-ocr/`). Each is `to-verify` until read. ⭐ The LEDGER
  already holds ~11 rows naming *De blasphemia* from other volumes (grep `De blasph` in LEDGER.md): reuse them.

## Model of register

`pilots/wyc-ecclesia-01a.md` (De ecclesia pp. 1–5) is a reviewed model of register and note style: read
it for that only (it predates some GLOSSARY rulings; **GLOSSARY governs**). **The first chunk, `01-a`**,
carries the `## Headnote` for the whole volume (CONVENTIONS §12 order: occasion, text, the work's move, where it
is answered; date, editor, the five manuscripts collated (A the copy-text and the worst; B and C the best; D and E for
chapters I–II only), the side-notes not reproduced), each unverified claim marked `[verify]`; ~300 words at most. The
editor's date is the latter half of 1381 (Introduction, pp. vii–viii); the modern dating (1381–82) is `[verify]`. ⛔ Not the card's summary: "the move" is how the
treatise *builds* its case.

## Transcription notes

The variant list is either complete against the page-foot apparatus or headed "selected"; none that affects the
English may be left out. A run the front matter says "stood by rule" is identified here (page.line and the printed words), never "not identified": the coordinator lists them in your brief's header or you find it by the Latin. Plate readings and fixes to the Latin (stray stops that were ink flecks) are recorded
there.

## Side-notes

None: the editor's English margin is not reproduced (see The volume).

## Finish

1. `status: translated` in the front matter (nothing else changes there).
2. `.venv/bin/python scripts/w3/lint.py chunks/blasphemia/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 1512 rows these chunks use; the full file is GLOSSARY.md)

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
| via / patria | the way / the homeland | *Beatitudo patrie* → "the blessedness of the homeland". Pilot. The earthly sense (one's native country) is also "homeland"; a note where it matters (*Dial.* 54.2). |
| corpus Christi misticum | the mystical body of Christ | |
| mater nostra | our mother | Church as mother is the governing figure of *De ecclesia* I. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | Ruled 2026-09-28 (4 sites). |
| apocrifa; apocrifus | apocrypha; apocryphal | Wyclif applies it to the saints' chronicles as well as to books outside the canon. Ruled 2026-09-28 (6 sites). |
| sacerdotes vulgares | common priests | The adjective; kept apart from *vulgares*, "the common people". Ruled 2026-09-28 (2 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| exempcio | exemption | Ruled 2026-10-02 (*Eccl.* 9). |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.3, 3.30). |
| panis / vinum | bread / wine | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.8). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| missantes | mass-priests | Priests hired to say masses; pejorative. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 15.25). |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 14.29, 15.17). |
| tegumentum | covering | The sacrament as the body's sign or covering. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.11). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 29.23). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.23–25). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| dies artificialis | the artificial day | Sunrise to sunset, against the natural day. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 95.2). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| curia Avinonica | the Avignon curia | Beside *curia romana*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 107). |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.1). |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.27). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| pena talionis | penalty of retaliation | The accuser's penalty in canon law. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 156.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| usus (ecclesie) | use | A church's customary practice or way of speaking, and by play its liturgical Use. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.25 ff.). |
| sanctificacio | sanctification | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 189.6). |
| eukaristia | the Eucharist | Capital as the sacrament's name; the adjective *eucharistic* lower case. Ruled 2026-11-07 (Wilson, "i agree"; conformed through the volume); kept apart from *sacramentum (altaris)*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 196.29). |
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
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| vicarius deitatis / vicarius humanitatis Christi | vicar of the Godhead / vicar of Christ's humanity | King and priest respectively (*Dial.* 2.14–16; *Off. reg.* 13, 137). Pilot. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| appropriare; appropriacio | to appropriate; appropriation | Canon law: a parish church annexed to a college or house. Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| sacramentalia | sacramentals | Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| legalitas | legal standing | Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). Ruled 2026-09-28 (coordinator, delegated). |
| graduacio; graduati | CONTEXTUAL: graduation / gradation; graduates | Academic "graduation" (Dialogus, 4 sites); of rank or lordship (*graduacio dominii*, *Pot. pape* 293.33, 297) "gradation". Ruled 2026-09-28; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| indulgencie | indulgences | Ruled 2026-09-28 (7 sites). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| apostasia; apostata; apostotare | apostasy; apostate; apostatize | *De apost.*: the breaking of the *liga* of Christ's religion; *apostota* is the MS spelling of *apostata*. Kept apart from *apostasia monastica* (the monk's vow). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| blasphemia | blasphemy | With simony and apostasy the three sins against the Trinity (*Apost.* 1.2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| religio (Christ's) | religion | The observance of Christ's law (*Apost.* 2.4), against *religio privata*. Ruled 2026-12-01 (coordinator, delegated; *Apost.* 01-a). |
| habitus corporalis | the bodily habit | The religious' garment; kept apart from *habitus* (moral, of faith, the Lombard's, having). Ruled 2026-12-01 (coordinator, delegated; *Apost.* 4.2). |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| claustrales | cloisterers | Ruled 2026-09-28 (20 sites). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| thema | theme | The scripture text of a sermon. Ruled 2026-09-28 (2 sites). |
| frater | friar (of the mendicants) / brother | By context. |
| possessionati | the possessioners | Endowed religious. |
| satrapa | satrap | CONTEXTUAL: derogatory of church-court officials wielding delegated power (T. p. 378 n. 58); neutral of the king's great men and counsellors (*Off. reg.* 03-b/c, ruled 2026-11-28). Keep the word; note it at first occurrence per work. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| curia romana | the Roman curia | Ruled 2026-09-28 (*Dial.* 7.8; 5 sites). |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. Ruled 2026-09-28 (*Dial.* 7.5, 7.8). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| humidum radicale / fluens | radical / flowing moisture | The physicians' terms. Ruled 2026-10-02 (75.19). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). Ruled 2026-10-02 (145.19). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). Ruled 2026-10-02 (*Eccl.* 162–165; as earlier chunks). |
| insolubilia | insolubles | The logicians' paradoxes of self-reference. Ruled 2026-10-02 (*Eccl.* 175.11). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| facinus | misdeed | Wyclif equates it with "felony" (239.13, 239.21). Ruled 2026-10-02. |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| leges ecclesie | the laws of the church | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.20, 1.23). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iustus / iniustus | just / unjust; (as persons) the just man / the unjust man | ⛔ Not "righteous / unrighteous" (Poole's word, given once in a G note at the volume's first occurrence). Keeps *iniustus / iniuste / iniusticia* one family in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (see its row). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| fama / infamis / famatus | reputation / disreputable / reputed | The subject of *Civ. dom.* I ch. 8. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| servus (*Civ. dom.*) | servant | Paired with *dominus* and *minister* (Mark 10:44; Douay). Kept apart from *servitus* (servitude) and *servicium* (service). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). CONTEXTUAL (coordinator, stage 9, 2026-11-24): of goods, gifts, being, the community of goods → share / sharing; of church communion (with the excommunicate, the faithful in the sacraments, chs. 38–43 and the registrum) → communicate (with) / communion. |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| usibile | usable thing | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| iugum proprietatum | the yoke of properties | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| caritas obiectiva / subiectiva | objective / subjective charity | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| esse essenciale | essential being | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| sompnus / sompnium | sleep / dream | Kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| ewangelici methaphysici | the gospel metaphysicians | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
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
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dux (exercitus) | general | the pope as general of the church militant. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarius (noun, *Civ. dom.*) | proprietor | The adjective row (proprietary) stands; as a noun, "proprietor". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius ad rem / ius in re | right to a thing / right in a thing | The canonists' pair (*ius ad bonum aliquod vel in illo*, 1.21; *in re habet*, 1.17). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| bona fortune / nature / gracie | goods of fortune / of nature / of grace | The scholastic triad; singular "a good of fortune". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## C. Logic, disputation, metaphysics

| Latin | English | Note |
|---|---|---|
| argumentum topicum | topical argument | Merely probable, not demonstrative. Ruled 2026-09-28 (4 sites). |
| medium inductivum | a middle term that leads on | Ruled 2026-09-28 (*Dial.* 25.5). |
| ars obligacionis | the art of obligation | The disputation genre *de obligationibus*. Ruled 2026-09-28 (2 sites). |
| assumptum | the assumption | The premiss taken for the argument. Ruled 2026-09-28 (3 sites). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| predicamentum | category | The Aristotelian category; never "predicament" (*Dial.* 92.1: the standard member of a category). Ruled 2026-09-28 (coordinator, delegated). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| fallacia | fallacy | Ruled 2026-09-28. |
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
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| respondetur | the reply is | Ruled 2026-10-01 (Wilson). |
| glosare | to gloss | Interpret so as to remove the difficulty (T. p. 366). |
| sophisma | sophism | A proposition that can apparently be proved and disproved (T. p. 360 n. 10). |
| successivum / permanens | successive entity / permanent entity | T. p. 368 n. 31. |
| ens / esse / essencia | a being / being (existence) / essence | ⚠ *Esse* is ambiguous; note when it matters. |
| universale; ydea | universal; idea | |
| ampliacio | ampliation | Logical term (T. p. 364 n. 23). |
| metaphisica | metaphysics | *Inter omnes metaphisicas* → "among all the metaphysics": he counts the doctrine of the church as one (T. p. 368). Pilot. |
| liberum arbitrium | free choice | The scholastic term, not "free will" (*voluntas*). Ruled 2026-09-28 (*Dial.* 4.15). |
| ex fide | as faith teaches; with a genitive, from the faith of [scripture] | "It is of faith", on scripture's authority. *Ex fide scripture / duplicis testamenti* → "from the faith of scripture / of the twofold testament". Ruled 2026-09-28 after a census (30 sites in the *Dialogus*). An adjective works like the genitive: *ex fide catholica* → "from the catholic faith". Not the formula when a verb or participle governs *ex* (*racio capta ex fide* → "reason drawn from faith", epil-a). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sentencia | CONTEXTUAL: teaching / sentence | The position taught, incl. Falsehood's (*tua sentencia*, "your teaching"). Not "sentence" for a position taught. Ruled 2026-09-28 (51 sites in the *Dialogus*). A judicial sentence (of excommunication) is "sentence", with a **C** note (*Eccl.* 221.33, 2026-10-02). |
| evidencia | evidence | "Proof" only where it names a demonstration, with a note. Ruled 2026-09-28 (41 sites). |
| concessio | grant | Of property or privilege. Ruled 2026-09-28 (5 sites). |
| reditus | revenue(s) | Ruled 2026-09-28 (23 sites). Exception: *Dial.* 18 (ch. 9 n5), *reditus* = the clergy's "return" (to wealth), on *revertatur* 15.9 / *redire* 15.21; the note gives "revenue" as the alternative. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| formido (*sine / cum formidine*) | misgiving | The scholastic "fear of the opposite" that qualifies assent; "fear" only where it is plainly the emotion. Ruled 2026-10-01 (19 sites in *De ecclesia*; first 5.24). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. Ruled 2026-10-01 (*Eccl.* 21.27). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| influxus / influere | inflow / flow in | The head's inflow of grace into the members; not "influence" (which renders *influencia*). Ruled 2026-10-02 (33–34). |
| glosa | gloss | The noun beside *glosare*. Ruled 2026-10-02 (52.10). |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. Ruled 2026-10-02 (60.18). |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). Ruled 2026-10-02 (73.11). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). Ruled 2026-10-02 (*Eccl.* 104.23 ff., 107.23). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| falsigraphus | false writer | The one who sets out false figures or texts. Ruled 2026-10-02 (*Eccl.* 9). |
| iugum | yoke (a pair) | Ruled 2026-10-02 (*Eccl.* 202.9 ff.). |
| subintelligere | understand as implied | Recurs through *Eccl.* 12. Ruled 2026-10-02. |
| compossibilis | compossible | Ruled 2026-10-02 (271.13). |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| dimittere / dimissio (*naturam*) | lay aside / the laying-aside | Letting go the assumed nature, so the union would be dissolved. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 2.23). |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). Ruled 2026-10-22 (Wilson; *Incarn.* 5.15). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.8). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). Ruled 2026-10-22 (Wilson; *Incarn.* 7.1) as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| approbati doctores | approved doctors | Kept apart from *probabiles doctores*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 13.3). |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 14.11). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 24). |
| nedum | not only | "Let alone" where the sense is a fortiori. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21, 24). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| individuum | individual | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 35.7). |
| machina (*mundi*) | frame | "The frame of the world". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 35.1). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| unio | union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 39). |
| universitas creaturarum | the totality of creatures | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| dos immortalitatis | dower of immortality | Of the glorified body. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.24). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| communicacio ydiomatum | communication of idioms | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.1). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| forma totalitatis | form of totality | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.7). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| construccio synecdochica | synecdochic construction | Beside *synecdochica locucio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.5). |
| carneus / carnalis | fleshy / carnal | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.21). |
| ampliativus | ampliative | Beside *ampliacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 57.29). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| proditor | traitor | CONTEXTUAL: "the traitor" = Judas (*Incarn.* 64.3, ruled 2026-10-22); one who betrays king or realm (*Off. reg.* 03-c, *prepositi … regnorum proditores*). Ruled 2026-11-28 (coordinator, *Off. reg.* wave 6). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| peiorare / peioracio | make worse / worsening | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65–68). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| solvere / solucio (of the union) | loose / loosing | Except inside a Douay quotation (John 10:35 "cannot be broken"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| insolubilitas | inextricability | As *insolubiliter*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| medium (logical) | middle term | Of a syllogism; elsewhere "means" by context. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| intricaciones sophistice | sophistical entanglements | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 82). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| illusor | deceiver | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| illusivus | deceptive | Beside *illusor*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 92.9). |
| predicacio synecdochica | synecdochic predication | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.27). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| faccio | making | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.6). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 107, 116). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| significatum | significate | Kept apart from *signatum* "thing signified". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 111). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| exclusiva | the exclusive [proposition] | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 116–117). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| exceptiva | exceptive [proposition] | Beside *exclusiva*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.31). |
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
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 146.33). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| filiacio | sonship | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 154–155). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| negacio (constituent of the person) | negation | The moderns' account: a person = nature + negation of dependence. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161–162). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.25). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| mocio / motus (paired) | motion (*mocio*) / movement (*motus*) | Only where Wyclif pairs them; otherwise "motion". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 180). |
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
| mocio progressiva / motus progressivus | progressive motion | Locomotion. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 205.28). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| nomen appellativum | appellative name | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.29). |
| imposicio primaria | primary imposition | Of a term's first assignment to signify. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 214). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| negacio preposita toti | a negation placed before the whole | The negation governing a whole proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 103.21). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 1.4–2.5, review b1). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| predicacio ydemptica / tropica | identical / tropical predication | The treatise's key pair; *tropica* kept apart from *figurative*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.21). |
| remanencia (panis) | the remaining (of the bread) | Verb *manere* "remain". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.21). |
| substancia | substance | Beside *substancia prima / secunda*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.14). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| esus / manducacio (corporalis / spiritualis) | (bodily / spiritual) eating | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.5). |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.4). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| mixtum; mixta | mixed body; mixed bodies | The compounds of the elements. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 42.23, 44.10). |
| illusio | illusion | Kept apart from *decepcio* "deception". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 57.10, 57.24). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| cedere (in) | give way (into) | Of the bread passing into the body. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 58.3, 60.9). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| convincere; conviccio | prove conclusively; conclusive proof | Of an argument that compels assent; "convince" never; of a witness or liar shown guilty, "convict" (*Euch.* 01-c). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 78.10, 79.10–12, 85.27). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| essencialiter | essentially | A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.7). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| insolidus | unsolid | Of the modern doctors' fantasy. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 143.20). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| localiter | locally | A mode adverb, one word; beside *dimensionaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 148.29). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
| ponderacio | weighing | Beside *ponderositas* "heaviness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.17). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.4). |
| sensus tropicus | tropical meaning | As *sensus* (of words) "meaning". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 217.22). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| verba adiectiva | adjectival verbs | Grammar: set against the substantive verb *est*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 230.22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| predicatum infinitum / finitum | infinite / finite predicate | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 235.29). |
| infinicies | infinitely many times | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 237.10). |
| dos subtilitatis | dower of subtlety | Beside *dos immortalitatis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 243.28). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.9–10). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| vicissitudo | alternation | Of discrete angelic time. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 251.5, 255). |
| argumentum temptativum | tentative argument | Aristotle's *peirastic* argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 256.4). |
| quando (the category) | the when | Beside *ubi* "where". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 260.23). |
| quandalitas | whenness | The abstract of *quando*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 268.6). |
| quoad | with respect to | The qualified side of *simpliciter* (*a quoad simpliciter*, 2.13); ⛔ not "as regards", "towards", "before". *Ad homines* "with regard to", kept distinct. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| ut sic | as such | The reduplicative qualifier (*caret, ut sic*), never dropped. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| opus extrinsecum; ab extrinseco | outward work; from without | Against the interior act (intention). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

## D. False friends and ordinary words that mislead

| Latin | English | Note |
|---|---|---|
| cautela | wile | Not "caution"; *cautela diaboli*, the devil's wile. Ruled 2026-09-28 (8 sites). |
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| illabi | to flow into | Ruled 2026-09-28. |
| sub divo | in the open air | The refrain of cap. 21. Ruled 2026-09-28 (10 sites). |
| affectare | to desire | Kept apart from *affeccio*, affection. Ruled 2026-09-28 (3 sites). |
| racio vitalis / raciones vitales | living reason / living reasons | God's eternal reasons as living, against dead money; kept apart from raciones exemplares / seminales. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| in seculo | in the world | Life outside the cloister (*Apost.* 29.29: *vivere vitam apostolicam in seculo*, against *claustrales*); the *seculum* row ("the age") governs elsewhere. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3). |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| apostolici (plural noun) | apostolic men | those who rule as the apostles did, purely by the gospel law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| cum illis paribus | other things being equal | Wyclif's form of ceteris paribus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| iustificacio impii pro munere | the justifying of the wicked for a gift | Isa. 5:23; iustificare here is to declare the guilty just, against the ruled bring to justice. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| ius politicum | politic right | the right carried out by seculars, adjective of the ruled politici. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| connexio (amoris) | attachment | the bond of the affections, not the ruled logical conditional. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| primi gradus fructus | first degrees of fruits (first-fruits) | the annates; C note, print possibly corrupt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| multatus | the one fined | participle of the ruled multacio, fine. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| lis, litium (licium) | lawsuits | genitive plural spelled licium; kept apart from the ruled licium thread (wave 13). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| confinium | borderland; confinia (adj.) border on each other | Poole's frontier figure (note to 202.30). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| servitus civilis / libertas civilis / libertas perfecta | civil servitude / civil liberty / perfect liberty | the ruled servitus (laboris) servitude extended to the pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| munus a manu / a ministerio aligena | a gift from the hand / a gift from a foreign service | Gregory's kinds of simoniacal gift; ledger L28b-2. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| divisio immediata | immediate division | a division without a middle; beside the ruled immediatus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| ex traduce | by descent | transmission from parent to child. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| regnicole | inhabitants of kingdoms | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| vendicio (venditio) | sale, selling | not vendicacio (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| exaccio / exigere | exacting / exact | the vice of ch. 38; not extortion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| clavis consciencie | the key of conscience | the first of the two parts of the judicial power, in the court of penance. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| clavis non errans | the key not erring | the schoolmen's clave non errante. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| virtus regitiva / custodia regitiva | ruling power / ruling custody | the king as the heart of the body politic; virtus by its power row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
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
| correptor | reprover | agent noun of corripere (reprove); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| anathema / anathematisari | anathema / be anathematized | the exclusion from the mystical body, set against excommunicacio (exclusion from the sacraments); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| purificaciones | churchings | the purification of women after childbirth; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| repetere / repeticio | reclaim / reclaiming | as earlier chunks (06-b, 12-a), no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| tentivus (servicium tentivum) | service of tenure | the service by which a tenant holds of his chief lord (tenere de ... ut capitali domino); a hapax here, C note 42-d n. 14; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| egere (for egerere) | to void | the laxative image; C note 42-e n. 6; Latin doubt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ostensive | ostensively | by direct demonstration; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| inferribiliter | in the order of inference | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| eutrapolia | eutrapelia | Poole: Latin version facetudo; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ternarius | threesome | beside quaternarius (the four). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ex certa sciencia | of certain knowledge | papal formula; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| ficticie | by a fiction | second-hand marginal adverb, sense uncertain. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| esse primum / esse secundum | first being / second being | a thing's existence against its being the case; the ground of "sin is catholic". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| catholicus, catholicum (of truths and things) | catholic | every truth is catholic; kept "catholic", never "universal". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| scriba Scripture | scribe of Scripture | the human writer as scribe of the inspired sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 28, proposed by the translator). |
| respublica | commonwealth | no row; the political body the law of Christ rules. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| correpcio (lex correpcionis, unqualified) | reproof | the corripere / correpcio row applied; correpcio fraterna stays fraternal correction in the same paragraph. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| moralia / iudicialia / cerimonialia | moral / judicial / ceremonial [precepts] | the schools' division of the old law; legalia has a row, these do not. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| sensus (Scriptura sufficiens in sensu) | meaning | kept apart from sentencia (sense) in the same sentence, by the sensus (of words) row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 29, proposed by the translator). |
| restancia | remainder | obscure; the rest of the law of Christ (alternative: resistance), C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| similitudinarius (locucio) | by likeness | Augustine's per similitudinem against per proprietatem. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| sentenciacio (iudicis) | the pronouncing (of a judge) | the noun of the sentenciare row (to pronounce). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| testium deposicio | the deposition of witnesses | ch. 4's first claimed ground of lordship. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| predicabilis (veritas) | preachable | ch. 12's things preached by the holy doctors. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| completivus | completive | the law of Christ completive of all laws. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| pene addicio | consignment to a penalty | the addicio row (consignment) extended from servitude to penalty; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 30, proposed by the translator). |
| dispendere (bona ecclesie) | dispense | the giving out of church goods (simony, ch. 28). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| operabiliter (prophetare) | in act | prophecy by a sensible sign (ch. 35, 256–257). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| conclusionaliter | by way of conclusion | registrum formula. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 31, proposed by the translator). |
| vicarius dei | vicar of God | vicarius Christi and vicarius deitatis have rows; this form had none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| racio | aspect (the respect under which a predicate holds) | CONTEXTUAL: aspect here; account/reason elsewhere per existing rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificare / honorare | honour (Latin kept where Wyclif argues from the difference) | Douay renders both honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| honorificencia | honouring | effectual honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 1, proposed by the translator). |
| tradicio (of an office) | appointment (the handing over of the royal office) | Ambrosiaster's sense; kept apart from tradiciones humane, traditions. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| servus a condicione / a ministracione | servant by condition / servant by ministering | the division the chapter rests on; ministracio by the existing ministering row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor sensibilis / insensibilis | perceptible / imperceptible honour | by the sensibilis and insensibilis rows; the two kinds of greatness the chapter divides. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| potestas informis | unformed power | after fides informis; power without lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| honor vicarius | vicarial honour | after potestas vicaria. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 2, proposed by the translator). |
| tyrannisare / discolisare (pair, 18.7, 18.9) | plays the tyrant / turns froward | verbs made from tyrannus and discolus; tyrannisare has a row, discolisare none. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| bone fidei possessor | possessor in good faith | the lawyers' term; kept apart from possessio as such. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| presul | bishop (the prelate who pronounces) | kept apart from prelatus, prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| tradicio (of a blessing, Ambrosiaster) | handing-on | the minister's handing on of grace; the row tradicio (of an office) appointment does not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| sacralia | sacred things | beside sacramenta; not tagged sacramentalia, which is a different word. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| arguere (persons) | argue against | kept apart from redarguere (rebuke) and corripere (reprove), all three in one series. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 3, proposed by the translator). |
| honorancia | honour-giving | the act of honouring; kept apart from honorificencia, honouring, which has a row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| honoranter | honouring him | adverb of honorare; Michael speaks to the devil with honour. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| conneccio (of offices) | conjunction | the joining of clerical and lay office in one man; the rows connexio attachment and conditional do not fit. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| tenentes (imperatoris) | tenants | those who hold of the emperor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| glosatores | glossators | the canonists who gloss the decretal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 4, proposed by the translator). |
| virtus nutritiva / sensitiva | nutritive / sensitive power | beside the ruled virtus regitiva, the soul's powers applied to prelates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| vir duplex | a double man | the prelate with order and without virtue; kept literal for the play on dupliciter. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| parvipensio | slighting | making little of (the dignity of the order). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 5, proposed by the translator). |
| defensores | defenders | the second estate beside the ruled seculares domini. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| pugnatores | fighters | the second estate in the closing sentence. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| prodicio | treason | the noun beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| proditorie | traitorously | the adverb beside proditor. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| fructuarius | usufructuary | beside the ruled ususfructus; the lords keep the lordship. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| dispensabilitas | dispensability | the ground that allows a dispensation from the law. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| complecio (milicie) | completion | fulfilment of the spiritual soldiery; not complexion here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| satrapa (of the king's counsellors) | satrap | without the row's reproach: bishops as counsellors, the king's great men; a CONTEXTUAL flag may be wanted. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 6, proposed by the translator). |
| versibilia (bona) | movable | temporal goods movable against adiacencia, goods attached by civil title; B visibilia. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| sciencie lucrative | the lucrative sciences | the two laws against theology; recurs in Wyclif. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| simultas (voluntatum) | oneness (of wills) | read from simul, not the classical feud. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 7, proposed by the translator). |
| consensus (quintuplex) | consent | the five kinds of consent; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| consiliacio / consiliarius | counselling / counsellor | second kind of consent. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| obediencia / ob audiencia | obedience / ob-audiencia, a hearing | the etymology Wyclif argues from. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| comunio sanctorum | the communion of saints | no row; kept apart from communicacio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
| claustraliter | in the cloister | adverb of claustrales. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 8, proposed by the translator). |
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
| taciturnitas | silence | silence as a species of consent, the canonists' maxim. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| heresiarcha | heresiarch | beside hereticare; Sergius, the impugners. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| apostasia monastica | monastic apostasy | founded on the monk's vow, Wyclif's charge. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| auctor | author | the one whose primary power increases (augere) the work; ground of auctoritas. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 11, proposed by the translator). |
| perfeccioritas | greater perfection | the editors' correction; comparative abstract kept apart from perfeccio. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| secundo prepositi | superiors in the second place | under Christ, who claims authorization as his own. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| lex de debito | the king's law of debt | the action of debt against an extorting prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| supposicio nominis | placing of the name | order of names in a list (Peter first); not logical supposition, C note. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 12, proposed by the translator). |
| presulatus | presidency | Isidore's office given to princes; kept apart from presul bishop and prelatus prelate. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| iusticiarius | justiciar | the king's officer through whom he gives a duchy; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| pars (domini) | portion | Douay's word in Lam. 3:24 and Num. 18:20, kept through the Isidore and Jerome quotations beside sors lot. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| ewangelisantes | preachers of the gospel | tagged under the evangelizans row (spelling variant); inside Ps. 67:12 Douay them that preach good tidings. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| maioritans (gracia) | a grace that makes greater | participle of the maioritas family; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| vicaria servitus | vicarial servitude | the sacramental ministry, against auctoritas; beside honor vicarius. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 13, proposed by the translator). |
| manerium | manor | kept apart from maneries kind. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| ordinarii | the ordinaries | bishops and their officials as judges ordinary; no row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 14, proposed by the translator). |
| fulmen / fulminare / fulminacio | thunderbolt / fulminate / fulmination | Wyclif's figure for excommunication; fulminate already used in civ-dom-1 38-a, 40-c. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| cauterium / cauterisare | cautery / cauterize | excommunication as the last medicine. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| infamia | ill fame | the noun beside the fama row (infamis disreputable); kept apart from diffamacio ill repute. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 15, proposed by the translator). |
| presentacio / presentare | presentation / present | to a benefice. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| multacio / multare | fine (noun) / fine | beside multatus (the one fined) and demultare (mulct). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| primi fructus | first fruits | annates. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| sacra pagina | the sacred page | scripture, in the decretal. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| prohibens (noun) | what hinders | the removens prohibens sense. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| comunitas | community | not the commons (plebs). Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| christus Domini | the Lord's anointed | printed Cristi domini; C note gives the editors' reading. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 16, proposed by the translator). |
| lex armorum | law of arms | the customs of war; Wyclif's three laws from scripture. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| diffidare | defy (renounce fealty) | the feudal defiance of a liege. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| usurpative | by usurpation | the devil lord by usurpation, beside nuncupative. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| impertibilis | indivisible | the liege cannot be parted between two lords. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| ministerium sacramentale | sacramental ministry | the pontiff's ministry, against works of mercy. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 17, proposed by the translator). |
| gracia ambasiandi | by grace of an embassy | foreign envoys as lieges while in the land. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| vescibilia | eatables | what foreigners are licensed to have of the kingdom. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| luciferinus | luciferine | pattern of Lucifer's pride. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| conventiculum | conventicle | the houses of the orders; not pejorative here. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 18, proposed by the translator). |
| iuramentum sensibile confusum / distinctum | perceptible oath, indistinct / distinct | the oath sworn by a body as a whole against one sworn by each person; built from the sensibilis and confusus rows. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| porisma luciferinum | Luciferian porism | the friars' principle that a community is not punished for one member's sin. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
| deus mixtus | a mixed god | the curialists' claim for the pope, turned by Wyclif. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 19, proposed by the translator). |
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
| emplastrum (stercorum) | plaster (of dung) | temporal goods as a dressing for the wound of sin. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| scola Cristi | the school of Christ | suffering wrongs as Christ's lesson; recurs. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 22, proposed by the translator). |
| contestacio | attestation | the bishops' confession turned into witness to the world. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| precepta neutra | neutral precepts | under the in neutris row. Ruled 2026-11-28 (coordinator, delegated; *Off. reg.* wave 23, proposed by the translator). |
| dispendium; dispendiosus | loss (Latin kept where the pun on dispensacio carries the argument); costly | Hugh's definition of dispensation turns on it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| obligacio (of an order) | obligation | what distinguishes the orders in species. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| patriarche (of the orders) | patriarchs | the founders, so named by their followers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| strictitudo | strictness | the founders' particular austerities. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| regulacio (ordinum) | regulation | the pope's claim over the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| comitiva | company | the honest company an alleged apostate keeps. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| episcopium | bishopric | the see as an office, beside status episcopalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| mensura / numerus / pondus | measure / number / weight | Wis. 11:21, measure appropriated to the Father. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| libertas merendi | liberty of meriting | what the vow of obedience takes away. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 2, proposed by the translator). |
| fratrifactor | friar-maker | Wyclif's coinage for the recruiters of the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| subintroductus (of the order of friars) | brought in | Gal. 2:4's word for the false brethren; keeps the echo (C note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| diffidere | distrust | kept apart from the ruled diffidare (defy); C note gives defy as possible. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| argumentum probabile | probable argument | from common opinion, as the probabiliter row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium iocosum / officiosum | the jocose lie / the officious lie | Augustine's kinds of lie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendacium / adulacio / detraccio | lying / flattery / detraction | the three sins of the tongue the chapter treats. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| peccatum omissionis / commissionis | sin of omission / sin of commission | the first two apostasies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| opera misericordie corporalis / spiritualis | works of corporal / spiritual mercy | Matt. 25 and the contemplatives. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| excusacio | excuse | the friars' three excuses for silence. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| demonium meridianum; spiritus meridianus | the noonday devil; the noonday spirit | Ps. 90:6 (Douay). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| spiritus erroris | spirits of error | 1 Tim. 4:1 (Douay), read of the religious and clerics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| religio communis | the common religion | Christ's religion against the private religions. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| ordo generalis / privatus | the general order / the private order | substance and quality figure. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| species (of an order, signa et speciem) | outward form | kept apart from the sacramental, sensible and logical species rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| discrasia | distemper | an ill mixture of humours (ABD distrasia). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| episcopari | be made a bishop | friars raised to bishoprics. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 3, proposed by the translator). |
| mendici validi | sturdy beggars | the able-bodied beggars of the statutes; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitanei (of an order) | captains | the friars' leaders, pejorative; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| particularitas (ordinis) | particularity | the separateness of an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| insolubile (singular) | an insoluble | tagged under the insolubilia row; the row could list the singular. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| fratrifactus | the man made a friar | the pair of fratrifactor. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| confederacio / confederare | confederacy / confederate | lay people bound to an order. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| dignificare | make worthy | se ipsum dignificat per graciam prevenientem. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| sciencia experimentalis | experimental science | the editor ties it to the charge of sorcery. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| adversancie | oppositions | iurgia et adversancie. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| capitales ecclesie | heads of the church | the great men of the church. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 4, proposed by the translator). |
| perfidia | perfidy | the second attack; A reads blasfemia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| figura distancialis / presencialis | distant figure / present figure | Wyclif's pair for the type and the sacrament. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| corpulencia | bodiliness | Augustine's vitalis corpulencia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subiectum predicacionis / mutacionis (transmutacionis) / veneracionis | subject of predication / of change (transmutation) / of veneration | the threefold subject the argument of ch. IV turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| subieccio | subjection | Peter's subjection against Porphyry's subject. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| descensus (a termino stante mobiliter) | descent (from a term standing mobilely) | the logicians' descent under mobile supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pulsio / traccio / veccio / vertigo | pushing / pulling / carrying / whirling | Aristotle's four kinds of motion by another. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| sanguisuga | horseleech | Douay, Prov. 30:15. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| confessus (noun) | penitent | the one who confesses to the friar. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| pater spiritualis | spiritual father | ACD pater familias. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 5, proposed by the translator). |
| consideracio (fidelium) | consideration (of the faithful) | Wyclif's gloss on the doctors: the accidents are by themselves only in the faithful's act of attending. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| expergefacere | awaken | the accidents awaken the soul to consider the sign. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| communicatores | communicants | Grosseteste's word for those who receive; kept apart from the Civ. dom. sharing row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita animalis / spiritualis | the animal life / the spiritual life | the pair the De divinis officiis passage turns on. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| vita media (of the Word in the sacrament) | the life between | kept apart from the Civ. dom. row vita media (the middle life). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 6, proposed by the translator). |
| millenarius (sextus millenarius) | millennium (the sixth millennium) | Augustine's reckoning of the thousand years; recurs through ch. 6–7. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| ligacio / solucio sathane | the binding / the loosing of Satan | Apoc. 20; the time of the loosing is Wyclif's frame for the sign-worshippers. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| forma verborum | the form of the words | scripture's words as they stand, against glosses that keep a sense and deny the words. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| corporaliter motiva | bodily moving | sense doubtful (moving the senses bodily?); a ruling would fix it. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| genus generalissimum | most general genus | the pair of the ruled species specialissima. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| forma accidentalis | accidental form | the pair of the ruled forma substancialis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| similitudo | likeness | one of the three words of the objection (forma, species, similitudo); Douay keeps likeness. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| ecclesie extere | foreign churches | presumably the alien priories (note). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 7, proposed by the translator). |
| cum istis paribus | other things being equal | 07-b rendered it "with these his peers" in another sense; one rendering by sense. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| principale sacramentum | the principal sacrament | the sacrament of the altar as chief of the sacraments. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| status exproprietarius | the propertyless state | under the exproprietarii row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| anathematicus / anathematizatus | anathematized | under the anathema row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| incipere / desinere (per remocionem aut posicionem de presenti) | begin / cease (by removal or positing of the present) | the logicians' exposition of incipit and desinit. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| transsubstanciare | transubstantiate | the verb under the transsubstanciacio row; here the adversaries' supposition. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| communicare (bodily: one food in two bodies) | share | CONTEXTUAL row; physical sharing, C note. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 8, proposed by the translator). |
| fallacia figure diccionis / fallacia accidentis | the fallacy of figure of speech / the fallacy of accident | Aristotle's two fallacies; under the fallacia row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| intercise; situs intercisi | discontinuously; interrupted sites | a spirit in places with gaps between. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| triplex veritas | the threefold truth | exemplified in scripture, worked out by infallible reason, known by assent. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| predicacio a signo / signacionis | predication from the sign / of signification | beside predicacio secundum causam. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| lex imperialis | imperial law | beside leges cesaree and the pejorative lex cesarea; untagged. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 9, proposed by the translator). |
| subiectaliter | subject-wise | an accident is its subject subiectaliter vel subiective significative, not essencialiter. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| species (vocatas species, of food) | spices | the spiced comfits eaten with drink; kept apart from species (of bread and wine). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| evidencie arundinee | reed-like evidences | the devil's three frail proofs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 10, proposed by the translator). |
| superfluere / superflue | be superfluous / superfluously | the economy argument (deus nichil agit superflue). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| compendiose | economically | nature acting by the shortest way; dispendiose wastefully its pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| quantificacio / qualificacio | quantification / qualification | the informing as act; quantum / quale rendered quantified / qualified. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| deteccio (predicacionis formalis) | stripping bare | sense uncertain; the editor's margin reads an abstract predication of the form. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| per se notum | known of itself | under the per-se row; the self-evident principle. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| meditullium (temporis) | middle span | the time after Christ's millennium. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 11, proposed by the translator). |
| fundamentum / fundamentaliter | foundation / fundamentally | kept apart from subiectum / subiective: quantity grounds a quality, the substance is its subject; the reply turns on the pair. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| corporeitas | corporeity | the bodily quantity the sacrament is held to be; beside crassitudo thickness, altitudo height. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| quantitas communis / successiva | quantity in common / successive quantity | against one permanent individual quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| materiatum | what is made of matter | the effect of the material cause. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| descensivus | descending | tending downward, of a heavy body. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 12, proposed by the translator). |
| intendi / remitti; intensio / remissio (of a quality or form) | be intensified / be remitted; intension / remission | the degrees of a quality; kept apart from the remissio row (of sins). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| partes intensive | intensive parts | degrees of a form taken as parts that can lie together. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| consecratores accidentis | consecrators of the accident | Wyclif's name for the sign-worshipping priests. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| predicacio secundum materiam vel subiectum | predication according to matter or subject | Wyclif's answer to the three ways; beside the predicacio rows. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| significancia (panis et vini) | signifying | beside signancia (its row). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| oppositum in adiecto | an opposite in the adjunct | the qualifier contradicting what it qualifies. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 13, proposed by the translator). |
| difficultare | encumber | paired with illibertare; the church made hard to move in. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| illibertas | unfreedom | the noun beside illibertare (rob of liberty). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| Christianismus | Christendom | the whole body of Christian peoples. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| supersubstancialis pontifex | supersubstantial pontiff | Christ, after the panis supersubstantialis of Matt. 6:11. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| inpossibiliter / possibiliter | impossibly / possibly | the mode of a proposition, kept as adverbs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| plurificacio | plurification | one thing made many. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| solucio declarativa | declarative solution | beside the solucio row (resolution). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| panis sacramentalis | sacramental bread | Wyclif's defined term (quid nominis, 180.17–20). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 14, proposed by the translator). |
| actus exercitus / actus signatus | the act exercised / the act signified | the logicians' pair the nominalists use to gloss the philosophers; recurs. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| faccio duplex | twofold making | under the faccio row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| virtus regitiva (sangwinis) | ruling power | beside iusticia regitiva ruling justice. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| impositor | imposer | the one who imposes a term to signify, beside imposicio primaria. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| ewangeliste (of the adversaries) | evangelists | ironic; the four opponents writing on the Eucharist. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 15, proposed by the translator). |
| statuicio | statute | human statute or election, beside eleccio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| interpres | interpreter | the one interpreter of scripture in each country, against the pope's claim. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| capitatus (ecclesia capitata) | headed | pairs with acephala / incapitata. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| contrata (contratta) | region | the lands converted by other apostles. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| lex conversionis | the law of conversion | conversion of a proposition; tagged under the conversio (of a proposition) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| predicacio essencialis | essential predication | Wyclif's formalis / essencialis pair; tagged under predicacio secundum essenciam / formalis. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| construccio intransitiva | intransitive construction | beside the intransitive row and predicacio ydemptica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| translacio / transferre (in sacramentum) | transferring / be transferred | Bede's word, kept apart from conversio and transsubstanciacio. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| terminus a quo / ad quem | the term from which / the term to which | the terms of the eucharistic change. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 16, proposed by the translator). |
| adverbia transcendencia | transcendent adverbs | vere and realiter, which say the analogical mode of being; beside the nomina transcendencia row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| demonstracio propter quid / quia | demonstration propter quid / demonstration quia (Latin kept) | the pair of the noticia quia / propter quid row; the print's semicolon splits demonstracio from quia. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| demonstracio ostensiva / ducens ad impossibile | ostensive demonstration / demonstration leading to the impossible | the logicians' division; beside the ostensive row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| evidencia demonstrativa / probabilis | demonstrative evidence / probable evidence | the second and third of the threefold evidence (faith first); beside evidencia topica. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| modus essendi virtualis / spiritualis / sacramentalis | the virtual / spiritual / sacramental mode of being | the three modes of the body in the host, against the substantial, bodily and dimensional modes in heaven. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| generacio signorum | the generation of signs | the sect of the signs (16-a: generacio signa querencium, the generation of those who seek signs). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 17, proposed by the translator). |
| accepcio (of the bread into the union) | taking | the union of the bread with the body, below the hypostatic union; kept apart from the accepcio personarum row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| virtuosus | virtuous | kept for the play with virtus Christi (the virtues of Christ's soul). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| intercisus (verba intercisa) | broken off | words cut down from a longer sentence; kept apart from the intercise (situs intercisi) row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 18, proposed by the translator). |
| religio primeva | the first religion | Christ's religion before the orders; primeva (BCD primitiva) first, primitivus early. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| perpetuitas (sectarum / votorum) | perpetuity | the perpetual private religions and the perpetuity of vows (the editor's foot 238.23). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| votum fatuum / stultum | foolish vow | the vow that binds against the liberty of Christ. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| obediencia ficta | feigned obedience | the obediences vowed in the orders. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| appropriate (a Christo descendere) | as its proper source | true religion comes from Christ as its own. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 19, proposed by the translator). |
| regulariter (Rupert's sense) | according to rule | Gregory compiled the antiphonary in due order; the row's "as a rule" would misread it (n. 2). Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| maioritas (observancie) | the greater degree | of the new rite's observance above the virtues; as the maioritas obediencie row. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| singulum (multorum) | the single [thing] of many | the body one and the same for each of many hosts. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| magnitudo virtutis | greatness of power | what the body has in the host in place of quantity. Ruled 2026-12-01 (coordinator, delegated; *Apost.* wave 20, proposed by the translator). |
| declamativus (peticio) | by outcry | the third kind of begging, asking aloud (sermone rogare, 8.39). Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| mendicancia | mendicancy | the beggar's condition, kept apart from mendicacio begging and mendicitas beggary. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| firmarius | farmer | one who holds land at farm, among those who owe human debts. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| sanctimonia | holiness | here the holiness of temperance and chastity; sanctimonia also means chastity, C note. Ruled 2026-12-01 (coordinator, delegated; *Civ. dom.* III wave 1, proposed by the translator). |
| experimentatores | those who try them | those who make trial of the private orders; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| correccio ab extrinseco | correction from outside | kept apart from correpcio (reproof) under the corripere row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| seculum (against religion or the cloister) | the world | as the ruled in seculo; the row's the age would misread declinare ad seculum and fama seculi. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| specifice / in specie / differencia specifica | specifically / in species / specific difference | the logical species of an order within a genus; kept apart from the row species (of an order) outward form. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| stat (with an infinitive) | it is possible | the recurring modal of the chapter (stat papam dispensare); no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| institutor (secundarius) | founder (secondary founder) | Comestor's institutor set against doctor; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| frater Minor | Friar Minor | the Franciscan title, applied to any poor and humble Christian. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| viri Belial | men of Belial | the opposite degrees to the sons of God; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| curiales | courtiers | the pope's household in Bernard; no row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 2, proposed by the translator). |
| connexio virtutum | the connection of the virtues | the scholastic doctrine; neither connexio row (logical conditional; attachment of the affections) fits. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| fundator (collegii, ordinis) | founder | the lay founders of endowed houses, whose right to take back goods the chapter argues; institutor (founder of an order) already has its row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| correpcio evangelica | evangelical reproof | by the correpcio row; the reproof of Matt. 18:15–17. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| correpcio triplex | threefold reproof | Matt. 18:15–17. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| racio meriti / racio merendi | the ground of merit / the ground of meriting | what makes an act meritorious; racio's CONTEXTUAL row (aspect) misleads here. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| opus supererogacionis | a work of supererogation | by the supererogacio row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| precepcio / consulcio | precept / counsel | nouns of precipere / consulere, kept with consilium / preceptum. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| exemplans (divina) | [the divine nature] as exemplar | beside the exemplaria row. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| forma artificialis / naturalis | artificial / natural form | art's form added to nature's. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrasia / inproporcionalitas | distemper / disproportion | the physician's figure for the church's health. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| numeralis (proporcionalis) | [proportional] number | adjective used as noun. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| discrecio (bonorum fortune) | dividing | the sharing out of goods, not discretion. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 3, proposed by the translator). |
| universalitas / diuturnitas / difficultas (obediencie) | universality / lastingness / difficulty | the three grounds on which obedience is praised, worked through in order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| actus neutri | neutral acts | under the neutra / in neutris rows; tagged neutra. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| precipere ex racione / secundum racionem / preter racionem | command from reason / according to reason / beside reason | Hugh of St Victor's three kinds, kept apart. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| trahere in consequenciam | draw into an inference (C note: make a precedent) | keeps the consequencia row (inference, never consequence). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| cenobite / heremite / anachorite | cenobites / hermits / anchorites | the three kinds of monk. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| monstruose | monstrously | Wyclif's recurring charge (monstruosa secularitas; monstruose occupent rectorias). Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 4, proposed by the translator). |
| status innocencie | the state of innocence | recurring; untagged. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| iusticia originalis | original justice | tagged under iusticia; the title by which Christ had all things. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| generalis vicarius | general vicar | Peter as Christ's deputy head of the order. Ruled 2026-12-05 (coordinator, delegated; *Civ. dom.* III wave 5, proposed by the translator). |
| dominatus (perfect of dominari) | exercised lordship | tagged under dominari; kept apart from the noun dominatus lordly rule. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| imperium (Christ's, beside imperator) | command | by the imperium row; Douay empire kept inside Isa. 9:6–7 (61.11–12, 65.20–21). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| proprietas (a distinctive mark: excellencia proprietatis, proprietate excellencie) | property | neither ownership nor the divine-person property; G note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| in habitu (against in actu, of a kingdom held) | in habit | tagged under habitus; a right held but not exercised; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| dominacio pretensa | claimed exercise of lordship | pretensus claimed, not pretended. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| pena voluntaria | voluntary penalty | Bernard's good (affliccio); set against voluptas. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 6, proposed by the translator). |
| medium (iusticie vel virtutis) | the mean | kept apart from medium middle term; mediocritas the mean has its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| leccio (the eight lessons) | lesson | beside doctrina doctrine (doctrina tercia, sexta). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| summus pontifex (Christ) | high priest | of Christ figured by Aaron; not pontiff. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| gradus religionis | degrees of religion | not the gradus (of office) rank row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| claustralis (singular noun) | cloisterer | beside the claustrales row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 7, proposed by the translator). |
| contrectare (rem alienam) | handle | the lawyers' word for the act of theft; kept literal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| sensus (proprius / alienus, of judgement) | sense | one's own judgement; the sensus (of words) row's meaning would misread it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| status viandi | the state of wayfaring | beside status vie and viantes; the state of those on the way. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| temptare Deum / temptacio Dei | tempt God / the tempting of God | Douay's verb (Deut. 6:16). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| vendicare (proteccionem, adiutorium) | claim | verb of the vendicacio row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| exemplacio (christianorum) | example | beside exemplariter (99.27) as an example. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| logica scripture | the logic of scripture | Wyclif's recurring phrase; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| proprietarius civilis | civil proprietor | under the proprietarius row, with simpliciter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 8, proposed by the translator). |
| dimissio (perfecta) | giving-up | Rabanus beside reliccio; kept apart. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| sciencie subalterne (theologie) | sciences subaltern to theology | the sciences that serve theology. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| communio (of the first church) | communion | the common life of Acts 4:32; kept apart from communicacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| testificacio (gracie) | testimony | the three signs of grace. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| equivocaciones paupertatum | equivocations of poverties | plural kept: the senses of the word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| materialiter / formaliter (dives, pauper) | materially / formally | Grosseteste's scheme; matter = having, form = affection. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| natura ditabilis | a nature that can be enriched | FitzRalph's definition of poverty. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| strictitudo usus | strictness of use | FitzRalph's second sense. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| ius utendi (civile) | right of using | kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominium originale | original lordship | the lordship of the state of innocence; untagged. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| dominacio civilis | the civil exercise of lordship | tagged under dominacio; kept apart from dominium civile. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| paciencia penalis | penal patience | tagged under penalis (CONTEXTUAL). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| status ingenuus | the freeborn state | tagged under ingenuus. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| Opus perfectum / Opus imperfectum | kept as titles | Chrysostom's homilies on Matthew against the pseudo-Chrysostom. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 9, proposed by the translator). |
| tardativus / distractivus | that holds back / that draws away | the two halves of the error; no rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| conditor (iuris) | maker | the author of a law, beside legifer lawgiver; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| strictitudo (penalis) | strictness | already ruled as strictitudo usus strictness of use; extend to strictitudo alone. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| exemplar / exemplare / exemplariter | exemplar / exemplify / exemplarily | Christ's life as exemplar of Christian lives; exemplaria/exemplata row covers the plural nouns only. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 10, proposed by the translator). |
| possessio civilis / viantis / celestis | civil possession / the possession of the wayfarer / heavenly possession | Wyclif's threefold possession, the frame of 09-a; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| usus sensibilis | sensible use | the bodily use of goods against the use by grace; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| fallacia consequentis | the fallacy of the consequent | beside fallacia accidentis (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| dominium gracie | the lordship of grace | set against dominium civile; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| familiaritas / apostolatus (vocacio) | familiarity / the apostolate | the threefold calling, beside discipulatus (its row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| specialitas | speciality | Peter's particular claim in the ship; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| capitaliter (dominari) | in chief | Christ's lordship as head; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| error in ianuis | an error at the doors | after Matt. 24:33 in januis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| laboricium | labour | Paul's handiwork; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 11, proposed by the translator). |
| partes subiectivae / integrales | subjective / integral parts | the logicians' pair (species under a common term; pieces of a whole). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| propriare | make one's own | FitzRalph's etymology of sollicitudo; beside proprietas ownership. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| virtutes consuetudinales | the customary virtues | Aristotle's moral virtues, acquired by custom, against the theological virtues. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| discrasiatus | distempered | of an ill-balanced complexion after the fall. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 12, proposed by the translator). |
| seculariter | in a secular way | mode adverb set against spiritualiter and mistice in the same sentence; keep one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 13, proposed by the translator). |
| instinctus | instinct | special promptings of those who hold primacy. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| excepcio (dominati) | exception | the reserving of part of what is held. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| forma subiectalis | the subject's form | set against forma accidentalis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| perfectiorare | perfect (make more perfect) | the work of nature proceeds perfectiorando. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| summus modus | the supreme mode | Augustine; the pun with ad modum respicit wants one word. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| domina paupertatis / domina | the lady of poverty / lady | poverty personified (Chrysostom). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| pure clericus | purely a cleric | the defining adverb of the chapter. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| terminus magistralis | a term used in the masters' way | a school term. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 14, proposed by the translator). |
| dominium communicativum | sharing lordship | Wyclif's name for evangelical lordship against dominium proprietarium; adjective of the communicacio row (sharing); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| proprietas (in the Porphyrian passage, 179.34–181.8) | ownership, with a C note | the row's ownership is stretched to the saints' proper use; flag whether a CONTEXTUAL sense (property, being one's own) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| fide iubere | stand surety | no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| radicalis auctoritas | radical authority | FitzRalph's definition; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| lex positiva | positive law | set against lex humana in Wyclif's critique; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| lex politica | the politic law | adjective of the politici row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| prepositura (familiaris, Christ's preferring of three apostles) | preferment | the prepositura row (office of superior) is the office, not the act; CONTEXTUAL sense proposed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 15, proposed by the translator). |
| preponderare (transitive) | give the greater weight to | the verb beside the ruled preponderancia; Christ's weighting of primacy in his disciples; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| servificare | make serve | worldly princes reduce their lessers to service; not servire; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| principatus ecclesiasticus | ecclesiastical princedom | the office of the princes of the church against worldly princes; the ruled principatus row (principalities, given to churches) does not fit; flag. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| ministrativus / ministracior / ministrativior | ministering / more ministering | as 01-a n. 11; Christ summe ministrativus ecclesie; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| demonstracio potissima | the most perfect demonstration | the schools' strictest demonstration (of a geometrical conclusion); G note; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| dominabile (singular) | a thing held in lordship | tagged under the dominabilia row; the singular is the thing the common people call lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| affeccio proprietatis | affection for ownership | beside the ruled affeccio proprietaria (proprietary affection), which stands at 196.39; kept apart as a genitive of the object. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| erarium (commune) | the common treasury | the disciples' purse; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| sacerdocium | priesthood | what is of pleasure in the priesthood; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| degradari (ab ordine clericali) | be degraded | put down from the clerical order; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| coniuges (in Clement's letter) | spouses | the community of spouses in the canon Dilectissimis; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 16, proposed by the translator). |
| necessitas ultima; articulus necessitatis ultime | last necessity; the point of last necessity | the canonists' extreme necessity; beside the in necessitatis articulo row; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| venena (proprietatis) | poisons | Wyclif's word for the canon's cavenda; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| suspensio a seculo | suspension from the world | tagged under the suspencio row; flag if a separate sense (withdrawal) is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| pena talionis | pain of retaliation | the pledge in a disputed proof; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| predicamentum ad aliquid | the category ad aliquid (of relation) | tagged under predicamentum; Latin kept. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 17, proposed by the translator). |
| accepcio (of a bestowal) | acceptance | formam donacionis et accepcionis; the giver's bestowal and the receiver's taking; the accepcio rows are the taking of the bread and respect of persons. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprium (tripliciter dicitur proprium) | one's own | a thing is one's own in three ways; kept apart from proprietas ownership; no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| voluntas exproprietaria | propertyless will | Augustine's will to give up the church's estates; tagged under exproprietarii. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| comitatus (lex de perfeccione comitatus) | a company | the society of clerics; elsewhere in the same chapter comitatus is a county (13-b 223.17, 223.26); C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| proprietarii sensibiles | proprietors given to the senses | not sensible men; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominacio naturalis | natural exercise of lordship | beside the dominacio civilis row; no row of its own. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| pro nitente ad temporalia | for one straining after temporal goods | so printed; the editor queries prompte. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| militaris feodus | a knight's fee | among the dominia (barony, county, duchy, kingdom, empire); no row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 18, proposed by the translator). |
| dominium proprietarium | proprietary lordship | the genus of civil lordship, excluding the communion of Acts 4:32; tagged under dominium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprium (inperfectissime proprium) | a property | Porphyry's proprium; kept apart from proprietas ownership; pun on proprietarium; C note. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| conversa (naturalis dominii) | the converse | evangelical poverty as the converse of natural lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| quarta / quaternarium / quarta modii / modius | fourth / quarter [of grain] / the quarter of a bushel / bushel | measures in the ratio passage; Latin kept in parentheses where the sense is obscure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| intensio | intension | the degree of a quality, beside intendi be intensified. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| status primevus / primitivus | the first state / the primitive state | beside religio primeva the first religion. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| repeticio meritoria / occisio / castigacio | meritorious reclaiming / killing / chastisement | repeticio under its row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| rite (adverb) | duly | Wyclif argues from each rite in the Institutes; beside ritus rite. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| res sacre / religiose / sancte | sacred / religious / holy things | the Institutes' classes. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| sensus misticus / mistica sentencia | the mystical sense / mystical teaching | beside mistice mystically. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 19, proposed by the translator). |
| proprietas usus / ministerii | ownership of use / of ministry | the kinds of proprietas set against civilis proprietas; kept under the ownership row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| dominari pretense | exercise lordship by claim | adverb beside the dominacio pretensa row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 20, proposed by the translator). |
| formido servilis | servile dread | the formido row (misgiving) is the formula cum formidine; servile fear is timor servilis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| incendi / intendi | be kindled (print) / be intensified (Cod.) | the MS reading is the pair of remitti under the intendi / remitti row; a ruling on which to translate is wanted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| litera impetrata (ab ordinato) | a letter obtained (by an ordained man) | impetrare has its row; the letter itself (a papal letter of provision) has none. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 21, proposed by the translator). |
| ministracio | ministering | scripture's name for the priest's giving, beside ministerium ministry. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| dominatum (noun) | the thing lorded over | beside civile dominium in the transfer by purchase. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| res intransferibilis | a thing that cannot be transferred (immovable) | set against res mobilis. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
| recepcio (celestis, evangelica, civilis) | receiving | the pair of dacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 22, proposed by the translator). |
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
| planacio (pene) | easing (of the penalty) | the lightening of punishment. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| supercilium | haughtiness | the Pharisees' supercilium. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 23, proposed by the translator). |
| emissarii | stallions | horses kept for breeding (equi emissarii). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| sophisticacio | sophistry | beside the sophisticari row; the thing, not the act. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| monstrator | demonstrator | the middle term of the heavenly syllogism; kept apart from demonstracio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| convincere (at law) | compel at law | of recovering a promised thing in court; not convince or convict. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| proporciones testamentorum | the portions of testaments | the shares left by will. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| pro modo | for the present | modo, now; not by measure. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 24, proposed by the translator). |
| mendicus validus | sturdy beggar | the able-bodied beggar; the possessioner cleric set beside him. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| promissio celestis / evangelica / civilis | heavenly / evangelical / civil promise | the three kinds, matching the recepcio and dacio rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| fideiussio / fideiussor | suretyship / surety | beside the fide iubere row (stand surety). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| pars actrix | the plaintiff party | the party suing in the founder's case. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 25, proposed by the translator). |
| spondere | pledge | the act of the surety (spondet satisfaccionem); kept apart from pignus pledge only by context: propose pledge (verb) beside the fideiussio row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| scriptum obligatorium | writing of obligation | the bond in writing beside indentura. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| arra | earnest | beside the arraliter row (by way of earnest). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| magistratus | magistrates | Augustine's two laws. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| lex eterna / lex temporalis | the eternal law / temporal law | Augustine's pair from De lib. arb. I.6. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 26, proposed by the translator). |
| apocrifare | make apocryphal | beside the apocrifa / apocrifus row (canonisantur et apocrifantur libri). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| posse in (aliquid) | have power over | the editor notes it as Wyclif's frequent phrase; not "be able into". Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| futuricio | being future | the pair of the pretericio row (being past). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| licenciacio | licensing | what a dispensation is (licence to a better work); beside the licencia row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| dispensarius | the one dispensed | the person a dispensation releases. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| simplex usus facti | the simple use of fact | Exiit's term for the friars' use without right; to keep apart from usus simplex (339.33), Wyclif's simple use of the just. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| usu consumptibilia (res) | things consumable by use | the Ad conditorem category; vescibilia (eatables) is one reading of it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 27, proposed by the translator). |
| utilitatis accepcio | the taking of usefulness | use as the taking of a thing's useful ministry; not the accepcio rows. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| dominium corporis | the lordship of the body (of the thing) | the bodily thing itself against the use of eating. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| actus neuter (between eating and drinking) | neutral act | a part of eating or drinking that is neither; tag under neutra if the actus neutri row is to cover it. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| celeste commercium | the heavenly trade | under commercium; temporal goods given for eternal. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| res integra | the thing whole | a lost or stolen thing still able to be reclaimed. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| per reduplicativam legem | by a reduplicative law | the non ut papa sed ut frater reduplication; beside the reduplicative row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| usus iuris / usus facti | use of right / use of fact | John's pair; beside simplex usus facti. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| proprietas ministrandi et gubernandi | ownership of ministering and governing | tagged under proprietas; cf. proprietas usus / ministerii. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| actus reflexi | reflexive acts | comparing oneself with others. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| substancia operis viciosi | the substance of a vicious work | the act God approves apart from the sin. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 28, proposed by the translator). |
| operacio | operation | Christ's operations imperfect in genus, perfect in morals; kept apart from opus work. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| in per se genere / quoad per se genus | in their genus per se | the act's own kind as against its moral circumstance. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| condignitas | worthiness | the preacher's claim by desert on his hearers. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| vescibilia | eatables | beside vestimenta; plural noun. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| licere (as a noun) | to be lawful (Latin kept) | the licence that is simply being lawful, against a licence granted. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| commutacio Constantina | Constantinian exchange | the endowment as the price refused. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| iudicium mentale | mental judgement | judgement by the law of nature alone (MS m^le, perhaps intellectuale). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| natura infecta | infected nature | fallen nature, from which polity is brought in. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| proprium tercio modo dictum | a property said in the third mode | Porphyry's third proprium; proprietas here is the logician's property (cf. the Porphyrian ownership C note row). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| potestas exortativa | exhortative power | against coactive power. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| perfeccio regalia | regal perfection | Christ's kingly perfection, beside the regalia row (regality). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 29, proposed by the translator). |
| predia | estates | as in 13-a, 16-b, 17-a; untagged; a row would fix it beside villa. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| proprietas usus ac ministerii | ownership of use and of ministry | Wyclif's sense of the apostles' ownership, under the proprietas row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| proprietas evangelica | evangelical ownership | set against civil ownership, under the proprietas row. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| fundabile (dominium) | on which [the civil] can be founded | the lordship of grace as foundation of the civil. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| potestas civiliter / evangelice coactiva | civilly / evangelically coactive power | under coactivus; the two coercions. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| tradicio sathane | delivering to Satan | 1 Cor. 5:5; kept apart from the tradicio rows (appointment, handing-on, traditions). Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| dominium temporale; temporaliter dominari | temporal lordship; exercise lordship temporally | lordship bounded by a time, against dominium civile, which some take as the same. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| verbalis dissensio | a verbal disagreement | beside equivocacio. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| inferiorare se | make oneself lower | the cleric who aspires to civil lordship. Ruled 2026-12-06 (coordinator, delegated; *Civ. dom.* III wave 30, proposed by the translator). |
| magi | the Magi (the gospel's three); magi (as a class, beside prophete) | capitalised for the persons, lower case where Wyclif argues from what magi are. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| dispensacio (temporalium) | dispensing | the row's dispensation is the papal sense; tome 1 already has dispensing (14-f, 14-g); make the row CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| laboricium mechanicum | mechanical labour | beside the laboricium row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| racione peccati | by reason of sin | the canonists' ground for the pope's judgement of temporal things. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| primicia (ad iudicandum) | the being-first | extends the primicia row (being first) to the pope's first place in judging; kept apart from primatus. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| convincere (logical) | prove | the ruled compel at law is the forensic sense; here is it proved. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| secundum racionem contra tales | in the respect that answers to such [persons] | recurring phrase; contra read as over against; qua tales would read more easily (Latin doubt). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 31, proposed by the translator). |
| particulatim / collectim | one by one / collectively | excommunication of a kingdom person by person, against the whole community at once. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| inferiorare (se laicis) | make oneself lower than laymen | clerics who seek civil lordship. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| primi fructus | first fruits | annates; the payment refused for an undue end. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| nuda potestas | bare power | set against potestas formata virtute, cf. potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| potestas formata (virtute) | power formed (by virtue) | the prelate's power in grace, beside potestas informis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| temporalitas (terrestris) | (earthly) temporality | what priestly power should not savour of. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| capitaneus (apostolorum) | captain | Peter's headship from poverty. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| pressure (in seculo) | distresses | John 16:33 Douay distress. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| gladius spiritualis / materialis | the spiritual sword / the material sword | the two swords of Luke 22:38 and Bernard. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| consilium (Augustine's resolution, mitto / muto consilium) | counsel | kept against diffinicio divina, C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| claudicantes | limping | half worldly, half clerics (cf. 1 Kgs 18:21). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 32, proposed by the translator). |
| sensus litteralis / spiritualis (scripture) | literal sense / spiritual sense | the sensus (of words) row's meaning would misread it; the row itself says sensus literalis stays sense. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| particula (scripture) | clause | the particula row is ruled only for the clauses of a definition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| liber vite | the book of life | the first sense of sacred scripture. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| in proprio (persone / communitatis) | as [one's] own (as the person's own / as the community's own) | the chapter's recurring distinction. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| ius nature / ius gracie (de iure nature et iure gracie) | right of nature / right of grace | the ius row's right, a title to head, members and works. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| dotes beatitudinum | the dowries of beatitude | under the dotes row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| cum paribus | other things being equal | the cum istis paribus row without istis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| firma | farm | the fixed rent (editor's foot, Stubbs); beside the firmarius row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| gens sine capite / magna comitiva | a nation without a head / the great company | the routier bands; comitiva has its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| tenentes (of a monastery) | tenants | the tenentes row is ruled for the emperor's tenants; extend it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 33, proposed by the translator). |
| mendicacio realis / vocalis | real begging / vocal begging | the recut of the ch. 1 triad: real = by intimation, vocal = by suggestion (indirect) or by outcry (direct); beside the mendicacio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| dominium capitale | chief lordship | the lord's reserved title in perpetual alms; under the capitalis dominus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| persona parcialis | partial person | a member of the aggregate convent, against the convent taken categorematically. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| mendicitas (Dei mendicus) | beggary; God's beggar | the mendicitas row holds; Dei mendicus untagged as a phrase. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 34, proposed by the translator). |
| ius nature / ius naturale (the Decretum's division) | the law of nature / natural law | the ius row in its law sense; the wave-33 row's right of nature is the title of grace (405 ff.), and a reader should not meet it here. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| ius gencium | the law of nations | the canonists' middle law; gencium kept as one word with the Gentiles of Luke 22:25 (21-b n. 6). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| lex propria / lex communis (Aristotle) | proper law / common law | Aristotle's pair from the Rhetoric, kept apart from the lex privata / lex comunis row (Urban's pair). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| ius forense | forensic law | Gratian's name for civil law, glossed seculare. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| constitucio civilis / ecclesiastica | civil / ecclesiastical constitution | Gratian D. 3 and D. 10. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| terminus iuris | a term of law | the chapter's question. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| tribuere (the Institutes' definition of justice) | render | the tribuere row's hand out belongs to the giving argument. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| democracia / oligarchia / aristocracia | democracy / oligarchy / aristocracy | beside the monarchia / aristocraticus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| dominacio propria | the proper exercise of lordship | the supposition's word, where ch. 11 had dominium proprietarium (21-c n. 10). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 35, proposed by the translator). |
| vescio (prerogativa vescio) | eating (the prerogative of eating) | Comestor's first right of the firstborn; vescio recurs in the Christological list. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| sacerdocium seculare | secular priesthood | the lay jurists called priests (Dig. 1.1.1); beside the sacerdocium row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| universitas (cives) | corporation | the canonists' universitas whose things are the citizens'; kept apart from the universitas rows (totality, universe). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| scolasticus | the schoolman | untagged; recurs as a type. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| multare (in a canon, loss of rank) | mulct | the multare row's fine misleads where the penalty is deposition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 36, proposed by the translator). |
| utilitas / potestas (Hugh) | usefulness / power | the fruit of a possession against its jurisdiction, kept apart. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| iudicia caritatis | tokens of charity | iudicium in the sense of indicium; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| lex nature commissiva | the law of nature, [the law] of commission | doubtful construal; C note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 37, proposed by the translator). |
| sompnus (= sompnour) | summoner | the editor's foot: citatorem, English sompnour; the church-court summoner, not the sompnus row (sleep). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| deteriorare | worsen | kept apart from peiorare make worse, beside the deterioracio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| ceteris paribus | other things being equal | the rows hold cum paribus / cum istis paribus only. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| demeritorie / meritorie | demeritoriously / meritoriously | beside demereri. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| perpetuacio (dotacionis) | perpetuation | the perpetual foundation. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 38, proposed by the translator). |
| apostemare | fester (over) | the verb of the apostema row (abscess). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| discoliter | frowardly | adverb beside the discolisare row (turn froward). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| milites sive comites | knights or companions | Bede's thegns and gesiths; milites by its row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| summus pontifex (of Abiathar) | the highest pontiff | the summus sacerdos row's note keeps highest pontiff for summus pontifex; the summus pontifex row (high priest) is Christ's (22-h 484.25). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| procerus (corpore) | tall of body | from Bede's young nobles. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| discrecio (anni discrecionis; habens discrecionem) | discretion | the faculty; the discrecio row (dividing of goods) would misread it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| peccatum veniale / mortale | venial / mortal sin | the digression's subject; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| potencia indebilitabilis | a power that cannot be weakened | Aristotle, De anima III. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 39, proposed by the translator). |
| voluntas consiliativa | counselling will | the will that counsels; possibly corrupt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| corona / circulus sensuum | the crown / circle of the senses | the ring of hair at the level of the eyes and ears. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| claustrum incastratum | the enclosed cloister | incastrare, to set in, enclose. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| attendere (ab) | beware of (Douay); attend to where glossed caute considerare | the argument turns on the verb. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 40, proposed by the translator). |
| solitudo | solitude (inside Hos. 2:14 and Job 39:6 too, against Douay wilderness) | the argument turns on the word; G note. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| vita socialis | the social life | set against the solitary life; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| conventuales | conventuals | against exclaustrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| usus spiritualis / corporalis | spiritual / bodily use | the twofold use; corporalis = the usus sensibilis row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| usus palpabilis | palpable use | synonym of the bodily use. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| communitas (bonorum) | community | the twofold community of the church's goods. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| remissio (meriti) | remission (lessening of merit) | under the intendi / remitti family, not the remission of sins. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| ius pretensum | claimed right | by the dominacio pretensa row (pretensus claimed). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 41, proposed by the translator). |
| gracia predestinacionis | the grace of predestination | recurring pair with gracia secundum presentem iusticiam; untagged so far. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| inpenitencia finalis | final impenitence | the first and fifth opinions turn on it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| peccatum in Spiritum Sanctum | the sin against the Holy Spirit | fixed theological term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| venialitas | veniality | abstract beside peccatum veniale. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| potencie assensitive | the powers of assent | print confirmed on the plate; editor's margin inward assent. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| prohibicio / dissuasio (prohibitum / dissuasum) | prohibition / dissuasion (prohibited / dissuaded) | Grosseteste's pair on which the seventh opinion rests. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| complacencia (in peccato) | complacency | delight taken in a sin, which makes the venial mortal. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| proporcio maioris inequalitatis | proportion of greater inequality | mathematicians' term, under proporcio racionalis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| modi loquendi magistrales | masters' ways of speaking | beside termini magistrales. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 42, proposed by the translator). |
| opera media / in mediis | middle works / middle things | Bernard's works neither good nor evil of their kind, beside the neutra row (neutral things). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| transgressio | breach | Bernard's venialia simplicis transgressionis is set against prevaricacio, whose row is transgression. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| crimen / criminaliter | crime / criminally | grave (mortal) sin in Bernard's scale, beside the criminosus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| contemptus / neglectus | contempt / neglect | Bernard's pair; the argument turns on contempt. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| uti / frui (fruendis, utendis) | use / enjoy | Augustine's pair; the fruicio row (fruition) is the beatific noun. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| voluntarium antecedenter / concomitanter / consequenter | voluntary antecedently / concomitantly / consequently | the three ways a sin is voluntary (concomitanter has a eucharistic row). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| racio venie | the ground of forgiveness | by the racio meriti row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| potencia propinqua | proximate potency | forgiveness in potency, the others' way of speaking. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| conneccio (Gregory, of the wicked) | union | the conneccio row (of offices, conjunction) does not fit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| spiritus consilii | the spirit of counsel | Isa. 11:2, as God's guidance to the counsel that suits each. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| ecclesiasticus (singular) | an ecclesiastic | tagged under the CONTEXTUAL ecclesiastici row (clergy); a singular form could be added to the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 43, proposed by the translator). |
| simplicitas (oculi) | singleness | the noun of oculus simplex a single eye (its row); Bernard's term. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| nequicia (oculi mentis) | wickedness | Bernard's evil extreme, set against simplicitas. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| ignorancia invincibilis / dampnabilis | invincible / damnable ignorance | the common division the paragraph rests on. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| pro semper obligans (preceptum negativum) | binding always | the negative precept's force; recurs. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| habitus consuetudinales | customary habits | beside the virtutes consuetudinales row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 44, proposed by the translator). |
| dignitas (ad penam, ad premium) | worthiness | desert of penalty or reward, the noun of dignus and dignificare; the condignitas row also has worthiness: keep both, or condignitas as condign worthiness?. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| remissibilitas | remissibility | against perpetuitas. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| similitudinaria maxima | maxim of likeness | the poletici's maxim, beside the a simili row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| peccatum culpe | sin of fault | the sin as fault against the penalty (cf. malum culpe). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| acceptacio (divina) | acceptance | God's accepting a man as worthy; beside the accepcio (of a bestowal) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 45, proposed by the translator). |
| peccatum originale | original sin | the chapter's subject; no row beside peccatum veniale / mortale. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| originaliter | originally | the adverb of peccatum originale. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| culpa | fault | the noun of the ruled malum culpe / peccatum culpe; culpa originalis original fault. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| privacio | privation | scholastic term; carencia stays lack. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| ens loycum | a being of logic | a being of reason; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| subiectari | have its subject (in) | the verb of subiectum. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| ex traduce / traducere | by transmission / transmit | the passing of justice or sin from the parent. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| pena essencialis | essential penalty | beside beatitudo essencialis. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| convertibilitas | convertibility | against priority quoad causam. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| penitencia (Adam's, in Hugh) | penitence | not the sacrament (penitencia row = penance). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| intellectus (of a proposition) | understanding | intellectus equivocus; kept apart from intelleccio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 46, proposed by the translator). |
| ignorancia negacionis / affectata | ignorance of negation / affected ignorance | the scholastic pair; the ignorancia rows do not cover it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| causa efficiens / deficiens | efficient / deficient cause | Augustine's pair on the evil will. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccabilitas | peccability | beside the pronitas row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| volicio confusa / distincta | indistinct / distinct volition | as the noticia confusa row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iracundia | wrath | capital sin; kept apart from ira. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| gula | gluttony | capital sin; castrimargia keeps gluttony of the belly. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccatum nature | the sin of nature | against the first man's personal sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| peccata personalia | personal sins | added to original sin. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| iusticia creata / increata | created / uncreated justice | equivocal pair. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| intercisio (temporum) | breaking-off | the noun of the intercisus row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| contraria immediata | immediate contraries | logic; just and unjust, virtue and vice. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 47, proposed by the translator). |
| esse in causis / esse individuum existencie / esse in effectu | being in its causes / individual being of existence / being in its effect | the common scheme of threefold created being. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| maioritas peccati | the greatness of sin | not the maioritas obediencie row (greater degree). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| liber carcer | free prison | the fallen state, in which the will stays free. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| generacio spiritualis / terna generacio | spiritual generation / threefold generation | the lawful sonship of the predestinate, answering the three persons. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| caritas momentanea / gracia momentanea / iniquitas momentanea | momentary charity / grace / iniquity | the foreknown's state, beside gracia secundum presentem iusticiam. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| caritas consummata | consummated charity | charity with final perseverance. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccare appropriate (in personam) | sin by appropriation (against a person) | not the appropriate (a Christo descendere) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| filiacio adoptiva | adoptive sonship | under the filiacio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| mereri | merit | no row beside demereri. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| faccio simpliciter / faccio incompleta | making without qualification / incomplete making | under the faccio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| premiacio | rewarding | the act, kept apart from premium reward and merces hire. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| preordinancia | preordaining | the divine act, beside preordinacio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| expediencia / expediens per se, per accidens | expediency / expedient of itself, by accident | Augustine's saying distinguished. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| meritum habituale / demeritum habituale | habitual merit / habitual demerit | against actual merit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| difficultacio | making-difficult | noun of the difficultare row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| peccatum temporale | temporal sin | sin in time, against the sin of final impenitence. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| dimittere (peccata) | forgive | kept apart from remittere remit. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| auctorisare | authorize | God neither authorizes sin; the one who authorizes every remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| satisfactor | satisfier | the one who makes satisfaction, God and man. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| pure homo | mere man | as pure clericus purely a cleric. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 48, proposed by the translator). |
| iustificare (impium) | justify (the wicked) | theological sense, against the row's bring to justice (the king's act). Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| iustificacio (hominis) | justification | the noun of the same sense; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| satispati | make satispassion | verb of the satispassio row; tagged satispassio. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| secundaria perfeccio | secondary perfection | beside the perfeccio secunda row; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| libertas primeva | the first liberty | beside status primevus; untagged. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| fingibile / fundabile (ex racione) | can be feigned / can be founded | not the fundabile (dominium) row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| gracia baptismalis | baptismal grace | set against the grace of predestination. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| potencia condicionata | conditioned power | the doctors' power, against power without qualification. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| excusaciones in peccatis | excuses in sins | Ps. 140:4 Douay. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 49, proposed by the translator). |
| voluntas signi | the will of sign | the schools' term against the will of good pleasure; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| bona virtutis / bona nature (in the Archdeacon's scale) | goods of virtue / a good of nature | beside the bona fortune / nature / gracie row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| eleccio (ceca) | (blind) choice | the eleccio rows are all elections; the act of choosing needs its own. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| posse loycum / naturale | logical / natural possibility | the three utmosts of power. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| esse effectuale | effectual being | pair of the esse intelligibile row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| peccabilis / inpeccabilis (the three senses) | able to sin / unable to sin | rows exist; the three senses might be noted in the row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 50, proposed by the translator). |
| testamentum | testament (every sense: God's covenant, the sacrament, a will) | ch. 27 turns on the one word; Douay covenant replaced inside Ecclus. 45:8, 1 Macc. 1:12, Ps. 131:12 (G note, as the penetrate and solitudo rulings); tome 1 04-c has make . Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| testacio / testari / testator | testating / testate / testator | the wordplay testacio testatur testatorem needs one family. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| conveniencia (of the redemption) | fittingness | the row's agreement does not fit; inconveniencia unfittingness beside it; CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| pompa (exequiarum, seculi, gentilis) | pomp | the pompa row (boasting) does not fit a funeral's pomp; CONTEXTUAL. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| christicola | worshipper of Christ | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| ira | anger | the iracundia row (wrath) says kept apart from ira; ira has no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| executores (testamenti) | executors | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| legata / legare | legacies / bequeath | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| probaciones testamentorum | probates of testaments | no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| condicio testamenti | the making of a testament | noun of condere, not condition. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| militantes | the militant (the church militant) | beside the ecclesia militans row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| superedificare | build upon | Douay's verb; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| ad extra / ad intra | outwardly / inwardly | William of Auxerre's reasons; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 51, proposed by the translator). |
| prodessencia | profitableness | the devil's usefulness in serving God; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| premium essenciale | essential reward | pair of the premium accidentale row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| ordinata caritas / ordo caritatis | ordered charity / the order of charity | recurring; no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| dignificacio | making-worthy | noun of the dignificare row; tagged under it. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 52, proposed by the translator). |
| laboricia | manual labours | the table's word for the argument from manual labour (19-b); no row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| venditacio | selling | paired with empcio buying (its row); beside the vendicio row. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| potestative (remittere) | with power | remitting sins by power, God's alone (26-a); beside instrumental remission. Ruled 2026-12-24 (coordinator, delegated; *Civ. dom.* III wave 53, proposed by the translator). |
| homo peccati | the man of sin | Douay of 2 Thess. 2:3, Wyclif's standing name for antichrist. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| anticristus | Antichrist (capitalised as a name) | no row; capitalisation should be fixed for the volume. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| seculare dominium | secular lordship | beside dominium civile and seculares domini; the pope's aspiration, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| complices | accomplices | the cardinals as the pope's complices; pejorative, recurs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| allegorice / tropologice | allegorically / tropologically | the senses of scripture; tropologicus has a row, allegorice none. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 1, proposed by the translator). |
| cena novissima | the last supper | the marriage supper of Apoc. 19:9, playing on locus novissimus the lowest place; kept apart from the Lord's Supper by a C note. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| ius vicarium | the vicarial right | beside honor vicarius vicarial honour; the claim of the pope's place. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| fratres (fideles fratres) | friars | the frater row by context; set beside cum aliis, with amor privatus as love of their orders; C note gives brethren. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| claves sciencie | the keys of knowledge | under the claves row; Luke 11:52 the key of knowledge. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 2, proposed by the translator). |
| consentaneus | consenting | the first of the branches of blasphemy; 01-e rendered consentanei at one with; a row would fix one word. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| coniuracio | conspiracy | the third of the devil's meanders, in malo sub apparencia boni coniuracio. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| lex pape contenciosa | the pope's contentious law | the canon law as the law of suits, against God's law. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| intricacio / intricare | entanglement / entangle | the third of the three ways the friars lead the church astray; intricaciones sophistice has a row, the bare form none. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| a pari | from the equal | the bare form of the a maiori vel pari row, untagged here. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| logica baptiste / logica divina | the logic of the Baptist / the divine logic | Wyclif's name for tropical predication: John denies he is Elias in person, Christ grants he is Elias in figure. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 3, proposed by the translator). |
| integra (emere / vendere integra) | whole | the mark of the trader in the Eiciens teaching (things sold unchanged), against artificanda. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| obieccior (deo) | more set against God | comparative of obiectus; sense uncertain. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| electores | electors | the cardinals who elect the pope; recurs through ch. 3. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| tradicio cesarea | the caesarean tradition | beside clerus cesareus and the ordo cesareus row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| sacerdotes pauperes | poor priests | Wyclif's priests teaching the law of Christ nakedly; may recur. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| regularius | more by rule | comparative of regulariter (as a rule). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| veritas proxima per se nota | a truth next to known of itself | against the per se nota principles of Antichrist's school. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 4, proposed by the translator). |
| maioritas (cesarea) | superiority | the rows give the greater degree (of obedience); here the rank of one set over all, as in the empire. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| refuga (refuge) | deserter | the runaways from Christ's religion into the orders; kin of apostata, wants keeping apart from it. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| patrimonium crucifixi | the patrimony of the Crucified | the clergy's name for church property, quoted as theirs. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| transmutare (abscondite) | transmute (hiddenly) | the claim to change the bread at consecration. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| consilium romanum | the Roman council | the body that creates cardinals; may be meant as consistory. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| servicior | more serving | the comparative of service against the comparatives of rank. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 5, proposed by the translator). |
| coniugacio | coupling | the pairing of the horseleech's daughters; the earthly marriage to perpetual temporal goods, beside dotari and dotes. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| cardinalatus | cardinalate | the office of cardinal; no row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| interpellacio | plea | the plea that the world requires prelates to live in a secular way. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| diffidatus | defied | under the diffidare row; in the canon, put out of the peace. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| maioritas (mundana, sophistica) | greatness | the majoritas row, tied to Luke 22:24 who should seem the greater; not the maioritas (cesarea) superiority row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| multiplicacior | more manifold | the more double. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 6, proposed by the translator). |
| lex talionis | the law of retaliation | beside the pena talionis row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| supererrogacio (elemosine) | overpaying | alms beyond what is necessary, refused to apostates. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| obiective (pati) | as the object | suffer as the object of the stoning; A abiective. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| servitus (deo) | servitude | the secular lord's principal service owed to God. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 7, proposed by the translator). |
| peripsimata | offscourings | 1 Cor. 4:13 peripsema; the despised expositors of the faith. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| contrapaccio | suffering in return | the rebound on the one who stumbles; beside the repati row. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| superintendens | superintendent | the bishop as overseer (episkopos). Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| consensus sextuplex | the six kinds of consent | beside consensus quintuplex. Ruled 2026-12-24 (coordinator, delegated; *Blasph.* wave 8, proposed by the translator). |
| preponderanter | preponderantly | adverb beside the ruled preponderare (give the greater weight to). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| cristicola | worshipper of Christ | a Christian as one who worships Christ; no row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| superstes | superior (one who stands over) | medieval sense; Caesar the nearer superior of Peter and the high priests. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| naturales (noun) | natural philosophers | those who argue penance is not one sacrament. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| auriculacio | whispering in the ear | auricular confession as a rite; beside the auricularis row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| penitere | repent (CONTEXTUAL: "do penance" where the sacramental act is meant) | the verb beside the penitencia row (penance). Merged 2026-12-25 (coordinator; *Blasph.* waves 9 and 11 proposed both). |
| depromcio | setting forth | the singular setting forth of all sins. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 9, proposed by the translator). |
| penitenciarius | penitentiary | the priest appointed to hear confessions and enjoin penances; recurs through chs. VIII–XI. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| penitencia pecuniaria | money penance | penance commuted for money; taxant plays on the canons' penitencie taxate. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| penitencie taxate (in canone) | the penances assessed in the canon | the canons' fixed penances for each sin; taxare row (assess). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| confessio specialis (in speciali) | special confession | tagged under the confessio-generalis row, which rules the pair. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| circumstancie aggravantes | aggravating circumstances | the editor's note keys on the phrase. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| perplexus | perplexed | the moralists' perplexity, caught where either course is a sin; C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| liberacio iusticie | the deliverance of justice | translated as printed; perhaps libracio (weighing); C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| discolus | froward | beside the ruled discolisare (turn froward); Douay 1 Pet. 2:18. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| episcopus animarum | the bishop of souls | Christ, 1 Pet. 2:25 (Douay). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| sacerdos extraneus | a strange priest | tagged under the extraneus row (strange); also extranei 125.20. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 10, proposed by the translator). |
| de bene esse | of well-being | the scholastic contrast with what is necessary to salvation. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| lex nature prime / secunde | the law of first / second nature | undefined pair; C note. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| displicencia (de vita mala) | displeasure | the definition of penance; displicere be displeased. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| confessio vocalis | vocal confession | beside confessio (oris); tagged under confessio. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| ewangelisacio / ewangelisare | preaching of the gospel / preach the gospel | set against confession as the apostles' practice. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| error extremus / medium virtuosum | extreme error / virtuous mean | the two errors on confession. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| communicacio (cum sacerdote) | communication | the church-communion sense of the CONTEXTUAL communicacio row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 11, proposed by the translator). |
| in confuso (distribucio pecunie) | unspecified | money for penance without naming who receives it. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| generacio localis | local generation | Antichrist's second principle, sonship by holding the see; set against generacio carnalis and the generacio spiritualis row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| penitencialia | penitential | penal works are penitential; beside penalia. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| condicionaliter | conditionally | paired with reputative in absolution. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| leges papales super ewangelio fundate | papal laws founded on the gospel | approving sense; kept apart from the pejorative lex papalis row. Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| propositi (with episcopi, rectores, abbates) | provosts | heads of collegiate churches; not the prepositi row (superiors). Ruled 2026-12-25 (coordinator, delegated; *Blasph.* wave 12, proposed by the translator). |
| perplexus | perplexed | The moral-theology sense: bound to sin whichever way one turns. Ruled 2026-09-28. |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. Ruled 2026-09-28 (coordinator, delegated). |
| indebitare se | to make oneself a debtor | Sense doubtful; C note (*Dial.* 85.15). Ruled 2026-09-28 (coordinator, delegated). |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). Ruled 2026-09-28 (coordinator, delegated). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| detegere | to expose | "wipe away" (T. p. 366) |
| laude digni | worthy of praise | (T. p. 366) |
| arguitur per | it is argued by appeal to | "X raises objections" (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| prevaricator; prevaricancia; prevaricacio | transgressor; transgression; transgression | Ruled 2026-09-28 (*prevaricacio* 2026-10-08, *Pot. pape* 155.10). *Basali prevaricancia* (*Dial.* 9.24) is doubtful: see its C note. |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| mendicacio; mendicare; mendicitas | begging; to beg; beggary | Kept apart; *mendicitas* is DR's "beggary" (Prov. 30:8). Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| prevaricari | to transgress | The verb of *prevaricator*. Ruled 2026-09-28. |
| servitivus | serviceable | Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| intendere (a thesis) | maintain | Scholastic "hold, argue for": *intendimus quod* → "we maintain that" (epil-a 86.4, 90.19). "Intend" only for purpose. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. Ruled 2026-10-02 (*Eccl.* 14). |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Ruled 2026-10-02 (*Eccl.* 14). Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| ritus | rite | Any usage or observance, not only liturgical. Ruled 2026-10-02 (*Eccl.* 14). |
| ydiota | unlettered man | Never "idiot". Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". Ruled 2026-10-02 (*Eccl.* 16, 366.29). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| potencia absoluta | absolute power | Ruled 2026-10-02 (*Eccl.* 16, 375). |
| presbiteri conducticii | hired presbyters | Ruled 2026-10-02 (*Eccl.* 16, 374). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| legalia | the legal precepts | Of the old law, beside *cerimonialia* "ceremonial precepts". Ruled 2026-10-02 (*Eccl.* 17, 389.2–3). |
| dotes (docium) beatorum; dotes corporis | the dowries of the blessed; the dowries of the body | Ruled 2026-10-02 (*Eccl.* 17, 396.6). |
| christianus in figura / in effectu / in fructu | Christian in figure / in effect / in fruit | Ruled 2026-10-02 (*Eccl.* 17, 397–398). |
| diffinicio | definition | Beside *descripcio* (also "definition", frozen row governs): where the two stand together a C note gives the Latin. Ruled 2026-10-02 (*Eccl.* 17, 403.25). |
| argumentum ad hominem | argument to the man | Ruled 2026-10-02 (*Eccl.* 17, 405.13). |
| habitus fidei | habit of faith | Ruled 2026-10-02 (*Eccl.* 17, 407–408). |
| pars quantitativa | quantitative part | Ruled 2026-10-02 (*Eccl.* 17, 406–407). |
| ecclesia nuncupativa | the church in name only | Ruled 2026-10-02 (*Eccl.* 17, 408.27). |
| secundum presentem iusticiam | according to present justice | As against predestination; "present justice" is the established rendering (11 chunks; 18-a conformed). Ruled 2026-10-02 (*Eccl.* 18, 415–416). |
| falsarius | falsifier | The opponent's epithet. Ruled 2026-10-02 (*Eccl.* 17, 414.6). |
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| persona successiva | successive person | Ruled 2026-10-02 (*Eccl.* 17, 414.1). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| circumscriptive | circumscriptively | Ruled 2026-10-02 (*Eccl.* 18, 423.24). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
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
| evidencia topica | topical evidence | Pairs with *argumentum topicum*. Ruled 2026-10-02 (*Eccl.* 19). |
| porisma | porism | A consequence drawn from a principle; kept apart from *corollarium* "corollary". Ruled 2026-10-02 (*Eccl.* 19, 462.22). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| perplexitas | perplexity | The noun beside *perplexus* "perplexed". Ruled 2026-10-02 (*Eccl.* 19, 470.3). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. Ruled 2026-10-02 (*Eccl.* 20, 481.14). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pars integralis | integral part | Ruled 2026-10-02 (*Eccl.* 21, 514.15). |
| res sacramenti | reality of the sacrament | Ruled 2026-10-02 (*Eccl.* 21, 511.8). |
| gracie gratis date | graces freely given | Kept apart from *gracia gratificans*. Ruled 2026-10-02 (*Eccl.* 21, 512.13). |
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
| indulgere | to indulge | The etymology (*inde* + *algere*) turns on the verb. Ruled 2026-10-02 (*Eccl.* 23, 549). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| copia / habundancia | plenty / abundance | Ruled 2026-10-02 (*Eccl.* 23, 553.15, 555.20). |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. Ruled 2026-10-02 (*Eccl.* 23, 563.10). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| premium accidentale | accidental reward | Ruled 2026-10-02 (*Eccl.* 23, 565.6). |
| venia | forgiveness | Kept apart from *condonacio* "pardon". Ruled 2026-10-02 (*Eccl.* 23, 573.4). |
| casus calculatorii | calculatory cases | Ruled 2026-10-02 (*Eccl.* 23, 574.32). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. Ruled 2026-10-02 (*Eccl.* 23, 575.31). |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). Ruled 2026-10-02 (*Eccl.* 23). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| potencia | CONTEXTUAL: potency / power | "Potency" inside Aristotle's analysis of *dynamis* (active / passive potency, rational potency, the potency terminated); "power" elsewhere (God's power, free choice, might). Wyclif uses *potestas* and *potencia* interchangeably (*potestas vel potencia*, *Pot. pape* 4.7): a pair is "power or potency" with a **C** note. Keeps *potencia absoluta* "absolute power". Ruled by Wilson 2026-10-07 (*Pot. pape* 01-a review). |
| potentatus | CONTEXTUAL: sovereignty / potentate | The abstract "sovereignty" (*Pot. pape* 4.27); of the person who holds power "potentate" (*Pot. pape* 14.20, 15.13, 16.17, 20.28, 22.20, 23.13, 27.13), no note needed where the person is plain. Ruled 2026-10-07 (coordinator, delegated). |
| Ardmacanus; dominus Ardmacanus | Armachanus; the lord of Armagh | Richard FitzRalph. The bare name stays "Armachanus" (as in *De ecclesia*); with *dominus* "the lord of Armagh" (card). Ruled 2026-10-07. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| licencia | licence | Permission granted; never "power". Wyclif usually sets it against *potestas*, but can also identify the two where power is defined as a grant (*illa licencia est potestas*, *Pot. pape* 21.29): render "licence" either way and let the argument show which. Ruled 2026-10-07 (*Pot. pape* 41.21); qualified 2026-10-12 (close-out R1).|
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| trahere in consequenciam | draw into a precedent | The legal idiom; *consequencia* stays "inference". Ruled 2026-10-07 (*Pot. pape* 94.13). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| criminosus | criminous man | Ruled 2026-10-07 (*Pot. pape* 06-c). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| maneries | kind | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.17). |
| status (disposicionis, virtutis, …) | state (of disposition, of virtue, …) | Ch. 6 turns on it (a man's state changed by sin). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-g). |
| preeminencia | preeminence | Kept apart from *primatus* "primacy". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| correpcio fraterna | fraternal correction | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-i). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| generalis attornatus | general attorney | Legal term (a proctor with general powers). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 140.10). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| paterfamilias | householder | DR's word (Matt. 20:1 etc.). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 164.8). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| influencia (celestis) | (celestial) influence | Astrological sense. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 172.1). |
| heresis realis | real heresy (heresy in deed) | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 159.13). |
| impertinens; impertinencia | irrelevant; irrelevance | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 179–180). |
| eleccio equivoca | equivocal election | Ch. 8's two elections (God's and men's). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 177.4). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| connexio | conditional (proposition) | Logic: the "if … then" proposition. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 189.1). |
| infundabilis; infundabiliter | without foundation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 195–196). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| pompare; pompacio; pompa | boast; boasting; boasting | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 204.11). |
| extollencia | exaltation | Self-exaltation of the proud. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.5). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| memorativa potencia | memorative power | A faculty of the soul (the "power" sense of *potencia*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 219.27). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| replicatur; replicatum | it is rejoined; rejoinder | A further objection against an answer; kept apart from *respondetur* "the reply is" (so 04-b). Ruled 2026-10-08 (coordinator, delegated; conformed 10-e, 10-g). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| neutra | neutral things | Things neither commanded nor forbidden (obedience *in neutris*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.19). |
| eleccio passiva / activa | passive / active election | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 254.31). |
| equivocacio | equivocation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.1). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 263.2). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| summus sacerdos | high priest | DR; kept apart from *summus pontifex* "highest pontiff". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 265.20). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| summum sacerdocium | high priesthood | Cf. *summus sacerdos* "high priest". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-c, 11-d). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* ch. 11). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| episcopus Nullatensis | a bishop "of Nowhere" | Ruled 2026-10-02 (*Eccl.* 23). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| correptibilis | open to reproof | Beside *corripere* "reprove". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 301.3). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| sacramentum cesareum | caesarean sacrament | Ironic. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 320.23). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| refuga | deserter | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 325.27). |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 328.18). |
| gradus (of belief) | degree | The four degrees of belief (*Pot. pape* 327.18 ff.). Ruled 2026-10-12 (coordinator, delegated). |
| potissimus; pocior (Antichristus) | foremost; greater | Superlative and comparative kept visible as a pair. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.28, 331.12). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| illibertare | rob of liberty | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 351.13). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| gravandi | those to be charged | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 360.24). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| papatus; racio papatus | papacy; the nature of the papacy | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 365.17). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| ars cesarea | the caesarean art | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| servitus ydolorum | servitude of idols | Beside *servitus laboris*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.28). |
| cesaree (adv.) | in caesarean fashion | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 403.25). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| insolubiliter | inextricably | Kept apart from *insolubilia* "insolubles". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 404). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| postponere | set aside | "put after". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.8). |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.14). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| cordatus | stout-hearted | Not "wise" (C note where it leans). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.6). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| sectivagus | sect-roving | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 266.5). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 316.12). |
| pompaticus | boastful | Beside the *pompare* row. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 09-l). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| penitencia (the sacrament) | penance | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| copia sacerdotis | access (to a priest) | The availability of a person; apart from *copia* "plenty". Ruled 2026-11-09 (coordinator, delegated; *Pen.* 333.4). |
| claves | keys | The power of the keys; the compound row *claves potestatis / auctoritatis* stays. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.10). |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.12). |
| auricularis; auriculariter | auricular; auricularly | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.21). |
| absolvere; absolucio | absolve; absolution | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 337.22). |
| obiectus (noun) | objection | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.28). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| delecio | blotting out | Beside *delere* "blot out". Ruled 2026-11-09 (coordinator, delegated; *Pen.* 338.8). |
| reditus (a coming back) | return | Apart from the *reditus* "revenue(s)" row. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.29). |
| salutare (arguments) | greet | Ironic: to touch on in passing. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.1). |
| exemplari | be modelled | Beside *exemplaria / exemplata*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.15). |
| cessio (quoad locum) | giving-way | The noun of *cedere* "give way". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.20). |
| concordancie (legum) | concordances | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.29). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 11-a: write to `/Users/wilsonpruitt/wyclif/chunks/blasphemia/wyc-blasphemia-11-a.md`

### Scaffold

````markdown
---
chunk_id: wyc-blasphemia-11-a
work_la: Tractatus de blasfemia
work_en: On Blasphemy
volume_slug: blasphemia
editor: Michael Henry Dziewicki
year: 1893
pages: "157.2–161.2"
divisions: "cap. 11 (heading 'CAPITULUM UNDECIMUM.' at 157.0); part 1 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswyclift01wyclgoog, iohanniswycliftr13wycl, latinworks02wycl, tractatusdeblasp00wycl]
check: "1092 words; 1085 confirmed by Fordham or the vote; 2 runs stood by rule (both witnesses garbled); 5 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks02wycl, leaves n200–n204 (printed p. = leaf − 43)"
status: draft
---

# *De blasphemia*, chapter 11, part 1: [TITLE]

## ¶1 · 157.2–157.15

> [p. 157] Restat ulterius videre de dubiis concernentibus istam materiam. Et primo, si sit expedicius publice penitere. Et videtur, quod sic, quo ad penitentem. Nam quanto cum maiori pudore eque contritus penitet, de tanto est sua penitencia meritorior. Sed hoc fit comuniter de publica penitencia coram multis: ergo, comuniter talis penitencia foret meritorior, et sic expedicior. Minor patet per experienciam et racionem. Si enim peniteri coram unica persona sit ponderosum, foret cum paribus magis ponderosum penitere publice coram ipso et multis consorciis; cum penitenti sit evidens quod solitarius, audiens confessionem suam, sigillabit eam, nulli reserans nisi deo, non ut puniat, sed remittat; quod consilium non est ita evidens multitudini detectum.

[ENGLISH]

## ¶2 · 157.17–158.2

> [p. 157] Item, forma penitendi servanda exprimitur in lege nova vel veteri, cum omnis alia forma sit apocrifa, non a deo observanda; sed in utroque testamento fit mencio de penitencia publica, non privata; ergo, illa est pocius observanda. Minor patet de Achan Josue 7°, qui ex mandato Domini debuit seculari principi et populo confiteri. Et tantam evidenciam de confessione solitaria non audivi. Et idem patet de beato Petro, qui flendo amare fructuose penituit. Paulus autem 1° Thymoth. p°. in scriptis publice confitetur quod fuit blasfemus. Papa eciam Marcellinus, martir gloriosus, post thurificacionem diabolo confessus est publice peccatum suum fratribus suis et processit ad martirium, ut patet 21 dis. capitulo [p. 158] Nunc autem. Confessio autem auricularis non ex tanta auctoritate vel utilitate legitur processisse.

[ENGLISH]

## ¶3 · 158.3–158.18

> [p. 158] Item, ut scola hodie fatetur concorditer, meritorium est iterum confiteri eadem peccata eciam dimissa, quociens uni sacerdoti vel pluribus fuerint publicata, et hoc potissime propter verecundam displicenciam de comisso: cum ergo tanta vel maior potest esse pudorosa displicencia pluribus publice confitendo, videtur iuxta primum argumentum quod nedum licitum sed meritorium est confiteri crimina coram multis: sic enim absolvunt multi et simul eandem personam iam mortuam, et per consequens licet eis simul in casu absolvere iam viventem. Sive enim per modum diffinicionis sive per modum rogacionis processerint multi sacerdotes absolvendo mortuum, tanta vel maior racio est sic simul absolvere iam viventem. Ipse enim capacior est fructus talis absolucionis, cum multis videtur quod absolucio iam mortui quo ad delecionem criminis caret fructu.

[ENGLISH]

## ¶4 · 158.19–158.26

> [p. 158] Insuper videtur quod sicut licet pluribus sacerdotibus simul absolvere iam viventem, sic licet sibi simul illis omnibus confiteri; quia aliter absolucio foret indignior propter confessionem huiusmodi ex maiori fervore caritatis transfusam; et dicere quod illusione irracionabili fundatur ecclesia, foret episcopos accusare. Sicut ergo licet successive detegere eandem confessionem multis presbiteris (et sic in casu notificare eandem culpam omni homini), sic et simul.

[ENGLISH]

## ¶5 · 158.27–159.12

> [p. 158] Hic videtur mihi quod pro neutra parte est generaliter regulandum; quia dum confitens de comisso magis conteritur et maius remedium apponitur de cavendis peccatis futuris vel de possibili comittendis, de tanto est confessio laudabilior, sive facta fuerit soli deo sive deo et militanti ecclesie, abscondite vel aperte. Et si dicatur quod ista sentencia non consonat legi ecclesie, dicitur ex fide quod consonat Cristo, quia racioni et ecclesie triumphanti. Et si dicatur discordare ab ecclesia militanti, superest declarare, primo, quod illi a quibus discordat, sunt vera ecclesia; 2° quod illi non in isto errant, sed in hoc fundacionem capiunt a scriptura; et [p. 159] de tanto, sed non amplius, oportet fideles eis obedire. Et sic omnis obediencia reducenda est ad Cristum abbatem ordinis cristiani; et alii blasfemi sunt tamquam refuge respuendi. Et si queratur, que confessio sit in maiori parte probabilior et scripture conformior: dicitur quod confessio generalis, ut patet ex dictis. Unde videtur quod diabolus, ut magis abscondat confessionis nequiciam, introduxit regulariter confessionem absconditam. Conceditur tamen quod quandoque expedit publice, quandoque abscondite, quandoque neutraliter, Cristi vicariis confiteri; et illam libertatem cristiani ordinis, tenendo semper religionem Cristi, debet catholicus observare.

[ENGLISH]

## ¶6 · 159.13–159.27

> [p. 159] Sed pars anticristi tantum adhuc prevalet, quod innititur isti porismati plus quam fidei: ecclesia romana sic sentenciat; ergo, hoc tamquam articulus fidei est tenendum. Et fallacia ista diaboli magis obnubilat fidem catholicam, cum multis videtur argumentum topicum: Curia illa ex auctoritate sua illud sentenciat: ergo, hoc est perfidia anticristi. Ideo cum manifestum sit ex fide, quod oportet in quocunque credibili supra illos racionem requirere, patet quod oportet quemcunque dicta illorum tamquam neutra postponere, vel contempnere ut suspecta; habemus enim fidem legis dei in copia, etsi non mendicemus peripsimata anticristi. Leges autem vel raciones opposite faciliter sunt solvende. Vel enim equivocant de ecclesia romana, vocando illam pure Cristi et Petri vicarios, vel anticristive exercent simplices per tradiciones proprias et fulmina, cum minis cesareis machinatis.

[ENGLISH]

## ¶7 · 159.28–160.12

> [p. 159] Habet autem ecclesia romana usum suum et ecclesia anglicana usum disparem, plus vel eque probabilem; nec sunt contrarii, dum inculpabiliter servaverint substanciam fidei cristiane; ut aliqui fideles capiunt eukaristiam specialiter die cene, et alii die Pasche. Primi sunt moti tripliciter: primo, quia Cristus cum suis apostolis, quem debemus sequi omnino, illo die sacramentum illud primo instituit et comedit; 2°, quia propter duos dies sequentes est dies illa remocior a turbacione seculari et crapula die pasce, et 3° quia prior ecclesia, que prudencius, ita instituit. Scribitur enim in de Consecracione dist. 2° in cena domini: “A quibusdam recepcio [p. 160] eukaristie negligitur, que quoniam in eodem die ab omnibus fidelibus (exceptis his quibus pro gravibus casibus inhibitum est) percipienda sit, ecclesiasticus usus demonstrat, cum eciam penitentes eodem die ad percipienda corporis et sanguinis dominici sacramenta reconcilientur.” Hec Sother papa, cuius evidencia vel auctoritas non est minor quam dictum Fabiani ibidem: Et si non frequencius; vel dictum Innocencii 3ⁱⁱ in 5° decretalium: Omnes utriusque sexus; quia tunc ad religiones privatas secundum erimoniarum observancias nimium declinarunt. Unde patet quod tradere de isto regulas generales est presumptive stulticie.

[ENGLISH]

## ¶8 · 160.13–161.2

> [p. 160] Ideo Augustinus ibidem dicit: “Cottidie eukaristie comunionem accipere nec laudo nec vitupero; omnibus tamen diebus dominicis comunicandum hortor.” Et infra: “Dixit quispiam non cottidie accipiendam eukaristiam, alius affirmat cottidie. Faciat unusquisque quod secundum fidem suam pie credit esse faciendum.” Et ponit exemplum de Zacheo et centurione. Item ostenditur in dicto beati Ambrosii eukaristiam esse spiritualiter continue assumendam. “Si quocienscunque effunditur sanguis Cristi in remissionem peccatorum effunditur, debeo semper accipere, qui semper peto medicinam; ne itaque simus de numero eorum quos Cristus dicit quod colant culicem et degluciunt camelum, non preponderemus dies vel tempora, sed quandocunque racio ducit nos accipere eukaristiam vel facere opus quodcunque meritorium, faciamus.” Et ita, licet succedens episcopus romanus preceperit sub pena gravi cunctos fideles adultos in die pasche recipere eukaristiam annuatim, verum, inquam, est, quod sic debent facere, nisi racio excuset. Racio autem sufficiens est multis fidelibus quod die cene, quando fuit eis devocius, manducarunt. Et si allegatur obediencia servanda pape: moveat illud claustrales, qui observant cerimonias sui privati ordinis preter necessarie introducti. Nos autem teneamus libertatem primevam legis Cristi, scilicet ut non simus [p. 161] oppressi iugo iudayco. In neutris vero nobis condescendamus populo cum quo vivimus.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 157: *1°* (print "Thymoth. 1° ... p°" line; print = bt) [SUB]
  - 157: *p°.* (print = bt) [SUB]
  - 160: *facere* (print = bt ("vel facere opus")) [SUB]
  - 160: *in* (print = bt) [SUB]
  - 160: *allegatur* (print = bt) [SUB]
- **Omitted per §3.5 / kept in the English** (margin matter): reference Matth. rnandato (157.14); reference Habet (159.30); reference Augustine (160.13).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 157:
forma penitendi servanda exprimitur in leee Both the old
. r r . .f ° and the New
veteri, cum omnis alia forma sit apocrifa; non Law make
observanda; sed in utroque testamento fit mencio m?ntion of
\ " _ _ public penance,
publica, non privata; ergo; illa est pocius as in th case
Minor patet de Achan Josue y°7 qui ex of Achan,
Domini debuit seculari principi et populo
Et tantam evidenciam de confessione solitaria
Et idem patet de beato Petro, qui Jlendo ot Saint Peter,
fructuose penituit. Paulus autem 1 0 Thymoth. p°.
pubhce confitetur quod fuit blasfemus. Papa and of Pope
Marcellinus, martir gloriosus, post thuriticacionem while private
confessus est publice peccatum suum fratribus base^don^no
processit ad martirium, ut patet 2 1 dis. capitulo such authority.
in marg. B; deest A. 4. quo deest A; ib. punitatem A.
BC. 11. pudorosum BC. 12. ipsa BC. 14. reservans B.
20. non privata deest A; ib. igitur C. 21. Achor A;
22. Domini deest A. 25. Thess. 5 A. 26. confiteri A.
in marg. B.

[Read from the plate (the OCR above lost or garbled these entries; where they differ, these govern):]
1. Cap. II in marg. B; deest A.
10. pudorosum BC.
17. Ideo A.
21. Achor A; Acham C.
27. Marcellinus in marg. B.

p. 158:
*■ prodcst si confitearis in marg. B. 5. replicata B. 6. vere-
y cundiam A. 7. igitur C; ib. pudoTa A. 10. crimina deest B.
deest A. 17. tamen AB. 22. fervorc A; fervore maiori C. 24. bic
igitur C. 27. inquit pro mihi C. 36. 20 superest AB; Sed primo
superest declarare primo C. 38. ex pro a B.
[. Decr. Grat. ia Pars, Dist. XXI, c. 7.

[Read from the plate (the OCR above lost or garbled these entries; where they differ, these govern):]
11. absolvunt deest B; ib. et deest B.
14. per modum deest A.
16. est deest A.

p. 159:
deest B. 3. tocius ordinis B. 4. queritur B. 11. ut et A.
B; p ipfia lnrasura post a C. 27. in pro et AC ; in B.
A. 3o. contrarie B ; contraria AC. 34. deus A. 38. illam
ita BC. 38, 3g. in de 9. 3 2a A.
Peripsimata. Cf. Sermones II, 297, 1. 21, 1 Cor. IV, i3.
Grat. 3a Pars, De Cons. Dist. II, c. 17.

[Read from the plate (the OCR above lost or garbled these entries; where they differ, these govern):]
1. sed deest B.
23. p ipima B; p ipfia rasura post a C.
29. angelica A.
38. illam pro ita A; ita BC.
23. Peripsimata. Cf. Sermones II, 297, l. 21, 1 Cor. IV, 13.
39. Decr. Grat. 3a Pars, De Cons. Dist. II, c. 17.

p. 160:
1. qm A. 14. non laudo accipere C. 17, 18. secundum quod A.
22. in testimonium et in C; ib. Cristi deestC. 26. conducit B. 3;. ut
deest C.
8. Decr. Grat. 3a Pars, De Cons. Dist. II, c. iG. 9. See
p. 112. i3. Decr. Grat. 3a Pars, De Cons. Dist. II, c. i3.
21. Decr. Grat. De Cons. Dist. II, c. 14.

p. 161:
1. introducto C. I, 2. conscendamus C. 4. racionabiles B; ronales C.
5. quem HC. 8. mvenis omnes MSS. i3. dirrupere C. 14. exigentes B.
16. fuit A ; iiant B. 21. negant C. 22. tamen deest AC. 25. excellens B ;
ib. statuentem deest B. t8. ab albo A; a capo B. 29. d^vur A.
3o. que communis AB. 3i. tunc pro etsic A. 32. si pro connexionis;
ib. ht C. 36. statuerit ac fecerit C.
27. Habitum. See De Apostasia, pp. 3, 4.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
(none recorded)
```

---

## Chunk 11-b: write to `/Users/wilsonpruitt/wyclif/chunks/blasphemia/wyc-blasphemia-11-b.md`

### Scaffold

````markdown
---
chunk_id: wyc-blasphemia-11-b
work_la: Tractatus de blasfemia
work_en: On Blasphemy
volume_slug: blasphemia
editor: Michael Henry Dziewicki
year: 1893
pages: "161.3–165.40"
divisions: "cap. 11 (heading 'CAPITULUM UNDECIMUM.' at 157.0); part 2 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswyclift01wyclgoog, iohanniswycliftr13wycl, latinworks02wycl, tractatusdeblasp00wycl]
check: "1416 words; 1414 confirmed by Fordham or the vote; 1 runs stood by rule (both witnesses garbled); 1 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks02wycl, leaves n204–n208 (printed p. = leaf − 43)"
status: draft
---

# *De blasphemia*, chapter 11, part 2: [TITLE]

## ¶1 · 161.3–162.9

> [p. 161] Sed gradus persone, evidencia sue consciencie, ac cetere racionales circumstancie sunt pensande; ut si ipsum moveat devocio et inpulsio spiritus comunicari singulariter die cene, quis papa vel cardinalis vel lex quam statuit, prohiberet? Sed esto quod insane decreverint quod sub quantacunque pena inventa quilibet eis obediat, faciendo quod ipsi imperant, ut sic eorum potestas appareat: certum est quod ipsi non habent potestatem hanc legem statuere; sed usurpacione supposita, fidelis debet pro observacione libertatis Cristi hoc iugum scribarum secure disrumpere, ut patet Act. 15°, ex decreto apostolorum. Ideo, exigendo talem obedienciam, debent fundare saltem eius consonanciam legi Cristi. Modo autem multa sunt neutra et possunt bene fieri vel omitti; et tamen legem statuere quod hoc fiat regulariter sub gravi pena, excedit humanam potenciam. Immo hoc temptans incurrit blasfemiam; et in isto laborant propter extorquendam luciferinam obedienciam multi prepositi ordinum privatorum. Non negatur tamen quin licet in talibus neutris unam partem eligere socialiter ex consensu. Sed statuere legem condicionalem eternam vel universalem ante statuentem, excedit humanam potenciam; et extollens statuentem supra deum, confirmat blasfemiam. Quis, inquam, potest statuere, quod si quis religiosus mutat habitum ab albo in nigrum, a cappa in tunicam, sic de aliis ritibus per quos religiosi nostri ut per essenciales differencias distinguuntur? Cum, inquam, talis veritas connexionis sit absolute necessaria et eterna, et sic supra omnem ordinacionem humanam, subiacens soli ordinacioni divine; vel sit simpliciter impossibilis: tunc non potest esse vel al aliquo ordinari. Quicumque in sectis ordinacionem talem defenderit est hereticus plus vel minus. Si autem statuerit quod quicumque sic vel sic fecerit sit taliter puniendus in idem [p. 162] redit, cum sit eadem sentencia. Ut, posito quod papa Innocencius tercius statuerit quod quicumque laicus comunicatus fuerit die parasceves, non in pascha, peccet mortaliter et sic graviter puniatur, blasfemat indubie, hereticans fideles et papas qui hoc non servarunt in ecclesia primitiva. Sed quid stulcius? cum lex talis universalis foret supra vires hominum, ymmo supra racionem, et per consequens supra deum; et sic foret quelibet talis statuicio venenosa.

[ENGLISH]

## ¶2 · 162.10–163.17

> [p. 162] Et istud confirmatur ex hoc quod ante talem statuicionem foret quodcunque tale opus ex dei ordinancia liberum atque neutrum, sed post statuicionem talem, ut fingitur, est opus dampnabile, et eius oppositum ad meritum limitatum: ergo, subiacet statuicioni humane taliter ordinare, quod videtur deo non posse competere; quomodo ergo liceret illiberare opus dei, quod eternaliter ordinavit esse sic liberum? Item, si opus tale incipit esse dampnabile, cum talis instituens non de facto extollitur supra deum, oportet deum verum ex statuicione servili gravare tempore gracie legem pene: quod repugnat racioni libertatis et bonitatis divine. Que, rogo, libertas in deo, quod necessitetur propter statuicionem de possibili anticristi punire servum suum severius sine causa? Anticristus autem, legem istam stabiliens, petit hoc metricum proprium soli deo: Sic volo, sic iubeo; sit pro racione voluntas. Item, possibile est quod sicud in talibus neutris duo statuentes contrarie (nec est racio, quare unus, quin per idem uterque) inniti debet ut statuicio sua robur habeat, et sic deus contradictoria approbaret. Summum itaque miraculum, sed summe monstruosum, foret simul tempore gravare et facilitare eadem opera. Ut si gilbonensis statuat quod omnis fidelis comunicabitur die parasceves, non in pascha, et Urbanus noster statuat, quod solum in die pentechostes vel alio quocunque, et uterque annectat penam spiritualem, patet quod non maior foret necessitas in dicta [p. 163] lege Innocencii IIIⁱⁱ, quam in istarum altera vel utraque. Ideo non dubium quin leges tales sunt plene blasfemia; ut sicut dicitur deum non preordinasse penam pro peccato Lini antequam papa vel alius ydiota iniunxerit; sic dicitur quod pena pro tali opere non est racionabilis antequam papa statuerit taliter faciendum esse sub tanta pena, et postea deus consequitur confirmando. Et eadem est consideracio de sectis privatis, que usibilia statuunt sub anathemate non sic uti. Ideo, ut sepe dixi, multa observata ut regule privatorum ordinum sapiunt blasfemiam et heresin manifestam. Cum igitur deus dicit Petro, Act. 10. Quod deus purificavit, tu ne comune dixeris, qua fronte presumeret refuga per quem nullius religionis sumpsit exordium pro lege universali vel condicionali statuere quod vesci non libet et tegumentis non libet uti taliter sub hac pena? Honoremus igitur solum religionem institutam a domino veritatis.

[ENGLISH]

## ¶3 · 163.18–164.8

> [p. 163] Sed contra istud instatur quod non licet vovere quidquam facere, nec cristiano statuta edere, nec pape cum aliquo dispensare. Sed primum dicitur negando assumptum. Conceditur tamen quod oportet in omni voto humano subintelligi condicionem, si deus voluerit, ut patet alibi. Quando autem quis fatue vovet preter vel contra religionem cristianam, debet statim dimittere et de stulticia penitere. Nec licet concedere novas leges propter talem stulticiam obligandi, quia sic liceret a religione Cristi totaliter variare, et totum genus neutrorum, vel quod Cristus dictavit esse licitum ex voto et religione facere non licere. Absit ergo Cristianum presumere ut statuicione sua stolida negacio, que vis vel veritas conexionis incipiat, ymo quin liberius potest homo post progressum in religione Cristi quicquid facere quod prius potuit, si non obsit apostasia implicans quod in deterius retrocedit. Deus autem facit, non quod talis non potest licite facere tale opus, sed quod modo est sibi illicitum taliter operari. Et sic talis actus non est sibi neuter, nec forte aliquis umquam fuit; sed credere quod ex nuda ordinacione humana opus sit criminosum quod aliunde foret meritorium, sapit Anticristi blasphemias; cum oportet illum in cuius manu sunt vicissitudines [p. 164] temporum dare crementum virtutum. Et sic statuere vel vovere irracionabilia, foret luciferina demeneia; vovere neutra foret illibertans stulticia: sed vovere religiosa, cum sint in scriptura sacra implicita, foret prudencia faciens quod voluntas dei sit propensius executa. Sed longe a peccatoribus et dictas leges infames statuere ex hoc quod licet opus tercii modi prudenter vovere.

[ENGLISH]

## ¶4 · 164.9–164.29

> [p. 164] Et sic dicitur ad secundum et 3ᵐ, quod licet statuta condere et cum ligatis irracionabiliter dispensare, dum tamen lex scripture sit exemplar ad dirigendum talia opera sapienter. Numquam autem sunt ipsa licita, nisi deus prius illa fecerit approbando. Ideo apostoli nichil fecerunt, nisi ex inspiracione divina, ex Cristi consilio, vel sorte a deo propter meritum sortiencium regulata. Sed hec racio fuit in primitiva ecclesia, quando emergebat casus necessitans. Sed modo ceci prepositi audenter multiplicant leges quas nesciunt stabilire. Ideo fideles debent ipsas non admittere vel temere admissas excutere, et de lege ac religione Cristi, dimissis aliis, contentari. In aliis autem levibus debet fidelis modos licitos 2ᵐ comunem dei influenciam observare, et non illibertando dei ecclesiam pro quocunque facto legem statuere. Lex enim dicitur a ligando, et non debet statui nisi in arduis, ut consiliis ewangelicis et preceptis; et sic lex ewangelica per se sufficit sine plure. Tradiciones autem et statuta localia, cum phas et nephas plurimum sunt permixta. Ideo perfecti viri ipsa vel negligunt, vel, lege dei attenta sedule, parvipendunt.

[ENGLISH]

## ¶5 · 164.30–165.8

> [p. 164] Sed 2° principaliter arguitur de clavibus vel sigillo confessionis, quod licet in multis casibus confessionem detegere. Probatur primo racionabilitas eius ex utraque parte legis dei docentis quod debet esse publica et per [p. 165] consequens multis cognita. Ille ergo qui pluribus revelat confitibile non reserat nisi detegendum; quod licet bene facere, sicut deus pandet in finali iudicio, et Petrus publicavit, Act. 5. de Anania et Zaphira. Non enim videtur racio istius malicie, nisi quod fideles subtrahant a confessione auriculari intendentes confessioni publice vel confessioni quam facerent fructuose soli deo; quod videtur nedum tollerabile sed legale.

[ENGLISH]

## ¶6 · 165.9–165.28

> [p. 165] Item lex dei et comunis utilitas necessitant peccata confessa private esse a confessore populo detegenda; ergo lex generaliter statuens oppositum est iniqua. Antecedens videtur; posito quod quis confiteatur Petro private de prodicione populi, vel homicidio comittendo, et licet promittat Petro, quod non wult facere facinus cuius propositum confitetur, appareat tamen Petro ex signis evidentibus, quod prius confitens perverse redierit ad propositum predictum facinus comittendi, tunc videtur racione multiplici, quod talis confessio sit detegenda; primo, quia caritas ad confessum urget crimen suum excludere, quod supposito aliter commodius non posse fieri quam publicandum nephandum propositum. Et idem patet ex parte populi prodendi, cui confessor iuratur, et amitteret a sibi probabile maius bonum celando. Et ex parte Petri videtur quod propter accumulandum sibi meritum, paciendo mortem propter honorem dei et utilitatem ecclesie prodendo, in casu facinus impediret. Nam non tanta pena est iniuncta, quanta foret quecunque dei offensa.

[ENGLISH]

## ¶7 · 165.29–165.40

> [p. 165] Item, contigit sacerdotem errasse in audiendo confessionem laici, et de illo errore quotquot presbiteris pro securitate et merito confiteri. Cum ergo ad confessionem huiusmodi requiritur in casu peccati primi laici deteccio, videtur quod licet in casu multiplici peccata detegere. Si enim multi istorum sacerdotum fuerint post modum degradati, vel percepti ordines indebite percepisse, quomodo non posset primum peccatum per presbiterum fore licite populo publicatum? Ut ponitur in casu quo confessor cadat in phrenesim, vel morbum alium, in oblivionem, vel loquacitatem, in sompno, et sic peccatum confessi publicetur.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 163: *libet* (print libet (zoomed); bt licet wrong) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 161:
1. introducto C. I, 2. conscendamus C. 4. racionabiles B; ronales C.
5. quem HC. 8. mvenis omnes MSS. i3. dirrupere C. 14. exigentes B.
16. fuit A ; iiant B. 21. negant C. 22. tamen deest AC. 25. excellens B ;
ib. statuentem deest B. t8. ab albo A; a capo B. 29. d^vur A.
3o. que communis AB. 3i. tunc pro etsic A. 32. si pro connexionis;
ib. ht C. 36. statuerit ac fecerit C.
27. Habitum. See De Apostasia, pp. 3, 4.

p. 162:
1. reddit C; ib. quod C; ib. eadem deest B. 2. tercius deest BC.
4. tunc pro et sic B. 5 f>uan'nt = servayerunt C. 10, 11. institu-
19. verum deest B. 22. que C. 25. proprium soli deest C.
27. sint B. 32. opera dei BC; ib. gibbonensis B. 34. petechosten (sic) A;
pethecostes C. 36. quid A.
] 5. Non posse competere. Because it is impossible to suppose
God leaving us no action that we are free to make or not to make.
25, 26. Juvenal. Sat. VI, L 223. Hoc volo, sic jubeo, etc.

[Read from the plate (the OCR above lost or garbled these entries; where they differ, these govern):]
10, 11. institucionem B.
14. after meritum blank space, tm B.
15. non posse deo C.

p. 163:
Absit ergo Cristianum presumere ut statui- No laws should
... r . . therefore be
stolida negacio, que vis vel veritas conexionis made to oblipe
ymo quin liberius potest homo post progressum such t0
Cristi quicquid facere quod prius potuit, A Christian in
&,. i ' lollowing his
apostasia implicans quod m deterius retro- religion is freer
autem facit, non quod talis non potest befo^rel1 uniei
tale opus, sed quod modo est sibi illicitum he becomes a
operan. Et sic tahs actus non est sibi neuter, The
aliquis umquam fuit; sed credere quod ex oTany^aclfon
ordinacione humana opus sit criminosum quod forbidden by
ioret mentormm, sapit Anticristi blasphemias; God not
illum in cuius manu sunt vicissitudines ^^[tfo^rljte0
14. sufficit pro sumpsit C. 20. dispesare A. 27. variari AB.
potest A. 33. apostota inpleciones quidem A; implicitas
aut C. 35. non modo AC. 3o. Tunc B; ib. ibi A.
39. anticristus blasfemians A.

[Read from the plate (the OCR above lost or garbled these entries; where they differ, these govern):]
3. sic C.
31. post pro potest A.
33. apostota inpleciones quidem A; implicitas quod B.
34. aut C.
36. Tunc B; ib. ibi A.
38. unica B.

p. 164:
4. implicata foret prudencia faciens C. 6. saltare A. 7. opera BC.
9. primum B. 12. sapientis C. i5. regulatam A. 19. admissionem A.
23. Christi BC. 2(5. plica (sic) C. 27. plurium AB. 28. non
pro vel before negligunt A. 3i. confonifi C. 33. parte deest BC;
*. lege BC.
3o. Sigillo. It is known that Roman Catholic doctrine is very
absolute on this point. The priest out of confession may not
even think of what has been said in confession; so much so that
it is unanimously held that a priest, made aware in confession
that an assassin intends to waylay him on a journey, may not
put off the journey, nor take any precautions which he would not
otherwise have taken! This may serve to mark the independent
point of view taken by Wyclif on the subject.

p. 165:
confessions are
deest G. i3. propositi pro populi B. 14. wlt C.
A. 20. suppo0 G. 28. offensio G. 3^. enim deest B.
C. 36. suscepisse B. 37. populo deest A. 3g. in before

[Read from the plate (the OCR above lost or garbled these entries; where they differ, these govern):]
1. pluribus deest C.
16. redigerit A.
35. p modu C.
39. in before oblivionem deest B.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 163: Qiiod deus purificavit, tu ne comune | si deus voluerit, | ^^[tfo^rljte 0 time.
p. 164: Whether the secret of confessioti should be always kept.
```

---

## Chunk 11-c: write to `/Users/wilsonpruitt/wyclif/chunks/blasphemia/wyc-blasphemia-11-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-blasphemia-11-c
work_la: Tractatus de blasfemia
work_en: On Blasphemy
volume_slug: blasphemia
editor: Michael Henry Dziewicki
year: 1893
pages: "166.1–171.9"
divisions: "cap. 11 (heading 'CAPITULUM UNDECIMUM.' at 157.0); part 3 of 3, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswyclift01wyclgoog, iohanniswycliftr13wycl, latinworks02wycl, tractatusdeblasp00wycl]
check: "1499 words; 1499 confirmed by Fordham or the vote; 0 runs stood by rule (both witnesses garbled); 0 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks02wycl, leaves n209–n214 (printed p. = leaf − 43)"
status: draft
---

# *De blasphemia*, chapter 11, part 3: [TITLE]

## ¶1 · 166.1–166.12

> [p. 166] Si dicatur quod licet generalibus verbis peccata detegere, et ubi oblivio premuniendi est forcior, ac 3° in casu quo deus necessitet ad in casibus positis exprimendum: ad quid, rogo, valet lex tam artis penis astricta, et nulla sui particula explanata? Revera perinde est ac si lex ista non foret posita, cum verbis generalibus, signis preter verba, et taciturnitate vel nutu contingit populum multa satis cognoscere. Vel quis presbiter accusatus de isto nesciret subterfugia reperire? aut quis presbiter, hec detegens, non foret necessitatus ista depromere? cum scimus quod omnia que evenient de necessitate evenient.

[ENGLISH]

## ¶2 · 166.13–166.25

> [p. 166] Item, secundum cautelam huius legis possent peccata foveri et presbiteri intricari; nec est fundamentum vel fructus ad huius legis edicionem necessitans. Ideo in causa sue originis est suspecta. Quilibet enim subditus prelato posset exigere confessionem ab eo et inter alia dicere sibi crimen de quo prelatus ipsum argueret; et sic clauderetur os eius, ne liceat sibi arguere, licet videat ipse offerre ad periurium vel fidelem falsissime convincendum. Cautela quidem diaboli precluderet ne presbiter testimonium perhibeat necessarie veritati; necessitatus enim confessor iurare alteram partem, iuraret cum diabolo falsitatem, et per consequens contra veritatem ipsam tegeret et foveret.

[ENGLISH]

## ¶3 · 166.26–167.12

> [p. 166] Magnum itaque sacramentum in absconsione peccati vel sue delecionis, per quod honor dei et utilitas ecclesie lucescerent in effectu! Tale indubie foret sacramentum patris mendacii. Sed thobie 12: Sacramentum regis abscondere bonum est; opera autem dei revelare et confiteri honorificum est. Cum igitur singulare opus dei sit peccata dimittere, patet antecedens; ymmo confessus daret gloriam deo, veritatem sui facinoris publicando. Quomodo ergo confessor suus foret sibi in hoc contrarius post vel ante? vel ymmo, fatendo quod quis est confessor alterius, cum peccatum suum publicum sit (et supponi debet quod quilibet sit memor sic salutis sue [p. 167] omnia perfecte et integre confitendo) fatetur implicite se audivisse omnia illa facinora a confesso. Sive igitur confessi sive populus iniuriatus insurgat contra confessores huiusmodi, deficeret in hoc, eis mortuis, causa dei. Debent enim secundum doctrinam Cristi, Matth. 18, ter prudenter corripere et 4ᵃ vice deserere. Ideo evidens est quod fratres, per multos annos remanentes affectuose confessores hominum qui non resipiscunt sed pocius peiorantur, consenciunt suo facinori, et proditorie nutriunt contra Cristum. Mille sunt casus in quibus deficit hoc legis principium, quia stabilitur super confessione abscondita, que est toxicum fundamentum.

[ENGLISH]

## ¶4 · 167.13–168.16

> [p. 167] Videtur ergo quod confessio secreta, sicud quodcunque secretum aliud, servata prudencia, sit celandum; nec video magnam devocionem vel delectacionem in sic audiendo confessiones privatas. Sed postquam cessavit predicacio publica gignitiva filiorum dei in Cristo, fuit ista auricularis confessio instinctu diaboli introducta. Ille autem studeat glosare hanc legem et solvere raciones, qui delectatur in ea, et non videt quod in fide scripture esset meritorius laborandum. Meritorium quidem est detegere fallacias istas diaboli. Quilibet cristianus debet confiteri deo et ecclesie, sicud homines debent confiteri alterutri. Ymmo homo debet in casu confiteri private prudenti presbitero et facere secundum suum consilium; ergo debet ut lex statui quod omnis homo habens discrecionem et scienciam, debet semel in anno confiteri omnia peccata sua auriculariter proprio sacerdoti, Petro quidem, et in persona sua ecclesie. Sed specialiter sacerdoti data est potestas ligandi et solvendi, cum tamen paverit oves Cristi de suo pabulo, ut dicitur Joh. ult., et ligaverit vel solverit conformiter ecclesie triumphanti; et aliter nichil sibi, et dico ad Petrum vel omnes apostolos, cum aliter non sit de numero eorum quibus Christus locutus est. Probabile quidem videtur, quod solum eis concessit Cristus hanc potestatem, qui docent fidem Cristi de predestinatis vel reprobis, et sedebunt in die iudicii super sedes, iudicantes 12 tribus Israel. [p. 168] Illi enim erunt perpetuo ligati vel soluti in celis, cum tam angeli quam homines beati videbunt clare equitatem divine sentencie, et gaudebunt de eius perpetuitate. Et sic viri apostolici filios suos in beatitudinem introducent, sive heremite sive simplices sive sacerdotes, eo alcius quo copiosius et perfeccius hic predestinacionis filios genuerunt. Unde tales in Petro ligant et solvunt super terram, quando dant arras ligacionis vel solucionis finalis perpetue. Et claves regni est potestas vel sciencia sic arrandi adversus quas porte inferi (prescitorum peccata vel predestinatorum secundum presentem iniusticiam) non prevalebunt; quia tunc iniquitas diaboli foret forcior dei iusticia. Ista autem operacio clavium non consequitur eleccionem vel ordinacionem humanam de quocunque Romano pontifice, sed ordinacionem divinam secundum opera Cristi vicarii virtuosa.

[ENGLISH]

## ¶5 · 168.17–168.35

> [p. 168] Et patet quante diabolus seduxit populum, subversione divine sentencie in hoc dicto. Construit enim Anticristus quod quicquid romanus pontifex sentenciat de pena vel premio, oportet omnino quod in celestibus compleatur. Et ex hac heresi pululant blasfemie infinite. Veritas, inquam, est quod ubicunque terrarum quis fuerit conversus ad deum, sive precise per deum, sive per quemlibet eius ministrum, correspondenter ad meritum participabit et premio. Viris autem apostolicis sine accepcione personarum concessit deus potestatem subtrahendi et promovendi ad talia, dum tamen conformantur divino iudicio, sicut conformatur triumphans ecclesia. Nec debet quis pompare de tali potencia, quia eius effectus est sibi absconditus, cum deus ante vel post vel impertinenter absolucioni humane vere absolvit. Ideo, ut dicit angelus, thobie. 12, absconsa magnificencia humana totus honor debet patule dari deo. Et ista est sentencia Augustini cum aliis sanctis, licet hodie de potestate clavium et dimissione peccati nimum blasfemetur.

[ENGLISH]

## ¶6 · 168.36–169.26

> [p. 168] 3° principaliter queruntur dubia. Primo si sufficit hominem facere penitenciam, dum fuerit in mortali. Et constat quod non, cum existens in mortali, quidquid [p. 169] fecerit, peccat mortaliter; multum tamen prodest facere bona de genere. Nam in predestinato preparat ad satisfaccionem finalem; in prescito vero parvificat penam, cum maiorem alias possideret. Et ad obiectum quo dicitur in fine confessionis primo peccatum remitti, et sic valeret confessio in mortali; patet quod antecedens non probatur, cum psalmo 31° dicitur: Dixi: confitebor adversum me iniusticiam meam domino; et tu remisisti iniquitatem peccati mei. Multorum enim peccata sunt remissa, qui non taliter confessi sunt. Ideo, sicut in materia de eukaristia nesciunt satrape quando panis sit corpus Cristi, sic nesciunt instans quo quis absolvitur a peccato; sed ab omni mortali suo reperto pro infusione gracie simul absolvitur. Et contingit quod absolucio errare faciat. Contingit autem, quod occasionaliter faciat promereri. Venialia autem peccata remanent in quantumlibet confitente, cum remanserant in Petro et Johanne eciam post missionem spiritus sancti. Ideo musitant magnificantes claves, errantes, quomodo absolucio non delet veniale, cum existens in pure veniali teneatur sub pena mortalis secundum formam impositam confiteri, et dicere quod confessio delet aliquod veniale et non quotlibet quod invenitur, est infundabilis ficticia; sicut irracionabiliter fingitur quod indulgencia delet 3ᵃᵐ vel 4ᵃᵐ partem penitencie, quantumcumque varie, secundum quod anticristus voluerit limitare.

[ENGLISH]

## ¶7 · 169.27–169.34

> [p. 169] 2° dubitatur si homo sub obtentu premii tenetur multociens confiteri eadem peccata, et quando cessaret; cum confessio mentis ad deum debet esse continua. Sed non haberem subditum sic opinantem, cum superflue vexaret se et prepositum, dimitteret opus debitum, et accumularet sibi penitenciam per repeticionem replicatum inutilem; cum nec deleret culpam, nec augeret graciam, sed tolleret fructum operis racionabiliter interim faciendi.

[ENGLISH]

## ¶8 · 169.35–170.12

> [p. 169] Sed 3° dubitatur si confessus sit ad opcionem positus facere solum penitenciam iniunctam vel aliam quamcunque, [p. 170] vel quantum licet variare. Et videtur logicis quod sacerdos iniungit penitenciam, sed nullam iniungit; sicut scit confessum suum dignum pena, sed nulla pena scit ipsum esse dignum. Nam cum pena individuatur a tempore et quotlibet aliis causis suis, nec confitens nec confessus sciret notare penitenciam iniunctam, et periret clavis sciencie. Et sophista confessus diceret: non teneor facere penitenciam mihi iniunctam, quia nulla est michi iniuncta: nec communis penitencia, iuxta quam foret alia exsurgenda, quia in illa foret tanta perplexitas sicut in quacunque materia. Et ita videtur per sacramentum infundabile perplexitas insolubilis introducta.

[ENGLISH]

## ¶9 · 170.13–170.26

> [p. 170] 4° dubitatur si ex tali paternitate et filiacione sit spiritualis affinitas, et quomodo se habet ad alias. Ymmo videtur quod non solum est data sacerdoti licencia coniugandi sed ut modo stat irracionabiliter, gravatur occasio delinquendi. In isto et similibus relinquo anticristo solucionem et fundacionem dictorum, sciens quod inter sacerdotem et suum conversum est quedam spiritualis paternitas; ymmo inter Cristum et suos filios, cum Matth. 12° scribitur: Quicumque fecerit voluntatem patris mei, qui in celis est, ipse meus frater, et soror, et mater est; frater secundum spiritum, soror secundum carnem, et mater secundum naturam compositam. Deus autem reservat sibi [secundum] quandam preeminenciam nomen patris.

[ENGLISH]

## ¶10 · 170.27–171.9

> [p. 170] 5° obicitur si eadem peccata in numero redeunt. Et videtur quod sic, quia prescitus dampnabitur pro quocumque peccato quod fecerit; cum ergo multa per penitenciam sunt deleta, sequitur conclusio. Si enim homo dampnabitur pro illo peccato quod non est, tunc homo dampnabitur pro nichilo, et omne peccatum esset peccatum finalis inpenitencie; eo, quod nullum peccatum accelerari, breviari poterit vel tardari, et falsa esset prophetica Ezech. 3°. Quantum ad istud dicitur quod peccatum potest dici idem in numero quoad materiam et subiectum, vel quoad tempus, materiam et subiectum. Sic autem, stricte loquendo, non redit idem peccatum [p. 171] in numero, cum individuatur a tempore, vel quo ad terminos suos, vel quo ad successionem motus in quo consistit. Sed primo modo redit idem peccatum, ut loquitur scriptura. Peccatum eciam potest diu remanere vel in suo fructu ut pena, vel formaliter, et primo modo peccatum idem redit, et remanet perpetuo in dampnato, ut patet de peccato finalis inpenitencie. Multa autem locuta de peccatis dependent super logica et metaphisica; et nisi ut obturent Anticristos utile est tractare.

[ENGLISH]

## Notes

## Transcription notes

- **Omitted per §3.5 / kept in the English** (margin matter): reference Petro quidem, (167.30); reference Matth. in die iudicii XIX, (167.39); reference Matth. (168.11); reference SamtheSreforeUSt (170.35); reference Samatter isthe (170.38).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 166:
2. pmudi (? ?) A; premundi B; pmuendi C. 3. ca° A. 4. tunc
lex B. 5. propositum A. 11. eveniunt AC. 14. intrari omnes MSS.
18. tunc B. 22. ecclesie C. 33. gulam A. 37. sic before salutis
deest B.
11, 12. This is a well-known sophism alluded to in Logicae
Continuatio, now publishing. Omnia que evenient de necessitate,
evenient; or: Omnia que evenient, de necessitate evenient.

p. 167:
erasum G. 2. confessore G. 4. illis B; ib. mortis AB.
debent suos confessos quarta vice obstinatos deserere
6. % A. 7. p pro per A; ib. affectuosa A. 14. servatur A.
BC. 28. omnia deest B. 3o. sacerdotum A. 3i. aves A.

[Read from the plate (the OCR above lost or garbled these entries; where they differ, these govern):]
1. implicite erasum C.
5. Nota confessores debent suos confessos quarta vice obstinatos deserere in marg. B.
19. et in marg. A.
23. dicunt A.
24. alterutrum omnes MSS.
27. sufficienciam BC.
32. ecclesie twice C.

p. 168:
4. vere A. 5. sive deest A. 7. gen'nt AC. 9. perpetuo A.
10. parte A ; ib. parte inferri C ; ib. peccatorum A. 17. pcr subversionem BC.
18. autem Cristus A. 22. quis deest C; ib after fuerit qui C.
23. quod A; quelibet C. 25. apostolis AB. b5, 26. persone B.
26. subarrandi B. 29. aflectus A. 3i. absolucionem humanam B;
post absolucicionem vere C. 36. Nota in marg. A. 37. 1 morli A.

p. 169:
?. bona deest A; ib. Ex C: ib. preparat BC. 7. i3 B. 8, 9. etc.
pro iniusticiam — mei deest A. i3. de A. i3, 14. visione B.
i5, 16. occasio A. ig. musicant C; ib. erronie B; erronee C. 23. in-
venit C. 27. 3° A. 3o. ho A ; habere B; hrem = haberem C. 3i. sed
pro se A; ib. delatum A. 35. 2° AC; ib. poitus A. 36. q>mq> A.
5. I think the meaning of this somewhat obscure passage is that
sins are forgiven only (primo) at the end of confession (by absolu-
tion); against which Wyclif brings the words of Ps. XXXI. (1. 7 — 9).

p. 170:
4. cum deest A. 6. foret A. 8, 9. mihi — iniuncta deest C.
10. exemplanda AG. 14. illas alias C. 16. stat vel gravatur irracionabi-
liter B; stat irracionabiliter gravatur C; ib. gravaretur B. 22, 23. etc.
pro patris — mater est A. 23. 2m A. 23, 24. 2m A. 25. secundum
deest omnes MSS. 29. quidem A. 3i. 32. illo — pro deest C.
35. 3« deest; a gap C. 38. reddit C.

p. 171:
3. primo modo reddit peccatum idem reddit G; ib. modo twice A.
3—6. ut loquitur — redit et deest A. 8. logica pro locuta A; loguta
(sic) C; ib. super deest A. 9. obtincret anticristus A.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 166: Sacramentum regis ab- | scondere bonum est; opera autem dei revelare etZo confiteri honorificum est. | 3d slyin^f^am | his confessor,
p. 168: non prevalebunt; | other problems. . c
p. 169: Dixi: confitebor | adversum me iniusticiam meam domino; et tu remisisti | iniquitatem peccati mei.
p. 170: Quicumque fecerit voluntatem | patris mei, qui in celis est y ipse meus frater, et soror, | et mater est;
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **11-a** (pp. 157–161): p. 160 *declinarunt.*; p. 160 *isto*
- **11-b** (pp. 161–165): p. 164 *2ᵐ*
- **11-c** (pp. 166–171): none
