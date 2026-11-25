# Translation brief: civ-dom-1 44-c–44-f

You translate these 4 chunk(s) of Wyclif's *Tractatus de civili dominio, liber primus* in a single pass. Everything you need is in this file:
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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-1/wyc-civ-dom-1-44-c.md chunks/civ-dom-1/wyc-civ-dom-1-44-d.md chunks/civ-dom-1/wyc-civ-dom-1-44-e.md chunks/civ-dom-1/wyc-civ-dom-1-44-f.md` once and fix what it reports.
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

# TRANSLATOR CARD — one *De civili dominio* I chunk

This card replaces reading CONVENTIONS, the pilot and Thakkar in full: it is their working core.
Adapted from the *De eucharistia* card (2026-11-24; **reviewed 2026-11-24** on `prol` + `01-a`: `_review/REVIEW-prol-01a.md`). Read it, then `GLOSSARY.md`,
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

*Tractatus de civili dominio, liber primus*, ed. Reginald Lane Poole (Wyclif Society, 1885), from the plates
of archive.org `latinworks04wycl` (**leaf = page + 39**; leaf images in `text/civ-dom-1/raw/leaves/`).
Book I of three; the third of the twelve books of Wyclif's *Summa in theologia* (*tercius in ordine*, as the
incipit and explicit say). English exists only in extracts (Penn 2019, savaged by Thakkar; older selections).

Chunk ids: `prol` (p. 1: the incipit's two principles, *Ius divinum presupponitur iuri civili* / *Dominium
naturale presupponitur dominio civili*), `01-a … 44-l` the forty-four chapters, `reg-a … reg-d` the registrum.

- **pp. 1–442, the treatise.** Wyclif's case that lordship rests on grace: the unjust man has, properly
  speaking, no lordship, and the just man in grace has lordship of all God's goods (chs. 1–14, Poole's
  note to p. 1), with the law of charity (chs. 15–16) and the doctrine of the community of goods; then
  civil lordship and its limits, the clergy's endowments, tithes and alms, the duty of temporal lords to take
  away the goods of a church that abuses them, excommunication, and (ch. 44) the authority of Scripture over
  human law. A **treatise**: Wyclif speaks in the first person, states conclusions, raises objections (often
  in long quoted runs, every line opening with ‘) and answers them. From ch. 22 some chapters carry an italic
  title under the numeral; it is part of the heading: give its English in the heading.
- **pp. 443–460, the registrum** (*Explicit registrum suum proprium super primo libro de civili dominio*): a
  medieval summary, chapter by chapter, that came down with the work. Translate it like the text. Its
  chapter numerals and section letters stand in the margin and are not in the Latin.

**One manuscript, no sigla.** Vienna, Hofbibliothek **cod. 1341** (Books I–II; Book III is cod. 1340), an
early 15th-century hand, Bohemian by Poole's judgement (two scribes; the hand changes at f. 96B); if written in Bohemia, corrected before 1410 by two or three correctors whom Poole holds to have collated it with its exemplar (Preface, read 2026-11-24). Its columns
are cited **A, B** (recto) and **C, D** (verso): the margin sigla (`[107B`, `57A`) are folio-and-column marks,
and `*` in the print marks where a column changes; neither is in the Latin. Poole's apparatus says **cod.**
for the manuscript's reading.

**Poole's text.** With a single witness Poole conjectured "far more freely than would be necessary in regard
to most books", always naming the manuscript's reading at the foot (`16. que: cod. qua.`). Punctuation,
capitals and paragraphing are his, not the manuscript's. Scripture references are his (roman chapter +
verse); other references are the manuscript's. **`†` is Poole's obelus**: a passage he judged corrupt and
could not emend. Translate the print and give a **T** note on every †; propose a sense only if the Latin
plainly yields one, marked as ours.

**The page foot** (in your brief as "apparatus", by page) has two blocks, both keyed to Poole's **line**
numbers: the readings (`16. que: cod. qua.`) and his source notes and comments, which are rich (Grosseteste
quoted at length, cross-references "Cf. supra, p. 58, l. 14"). A reference Poole gives is `editor` in the
ledger. The OCR of it is rough: read it for sense, and read the plate foot where a reading matters.
⚠ Pages marked `[tesseract …]` were re-read from the image (the scan's OCR had lost them), rougher still; a page
whose block looks cut short (it opens mid-note) has lost lines: read that plate foot before you call the variant
list complete.
⛔ **The readings block is lost from the OCR on most pages** (found in wave 1, 2026-11-24): the "apparatus" text
usually keeps only the commentary. Read Poole's readings from the plate strip for every page,
`text/civ-dom-1/readings_strips/pNNN.jpg`. Your brief's last section says how.
⚠ **Wyclif's chapter numbers for the *tractatus primus* (*De mand. div.*) often miss Loserth's edition by one**
(his iii = Loserth ch. 2, his vi = ch. 5; found four times by wave 8): locate the matter, give Loserth's chapter,
and say in the note that Wyclif's number differs. Never "correct" Wyclif's numeral in the English.
⚠ **Poole misnumbers his lines on pp. 319, 332 and 420** (off by one, one and five): the Latin's line
numbers follow his print, so his apparatus still matches.

**Side-notes: not reproduced.** Poole's margin is a running English abstract of the whole book (~24,700
words). As with Harris's in *De incarn.*, it is not translated or shown; the headnote says so once.

## The job

The Latin in your scaffold is **established and frozen** (blind transcription of the plates, checked word
by word against Fordham's text to p. ~300 and a two-scan vote throughout; residue read on the plate). Fill `[TITLE]` (short, lower case: "no one in
mortal sin has lordship"), each `[ENGLISH]`, the notes and the transcription notes;
set `status: translated`; lint; report.

- **Headings:** keep `## ¶k · range` exactly. **Never change a range; never split a paragraph.**
- **Never alter the Latin.** A transcription error you find (a stray mark, a broken word, a side-note
  word in the text) is REPORTED, never repaired in your file: the coordinator repairs the transcription
  (`text/civ-dom-1/bt/pNNN.txt`) and refreshes the chunk's Latin. A word that looks wrong: read the
  apparatus for that line first; then, if still doubtful, the plate (`text/civ-dom-1/raw/leaves/nLEAF.jpg`,
  LEAF = page + 39 padded to four digits: p. 1 = `n0040.jpg`). The manuscript's reading (Poole's *cod.*) that gives
  the sense → translate it + **T** note; a compelling emendation → translate it + **T** note "(our
  emendation)"; neither → translate the print and flag it. Never smooth nonsense into sense. Report every
  such case. **Poole's printed text governs** (as for the Loserth volumes, ruled 2026-10-02; the
  manuscripts-outrank-the-print rule is Harris's volumes only): translate it, his conjectures included,
  unless it will not construe; the codex's reading (his *cod.*) is chosen only then, or where the source
  Wyclif quotes, read this session, agrees with it. Every departure gets a T note giving both readings.
  ⚠ Poole conjectures freely: where his conjecture and *cod.* both construe, follow Poole and give *cod.*
  in a T note when the sense differs. ⚠ **2da manu.** Poole prints the correctors' readings as a rule, the first hand
  going to the foot: `27. exigitur pro exigit emendatum 2da manu` = the print's *exigitur* is the corrector's, the
  first hand wrote *exigit*; `15. pro distribucioni, distribucio 2da manu` = the print keeps the first hand, the
  corrector wrote *distribucio*. Every 2da manu reading that touches the English gets a **T** note.
- **The registrum (`reg-a … reg-d`) summarises chapters whose Latin is already established** in this
  directory. Where its ellipsis leaves a construal open, grep the chapter's `>` blocks, follow them, and cite
  the page in the **C** note: that is construal, not source verification, and one call.
- **English layout:** `[N]` at the same word as `[p. N]` in the Latin (the chunk's first `[p. N]` is
  implicit). Supplied words in `[brackets]`, sparingly, ⛔ never in italics. **Quotations** (a quotation running on across ¶s or into the next chunk opens each ¶ with a double quote and closes only at its end; quotations inside it take single quotes) in quotation
  marks. Your brief carries Poole's **italic runs** per page where the scan's OCR gives them (rough;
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
   **Ruled at the first-chunk review (2026-11-24):** *iusticia / iniusticia* **justice / injustice** (⛔ never
   "righteousness": the virtue, the state of grace and the title are one thing in this book) · *iustus /
   iniustus* just / unjust, the just man / the unjust man (⛔ not "righteous"; Poole's "unrighteous" is named once,
   in the G note at 3.28) · *iuste / iniuste* justly / unjustly (not "rightly") · *occupare / occupacio* occupy /
   occupation (neutral: the adverb says whether justly) · *quoad* with respect to · *ut sic* as such · *ius ad rem
   / in re* right to / in a thing · *ratificacio* ratification (not *confirmacio*) · *bona fortune / nature /
   gracie* goods of fortune / of nature / of grace · *opus extrinsecum* outward work · *intelligere per* mean by ·
   *movere* (an argument) urge, raise · *bonum de genere* good in its kind (*bona de genere* merged into it).
   Wave 1 (2026-11-24): *dare / dacio* give / giving · *donare / donacio* bestow / bestowal (*gratuita dacio*;
   the pair is kept apart: *mundo dat, ecclesie donat*) · *prestare / prestarius* lend / borrower (in the
   giving argument; of an abstract object, grant / provide by sense) · *gratus* pleasing (to God), the pair of
   *ingratus* · *tyrannisare* tyrannize · *dotarius* the endowed holder · *pollitici* politic men.
   Wave 2: *traditor* traitor (not *proditor*) · *iuste moraliter / naturaliter* justly, morally / naturally
   (never merged) · *possidere / possessio* possess / possession · *pena dampni / sensus* the penalty of loss / of
   sense · *mundani* worldly men · *pedum posicio* the placing of feet (seisin).
   Wave 3: *acomodare* loan, lend for use (not *prestare*) · *tyrannus* tyrant · *donatorius* donee ·
   *simulacrum* idol · *prescius* foreknowing (not *prescitus*) · *vendicacio* claim · *conquestus* conquest.
   Wave 4: *fama* reputation (*infamis* disreputable, *famatus* reputed) · *diffamare* defame / spread
   abroad, by sense · *condonacio* joint bestowal (not pardon, here) · *esse existere* existing-being ·
   *terminative* terminatively · *burdacio* jesting · *ususfructus* usufruct · *scandalizari* be scandalized.
   Wave 5: *liberi tenentes* free tenants · *donarium* gift (as *donum*) · *rebellio penalis* penal rebellion.
   Wave 6: *servus* servant (not *servitus* / *servicium*) · *minister / ministrare / ministerium* minister /
   minister (to) / ministry · *ballivus* bailiff · *regimentum / regimen* governance / rule · *regulus* kinglet ·
   *virga / baculus* rod / staff · *dives in Deum / in mundum* rich toward God / toward the world.
   Wave 7 (the community of goods, chs. 13 ff.): *communicacio / communicare* sharing / share (not
   "communicate") · *proprietas* ownership · *communia* common [things] · *procuracio* stewardship · *amicicia*
   friendship · *benivolencia* benevolence · *usibile* usable thing · *rapina / furtum / latrocinium* robbery /
   theft / brigandage · *servitor / ministrator* server / one who ministers · full list in GLOSSARY.
   Wave 8: *vindicare / vindicta* avenge / vengeance (not *vendicacio*) · *iniuria / iniuriari* wrong / to wrong
   (not injury) · *condicio (caritatis)* condition · *caritas obiectiva / subiectiva* · *sompnus / sompnium* sleep /
   dream · *accidia* sloth · *intelleccio* understanding (not *intellectus*) · full list in GLOSSARY.
   Wave 9: *particula* clause · *abdicare / alienare* abdicate / alienate · *ex equo* on equal terms ·
   *communicans / incommunicans* sharing / not sharing · *proprietarius* (noun) proprietor · *civiliter / ewangelice*
   civilly / evangelically · *lex caritatis* the law of charity · *ius divinum / canonicum / civile / humanum* ·
   *appreciari* value (not appreciate) · full list in GLOSSARY.
   Wave 10: *villicus* steward (Luke 16) · *custos* custodian / keeper · *vinculum* bond · *interesse* (noun) interest, a stake · *appellacio* appeal · *rectificacio* rectification · 1 Tim 6:17 *prestat* "lends" (not Douay "giveth": Wyclif's *prestarius* argument; G note) · full list in GLOSSARY.
   Wave 11: *politici* = *pollitici* (politic men; both spellings) · Douay wording kept inside scripture even against a ruled term (Num 23:21 *simulacrum* image god; G note) · *civilitas* civil standing (the civil order itself where so; C note) · full list in GLOSSARY.
   Wave 12: *vita activa / contemplativa* active / contemplative life · *vita neutra / media* · *speculativi* speculative men (not *contemplativi*) · *bigamia* bigamy (here also two wives at once, Lamech; C note) · full list in GLOSSARY.
   Wave 13: *radius (textoris)* shuttle · *licium* thread · *iusticia regitiva / punitiva* ruling / punitive justice · *iustificare* (subjects) bring to justice, not justify · *plebs / populus* the commons / the people · *legifer* lawgiver · full list in GLOSSARY.
   Wave 14: *regalia* (here) kingship as a polity · *munus* gift ("bribe" only where the sense is corrupt giving; Douay inside scripture) · full list in GLOSSARY.
   Wave 15: *expectancia* expectancy · *suecio* habituation · *secundogenitus / postgenitus* second-born / later-born · *proprietas* (of a divine person) property, kept apart from ownership · Poole's English side-notes may be cited as his construal ("Poole's margin") · full list in GLOSSARY.
   Wave 16: *mancipium / mancipare* chattel-slave / enslave · *addicio (addictio)* consignment to servitude (not addition) · *manumittere* manumit · *conservi* fellow servants · *civiliste* civilians (civil lawyers) · full list in GLOSSARY.
   Wave 17: *generositas* high birth · *ingenuitas* freeborn dignity · *nativus* born bondman · *ancilla* maidservant · (1 Cor 7:21 Douay "bondman" for *servus*, G note) · full list in GLOSSARY.
   Wave 18: *datarius* CONTEXTUAL giver / the one given to (251.6, 253.21) · *elemosinarius* CONTEXTUAL almsman / almoner (God's almoner, 259.15) · *ministratorie* ministerially (condemned art. 5); *administratorie* administratively · full list in GLOSSARY.
   Wave 19: *excommunicacio / malediccio / interdictum* excommunication / cursing / interdict · *penalis* CONTEXTUAL penal / hard · *peyoracio / deterioracio* kept apart · *exaccio* exaction · *collecta* levy · *clavis consciencie* key of conscience · *potestas instrumentalis* instrumental power · full list in GLOSSARY.
   Wave 20: *martirium* martyrdom · *persecucio* persecution · *edificacio* edification · *reservacio* reservation · *utrobique* CONTEXTUAL on both sides / in both cases / in every case (by the range) · full list in GLOSSARY.
   Wave 21: *contumacia* contumacy · *invidia* ill-will · *excommunicacio maior / minor* · *absolucio iuridica / sacramentalis* · *monicio* admonition · *mors civilis / politica / ecclesiastica / spiritualis* · *probatur / confirmatur* it is proved / it is confirmed · full list in GLOSSARY.
   Wave 22: *procuracio* (the archdeacon's visitation charge) procuration, not stewardship · *decime prediales / personales* praedial / personal tithes · *simpliciter viventes* those living plainly · *naulum* fare · *forum contenciosum* the contentious court · *oblacio* offering · full list in GLOSSARY.
   Wave 23: *yconomus* household manager · *correptor* reprover · *anathema* anathema · *communicaciones* (sacramental) communions · *fucus* disguise · *repetere* reclaim · full list in GLOSSARY.
   Wave 24: *deobligare* release from obligation · *attricio* attrition · *inficiari* deny · *ydolatra* idolater · *correlarium* corollary · *descriptive* by description · *licium* CONTEXTUAL thread (loom) / *lis* lawsuits — keep the keys apart · full list in GLOSSARY.
   Wave 25: *aggregatum* aggregate (also the aggregate person) · *ecclesiastici* (plural) under the *ecclesiasticus* key, C note only where the sense is 'anyone of the church' · 364.15 *nullum* translated as printed; *nomen* stays our conjecture in the note · full list in GLOSSARY.
   Wave 26: *speculum* mirror (Douay 'glass' kept inside 1 Cor 13:12, G note) · *narrare / narracio* relate / relation · *eutrapelia* · full list in GLOSSARY.
   Wave 27: *redarguere* CONTEXTUAL refute (arguments) / rebuke (persons) · *legista* legist · *demultare* mulct · *iniquus* wicked (kept even where Douay shifts it) · *condere leges* make laws · *frater* (44-b) brother, any Christian (friar in the note) · full list in GLOSSARY.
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
are Wyclif's, the verse numbers Poole's (he converted every scripture reference to chapter + verse) (the headnote says so once).

## Notes

- `[^n]` from 1, the marker placed in the same edit as its note, each opening with a type letter **with a
  full stop** (`**C.**`; the site strips only that form): **T** text · **C** construal · **G** glossary
  (passage-specific only; otherwise a tag) · **S** source · **R** reception/context (a reader's marginal note where Poole records it, never a corrector's reading, which is **T**; Hus's or the Hussites' reuse where Poole notes it). A note that does two
  jobs takes the combined code (`**S/T.**`, `**C/S.**`; lint accepts it). The first occurrence of a CONTEXTUAL
  row in each chunk (*sentencia*, *inconveniens*) always gets its **C** note.
- **Density: about one note per 70–100 Latin words**, fewer where the text is plain. Short, factual,
  says what the Latin does and stops. No modern theology, no evaluation, ⛔ no judgement on whether
  Wyclif's doctrine of lordship is right.
- **Every identification** other than scripture checked with bible.py gets a ledger row in your report
  with a status: `editor` (Poole's source reference at the page foot), `to-verify` (from memory: every
  patristic, scholastic or canon-law identification you did not read in this session), `verified` (you
  read the source text this session: say where; local PL at `~/patrologia/sources/pl/tei/`). ⛔ Never
  pass memory off as verified. Id `L<chunk>-<n>` (`L01a-1`; ⚠ `L`, since `D` is the *Dialogus*, `E` *De
  ecclesia*, `P` *De potestate pape*, `I` *De incarnacione*, `K` *De eucharistia*), cited in the note:
  "(LEDGER L01a-1)". Poole's references (page foot) are `editor`; give canon law in modern form (C. 23 q. 7
  c. 1) and say the form is ours. Expect above all: Augustine (*De civ. Dei*, *In Ioh.* tr. 6 on *ius poli /
  ius fori*, letters), **Grosseteste** (*Dicta*, sermons, letters: "Lincolniensis", often quoted at length;
  Poole prints passages at the foot), **FitzRalph, *De pauperie Salvatoris*** (the source for lordship
  founded in grace; printed in the Society's *De dominio divino* volume, catalog slug `dominio-divino`),
  Gratian (C. 11 q. 3 on excommunication, C. 12 and C. 16 on church goods, C. 23), Bernard *De
  consideratione*, Aristotle (*Ethics*, *Politics*; ⚠ Poole cites the *Ethics* by an older chapter division, *Eth. Nic.* v. 3 for Bekker's V.1: give the Bekker form, say it is ours, keep Poole's in the note), Gregory *Moralia*, Chrysostom, and Wyclif's own *De
  dominio divino* ("tractatu tercio de Dominio divino"). Each of these is `to-verify` until read.

## Model of register

`pilots/wyc-ecclesia-01a.md` (De ecclesia pp. 1–5) is a reviewed model of register and note style: read
it for that only (it predates some GLOSSARY rulings; **GLOSSARY governs**). **The first chunk, `prol`** (the
incipit and the two principles), carries the `## Headnote` for the whole volume; `reg-a` carries a short
headnote for the registrum. The headnote (CONVENTIONS §12 order: occasion, text, the work's move, where it is
answered; date, editor, the single manuscript, Poole's conjectures and obelus, the registrum, the side-notes
not reproduced), each unverified claim marked `[verify]`; ~300 words at most. Poole's Preface reads the first division as a commentary on Augustine's *Fidelis hominis totus mundus divitiarum est* (quoted at 5.22). ⛔ Not the card's summary: "the move" is how Book I
*builds* its case, and the date is the modern dating (Poole defers the question to his second volume), `[verify]`.

## Transcription notes

The variant list is either complete against the page-foot apparatus or headed "selected"; none that affects the
English may be left out. A run the front matter says "stood by rule" is identified here (page.line and the printed words), never "not identified": the coordinator lists them in your brief's header or you find it by the Latin. Plate readings and fixes to the Latin (stray stops that were ink flecks) are recorded
there.

## Side-notes

None: Poole's English margin is not reproduced (see The volume).

## Finish

1. `status: translated` in the front matter (nothing else changes there).
2. `.venv/bin/python scripts/w3/lint.py chunks/civ-dom-1/<your chunk>.md` until clean.
3. The four-class check above, sentence by sentence.
4. ⛔ Edit **only your chunk(s)**. No git, no other files. Everything shared goes in your report.

## Report (≤ 200 words per chunk, exactly these heads)

- **Chunk:** id, Latin words, notes.
- **Ledger rows:** in LEDGER.md's table format `| id | chunk / note | claim | status | how / next step |`.
- **Glossary proposals:** Latin · proposed English · where · why.
- **Latin doubts:** page.line · printed · suspicion · settled on the plate?

## Glossary (the 775 rows these chunks use; the full file is GLOSSARY.md)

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
| sponsa / sponsus | bride / bridegroom | |
| corpus Christi misticum | the mystical body of Christ | |
| fides formata / informis | formed faith / unformed faith | Faith formed by charity. Pilot. |
| fides explicita / implicita | explicit faith / implicit faith | The scholastic pair (*Dial.* 28.16–17). Ruled 2026-09-28. |
| articulus fidei | article of faith | Ruled 2026-09-28 (4 sites). |
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. Ruled 2026-09-28 (10 sites). |
| sacerdotes vulgares | common priests | The adjective; kept apart from *vulgares*, "the common people". Ruled 2026-09-28 (2 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). Ruled 2026-10-02 (*Eccl.* 55.16). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. Ruled 2026-10-02 (89.27, 90.7). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| vicarius Christi | vicar of Christ | The card's ruling, now a row. Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.3, 3.30). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 14.29, 15.17). |
| fractio; fractura (of the host) | breaking | *Lauda Sion* *signi tantum fit fractura*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13; 21.31). |
| species (of bread and wine) | species | The sacramental species; kept as the term, not "appearance". Distinct from the logical *species*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 13.15; 23.8). |
| sacer; sacrare | sacred; hallow | Kept apart from *sanctus / sanctificare* "holy / sanctify" and from *consecrare*; *consecrare* is "to hallow together" in the grammarians' etymology. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 27–28). |
| sacramentum tantum | a sacrament only | The *sacramentum tantum* of the Lombard's three (IV d. 8 c. 4). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 29.23). |
| peregrinacio | pilgrimage | The church's way to the *patria*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 36.9). |
| canoniste | canonists | Beside *decretiste* "decretists". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 41.3). |
| conversio (eucharistic) | conversion | Of bread into the body; kept apart from *conversio* of a proposition. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.15). |
| decretalis | decretal | Kept apart from *decretum* "decree". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 71.31). |
| principaliter; principalitas (of the body's presence) | principally; principality | Of the body of Christ alone being in the sacrament as its principal; not the compendium's *principaliter* "as a main head". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 75.5–26). |
| transaccidentacio | transaccidentation | Wyclif's coinage beside *transsubstanciacio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.27). |
| transinferioracio; transsubieccio | transinferioration; transsubjection | Coinages in the same series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 82.3). |
| concomitanter | concomitantly | Of the body present with the blood by concomitance; cf. *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 81.23–25). |
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.1). |
| concomitancia | concomitance | With *concomitanter*, *gracia concomitancie*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.27). |
| pseudofrater; pseudofratres | false friar; false friars | Kept apart from *pseudomonachus* "false monk". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 139.13). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| pena talionis | penalty of retaliation | The accuser's penalty in canon law. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 156.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
| cultor; cultus (sacramenti) | worshipper; worship (of the sacrament) | Beside *cultus Dei* "worship of God" and *cultores accidencium*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 177.3–9). |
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
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| servicium | service | Pair with *dominium* (T. p. 363 n. 19 on the definitions). Liturgical *servicia ecclesie*, "services of the church", is untagged. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| vicarius deitatis / vicarius humanitatis Christi | vicar of the Godhead / vicar of Christ's humanity | King and priest respectively (*Dial.* 2.14–16; *Off. reg.* 13, 137). Pilot. |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| ditare | to enrich | Kept apart from *dotare*, endow. Ruled 2026-09-28 (coordinator, delegated) (21 sites). |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| tercia pars ecclesie | the third part of the church | The commons (*Dial.* 85.15, 85.22). Ruled 2026-09-28 (coordinator, delegated). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| sacramentalia | sacramentals | Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| beneficium ecclesiasticum | ecclesiastical benefice | Ruled 2026-09-28 (coordinator, delegated). |
| procurator; procuratrix | proctor | Pollard's word. Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). Ruled 2026-09-28 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| conducentes | those who hire them | Ruled 2026-09-28. |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| thema | theme | The scripture text of a sermon. Ruled 2026-09-28 (2 sites). |
| possessionati | the possessioners | Endowed religious. |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. Ruled 2026-09-28 (*Dial.* 7.5, 7.8). |
| plenitudo potestatis | plenitude of power | The canonists' term for papal power. Ruled 2026-10-01 (6 sites in *De ecclesia*; first 13.6). |
| bigamia | bigamy | Canon-law sense: a second marriage (successive, or to a widow), a bar to orders; a **C** note at the first occurrence in each chunk says so. Ruled 2026-10-01 (3 sites; first *Eccl.* 11.6). *Civ. dom.* I 168.22 (Lamech): two wives at once; same word, C note (2026-11-24, wave 12). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| humidum radicale / fluens | radical / flowing moisture | The physicians' terms. Ruled 2026-10-02 (75.19). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| ficticia | fiction | A feigned ground in an objection (*Nec valet ficticia*). Ruled 2026-10-02 (145.19). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| allegare / allegacio | allege / allegation | To cite as an authority; implies nothing about truth (the period sense). Ruled 2026-10-02 (*Eccl.* 162–165; as earlier chunks). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| privilegiandus | the one to be privileged | Ruled 2026-10-02 (*Eccl.* 12). |
| autenticus / autenticacio | authentic / authentication | The key term of *Eccl.* 13. Ruled 2026-10-02. |
| leges ecclesie | the laws of the church | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.20, 1.23). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| donare / donacio | bestow / bestowal | Wyclif defines *donacio* as *gratuita dacio*: the free gift to the friend. Kept apart from *dare* (give) because his answer turns on the pair: God *mundo dat, ecclesie donat* (gives to the world, bestows on the church, p. 12). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| dare / dacio | give / giving | The plain verb, the other half of the *dare / donare* pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (the betrayer, Judas). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| pena dampni / pena sensus | the penalty of loss / the penalty of sense | The schoolmen's pair (loss of the vision of God / pain felt). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| terminative | terminatively | Paired with *reputative / subiective*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| donarium | gift | As *donum*; no separate word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| bonum inconmutabile / conmutabile | the unchangeable / changeable good | Augustine's pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| nomina transcendencia | transcendent names | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| condicio (caritatis) | condition | The clauses of 1 Cor 13 as Wyclif counts them; not "property" (kept for *proprietas*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| caritas obiectiva / subiectiva | objective / subjective charity | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| esse essenciale | essential being | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| superinduicio / superindui | over-garment / put on over | 2 Cor 5:4. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| accidia | sloth | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| ewangelici methaphysici | the gospel metaphysicians | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| intelleccio (Dei) | understanding | Kept apart from *intellectus* (intellect). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| particula (of a descripcio) | clause | the parts of a definition examined one by one; "particle" misleads. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| dominativus (as noun) | the one holding lordship | as in earlier chunks (virtus dominativi); the pair of dominabile. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ex equo | on equal terms | Wyclif defines the qualifier at 127.31 ff.; one rendering needed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| incommunicabilis / incommunicabiliter / communicabilitas / incommunicabilitas | unshareable / unshareably / shareability / unshareability | the wave-7 share family (communicare share). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| communicans / incommunicans (iuri ewangelico) | sharing / not sharing with | the Incarn. row gives incommunicans "that do not communicate"; this volume needs the share sense ruled. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| proprietarie | proprietarily, as proprietor | adverb of the proprietarius row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| collegialiter | collegially | the community-as-owner of a college. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum creatum | created divine law | against the law eternal in God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| lex caritatis | the law of charity | recurring; no row yet. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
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
| opinio | opinion | Opposed to *fides* throughout (*Dial.* 20.24–31). Ruled 2026-09-28 (11 sites). |
| credulitas | credence | With *credere*, believe (*Dial.* 23.17–24.4). Ruled 2026-09-28. |
| argumentum topicum | topical argument | Merely probable, not demonstrative. Ruled 2026-09-28 (4 sites). |
| medium inductivum | a middle term that leads on | Ruled 2026-09-28 (*Dial.* 25.5). |
| ars obligacionis | the art of obligation | The disputation genre *de obligationibus*. Ruled 2026-09-28 (2 sites). |
| sentenciare | to pronounce | The verb of *sentencia*. Ruled 2026-09-28 (2 sites). |
| sequela | CONTEXTUAL: what follows / following | The logical consequence "what follows"; of following Christ (*sequela Christi*) "following" (*Pot. pape* 63.13). Ruled 2026-09-28; second sense 2026-10-07. |
| practizare | to put into practice | Ruled 2026-09-28 (coordinator, delegated) (4 sites). With *contra* + person, "practise against" (plot), *Dial.* ch. 17. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| sophisticare (transitive) | to counterfeit | Kept apart from *sophisticari*, to play the sophist. Ruled 2026-09-28 (coordinator, delegated). |
| racio (against *substancia*) | aspect | This technical sense only; *racio* elsewhere by context. Ruled 2026-09-28 (coordinator, delegated). |
| fallacia | fallacy | Ruled 2026-09-28. |
| sophisticari | to play the sophist | Ruled 2026-09-28 (6 sites). |
| occasionaliter | by occasion | Occasion, not cause. Ruled 2026-09-28. |
| quid nominis | what the name means | Not "the name" (T. p. 365). Pilot (*Eccl.* 5.11). |
| differencia | difference (logical *differentia*) | Pilot (*Eccl.* 1.10). |
| subiectum / passio | subject / attribute | *Passio* in the *Posterior Analytics* sense (a proper attribute), never "passion". Pilot. |
| dicitur multipliciter | is said in many ways | Aristotle's *pollachōs legetai*. Pilot. |
| sumitur pro | is taken for | Supposition language. Pilot. |
| famosior | best-known [sense] | Pilot. |
| simpliciter / secundum quid | **without qualification / in a certain respect** | ⛔ Always opposable. Never "simply", "wholly", "directly", "naturally" etc. (T. p. 364). |
| necessitas supposicionis / ex supposicione | necessity of supposition / necessity on supposition | Conditional necessity. Pilot (*Eccl.* 3.21); *ex supposicione* ruled 2026-10-02 (34.12, 38.22). |
| de congruo / de condigno | by congruity / by condignity | Pilot. |
| contingens ad utrumlibet | contingent either way | T. p. 364. |
| consequencia | inference | ⛔ Not "consequence" (T. p. 361 n. 13). |
| consequens / antecedens | consequent / antecedent | |
| sequitur | it follows | Introduces a stated inference, often quoted in the next words. Pilot (*Eccl.* 2.21). Not tagged where it is not an inference ("the third law follows", *Dial.* ch. 5). Ruled 2026-09-29 (coordinator, delegated, close-out). |
| claudit contradictionem / contradictorium | it implies a contradiction | Stronger than "is against reason". Keep the escalation visible. Pilot (*Eccl.* 5.4). |
| concludere | to infer | "Conclude" only when a conclusion is literally drawn (T. p. 365). |
| instatur; obicitur | it is objected | The disputation's objection formulae (*Eccl.*). Ruled 2026-10-01 (Wilson, with the *De ecclesia* card). |
| dicitur (opening an answer) | the answer is | Elsewhere "it is said" (*Hic dicitur quod …*, *Eccl.* 26.8: "To this the answer is that …"). Ruled 2026-10-01 (Wilson). |
| descripcio | definition | Not "description" (T. p. 363). |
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
| reditus | revenue(s) | Ruled 2026-09-28 (23 sites). Exception: *Dial.* 18 (ch. 9 n5), *reditus* = the clergy's "return" (to wealth), on *revertatur* 15.9 / *redire* 15.21; the note gives "revenue" as the alternative. Ruled 2026-09-29 (coordinator, delegated, close-out). |
| formido (*sine / cum formidine*) | misgiving | The scholastic "fear of the opposite" that qualifies assent; "fear" only where it is plainly the emotion. Ruled 2026-10-01 (19 sites in *De ecclesia*; first 5.24). |
| capitas | headship | Non-classical abstract of *caput* (*officium capitatis*). Ruled 2026-10-01 (*Eccl.* 18.19; B *capitis*). |
| obicitur per | it is objected, by appeal to | Parallel to *arguitur per*. Ruled 2026-10-01 (*Eccl.* 21.27). |
| aggregative | aggregatively | The church taken as an aggregate of its members. Ruled 2026-10-02 (26.21). |
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| influxus / influere | inflow / flow in | The head's inflow of grace into the members; not "influence" (which renders *influencia*). Ruled 2026-10-02 (33–34). |
| confuse / confusus (*fides, noticia*) | indistinct(ly) | The scholastic *cognitio confusa*: known in the whole, not in its parts; never "confused". Ruled 2026-10-02 (42.19, 46.2, 46.6). |
| citra Christum | short of Christ | As *citra fidem*. Ruled 2026-10-02 (45.8). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. Ruled 2026-10-02 (60.18). |
| concorporacio | concorporation | Incorporation into one body (Loserth's own English). Ruled 2026-10-02 (73.11). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| terminus communis | common term | Aristotle's common boundary of a continuum (*Cat.* 6). Ruled 2026-10-02 (*Eccl.* 104.23 ff., 107.23). |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| falsigraphus | false writer | The one who sets out false figures or texts. Ruled 2026-10-02 (*Eccl.* 9). |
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
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). Ruled 2026-10-22 (Wilson; *Incarn.* 7.1) as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| determinacio | determination | A qualifying addition to a predicate (*cum determinacione*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 14.11). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| determinaciones ecclesie | the church's determinations | Rulings of the church, not the logician's *determinacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 24). |
| nedum | not only | "Let alone" where the sense is a fortiori. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21, 24). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| individuum | individual | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 35.7). |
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
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| peiorare / peioracio | make worse / worsening | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65–68). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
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
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| mobile (noun) / primum mobile | a movable / the first movable | Against the adjective *mobilis*; ch. 7 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 107, 116). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| deduccio | deduction | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.21). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| complexio | complexion | The mixture of qualities. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137–138). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| distinccio racionis | distinction of reason | Beside *differencia formalis*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 145.23). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| nativitas | nativity | Christ's twofold birth. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| substancia prima / substancia secunda | first substance / second substance | Aristotle, *Cat.* 5. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.25). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| doctores signorum | the doctors of signs | The logicians who reason from terms, not things. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.26). |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| accidens absolutum | absolute accident | Quantity and quality, against relative accidents. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| posicio anime | the laying-down of the soul | John 10:17–18; not the logical *posicio* "position", C note. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 183.3). |
| causancia / causacio | causing / causation | Kept apart (both at 187.30–34). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 185.16). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| peticio (principii) / petitur | begging [of the question] / is begged | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.23). |
| vicem supplere / vicis supplecio | supply the place / the supplying of a place | God supplying the place of a second cause. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 187.26). |
| transsubstanciacio | transubstantiation | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.10). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| habitudo relativa | relative respect | The "respect" sense of the CONTEXTUAL *habitudo* row. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.19). |
| remitti / intendi (of a quality, merit) | be remitted / be intensified | The intension and remission of forms; not *remissio* of sin. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 197.1–7). |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 196.18). |
| partes proporcionales | proportional parts | The halving division of a continuum. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 194.24). |
| universitas creabilis | the creatable totality | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 199.5). |
| multiplicacio dimensionalis | dimensional multiplication | One body in several places by its dimensions. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.6). |
| habitus (= possession, *habere*) | the having | The category of having, C note; kept apart from *habitus* "habit". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.14). |
| a maiori vel pari | from the greater or from the equal | Arguments *a maiori*; cf. *locus a maiori*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.5). |
| sensibile commune | common sensible | Aristotle's common sensibles (number, motion, figure); the term of art, against the §D row "perceptible". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 209.23). |
| communioritas | greater commonness | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 210.15). |
| multiplicacio concomitancie | multiplication of concomitance | Cf. *gracia concomitancie*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 213.21). |
| assertibile | assertible | The thing a proposition asserts. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| superioritas / inferioritas terminorum | superiority / inferiority of terms | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 215). |
| exponentes | the exponents | The propositions into which a proposition is resolved (expounded). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 216.14). |
| homo communis | the common man | The universal man, with *res communis*; not "the ordinary man". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 218.3). |
| temperancia (of a complexion) | temperance | The medical balance of qualities; with *complexio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 226.16). |
| bonum de genere | good in its kind | Moral goodness by the kind of act. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 228.16). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| substancialiter | substantially | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| solvere / dissolvere (an argument, an objection); solucio | resolve; resolution | Synonyms in Wyclif, not an opposable pair (both in one sentence for one act, 2.1–5); "answer" is left to *respondetur / dicitur*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 1.4–2.5, review b1). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| accidens sine subiecto | accident without a subject | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.19). |
| substancia | substance | Beside *substancia prima / secunda*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.14). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.16). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| sentire (an opinion: sensit quod) | hold | Of a doctor's or church's opinion; the "perceive" row is the sacrament sensed. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 30.30, 31.18). |
| describere | define | The verb of *descripcio* "definition". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 48.9). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| elicere | elicit | Of an act of will or judgement. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 44.5). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| cedere (in) | give way (into) | Of the bread passing into the body. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 58.3, 60.9). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.1). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| famosius | as best known | The adverb of *famosior*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 90.15). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| organisare | form (sounds) with the organs | Of speech. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.9). |
| pertinenter | fittingly | Kept apart from *convenienter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e, 04-f). |
| essencialiter | essentially | A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| opinative | as an opinion | Kept apart from *opinio* "opinion" (noun). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 128.24). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| actuacio | actuation | Of a form actuating matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.25). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 149.13). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| pertinencior | more fitting | The comparative of *pertinens*; cf. *pertinenter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.8). |
| ponderacio | weighing | Beside *ponderositas* "heaviness". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 183.17). |
| universitas (bare: tota universitas) | the whole universe | Beside *universitas sua* "his universe". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 192.14). |
| qualitas prima | first quality | Hot, cold, wet, dry. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 197.24). |
| subiectare | be the subject of | Of a substance underlying accidents. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 199.10). |
| visio corporalis / ymaginaria / intellectualis | bodily / imaginary / intellectual vision | Augustine's three kinds (*De Gen. ad litt.* XII). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| visio intuitiva / abstractiva / enigmatica | intuitive / abstractive / enigmatic vision | The schools' kinds of cognition; *enigmatica* after 1 Cor 13:12. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 206–211). |
| diffinitive (of presence) | definitively | Of being in a place definitively, not circumscriptively. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.4). |
| sensus tropicus | tropical meaning | As *sensus* (of words) "meaning". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 217.22). |
| contentive / causaliter / subiective / obiective | by way of containing / causally / subjectively / objectively | The modes of being in the sacrament. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 219.17–22). |
| verba adiectiva | adjectival verbs | Grammar: set against the substantive verb *est*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 230.22). |
| multiplicacio corporis | multiplication of a body | The subject of ch. 8. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 232.5). |
| qualitas secunda | second quality | Beside *qualitas prima*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 236.11). |
| dos subtilitatis | dower of subtlety | Beside *dos immortalitatis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 243.28). |
| non communicans (of times) | not communicating | Of times with no common part. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 241.25). |
| simultas adequacionis / inmediacionis | simultaneity of adequacy / of immediacy | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.9–10). |
| principative | principatively | Beside *principaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 247.21). |
| argumentum temptativum | tentative argument | Aristotle's *peirastic* argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 256.4). |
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
| affectare | to desire | Kept apart from *affeccio*, affection. Ruled 2026-09-28 (3 sites). |
| conducere / conductus | hire / one hired | the hired keeper against the civil lord deputed by God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| racio vitalis / raciones vitales | living reason / living reasons | God's eternal reasons as living, against dead money; kept apart from raciones exemplares / seminales. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| aggregatum (ex activa et contemplativa) | aggregate | the mixed life; recurring technical noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| practica / praxis | practice | against contemplacio / speculacio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| licium | thread | the weaver's thread of the loom figure; kept apart from filum (thread, 182.10) only by context. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| legifer | lawgiver | Christ as lawgiver; recurs in the law-of-Christ argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| monarchia / monarchicus; aristocraticus | monarchy / monarchic; aristocratic | the two polities, natural (by judges) and royal. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| adinvencio Quirina | the Quirine contrivance | Roman (Quirinus) or Cyrinus of Luke 2:2; C note, ledger L27a-6. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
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
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filii imitatorii | imitating sons | the adjective beside the ruled filii imitacionis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| ex traduce | by descent | transmission from parent to child. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| manumittere | manumit | the release of a servant; legal term kept. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| accidens respectivum | relative accident | right, merit, sin as relative accidents identical in number by time, matter, or both; beside the ruled accidens absolutum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| nobilitas / ignobilitas / nobilis / ignobilis | nobility / ignobility / noble / ignoble | the chapter's key pair; ignobility kept as a noun for the argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| nativus | born bondman | the villein by birth (neif) of English law, turned by Wyclif to the bondage of sin. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| filii populi | sons of the people | children born out of wedlock in English law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| vendicio (venditio) | sale, selling | not vendicacio (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| carta | charter | the instrument of grant, beside elemosina cartalis (charter alms). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| peyorari / peyoracio; deterioracio | be made worse / making-worse; worsening | Chrysostom's nemo leditur; the two nouns kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| collecta / colleccio | collection | 1 Cor. 16:1 Douay collections; Rom. 15:26 colleccionem in Douay is contribution (kept inside the verse). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| temperamentum | temper | the physicians' pair with discrasia (distemper). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| martirium / martir / martirisare | martyrdom / martyr / martyr (verb) | the chapter's subject; no row yet, plain sense. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| reservacio (papal) | reservation | beside provisio; papal reservation of appointments. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| causa martirii | cause of martyrdom | Augustine's causa, not pena, makes the martyr. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| mors civilis / politica / ecclesiastica / spiritualis | civil / political / ecclesiastical / spiritual death | the graded deaths of the penalty argument, kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| excommunicacio maior / minor | the major / the minor excommunication | the canonists' pair. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| absolucio iuridica / sacramentalis | juridical / sacramental absolution | the two absolutions kept apart beside the ruled absolucio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| prepositus (parish) | superior | the cleric over a parish under the prepositi row; G note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| probatur / confirmatur | Proof / this is confirmed | card formulae without GLOSSARY rows; lint rejects the tags. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 21, proposed by the translator). |
| procuracio (archidiaconi) | procuration | the visitation charge a church pays the archdeacon; the ruled stewardship does not fit (G note 40-d n. 9); untagged. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| decime prediales / personales | praedial / personal tithes | the canonists' pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| simpliciter (viventes) | plainly | not the logical simpliciter; a G note; the ruled without qualification would be nonsense here. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| numerus digitus / articulus / compositus | digit number / article number / composite number | arithmetic terms (De off. past. i. 14); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| media allectiva / exactiva | alluring / exacting means | exactiva tied to the exaccio row (exacting). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| correptor | reprover | agent noun of corripere (reprove); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| anathema / anathematisari | anathema / be anathematized | the exclusion from the mystical body, set against excommunicacio (exclusion from the sacraments); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| excussio (pulveris) | shaking-off | the gesture of Matt 10:14 expounded three ways; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| tentivus (servicium tentivum) | service of tenure | the service by which a tenant holds of his chief lord (tenere de ... ut capitali domino); a hapax here, C note 42-d n. 14; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| descriptive | by definition | adverb of descripcio (row: definition); tagged with descripcio. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| adinvenciones hominum | the contrivances of men | human additions profiting per accidens; beside the ruled adinvencio Quirina. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| egere (for egerere) | to void | the laxative image; C note 42-e n. 6; Latin doubt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| collectim / collective | collectively | one rendering for both, against divisim (dividedly); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| aggregare / aggregatus (persona aggregata) | aggregate (the aggregate person) | the aggregatum row is ruled only for the mixed life; extend it to the aggregate person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| experimentatores | those who have tried it by experience | the observers of the double-bodied monster; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| nobilis / marca (coins) | noble / mark | a mark is two nobles; C note 43-c n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| sub racione qua (papa) | under the aspect in which (he is pope) | reduplicative formula; racio (against substancia) is aspect already. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| excommunicancia | excommunicating | the act, beside excommunicacio; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| noticia specularis / speculum | mirror-knowledge / mirror | the mirror's (speculum), kept apart from specularis prudencia (the watchman's); Douay glass kept inside 1 Cor. 13:12 (G note). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| noticia quia / noticia propter quid | the knowledge that it is / the knowledge why it is | Aristotle's pair; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| obtemperare | comply with | kept apart from obedire (obey). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| mediamen | means | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| ex certa sciencia | of certain knowledge | papal formula; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| canonicatus / prebenda / prebendarius | canonry / prebend / prebendary | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| superaccumulare (Non obstante) | heap up | Grosseteste's word for the piling of non obstante clauses. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| prestare (iuramentum) | swear (an oath) | the prestare row allows grant / provide by sense; an oath is sworn. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 26, proposed by the translator). |
| limitare (cuiquam officium) | assign | verb of the ruled limitacio (ad officium) assignment. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| legista | legist | the professor of (civil) law set against theologus; Wyclif's every man a theologian and legist. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| theologus | theologian | recurs as the denominated title; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| iniquus / inique | wicked | carries Isa. 10:1 leges iniquas and Ps. 118:85 through the argument; kept apart from iniustus unjust. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| condere (leges) | make (laws) | Douay's make in Isa. 10:1; kept for every condere leges. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| interemptor / interempcio | slayer / slaying | Grosseteste's word for those who destroy souls; kept as one family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| doctrinales sciencie | the doctrinal sciences | the mathematical disciplines; C note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| ficticie | by a fiction | second-hand marginal adverb, sense uncertain. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 27, proposed by the translator). |
| solvere (oaths, charters) | to dissolve | Not "pay" in this use. Ruled 2026-09-28 (coordinator, delegated). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| laude digni | worthy of praise | (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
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
| ditarius | almsman | The one enriched by the alms (cf. *ditare*, §B). Ruled 2026-10-02 (*Eccl.* 13). |
| pseudomonachus | false monk | Kept apart from *pseudofrater* if it appears. Ruled 2026-10-02 (*Eccl.* 13). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. Ruled 2026-10-02 (*Eccl.* 14). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| ritus | rite | Any usage or observance, not only liturgical. Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| signa (of an argument) | stages | Ruled 2026-10-02 (*Eccl.* 15, 351.19). |
| pseudoprepositi | false superiors | Ruled 2026-10-02 (*Eccl.* 15, 358.24). |
| dii subterranei | gods beneath the earth | Ruled 2026-10-02 (*Eccl.* 15, 357.30). |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". Ruled 2026-10-02 (*Eccl.* 16, 366.29). |
| collegiatus | collegiate | Ruled 2026-10-02 (*Eccl.* 16, 16-d/16-e). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| milicia / milites (the clergy as paid spiritual army) | soldiery / soldiers | Under the Pauline-figure clause of the 09-28 *milicia; milites* row, which governs; G note at use. The captive knight (381.1–2) stays "knight". Ruled 2026-10-02 (*Eccl.* 16, 384–385). |
| amerciare; multacio | amerce; fine | Legal terms. Ruled 2026-10-02 (*Eccl.* 16, 387.19–21). |
| monstracio | muster | Ruled 2026-10-02 (*Eccl.* 16, 384.11). |
| signabile | signifiable; assignable | CONTEXTUAL. The logical noun (*omne signabile*, what can be signified) is "signifiable" (*Eccl.* 17, 398.29). As an adjective on a degree, instant or step (*in quocumque gradu/profectu signabili*) it is "assignable", any one could name (*Pot. pape* 11-j, 11-k). Ruled 2026-10-02; extended 2026-10-12 (close-out R3). |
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
| pseudocardinales | pseudo-cardinals | Ruled 2026-10-02 (*Eccl.* 18, 426.32). |
| summi pontifices | highest pontiffs (of popes); high priests (of the Jewish priesthood) | Split by referent. Ruled 2026-10-02 (*Eccl.* 18, 424.19, 425.20). |
| equivoce | equivocally | Ruled 2026-10-02 (*Eccl.* 19, 444; as in 05-a, 06-b, 06-f). |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". Ruled 2026-10-02 (*Eccl.* 19, 445). |
| gracia gratificans | grace that makes pleasing | Ruled 2026-10-02 (*Eccl.* 18, 441.8). |
| termini magistrales | masters' terms | Singular *terminus magistralis* "masters' term" (*Euch.* 49.1). Ruled 2026-10-02 (*Eccl.* 19, 445.23). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| evidencia topica | topical evidence | Pairs with *argumentum topicum*. Ruled 2026-10-02 (*Eccl.* 19). |
| porisma | porism | A consequence drawn from a principle; kept apart from *corollarium* "corollary". Ruled 2026-10-02 (*Eccl.* 19, 462.22). |
| confundere (supposition) | make (a term) stand confusedly | The logic of supposition; distinct from the *confuse/confusus* "indistinct" row. Ruled 2026-10-02 (*Eccl.* 19, 463.15). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| rectiloqui | those who speak correctly | Ruled 2026-10-02 (*Eccl.* 19, 468.15). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
| signacio / significacio | signification | B treats them as one word (492.9–10, 493.1). Ruled 2026-10-02 (*Eccl.* 21, 491). |
| dampnacio | CONTEXTUAL: damnation / condemnation | Thomas's broad/strict senses turn on it; Douay "condemnation" kept in Luke 23:40. Ruled 2026-10-02 (*Eccl.* 21, 495.24). Of a judgement passed on a teaching (*dampnacio istius sentencie tamquam heretice*, *Pot. pape* 84.10) "condemnation"; ruled 2026-10-07. |
| sophista | sophist | Kept apart from *sophisma*. Ruled 2026-10-02 (*Eccl.* 21, 495.15). |
| signaculum | seal | Ruled 2026-10-02 (*Eccl.* 21, 500.21). |
| partes potestative / subiective / aliquote | potestative / subjective / aliquot parts | The scholastic division of wholes. Ruled 2026-10-02 (*Eccl.* 21, 509.3–5). |
| pars integralis | integral part | Ruled 2026-10-02 (*Eccl.* 21, 514.15). |
| res sacramenti | reality of the sacrament | Ruled 2026-10-02 (*Eccl.* 21, 511.8). |
| gracie gratis date | graces freely given | Kept apart from *gracia gratificans*. Ruled 2026-10-02 (*Eccl.* 21, 512.13). |
| caracter in actu | character in act | Ruled 2026-10-02 (*Eccl.* 21, 513.18). |
| pseudoclerici | false clerics | Cf. *pseudomonachus*. Ruled 2026-10-02 (*Eccl.* 21, 511.17). |
| beatificacio | beatification | Ruled 2026-10-02 (*Eccl.* 22). |
| sacerdotes annales | annual priests | Priests hired to say masses for a year. Ruled 2026-10-02 (*Eccl.* 22). |
| oracio absoluta / condicionata | absolute / conditional prayer | Ruled 2026-10-02 (*Eccl.* 22). |
| bona de genere | good in their kind | Merged with *bonum de genere* "good in its kind" (one phrase, one rendering; tag `bonum-de-genere`). Ruled 2026-10-02 (*Eccl.* 22); merged 2026-11-24 (*Civ. dom.* review). |
| bonum honestum / utile / delectabile | honourable / useful / pleasurable good | Ruled 2026-10-02 (*Eccl.* 22). |
| affeccio naturalis / deliberativa | natural / deliberative affection | Ruled 2026-10-02 (*Eccl.* 22). |
| beatitudo circularis | circular blessedness | Hostiensis's term. Ruled 2026-10-02 (*Eccl.* 22). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| reatus pene | liability to punishment | Ruled 2026-10-02 (*Eccl.* 23, 552.4). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. Ruled 2026-10-02 (*Eccl.* 23, 563.10). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| venia | forgiveness | Kept apart from *condonacio* "pardon". Ruled 2026-10-02 (*Eccl.* 23, 573.4). |
| casus calculatorii | calculatory cases | Ruled 2026-10-02 (*Eccl.* 23, 574.32). |
| pars quanta / quota | a part of a quantity / a proportional part | As at 519.1. Ruled 2026-10-02 (*Eccl.* 23, 572.29). |
| potestas ordinis | power of order | Ruled 2026-10-02 (*Eccl.* 23, 575.15). |
| vicarius Petri | vicar of Peter | Kept apart from *vicarius Christi*. Ruled 2026-10-02 (*Eccl.* 23, 575.31). |
| remissio; remittere | remission; to remit | Headword row (cf. *condonacio* "pardon", *venia* "forgiveness"). Ruled 2026-10-02 (*Eccl.* 23). |
| potestas iurisdiccionis | power of jurisdiction | Paired with *potestas ordinis*. Ruled 2026-10-02 (*Eccl.* 23). |
| potestas | power | Always "power" (*De pot. pape*, Wilson 2026-10-07). Its kin by row: *potestas ordinis*, *iurisdiccionis*, *iudiciaria*. |
| pseudochristus | false christ | Matt. 24:24 (DR "false Christs"). Ruled 2026-10-07 (*Pot. pape* 28.32). |
| Ardmacanus; dominus Ardmacanus | Armachanus; the lord of Armagh | Richard FitzRalph. The bare name stays "Armachanus" (as in *De ecclesia*); with *dominus* "the lord of Armagh" (card). Ruled 2026-10-07. |
| conficere | to consecrate (the Eucharist) | Of the priest at the altar; otherwise "to make up, compose". Ruled 2026-10-07 (*Pot. pape* 11.20). Beside *consecrare* (*consecrat et conficit*) "confect", so the pair stays two. Ruled 2026-11-07 (Wilson, "confect works"; *Euch.* 16.10). |
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| procuratoria potestas | proctorial power | From *procurator* "proctor". Ruled 2026-10-07 (*Pot. pape* 63.9). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |
| trahere in consequenciam | draw into a precedent | The legal idiom; *consequencia* stays "inference". Ruled 2026-10-07 (*Pot. pape* 94.13). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| primas (noun) | primate | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| dominari (with a negative, 1 Pet. 5:3) | lord it (over) | DR "lording it over". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 07-a). |
| correpcio fraterna | fraternal correction | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-i). |
| dileccio | love | Kept apart from *caritas* "charity". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| gracia concomitancie | by reason of concomitance | ⚠ Not *gracia concomitans* "concomitant grace": *gracia* + genitive = "for the sake of". Ruled 2026-10-08 (*Pot. pape* 06-h). |
| Pseudo (as a noun) | the Pseudo | Wyclif's name for the false pope of the eleven conditions (ch. 6). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 06-e). |
| claves potestatis / auctoritatis (sciencie) | keys of power / of authority (of knowledge) | The pair kept fixed. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 141.18). |
| propriacio | owning | The opposite of *expropriacio*; kept apart from *appropriacio* "appropriation". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 161.24). |
| regulariter | as a rule | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 165.2). |
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| influencia (celestis) | (celestial) influence | Astrological sense. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 172.1). |
| heresis realis | real heresy (heresy in deed) | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 159.13). |
| pseudopapa | pseudo-pope | Cf. *pseudocardinales*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 180.33). |
| impertinens; impertinencia | irrelevant; irrelevance | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 179–180). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| infundabilis; infundabiliter | without foundation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 195–196). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| servitus (laboris) | servitude | Kept apart from *servicium* "service". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 211.33). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| malum culpe / pene | the evil of fault / of penalty | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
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
| cultus Dei | worship of God | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-d). |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* ch. 11). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| episcopus Nullatensis | a bishop "of Nowhere" | Ruled 2026-10-02 (*Eccl.* 23). |
| questores | questors | Kept apart from *perdoniste* "pardoners". Ruled 2026-10-02 (*Eccl.* 23, 584). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| correptibilis | open to reproof | Beside *corripere* "reprove". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 301.3). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| sacramentum cesareum | caesarean sacrament | Ironic. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 320.23). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 328.18). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| pseudopontifices | false pontiffs | Cf. *pseudoclerici*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 335.1). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| procuratorium | proctor's mandate | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 336.11). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| provisio (papal) | provision | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* ch. 12). |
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
| nimis | exceedingly | Medieval intensive (= *valde*); "too much" only where excess is the point. Ruled 2026-10-12 (close-out R2; *Pot. pape* 169.2). |
| sentire (the sacrament, the body) | perceive | "sense". As *sensibilis* "perceptible". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.10, 1.17). |
| singulariter | CONTEXTUAL: alone, only / in a singular way / in the singular (grammatical number, *Euch.* 215.15) | "singularly" never; "in a singular way" where "alone" will not construe (*Euch.* 85.28, coordinator 2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.14). |
| fingere (a miracle) | feign | "imagine". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.14). |
| narrare | relate | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.9). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| pertinaciter | pertinaciously | Keeps "obstinate" for *protervus*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 180.29). |
| rima | chink | Wyclif's figure for a loophole. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.21). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| vicarie | vicariously | Beside *sensus vicarius*, *signum vicarium*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 316.12). |
| verbum substandi | the verb of being | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 314.23). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| doctor decretorum | doctor of decrees | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| solvere / ligare (the keys) | loose / bind | DR Matt. 16:19; apart from "resolve" (objections), "dissolve" (oaths), "loose" (the union). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.12). |
| absolvere; absolucio | absolve; absolution | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 337.22). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| reditus (a coming back) | return | Apart from the *reditus* "revenue(s)" row. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.29). |
| salutare (arguments) | greet | Ironic: to touch on in passing. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.1). |
| infideliter | faithlessly | Ruled 2026-11-09 (coordinator, delegated; *Quest.* 347.17). |
| famose | in the well-known way | The positive beside *famosius*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 50.24). |
| cessio (quoad locum) | giving-way | The noun of *cedere* "give way". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.20). |
| concordancie (legum) | concordances | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.29). |
| pulcrificare | beautify | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.16). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 44-c: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-44-c.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-44-c
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "402.32–406.24"
divisions: "cap. 44 (heading 'XLIV.' at 394.0); part 3 of 12, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1051 words; 1011 confirmed by Fordham or the vote; 29 runs stood by rule (both witnesses garbled); 11 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n441–n445 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 44, part 3: [TITLE]

## ¶1 · 402.32–403.13

> [p. 402] Ex istis quarto sequitur quod solum legem Christi licet practizare, discere, vel docere. Patet sic: Solum legi bone [p. 403] licet sic intendere, solum lex Christi est lex bona (ex duabus primis conclusionibus), ergo illa conclusio vera. Quicunque ergo practisaverit legem que non dirigit directe ad beatitudinem, diligendo Deum et proximum (ex proxima), facit se ipsum dampnabilem; solum lex alia quam lex Christi est huiusmodi; ergo quicunque practisaverit legem aliam est iniquus. Item solum in ista lege est practisandum cui est obtemperandum; ergo solum in ista lege est practisandum. Si enim quis meritorie obedit vel obtemperat alicui, tunc primo et principaliter servit Deo, benefaciens Deo et toti ecclesie sicut debet; sed hoc cadit sub precepto dileccionis Dei et proximi; ergo non est possibile obedire alicui nisi obediens, ut sic, obtemperet legi Dei.

[ENGLISH]

## ¶2 · 403.14–403.27

> [p. 403] Unde propter necessitatem huius legis scribitur Deut. vi. 6, 7, post mandatum de dileccione Dei: Erunt, inquit, verba hec que ego precipio tibi hodie in corde tuo, et narrabis ea filiis tuis, et meditaberis ea sedens in domo tua, et ambulans in itinere, dormiensque et consurgens. Cum enim omnis homo naturaliter appetit beatitudinem, sicut terra centrum, nichil debet facere, discere, vel docere, nisi gracia huius finis; et per consequens in omni tempore suo debet hunc finem principaliter intendere: sed cum principalissimum medium et finis huius intenti sit Deum cognoscere et amare, sequitur quod omnis homo debet huic fini vel mediis ad illum intendere. Unde audenter assero quod quicunque artem liberalem vel methaphisicam didicerit que non ad hunc finem promoverit, se ipsum dampnificat.

[ENGLISH]

## ¶3 · 403.28–406.24

> [p. 403] Licet autem omnis homo debet esse theologus, qui in quacunque arte sua principaliter intenderet Deum cognoscere; tamen ille qui dimissis curis seculi studet Deum diligere, secundum quod est omnia in omnibus, est secundum excellenciam quandam theologus. Quicunque ergo pausaverit in existencia vel substancia citra Deum propter curiositatem, [p. 404] quaestum, vel voluntatem corporis, illicite discit legem; cum ergo omnis veritas sit ibi, solum illi libro licet intendere. Quamvis autem Legifer noster illuminat omnem hominem venientem in hunc mundum, inprimendo primo omnium in eo noticiam transcendentis, et per consequens docendo eum omnia; cum adhuc nondum scit quomodo oportet eum credere et intelligere, ideo necesse est legem ewangelicam in particulari studere, quomodo omnia per ipsum facta sunt et peccatum annichilans factum est sine ipso; et tercio de doctrina Spiritus suggerentis intelliget Christianus omnia, quando sciet quomodo omne quod factum est fuit vita in ipso: et sic non superfluit sed expedit iterum ac iterum in particulari addiscere prius cognitum in communi. Inter omnia siquidem sophismata theologie contraria, est illud nephandius quo dicitur Christianum non cognoscere hoc vel illud, nisi in particulari ipsum cognoverit; quia, ut false fingitur, ‘nulla est confusa noticia in communi:’ sic enim nonnulli dicunt verbo et opere quod ‘Deus non mandavit eis proximum diligere vel peccata cavere, sed homini in communi;’ licet nulli ita mandaverit: contra Veritatis sentenciam, Marc. xiii. 37, Quod uni dico, omnibus dico, Vigilate; a quo didicit Ecclesiasticus xvii. 12, Unicuique mandavit Deus de proximo. Et conformiter erratur in hoc sophismate, ‘Teneor diligere proximum, sed non hunc nec aliquem proximum teneor diligere;’ et sic de similibus ficticiis sophisticis quas Aristoteles, primo Posteriorum, et veritas Scripture adimit. Ex istis quinto sequitur quod omnis veritas est catholica: nam omnem veritatem debet Christianus credere, discere, et studere; ad veritatem catholicam licet Christiano taliter se [p. 405] habere; ergo conclusio. Argumentum patet ex hoc quod Christianus debet omnia credere, ut patet 1 Cor. xiii. 7 de condicionibus caritatis. Aliter enim non crederet quod timentibus Deum omnia cooperantur in bonum (Rom. viii. 28), quod ex ipso et per ipsum et in ipso sunt omnia (Rom. xi. 36), et sic de multis scripturis. Ideo sicut de amando naturam nostram specificam, quodlibet eius individuum amamus inplicite in confuso; sic credendo omnia a Deo facta esse, sunt omnia et singula a nobis credita, cum credimus ipsa esse: idem enim est credere Deo et credere ipsum esse. Et de discere patet idem: Nam ex testimonio Veritatis (Ioh. xiv. 26) Spiritus sanctus suos discipulos docebit omnia; et cum nichil eos docebit nisi quod illi discent, sequitur quod illi discent omnia; et per idem sequitur quod omnes Christi discipuli debent sic facere. Tercia pars argumenti patet eo quod Christianus debet meditari quomodo altitudo diviciarum sapiencie Dei disponit omnia in mensura, pondere, et numero (Sap. xi. 21). Illa autem falsa, que philosophi errantes crediderant, non sunt catholica, quia non sunt. De peccato autem est difficultas logica, utrum ipsum sit catholicum; et videtur quod non, quia tunc omnis heresis et omne hereticum foret catholicum et de fide. Sed videtur quod sicut peccatum est veritas quoad esse secundum, et sic necessarium, felix, et bonum; non autem quoad esse primum, quia deficit sibi esse, et habet deesse, quod non est, quoad illud, veritas sive bonum: sic peccatum quoad esse secundum est catholicum sicut bonum est malum, secundum disparem racionem. Nam credere debemus remissionem omnium peccatorum, et per consequens peccata, cum secuntur formaliter ex fide; irracionabile quidem foret hominem debere credere antecedens et discredere consequens: sicut ergo idem est credere peccatum, et credere ipsum esse; sic debemus credere peccata, sicut debemus credere ipsa esse. Sic enim oportet credere quod Lucipher, Adam, Iudas, et [p. 406] ceteri quos Scriptura meminit, sunt peccantes. Aliter enim non deberemus ex integro discere veritates Scripture, cum tamen scimus quod prodest nos cognoscere peccare ut celerius resurgamus. Aliter enim non diceret psalmista in laudem sui, Psalmo l. 5, Quoniam iniquitatem meam ego cognosco. Et ita officium ewangeliste est docere quod homines peccant, quod est peccatum. Et sic de heresibus debemus ipsas credere; cum apostolus dicit, 1 Cor. xi. 19, Oportet hereses esse, et per consequens oportet ipsas discere et docere, quod est valde catholicum, ut caucius caveantur. Et patet quod aliud est docere homines peccare et docere homines ad peccandum; non enim licet homines docere ad peccandum, cum talis finis foret illicitus, sed expedit docere quod homines peccant, vel ipsos peccare, vel peccata eorum, quod idem est. Oracio autem est equivoca ad exposicionem gerundivi signantis circumstanciam cause finalis, et ad exposicionem oracionis indicative dicentis simpliciter rem verbi; licet quandoque fiat limitacio ad primum sensum ex habitudine adiuncti, ut est in Ioh. xiv. 2, Vado parare vobis locum. Ille ergo qui probaret quod idem, secundum idem, foret hereticum simul et catholicum, deduceret ad inconveniens. Nam quelibet res est catholica, quia catholicum est ipsam esse; et aliquis homo est hereticus, quia errat pertinaciter in fide.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 403: *Si* (print = bt) [BT-ONLY]
  - 403: *6,* (print = bt) [BT-ONLY]
  - 404: *quaestum, vel voluntatem corporis, illicite discit legem; cum ergo* (print = bt) [SUB]
  - 404: *veritas sit ibi, solum illi libro licet intendere. Quamvis autem* (print = bt) [SUB]
  - 404: *per consequens docendo eum omnia; cum adhuc nondum scit quomodo oportet eum credere et intelligere, ideo necesse est legem ewangelicam in particulari studere, quomodo omnia per ipsum facta sunt et peccatum annichilans factum est sine ipso; et tercio de doctrina Spiritus suggerentis intelliget Christianus omnia, quando sciet quomodo omne quod factum est fuit vita in ipso: et sic non superfluit sed expedit iterum ac iterum in particulari addiscere prius cognitum in communi. Inter omnia siquidem sophismata theologie contraria, est illud nephandius quo dicitur Christianum non cognoscere hoc vel illud, nisi in particulari ipsum cognoverit; quia, ut false fingitur, ‘nulla est confusa noticia in communi:’ sic enim nonnulli dicunt verbo et opere quod ‘Deus non mandavit eis ‘proximum diligere vel peccata cavere, sed homini in com‘ muni;’ licet nulli ita mandaverit: contra Veritatis sentenciam, Marc. xiii. 37, Quod uni dico, omnibus dico, Vigilate; a quo didicit Ecclesiasticus xvii. 12, Unicuique mandavit Deus de proximo. Et conformiter erratur in hoc sophismate, ‘Teneor ‘diligere proximum, sed non hunc nec aliquem proximum ‘teneor diligere;’ et sic de similibus ficticiis sophisticis quas Aristoteles, primo Posteriorum, et veritas Scripture adimit. Ex istis quinto sequitur quod omnis veritas est catholica: nam omnem veritatem debet Christianus credere, discere, et studere; ad veritatem catholicam licet Christiano taliter se* (print = bt) [BT-ONLY]
  - 405: *xi. 36), et sic* (print = bt) [SUB]
  - 405: *inplicite in confuso;* (print = bt) [SUB]
  - 405: *sunt omnia* (print = bt) [BT-ONLY]
  - 405: *esse: idem enim est credere Deo et credere ipsum esse. Et de discere patet idem: Nam ex testimonio Veritatis (Ioh. xiv. 26) Spiritus sanctus suos discipulos docebit omnia; et cum nichil eos docebit nisi quod illi discent, sequitur quod illi discent omnia; et per idem sequitur quod omnes Christi discipuli debent sic facere. Tercia pars argumenti patet eo quod Christianus debet meditari quomodo altitudo diviciarum sapiencie Dei disponit omnia in mensura, pondere, et numero (Sap. xi. 21). Illa autem falsa, que philosophi errantes crediderant, non sunt catholica, quia non sunt. De peccato autem est difficultas logica, utrum ipsum sit catholicum; et videtur quod non, quia tunc omnis heresis et omne hereticum foret catholicum et de fide. Sed videtur quod sicut peccatum est veritas quoad esse secundum, et sic necessarium, felix, et bonum; non autem quoad esse primum, quia deficit sibi esse, et habet deesse, quod non est, quoad illud, veritas sive bonum: sic peccatum quoad esse secundum est catholicum sicut bonum est malum, secundum disparem racionem. Nam credere debemus remissionem omnium peccatorum, et per consequens peccata, cum secuntur formaliter ex fide; irracionabile quidem foret hominem debere credere antecedens et discredere consequens: sicut ergo idem est credere peccatum, et credere ipsum esse; sic debemus credere peccata, sicut debemus credere ipsa esse. Sic enim oportet credere quod Lucipher, Adam, Iudas, et* (print = bt) [BT-ONLY]
  - 406: *cognosco. Et* (print = bt) [SUB]
  - 406: *ipsas credere; cum apostolus dicit, 1 Cor. xi. 19, Oportet hereses* (print = bt) [SUB]
- **Omitted per §3.5 / kept in the English** (margin matter): reference 16. Rom. xi. 33. (405.9).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 402:
since the know- istam . cuib ereu ui
ledgeofthe . . ^rnnverit leeem
Scrfptures ii the perfeccius cognovent ie0c
essenceofaii ^ ^^lno-ns Unde
„a„c unwrs, presumun,
AUioMuclosuperalu, v rto
appetnnt cognoscete istam
quam omnes
alLati.udinetn,
igltut discendi hane artem
^aiegisfacete e.
ets, P-»^^
pnncipa,issima
citer sit legista, etc.
,ThelaWof Ex istis quarto sequitur
&3Sft?* practizare, discere, vel docere.
margi„e additum ,da manu.
,4< Hieron. eP.

p. 403:
[tesseract, page foot below the text; rough]
29. intenderet: cod. intendere. 33. ved addidi.
I. V. supra, f. 129 A, D.
4. V. supra, f. 130 C.
i) (ol

p. 404:
sci.
adhuc nondum
gere ideo necesse
amnia p,r
^omodo
L.um es. sine ipso
Chris.iauus
in.ellige. ,s,
.md fac,um
Tpedi. Uerum ac
tum in communi.
c.,_< Tn.er omnia
S^fflud nephandins
vel Ulud, nisi in
fin.il».
n„„nu dicun.
proximum d.ligere
, ZZ "uce.nl
didici. Ecclesiasdcus
«rortw. E.
proximum,sed
■tn ddigerc;'
Arlstoteles primo
h . Ex istis q»in.o
«»" om„em
K nam
ittf adveri,a,em
8. Omniapenpsum
i. 3, according
notperipsumfactumest;
11. Johni.

p. 405:
;::icmredeNDeoetcredere *
patet ,dem. Nam ex test.monio Veritatis (Ioh.
mnt e ; ^ ^ur quod
omma et per ldem sequitur quod omnes Christi
^debent sxc facere. Tercia pars argu.enti
Chnsuan patet
us debet meditari quomodo aMudo
(Sap. x.. ai). IUa autem ^ que pM
derant, non sunt catholica, quia non sunt
logica'utrum
cathohcun, et vldetur quod dIfficultas quia tunc omnis
omne hereticum foret catholicum et de fide c
q«od sicut Pcccatum „ veritls
n squia aencit sibi esse, b°T- habet dpes^e n>,nfi
illud mih. • , naDetaeesse, quod non est,
CUndlim ventas ^^fl,„i- sic peccatum quoad
disnarem " SlCUt CSt ^™' Secu"*™
d.sparem raconem. Nam credere debemus remissionem
ommum pcccatorum, et per consequens peccata
™J°Z]itei ex fid: ; irracionaMe °uid-
^T^crT*^ 6t diSCredereC0-q-ns:
e go idem est credere peccatum, et credere ipsUm esse
debemus credere peccata, sicut debemUs credere i
r:/rr credere quod l.

p. 406:
8. fitem* to margine corrcctum ,da manu Verba ncn ■ c«i,n "^»™™
doeere ad ficccandu,,, in margine sunt add.ta 2da manu. 20. loh .
27. U.x in margine additum 2da manu.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 402: AUioMuclosuperalu, v rto grcwto
p. 403: hec que ego precipio tibi hodie in corde tuo, el narrabis ea JiIiis the3Me > tuis, et meditaberis ea scdens in domo tua, etambulans in ilinere, dormiensque el consurgens.
p. 404: iUu m ina, hmc | a m nia p,r ipsun, fa„a sun, | . md fac,um ,s, fuit vi,a in ipso : | annickila>is: ccA. amchilans. | Omniapenpsum factasunt
p. 405: omma cooperaniur in oonum
p. 406: Quoniam iniquitalem meam ego cog- | Oportd her eseS esse, | Vado parare vobis locum. | lex membrorum repugnans legi meniis
```

---

## Chunk 44-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-44-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-44-d
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "406.25–410.22"
divisions: "cap. 44 (heading 'XLIV.' at 394.0); part 4 of 12, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1134 words; 1115 confirmed by Fordham or the vote; 15 runs stood by rule (both witnesses garbled); 4 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n445–n449 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 44, part 4: [TITLE]

## ¶1 · 406.25–407.7

> [p. 406] Secundum dubium est logicum; si omnis lex sit lex Christi, sicut omnis veritas est veritas catholica: et videtur quod sic ‘omnis lex, eciam iniqua, est bona; non est bona nisi a Deo; ergo non est lex nisi a Deo, et per consequens est lex Dei: sic enim lex peccati secundum quam ipsum punitur, et lex membrorum repugnans legi mentis (Rom. vii. 23) serviunt Deo; et per consequens sunt leges Dei. Sicut ergo peccatum, in quantum bonum, est a Deo; et in quantum est lex, est bonum: videtur quod, in quantum est lex, est [p. 407] a Deo, quia, ut sic, est bona lex, quia placens Deo; sicut dictum de utilitate, punicione, et pulcritudine factis de peccato. In oppositum militant quotlibet argumenta quod ‘oportet omnem hominem facere legem Christi; quia in quantum plus peccat, plus facit legem, et sic Christus venit legem suam solvere, et per consequens Christus ordinavit inprovide leges suas adinvicem regulari.’

[ENGLISH]

## ¶2 · 407.8–407.22

> [p. 407] In istis, quando fui iunior, dixi quod lex Christi est descriptive lex quam Christus docet ad observandum; et quia Christus non docet peccatum ad observandum, sed ad destruendum vel puniendum, ideo non est lex Christi, cum sibi non serviat: lex vero membrorum, sicut lex puniendi peccata, sunt occasione peccati date et docte a Deo ad observandum, ne ex defectu earum peccetur gravius; et ita sunt leges Dei: sed lex Dei simpliciter dicta optat legem caritatis, quam Christus venit inplere, dissolvendo legem puniendi, quam occasionaliter sed provide edidit. Nunc autem non solicitor in talibus, sed voco legem Christi pro famosiori lege, que directe docet diligere; quia secundum apostolum, Rom. xiii. 10, Plenitudo legis dileccio. Famosissime autem vocatur lex veritas ordinata ad regendum populum, cuiusmodi est communiter veritas extra genus.

[ENGLISH]

## ¶3 · 407.23–408.9

> [p. 407] Ex istis sexto sequitur quod omne ens est fides credenda: nam omne catholicum est credendum, omne ens est catholicum, ergo omne ens est credendum; et cum fides sumitur tripliciter, scilicet, que creditur ut res credita, qua creditur ut actus credendi, et per quam creditur ut habitus fidei, patet conclusio; cum ergo omne ens, quia omnis veritas, continetur in Scriptura, et illa Scriptura debet credi ex integro, sequitur conclusio. Verumtamen aliqua de necessitate salutis sunt credenda, ut principales articuli fidei et sequencia, sine quibus homo non potest salvari, nisi credat ipsa explicite vel inplicite pro suo tempore; et aliqua per accidens sunt credenda, ut veritates quas Deus ordinat accidenter concomitari [p. 408] salvacioni credentis: fidelis enim confuse credit omnia preterita vel futura, ut patet ex condicione caritatis. Sicut ergo ex fide teneor credere omnia esse, sic ex fide teneor credere omnia; et per consequens omnia teneor scire et credere, modo quo Veritas loquitur Ioh. vii. 28, Et me scitis et unde sim scitis; racione cuius modi loquendi dicit Augustinus super Iohannem, omelia xxix., quod idem est credere Deum et credere ipsum esse, noscere Deum et noscere ipsum esse.

[ENGLISH]

## ¶4 · 408.10–409.6

> [p. 408] Ex istis videtur sequi quod sancti doctores contrarie opinantes, ymmo omnes errantes in quacunque arte sive sciencia, errant in fide, sicut itinerator errans in itinere: ymmo homo et bestia errans in quocunque sensibili errat in fide, quia in veritate que est fides; sicut omne operans facit novos articulos fidei, et omnis Christianus peccando facit novas hereses, quas sacerdos et iudex secularis condempnant. Tales multas conclusiones olim concessi, negando exhinc sequi omnem sic errantem esse infidelem, sed solum creaturam racionalem que defecit a caritate; et omnem talem dixi esse infidelem, quia errat in fide quam sub pena peccati mortalis tenetur habere pro mensura erroris illius: licet ergo infidelis credat omne credendum, quia in transcendente; tamen non tunc sicut oportet, quia in particulari discredit fidei, quando tenetur sub pena peccati mortalis non sic discredere, ut credit quod bonum est sibi sic facere. Ideo omnis viciosus actualiter ignorat in particulari fidem necessariam ad salutem: sicut ergo secundum logicos omnis ignorans idem scit et ignorat, quia scit in universali et ignorat in particulari, ymmo credit diversimode duo opposita; sic omnis particulariter errans in fide contradicit sibi ipsi, quia illi quod scit in universali contradicit in particulari. Ideo pium est homini non simpliciter asserere quidquam quod ambigit, sed condicionaliter [p. 409] cum quadam formidine. Quando enim credit falsum, credit contradiccionem; quia falsum suum credit in particulari, et ipsum in universali credit non esse. Ista autem credulitas aggregata est tam inpossibilis quod non potest deficere ab errore nisi Deus non esset, cum tale inpossibile inficit quidlibet; et sic non debemus nimis inniti sensui nostro vel opinioni.

[ENGLISH]

## ¶5 · 409.8–409.21

> [p. 409] Videtur insuper quod nullum sit falsum quin ex pertinaci eius defensione verus Christianus potest cadere in heresim; quia, docto quod Scriptura hoc asserit, non habet hoc negare: cum post istam doctrinam sic particulariter negare, auctoritati Scripture sacre foret contradicere, videlicet, quod non sequitur, Si quidquam asserit, ergo verum; et tunc nullum argumentum ex Scriptura sacra daret fidem catholicam, sed solam probabilitatem sive opinionem; quod est nimis hereticum. Sola autem Scriptura sacra est illius auctoritatis et reverencie quod si quidquam asserit, debet credi: ideo, cum multa asserit sine quibus homo posset salvari, patet quod multa debent credi, quia Scriptura hec asserit; licet non sint absolute necessario requisita ad salutem. Argumentum patet ex hoc quod sola illa inter assertores veritatis non potest decipi.

[ENGLISH]

## ¶6 · 409.22–410.22

> [p. 409] Unde mirum qua fronte quidam ad tantum magnificant suam auctoritatem atque scienciam, quia tradiciones sue, ut epistole decretales saltem incorporate, sunt paris auctoritatis cum ewangelio, vel maioris. Nam quelibet talis persona errare potest nedum in via morum sed facilius in via veritatis credendorum (ut patet ex proximo capitulo); nullum falsum, quod non est, debet credi; ergo non oportet, si talis persona quidquid asserit, debet credi. Si enim persona viatrix potest in penam peccati precedentis se ipsam in peccatum inducere, unde dampnetur et totum genus succedencium peioretur; sic potest errare in fide, unde ista mala evenient: ymmo (ut patet alibi) oportet quod hec mala primo insurgant [p. 410] ex defectu fidei. Unde primi parentes causam sui peccati pro sua excusacione infideliter retorquebant in Deum: patet Gen. iii. Si ergo persona viatrix potest sic in fide deficere, quis dubitat quin possit errorem suum in scriptis redigere et subiectis suis autenticare pretense? Sic enim contingit de Machameto et continget de Antichristo; sic ergo potest contingere de quocunque episcopo citra Christum. Verbi gracia, Romanus pontifex cum cetu cardinalium posset ad tantum desipere quod asserant si quidquam faciendum vel credendum docuerint, eo ipso debet fieri sive credi; quod cum sit blasphemum (ex proximo capitulo), patet quod ipsi possunt in fide errare. Ideo dicit Augustinus, epistola ix. ad Ieronimum: Ego (inquit) fateor caritati tue, solis eis Scripturarum libris qui canonici appellantur didici hunc honorem timoremque deferre ut nullum eorum auctorem scribendo errasse aliquid firmissime credam: ac si aliquid in eis offendero litteris quod videatur contrarium veritati, nichil aliud quam vel mendosum codicem esse, vel interpretem non assecutum esse quod dictum est, vel minime me intellexisse, non ambigam. Cum ergo littere papales non sint de hac Scriptura canonica, patet istum sanctum sensisse inpossibile esse quod ‘si quidquam asserunt, ergo verum.’

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 406: *a* (print = bt) [BT-ONLY]
  - 408: *facit* (print = bt) [SUB]
  - 409: *Si* (print = bt) [BT-ONLY]
  - 410: *caritati tue,* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 406:
8. fitem* to margine corrcctum ,da manu Verba ncn ■ c«i,n "^»™™
doeere ad ficccandu,,, in margine sunt add.ta 2da manu. 20. loh .
27. U.x in margine additum 2da manu.

p. 407:
7. suas in margine additum 2da manu. regulari: cod., ut vidctur, regulariter.
15. sed : cod. et, verbo sed supra lincam scripto. 26.k tripliciter ; cod. duplieiter.

p. 408:
7. supcr in margine additum 2da manu. 12. supra in in cod. de scriptum est.
21. erroris: cod. Jterroris. infidclis ita correctum 2da manu : te.vt. Jidelis.
7. Si crcditis in eum, creditis ei : August. in Ioh. Evang. tract. xxix.
6; vol. iii. par. ii. 515 D.

p. 409:
4. aggregata : cod. agregata. 5. injicit : cod infert.

p. 410:
4. quin 2da manu in margine correctum : text. quod. 16. errasse : cod.
erassem. offendero: cod. ostendero.
12. August. ep. lxxxii. 1 § 3 ; vol. ii. 190 f.
31. V. supra, ff. 125 A et seq.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 406: Quoniam iniquitalem meam ego cog- | Oportd her eseS esse, | Vado parare vobis locum. | lex membrorum repugnans legi meniis
p. 407: legis dileccio.
p. 408: Et meZ sciiis et unde sim scitis ;
p. 410: fateor carilati lue, solis eis | Scripturarum libris qui canonici appellantur didici hunc hono- | rem n m0 remqiie deferre ut nullum eorum auctorem scribendo | errasse aliquid firmissime creda^n : ac si aliquid in eis offendero litteris quod videatur contrarium verita/i, nichil aliud quam vel mendosum codicem esse, vel interpretem non assecutum esse quod dictum est, vel minime me intel/exisse, non ambigam.
```

---

## Chunk 44-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-44-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-44-e
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "410.23–414.14"
divisions: "cap. 44 (heading 'XLIV.' at 394.0); part 5 of 12, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "959 words; 918 confirmed by Fordham or the vote; 35 runs stood by rule (both witnesses garbled); 6 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n449–n453 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 44, part 5: [TITLE]

## ¶1 · 410.23–411.13

> [p. 410] Item nec est articulus fidei, nec est deducibile ex Scriptura vel racione, quod si papa cum isto consensu cardinalium quidquam in bullis vel litteris suis dictaverit, quod Spiritus sanctus assistit regulans ne oberret; ergo non est de necessitate salutis hoc credere: quod tamen oportet de Scriptura sacra, ergo scriptura huius persone non est paris auctoritatis cum Scriptura sacra. Argumentum patet de bullis quas papa sepe revocat preficiendo minus ydoneum (ut patet proximo capitulo); et ita de iudiciis que secundum deponens [p. 411] testium fallacium sentenciat et confirmat: ymo de excommunicacionibus et canonisacionibus sanctorum contingit quod moveat ecclesiam ad credendum de beato in celis quod ex anathemate sit dampnatus, et de dampnato celebrando eius festum quod inter celicolas sit beatus. In istis enim iudicat opinative, secundum quod testes conducti vel seducti deponunt. Ideo fatetur Romana ecclesia quod opinionem sequens decipit et decipitur, ut patet proximo capitulo. Et hinc Augustinus, epistola vii. ad Marcellinum, monet eum ne det tantam reverenciam scriptis suis, et idem docet epistolis xxx. et cxli. et sepe alibi; et ponuntur in decretis, Distinccione ix. capitulo— et capitulo Negare. Et idem senserunt omnes doctores qui propriam fragilitatem et ignoranciam cognoverunt.

[ENGLISH]

## ¶2 · 411.14–412.4

> [p. 411] Si enim sentencia cuiusquam auctoritatem vel evidenciam habeat, hoc vel erit ex natura rei (ut prima principia), vel natura dicentis (ut contingit de revelacione divina), vel ab extrinseco (ut auctoritate, racione, vel testimonio). Sed constat quod non omnes papales sentencie sunt per se evidentes, ut principia per se nota; nec ex natura dicentis, cum ecclesia decipit et decipitur: si autem auctoritati innititur, cum nulla sit pertinens nisi Scriptura sacra, sequitur quod illa dicta est huius persone prestancior; si autem racione probaverit, hoc est commune omni homini quod soli debet credi de quanto racio sua docet; et testimonium vero deponencium facit solum topicam evidenciam citra fidem, et cum non potest habere a Deo vel Scriptura sacra testimonium quod ‘si quidquam asserit, ergo verum,’ patet quod non est credendum alicui particulari [p. 412] ecclesie de necessitate fidei nisi in quantum ecclesia hec est observans mandata; ergo illis mandatis que sunt Scriptura sacra est plus credendum, cum propter illam debet credi ecclesie.

[ENGLISH]

## ¶3 · 412.5–412.20

> [p. 412] Item pono quod hec Romana ecclesia conveniat Ytalicos et condempnet tamquam hereticos, quia dicunt quod non est parendum isti Romane ecclesie tamquam capiti, posito quod sit prescita et in mortali: propter quod iste casus est possibilis, eo quod in Canone, Distinccione xxii., capitulo primo, Omnes, Nicholaus papa sic loquitur: Quod, inquit, Romane ecclesie privilegium, ab ipso summo omnium ecclesiarum Capite traditum, auferre conatur, hoc proculdubio in heresim labitur; et loquitur de privilegio papatus super omnes alias ecclesias. Ex multis talibus canonibus credi posset quod ecclesia non deberet habere Romanam ecclesiam caput sanctum cum istis nisi istos habuerit; sic enim intelligunt nonnulli hodie: et per consequens possibile est Romanam ecclesiam esse tantum insciam Scripturarum et tam ambiciosam honorum quod condempnet quoscunque qui negaverint ipsos capitaliter regere ecclesiam sanctam Dei.

[ENGLISH]

## ¶4 · 412.21–413.14

> [p. 412] Pono ergo quod ipsi sint presciti et sic faciant: tunc patet quod condempnans catholicum tamquam heresim cadit in heresim, eo quod nimis pertinaciter defendit hereticum catholico oppositum, ut patet in Canone, xxiv., questione prima, Audivimus. Sequitur ex posito possibili quod hec Romana ecclesia cadit in heresim. Est enim contra Scripturam sacram quod prescitus sit caput vel membrum ecclesie, ut docet Augustinus, tercio de Doctrina Christiana, xxxii. capitulo, ubi reprobat Ticonium quia vocat corpus Christi misticum (quod est ecclesia predestinatorum) et corpus diaboli (quod est synagoga Sathane et numerus prescitorum), corpus Domini bipartitum. [p. 413] Non, inquit, revera corpus Domini est quod cum illo non erit in eternum. Cum ergo ista Romana ecclesia (iuxta positum proximo capitulo probatum esse possibile) non manebit cum Sponso in eternum, sequitur quod non sit caput vel pars minima sponse Christi; condempnans ergo illam in heresim, pertinaciter cadit in heresim: et idem patet esse possibile de quotlibet casibus. Non enim habent isti plus cartam sue infidelitatis quam ecclesia Grecorum (que negat Spiritum procedere a Filio), quam abbas Ioachim cum suis complicibus (qui concedit naturam divinam gignere Verbum suum), et ita de multis heresibus que forte, si essent hodie determinande, determinarentur pro suis oppositis, ut patet respicienti cronicas de flexibilitate huius ecclesie, quomodo eius quelibet persona potest a corpore Christi excidere.

[ENGLISH]

## ¶5 · 413.15–414.14

> [p. 413] Ideo, ut sepe dixi, innitentes isti fuco sophistico, ‘Ego occupo istud officium, ideo Deus ex promissione sua non potest michi deficere preservando me ab errore,’ indigerent discere istum articulum fidei, Credo istam sanctam ecclesiam catholicam, quomodo quodlibet eius membrum est accidentaliter pars ecclesie huius, si sequitur Christum in moribus; tunc enim et non aliter conponit ecclesiam. Ideo, ut dixi superius, Romana ecclesia est ecclesia catholica, cum (ex processu Act. xxii. et xxviii. capitulis) Paulus et multi alii fideles ibi conversati sunt; multi eciam sancti pape, ut Petrus capitaneus apostolorum et alii succedentes, eius vicarii sunt, particularis Romana ecclesia habens primatum super alias. Sed nullus eorum percussus fuit tanta demencia quod condempnaret aliquem tamquam hereticum si negaret ipsum esse caput ecclesie; quia maior foret ista stulticia quam hereticare hominem si negaret ipsum esse predestinatum. Oportet ergo fidelem cognoscere logicam de rebus communibus ad cognoscendum [p. 414] istum articulum, Credo sanctam ecclesiam catholicam. Unde Augustinus super Psalmo lvi. i, sic loquitur: Totus Christus caput est et corpus, quod bene vos nosse non dubito. Caput autem est ipse Salvator: corpus autem eius est ecclesia; non ista aut ista, sed toto orbe diffusa; nec ea que nunc est in hominibus qui presentem vitam agunt; sed ad eam pertinent hii qui fuerunt ante nos et hii qui futuri sunt post nos usque ad finem seculi. Tota enim ecclesia constans ex omnibus fidelibus, quia fideles omnes membra sunt Christi, habet illud caput positum in celis, quod gubernat corpus suum; quia licet separatur visione, tamen nectitur caritate. Et conformis sentencia ponitur in Decretis, xxiv., questione prima, multis capitulis. Et allegavi in primo huius, capitulo xxiii., multa dicta sanctorum in confirmacione huius sentencie.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 411: *homini* (print = bt) [SUB]
  - 412: *ecclesie.* (print = bt) [BT-ONLY]
  - 412: *traditum, auferre conatur,* (print = bt) [SUB]
  - 412: *Dei.* (print = bt) [SUB]
  - 412: *Audivimus.* (print = bt) [SUB]
  - 414: *autem est ipse Salvator:* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 410:
4. quin 2da manu in margine correctum : text. quod. 16. errasse : cod.
erassem. offendero: cod. ostendero.
12. August. ep. lxxxii. 1 § 3 ; vol. ii. 190 f.
31. V. supra, ff. 125 A et seq.

p. 411:
n. capitulo—: textu ca" 4» scriptum est ; quartum vero Distinctionis capitulum
2da manu additum.
August. ep. cxliii. 3 ; vol. ii. 464 B-E.
10. Epist."xxx. : Ep. xciii. ad Vincent. I7,pp. 237 F-238 B.
Epist. cxli. I have as yet found no means of identifying.
11. Apparently Decret. I. ix. 3, 4 ; vol. i. 17, ed. Friedberg : whcre
passages are cited from S. Augustin's prologue to his third book dc
Trinitate, and from the trealise de Anima et eius Origine iv. 1.

p. 412:
1. eccUsie inter lineas additnm 2da mann. kec : cod. fc. 2 5- Ataii-
fimus : cod. A udiamus. 29. corpus : cod. coyus.
9. Decret. I. xxii. 1 ; voL i. 73, ed. Friedberg.
24. Decret. 11. xxiv. 1, cap. 4, p. 967 : — 'Excommunicatus alium excom-
municare non potest.'
38. August. de Doctr. Chr. iii. 32 § 45 ; iii. par. i. 5S f.

p. 413:
2. erit correxi ex August. : cod. Juit. 5. condcmfnans: cod. condepnas.
16. promissionc i cod. permissione. 17. indigerent .* cod. indigeret. i&.istam:
an u»a»i legendum ? 19. quodlibet : cod. quotlibet. accidentalitcr cod. acci*.
3. V. supra, ff. 123 D, et seq.
15. V. supra, ff. 120 c, 124 A, et seq.
23. Act. xxii. 25-29, xxviii. 16-31.

p. 414:
2. Ivi. : cod. 26. 3. Hosse : cod. esse. 5. ista : Aug. Uta. g. ornnesl
2da manu. 2.%,/racti e corr. 2dae manus in margine apposita.
2. August. Enarr. in Psalm. Ivi. 1 ; vol. iv. 530 c, D: cf. in Psalm.
lviii. (i.) 5, pp. 559 G, 560 A ; lxii. 2, p. 607 c, D.
12. Decret. 11. xxiv. 1, vol. i. 966-982 passim.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 410: fateor carilati lue, solis eis | Scripturarum libris qui canonici appellantur didici hunc hono- | rem n m0 remqiie deferre ut nullum eorum auctorem scribendo | errasse aliquid firmissime creda^n : ac si aliquid in eis offendero litteris quod videatur contrarium verita/i, nichil aliud quam vel mendosum codicem esse, vel interpretem non assecutum esse quod dictum est, vel minime me intel/exisse, non ambigam.
p. 412: Romane ecclesie | prrvilegium, ab ipso summo omnium ecclesiarum Capite iradilum, | au ^ erre conalur ^ hoc proculdubio in heresim labitur ; | Audh imus. | corpus Domini bipar-
p. 413: titum. Non, | revera corpus Domini est quod cum illo non erit in eternum.
p. 414: Credo sanctam ecc/esiam ca/ho/icam. [134.C | Christus capu/ esl et corpus, quod bcne vos nosse non dubito. Caput | au ? em es ^ l P se Salvalor : corpus autem eius est ecclesia ; non isla aut isla, sed lolo orbe diffusa ; nec ea que nunc est in hominibus | qui presen/tm vitam agunt; sed ad eam pertinent hii quifuerunt ante nos et hii qui futuri sunt post nos usque ad Jincm seculi. | Tota enim ecc/esia conslans ex omnibus fidelibus, quia fideles | omnes membra sun/ Chris/i, habet i/lud caput posilum in celis, quod gubernat corpus suum ; quia ticet separatur visione,ta?nen | nectitur caritate. | Fracti sunt rami ut ego inserar. Bene : propter incredu/ilakm fracti sunt rami; tu autem fide stas : no/i allum sapere, sed lime. Si enim Deus na/uratibus ramis non peperci/, ne forle nec /ibi parcal. Videergo bonitalem | et severitatem
```

---

## Chunk 44-f: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-44-f.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-44-f
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "414.15–418.24"
divisions: "cap. 44 (heading 'XLIV.' at 394.0); part 6 of 12, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1176 words; 1141 confirmed by Fordham or the vote; 23 runs stood by rule (both witnesses garbled); 12 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n453–n457 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 44, part 6: [TITLE]

## ¶1 · 414.15–415.10

> [p. 414] Istam ergo sentenciam de quidditate ecclesie oportet fidelem cognoscere, si velit cognoscere supradictum articulum; et tunc cognoscet quod, licet necesse sit pro toto tempore peregrinacionis aliquem fidelem esse ecclesiam, non tamen hunc vel illum nisi servaverit legem Christi. Unde Rom. xi. 19–22 apostolus alloquitur Romanos circa dignitatem huiusmodi contendentes: Dicis, inquit, Fracti sunt rami ut ego inserar. Bene: propter incredulitatem fracti sunt rami; tu autem fide stas: noli altum sapere, sed time. Si enim Deus naturalibus ramis non pepercit, ne forte nec tibi parcat. Vide ergo bonitatem et severitatem Dei. Ecce prima opinio dicencium quod non sequitur, Summus sacerdos Veteris Testamenti depositus est pro sua prevaricacione, ergo per idem summus sacerdos Romane ecclesie deponi poterit et dampnari; ‘quia illi fracti sunt ut Romani pontifices finaliter inserantur; ideo non [p. 415] superest quibus aliis Romanum pontificium devolvatur:’ unde do conclusionem sed nego consequenciam ut blasphemam. Ideo, quicunque es, Romanus pontifex, cognosce fragilitatem tuam et time, ne et tu a fide devies; quia idem est Deus, utriusque Testamenti, qui, i Reg. ii. 30, dicit Heli summo sacerdoti, Loquens locutus sum ut domus tua et domus patris tui ministret in conspectu meo usque in sempiternum. Nunc autem dicit Dominus, Absit hoc a me; sed quicunque honorificabit me, honorificabo eum; qui autem contempnunt me, erunt ignobiles.

[ENGLISH]

## ¶2 · 415.11–416.4

> [p. 415] Ideo dixi superius xlii. capitulo quod Deus non potest quidquam donare homini nisi sub condicione illud donaverit. Si ergo Deus, qui Exod. xxviii. 43 promisit quod legittimum sempiternum erit Aaron et filiis eius, postea retractavit a naturalibus filiis promissionis officium dignitatis propter negligenciam operis; quomodo non sic faceret Romanis episcopis in illo loco sibi succedentibus? Non enim promisit quod quicunque in isto loco vel officio illo post Petrum successerit, gaudebit dignitate ut sit caput ecclesie; sed si predestinatus fuerit, principaliter influens motum caritatis et sensum Scripture sacre in membris, tunc et non aliter capitaliter presidebit. Consideret ergo quomodo ordinacione imperatorum habet primatum huiusmodi, et non a Deo racione loci sed racione meriti, ut vix potest elici ex Scriptura. Consideret secundo quod a summis sacerdotibus Veteris Testamenti, quibus Deus testimonio Scripture concessit huiusmodi dignitatem, eam abstulit pro peccato; et credat evidencius quod Deus non ponit eum caput ecclesie si eam secundum leges suas non rexerit, nisi forte equivoce. Debet tamen pie supponi de quocunque Romano pontifice quod sit caput particularis ecclesie, et sic precipue debet fieri reverencia et obediencia; nec quod quidquam sentit infideliter, nisi Scriptura sacra et facti sui experiencia doceat evidenter oppositum. Sed non [p. 416] debet sibi applaudi illa blasphemia quod si sit rite electus in Romanum pontificem, tunc est caput universalis ecclesie; vel, posito quod si sit prescitus nominetenus vel putative papa, quod adhuc sit caput huius particularis ecclesie Romane.

[ENGLISH]

## ¶3 · 416.5–416.21

> [p. 416] Ex istis colligitur, si non fallor, quod nulla persona citra Christum est tam autentica ut Scriptura, cum labi potest in heresim. Hic autem obicitur quod per istam evidenciam non crederetur Petro vel Paulo aut alicui ewangeliste vel auctori Scripture, cum ipsi peccare potuerunt, et post missionem Spiritus sancti de facto saltem venialiter peccaverunt. Hic negatur consequencia: credendum est beato Petro et domino pape et cuicunque persone fideli, et eo evidencius, quoad argumentum topicum, quo observat diligencius legem Christi: sed nec Petro nec alicui creature citra Christum debemus ad tantum credere quod ‘si quidquam asserit, ergo verum’; de Deo ergo hoc sequitur. Ideo cum solus ipse sit Scriptura sacra, loquendo proprie, solum Scripture sacre debemus ad tantum credere: cum ergo credimus sentenciam alicuius apostoli tamquam Dei, non sic credimus ut suam, sed ut Dei sentenciam, ad quod credendum Spiritus sanctus evidencia topica inducit Christicolas.

[ENGLISH]

## ¶4 · 416.22–417.4

> [p. 416] Nam ex fide ecclesie supponimus quod apostoli exarrantes legem Christi, habuerunt illam die Pentacostes scriptam inmediate a Spiritu sancto in anima, ut patet Act. ii. 4 et Ioh. iii. 34. Ex probabili eciam evidencia supponimus quod idem apostoli eandem legis veritatem quam a Spiritu sancto didicerant, conscripserunt, et ipsa exarata est in codicibus nostris: in cuius evidenciam dicti auctores fecerunt multa miracula per promulgacionem et observanciam huius legis; sed et usque hodie per istam convertuntur ad Dominum, et in fide viventes conficimus sacramenta. Et, quod multum movet, tota lex Christi nec ex contrariis operibus nec ex racionalibus evidenciis usque hodie potuit inpugnari; sed secludendo affeccionem comodi personalis, cuiuscunque vicii, [p. 417] vel falsitatis, solum docet ea que ad mores et cultum Dei pertinent, et fugienda esse quecunque peccata sapiunt; nec ista sufficerent ad fidem gignendam nisi Spiritus sanctus moveat supernaturaliter ad assensum.

[ENGLISH]

## ¶5 · 417.5–417.31

> [p. 417] Opposita autem istorum eveniunt de scriptis episcoporum apostolis succedencium, quoad omnia que dicunt sive sentenciant, et non fundant ea patule ex Scripturis: ideo licet credi debet eis in talibus, tamquam fidelibus, non tamen ultra opinionem que dicit formidinem retrahentem ne quis pro illis in causa martirii exponat inprovide se ad mortem. Econtra vero Scriptura gignit ex opinione fidem mediam inter opinionem et scienciam, pro cuius certitudine Christianus debet provide se exponere ad mortem. In hoc tamen communicant quod Verbum Dei, quod est caput ecclesie, illuminat et movet ad assensum cuiuslibet veritatis quam creatura cognoverit: fideles autem movet forcius infundendo lumen fidei ad credendum suos articulos qui sunt in modo secundo aliqui ex auditu aut alio sensu cum miraculoso instinctu credibiles, ut articuli historici consistentes in facto; et aliqui preter fidem in luce prima sunt demonstrabiles a posteriori vel priori, ut articuli communes supra facta particularia. Sic ergo debet credi ecclesie, de quanto Caput ecclesie influit in doctorem; cuius speculum examinatorium est Scriptura sacra, si in ipsa sit concors sentencia. Sed non sequitur, ‘Credi debet ecclesie, ergo episcopo vel collegio talis loci:’ verumtamen inter ecclesias iam militantes nos occidui debemus precipue credere Romano pontifici cum suo collegio, si facta nomini sui officii conpensantes nichil edocent vel precipiunt, nisi quod elliciunt ex racionibus Scripturarum. Nam quidquid aliud edixerint et specialiter sapiens fastum vel avariciam est suspectum.

[ENGLISH]

## ¶6 · 417.32–418.24

> [p. 417] Quod si curiosus secundo obiciat quod ‘beatus Petrus et quilibet scriba Scripture errasse potuit: unde nobis evidencia quod non erravit in scribendo istam sentenciam, quam vocamus [p. 418] Scripturam sacram? vel unde evidencia quod illa est ‘Scriptura sacra quam apostolus scripsit?’ Patet ex dictis quod oportet ex fide infusa capere quod beatus Petrus et quilibet alius scriba Scripture fuit in scribendo divinitus inspiratus, et per consequens non est conpossibile Scripturam istam a veritate deficere; quin eciam quod nostri correcti codices habent eandem sentenciam: et ex illa fide ecclesie assurgimus ad fidem ac communionem. Unde si beatus Petrus vel alius scriba errasset in scribendo falsos caracteres, tunc non scripsisset Scripturam sacram, quia non sentenciam divinitus inspiratam; cuius tamen oppositum debemus credere de qualibet parte Scripture, quod soli illi non potest error illi accidere. Et longa ac lata est differencia quare non debemus tantum credere scripture posteriorum pontificum: debemus tamen illis credere probabili evidencia capta ex sanctitate vite, ex fulcimento racionis vel Scripture; quod si sit plana Scripture sentencia, tunc debemus illis credere, non ut illis sed ut organis Scripturarum. Et quia multi pseudoapostoli possunt fingere se seminare scripturas et in hoc manifeste deficere, ideo in huiusmodi iudicio sumus plurimum excecati. Est tamen michi pro regula quod si sentencia cuiuscunque prepositi non sapit vitam aut mores Domini nostri Iesu Christi, sed discrepat, tunc sit pseudosentencia, ut sunt sentencie sapientes fastum vel avariciam.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 414: *noli altum* (print = bt) [SUB]
  - 414: *time.* (print = bt) [SUB]
  - 414: *tibi parcat. Vide ergo bonitatem* (print = bt) [SUB]
  - 415: *locutus* (print = bt) [SUB]
  - 415: *in* (print = bt) [SUB]
  - 415: *me;* (print = bt) [SUB]
  - 415: *Si* (print = bt) [BT-ONLY]
  - 416: *Petro* (print = bt) [SUB]
  - 416: *sed* (print = bt) [SUB]
  - 417: *si* (print = bt) [BT-ONLY]
  - 418: *quod* (print = bt) [BT-ONLY]
  - 418: *a* (print = bt) [BT-ONLY]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 414:
2. Ivi. : cod. 26. 3. Hosse : cod. esse. 5. ista : Aug. Uta. g. ornnesl
2da manu. 2.%,/racti e corr. 2dae manus in margine apposita.
2. August. Enarr. in Psalm. Ivi. 1 ; vol. iv. 530 c, D: cf. in Psalm.
lviii. (i.) 5, pp. 559 G, 560 A ; lxii. 2, p. 607 c, D.
12. Decret. 11. xxiv. 1, vol. i. 966-982 passim.

p. 415:
1. />oftli/iciitm : cod. pontificum. 13. xxxviii.: cod. 24. 26. quibus;

p. 416:
1. applaudi: cod. aplaudi, 3. prescitus: cod. presitus. 8. crederetur :
codi credetur. 23. dic : cod. diem.

p. 417:
6. Verba quoad otttttia in margine sunt aildita 2da manu. ' 19. historici:

p. 418:
[tesseract, page foot below the text; rough]
not by virtue o!
6. quin: cod. quam. 23. sit: cod. sunt. 26. iurisdiccionis : cod. turtsdicionis.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 414: Credo sanctam ecc/esiam ca/ho/icam. [134.C | Christus capu/ esl et corpus, quod bcne vos nosse non dubito. Caput | au ? em es ^ l P se Salvalor : corpus autem eius est ecclesia ; non isla aut isla, sed lolo orbe diffusa ; nec ea que nunc est in hominibus | qui presen/tm vitam agunt; sed ad eam pertinent hii quifuerunt ante nos et hii qui futuri sunt post nos usque ad Jincm seculi. | Tota enim ecc/esia conslans ex omnibus fidelibus, quia fideles | omnes membra sun/ Chris/i, habet i/lud caput posilum in celis, quod gubernat corpus suum ; quia ticet separatur visione,ta?nen | nectitur caritate. | Fracti sunt rami ut ego inserar. Bene : propter incredu/ilakm fracti sunt rami; tu autem fide stas : no/i allum sapere, sed lime. Si enim Deus na/uratibus ramis non peperci/, ne forle nec /ibi parcal. Videergo bonitalem | et severitatem
p. 415: Loquens loculus sum ut domus tua et domus patris tuiministret in conspectu meo usque iti sempiternum. Nunc autem dicit Dominus, Absit hoc a ?ne ; sed quicunque honorificabil me, honorificabo eum ; qui autem contempnunt me, erunt | legittimum sempiternum erit Aaron et filiis eius,
p. 416: of Objectwtis: • i r
p. 418: suni. 26. iurisdiccwnis:
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **44-c** (pp. 402–406): p. 402 *istis tercio sequitur quod omnis homo debet esse theologus*; p. 402 *omnis debet esse Christianus; quod*; p. 402 *nisi legem mandatorum Dei cognoverit; sequitur quod omnis homo debet cognoscere *; p. 403 *Quicunque*; p. 403 *primo*; p. 403 *et*; p. 403 *filiis*; p. 403 *sedens*; p. 403 *et ambulans*; p. 403 *itinere,*; p. 403 *et*; p. 403 *theologus,*; p. 403 *quacunque*; p. 404 *noster illuminat omnem hominem venientem in hunc mundum, inprimendo primo omnium*; p. 405 *habere;*; p. 405 *hoc quod Christianus debet omnia credere, ut patet*; p. 405 *Cor. xiii. 7 de condicionibus caritatis. Aliter*; p. 405 *quod timentibus*; p. 405 *omnia cooperantur*; p. 405 *bonum (Rom.*; p. 405 *28), quod ex ipso et per ipsum et in ipso sunt*; p. 405 *multis scripturis. Ideo sicut de amando naturam nostram specificam,*; p. 405 *singula*; p. 405 *nobis*; p. 406 *Scriptura*; p. 406 *Aliter*; p. 406 *ut*; p. 406 *psalmista in*; p. 406 *iniquitatem*; p. 406 *de heresibus*; p. 406 *est valde*; p. 406 *aliquis*; p. 406 *Christi, sicut omnis veritas*; p. 406 *veritas catholica:*; p. 406 *est lex Dei: sic enim lex peccati*; p. 406 *mentis*; p. 406 *vii. 23)*
- **44-d** (pp. 406–410): p. 406 *Scriptura*; p. 406 *Aliter*; p. 406 *ut*; p. 406 *psalmista in*; p. 406 *iniquitatem*; p. 406 *de heresibus*; p. 406 *est valde*; p. 406 *aliquis*; p. 406 *Christi, sicut omnis veritas*; p. 406 *veritas catholica:*; p. 406 *est lex Dei: sic enim lex peccati*; p. 406 *mentis*; p. 406 *vii. 23)*; p. 407 *peccato.*; p. 408 *me scitis*; p. 408 *sic*; p. 408 *simpliciter*; p. 409 *opinioni.*; p. 409 *ewangelio,*; p. 410 *timoremque*; p. 410 *credam:*; p. 410 *veritati,*; p. 410 *intellexisse,*
- **44-e** (pp. 410–414): p. 410 *timoremque*; p. 410 *credam:*; p. 410 *veritati,*; p. 410 *intellexisse,*; p. 411 *ex natura*; p. 411 *ecclesia*; p. 411 *probaverit,*; p. 412 *quia*; p. 412 *sit prescita*; p. 412 *in*; p. 412 *quod in*; p. 412 *Omnes, Nicholaus*; p. 412 *privilegium,*; p. 412 *in*; p. 412 *pertinaciter*; p. 412 *hereticum catholico*; p. 412 *xxiv.,*; p. 412 *heresim.*; p. 412 *enim*; p. 412 *Scripturam*; p. 412 *Augustinus,*; p. 412 *synagoga*; p. 413 *aliter*; p. 414 *ecclesiam catholicam.*; p. 414 *Totus*; p. 414 *caput est*; p. 414 *bene*; p. 414 *ista*; p. 414 *ista,*; p. 414 *toto*; p. 414 *presentem*; p. 414 *qui fuerunt*; p. 414 *finem*; p. 414 *ecclesia constans*; p. 414 *sunt Christi,*; p. 414 *illud*; p. 414 *positum*; p. 414 *licet*; p. 414 *tamen*; p. 414 *incredulitatem*; p. 414 *naturalibus*; p. 414 *pepercit,*; p. 414 *forte*; p. 414 *pro*
- **44-f** (pp. 414–418): p. 414 *ecclesiam catholicam.*; p. 414 *Totus*; p. 414 *caput est*; p. 414 *bene*; p. 414 *ista*; p. 414 *ista,*; p. 414 *toto*; p. 414 *presentem*; p. 414 *qui fuerunt*; p. 414 *finem*; p. 414 *ecclesia constans*; p. 414 *sunt Christi,*; p. 414 *illud*; p. 414 *positum*; p. 414 *licet*; p. 414 *tamen*; p. 414 *incredulitatem*; p. 414 *naturalibus*; p. 414 *pepercit,*; p. 414 *forte*; p. 414 *pro*; p. 415 *i*; p. 415 *honorificabit*; p. 415 *fuerit,*; p. 415 *meriti,*; p. 415 *elici*; p. 415 *Scriptura.*; p. 415 *Veteris*; p. 415 *et*; p. 416 *heresim.*; p. 416 *diligencius*; p. 416 *Christi:*; p. 416 *alicui*; p. 416 *Christum*; p. 417 *errasse*; p. 417 *vocamus*; p. 418 *scripsisset Scripturam*; p. 418 *divinitus inspiratam;*; p. 418 *Et*; p. 418 *alius apostolus;*; p. 418 *auctoritatis*; p. 418 *suum*; p. 418 *scribendo;*; p. 418 *auctoritatis*; p. 418 *donum Spiritus*; p. 418 *intelectus; in*


## Poole's textual readings: read them from the plate strips
The apparatus text given above for each page is the scans' OCR. It keeps Poole's English commentary but has
LOST most of his small-type Latin readings block (the first lines under the text: "10. pro conversionis
suspicor conversi", "22. xxxvii.: cod. 3a", "4. non 2da manu additum"), so "(none)" or a commentary-only
apparatus above does NOT mean there are no readings. For EVERY page of your chunks, read the strip
`text/civ-dom-1/readings_strips/pNNN.jpg` (NNN = page, three digits; one Read per page): it starts just
under the page's last line of Latin. The strip decides; apply the card's apparatus rules to what it shows (a
reading that changes the sense gets a T note; 2da manu per the card). If the block runs off the strip's foot,
open the full plate `text/civ-dom-1/raw/leaves/nLLLL.jpg` (LLLL = page + 39, four digits).
