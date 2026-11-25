# Translation brief: civ-dom-1 43-d–43-g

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
5. Run `cd /Users/wilsonpruitt/wyclif && .venv/bin/python scripts/w3/lint.py chunks/civ-dom-1/wyc-civ-dom-1-43-d.md chunks/civ-dom-1/wyc-civ-dom-1-43-e.md chunks/civ-dom-1/wyc-civ-dom-1-43-f.md chunks/civ-dom-1/wyc-civ-dom-1-43-g.md` once and fix what it reports.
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

## Glossary (the 831 rows these chunks use; the full file is GLOSSARY.md)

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
| infidelis | unbeliever; with a dative, faithless (to) | Two senses by construction. Pairs with *infidelitas*, unbelief. Ruled 2026-09-28 (10 sites). |
| apocrifa; apocrifus | apocrypha; apocryphal | Wyclif applies it to the saints' chronicles as well as to books outside the canon. Ruled 2026-09-28 (6 sites). |
| sacerdotes vulgares | common priests | The adjective; kept apart from *vulgares*, "the common people". Ruled 2026-09-28 (2 sites). |
| Christicole | worshippers of Christ | Ruled 2026-09-28. |
| caritas | charity | ⛔ Never "love". *Amor* and *dilectio* → "love". The argument often turns on charity as the Holy Spirit (Lombard, *Sent.* I d.17). |
| suffragia | suffrages | The prayers and good works shared out by the church or an order. Ruled 2026-09-28 (11 sites). |
| suffragari | to aid by intercession | The verb of *suffragia*. Ruled 2026-09-28 (2 sites). Where privileges or law, not prayers, do the aiding: "to aid" (*Eccl.* 241.1; cf. *suffragium* "aid"), 2026-10-02. |
| litere fraternitatum | letters of fraternity | Friars' letters admitting a benefactor to the order's suffrages. Ruled 2026-09-28 (4 sites). |
| canonizare | canonize | The same English whether pope or scripture canonizes (*Dial.* 20.31, 21.1). Ruled 2026-09-28 (6 sites). |
| capitaneus | captain | Kept apart from *caput* "head": Wyclif grants the pope captaincy and denies him headship. Ruled 2026-10-01 (*Eccl.* 17.13, 19.21–24, 22.8). |
| matrix ecclesia | mother church | The local mother church (cathedral or metropolitan); a **C** note at the first occurrence in each chunk, to keep it apart from the church as *mater nostra*. Ruled 2026-10-01 (*Eccl.* 23.12). |
| universitas fidelium | the whole body of the faithful | Ruled 2026-10-02 (*Eccl.* 37.13). |
| obedienciarius | one who obeys | Non-classical agent noun: the subject bound to obey (not the monastic officer). Ruled 2026-10-02 (*Eccl.* 39.3). |
| caput | head | The card's key ruling, now a row: Christ alone is head of the church; kept apart from *capitaneus* "captain". Ruled 2026-10-02. |
| speculator | watchman | The bishop as watchman (Ezek. 3:17). Ruled 2026-10-02 (*Eccl.* 55.16). |
| ecclesiastici | CONTEXTUAL: clergy / those who belong to the church | Usually the clergy; where Wyclif means every member of the church (*Eccl.* 81.4) render "those who belong to the church" and write a **C** note. Ruled 2026-10-02. |
| prepositura | office of superior | The abstract beside *prepositi*. Ruled 2026-10-02 (95.3). |
| filii imitacionis | sons of imitation | Children of Abraham by imitating him, not by flesh. Ruled 2026-10-02 (89.27, 90.7). |
| forisfacere | commit forfeiture | Ruled 2026-10-02 (152.13). |
| ecclesia laycalis / secularis | the lay church / the secular church | Ruled 2026-10-02 (154.15, 156.3). |
| privilegium / privilegiare / privilegiacio | privilege / to privilege / privileging | The key term of *Eccl.* 8–9. Ruled 2026-10-02. |
| membrum | member | The card's key ruling, now a row (with *caput*). Ruled 2026-10-02. |
| sacramentum (the Eucharist); sacramentum altaris | sacrament; the sacrament of the altar | The plain sense, against the Augustinian row (*Incarn.*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.3, 3.30). |
| hostia; hostia consecrata | host; consecrated host | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.11, 1.22). |
| corpus Christi / corpus Domini | the body of Christ / the body of the Lord | Kept apart as the Latin alternates them. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.6, 1.10). |
| cultores accidencium / signorum | worshippers of accidents / of signs | Wyclif's name for the defenders of the accident without a subject. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 6.15, prol-c 10.2). |
| cognacio (Christi cum membris) | kinship | With those who do the Father's will (Matt 12:50; 314.21–22). Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c 10.11). |
| pontifex (a Christian bishop, unqualified) | pontiff | As the Old Testament row; where the referent (a bishop) matters, an R note. *pontifices ydolorum* "pontiffs of idols". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 01-a 14.29, 15.17). |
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
| divinitus | divinely | The pair of *humanitus* "humanly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.19). |
| accepcio personarum | respect of persons | The Douay phrase. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 92.15). |
| dies artificialis | the artificial day | Sunrise to sunset, against the natural day. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 95.2). |
| consecracio | consecration | The noun of *consecrare*; see *confeccio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 99–100). |
| curia Avinonica | the Avignon curia | Beside *curia romana*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 107). |
| verba sacramentalia conversiva | sacramental words that convert | The *moderni*'s words of consecration as effecting conversion. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 121.1). |
| transaccidencia | transaccidents | In the *transaccidentacio* series. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 145.4). |
| corpus dominicum | the Lord's body | Kept apart from *corpus Domini* "the body of the Lord" and *corpus Christi*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 158.31, 165.3). |
| in circulo (of the host) | in a round | The round form of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.17). |
| nominacio (baptismatis) | naming (of our baptism) | Wyclif's figure for the name the faithful bear. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 172.21). |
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
| magnates | magnates | Ruled 2026-09-28. |
| capitalis dominus; tenere de | chief lord; to hold of | Feudal tenure language, kept literal: the lords "hold of Christ as chief lord". Pilot (Dialogus 2.19). |
| ius | right / law | ⚠ Two senses (subjective right vs. body of law). The chunk's note picks one wherever it matters. |
| lex dei / lex Christi / lex evangelica | God's law / the law of Christ / the gospel law | |
| deitas / divinitas | the Godhead / divinity | Kept distinct; B reads *divinitatis* at *Dial.* 2.13. |
| potencia regulata racione | power regulated by reason | Pilot. |
| manus mortua | the dead hand | Mortmain; kept literal because Truth's pun turns on it (*Dial.* 60.18, 61.14–17). Ruled 2026-09-28 (coordinator, delegated) (3 sites). |
| affeccio proprietaria | proprietary affection | Ruled 2026-09-28 (coordinator, delegated). |
| decime; pars decima | tithes; the tenth part | |
| temporalia | temporal goods | |
| prelatus | prelate | |
| curatus | curate | In the old sense: a priest with the cure of souls. Note at first occurrence per work. |
| sacerdos / presbiter | priest / presbyter | ⚠ Kept distinct: Wyclif's argument on orders needs the difference visible. |
| clerus; clericus | the clergy; cleric | |
| temporales domini | temporal lords | Kept apart from *mundani domini*, worldly lords. Ruled 2026-09-28 (coordinator, delegated) (22 sites). |
| brachium seculare | the secular arm | Ruled 2026-09-28 (coordinator, delegated) (7 sites). |
| milicia; milites | knighthood; knights | The second estate; Pollard's word. Ruled 2026-09-28 (coordinator, delegated). *Milites Christi / antichristi* (the Pauline figure, 2 Tim. 2:3 DR "good soldier of Christ Jesus") → "soldiers"; the estate stays "knights". Ruled 2026-09-29 (coordinator, delegated, close-out). |
| laboratores | labourers | The third estate. Ruled 2026-09-28 (coordinator, delegated). |
| prepositi | superiors | Heads of houses; kept apart from *prelatus*. Ruled 2026-09-28 (coordinator, delegated). |
| ius patronatus | right of patronage | Ruled 2026-09-28 (coordinator, delegated). |
| prescripcio | prescription | The legal title by long use. Ruled 2026-09-28 (coordinator, delegated). |
| sacramentalia | sacramentals | Ruled 2026-09-28 (coordinator, delegated). |
| secularitas | worldliness | Kept apart from *secularis*, a secular. Ruled 2026-09-28 (coordinator, delegated). |
| beneficium ecclesiasticum | ecclesiastical benefice | Ruled 2026-09-28 (coordinator, delegated). |
| procurator; procuratrix | proctor | Pollard's word. Ruled 2026-09-28 (coordinator, delegated). |
| legalitas | legal standing | Ruled 2026-09-28 (coordinator, delegated). |
| commutacio; commutare | exchange; to exchange | The argument on true and false trade turns on it (*Dial.* cap. 33). Ruled 2026-09-28 (coordinator, delegated) (8 sites). |
| secularis (noun) | a secular | English keeps Latin's range (secular cleric or layman); a C note where the referent matters. Ruled 2026-09-28 (coordinator, delegated) (80 sites, *secular-*). |
| censura | censure | Ruled 2026-09-28 (coordinator, delegated) (4 sites). |
| citare; citacio | to cite; citation | Summons to a church court. Ruled 2026-09-28 (coordinator, delegated) (12 sites). |
| suspendere; suspencio | to suspend; suspension | Note the pun on hanging where live (*Dial.* 57.10–16). Ruled 2026-09-28 (coordinator, delegated). |
| prelatus / sacerdos cesarius | caesarean prelate / priest | Extends *clerus cesareus*. Ruled 2026-09-28 (22 sites, *cesar-*). |
| papa | pope | Ruled 2026-09-28 (34 sites). |
| indulgencie | indulgences | Ruled 2026-09-28 (7 sites). |
| episcopus; dominus episcopus | bishop; the lord bishop | *Dominis episcopis* → "the lord bishops". The courtesy is his, possibly barbed; don't sharpen it. Pilot. |
| religio privata; secta | private religion; sect | His name for the religious orders. Keep "sect". |
| religiosi | the religious | Members of the orders. Ruled 2026-09-28 (8 sites). |
| doctrina | doctrine | Kept apart from *sentencia*, teaching. Ruled 2026-09-28 (12 sites). |
| possessionati | the possessioners | Endowed religious. |
| protestacio; protestari | declaration; to declare solemnly | ⭐ The submission formula ("if anyone can teach me this is contrary to scripture or reason, I will humbly retract"). Penn and Lahey both inverted it (T. pp. 369, 378). Render it as a retraction offer, never as defiance. Also of Berengar's sworn confession (*Euch.* 197.4, coordinator 2026-11-07). |
| lex gracie | the law of grace | The new law, opposed to *lex vetus*. Ruled 2026-09-28 (*Dial.* 10.3; 7 sites). |
| curia romana | the Roman curia | Ruled 2026-09-28 (*Dial.* 7.8; 5 sites). |
| heretica pravitas | heretical depravity | The heresy courts' formula; keep it recognisable. Ruled 2026-09-28 (*Dial.* 7.5, 7.8). |
| habitudo | CONTEXTUAL: condition / respect | "Condition": a person's present state, set against predestination (Richard of St Victor). *Habitudo ad*: "condition toward", a relation (180). Ruled 2026-10-02 (*Eccl.* 72.24). "Respect": the logical relation under which a predicate holds (*posiciones secundum habitudinem*), with a **C** note; ruled 2026-10-22 (Wilson; *Incarn.* 4.16). |
| humidum radicale / fluens | radical / flowing moisture | The physicians' terms. Ruled 2026-10-02 (75.19). |
| de virtute sermonis | in the proper sense of the words | Wyclif's recurring formula for the literal force of an expression. Ruled 2026-10-02 (*Eccl.* 115.6, 115.8). |
| gracia preveniens / comitans / concomitans / consumans | prevenient / accompanying / concomitant / consummating grace | Ruled 2026-10-02 (06-g). |
| contribules | countrymen | Lev. 25:17 (DR). Ruled 2026-10-02 (208.2, 214.20, 214.27). |
| privilegiandus | the one to be privileged | Ruled 2026-10-02 (*Eccl.* 12). |
| elemosina temporalis / perpetua | temporary alms / perpetual alms | "Temporary" keeps it apart from *temporalia*; *perpetua* answers to frankalmoign. Where the sense is alms *paid in* temporal goods (as 335.11), "alms in temporal goods", with a C note. Ruled 2026-10-02 (*Eccl.* 13, 15). |
| autenticus / autenticacio | authentic / authentication | The key term of *Eccl.* 13. Ruled 2026-10-02. |
| leges ecclesie | the laws of the church | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.20, 1.23). |
| decretum; decreta | decree; the decrees | Gratian (*in decretis*). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.14, 3.24). |
| iusticia / iniusticia | justice / injustice | ⛔ Never "righteousness". One word for what Wyclif holds as one: the virtue, the state of grace, and the title to a thing (*iusticiam simpliciter ad donum Dei*, 1.15). A **C** note where the sense leans to title (*iusticia ad* + object) or to the judicial order. DR's "justice" in scripture agrees. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| iuste / iniuste | justly / unjustly | ⛔ Not "rightly" (keep "rightly" for *recte*). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| prestare / prestarius | lend / borrower | In the *dare / donare / prestare* argument (ch. 2) God lends to the unjust as to a borrower who must give account. Elsewhere, of an abstract object (*prestat assumptum*, *prestare substanciam*), by sense: grant, provide, afford. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 1, proposed by the translator). |
| traditor | traitor | One who betrays his lord (*Civ. dom.* I ch. 4). Kept apart from *proditor* (the betrayer, Judas). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| iuste moraliter / iuste naturaliter | justly, morally / justly, naturally | The two adverbs are never merged; nor with *iuste simpliciter* (justly, simply) or *civiliter* (civilly). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| possidere / possessio | possess / possession | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 2, proposed by the translator). |
| simulacrum | idol | The argument closes on 1 John 5:21 *a simulacris*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| prescius | foreknowing | Kept apart from *prescitus*, the foreknown. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| vendicacio | claim | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| conquestus | conquest | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 3, proposed by the translator). |
| esse existere | existing-being | Kept apart from *esse intelligibile* (intelligible being) and *esse possibile*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 4, proposed by the translator). |
| liberi tenentes | free tenants | The feudal tenure figure; pairs with *forisfactura* (forfeiture). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 5, proposed by the translator). |
| minister / ministrare / ministerium | minister / minister (to) / ministry | Mark 10:43, Matt 20:28 (Douay). Kept apart from *servire* (serve). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regimentum / regimen | governance / rule | *ewangelice regimentum* against *regimen corporale*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| regulus | kinglet | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 6, proposed by the translator). |
| amicicia / inimicicia | friendship / enmity | One word each; never "love" or "amity". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| communicacio / communicare / communicabile (*Civ. dom.*) | sharing / share / shareable | The community of goods. Not "communicate" (the *communicacio ydiomatum* row keeps that). Set against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| communia / bona communia | common [things] / common goods | The thesis *omnia debent esse communia*. Kept apart from *res communes* (the realist universal). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| proprietas (*Civ. dom.*) | ownership | Set against *communicacio* and *communia*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| contemplativi / activi | contemplatives / actives | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| superlucrari | gain over and above | Matt 25:20. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| servitor / ministrator | server / one who ministers | Kept apart from *servus* and *minister*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| disiunctim / divisim | disjunctly / dividedly | *a disiunctis ad coniuncta*: from disjoined to conjoined. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| nomina transcendencia | transcendent names | Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| procuracio | stewardship | The clergy's holding of goods for the poor, against *proprietas*. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 7, proposed by the translator). |
| vindicare / vindicta / vindicativus | avenge / vengeance / of vengeance | Kept apart from *vendicacio* (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
| iniuria / iniuriari / iniurians | wrong / to wrong / the wrongdoer | A wrong to God and creature by sin; not "injury" or "insult". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 8, proposed by the translator). |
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
| custodia (civilis) | custody | one of the three ends of civil law and the ground of ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum / canonicum / civile / humanum | divine / canon / civil / human law | the division of ch. 18; only ius has a row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| ius divinum creatum | created divine law | against the law eternal in God. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| lex caritatis | the law of charity | recurring; no row yet. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| architectorius (potestas) | architectonic (power) | Poole suspects autocraticam. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| artes subalternate / subministrare | subalternate arts / subminister | Grosseteste's hierarchy of arts. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| curatores animarum | curators of souls | beside prepositi animarum (rendered with the prepositi row, superiors of souls). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
| civiliter / ewangelice | civilly / evangelically | mode adverbs of the thesis without rows; naturaliter has one. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 9, proposed by the translator). |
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
| de inesse | as a matter of fact | The assertoric (non-modal) proposition. Ruled 2026-10-02 (31.22). |
| sillogismus expositorius / expositorie | expository syllogism / expositorily | A syllogism with a singular middle term. Ruled 2026-10-02 (28.13, 31.11). |
| influxus / influere | inflow / flow in | The head's inflow of grace into the members; not "influence" (which renders *influencia*). Ruled 2026-10-02 (33–34). |
| citra Christum | short of Christ | As *citra fidem*. Ruled 2026-10-02 (45.8). |
| glosa | gloss | The noun beside *glosare*. Ruled 2026-10-02 (52.10). |
| vocatus (*vocata bona, vocata ecclesia*) | so-called | Ruled 2026-10-02 (55.6, 62.7). |
| libertas arbitrii | freedom of choice | Beside *liberum arbitrium*. Ruled 2026-10-02 (60.18). |
| capitaliter | as head (as chief lord) | Ruled 2026-10-02 (64.33, 76.9). Of a crown worn on the head (Apoc. 12:1, *Pot. pape* 143.20): "at her head", with a C note (2026-10-08). |
| participium | participation | Not the grammatical participle, except where Wyclif is doing grammar (*Pot. pape* 21.24 *participium neutrum*, G note). Ruled 2026-10-02 (85.6). |
| suffragium sensus | aid of sense | As *suffragium* "aid"; not the church's *suffragia*. Ruled 2026-10-02 (97.22). |
| dulia / latria | dulia / latria | Kept as the theologians' terms, glossed once per chunk. Ruled 2026-10-02 (95.17). |
| conclusio | conclusion | The disputation formula (card). Ruled 2026-10-02. |
| capitari / capitatus | to be headed / headed | The verb beside *capitas*. Ruled 2026-10-02 (116.21, 117.2–3). |
| suffragium (*legis, privilegii*) | aid | As *suffragium* "aid" (01-a) and *suffragium sensus*. Ruled 2026-10-02 (149.29, 152.8). |
| minoritas | lesser standing | Beside *maioritas* "greatness". Ruled 2026-10-02 (172.22). |
| mundialitas / secularitas | mundanity / worldliness | Kept apart. Ruled 2026-10-02 (*Eccl.* 9). |
| compossibilis | compossible | Ruled 2026-10-02 (271.13). |
| satispassio | satispassion | Set against *satisfaccio*. Ruled 2026-10-02 (270.11). |
| humanitas | the humanity | The nature the Word assumed, body and soul; with the article (*humanitas sit Christus*, "the humanity is Christ"). Not "the human nature", which is *natura humana*. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| assumere / assumpcio (*naturam*) | assume / assumption | Of the nature, as in the fathers. ⚠ Kept apart from the logician's *assumptum* "the assumption" (above): C note where the logical sense occurs. Ruled 2026-10-22 (Wilson; *Incarn.* prol, 1). |
| triduum (*in triduo*) | the three days | Death to resurrection, body in the tomb (Lombard, *Sent.* III d. 22). Ruled 2026-10-22 (Wilson; *Incarn.* prol). |
| Verbum | the Word | Pronoun **"he"** (as Douay–Rheims John 1:3, "by him"), never "it", though the Latin is neuter; so also *Sapiencia* where Wisdom is the Word in person (*Incarn.* 7, coordinator). Ruled 2026-10-22 (Wilson; *Incarn.* prol 2.3–4). |
| homo assumptus | the assumed man | A term of art (the Lombard's first opinion, *Sent.* III d. 6); keep "assumed" before "man", never "the man assumed". With the agent expressed (*homo assumptus a Verbo*) "the man assumed by the Word", which cannot be misread (coordinator, 2026-10-22). Ruled 2026-10-22 (Wilson; *Incarn.* 5.15). |
| secundum quod (reduplicative) | insofar as | ⛔ Never "in that" (heard as "because", which inverts the logic). Ruled 2026-10-22 (Wilson; *Incarn.* 5.29–6.24). |
| secundum deitatem / secundum humanitatem | as to the Godhead / as to the humanity | The rule of reduplication; keep it in Wyclif's place in the sentence. ⛔ Never supply "as God / as man" where the Latin has bare apposition (*ipse Deus*) or bare predication. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| natura | nature | Ruled 2026-10-22 (Wilson; *Incarn.* 3.4). |
| persona | person | Ruled 2026-10-22 (Wilson; *Incarn.* 4.14). |
| creatura / creator / creatus | creature / creator / created | ⛔ Never "creation" for the created thing. Ruled 2026-10-22 (Wilson; *Incarn.* 1). |
| posicio / proposicio / predicacio | position / proposition / predication | Kept apart: the apparatus shows the three trading places (*Incarn.* 4.15). Ruled 2026-10-22 (Wilson). |
| verificari (de) | be true (of) | The logicians' sense; not "verified" (modern "checked"). Ruled 2026-10-22 (Wilson; *Incarn.* 7.6). |
| sacramentum (of the incarnation, of creation) | sacrament | The Augustinian sense, "mystery" (1 Tim. 3:16): G note at the first occurrence in the chunk. Kept apart from *misterium*. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.8). |
| sancti | the saints | The fathers. Ruled 2026-10-22 (Wilson; *Incarn.* prol 1.15). |
| probabiles doctores | reputable doctors | *Probabilis*: worthy of credence (cf. *probabiliter*). Ruled 2026-10-22 (Wilson; *Incarn.* 7.1) as "approved doctors"; changed the same day (coordinator) to free "approved" for *approbati*. |
| Sermo (beside *Verbum*) | Speech | The divine title, capitalised; *Verbum* stays "the Word". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 16–17). |
| sophistice | sophistically | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 15). |
| de vi vocis / de vi sermonis | by the force of the words | Kept apart from *de virtute sermonis* "in the proper sense of the words". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20, 28). |
| natura specifica | the nature of the species | After *ydemptitas specifica*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 20). |
| protervus | obstinate | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21). |
| nedum | not only | "Let alone" where the sense is a fortiori. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 21, 24). |
| materia prima | prime matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| gracia unionis | the grace of union | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 25). |
| minoracio | lowering | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26). |
| humiliacio | humbling | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 26–28). |
| immediate | without intermediary | The scholastic sense, ⛔ not "at once". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 30.30). |
| humanitus | humanly | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* passim). |
| suppositum | supposit | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 34.24). |
| in quantum (reduplicative) | insofar as | As *secundum quod*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37.9). |
| universitas creaturarum | the totality of creatures | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 37). |
| pars qualitativa | qualitative part | Body or soul as the parts that make up a man by kind; set against *pars quantitativa*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 43.5). |
| pars discretiva | discrete part | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 46.9). |
| in effectu | in actual fact | As against in potency or in name; ⛔ not "in effect" (modern "virtually"). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 47.10). |
| animare | animate | The argument turns on it (45.30–46.4). Ruled 2026-10-22 (coordinator, delegated). |
| communicacio ydiomatum | communication of idioms | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.1). |
| predicacio actualis / aptitudinalis / habitudinalis / mixtim | actual / aptitudinal / habitudinal / mixed predication | *Habitudinalis* is its own term (the four MSS at 49.6), not under *habitudo*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.5–16). |
| Doctor Subtilis | the Subtle Doctor | Scotus. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 49.24). |
| convertibilis / converti | convertible / be convertible | Of terms. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 52.29). |
| previe requisitum | required beforehand | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 53.25). |
| forma totalitatis | form of totality | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 50.7). |
| quantus | quantified | The adjective beside *quantitas*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.22). |
| suppositacio | suppositation | Kept apart from *supposicio* "supposition". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.31). |
| construccio synecdochica | synecdochic construction | Beside *synecdochica locucio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.5). |
| carneus / carnalis | fleshy / carnal | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 56.21). |
| passio (against *accio*) | being-acted-on | The category; G note at the first occurrence in a chunk. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 60.13). |
| supposibilis | that can be supposited | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 64.14). |
| dampnificare / dampnificacio | damage / damaging | Kept apart from *dampnum* "loss" and *dampnari* "be damned"; the argument of 65–68 turns on it. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65). |
| peiorare / peioracio | make worse / worsening | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 65–68). |
| per se / per accidens | CONTEXTUAL: of itself / by accident; (spatial) apart, by itself | The spatial sense (a thing set apart, *Euch.* 104.16–17) gets a G note. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 68–72). |
| locus a sufficienti similitudine / a (sufficienti) divisione | the topic from sufficient likeness / from (sufficient) division | As *locus a simili*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| pretericio | being past | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| libere contradictorie | freely, as between contradictories | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 76.15). |
| peccabilis | able to sin | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 5). |
| inconsequens | inconsistency | Kept apart from *inconveniens* (an unfitting conclusion). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 78.23). |
| passionatus | subject to passion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| capitales doctores | the chief doctors | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 83). |
| eiusdem / consimilis / alterius racionis | of the same / like / another kind | The species-sense of *racio*; *racio speciei* "the account of the species" (Aristotle's *logos*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.4, 87.17). |
| principiari | be constituted from principles | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 85.7). |
| accidentatus | subject to accidents | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.4). |
| in recto / in obliquo | in the direct case / in an oblique case | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88.25). |
| illusor | deceiver | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 88). |
| passibilis | passible | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.12). |
| signum / signatum | sign / thing signified | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 91.2–6). |
| conveniencia / convenire (*in*) | agreement / agree | The argument of 90–91 turns on it; not "fittingness" (that is *congruencia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 90). |
| illusivus | deceptive | Beside *illusor*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 92.9). |
| predicacio synecdochica | synecdochic predication | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.27). |
| paranymphus | paranymph | The bridegroom's friend (Gabriel). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 93.3). |
| humidum infantile / radicale | the moisture of infancy / radical moisture | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 94.9). |
| conversari | live one's life (among men) | Beside *conversacio*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 89.25). |
| esse intelligibile | intelligible being | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 99.23). |
| extraneare / extraneacio (supposicionis) | estrange / estrangement (of supposition) | *Affeccio extraneandi* "an affection of estrangement". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 98.16). |
| ministerialiter | ministerially | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 100.17). |
| res racionis | thing of reason | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| universitas creata | the created totality | Beside *universitas creaturarum*. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 106). |
| sermo vocalis | the spoken word | Against *Sermo* "Speech", the divine title. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 113). |
| predicacio secundum essenciam / formalis | predication by essence / formal predication | Wyclif's modes of predication (cf. *predicacio secundum causam*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 115–116). |
| forma substancialis | substantial form | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| concepcio (figure) | conception | The grammatical figure. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitus (of the humanity) | habit | The Lombard's third opinion (*Sent.* III d. 6). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| accidens | accident | The category; *accidit* "befalls". Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 7). |
| habitacio | habitation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 120.14). |
| figura / figuratum | figure / thing figured | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 121.23). |
| incepcio | beginning | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 121.16). |
| conversio (of a proposition) | conversion | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.30). |
| humanitacio | humanation | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 126.12). |
| deduccio | deduction | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 124.21). |
| racio (individual, personal) | account | *Racio individui / persone* "the account of an individual / a person", as *racio speciei*; not "aspect" (the row against *substancia*). Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 8, 129–132). |
| vir (against *homo*) | man (*vir*) | Where Wyclif sets *vir* against *homo*, the Latin in parentheses. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 129.15–26). |
| res secunde intencionis | things of second intention | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 132.25). |
| complexio | complexion | The mixture of qualities. Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137–138). |
| materia proxima / remota | proximate / remote matter | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 137.1). |
| personari | be made a person | Ruled 2026-10-22 (coordinator, delegated; *Incarn.* 134.10). |
| res communis / res communes | the common thing / common things | The realist universal the *moderni* do not conceive (first root of their error). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 144.27). |
| conversio naturarum / confusio naturarum | conversion of the natures / confusion of the natures | Kept apart from *conversio* of a proposition. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 143.9). |
| principiare (active) | be the principle of | Beside the passive *principiari* "be constituted from principles". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 147.4). |
| assumere personale | personal assuming | The infinitive used as a noun; kept apart from *assumpcio personalis* "personal assumption". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 146.33). |
| supposicio simplex / supposicio personalis | simple supposition / personal supposition | Supposition theory. *Simpliciter / personaliter supponere* "stand with simple / personal supposition": NOT the *simpliciter / secundum quid* pair, C note where the two could be confused. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 152.5–12). |
| transsumpcio | transumption | Beside *transsumptive*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 153.28). |
| filiacio | sonship | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 154–155). |
| personalitas | personality | The scholastic term: what makes a person a person, not character. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 155). |
| adextra | outward | Beside *adintra* "within": the works of God toward creatures. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 158.26). |
| aliud / alius | another thing / another one | The neuter against the masculine (*aliud et aliud, non alius et alius*): natures against persons. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 160.1–2). |
| in quid (predicari in quid) | in quid | Kept in Latin (predication of what a thing is, as against *in quale*), glossed at first use in a chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 162.22). |
| suppositari | be supposited | Verb beside *suppositum*, *suppositacio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161). |
| dependencia actualis / potencialis / obediencialis | actual dependence / potential dependence / obediential dependence | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 161.23–162.4). |
| a simili | by likeness | Bare, as an argument form; beside *locus a simili* "the topic from likeness". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 166.16). |
| reduplicativa | reduplicative [proposition] | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.6). |
| racio substancialis | substantial account | As *racio individui* "account". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.21). |
| doctores signorum | the doctors of signs | The logicians who reason from terms, not things. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 170.26). |
| sensibilis (in the definition of animal) | sentient | *Substancia animata sensibilis*: able to sense. Elsewhere the §D row "perceptible" holds; G note at first use. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| suppositalis | of a supposit | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| fruicio | fruition | The enjoyment of God in beatitude. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 177). |
| accidens absolutum | absolute accident | Quantity and quality, against relative accidents. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 176). |
| beatificabilitas | beatifiability | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| passionaliter | as an attribute | Beside *passio* (the proper attribute). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 181). |
| yperdulia | hyperdulia | Beside *dulia / latria*; glossed once per chunk. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 183.13). |
| posicio anime | the laying-down of the soul | John 10:17–18; not the logical *posicio* "position", C note. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 183.3). |
| personare (active) / personacio | make a person / personation | Beside the passive *personari* "be made a person". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 188.16, 188.32). |
| peticio (principii) / petitur | begging [of the question] / is begged | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.23). |
| perfeccio simpliciter | perfection without qualification | After *simpliciter* "without qualification". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.1). |
| perspectivi | the perspectivists | The writers on optics (*perspectiva*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 191.12). |
| transsubstanciacio | transubstantiation | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 186.10). |
| multiplicative | multiplicatively | Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.20). |
| habitudo relativa | relative respect | The "respect" sense of the CONTEXTUAL *habitudo* row. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 193.19). |
| in divinis | among the divine [persons] | Keeps "Godhead" for *deitas*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 196.18). |
| partes proporcionales | proportional parts | The halving division of a continuum. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 194.24). |
| universitas creabilis | the creatable totality | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 199.5). |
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
| congruencia | fittingness | The reasons of fittingness for the Son's incarnation. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 225.6). |
| temperancia (of a complexion) | temperance | The medical balance of qualities; with *complexio*. Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 226.16). |
| signum reduplicatum | the reduplicated sign | The reduplicative word (*secundum quod*, *in quantum*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 230.23). |
| supposicio | supposition | Of a term (supposition theory) or of a premiss laid down (cf. *supponitur* "it is supposed"); the English word serves both, C note where it matters. Kept apart from *suppositacio* "suppositation". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 102.8). |
| lex proximitatis | the law of neighbourhood | The duty to love one's neighbour (*proximus*). Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 101.29). |
| Magister | the Master | Peter Lombard. Ruled 2026-10-22 (Wilson; *Incarn.* 3.24). |
| declarare / ostendere | make clear / show | Kept apart (both in one sentence, prol 2.5–7). Ruled 2026-10-22 (Wilson). |
| sacramentaliter | sacramentally | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| realiter | really | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "actually". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| vere | truly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. ⛔ Never "really" (that is *realiter*). Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| spiritualiter | spiritually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| virtualiter | virtually | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| figurative | figuratively | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sensibiliter | perceptibly | A mode adverb: one word each, never two merged, kept where Wyclif puts it. As *sensibilis* "perceptible". Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| corporaliter | bodily | A mode adverb: one word each, never two merged, kept where Wyclif puts it. Ruled 2026-11-06 (Wilson; *Euch.* prol-a, review b3). |
| sentencia (verborum, scripture) | sense | The meaning of words or a text (*ad sentenciam attendendum*, against the rites, 4.9); kept out of the two-sense row *sentencia*. Ruled 2026-11-06 (Wilson; *Euch.* prol-a 4.9, review b14). |
| predicacio ydemptica / tropica | identical / tropical predication | The treatise's key pair; *tropica* kept apart from *figurative*. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.21). |
| accidens sine subiecto | accident without a subject | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.19). |
| quantitas / qualitas | quantity / quality | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 2.7–8). |
| esse; esse sacramentale | being; sacramental being | The bare *esse* of the modes of being. Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 3.28, 3.30). |
| confeccio | consecration (of the eucharist) | The noun of *conficere*, which already shares "consecrate" with *consecrare*. Where set against *consecracio* (as the verbs at 16.10), "confecting", following Wilson's "confect" (2026-11-07). Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.4). |
| Doctor Communis | the Common Doctor | Thomas; with *Doctor Subtilis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.16). |
| multitudo (of one body) | multitude | Of one body's being many (ch. 8); the plain "multitude" of persons needs no row. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-b 8.4). |
| sensus communis | the common sense | The inner faculty; kept apart from *sensibile commune* "common sensible". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 18.31). |
| laudative; effective | by way of praise; by way of effect | Of blessing God vs. blessing a thing. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 16.24). |
| figurare | figure | Both senses: to prefigure (the lamb figured Christ) and to shape (*figurare Deum nostrum*), which Wyclif plays on; one English word keeps the pun. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-c 10; 21.29). |
| supponere pro | stand for | Supposition; with *supposicio*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 24.27). |
| sensualiter | sensually | Berengar's oath word (*Ego Berengarius*); kept apart from *sensibiliter* "perceptibly". A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 26.1, 30.24). |
| sentire (an opinion: sensit quod) | hold | Of a doctor's or church's opinion; the "perceive" row is the sacrament sensed. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 30.30, 31.18). |
| predicacio figurativa | figurative predication | A synonym of *predicacio tropica*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 35.18). |
| expositorie (of preaching scripture) | by way of exposition | Not the logicians' *expositorie* "expositorily" of the expository syllogism. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 46.4). |
| elicere | elicit | Of an act of will or judgement. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 44.5). |
| illusio | illusion | Kept apart from *decepcio* "deception". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 57.10, 57.24). |
| aliquitas | somethingness | Being a something (*aliquid*). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 60.27). |
| cedere (in) | give way (into) | Of the bread passing into the body. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 58.3, 60.9). |
| informacio; informare | informing; inform | Of a form in its subject; not "information". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.13). |
| accidens predicamentale | accident of the categories | Kept apart from the predicable *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 64.1). |
| revera | in truth | Kept apart from *vere* "truly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 63.4). |
| contiguacio | contiguity | Beside *continuacio* (of bodies) "continuation". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 68.12). |
| veritas predicamentalis | truth of the categories | As *accidens predicamentale* "accident of the categories". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 69.2). |
| esse situale / intencionale / potenciale | situal / intentional / potential being | The modes of the body's being. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 84.8 ff.). |
| sensus (of words) | meaning | Kept apart from *sentencia (verborum)* "sense" (Wilson's row). The bodily *sensus* and *sensus literalis / misticus* stay "sense". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.22, 04-c, 04-d). |
| interpolatus; interpolacio | interrupted; interruption | Of words spoken with pauses. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 89.4, 89.18). |
| quintimembris | fivefold | Cf. *trimembris*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 91.11). |
| insensibiliter | imperceptibly | Beside *insensibilis*; the opposite of *sensibiliter* "perceptibly". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-e). |
| essencialiter | essentially | A mode adverb, one word. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| noticia confusa / distincta | indistinct / distinct knowledge | As *confuse / confusus* "indistinct(ly)". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 04-g). |
| ponderositas; ponderosum | heaviness; heavy | The abstract against the concrete: *hostia est ponderositas sed non est ponderosum*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* prol-a p. 10, 110.24). |
| bonitas naturalis / moralis | natural / moral goodness | Of the host. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 113.29). |
| questio si est / quid est | the question whether it is / what it is | *Post. An.* II.1. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 119.18). |
| universitas sua (God's) | his universe | Beside *universitas creaturarum* "the totality of creatures". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 124.31, 129.16). |
| mistice | mystically | A mode adverb, one word; kept apart from *figurative*, *tropice*, *sacramentaliter*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 128.24). |
| figuracio | figuration | Beside *figura / figurare*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 131.16). |
| neutraliter; adiective | as a neuter [noun]; as an adjective | The grammar of *accidens*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.7). |
| naturalitas obediencialis | obediential naturalness | Cf. *dependencia obediencialis*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.15–18). |
| actuacio | actuation | Of a form actuating matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.25). |
| accidentalitas | accidentality | Beside *substancialitas*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.13). |
| quantitas successiva | successive quantity | Time and motion, against permanent quantity. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 134.1). |
| corpus mathematicum | mathematical body | The three dimensions without matter. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 142.31). |
| ubi; ubicans | where; that which gives a where | The category of place and its cause. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 146.23–24). |
| inpossibilitare | make out as impossible | Of the *moderni*'s argument. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 149.13). |
| conversivus | converting | As *verba sacramentalia conversiva*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 153.6, 153.25). |
| signum nature | instant of nature | The scholastic priority without time; kept apart from *signa* "signs". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.9). |
| generancia | begetting | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 161.25). |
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
| predicatum infinitum / finitum | infinite / finite predicate | Ruled 2026-11-07 (coordinator, delegated; *Euch.* 235.29). |
| qualitas secunda | second quality | Beside *qualitas prima*. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 236.11). |
| immediatus; immediacio | immediate; immediacy | With nothing between; the adjective and noun of *immediate* "without intermediary". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 240.14, 247.6). |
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
| sensibilis | perceptible | "sensible" (T. p. 362) |
| insensibilis | imperceptible; of a thing that cannot feel, without sensation | Two senses by referent: what cannot be perceived / what cannot perceive (*lapis insensibilis*, *Dial.* 56.3). Kept visibly paired with *sensibilis*. Ruled 2026-09-28 (3 sites). |
| apostema | abscess | A recurring medical figure. Ruled 2026-09-28 (3 sites). |
| sub divo | in the open air | The refrain of cap. 21. Ruled 2026-09-28 (10 sites). |
| affectare | to desire | Kept apart from *affeccio*, affection. Ruled 2026-09-28 (3 sites). |
| custos | custodian; of God and the king as shepherds, keeper | the agent noun of custodia (custody); Douay–Rheims keeper in Gen. 4:9. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| racio vitalis / raciones vitales | living reason / living reasons | God's eternal reasons as living, against dead money; kept apart from raciones exemplares / seminales. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| interesse (noun) | interest (a stake) | the just man's stake in all temporal goods; not "concern". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| rectificacio | rectification | the setting right of a title by the gospel law and by the Lord; the ground of a valid title of conquest. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| appellacio / appellare | appeal / to appeal | the subject of the chapter's second half; appellacio frivola frivolous appeal. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| apostoli (dilatorii) | apostoli (dilatory) | canon-law letters given to an appellant; untranslated, with a note. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| sequestrare | sequester | the judge's hands sequestered humanly by frivolous appeals. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 10, proposed by the translator). |
| maxima | maxim | recurring; Poole reads maxime as the noun. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| auctorisacio | authorization | beside ratificacio and confirmacio, the three kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| patrisare | take after one's father | Ezek 18 argument on hereditary guilt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| mundo dives | rich to the world | the dative pair of the ruled dives in mundum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| compotus | reckoning | the steward's account; goes with the ruled allocari be allowed. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| portancitas | burden-bearing | non-classical; the ass and camel figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| seculum | the age | kept apart from mundus the world in the same sentences. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| inpertinens | irrelevant | recurring in the argument on succession and dignity. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 11, proposed by the translator). |
| vita activa / vita contemplativa | the active life / the contemplative life | the chapter's pair; beside the ruled contemplativi / activi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| vita neutra / vita media | the neutral life / the middle life | neutra is the infants' third degree; media is the active life between the lowest and the contemplative (also the middle state, status medius). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| speculativi | speculative men | kept apart from contemplativi contemplatives, as Wyclif alternates them. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| animacio | animation | the giving of animal life in generation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 12, proposed by the translator). |
| Beghardi | Beghards | the heretical sect named by Poole's note; proper name, not translated. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| complexio radicalis | radical complexion | the root temperament measuring length of life; beside the ruled humidum radicale. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iusticia regitiva / punitiva | ruling / punitive justice | the king's two justices. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| ministraliter | ministerially | the manuscript's form of ministerialiter; rendered with the ruled word. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| iustificare (intraneos) | bring to justice | of the king doing justice on subjects; not justify. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| plebs / populus | the commons / the people | matter and ordered whole; kept apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 13, proposed by the translator). |
| dominanter | in lordly fashion | adverb of dominari; avoids lordlily. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| sacerdotes principes | chief priests | the Gospel's chief priests; kept apart from summus sacerdos high priest and precipui sacerdotes leading priests. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
| speculari | to speculate | pure contemplation, the verb of the ruled speculativi. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 14, proposed by the translator). |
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
| divisio immediata | immediate division | a division without a middle; beside the ruled immediatus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| secundogenitus / postgenitus | second-born / later-born | set against primogenitus and the ruled primogenitura. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filius naturalis / legalis / adopcionis / informacionis | natural son / legal son / son of adoption / son of informing | Wyclif's fivefold son; only filii imitacionis has a row, informacio is the ruled informing. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| filii imitatorii | imitating sons | the adjective beside the ruled filii imitacionis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| racio principandi | the reason for ruling | Poole's phrase for the chapter's question (note to 206.6). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| ex traduce | by descent | transmission from parent to child. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| proprietas (of a divine person) | property | the theologians' appropriation; kept apart from the ruled proprietas ownership. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| regnicole | inhabitants of kingdoms | no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 15, proposed by the translator). |
| manumittere | manumit | the release of a servant; legal term kept. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| conservi | fellow servants | Christians as fellow servants of Christ; beside servus. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| civiliste | civilists | the students of the civil law, deriding the law of charity; pairs with civiliter. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| accidens respectivum | relative accident | right, merit, sin as relative accidents identical in number by time, matter, or both; beside the ruled accidens absolutum. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 16, proposed by the translator). |
| ingenuitas / ingenuus | freeborn dignity / freeborn | the dignity of free birth, kept apart from nobilitas (nobility) and generositas (high birth). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| generositas / generosus | high birth / high-born | kept apart from nobilitas, which Wyclif uses beside it. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| catheticus (noun) | cathetus | Witelo's perpendicular from the thing seen; Poole notes the original's perpendicularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| libertare / liberare | free | the act of manumission by charter; one verb in English. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| filii populi | sons of the people | children born out of wedlock in English law. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| vendicio (venditio) | sale, selling | not vendicacio (claim). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 17, proposed by the translator). |
| ministratorie / administratorie | ministerially / administratively | the adverb of the condemned fifth article; ministerialiter and ministraliter already have ministerially; administratorie kept apart for the gloss and Heb. 1:14 administra. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| accomodarius | loanee | beside prestarius (borrower) and balivus (bailiff); the one lent to for use (acomodare). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tribuere | hand out | kept apart from dare and donare in the giving argument. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| tradiciones humane / hominum | human traditions / traditions of men | recurring, Mark 7:8; one word for the whole family. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| generacio (1 John 5:18) | the generation | Douay's word, kept in quotation marks as Wyclif's allusion. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 18, proposed by the translator). |
| excommunicacio / excommunicare | excommunication / excommunicate | the subject of ch. 38, no row; kept apart from malediccio (the self-excommunication of 274.15 turns on the one word). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| interdictum | interdict | the censure, beside excommunication and suspension. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| collecta / colleccio | collection | 1 Cor. 16:1 Douay collections; Rom. 15:26 colleccionem in Douay is contribution (kept inside the verse). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ministracio (temporalium) | ministering | beside ministrare (minister to); the layman's supply to the prelate. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| arbitrarie cognoscere / incidentaliter iudicare | take cognizance as arbiter / judge incidentally | the two parts of the priests' potestas iudiciaria; incidentaliter may want "as the case arises". Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| potestas instrumentalis / instrumentaliter | instrumental power / instrumentally | set against autentica principalis (the Trinity) and subautentica (Christ's humanity). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| virtus regitiva / custodia regitiva | ruling power / ruling custody | the king as the heart of the body politic; virtus by its power row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| ecclesia clericalis / pars clericalis ecclesie | the clerical church / the clerical part of the church | set against pars secularis. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| temperamentum | temper | the physicians' pair with discrasia (distemper). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 19, proposed by the translator). |
| edificacio / edificare | building up / build up | Pauline term (Eph. 2, 2 Cor. 5); kept as building, not edification, to hold the house figure. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| convocacio / congregacio | convocation / congregation | the ecclesia / synagoga etymology; the pair must stay apart. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
| privilegiator / exemptor | privileger / exempter | Grosseteste's agents of privilege and exemption, beside privilegium and exempcio rows. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 20, proposed by the translator). |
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
| oblacio / oblaciones | oblation(s) | paired with decime throughout; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 22, proposed by the translator). |
| correptor | reprover | agent noun of corripere (reprove); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| communicaciones (sacramental) | communions | sacramental reception beside confessions and churchings; not the ruled sharing (C note 41-c n. 4). Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| militare (of the clergy) | serve as a soldier | the verb beside milicia (soldiery), 1 Cor 9:7 Douay; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| persona ecclesie | person of the church | kept literal; may carry the English sense parson (rector), not noted. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 23, proposed by the translator). |
| tentivus (servicium tentivum) | service of tenure | the service by which a tenant holds of his chief lord (tenere de ... ut capitali domino); a hapax here, C note 42-d n. 14; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| attricio / attritus | attrition / attrite | the imperfect sorrow set against contricio (row: contrition) in the Peter and Paul case; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| inficiari (inficiunt) | impugn, deny | kept apart from inficere, infect (42-b 342.9 ff.); C note 42-d n. 12. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| correlarium | corollary | the six heads of the digression (tercio, sexto), as in the registrum's sextuplex correlarium; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| egere (for egerere) | to void | the laxative image; C note 42-e n. 6; Latin doubt. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| procurare (bona pauperum) | steward | verb beside the ruled procuracio, stewardship (not the archdeacon's procuration); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 24, proposed by the translator). |
| universitas predestinatorum | the totality of the predestinate | the church defined as one whole; beside universitas creata (the created totality); C note 43-a n. 3; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| universitas hominum | the totality of men | the same pattern, all men taken as one body; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| collectim / collective | collectively | one rendering for both, against divisim (dividedly); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| monstrum / monstruosus / monstruositas | monster / monstrous / monstrosity | the church with many heads; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| species (sensibilis) | species | the sensible species by which a thing is seen; kept apart from the logical and the sacramental species; C note 43-b n. 1. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| capitalis persona | the chief person | the intrinsic head of a church; beside capitalis dominus (chief lord); no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| caput intrinsecum / extrinsecum | intrinsic / extrinsic head | Christ intrinsic head of the predestinate, extrinsic head of each particular person; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| correspondencialis | correspondential | the third, aggregate person answering to two; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| temeritudo | rashness | Peter at Antioch, ex temeritudine ceca; no row. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I wave 25, proposed by the translator). |
| indebitare se | to make oneself a debtor | Sense doubtful; C note (*Dial.* 85.15). Ruled 2026-09-28 (coordinator, delegated). |
| discoli | froward | Douay–Rheims (1 Pet. 2:18). Ruled 2026-09-28 (coordinator, delegated). |
| magisterium | rule; of teaching, the teaching office; *quale magisterium* "what a feat of mastery" (*Incarn.* 137.14) | Provisional; by context, C note (*Dial.* 83.15). Ruled 2026-09-28 (coordinator, delegated). |
| infidelitas | heathenism, unbelief | "infidelity" (T. p. 362) |
| philocaptus | besotted | "philo-captive" (T. p. 363) |
| ut plurimum | for the most part | "to the highest degree" (T. p. 366) |
| inhabilis | unqualified (to hold office) | "unwieldy" (T. p. 366) |
| ignorare | to be ignorant of | "ignore" (T. p. 366) |
| disciplinabilis | teachable | "impressionable" (T. p. 366) |
| laude digni | worthy of praise | (T. p. 366) |
| in necessitatis articulo | at the point of need | Pilot |
| processus (of a book) | the course, the argument | Pilot (*Eccl.* 2.28) |
| limitare; limites | to assign (an office); limits | "to limit" for the verb (i.e. never "to assign" where it means to restrict, as beside *restringere*, *Eccl.* 217.10, 2026-10-02). The noun *limites* stays "limits" (*in limitibus apostoli*). Ruled 2026-09-28 after a census (13 verb, 5 noun). |
| conversacio | manner of life | "conversation". Ruled 2026-09-28 (6 sites). |
| gratitudo | kindness (received) | "gratitude". Ruled 2026-09-28. |
| habere conscienciam super | to be troubled in conscience over | Ruled 2026-09-28 (5 sites). |
| prioritas; majoritas | priority; greatness | Paired with *prior / major* in the argument (*Dial.* 12.4–8). Ruled 2026-09-28. |
| precipui sacerdotes | leading priests | Kept apart from *principes sacerdotum*, "chief priests". Ruled 2026-09-28. |
| pietas / pie | piety / piously | Kept apart from *misericordia* "mercy". Ruled 2026-10-02 (*Eccl.* 12). |
| ecclesia cesarea | the caesarean church | The church as endowed by Caesar; pairs with *clerus cesareus* (§B). Ruled 2026-10-02 (*Eccl.* 13). |
| ius poli / ius fori | the law of heaven / the law of the court | Augustine's pair. Ruled 2026-10-02 (*Eccl.* 14). |
| mundialis (noun) | worldly man | Beside *mundialitas*. Ruled 2026-10-02 (*Eccl.* 14). |
| dispensator | dispenser | As DR 1 Cor. 4:1–2; kept apart from *procurator* "proctor". Ruled 2026-10-02 (*Eccl.* 14). Inside a DR quotation of Titus 1:7, DR's "steward" (2026-10-08). |
| clericatus | clerical state | Ruled 2026-10-02 (*Eccl.* 14). |
| in capite (tenure) | in chief | Feudal tenure from the king directly. Ruled 2026-10-02 (*Eccl.* 14). |
| ritus | rite | Any usage or observance, not only liturgical. Ruled 2026-10-02 (*Eccl.* 14). |
| civilitas | civil standing | Kept apart from *dominium civile* "civil lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| catholicare / hereticare | to declare catholic / to pronounce heretical | Ruled 2026-10-02 (*Eccl.* 14). |
| dominatus | lordly rule | Bernard's word (*apostolis interdicitur dominatus*); kept apart from *dominium* "lordship". Ruled 2026-10-02 (*Eccl.* 14). |
| forisfactura | forfeiture | Noun beside *forisfacere* "forfeit". Ruled 2026-10-02 (*Eccl.* 15). |
| nominetenus clerici | clerics in name only | Recurs (*solum nomine sacerdotes*, 347). Ruled 2026-10-02 (*Eccl.* 15, 340.19). Of a pope (*Pot. pape* 147.31): "pope in name only" (2026-10-08). |
| cognoscere super | take cognizance of | Legal sense. Ruled 2026-10-02 (*Eccl.* 15, 340.31). |
| salvacio | salvation | Covers bodily and eternal; Wyclif pairs the senses. Ruled 2026-10-02 (*Eccl.* 15, 345.24–26). |
| virtus | power (faculty) / virtue (moral habit) | Split by sense. Ruled 2026-10-02 (*Eccl.* 15, 345). |
| legii | lieges | Ruled 2026-10-02 (*Eccl.* 15, 343–344). |
| dii subterranei | gods beneath the earth | Ruled 2026-10-02 (*Eccl.* 15, 357.30). |
| Romanus pontifex | Roman pontiff | Kept apart from *papa* "pope". Ruled 2026-10-02 (*Eccl.* 16, 366.29). |
| clerimonia | learning | The clergy's lettered state (ME "clergy"). Ruled 2026-10-02 (*Eccl.* 16, 373–374). |
| collegiatus | collegiate | Ruled 2026-10-02 (*Eccl.* 16, 16-d/16-e). |
| dominabilia | the things held in lordship | Singular *dominabilis* "that can be held in lordship" (*Civ. dom.* 2.20). Ruled 2026-10-02 (*Eccl.* 16, 378.6). |
| potencia absoluta | absolute power | Ruled 2026-10-02 (*Eccl.* 16, 375). |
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
| species specialissima | most special species | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| unum per accidens | one by accident | Ruled 2026-10-02 (*Eccl.* 18, 418). |
| legiste | legists | Civil lawyers. Ruled 2026-10-02 (*Eccl.* 18, 420.20). |
| persona successiva | successive person | Ruled 2026-10-02 (*Eccl.* 17, 414.1). |
| capitales (noun) | chiefs | Ruled 2026-10-02 (*Eccl.* 18, 424.30). |
| proprietarius | proprietary | Ruled 2026-10-02 (*Eccl.* 18, 425.5, 427.15). |
| transsumptive | transumptively | Ruled 2026-10-02 (*Eccl.* 18, 431.30). |
| possessionatus (adj.) | possessioned | The adjective beside the noun *possessionati* "the possessioners". Ruled 2026-10-02 (*Eccl.* 18, 434–435). |
| limitacio (ad officium) | assignment | Follows *limitare* "to assign" (row above); where it means restriction, "limitation". Ruled 2026-10-02 (*Eccl.* 19, 445). |
| gracia gratificans | grace that makes pleasing | Ruled 2026-10-02 (*Eccl.* 18, 441.8). |
| responsalis | the respondent | Ruled 2026-10-02 (*Eccl.* 19, 445.24). |
| continuacio | continuity | Ruled 2026-10-02 (*Eccl.* 18, 436.19). |
| continuacio (of bodies, the act) / discontinuacio; continuare / discontinuare | continuation / discontinuation; make continuous / make discontinuous | The making of several bodies into one continuum (*Incarn.* ch. 12), G note at first use: not "carrying on". Ruled 2026-10-23 (coordinator, delegated; *Incarn.* 204.30, 211.12). |
| vir ecclesiasticus | churchman | Ruled 2026-10-02 (*Eccl.* 19, 450.18, 451.10). |
| ecclesiasticus (sg. noun) | ecclesiastic | Ruled 2026-10-02 (*Eccl.* 19, 453.10). |
| lex cesarea | caesarean law | Of the *clerus cesareus* family (pejorative), not neutral "imperial/civil law". Ruled 2026-10-02 (*Eccl.* 19, 451.17). |
| evidencia topica | topical evidence | Pairs with *argumentum topicum*. Ruled 2026-10-02 (*Eccl.* 19). |
| porisma | porism | A consequence drawn from a principle; kept apart from *corollarium* "corollary". Ruled 2026-10-02 (*Eccl.* 19, 462.22). |
| translative | by transference | Kept apart from *transsumptive* "transumptively". Ruled 2026-10-02 (*Eccl.* 19, 467.10). |
| rectiloqui | those who speak correctly | Ruled 2026-10-02 (*Eccl.* 19, 468.15). |
| habilis / habilitas; habilitare | qualified / qualification; to qualify | The positive of *inhabilis* "unqualified". Ruled 2026-10-02 (*Eccl.* 19, 469.4). |
| raciones exemplares / seminales | exemplary reasons / seminal reasons | Augustine's terms; "seminal reasons" already used at 06-d. Ruled 2026-10-02 (*Eccl.* 20, 473.18). |
| institor | merchant | After Douay "merchant's ship" (Prov. 31:14); *mercantes* = "traders". Ruled 2026-10-02 (*Eccl.* 20, 478.20). |
| predicacio secundum causam | predication by cause | One of Wyclif's modes of predication. Ruled 2026-10-02 (*Eccl.* 20, 481.14). |
| beatitudo essencialis / accidentalis | essential / accidental blessedness | The scholastic pair; follows *beatitudo* "blessedness". Ruled 2026-10-02 (*Eccl.* 20, 490.15). |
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
| liga | league | Ruled 2026-10-02 (*Eccl.* 22). |
| affeccio naturalis / deliberativa | natural / deliberative affection | Ruled 2026-10-02 (*Eccl.* 22). |
| beatitudo circularis | circular blessedness | Hostiensis's term. Ruled 2026-10-02 (*Eccl.* 22). |
| indulgere | to indulge | The etymology (*inde* + *algere*) turns on the verb. Ruled 2026-10-02 (*Eccl.* 23, 549). |
| forum penitencie / penitenciale; forum ecclesie / Dei | court of penance; court of the church / of God | Ruled 2026-10-02 (*Eccl.* 23, 550.15). |
| supererogare; supererogacio | pay out beyond [what is owed]; supererogation | *supererogata merita* "supererogated merits". Ruled 2026-10-02 (*Eccl.* 23, 551). |
| reatus pene | liability to punishment | Ruled 2026-10-02 (*Eccl.* 23, 552.4). |
| satisfaccio; satisfacere | satisfaction; to make satisfaction | Cf. *satispassio*. Ruled 2026-10-02 (*Eccl.* 23, 556). |
| participative / iuvative | participatively / helpingly | Ruled 2026-10-02 (*Eccl.* 23, 558.2). |
| in athomo | in an individual | The logicians' *atomus*. Ruled 2026-10-02 (*Eccl.* 23, 558.4). |
| Romanus episcopus | the Roman bishop | Kept apart from *Romanus pontifex*. Ruled 2026-10-02 (*Eccl.* 23, 563.10). |
| potestas iudiciaria | judicial power | Ruled 2026-10-02 (*Eccl.* 23, 565.26). |
| papa superstes | the surviving pope | Ruled 2026-10-02 (*Eccl.* 23, 567). |
| premium accidentale | accidental reward | Ruled 2026-10-02 (*Eccl.* 23, 565.6). |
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
| primatus | primacy | Peter's and the pope's; *preeminencia* stays "preeminence". Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| primitas | firstness | Being first in order, as against *primatus*. Ruled 2026-10-07 (*Pot. pape* ch. 3). |
| auctoritas | authority | Ruled 2026-10-07 (*Pot. pape* 63.16). |
| procuratoria potestas | proctorial power | From *procurator* "proctor". Ruled 2026-10-07 (*Pot. pape* 63.9). |
| archivicarius | archvicar | Ruled 2026-10-07 (*Pot. pape* 62.20). |
| superintendencia | oversight | The bishop's office as *episcopus* "overseer". Ruled 2026-10-07 (*Pot. pape* 73.20). |
| repugnare; repugnancia | to be incompatible; incompatibility | The logical sense; not "to fight". Ruled 2026-10-07 (*Pot. pape* 73–75). |
| episcopus suffraganeus | suffragan bishop | Ruled 2026-10-07. |
| auctoritativus, autoritativus | authoritative | Beside *auctoritas* "authority". Ruled 2026-10-07 (*Pot. pape* 76–78). |
| decretiste | decretists | The commentators on Gratian. Ruled 2026-10-07 (*Pot. pape* 81.27). |
| officiarii | officers | Ruled 2026-10-07 (*Pot. pape* 86.19). |
| religiositas | religiousness | Ruled 2026-10-07 (*Pot. pape* 86.21). |
| trahere in consequenciam | draw into a precedent | The legal idiom; *consequencia* stays "inference". Ruled 2026-10-07 (*Pot. pape* 94.13). |
| primogenitura | primogeniture | Ruled 2026-10-07 (*Pot. pape* 103.2). |
| potestas regiminis | power of rule | Paired with *potestas ordinis* "power of order". Ruled 2026-10-07 (*Pot. pape* 115.2). |
| Lincolniensis | Lincoln | Robert Grosseteste, bishop of Lincoln (S note at first occurrence), as in *De ecclesia*. Ruled 2026-10-07 (*Pot. pape* 59.8). |
| seculares domini | secular lords | Kept apart from *temporales domini* "temporal lords". Ruled 2026-10-07 (*Pot. pape* 52.16). |
| potestas dominativa | lordly power | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.23). |
| debitum (coniugale), ex debito | the (marriage) debt | Of spouses (1 Cor 7:3–4): "the marriage debt", not "what is owed". Ruled 2026-10-07 (*Pot. pape* 5.8). |
| maneries | kind | Ruled 2026-10-07 (coordinator, delegated; *Pot. pape* 4.17). |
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
| capitalis (civitas, episcopus) | capital (city, bishop) | Rome as capital (ch. 8); *capitalis dominus* stays "chief lord". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 166.28). |
| sessiva / sesina | seisin | *Sesina* the spelling at *Incarn.* 33. So the manuscripts (Loserth 170.8, *ita cod.*); feudal possession that perfects a title. Ruled 2026-10-08 (coordinator, delegated). |
| influencia (celestis) | (celestial) influence | Astrological sense. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 172.1). |
| quaternarius / denarius / quadragenarius | the four / the ten / the forty | Number exegesis (the 153 fishes, ch. 7). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 154–155). |
| impertinens; impertinencia | irrelevant; irrelevance | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 179–180). |
| eleccio equivoca | equivocal election | Ch. 8's two elections (God's and men's). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 177.4). |
| apostolicus (noun, not the papal title) | an apostolic man | Where it is the pope's title, "the apostolic [lord]" with a G note. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 175.24). |
| connexio | conditional (proposition) | Logic: the "if … then" proposition. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 189.1). |
| seniores; maiores natu | elders; the ancients | Inside a DR quotation, DR's word ("ancients", Acts 20:17). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 200). |
| capitalitas | capital standing | Rome's standing as capital; cf. *capitalis*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 216.1). |
| discrasia | distemper | Physicians' term. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 223.1). |
| media (of an argument) | middle terms | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 222.20). |
| carismata; carisma | CONTEXTUAL: charisms / chrism | "Charisms" (gifts; *Pot. pape* 176.1). Singular *misticum carisma* in Augustine's sense of the anointing that names Christians (*chrisma*, *Pot. pape* 312.16) "chrism", with a T note. Ruled 2026-10-08; CONTEXTUAL 2026-10-12 (coordinator, delegated). |
| primicia (virtutum) | being first (in the virtues) | Kept apart from *primatus* "primacy" and *primitas* "firstness". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 228.33). |
| potestas vicaria | vicarial power | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 236.10). |
| ordo cesareus / divinus | the caesarean / divine order | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 245.15). |
| neutra | neutral things | Things neither commanded nor forbidden (obedience *in neutris*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 248.19). |
| reputative; assertive | by estimation; assertively | Opposed to *ex revelacione*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 251.26, 257.22). |
| eleccio passiva / activa | passive / active election | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 254.31). |
| papa cesareus | caesarean pope | The pope as endowed temporal lord (chs. 10–12). Ruled 2026-10-08 (coordinator, delegated). |
| imperium (vicarium, autoritativum) | command (vicarial, authoritative) | The power to command (*par in parem non habet imperium*); "empire" only of the Empire. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 263.2). |
| corripere; correpcio | reprove; reproof | Kept apart from *corrigere; correccio* "correct; correction"; *correpcio fraterna* stays "fraternal correction". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 264.14). |
| credulitas explicita / implicita | explicit / implicit credence | Beside *fides explicita / implicita*. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 10-k). |
| preponderancia; dispensacio | preponderance; dispensation | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 266.11, 268.4). |
| sensus compositus / divisus | composite / divided sense | The logicians' pair. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 269.15). |
| precellencia | pre-excellence | Kept apart from *preeminencia* "preeminence". Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 274.33). |
| preternecessarius | beyond necessity | Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 276.22). |
| pontifex (Old Testament, unqualified) | pontiff | Kept apart from *sacerdos* "priest"; *summus pontifex* of the Jewish priesthood is "high priest" (see *summi pontifices*). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* ch. 11). |
| superhumerale; racionale | superhumeral; rational | The ephod and the breastplate (DR). Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 11-e). |
| pastor cesareus | caesarean shepherd | The *papa cesareus* family. Ruled 2026-10-08 (coordinator, delegated; *Pot. pape* 290.24). |
| episcopus Nullatensis | a bishop "of Nowhere" | Ruled 2026-10-02 (*Eccl.* 23). |
| demereri | to demerit | Ruled 2026-10-02 (*Eccl.* 23). |
| questores | questors | Kept apart from *perdoniste* "pardoners". Ruled 2026-10-02 (*Eccl.* 23, 584). |
| precellenter | pre-excellently | Adverb beside *precellencia* "pre-excellence". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 291.2). |
| archiprepositus | arch-superior | Formed on *prepositi* "superiors". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 300.17). |
| correptibilis | open to reproof | Beside *corripere* "reprove". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 301.3). |
| potencia ordinata | ordained power | Pair of *potencia absoluta* "absolute power". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.11). |
| necessarioritas | greater necessity | Non-classical comparative abstract. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 308.1). |
| inhabilitas | lack of qualification | Beside *inhabilis* "unqualified". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 316.9). |
| vita suffraganea | the suffragan life | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 313.21). |
| sacramentum cesareum | caesarean sacrament | Ironic. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 320.23). |
| interludium | interlude | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 322.25). |
| remisse (of assent) | with slackened [assent] | Opposed to full assent in the degrees of belief. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 328.18). |
| raciones topice | topical arguments | With *evidencia topica*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 329.27). |
| episcopi cesarei | caesarean bishops | Extends *prelatus / sacerdos cesarius*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 331.24). |
| sophisticacio | sophistry | Noun beside *sophisticare*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 337.25). |
| procuratorium | proctor's mandate | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 336.11). |
| prepositus (participle of *preponere*) | the one preferred | CONTEXTUAL beside *prepositi* "superiors" (the noun); untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| capitalis eleccio | the chapter's election | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| gracia (papal provision) | grace | The papal grant of a benefice; untagged. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-h). |
| persona populi | the person of the people | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 347.10). |
| dominativa forma | lordly form | After *potestas dominativa*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 349.4). |
| provisio (papal) | provision | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* ch. 12). |
| civilitas cesarea | caesarean civil standing | After *civilitas* "civil standing" and *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.31). |
| sophisticare quod (with a clause) | argue sophistically that | Takes *sophisticari*'s sense, not "counterfeit" (which needs an object). Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 354.11). |
| inhabilitare | disqualify | Beside *inhabilis* "unqualified", *inhabilitas*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.4). |
| principatus (pl., given to churches) | principalities | I.e. prelacies. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 366.14). |
| contracta / contrata | district | Loserth glosses "country". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 372.33). |
| papatus; racio papatus | papacy; the nature of the papacy | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 365.17). |
| dicere (logical use) | signify | Of a term or name. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 367.15). |
| specularis prudencia | the prudence of a watchman | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| ars cesarea | the caesarean art | After *papa cesareus*. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 12-t). |
| ingeniacio | wit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 394). |
| principaliter (*secundo/tercio principaliter*) | as a main head | Marks the compendium's main divisions against the counts within them. Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* comp.). |
| precellere | excel | Verb beside *precellencia* "pre-excellence"; not "pre-excel". Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 399.28). |
| est dare | one may posit | Ruled 2026-10-12 (coordinator, delegated; *Pot. pape* 405). |
| probabiliter | with probability; by probable argument | Scholastic: argued from probable premisses, as against demonstration; not the modern hedge "probably". Ruled 2026-10-12 (close-out R1; *Pot. pape* 52.3). |
| sentire (the sacrament, the body) | perceive | "sense". As *sensibilis* "perceptible". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.10, 1.17). |
| postponere | set aside | "put after". Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 4.8). |
| narrare | relate | Ruled 2026-11-06 (coordinator, delegated; *Euch.* prol-a 1.9). |
| cognacio (family) | kindred | Seth's line apart from Cain's; kept apart from *cognacio* "kinship" (with Christ). Ruled 2026-11-07 (coordinator, delegated; *Euch.* 42.14). |
| pius pater | loving father | *pius* of a father: not "pious". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 42.27). |
| ex tibi dubio; ex sibi dubio | for all you know; for all he knows | Idiom: not "from doubt". Ruled 2026-11-07 (coordinator, delegated; *Euch.* 66.15, 70.25). |
| rima | chink | Wyclif's figure for a loophole. Ruled 2026-11-07 (coordinator, delegated; *Euch.* 216.21). |
| inpeccabilis | unable to sin | The pair of *peccabilis*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 276.17). |
| informacio (ecclesie) | instruction | The church's teaching; apart from the *informacio* row (a form in its subject). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 284.17). |
| demonstrare (of a pronoun) | demonstrate | The logician's sense: what the demonstrative pronoun (*hoc*) points out; not "prove". Records the use of chs. 2–8. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 291, 293–296). |
| sensus vicarius | vicarial meaning | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 296.12). |
| commultiplicare | co-multiply | Of the accidents multiplied with the body. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 298.13). |
| signum vicarium | vicarial sign | Beside *sensus vicarius*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.14). |
| quantificacio | quantification | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 303.1). |
| esse presenciale / virtuale / actuale / propinquum | presential / virtual / actual / proximate being | The modes of one thing's being. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.28–306.6). |
| Magister (in historiis) | the Master [of the *Histories*] | Peter Comestor, *Historia scholastica*; apart from the *Magister* row (Lombard). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 306.6). |
| potencialiter | potentially | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 305.16). |
| sentencialiter | by way of teaching | The adverb of *sentencia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 311.11). |
| capere; accipere (the sacrament) | take; receive | Kept apart from *manducare* "eat": the argument turns on it. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 308.22–24). |
| verbum substandi | the verb of being | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 314.23). |
| indignificare | make unworthy | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 322.27). |
| preponderacio | overweighting | Kept apart from *preponderancia*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 323.13). |
| repugnancia (not logical) | demur | Of a person's resistance; the logical sense stays "incompatibility". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 320.25). |
| affectus | affection | Set against *intellectus*. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 324.31). |
| mater ecclesia | mother church | The church as mother; apart from *matrix ecclesia* (the local mother church, with its C note). Ruled 2026-11-09 (coordinator, delegated; *Euch.* 325.26). |
| contricio (penitential) | contrition | Of grain, literal "crushing" (*Euch.* 05-d, Augustine on the bread). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329–330). |
| confessio (oris) | (oral) confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 330–331). |
| doctor decretorum | doctor of decrees | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 331). |
| naturaliter | naturally | A mode adverb: one row, as the others (prol-a ruling). Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329). |
| illudere | delude | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 329.2). |
| absolvere; absolucio | absolve; absolution | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 337.22). |
| obiectus (noun) | objection | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 332.28). |
| confessio generalis / specialis / privata / publica | general / special / private / public confession | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 335.12). |
| figuraliter | figurally | A mode adverb, kept apart from *figurative* "figuratively". Ruled 2026-11-09 (coordinator, delegated; *Pen.* 342.17). |
| anterioracio | putting before | Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.27). |
| reditus (a coming back) | return | Apart from the *reditus* "revenue(s)" row. Ruled 2026-11-09 (coordinator, delegated; *Pen.* 341.29). |
| infideliter | faithlessly | Ruled 2026-11-09 (coordinator, delegated; *Quest.* 347.17). |
| signum materiale | material sign | Ruled 2026-11-09 (coordinator, delegated; *Euch.* 49.13). |
| cessio (quoad locum) | giving-way | The noun of *cedere* "give way". Ruled 2026-11-09 (coordinator, delegated; *Euch.* 52.20). |
| actus sensibilis | act of sense | The act of the sense power (the pain felt), not a perceptible act; *sensibilis* "perceptible" stays for objects. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 234.31, close-out review). |
| habitus (moral) | habit | The moral habit (*habitus et opera virtuosa*), kept apart from the Lombard's *habitus* and the category of having. Ruled 2026-11-09 (coordinator, delegated; *Euch.* 6.5, close-out review). |
| intelligere per | to mean (Y) by (X) | Of what a word or figure signifies (*Veritas intelligit per organa operaciones*, *Civ. dom.* 3.2); "understand by" only for a reader's interpretation. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |
| movere (argumentum, hoc) | to urge, to raise | The schools' sense (*hoc movet Augustinus*, *Civ. dom.* 3.20); not "to move" a person. Ruled 2026-11-24 (coordinator, delegated; *Civ. dom.* I first-chunk review, `chunks/civ-dom-1/_review/REVIEW-prol-01a.md` (b)). |

---

## Chunk 43-d: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-43-d.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-43-d
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "371.28–375.24"
divisions: "cap. 43 (heading 'XLIII.' at 358.0); part 4 of 9, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "968 words; 933 confirmed by Fordham or the vote; 31 runs stood by rule (both witnesses garbled); 4 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n410–n414 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 43, part 4: [TITLE]

## ¶1 · 371.28–372.34

> [p. 371] Ex isto videtur quod applaudentes prelatis per eorum inpeccabilitatem, sicut et acceptantes talem blasphemiam, sunt [p. 372] notabiliter increpandi. Illi ergo qui dicunt quod ‘papa iste non potest committere symoniam’ attribuunt creature quod Deo est proprium. Solus ergo Christus, qui est simul Deus et homo, est viator qui peccare non poterit. Nec movet quod ‘pape sunt omnia bona ecclesie;’ quia, cum solum sit accomodarius eorum, eo ipso quod abutendo potestate sua ministrat indebite ista, peccat mortaliter excidens ab eorum dominio. Ideo notum est quod gracia favoris, nummismatis, vel sangwinis conferendo indigno beneficium ecclesiasticum potest faciliter committere symoniam. Et eodem modo destruitur glosa sophistica qua dicitur ‘quod papa, sub racione qua papa, nec peccare poterit nec errare.’ Constat quidem logicis naturam reduplicatorum noscentibus, quod omnia similia reduplicative intellecta sunt inpossibilia; eo quod, signo reduplicacionis affirmato, inplicatur quod papa nullo modo peccare poterit: quod si intelligitur simpliciter quod papa non sub racione qua papa peccare poterit, revera nichil ad dificultatis propositum; tum quia hoc queritur, scilicet, si quis, cum hoc quod maneat papa, peccare poterit et dampnari, tum eciam quia non in hoc habet papa prerogativam ultra dignitatem cuiuscunque sacerdotis vel simplicis Christiani. Ideo si hoc moveret concedere quod nullus papa peccare poterit, moveret eciam concedere quod nullus Christianus peccare poterit, cum non peccat in quantum huiusmodi, eo quod Christianitas non est cuiquam peccandi racio. Unde reor papam percipientem clericum tali adulacionis oleo blasphemantem, debere sibi negare ecclesiasticum beneficium tamquam indigno. Conformiter destruitur sophismus de cardinalibus vel quibuscunque membris ecclesie, quod ‘contingit aliquos eorum dampnari peccando mortaliter, sed non omnes.’ Nam iuxta primam racionem omnis persona ecclesie citra Christum peccare poterit et dampnari, quecunque talis particularis ecclesia est persona citra Christum, ergo conclusio.

[ENGLISH]

## ¶2 · 372.35–373.23

> [p. 372] Similiter si homines, in quantum talis officii, fuerint confirmati, [p. 373] sanctissimi viri avidissime aspirarent ad illud officium; sed et ecclesia, que debet Christianis cunctis proficere, crearet propter certitudinem beatitudinis quotlibet cardinales. Et idem est argumentum de quantumcunque multitudine occupante ecclesiam Romanam vel aliam. Si autem multe persone date multitudinis dampnari potuerunt, sed non omnes, capiendi sunt omnes dampnabiles, et residui blasphemandi sunt eque confirmati et inpeccabiles cum Beghardis; quia destructis suis sociis vel non pacatis, dampnari non possent, ut fingitur. Sed constat quod mors fratrum non confirmat residuos, cum mutuo se iuvant, vel non tantum retardant quantum eque mali illis succedere possunt; et, quomodocunque fingatur, nec mala societas possibilitat ad dampnacionem, nec mors graciam predestinacionis inducit: ideo oportet sic errantem dicere quod nunquam posset dampnari, quod repugnat divine potencie. Unde et istam sentenciam tenet Hostiensis, in lectura super quinto Decretalium A nobis, quod papa, sicut et tota Romana curia, errare poterit in via morum, sicut sepe errat in iudicio veritatis. Nec oportet si non deficiet fides ecclesie Catholice, quod non deficiet fides huius curie; quia ipsa potest apostotare ab ecclesia, habente caput aliud, quod tamen non est presumendum sine patente errore a lege Christi.

[ENGLISH]

## ¶3 · 373.24–374.23

> [p. 373] Item superiores persone ex minori evidencia peccarunt gravissime, ergo multo magis papa cum toto suo collegio peccare poterit. Argumentum patet de Lucifero cum suis complicibus apostatis (Ysa. xiv. 12–15), de primis parentibus in statu innocencie (Gen. iii.), de cetu apostolorum in triduo infidelitate [p. 374] percusso (Ioh. xviii. scribitur: Percuciam pastorem et dispergentur oves gregis). Cum ergo in novissimis hiis diebus instant tempora periculosa, in quibus homines se ipsos amantes instant pro dignitatibus et temporalibus, plus solito blasphemantes, patet quomodo cetus quicunque modo superstes peccare poterit. In cuius signum nunquam surrepisset usurpacio inpeccabilitatis pocius quam in primitiva ecclesia, nisi fuisset Luciferina superbia. Apostoli quidem post missionem Spiritus sancti, cognoscentes propriam fragilitatem, confessi sunt se esse nedum peccabiles sed actualiter peccatores: I Ioh. i. 8 scribitur, Si dixerimus quoniam peccatum non habemus, ipsi nos seducimus et veritas in nobis non est; unde apostolus ewangelice videtur, ad humiliacionem et destruccionem superbie dignificacionis ecclesie, opinionem huius inpeccabilitatis destruere. Et patet, licet quamlibet personam ecclesie predestinatam sit inpossibile (ex supposicione) ut dampnetur, et paucas preordinatas ut non actu peccent mortaliter sic taliter inpossibile est sic peccare; tamen omnem personam ecclesie citra Caput est possibile simpliciter peccare mortaliter et dampnari: personaliter autem intelligo et non simpliciter, predestinacionis graciam commutando. Nemo ergo cui non sit revelacio specialis debet presumere scire vel credere absque formidine quod amore vel odio tali sit dignus.

[ENGLISH]

## ¶4 · 374.24–375.24

> [p. 374] Quo supposito, quod si Romana ecclesia ex ignorancia Scripture, zelo vindicte, vel appetitu commodi temporalis, excommunicet quemquam illegitime, et Deus revelet sibi in Scriptura suam excommunicacionem esse erroneam (ut credo fuisse de domino Lincolniensi); tunc nedum licet sed oportet ipsam personam credere ecclesiam Romanam excommunicando errare. Cum ergo totum antecedens ex dictis sit possibile, patet conclusio, scilicet, quod licet predestinatum credere quod Romana ecclesia ipsum excommunicet minus [p. 375] iuste: non enim est articulus Christiane fidei quod omnis eius excommunicancia sit legalis. Unde libro quinto Decretalium de Sentencia Excommunicacionis, A nobis, sic dicitur: Iudicium Dei veritati, que nec fallit nec fallitur, semper innititur, iudicium autem ecclesie nonnumquam opinionem sequitur, quam et fallere et falli sepe contingit: propter quod interdum evenit ut qui ligatus est apud Dominum, apud ecclesiam sit solutus, et qui liber est aput Deum, ecclesiastica sentencia sit nodatus. Et eadem est sentencia xxiv., questione iii., Si quis, ubi sub auctoritate Ieronimi dicitur quod si illi qui presunt errando quemquam foris miserunt, si ipse antea non exiit, hoc est, si non ita egerit ut mereatur exire, nichil leditur in eo quod non recto iudicio ab hominibus videtur expulsus: et ita fit ut interdum ille qui foras mittitur intus sit, et illa foris qui intus videtur retineri. Et idem patet eadem questione, Cum aliquis, sub auctoritate Origenis. Et hinc dixi superius, xxxviii. capitulo, quod nemo excommunicatur nisi excommunicetur principaliter a se ipso: oportet enim excommunicacionem, que est divisio a corpore Christi, et sic lesio vel peioracio spiritualis, originari ab excommunicato se ipsum dampnificante; opus igitur apostolicum foret predicare fragilitatem humanam ad observanciam mandatorum Dei astringere, et non prohibendo tractatum huius materie dignitatem inpeccabilitatis blasphemando assumere.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 371: *inpeccabilitatem,* (print = bt) [SUB]
  - 374: *fuisse de* (print = bt) [SUB]
  - 375: *sit* (print = bt) [SUB]
  - 375: *sit,* (print = bt) [SUB]
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 371:
1. xxvi. : cod. 27». 7. leronimnm : cod. louiam.
6. August. epist. lxxxii. ad Hieron. 2 §§ 4-15; vol. ii. 191 A-195
C. Cf. epist. xl. ad Hieron. 4 § 5, p. 85 D, E. The former is dis-
tinguished by Wycliffe as ' contra Ieronimum,' presumably because it
controverts S. Jerom's view on this particular question. S. Augustin,
I observe, seems to avoid the word ' peccavit.'
18. Cf. G. V. Lechler, Johann von Wiclif, i. 607.
27. Lib. ii. 11, infra, ff. 193 c-195 t>.

p. 372:
[tesseract, page foot below the text; rough]
sured sanctity
20. tum: cod. cum.

p. 373:
10. cotifimtat : cod. coiifirtiiatis. 13. fingatur : cod. /ungatur. 17. Hosti-
ensis : cod. hostis.
5. Si antem, &c, returns somewhat awkwardly to the last question
(iii) raised in the preceding paragraph. But the whole passage is appa-
rently corrupt.
17. H. de Segusio super quinto Decret. xxxix. 28 : ' Ecdesiac [in the
passage quoted by Wycliffe, below p. 375 I.5], scilicet, militantis : intelli-
gas tu specialis vel etiam Romanae generalis ; nam simul congregata
nunquam errare potest . . . a recta fide,' f. 11 1 c.
26. Lucifero : cf. supra, f. 93 a. See too Grosscteste, episl. cxxviii.
pp. 434 seq. (ed. Luard, 1861), cited below, f. 126 A.

p. 374:
28. domino Lincolniensi : cod. duio Lincoln.
1. Ioh. xviii. : actually Matth. xxvi. 31. 2. 2 Tim. iii. I, 2.
28. Cf. Higden, Polychron. vii. 36; vol. viii. 241 seq., ed. Luard.
On the origin of the story about Grosseteste's excommunication, see
Dr. Luard's note in the preface to his edition of the Epistolae, p. lxxxi.

p. 375:
17. xxxviii.: cod. 39. 28. Christo: cod. Cristo.
2. Decret. Greg. ix. v. tit. xxxix. 28 ; vol. ii. 899, ed. Friedberg.
9. Decret. U. ca. xxiv. qu. iii. 4 ; vol i. 990: — from Origen, in
Levit. Hom. xiv. 3, in the Latin translation formerly ascribed to Jerom ;
Orig. Opp. ii. 260 a.
15. Decret., 1. c, cap. 7 ; p. 992. The extract from Origen is the same
passage which has jnst before been erroneously attributed to Jerom.
17. V. supra, f. 90 B.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 374: Percuciam paslorem et disper- | genlur oves gregis). | in novissimis | tempora periculosa, | homines se ipsos amanles | Si dixerimus quoniam peccatum non have no sin ive deceive ourseives habemus, ipsi nos seducimus et veritas in nobis non est; | and the truth is not in us.
p. 375: Iudicium Dei veritaii, que nec fallit nec fallilur, semper | innititur, iudicium autem ecclesie nonnumquam opinionem sequilur, quam et fallere et falli sepe contingit: propter quod interdum evtnit ut qui ligatus est apud Dominum, apud ecclesiam sit solulus, et qui liber est aput Deum, ecclesiastica sentencia sil nodatus. | Si quis, | si illi | presunt errando quemquam foris misemnt, si ipse aniea non | exiit, hoc esl, si non ita egerit ut mereatur exire, nichil leditur in eo quod non recto iudicio ab hominibus videlur expulsus : et ita fit ut interdum ille quiforas mittitur intus sil, et illa foris i$qui intus videtur retineri. | Cum aliquis, | nemo excommunicatur nisi excommunicetur principaliter a se ipso :
```

---

## Chunk 43-e: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-43-e.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-43-e
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "375.25–379.27"
divisions: "cap. 43 (heading 'XLIII.' at 358.0); part 5 of 9, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1090 words; 1058 confirmed by Fordham or the vote; 25 runs stood by rule (both witnesses garbled); 7 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n414–n418 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 43, part 5: [TITLE]

## ¶1 · 375.25–376.24

> [p. 375] Secundo patet quod, licet necesse sit nos credere ecclesie apostolice pro direccione in via Domini, tamen nulli particulari ecclesie credi debet nisi de quanto sensus credendi emanat a capite nostro Christo. Patet prima pars ex hoc quod necesse est viatorem credere multa a sensibus elongata, [p. 376] quoad locum, quoad tempus, et quoad evidenciam; ideo necesse est fidem fore fundamentum scole Cristi. Quomodo, queso, adheret viator dictis Ducis de gaudiis sensibilibus in celo aut de penis sensibilibus in inferno, nisi per fidem? Ideo dicit apostolus, ad Hebr. xi. 6, quod sine fide inpossibile est placere Deo. Aut quomodo adheret fidelis dictis de predicacione, passione, et conversacione Christi, et ceteris vitis patrum qui non fuerunt secum simul in tempore, nisi fide narracioni ecclesie adheserit? Oportet enim ex Christi gracia Dei genus fidelium sibi succedere, patribus narrantibus filiis que senserunt, ut patet Deut. xxxii. 7, Interroga patrem tuum, et narrabit tibi. Et hoc innuit sanctus ewangelista: Quod, inquit, audivimus, quod vidimus oculis nostris, et quod manus nostre tactaverunt de verbo vite, annunciamus vobis, I Ioh. i. 1, 2. Unde in premium talis fidei Christus dicit, Beati qui non viderunt, et crediderunt. Quomodo, queso, crederet cathecumenus Trinitatem et alios articulos insensibiles, nisi prius crediderit ex auditu predicantis missi a Deo ad lumen fidei seminandum, ut dicit apostolus, Rom. x. 14–17? Ymmo, ut alias ostendi, non est possibile hominem quodcunque demonstrabile cognoscere ostensive, nisi prius ipsum crediderit; cum noticia quia est oportet precedere noticiam propter quid est, saltem tempore vel natura; et illa prima simplex adhesio est fides qua creditur.

[ENGLISH]

## ¶2 · 376.25–377.13

> [p. 376] Patet eciam per locum a maiori quod elongata a sensibilibus loco, tempore, vel natura, oportet credere; aliter enim negaret infidelis proterviens Scripturam nostram fuisse Christi vel alicuius sancti sentenciam, sed fictum aut apocrifum, nisi mater ecclesia haberet testes sibi succedentes secundum internam inspiracionem Christi, tam doctores quam discipulos informantes. Ideo Psalmo xliv. 17 dicit Spiritus sanctus matri ecclesie, Pro patribus tuis nati sunt tibi filii; unde noticia fidei vocatur noticia specularis, dicente apostolo, I Cor. xiii. 12, Videmus nunc per speculum et in enigmate, tunc [p. 377] autem facie ad faciem. Sicut enim, iuxta perspectivos, contingit per specula vel media diversarum dyafanitatum, quantumlibet parvum per quantamcunque magnam distanciam apparere ex elargicione anguli piramidis radialis: ita contingit fide videre ea que sunt in principio mundi et die iudicii ex fideli narracione fidelium sibi succedencium tam disparium fidei speculorum. Sicut ergo quilibet nostrum carnaliter generatur ex Adam et ceteris patriarchis, ita spiritualiter gignitur ex fide Abrahe et ceterorum patrum, mediantibus quibus fides est ad posteros derivata. Ideo apostolus, Rom. ix. 7, quod gentiles conversi sunt semen Abrahe. Oportet ergo unum membrum ecclesie precedens membro sequenti conum fidei elargire.

[ENGLISH]

## ¶3 · 377.14–378.12

> [p. 377] Et si queratur, que sit maior auctoritas, Scripture sacre sive ecclesie, dicitur, quia Scripture sacre auctoritas non est prestancior quam auctoritas Christi circa ecclesiam, quia ecclesie auctoritas est nulla nisi de quanto emanat a capite suo Christo (ideo dicit apostolus, Rom. x. 17, Auditus autem per verbum Christi): unde proporcionaliter videtur de doctrina Christi et doctrina ecclesie, sicut est de noticia intelectus et noticia sensitiva. Sicut enim in via ementacionis vel ordinis ascendendi, noticia sensitiva precedit intelectivam exposterum, et econtra in via fruicionis vel ordinis naturaliter est; correspondenter fides matris ecclesie est fidei Christi supposita. Et sicut contingit interiorem hominem, sine adminiculo sensuum, de quocunque obiecto noscibili habere noticiam; sic contingit fidelem, per purum instinctum verbi Dei, habere fidem ecclesie, ut patet de Moyse et ceteris prophetis. Et sicut sunt sensus multiplices, a quorum quolibet contingit hominem elaborare noticiam intelectus; sic sunt multe partes ecclesie, a quarum qualibet contingit discere fidem Christi. Quecunque ergo persona fidelis ecclesie, laycus vel clericus, Latinus vel Grecus, masculus vel [p. 378] femella, sufficit ad fidem instrumentaliter ac occasionaliter gignendam, dum tamen sentenciat sensum emanentem a capite. Et sicut contingit in sensibus error, nisi de quanto ab intelectu reguntur; sic contingit error in membris ecclesie, nisi de quanto reguntur a capite. In Scriptura vero sacra, que est unicus liber vite non est error possibilis, licet in nostris codicibus incorrectis, sinistre conceptis, et aliter defectivis, sint errores plurimi. Et patet quod natura, dignitate, et origine precedit influencia Capitis doctrinam ecclesie, licet ipsa per accidens precedat quandoque temporaliter ac inferribiliter infusionem fidei; et sic credere nos oportet ecclesie, qui deficimus a prophetica illustracione.

[ENGLISH]

## ¶4 · 378.13–379.11

> [p. 378] Secunda pars conclusionis patet ex hoc quod necesse est Deum prevenire in accione quelibet creature; ideo non est possibile animum humanum moveri ad credendum aliquid nisi Christus moveat ad credendum. Sed propius accedendo patet quod solum veritas est credenda; Christus est omnis veritas, sicut est omnis entitas; ideo solum Deus est credendus. Sed quia non omnes concipiunt quomodo quodlibet esse intelligibile creature sit Deus, et sic omne quod est creatura, licet non sit quelibet creatura, ideo plus ad homines sit argumentacio: Solum in mandatis Dei obediendum est homini, omnia mandata Dei emanant a capite Iesu Christo, ergo conclusio. Maior probatur ex eo quod solum in illis quibus conplacet Deo obediendum est homini; solum in observancia mandatorum conplacet Deo; ergo solum in observancia mandatorum obediendum est homini. Minor huius ex hoc evidet quod hominem diligere Deum et observare eius mandata (ex proximo capitulo) convertuntur; sed hominem diligere Deum et ipsum diligi a Deo, et per consequens ipsum diligere, convertuntur; ergo solum in observancia [p. 379] mandatorum conplacet homo Deo. Si enim quis observat unum mandatum, observat et quodlibet; et si solvit unum, tunc propter connexionem solvit et quodlibet: sed si placet Deo, observat unum mandatum; ergo si placet Deo, observat eius mandata, et econtra. Non ergo obediendum est homini nisi observando Dei mandata. Ex quo patet ulterius, cum Dei mandata explicantur sufficientissime in sacra Scriptura, eo quod lex Dei est per se sufficiens ad regimen universalis ecclesie (ex proximo capitulo), sequitur quod solum in hiis que fundantur ex sacra Scriptura obediendum est homini.

[ENGLISH]

## ¶5 · 379.12–379.27

> [p. 379] Similiter, cum divisio immediata humanorum operum sit quod vel sunt virtuosa vel viciosa, sequitur quod omne mandatum prelati ad opus sit vel ad opus virtuosum vel ad opus viciosum; si virtuosum, mandatum est fundabile in Scriptura, sed viciosum est repellendum tamquam Scripture contrarium. Argumentum patet eo quod si homo sic viciosus agit quidquam, tunc agit viciose; quia sicut vicium inficit universaliter actus subiecti, sic virtus vivificat, in tantum quod existens in gracia dicitur mereri et orare dormiendo et quomodolibet operando. Aliter enim non ponerent philosophi eutrapoliam virtutem moralem; nec apostolus, I Cor. x. 31, preciperet, Omnia in gloriam Dei facite. Totus ergo modus vivendi caritativi est virtuosus. Ex quo patet quod sicut nemo potest esse neuter quoad virtutem et vicium, sic nulla conversacio hominis potest esse neutra. In virtuosis igitur obediendum est preposito, et in viciosis preceptis resistendum.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 376: *vel* (print = bt) [SUB]
  - 376: *I* (print = bt) [BT-ONLY]
  - 378: *ab* (print = bt) [BT-ONLY]
  - 378: *nisi* (print = bt) [SUB]
  - 378: *que* (print = bt) [SUB]
  - 378: *defectivis,* (print = bt) [BT-ONLY]
  - 378: *nisi* (print = bt) [SUB]
- **Omitted per §3.5 / kept in the English** (margin matter): reference 16. John XX. 29. (376.35).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 375:
17. xxxviii.: cod. 39. 28. Christo: cod. Cristo.
2. Decret. Greg. ix. v. tit. xxxix. 28 ; vol. ii. 899, ed. Friedberg.
9. Decret. U. ca. xxiv. qu. iii. 4 ; vol i. 990: — from Origen, in
Levit. Hom. xiv. 3, in the Latin translation formerly ascribed to Jerom ;
Orig. Opp. ii. 260 a.
15. Decret., 1. c, cap. 7 ; p. 992. The extract from Origen is the same
passage which has jnst before been erroneously attributed to Jerom.
17. V. supra, f. 90 B.

p. 376:
[tesseract, page foot below the text; rough]
Z9. 4.2 X10. 25. Patet eciam: cod. eciam patet.
16. John xx. 29.

p. 377:
25. supfosita : suspla.
I. Cf. Vitellonis Optica, vii. and ix., in Risner's Opticac Thcsaurus.
II. Rom ix.: rathcr ch. iv. 16.

p. 378:
6. error : cod. /wrror, 8. natura (n" a) : cod. nulla (na). 22. argumentacio :
cod. argno. 25. Iwmini: cod. hiis.
6. Licet in nostris codicibus, &c. The qualification is probably sug-
gested by the words of S. Augustin, ep. lxxxii. ad Hieron., 1 § 3 ; which
are in fact quoted below, f. 133 c.
29. V. supra f. 112 a, B.

p. 379:
5. olicdienditm : cod. obidiendum.
9. V. supra, ff. 112 D-II3 C
21. Eulrapoliam : the word {ctitrapdia, tvrpantXia) is given by
Averroes, comm. in Arist. Eth. Nicom. ii. 7 (Arist. Opp. iii. f. 14 a).
Thc Latin version has ' facetudo.'
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 375: Iudicium Dei veritaii, que nec fallit nec fallilur, semper | innititur, iudicium autem ecclesie nonnumquam opinionem sequilur, quam et fallere et falli sepe contingit: propter quod interdum evtnit ut qui ligatus est apud Dominum, apud ecclesiam sit solulus, et qui liber est aput Deum, ecclesiastica sentencia sil nodatus. | Si quis, | si illi | presunt errando quemquam foris misemnt, si ipse aniea non | exiit, hoc esl, si non ita egerit ut mereatur exire, nichil leditur in eo quod non recto iudicio ab hominibus videlur expulsus : et ita fit ut interdum ille quiforas mittitur intus sil, et illa foris i$qui intus videtur retineri. | Cum aliquis, | nemo excommunicatur nisi excommunicetur principaliter a se ipso :
p. 376: sine fide inpossibile est | placere Deo. | Interroga patrem tuum, et narrabit tibi. | audivimus, quod vidimus oculis nostris, et quod manus nostre tactaverunt de verbo vite, annunciamus vobis, | Beati qui non videruni, et credideruni. | Pro patribus tuis nati sunt tibi filii; | through a r r > slass | Vidanus nunc per speculum et in enigmale, tunc | Patet eciam: | eciam patet.
p. 377: auiem facie adfaciem. | semen Abrahe. | Auditus autem^f*™^^ per verbum Christi)
p. 379: 0?nnia in gloriam Dei facite. | Dics formabuntur | et nemo in eis,
```

---

## Chunk 43-f: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-43-f.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-43-f
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "379.28–383.22"
divisions: "cap. 43 (heading 'XLIII.' at 358.0); part 6 of 9, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1022 words; 982 confirmed by Fordham or the vote; 35 runs stood by rule (both witnesses garbled); 5 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n418–n422 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 43, part 6: [TITLE]

## ¶1 · 379.28–380.5

> [p. 379] Similiter, ex parte mandantis, patet quod nichil precipit primo auctoritate propria, et non, ut sic, sibi est obtemperandum, quia Psalmo cxxxviii. 16 dicitur, Dies formabuntur et nemo in eis, vel ut minister Christi vel ut minister diaboli; [p. 380] cum hii duo capitanei dividunt inmediate totum genus hominum: si ut minister Christi, obtemperandum est sibi tamquam habenti auctoritatem emanantem a Capite; si tamquam minister diaboli, resisti sibi debet universaliter: et patet conclusio.

[ENGLISH]

## ¶2 · 380.6–380.29

> [p. 380] Ex istis colligi potest quod nullum papam cum cetu cardinalium citra Christum sit absolute necessarium capitaliter regere ecclesiam sanctam Dei. Primo patet ex hoc quod omnem talem personam sit possibile peccare mortaliter et dampnari (ex proximo dictis), sed tunc non est pars ecclesie, ergo conclusio. Item Deus libere contradictorie dat sua carismata cuilibet Christiano, constituens cum eo, tamquam membro suo, unum corpus misticum; ad nullam talem influenciam requiritur persona hominis disparata; ergo nulla persona Romane ecclesie requiritur tamquam mediamen absolute necessarium ad regulandum ecclesiam. Item caput Christus cum sua lege est per se sufficiens ad regulam sponse sue, ergo nullus alius homo requiritur tamquam sponsus: tunc enim ille foret yperdulia adorandus, mensuraret tamquam Deus accionem spiritualissimam Dei adextra (ut iustificacionem cuiuscunque persone ecclesie), et ad votum suum spectaret dependenter cuiuscunquam virtutis infusio, quia ad beatitudinem habilitacio; quod blasphemum est dicere. Sufficit enim modo, sicut suffecit in primitiva ecclesia, quod Christianus sit in gracia, credendo in Christum, licet nullum aliud caput ecclesie ipsum direxerit. Unde igitur somniatur articulus fidei quod aliud sit caput universalis ecclesie? Scio enim quod non sequitur, ‘Credo ecclesiam catholicam, ergo hos homines.’

[ENGLISH]

## ¶3 · 380.30–381.10

> [p. 380] Confirmatur illud in effectu ex hoc quod Petro cum ceteris apostolis deficiente infideliter in triduo, papa cum suo collegio facto heretico, et tempore medio inter mortem pape precedentis et eleccionem pape sequentis, militat ecclesia [p. 381] sponsa Christi; ergo conclusio. Nec credo aliquem sentire oppositum nisi hereticum vel blasphemum. Ergo absolute necessarium est quod ecclesia Christi non desinat nec ex peccato dyaboli destruatur; sed nulla persona citra Christum absolute necessaria requiritur ad componendum dictam ecclesiam. Persone autem quas Deus elegit, quod est nobis incognitum et contingens, sunt necessarie ex supposicione: sed nemo cui non fit specialis revelacio debet presumere se esse sic electum; licet ex permissione Dei habeat in facie ecclesie quantumlibet pretensam dignitatem.

[ENGLISH]

## ¶4 · 381.11–381.15

> [p. 381] Unde pro dictis doctorum et legum de Romana ecclesia est notandum quod sponsa Christi, que incepit ab origine mundi, et durabit secundum partem militantis usque ad diem iudicii, secundum partem quiescit in purgatorio, et secundum partem triumphabit in celo, extunc integre in perpetuum triumphabit.

[ENGLISH]

## ¶5 · 381.16–381.32

> [p. 381] Ipsa autem sponsa secundum loca que inhabitat capit nomen, et precipue post passionem beati Petri vocatur Romana ecclesia, quia tempore suo et longe post ibi peregrinatur. Ideo sicut quartum imperium (de quo Dan. ii. 40) est imperium Romanorum, sic consenserunt sancti et iura canonica vocare dictam sponsam, secundum quandam excellenciam, Romanam ecclesiam; non negando quin sit ecclesia Indica, Greca, Gallicana, Anglicana, et sic de quibuscunque locis que secundum partem papa inhabitat. Papa ergo, ubicunque fuerit, cum nullam personam citra Christum absolute necessario requirit aliam, non potest ab amore vel auctoritate Christi deficere; et sic de aliis que sancti et leges loquuntur de ecclesia Christi. Ipsa autem ecclesia Novi Testamenti est generacio iustorum que nunc residet in una gente et uno loco, nunc vero in aliis, sicut in tempore Veteris Testamenti; ut ostendit Crisostomus super illo Math., Venient hec omnia super generacionem istam.

[ENGLISH]

## ¶6 · 381.33–382.13

> [p. 381] Unde credere debet catholicus quod nec imperator nec [p. 382] ecclesia universalis nec Deus, deposita sua absoluta, ordinare potest pro eo ipso quo quis succedit post Petrum, vocatus in facie ecclesie Romanus episcopus vel papa, eo ipso sit caput vel pars ecclesie, cui obediendum esset ut ewangelio Iesu Christi. Patet sic: Derogaretur omnipotencie Dei nisi quicunque talis dampnari possit et esse pars corporis dyaboli. Verumtamen pie credere possumus et debemus quod Romanus pontifex sit caput particularis ecclesie, cui obediendum est in terris pre ceteris, de quanto in ipso Christus loquitur legem suam. Si autem homo in honore tali positus non intellexerit istam sentenciam, sed credit maniace quod ab ipso dependet essencialiter regimen universalis ecclesie, opus caritatis foret ipsos instruere.

[ENGLISH]

## ¶7 · 382.14–382.32

> [p. 382] Unde in isto errore laboraverunt pontifices et sacerdotes tempore sinagoge, quos reprobat propheta, Ier. vii. 4: Nolite, inquit, confidere in verbis mendacii, dicentes, Templum Domini, templum Domini est. Posuerunt enim tantam constanciam gentis sue ex dignitate sinagoge, quod Deus non relinqueret eos, quomodocunque peccaverunt, scilicet, ex triplici promissione, ex triplici servorum Dei ministracione vel oblacione, triplicis partis legis observacione, que partes sunt cerimonie, iudicia, et precepta, non peribit gens Iudaica, quomodocunque peccaverit; ignorantes quod condicionaliter facta est eis promissio, ut docet apostolus, Rom. xi. Unde apostolus, videns figuralia legis veteris consumata et tres maneries gentis Iudaice dissipatas, ait, 1 Cor. i. 20, Ubi (inquit) sapiens? ubi scriba? ubi conquisitor huius seculi? Nam sacerdotes et prophete, doctores et scribe, reges et brachium seculare, erant ternarius in quo postponentes legis observanciam et per consequens Dei amiciciam temere confidebant. Unde Ier. xviii. 18: Non, inquiunt, peribit lex a sacerdote, neque consilium a sapiente, neque sermo a propheta.

[ENGLISH]

## ¶8 · 382.33–383.11

> [p. 382] Correspondenter nostri prepositi nunc dicunt, ‘Nonne [p. 383] Christus dicit Petro in persona ecclesie, Luc. xxii. 32, Ego rogavi pro te ut non deficiat fides tua; et Math. ultimo, Ego vobiscum sum omnibus diebus, usque ad consumacionem seculi? et Ioh. xvii. 11, 20, Sancte, inquit, Pater, serva· eos; et sequitur, Non pro eis rogo tantum sed pro eis qui credituri sunt per verba eorum in me.’ Ideo dicunt quod ‘navis Petri fluctuari potest, non submergi,’ ignorantes quod nichil ad illos nisi de quanto servaverint legem Christi: credant ergo in Christum et non sint de mundo, et indubie salvabuntur: et alii sunt filii perdicionis, ut loquitur Scriptura, Ioh. xvii. 12.

[ENGLISH]

## ¶9 · 383.12–383.22

> [p. 383] Quod si obicitur oportere in corpore ecclesie, sicut in humano corpore, esse ordinem membrorum sibi influencium, ut testatur apostolus, Rom. xii. 4-8 et Eph. iv. 16, concedi conclusio debet: sed oportet vocacionem et officii limitacionem quam Christus edocuit observari; scilicet, quod omnes sibi ministrent reciproce ad edificacionem ecclesie in via morum, et eo sit membrum ecclesie maius sive superius, quo in isto officio humiliter ministravimus. Unde repugnat quod contendat circa dignitatem, quod usurpet ad supportacionem sui ecclesie necessitatem, vel quod aspiret ad maioritatem secularem; patet Luc. xxii. 26 et Rom. xii.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 381: *contingens,* (print = bt) [SUB]
  - 382: *ecclesia* (print = bt) [BT-ONLY]
  - 382: *verbis mendacii,* (print = bt) [SUB]
  - 382: *maneries gentis* (print = bt) [SUB]
  - 383: *Non* (print = bt) [SUB]
- **Omitted per §3.5 / kept in the English** (margin matter): reference given to Peter, (383.1).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 379:
5. olicdienditm : cod. obidiendum.
9. V. supra, ff. 112 D-II3 C
21. Eulrapoliam : the word {ctitrapdia, tvrpantXia) is given by
Averroes, comm. in Arist. Eth. Nicom. ii. 7 (Arist. Opp. iii. f. 14 a).
Thc Latin version has ' facetudo.'

p. 380:
30. Pe/ro, &c. : cf. snpra, f. 121 B.

p. 381:
16. Cf. de Ecclesia, iv. pp. 86 seq.
31. S. Io. Chrys. in Mattli. [xxiii. 26] hom. lxxiv. [al. lxxv.] 2;
vol. vii. 716 seq.

p. 382:
9. in terris in cod. bis legitur. 12. ipso: cod. i/sis.
10. Homo, &c. : Psalm xlix. 12, 20 [Vulg., xlviii. 13, 21].

p. 383:
28. Matth. xviii. 20. 30. Isa. xxvi. 2.
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 379: 0?nnia in gloriam Dei facite. | Dics formabuntur | et nemo in eis,
p. 380: Credo ecclesiam caiholicam, | ad dextra.
p. 381: Venienthec omnia super generacionem istam.
p. 382: confidere in verbts mendacn, dicentes, lemplum JJomini, templum Domini cst. | sapiens t ubi scriba? ubi conquisitor huius seculi? | Non, inquiunt, peribit lex a sacerdote, neque consilium a sapiente, neque sermo a propheta.
p. 383: rogavipro te ut non deficiat fides tua ; | Ego ' vobiscum sum omnibus diebus, usque ad consumacionem seculi ? | Pater, serva-eos ; | Noti pro eis rogo tanhnn sed firo eis qui credituri sunt | fier verba eorum in me! | murus et anlemurale, | in omni gente qui timet Deum et operatur iusticiam acceplus esl illi: | sui ecclesie: | ecclesie sui.
```

---

## Chunk 43-g: write to `/Users/wilsonpruitt/wyclif/chunks/civ-dom-1/wyc-civ-dom-1-43-g.md`

### Scaffold

````markdown
---
chunk_id: wyc-civ-dom-1-43-g
work_la: Tractatus de civili dominio, liber primus
work_en: On Civil Lordship, Book I
volume_slug: civ-dom-1
editor: Reginald Lane Poole
year: 1885
pages: "383.23–387.30"
divisions: "cap. 43 (heading 'XLIII.' at 358.0); part 7 of 9, split at the editor's ¶ (CONVENTIONS §1)"
latin_source: B+ (blind transcription, checked against Fordham and the vote)
witnesses: [fordham, iohanniswycliffe0002wycl, latinworks04wycl]
check: "1086 words; 1010 confirmed by Fordham or the vote; 67 runs stood by rule (both witnesses garbled); 9 read on the plate (see Transcription notes)"
italics: none
plates: "archive.org latinworks04wycl, leaves n422–n426 (printed p. = leaf − 39)"
status: draft
---

# *De civili dominio I*, chapter 43, part 7: [TITLE]

## ¶1 · 383.23–384.3

> [p. 383] Sed est inter membra ecclesie et membra humani corporis ista distancia quod membra ecclesie possunt in se reciproce transformari, quod unum membrum potest supplere officia multorum, et quod unumquodque istorum membrorum potest, stante eorum corpore mistico, prescindi vel gratis deficere; eo quod caput huius corporis est Vita prima existens in medio quorum unque duorum vel trium eo ipso quo in nomine suo congregantur. Est enim murus et antemurale, non requirens cor aliud ut influat in membra cetera; sed ut dicit Petrus, Act. x. 34, 35, sine accepcione personarum in omni gente qui timet Deum et operatur iusticiam acceptus est illi: secus est de vita creata quoad suum corpus inperfectum quod naturaliter [p. 384] informat. Et istam sentenciam docuerunt apostoli in diversas terras dispersi, ex pura auctoritate Christi sine requisita auctoritate Petri eorum capitanei populos convertentes.

[ENGLISH]

## ¶2 · 384.4–384.25

> [p. 384] Unde oportet quod omnes Christiani sibi sint reciproce obedientes, et precipue instanti Romane ecclesie, de quanto dirigit secundum regulam legis Christi. In isto ergo errore bestiali fallaciose consequentis cecantur plurimi, ‘Credendum et obediendum est necesse, ergo illi Romano pontifici.’ Non autem nego, sed profiteor, quod obediendum est sibi, sed non nisi in quantum obeditur ecclesie; ymmo in quantum ipse cum suo collegio recipit influenciam a capite ecclesie, qui est Christus, cuius iudicium capiendum est ex hoc quod eius sentencia est fundata ad edificacionem ecclesie in Scriptura sacra, etc. In hoc autem est possibile ipsos ignoranter deficere, et ad tantum attendere civilitati quod credant ecclesiam destrui si dominio civili caruerint; credant maniace quod nichil in ecclesia particulari sit licitum nisi de quanto originatur et autenticatur a sua curia; sed eo ipso quo mandat epistolas, parendum sit illi pari obediencia cum ewangelio; et sic de multis blasphemiis inpossibilibus in quas possibile est ipsos incidere, declinando a religione Christi et preparando ad blasphemiam Antichristi. Non autem assero ita esse, sed sic possibile esse: quo posito, clamo quemlibet Christianum sufficientem debere resistere non solum scissis vestibus sed membris, si oporteat, laniatis.

[ENGLISH]

## ¶3 · 384.26–385.20

> [p. 384] Unde Lincolniensis, in responsione ad litteras Romani pontificis de preficiendo quendam cognatum in canonicum Lincolniensis ecclesie, sic respondet: Mandatis, inquit, [p. 385] apostolicis affeccione filiali omnino devote et reverenter obedio; hiis quoque que mandatis apostolicis adversantur, paternum zelans honorem, adversor et obsto: ad utrumque in racione filiacionis realiter teneor ex divino mandato. Apostolica quidem mandata non sunt nec possunt esse alia quam apostolice doctrine et ipsius Domini nostri Iesu Christi, apostolorum magistri, cuius typum et personam maxime gerit in ierarchia ecclesiastica dominus papa. Ex istis conclusionibus istius sancti, indubie satis provide inculcatis, primo sequitur quod, licet papa dixerit verbaliter vel in scriptis quod quamquam provisionem vel aliam sentenciam mandat fieri auctoritate apostolica, ita fiat ;—sic enim blasphemando asserere, foret innuere papam esse Illum inpeccabilem qui dixit et facta sunt omnia;— oportet ergo in minori capere quod papa sic mandando non discrepat a sentencia apostolica vel Domini Iesu Christi: cuius tamen oppositum est satis possibile; quo contingente papa excideret a papatu, et episcopus pareret mandatis apostolicis atque ecclesie resistendo. Unde Lincolniensis, ubi supra, Non, inquit, est predicte littere tenor apostolice sciencie consonus sed absonus plurimum atque discors.

[ENGLISH]

## ¶4 · 385.21–386.27

> [p. 385] Sic enim scriptum est in littera Lincolniensi directa: Nos per apostolica scripta mandamus, quatenus dictum Fridericum vel procuratorem suum in corporalem possessionem (vel quasi) canonicatus et prebende auctoritate nostra inducatis, et defendatis inductum, contradictores per censuram ecclesiasticam, appellacione postposita, compescendo: non obstantibus aliquibus consuetudinibus vel statutis, iuramentis vel confirmacionibus, auctoritate sedis apostolice seu quacunque alia firmitate roboratis; vel quod dictus Fridericus presens non fuerit ad prestandum iuramentum de observandis consuetudinibus eiusdem ecclesie consuetum; sive si prefato episcopo vel capitulo ipsius ecclesie communiter [p. 386] vel singilatim, seu quibuscunque aliis personis a dicta sede indultum existat, quod ad recepcionem vel provisionem alicuius compelli nequeant, sive quod quivis alius in eadem ecclesia nemini providere valeat; vel quod interdici, excommunicari, aut suspendi non possint per litteras apostolicas sub quacunque forma verborum obtentas vel eciam obtinendas, eciamsi totus tenor indulgenciarum huiusmodi de verbo ad verbum in eisdem litteris sit insertus, sive quibuscunque aliis indulgenciis quibuscunque personis, dignitate vel officio sub quacunque forma concessis a sede apostolica vel eciam concedendis, per quas effectus provisionis huiusmodi possit impediri aliquatinus vel differri; tamen volumus eos ex certa sciencia, quantum ad provisionem factam vel faciendam Friderico predicto in ecclesia Lincolniensi, viribus omnino carere. Ceterum si aliqui predicto filio Frederico vel procuratori suo super premissis, vel aliquo premissorum, se aliquatenus dixerint opponentes; ipsos ex parte nostra citare curetis, ut infra duorum mensium spacium post citacionem vestram personaliter compareant coram nobis, eidem Friderico super premissis legitime responsuri: non obstantibus privilegiis sive quibuscunque indulgenciis personis regni Anglie generaliter vel cuivis alii persone, dignitati, vel loco specialiter a predicta sede sub quacunque forma verborum concessis, quod non possit citra mare seu extra civitatem seu dyocesim suam in iudicium evocari per litteras apostolicas sub quacunque forma verborum obtentas; que privilegia et indulgencias eisdem personis de certa sciencia nullatenus volumus suffragari, et constitucione de duabus dietis edita in concilio generali non obstante.

[ENGLISH]

## ¶5 · 386.28–387.7

> [p. 386] Iste autem est tenor littere quam Lincolniensis dicit non posse esse apostolicam; quia, si bene respicitur, ut inplicatur quod papa sit sicut omnipotens Dominus omnifaciens, vel aliter mandat quod recipiat dictum Fridericum, non obstante quod sit inhabilis, et non obstante quod de iure divino ac privilegio humano ecclesia Lincolniensis debet obstare [p. 387] induccioni huiusmodi. Posset enim esse quod dictus Fridericus esset inhabilis; quod alii humiliori iniuriaretur; quod nunquam laboraret in officio ad quod canonicatus huiusmodi ordinatur; quod episcopus debet esse ex consciencia regulatissima cognoscere inducendum; et, quod maximum est, quod episcopus consenciendo iniurietur piis fundatoribus ac curandis animabus, quas talis prebendarius custodiret.

[ENGLISH]

## ¶6 · 387.8–387.17

> [p. 387] Unde duas raciones satis gravidas facit Lincolniensis ad probandum quod tenor dicte littere non emanat ab auctoritate ecclesie vel capite qui est Christus: Primo, inquit, de illius littere tenore et ei consimilium longe lateque dispersarum superaccumulando ‘Non obstante,’ non ex legis naturalis observande necessitate inducto, staret cathoclismus inconstancie, audacie, procacitatis, et inverecundie menciendi et fallendi, diffidencie cuiquam credendi vel fidem adhibendi, et ex hiis consequenciam viciorum, quorum non est numerus, Christiane religionis puritatem et socialis conversacionis hominum tranquilitatem commovens et perturbans.

[ENGLISH]

## ¶7 · 387.18–387.30

> [p. 387] Patet autem huius deduccio notanti subtracciones ordinacionum et privilegiorum quantumcunque racionabilium propter privatam affeccionem carnalem et preter necessitatem edificacionis ecclesiastice. Ubi, queso, maior inconstancia aut magis frontosa vel fallax illusio, quam hodie concedere communitati vel persone racionabile privilegium seu graciam, et cras sine peccato illius persone vel racione privandi ipsum subtrahere? Deus enim non potest dampnare hominem sine suo demerito, nec potest quidquam uni tribuere auferendo ab alio sine previa racione: quomodo ergo potest hoc papa peccabilis? cum non sit ille de quo verificatur hoc metricum, Sic volo, sic iubeo, sit pro racione voluntas.

[ENGLISH]

## Notes

## Transcription notes

- **Plate readings** (CONVENTIONS §3.4; page · reading · note):
  - 383: *Est* (print = bt) [SUB]
  - 383: *naturaliter* (print = bt) [SUB]
  - 384: *ad* (print = bt) [SUB]
  - 385: *atque* (print = bt) [SUB]
  - 386: *Anglie generaliter* (print = bt) [SUB]
  - 386: *obstante.* (print = bt) [SUB]
  - 386: *Dominus omnifaciens,* (print = bt) [SUB]
  - 387: *induccioni* (print induccioni (double c); bt inducioni wrong) [SUB]
  - 387: *de* (print = bt) [BT-ONLY]
- **Omitted per §3.5 / kept in the English** (margin matter): reference given to Peter, (383.1).
````

### Apparatus (editor's page-foot notes, OCR; line numbers are the printed page's)

```
p. 383:
28. Matth. xviii. 20. 30. Isa. xxvi. 2.

p. 384:
26. Grosseteste's famous letter to pope Innocent iv, 1253, refusing
to induct one Frederick of Lavagna into a canonry at Lincoln to which
he had been preferred by the pope : epist. cxxviii., pp. 432 seqq., ed.
Luard. Dr. Lechler argues that this letter, though plainly intended for
the pope's eyes, was not addressed to him directly, and suggests that
it was written to the pope's agent, who was also named Innocent: Johann
von Wiclif, i. 197 n. 3.

p. 385:
to. guctfftguam .' cod. qtiemguaitt. 19. predicte: cod.pride/n. 20. absonusl
cod. olisonns. 31. capitulo: cod. capitali.
13. Psalm xxxiii. [Vulg. xxxii.] 9.
18. Grosseteste, ubi supra, p. 434.
22. Letter of Innocent iv, usually prefixed to that of Grossetestc and
printcd ibid., p. 432 note.

p. 386:
1. singilatim: cod. sigitatim. 2. ad recepcionem 2da manu in margine
et 17. spacium. 27. concilio : cod. consilio. non obstaute addidi ex exemplari
impresso.

p. 387:
[tesseract, page foot below the text; rough]
12. alterum ztox addidi ex exemplari impresso. observande : cod. observanda.
14. cuiguam : cod, inguam. 19. Propter in margine scriptum 2da manu :
textu Ze»,
30. Juv. Sat. vi. 223.
CIC 2
```

### Italics (the editor's italic runs, OCR, one per |: his quotation bounds, evidence only)

```
p. 383: rogavipro te ut non deficiat fides tua ; | Ego ' vobiscum sum omnibus diebus, usque ad consumacionem seculi ? | Pater, serva-eos ; | Noti pro eis rogo tanhnn sed firo eis qui credituri sunt | fier verba eorum in me! | murus et anlemurale, | in omni gente qui timet Deum et operatur iusticiam acceplus esl illi: | sui ecclesie: | ecclesie sui.
p. 384: per eundem. | auticristi. asserc:
p. 385: apostolicis affecciotie filiali omnino devoie et reverenter oledio | hiis qnoque que mandatis apostolicis adversantur, paternum | zelans honorem, advcrsor et obsto: ad utrumque in racione | filiacionis realiter teneor ex divino mandato. Apostolica quidem | mandata non sunt nec possunt esse alia quam apostolice doctrine et ipsius Domini nostri Iesu Christi, apostolorum magistri, cuius typum etpersonam maxime gerit in ierarchia ecclesiastica dominus papa. | dixii et facta sunt | est predicle liitere tenor apostolice | sciencie consonus sed absonus plurimum alque discors. | Letterof 1 Innocent IV Nos pcr apostolica scripta mandamus, quatcnus diclutn Fridcriproviding kis 1 r * nepheiu 10 a cum vel procura/orem suum in corporalem possessionem { ve ^ c ^,""^ y t/ ^'J"' | canonicatus et prebende auctoritale noslra inducatis, et | defendaiis inducium, contradictores per censuram ecclesiasticam, appeilacione postposita, compesceftdo : non obstantibus aiiquibus consueiudinibus vel staiutis, iuramentis vel confirmacionibus, auctoritale sedis aposlolice seu quacunque alia firmitate roboralis ; vel quod dictus Fridericus presens non fuerit ad prestandum | iuramentum de observandis consuetudinibus eiusdcm ecclesie consuetum ; sive si prcfalo cpiscopo vel capitulo ipsius ecclesie com-
p. 386: muniter vel singilalim, seu quibuscunque aliis personis a dicta | sede indultum exislal, quod ad recepcionem vel provisionem alicuius compelli ncqueant, sive quod quivis alius in eadem ecclesia netnini providere valeat; vel quod in/erdici, excommunicari, aut suspendi non possint per littcras apostolicas sub qua- | cunque forma verborum ob/entas vel eciam obtinendas, eciamsi iotus tenor indulgenciarum huiusmodi de verbo ad verbum in eisdem li/leris sit insertus, sive quibuscunque aliis indulgenciis quibuscunque pcrsonis, dignila/e vel officio sub quacunque forma concessis a sede apostolica vel eciam | concedendis, per quas effectus | provisionis huiusmodi possit impediri aliqualinus vel differri; tamen volumus eos ex certa sciencia, quanlum ad provisionem factam vel faciendatn Friderico prcdicto in ecclesia Lincolniensi, viribus omnino carere. Ceterum si aliqui predicto filio Frederico vel procuralori suo super premissis, vel aliquo premissorum, se 1 | aliquatenus dixeriut opponentes; ipsos ex parte noslra citare curetis, ut infra duorutn mensiutn spacium post citacionem vestram personaliter compareant coram nobis, eidem Friderico super premissis legititne responsuri: non obstantibus privilegiis sive quibuscunque indulgenciis personis regni A nglie generaliler | vel cuivis alii persone, dignitati, vel loco specialiier a predicta sede sub quacunque forma verborum concessis, quod non possit citra mare seu extra civitatem seu dyocesim suam in iudicium evocariper litteras apostolicas sub quacunque forma verborum obtentas ; que privilegia et indulgencias eisdem personis de certa | sciencia nullatenus volumus suffragari, et constitucione de duabus dietis edita in concilio generali non obstan/e. | non obs/an/e | non obs/an/e
p. 387: illius /iiiere"- | tenore et ei consimilium longe laleque dispersarum superaccumu- | lando ' Non obstante,' non ex legis naturalis observande necessitate | inducto, staret cathoclismus inconslancie, audacie, procacilatis, et inverecundie ?nenciendi et/allendi, diffidencie cuiquam credendi vel | fidem adhibendi, et ex hiis consequencium viciorum, quorum non | est numerus, Christiane re/igionis puritatem et socialis conver- | sacionis hominum tranquilitatem commovens etperturbans.
```


## Runs that stood by rule (B+), for your transcription notes
Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk's
transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the
transcriber alone: say so.
- **43-d** (pp. 371–375): p. 371 *quod*; p. 371 *negacionem*; p. 371 *in gracia;*; p. 371 *et*; p. 371 *eligere*; p. 371 *in*; p. 371 *eligere*; p. 371 *acceptantes*; p. 371 *sunt*; p. 372 *sophistica*; p. 372 *similia*; p. 372 *nullo*; p. 372 *huiusmodi,*; p. 372 *tali*; p. 372 *membris*; p. 373 *idem*; p. 373 *multe*; p. 373 *capiendi*; p. 373 *errantem*; p. 373 *gravissime,*; p. 373 *12–15),*; p. 374 *pastorem*; p. 374 *dispergentur*; p. 374 *amantes*; p. 374 *Luciferina superbia. Apostoli*; p. 374 *ipsum*; p. 375 *veritati,*; p. 375 *fallitur,*; p. 375 *sequitur,*; p. 375 *evenit*; p. 375 *solutus,*; p. 375 *qui*; p. 375 *miserunt,*; p. 375 *antea*; p. 375 *est,*; p. 375 *videtur*; p. 375 *qui foras*; p. 375 *qui*
- **43-e** (pp. 375–379): p. 375 *veritati,*; p. 375 *fallitur,*; p. 375 *sequitur,*; p. 375 *evenit*; p. 375 *solutus,*; p. 375 *qui*; p. 375 *miserunt,*; p. 375 *antea*; p. 375 *est,*; p. 375 *videtur*; p. 375 *qui foras*; p. 375 *qui*; p. 376 *Quomodo,*; p. 376 *sensibilibus*; p. 376 *celo*; p. 376 *gracia*; p. 376 *I*; p. 376 *viderunt,*; p. 376 *crediderunt.*; p. 376 *quodcunque*; p. 376 *sensibilibus loco,*; p. 376 *Videmus*; p. 376 *enigmate,*; p. 377 *autem*; p. 377 *quibus*; p. 377 *autem*; p. 377 *enim in*; p. 378 *origine*; p. 378 *influencia*; p. 378 *doctrinam*; p. 378 *licet*; p. 378 *Sed*; p. 378 *quodlibet*; p. 378 *intelligibile*; p. 379 *agit quidquam,*; p. 379 *I*; p. 379 *Omnia*; p. 379 *primo auctoritate propria,*; p. 379 *Dies*
- **43-f** (pp. 379–383): p. 379 *agit quidquam,*; p. 379 *I*; p. 379 *Omnia*; p. 379 *primo auctoritate propria,*; p. 379 *Dies*; p. 380 *capitaliter*; p. 380 *Primo*; p. 380 *dampnari*; p. 380 *sufficiens*; p. 380 *requiritur*; p. 380 *ille*; p. 380 *yperdulia*; p. 380 *catholicam,*; p. 380 *collegio*; p. 380 *precedentis*; p. 380 *eleccionem*; p. 381 *in purgatorio,*; p. 381 *Greca, Gallicana, Anglicana,*; p. 381 *Venient hec*; p. 382 *Petrum,*; p. 382 *in*; p. 382 *ipso*; p. 382 *vel pars*; p. 382 *Iesu*; p. 382 *Nolite,*; p. 382 *templum Domini est.*; p. 382 *gentis*; p. 382 *scilicet,*; p. 382 *triplici*; p. 382 *veteris*; p. 382 *i.*; p. 382 *(inquit)*; p. 382 *et brachium*; p. 383 *tantum*; p. 383 *pro*; p. 383 *per*; p. 383 *in Christum*; p. 383 *officii*; p. 383 *antemurale,*; p. 383 *aliud*; p. 383 *influat in*; p. 383 *acceptus est*
- **43-g** (pp. 383–387): p. 383 *tantum*; p. 383 *pro*; p. 383 *per*; p. 383 *in Christum*; p. 383 *officii*; p. 383 *antemurale,*; p. 383 *aliud*; p. 383 *influat in*; p. 383 *acceptus est*; p. 384 *nisi in quantum*; p. 384 *collegio*; p. 384 *ecclesiam*; p. 384 *nichil in*; p. 384 *originatur*; p. 384 *sic*; p. 385 *affeccione*; p. 385 *devote*; p. 385 *obedio;*; p. 385 *quoque*; p. 385 *adversor*; p. 385 *racione*; p. 385 *Apostolica*; p. 385 *dixit*; p. 385 *discrepat*; p. 385 *predicte littere*; p. 385 *per*; p. 385 *quatenus dictum Fridericum*; p. 385 *procuratorem*; p. 385 *(vel*; p. 385 *auctoritate nostra*; p. 385 *defendatis inductum,*; p. 385 *appellacione*; p. 385 *compescendo:*; p. 385 *aliquibus consuetudinibus*; p. 385 *statutis,*; p. 385 *auctoritate*; p. 385 *apostolice*; p. 385 *roboratis;*; p. 385 *eiusdem*; p. 385 *prefato episcopo*; p. 386 *singilatim,*; p. 386 *existat,*; p. 386 *nequeant,*; p. 386 *nemini*; p. 386 *interdici,*; p. 386 *litteras*; p. 386 *obtentas*; p. 386 *totus*; p. 386 *litteris*; p. 386 *personis, dignitate*; p. 386 *aliquatinus*; p. 386 *quantum*; p. 386 *faciendam*; p. 386 *predicto*; p. 386 *procuratori*; p. 386 *dixerint*; p. 386 *nostra*; p. 386 *duorum mensium*; p. 386 *legitime*; p. 386 *specialiter*; p. 386 *Fridericum,*; p. 386 *obstante*; p. 386 *obstante*; p. 387 *ecclesie vel*; p. 387 *littere tenore*; p. 387 *lateque*; p. 387 *inconstancie,*; p. 387 *procacitatis,*; p. 387 *menciendi*; p. 387 *fallendi,*; p. 387 *consequenciam*; p. 387 *religionis*


## Poole's textual readings: read them from the plate strips
The apparatus text given above for each page is the scans' OCR. It keeps Poole's English commentary but has
LOST most of his small-type Latin readings block (the first lines under the text: "10. pro conversionis
suspicor conversi", "22. xxxvii.: cod. 3a", "4. non 2da manu additum"), so "(none)" or a commentary-only
apparatus above does NOT mean there are no readings. For EVERY page of your chunks, read the strip
`text/civ-dom-1/readings_strips/pNNN.jpg` (NNN = page, three digits; one Read per page): it starts just
under the page's last line of Latin. The strip decides; apply the card's apparatus rules to what it shows (a
reading that changes the sense gets a T note; 2da manu per the card). If the block runs off the strip's foot,
open the full plate `text/civ-dom-1/raw/leaves/nLLLL.jpg` (LLLL = page + 39, four digits).
