# RESUME — *De apostasia* (ed. M. H. Dziewicki 1889; queue 7; B+)

*Read this first in a new session, then `WORKFLOW.md` (§ B+, stages) and `BT-VOLUME.md`. Wilson 2026-12-01:
"opus go with de apostasia" (Opus coordinator; Sonnet transcribers as on earlier volumes).*

**Estimate ≈ 16.5M** (B+ ≈ 2.6M at ≈10K/page · stage 7 ≈ 10.6M at ≈152/Latin word · stage 9 ≈ 3M), from
*De officio regis*'s measured rates (77.9K words → 18.3M).

## Stages 1–2 DONE 2026-12-01 (free)
- **Volume:** archive.org `latinworks01wycl`, **leaf = page + 39** (visual: p. 61 = n0100; p. 1 = n0040, p. 254 = n0293).
  Text pp. 1–254, seventeen chapters (`CAPITULUM PRIMUM.` …), ending *Explicit Tractatus de Apostasia …*; the index
  follows from n0294. Front matter (Dziewicki's Introduction) n0005–n0039: read it for the headnote.
- **Witnesses:** 4 scans (`latinworks01wycl`, `iohanniswyclift00wyclgoog`, `iohanniswycliftr09wycl`, and
  `tractatusdeapost00wycl` = Boston College scan of the 1966 reprint, ADDED to the catalog this session); a fifth,
  `iohanniswycliftr0000wycl_i9c5`, is lending-only (OCR private). **No Fordham.** Vote: 70,004 pivot words, mean
  voters 3.9, **R1 82.8%, THIN 2.5%**: far stronger than *Civ. dom.* (2.6 / 59.6% / 34.8%), near *Off. reg.*
  (WORKFLOW: "a volume with no Fordham at all is untested": watch the bplus queue for it.)
- ⚠ The first vote ran before `BPLUS` was touched and wrote `text/apostasia/p*.la.txt`; those were deleted and the
  vote re-run in B+ mode (output in `vote/`).
- **Margin:** Dziewicki's English side-note summary, 10,137 OCR lines (`sidenotes/apostasia.tsv`) → **dropped by
  default** as *De incarn.*, *Civ. dom.*, *Off. reg.* (`META[...]['sidenotes']=False`, headnote says so once), unless
  Wilson reverses.
- **Editor's conventions** (for the card): apparatus keyed by LINE, two tiers (readings; sources, e.g. *Decr. Grat.*);
  readings cite sigla A–F (Introduction: check which MSS; title page of the 1966 reprint names Vienna 1343 and 3935);
  folio sigla + `|` bars; scripture references in the line-number margin; margins alternate by page parity.

## Stage 2B (Sonnet transcription): ▶ NEXT / in progress — see below
- Running 2026-12-01: Sonnet transcribers, 10 pp. each (≈102K/agent measured). Reports so far — check at the plate pass:
  p. 28 printed line numbers may sit one line off in the first 8 lines (agent kept the printed positions); p. 28 two
  centred verse lines (*Quisquis amat … / Hanc mensam …*), "Frater igitur" (l. 36) maybe a ¶; p. 4 l. 1 *iñ*, p. 10 l. 1
  *Prõ* written without the tilde (abbreviation marks? see bplus); pp. 9 and 53 a margin numeral "I." beside a line
  (left out); p. 51 `,,quod` (double-comma opening quote) copied. Folio bars left in by the pp. 31–40 agent: harmless
  (bplus strips ` | `).
  More: p. 19 chapter II has a second heading `# De Symonia Religiosorum.` (chapter titles? check other chapters);
  heading lines are NOT counted on pp. 1, 19, 55 but ARE on p. 46 (agent checked against the apparatus keys); p. 49
  l. 26 *esssse* (print or speck? plate); p. 15 marker `41|` printed one line above the last; p. 11 `10` not printed
  (siglum there). Joined mid-word folio bars (*le|gem*, *apo|stasie*, *spo|liabunt*).
  More: single capital letters in the margin (B., C., E., G., H., I.: pp. 9, 53, 63, 65, 67, 68, 69) left out as margin
  marks; what they key (index? Dziewicki's divisions?) — check the Introduction for the card. Line numbers are often
  NOT printed where a siglum stands level (pp. 11, 63, 68, 69). Printer's signatures (`5`, `5*`) at the foot, out.
  More: p. 82 heading written `CAPITULUM SEPTUM.` (print or slip for SEPTIMUM? plate); p. 87 four verse lines (*Hic presens testatur dies* …); pp. 72/77/73/3 bar-gaps and pp. 79/80 split words joined by the coordinator.
  More: p. 151 *religionis* printed STRUCK THROUGH (plate; how to render?); heading counted as line 1 on pp. 46, 71, 82, 92, 103, 119, 132, 151, 165, 180, 193 (not on 1, 19, 55): bplus counts lines on the transcription anyway. Chapter subtitles: II *De Symonia Religiosorum*, VIII *De multiplicacione corporis Christi*.

## Stage 2B transcription DONE 2026-12-01 — 26 Sonnet agents ≈ 2.7M (≈104K each, ≈10.6K/page)
- Coordinator fixes (plate-checked): p. 122 two printed lines merged → split (*ad* / *concludendum … sit* / *accidens …*);
  pp. 170, 212, 182 markers one line late → realigned; p. 15 printed `41` stands one line high (the apparatus key
  *41. sectarum* puts line 41 on the last line) → marker dropped, the count stands; p. 28 the print's own numbering
  (verse lines) stands. Folio-bar word splits joined (pp. 72, 79, 80, 101, 106, 111) and bar gaps before punctuation
  closed on every page. p. 238 *comparacione* kept (3 of 4 scans; the print's *con.paracione* is a blemish).
- bplus run 1: 71,464 words; 66,993 supported; 2,398 ruled (999 runs: AUDIT them, no Fordham); queue 888
  (BT-ONLY 306, SUB 582) → crops.
- Rule-accepted long runs (8 runs, 1,128 words where the vote is side-note garbage: pp. 1, 13, 15, 23, 43, 70, 97, 139)
  checked by the coordinator against each scan's raw OCR directly: all but ~39 words supported; pp. 1, 13, 23 read on
  the plate: print = bt. ⇒ lesson for no-Fordham volumes: "ruled" can hide whole pages; diff long ruled runs per scan.
- Crops: 111 sheets (888 items), 4 Sonnet readers → `bplus_decisions.part1–4.tsv` → merge → bplus run 2.
- Card notes from the Introduction (OCR n0005–n0039, columns scrambled; read the plates for the card): the title in
  red on A f. 37 reads *tractatus de apostasia, liber XI* (= book 11 of the *Summa*); Shirley's catalogue entry
  corrected; A = the best MS (B "serves on many occasions" to correct A; C and D least useful); A is in the same
  collection as the MS of Poole's *De civ. dom.*; Vienna CCXCII ff. 37–124 etc.
- ⚠ Crop readers shared a scratch file name (`dec.txt`) and one overwrote another (part1 rebuilt sheets 1–4). Next brief: "keep working notes in a file named for your part (`dec.partN.txt`)".

## ✅ Stages 3–6 DONE 2026-12-01 — the Latin is established, 63 scaffolds, CARD written
- Crop read: 4 Sonnet readers ≈ 0.8M, 887 rows; **15 transcription errors** (habitus, Yehenne, Christi, excideret,
  secundo, seducti, quocienscunque ×2, benediccionem, salvatoris, fundamento …), the rest print = bt. p. 49 *esssse*
  and p. 230-ish *sculptite* are the print's misprints (kept). bplus run 3: **queue 0**. Audit of the 999 short ruled
  runs: OCR noise only.
- `chapters.py` META entry added: 63 chunks `01-a … 17-e`; 0 boundaries without a stop. `italics.py`: 279 runs (only
  61 of 306 running heads read: page numbers may drift).
- Introduction read on the plates (pp. iii–vii): six MSS A–F (A Vienna 1343 = copy-text; B Vienna 3935; C Prague
  Chapter C 73; D Prague Univ. III F 11; E Prague Univ. III G 11; F TCD C.1.24); **E and F stop after ch. II**;
  Dziewicki dates the work **1383** (Despenser's crusade, *cruciatum langwidum*); book XI of the *Summa*. All in CARD.
- LEDGER prefix for this volume: **A** (`A01a-1`).
- ▶ Stage 6 first chunk: 01-a translating (Opus, brief `_briefs/apostasia-01-a-01-a.md`); then review in session,
  card fixes, then stage 7 waves (3–5 chunks per brief, one brief at a time).

## Stage 7 in progress (Opus translators, Sonnet connectives, Opus ledger; plan `WAVES.md`, 19 waves W2–W20)
- ⚠ **bplus.py fix (2026-12-01):** a decision reading that spans a heading and the first body words gave every word
  the first token's properties (heading, ¶, line): chapters I, VI, XII, XV lost *Restat* / *Sed obicitur* / *Restat* /
  *Inter 4ᵒʳ* into the heading. Now a reading of the run's own length keeps each token's own. Scaffolds rebuilt
  (`chapters.py --force`; 01-a re-spliced by hand, headings unchanged).
  ⚠ **Earlier volumes, same bug (NOT applied — they are live):** a re-run shows lost ¶ breaks inside multi-word
  readings in *De euch.* (pp. 173, 192, 283) and *Civ. dom.* I (pp. 400, 404–406), and *De incarn.* p. 13 *Ex istis …*
  joined to the argument line (the word is present in the live chunk). Cosmetic; a close-out item for those volumes
  (re-run bplus, then `relatin.py --also` and re-key the ¶ headings by hand).
  ✅ 2026-12-29: all six ¶s split in the chunks (plates read); every ¶ in every bt now has its chunk ¶. *De incarn.* p. 13 not touched.
- 01-a reviewed in session (W1): supply fix (*de multis* = later popes), *redditus elemosinarii* = revenues of alms,
  card rule "variants: list, don't note" (01-a ran 1 note / 31 words). Glossary rows: apostasia, blasphemia, religio
  (Christ's), habitus corporalis, redditus elemosinarii. Ledger A01a-1…18 in LEDGER.md.
- Tooling ported from *Off. reg.*: `wave.py`, `coord.py` (prefix A), `_connectives/`, `_verify/apply.py`, `WAVE-PROMPTS.md`.
- W2 done 2026-12-01 (01-b–01-d, Opus ≈ 0.28M; bt p. 13 *dubii* fixed + 6 decisions re-keyed; 18 glossary rows). W3 translating; W2 ledger + connectives running.
- W3–W5 done 2026-12-01 (02-a … 04-b). bt fixes: p. 28 fleck, pp. 33/36 bar splits (decisions re-keyed each time). Rulings: *in seculo* = in the world; *incepcio* (university) inception; 2 Tim 3:6 *penetrant* exception; connectives: *sed* after a (quasi-)negative = "but", never "rather". Measured W1–W5 ≈ 2.7M for ≈ 17K words (≈ 155/word incl. checks): on estimate.
- W6 done: bt fixes p. 71 *fructibus* (my earlier fix looked on p. 72), p. 74 *obsecro*, p. 64 speck; the p. 71 decision now keeps per-token ¶ (bplus fix) → 06-a ¶1 split into three by hand at *Hic dicitur* / *Ideo illum* (print ¶s). A whole-volume split-word scan (lexicon join test) found no others.
- W9 checks: *De divinis officiis* = Rupert of Deutz throughout (card line added). A09b-4 *recreetur in melius* untraced; Wyclif cites it again at p. 129 (10-c): keep that note consistent at the W10 ledger check.
- Close-out: reopen A07a-6 ("quantity is not active") with A12a-5's find: Averroes on *Phys.* IV.8, Junta vol. IV (archive.org ARes12517). Untraced so far worth one more look at close-out: A01a-4, A02f-3, A07a-3/4, A08a-1, A10a-6/7, A11a-4/6/8.
- Close-out: A12c-2 found Egidius = Giles of Rome, *Theoremata* prop. 39 → re-check A10a-6 (the 10-a Egidius words) there; K01a-1 (*Trialogus* p. 248 = IV.2) can be upgraded; A13a-8 (the *Firmiter* gloss) needs a plate reading of the 1582 glossed Decretals scan (OCR unreadable).
- W16 note: the September Ember Wednesday secret (*ex terre fructibus*, p. 228, 16-f) = Gelasian, PL 74, 1178B (A13c-9).
- W6–W19 done 2026-12-01 (05-a … 17-c); W20 (17-d, 17-e) translating. bt fixes each wave (bar splits, flecks, a lost *se*); decisions re-keyed each time; apparatus.json patched from the plates for pp. 233, 241, 247. Card gained the *De divinis officiis* line (Rupert of Deutz, with the ps.-Alcuin caveat at 225).
- ▶ After W20 + its checks: stage 9 close-out (as *Off. reg.*: Wilson chose "A" = all chunks, Sonnet readings + Opus verify ≈ 3.4M); the close-out list in this file (A07a-6, A10a-6, A13a-8, K01a-1, untraced rows); headnote's `[verify]`s; then stage 10 (site: works entry, READ_NOW, home card, About section) and Wilson's push + deploy OKs.

## ✅ Stage 7 DONE 2026-12-01 — all 63 chunks translated, every wave checked (connectives + ledger) and applied
- 20 waves (Opus translators ≈ 5.7M; Opus ledger checks ≈ 4.0M; Sonnet connectives ≈ 1.7M) ⇒ stage 7 ≈ 11.4M; with
  B+ ≈ 3.5M the volume so far ≈ 15M (estimate 16.5M incl. stage 9 ≈ 3M ⇒ projected ≈ 18M if stage 9 runs on all chunks).
- LEDGER A-rows: 487 (413 verified incl. corrected, 39 editor, 35 untraced). Notable: Wyclif's *De divinis officiis* = Rupert
  of Deutz (once ps.-Alcuin c. 40); "Arnulf" = Ernulf of Rochester; "Anselm" letter = William of St-Thierry; Egidius = Giles
  of Rome; *De veritate theologie* = Ripelin's *Compendium*; several corrections of the editor's feet.
- ~20 source-backed emendations of ours (T notes), each where the print will not construe.
- ▶ NEXT: stage 9 (Wilson to choose scope: all chunks as *Off. reg.*, or the long/dense only) → close-out list above →
  headnote `[verify]` → stage 10 site → Wilson's push + deploy OKs.
- Close-out conform (stage 9): *nimis* = exceedingly (ruled W10) — sweep all chunks for 'too' renderings of *nimis* (R02 found 04-a ×4); *presciti* first-occurrence G note (R02).
  Also conform: *vacuum* = void (W11; 08-b has vacuum/vacuities), *predicacio secundum causam* = by cause, *sensus* (of words) = meaning, *difficultare* = encumber — sweep chunks translated before each ruling.
  + *obicitur/arguitur per* = by appeal to; *illudere* = delude; *humanitas* = the humanity; *sensus* (of words) = meaning (standing rows) — the conform sweep runs AFTER all § V verify passes (one Opus agent, all 63 chunks, GLOSSARY rows listed).
  + *ineptus* = inept, *cautela* = wile, *subici* + dat. = is the subject of (R06).

## ✅ Stage 9 DONE 2026-12-01 (Wilson: long/dense chunks only, ≥ 1,200 Latin words: 29 chunks, 7 batches)
- 7 Sonnet readings (≈ 1.2M) + 5 Opus verify-and-apply (≈ 0.55M): 2 error rows (04-a *nimis* "too" → "exceedingly"; 16-b
  concessive *cum* "since" → "though"), ~120 weak rows, every row ruled in `_review/REVIEW-R0n.md`.
- Glossary conform sweep (Opus ≈ 0.24M, `_review/CONFORM.md`): ~100 renderings/tags across all 63 chunks to standing rows
  the translators had missed (*nimis*, *sensus* / *sentencia verborum*, *arguitur / obicitur per*, *illudere* …).
- Ledger close-out (≈ 0.14M): A07a-6, A10a-6 (Giles, *Theoremata* 41), A13a-8 (1584 page image), K01a-1 verified; A09d-4 in part.
- *inercia* = ineptitude ruled. **Volume total ≈ 17M** (estimate 16.5M).

## ▶ Stage 10 (site): BUILT locally, NOT pushed, NOT deployed
- `site/build.py`: works entry (Dziewicki, c. 1380, leaf + 39, title_re with optional chapter title), READ_NOW, home card,
  caption "Eight", About section; scrub() strips A ids and "as LEDGER …". Built 63 chunks / 254 page anchors; dist grep clean.
- ⬜ Wilson's OKs: `git push origin main`; then `cd ~/wyclif/site/dist && npx vercel deploy --prod --yes --scope
  wilson-pruitts-projects` (one deploy; check with `npx vercel ls wyclif --scope wilson-pruitts-projects`; never re-run).
  The deploy also carries the 2026-12-01 *De eucharistia* headnote fixes, the About/home 7→8 listing, and K01a-1's note.

## ✅ Stage 10 DONE — LIVE 2026-12-01 at wyclif.wrootpress.com/apostasia/
- Pushed 386c9f75; deployed once (Wilson: "Push and deploy"): `dpl_BjvYUPX75qdCK4RWARwGHrAx1RUD`, READY; /, /apostasia/, cap/1/a, cap/17/e, /about/, /eucharistia/ return 200; home reads "Eight are ready".
