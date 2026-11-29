# RESUME — *De officio regis* (ed. A. W. Pollard & C. Sayle 1887; queue 6; B+)

*Read this first in a new session, then `WORKFLOW.md` (§ B+, stages) and `BT-VOLUME.md`. Wilson 2026-11-28:
"Opus go" (Opus coordinator; stop before the transcription burn).*

## Stages 1–2 DONE 2026-11-28 (free)
- **Volume:** archive.org `latinworks18wycl`, **leaf = page + 35** (plate: p. 66 = n0101). Text pp. 1–281, ending
  *Finitur, De Officio Regis.* Twelve chapters; ch. I unheaded (p. 1 has the title only).
- **Old prep (2026-09-28) replaced:** its witness streams were moved to `~/wyclif-old-prep/` (not deleted); the old
  `pNNN.la.txt`/`check.tsv` are still in git and will be overwritten by `bplus.py`. The "pp. 26, 66 gaps" of the
  old prep are gone: both pages vote whole.
- **Witnesses:** 6 scans (`latinworks18wycl`, `bwb_T5-ARL-070`, `iohanniswyclift02wyclgoog`, `iohanniswycliftr08wycl`,
  `tractatusdeoffi00saylgoog`, `tractatusdeoffic00wycl`) + Fordham for the whole text. Vote: 79,582 pivot words,
  **mean voters 6.9, R1 84.5%, THIN 0.37%**: far stronger than *Civ. dom.* (2.6 / 59.6% / 34.8%). Plate queue 1,364
  (not used under B+). The vote lost the heads of ch. III and IV; the transcription will carry them.
- **Margin:** English side-note summary, 8,028 OCR lines (`sidenotes/officio-regis.tsv`) → **dropped by default**
  as *De incarn.* and *Civ. dom.* (`META[...]['sidenotes']=False`, headnote says so once), unless Wilson reverses.
- **Editors' conventions** (for the card): two MSS, **A** and **B** (`visibilia, B.`); apparatus keyed by raised
  FIGURES (as Harris), so `^N` matters; `*` + margin siglum = MS folio change; margins alternate by page parity,
  and folio sigla share the margin with the line numbers (see `BT-VOLUME.md`); editors' brackets inside words.
- Page images fetched: `text/officio-regis/raw/leaves/` n0036–n0325 (pp. 1–290).

## Stage 2B (2026-11-28, Sonnet): transcription DONE — 28 agents ≈ 2.85M (≈ 10.1K/page)
- Coordinator fixes, all logged in `text/officio-regis/bt_normalised.tsv`: degree sign / ordinals normalised (`°`,
  `ᵃ`); line-end markers → prefixes (pp. 52, 58, 60, 142–150); 2 stray accents; *sacram^3entum* → *sacramentum^3*;
  p. 172 *libe\*randi* joined; 3 missed ¶ (pp. 90, 124, 206; plate). ¶ check: the vote's `para` flags are mostly
  margin/apparatus noise; 5 plausible misses, 3 real. More indents may be missed (readers saw few): cosmetic.
- bplus run 1: 77,926 words, 77,793 supported, 16 ruled (audited: 3 were format slips, fixed), queue 109
  (AGREE 51, SUB 41, BT-ONLY 17, OMIT 0) → 14 crop sheets, one Sonnet reader + an 11-page line-marker check.
- **p. 13: a manuscript gloss** (*Glossa inferiori margine fol. 4 b c prima manu scripta*, ~25 lines small type) left
  out of the column; the vote may carry it (OMIT queue). Also **p. 100** (*In inf. marg. ad fol. … alia manu scripta est:
  Qui autem attendunt …*, inside footnote 3). p. 100 last line *Sed 1ᵃ. 9. 1ᵃ.* (= *q.*?) to the plate if bplus queues it. ⬜ Card: render as a T note or a boxed gloss?
- Transcriber doubts: p. 14.25 *seculario*/*secularo*; p. 69.4 `[?wltfacere]`; p. 18 empty `[ ]` as printed.
- **p. 46.5 *Habito*: a chapter opening with NO printed heading** (small caps; = ch. III?). ⬜ chapters.py needs a
  manual split there; check the vote's missing III/IV heads against this.
- p. 60's agent ran `sed` over ALL bt/ pages (removed a space after an opening ‘); harmless, rule added to BT-VOLUME.
- Some agents left out markers they could not see (pp. 11, 53, 54, …): fine, bplus counts lines itself.
- ⬜ Marker sweep after 2B (count lines above each marker): p. 6 `20|` sits on the 19th line, p. 35 `10|` on the 11th, p. 151 `20|` on the 21st, p. 206 `5|/10|/20|` on the 6th/11th/21st
  (both put level with the printed number; either a print slip or a lost line: read on the plate).
- Printed blank brackets `[ ]` (pp. 5, 7, 18) and editors' supplies (`Act. x[xv]` p. 9) copied as printed.
- **p. 207** fn 2, gloss in MS B (*Nota: Non intelligo plane quomodo domus vel ager …*, ~20 lines).
- p. 135 fn 3: *Hinc … usque ad finem col. 29 d. nihil scriptum est* (a blank in the MS; a T note for the card).
- ⬜ After 2B: normalise the degree sign (`°`/`º`/`ᵒ` all used) — check what bplus expects first.
- p. 142 *luce vio* (degree sign lost? = *vi°*); p. 146.2 *et-tamen*; p. 148 Greek *Κλῆρος* (Greek script, keep).
- p. 160: figure `^4` after *se* where the apparatus keys 5 (print's slip?); p. 165 `[?tabellionem]` (print *tabeliionem*?).
- ⬜ ¶ check: pp. 221–230 have only 2 ¶ (reader saw no indents); compare ¶ counts per page with the vote's `para`
  flags and read the outliers on the plate.
- p. 214: the two † (`† viventium`, `proprietarie †^5`) bound the run A omits (foot: *†† om. A*), not a crux (W18); kept as printed.
- ⬜ After 2B: grep bt/ for non-Latin characters (a Cyrillic `і` slipped into p. 61, fixed).

## ✅ Stages 2B–6 DONE 2026-11-28 — the Latin is established, 58 scaffolds written
- **Crop read** (1 Sonnet agent, ≈ 0.26M): 109 items, bt wrong on 38 (incl. the reader "correcting" the print:
  *michi* ×6 where the print has *mihi*, *obligaciones* for the printed *obligaciores* ×2, *dividunt/divident*,
  *sententiam*, *excommunicacionem*, *digitos*, *dirrecte*, *agittatam*; and the coordinator's own normaliser
  turning the word *vivo* into `viv°`, reverted). Coordinator overrode 1 (p. 1 title IS printed). Queue 0.
- **Line markers:** 7 plate-checked (`marker_check.tsv`) + their pages' later markers moved (p. 24 confirmed);
  the residue is the print's own irregularity (pp. 6, 35, 52, 74, 118, 147, 151, 206, 247) and heading pages.
- **Totals 2B:** 77,910 words; ≈ 3.1M tokens (28 transcribers ≈ 2.85M + crop read 0.26M), vs 2.8M + 0.1–0.4M est.
- **Scaffolds:** `chapters.py` gained `unheaded` (ch. III at 46.5) and a `[CAPITULUM` bracket fix. 12 chapters,
  58 chunks `01-a … 12-e` (ch. 11 is ONE chunk). ⚠ **8 chunks run 10–16 printed pages** (02-a, 03-c, 04-a, 04-b,
  06-g, 07-d, 11, 12-d: 2.7–4.4K words) because the edition prints long unbroken paragraphs (p. 250 checked on
  the plate: no indents). Kept whole (CONVENTIONS §1 splits only at ¶). Briefs: give a long chunk its own agent.
- italics.py: 1,222 runs. boundaries.py: 1 (12-e ends *AMEN*, as printed). The closing *Finitur, De Officio
  Regis* is a heading, not in the body: add it as 12-e's last ¶ at close-out (as *Civ. dom.*'s explicits).
- **Card:** `CARD.md` DRAFT from *Civ. dom.*'s, rewritten for A (Vienna 4514, base) / B (Vienna 3933, better,
  glosses), figure-keyed apparatus, editors' brackets and †, B's glosses as R notes, ledger prefix **O**,
  headnote in `01-a`. Intro (pp. xxviii–xxx) read: date 1379.

## Stage 7 in progress (Wilson 2026-11-28: "keep whole and keep going"; Opus translators, Sonnet connectives, Opus ledger)
- Plan and status: `WAVES.md` (23 waves). Tooling copied from *Civ. dom.*: `wave.py` (brief + stood-by-rule runs),
  `coord.py` (ledger rows + glossary rows + card line; prefix **O**), `_connectives/`, `_verify/apply.py`, `WAVE-PROMPTS.md`.
- **First-chunk review of 01-a DONE** (coordinator, in session): 4 fixes (garbled *duarum naturarum utraque*, margin-matter
  OCR junk, wrong stood-by-rule runs, a variant called "garbled" that is A's own reading); card gained B's red marginal
  rubrics (R notes), the margin-matter rule, the read-the-plate-foot rule.
- W2 found two bt format faults (folio `*` left in; `[ ]` split): fixed in bt, `[…]` kept as a word by bplus.py, relatin --also.
- Waves 1–4 done and checked (01-a … 02-b): measured ≈ 1.8M for ≈ 13.6K words (≈ 133/word: translation ≈ 0.79M,
  connectives ≈ 0.3M [4 changes in 149 occurrences], ledger ≈ 0.73M [loci corrected in ~10 of 49 rows]).

- **Close-out items so far:** (1) headnote (01-a) to state that Wyclif numbers this book's chapters from 33 (his 34 =
  ch. 2; RESULTS-11 item 1; card rule from W11); (2) add *Finitur, De Officio Regis* as 12-e's last ¶; (3) headnote
  ⬜ `[verify]` items; (5) `bible.py` Douay text faults reported: Rom. 13:1 ("and those that are ordained"), Eph. 4:12 ("word" for "work"): check the source file; (4) earlier chunks (01-a…05-g) may carry Wyclif chapter numbers glossed as other works: grep
  'capitulo' references in notes and conform to the +32 rule.

## ✅ Stage 7 DONE 2026-11-28 — all 58 chunks translated, every wave checked (connectives + ledger) and applied
- Measured (agent reports): translation 23 Opus agents ≈ 5.1M · connectives 23 Sonnet ≈ 1.85M (≈ 12 changes in ~950
  occurrences) · ledger 23 Opus ≈ 4.9M (~410 rows; ~60 loci corrected, ~25 untraced) ⇒ stage 7 ≈ 11.8M (≈ 152 per
  Latin word, against Civ. dom.'s 183). With B+ 3.1M the volume so far ≈ 14.9M (estimate 18M).
- Rulings this stage (all in CARD/GLOSSARY): Wyclif's chapter numbers = this book's + 32; canon incipits as titles;
  `†…†` = a run one MS omits (p. 214), not a crux; proditor / satrapa / donarium CONTEXTUAL; A/B readings followed where
  the source confirms them (48.18, 54.17, 80.21, 88.21, 123.21, 144.22 …); source-backed emendations (43.26 pectore,
  85.18 praeter, 90.12 vertuntur, 111.20 Iuda, 188.18 legum, 194.27 asserit).
- bt fixes found by translators: folio `*`, empty `[ ]` → `[…]` (bplus keeps it a word), 68.25 viᵗⁱ, 69.4 wltfacere,
  71.35 tyrranni, 169.2 ink fleck, 267.22 medium.
- Close-out done so far: headnote states the +32 numbering and the unheaded ch. III, † corrected; *Finitur, De Officio
  Regis* added as 12-e ¶2; bible.py DR_FIX (Rom. 13:1, Eph. 4:12); `_verify/apply.py` accepts unlettered ids (`11`).

## ✅ Stage 9 DONE 2026-11-28 (Wilson: "A" = all 58 chunks)
- 15 Sonnet readings (`_review/REVIEW-R01..R15.md`, ≈ 2.3M) + 11 Opus verify-and-apply passes (≈ 1.0M): ~10 error rows
  (e.g. 03-b *gracia huius officii*, 04-a 69.23 *assumpti*, 06-e 135.22, 08-c 202 *solum*, 12-c 269 / 271 *enim*) and
  ~95 weak rows; every row ruled (applied / adjusted / rejected, logged at the end of each review file).
- Also: `{g:principaliter}` "as a main head" tags → `{g:principaliter-secundo}` in ALL volumes (31; the shared key
  rendered "principally"); stale "proposed / no row" notes conformed; card *carnifex* = butcher, *edificacio* = building up.
- **Volume total ≈ 18.3M** (B+ 3.1M · stage 7 ≈ 11.8M · stage 9 ≈ 3.4M) against the 18M estimate.

## ✅ Stage 10 (site) DONE — LIVE 2026-11-29 at wyclif.wrootpress.com/officio-regis/
- Pushed f368a6eb to origin/main; deployed once (Wilson: "push and deploy"): `dpl_HDWY95ZEB57NJxJj6WV6NXHbuokJ`, READY;
  /, /officio-regis/, cap/11, cap/12/e, cap/3/a, /civ-dom-1/ return 200.
- `site/build.py`: works entry (Pollard and Sayle, 1379, leaf + 35), partless chapter 11 (`cap/11/`), READ_NOW;
  scrub() now strips crop-read labels ([SUB], "pos re-keyed"), "bt" → "the transcription", O ledger ids (site-wide:
  also cleans 29 *Civ. dom.* pages at the next deploy). Built: 58 chunks, 281 page anchors; dist grep clean.
- (was) Push and deploy recipe: `git push origin main`; then
  `cd ~/wyclif/site/dist && npx vercel deploy --prod --yes --scope wilson-pruitts-projects` (one deploy; check with
  `npx vercel ls wyclif --scope wilson-pruitts-projects`, never re-run). Then curl /officio-regis/ and /cap/11/.
- ✅ OG image + tags added 2026-11-29 (live); works menu lists all seven volumes.
