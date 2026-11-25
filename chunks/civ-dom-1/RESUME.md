# RESUME — *De civili dominio* I (ed. R. L. Poole 1885; queue 5; B+)

*Read this first in a new session, then `WORKFLOW.md` (§ B+, stages) and `BT-VOLUME.md`. Wilson 2026-11-24:
"run it in session and not api"; then "Go" on stages 2B–6 (est. ≈5.1M, Sonnet transcribers + Opus coordinator,
stopping at the first-chunk review). Margin: not answered; dropped by the recommendation (as *De incarn.*), reversible.*

## Stages 1–2 DONE 2026-11-24 (free)
- **Volume:** archive.org `latinworks04wycl`, **leaf = page + 39** (visual: p. 3 = n42, p. 300 = n339). Text pp. 1–456
  (incipit + Cap. I–XLIV); leaves 497–502 blank, 503–507 publisher's pages.
- **Witnesses:** 2 scans (`latinworks04wycl`, `iohanniswycliffe0002wycl`) + Fordham, which ends at p. ~300 (in ch. 40).
  Vote: 119,065 pivot words, mean voters 2.6, R1 59.6%, THIN 34.8% (pp. 300–456 have two weak OCRs only).
  Expect a bigger bplus queue than *De euch.* (241).
- **Margin:** Poole's English side-note summary, 8,132 OCR lines ≈24.7K words → **dropped** (headnote says so once;
  `META[...]['sidenotes']=False`), unless Wilson reverses (+≈2.4M Sonnet).
- **Poole's conventions** (for the card): two-tier foot apparatus (readings, then sources/comment, the latter rich:
  use it for the LEDGER); `*` + margin siglum = MS folio change; `†` = Poole's crux; line numbers either margin.

## ✅ Stages 2B–6 DONE 2026-11-24 — the Latin is established, 124 scaffolds written

- **2B transcription:** 47 Sonnet agents (46 × 10 pp + pp. 457–460), ≈90–110K each ≈ **4.5M**. Check: 119,447
  words; 116,204 supported; 1,985 ruled by script (incl. two half-page runs where neither OCR has text, pp. ~76,
  ~420: transcription unchecked there, accepted by the B+ rule); **402 to the plate** (2 Sonnet readers ≈0.38M).
  Transcription errors found on the plate: ~28 (mostly reader "corrections": *improperat/inproperat*, *apud/aput*,
  *componendam/componendum*, *Pharisejus*, *maledicionem*); queue 0, stale 0.
- ⚠ **Crop-reader slips caught by the coordinator** (lesson for `crops_bplus/BRIEF.md`): (1) at a line-end hyphen the
  reader wrote the FRAGMENT (`doc-`) as the reading, 38 rows, repaired from its own notes; (2) a page-top OMIT given
  the whole line the transcription already had (pp. 41, 114, 184) → ∅; (3) p. 154 guessed *participes* from `par-`
  (print *par-/cam*, page break) → reverted; (4) p. 323 *numerus 36 dierum* taken for a margin numeral → restored.
  ⇒ Next volume's brief: "a word broken at the line end: the reading is the WHOLE word"; "a number inside the
  column is text".
- **Format slips fixed by script/plate** (all in `text/civ-dom-1/bt_normalised.tsv`): trailing markers on pp. 224,
  234–240, 252–260; invented markers; one-line-late markers on right-margin pages (pp. 114, 174, 426, 436, 66,
  162); accents; registrum numeral headings removed (pp. 451–460).
- **Scaffolds:** `chapters.py` gained `roman_heads` (Poole heads chapters with the bare numeral). 124 chunks: `prol`
  (1.5–1.8, the two principles; ⚠ its 2nd ¶ is labelled 1.8, Poole's line 6), `01-a … 44-l`, `reg-a … reg-d`
  (pp. 443–460). Ch. 44 is 48 pp. (12 parts). `boundaries.py`: 2 left, both as printed. Italics: 1,601 runs.
- **Card:** `CARD.md` DRAFT (from De euch.'s): one MS (Vienna 1341, cols A–D), no sigla, `cod.`; Poole's free
  conjectures and † obelus; ledger prefix **L**; lordship vocabulary; the qualifier rule (*simpliciter / civiliter
  / naturaliter*). Poole's date: deferred to his vol. II → headnote `[verify]`.
- **Stage 7 first batch:** `prol` + `01-a` (brief `_briefs/civ-dom-1-prol-01-a.md`, ~20K) → Opus agent.
  ▶ **NEXT: the first-chunk review in a FRESH session (Fable per PLAN for a new volume's first chunk? Wilson's
  call), card changes, then stage 7 in briefs** (est. remaining ≈17M at ~45K/page).
- **Known, not worth plate time:** book numbers in citations (*1 Cor.* / *i Cor.*): Poole's old-style figure reads
  either way; transcribers and Fordham both vary. Sense identical; the English writes "1 Cor.". If bplus queues
  one, take the transcription's form.
- **Line-marker slips found so far** (all on right-margin pages, one line late): pp. 114, 174 (plate-fixed); invented
  markers removed pp. 251–259 (`1|`), 257 (`26|`); format fixes pp. 221, 224, 320. Log: `text/civ-dom-1/bt_normalised.tsv`.
  ⬜ After 2B: sweep heading pages too (bplus's count ignores headings, so compare offset to # lines above each marker).
- **p. 420: Poole's line numbers run 5 off** (his 10 stands level with the 15th line; plate-checked). Kept as printed:
  his apparatus is keyed to his numbers. A citation "420.N" in a note means Poole's N.
- **Text runs to p. 460, not 456** (page_numbers.json is one leaf off from the n-index): pp. ~451–460 are the medieval
  *registrum* (summary of chapters, with folio sigla), ending *Explicit registrum suum proprium super primo libro de
  civili dominio, qui est tercius in ordine.* Leaves n500+ are the Society's Second Report. plate_offsets last_page = 460.
- **First batch translated 2026-11-24** (Opus agent): `prol` (headnote, 2 notes) + `01-a` (921 words, 18 notes),
  lint 0, ledger Lprol-1…4, L01a-1…6 appended. **For the review:** glossary proposals *iustus/iniustus* righteous
  /unrighteous, *iuste* justly, **⚠ *iusticia* "justice" vs "righteousness" (register: Wilson's call?)**, *occupare*
  occupy, *quoad* with respect to, *ratificacio*, *bonum fortune*, *opus extrinsecum*, *habituatus*; Latin doubts
  p. 2 (restated minor), p. 3 top (verbless *Cum ergo … patet*: the print, plate p. 3 read), 4.27 *exigitur obligat*.

## ✅ Stage 7 (translation) DONE 2026-11-24 — all 124 chunks translated, in session (Opus translators; Opus ledger, Sonnet connectives)
- 31 waves (WAVES.md; rebuilt at wave 20 when 44-g..44-j were found missing from the list). Per wave: translate (§ T2 of
  WAVE-PROMPTS.md) → connective check (§ B2, Sonnet from wave 4; coordinator verifies every proposed change) → ledger
  check (§ C2, Opus) → `_verify/apply.py W` → lint → commit. Per-wave bookkeeping: `coord.py` (ledger rows, glossary
  rulings, card line). ~600K tokens/wave.
- ⛔ Found in wave 1: the OCR'd apparatus had LOST Poole's Latin readings block on most pages. `readings_strips.py` cuts a
  strip of each page foot (gitignored output); every brief from wave 2 tells the translator to read them.
- Latin repaired during stage 7 (all logged in text/civ-dom-1/bt_normalised.tsv or bplus_decisions.tsv; bplus queue 0):
  Poole's repeated line-initial quote marks (4 passes: 294 + 8 + 30 + 2, incl. cross-page); line-break fragment rulings
  (huiusmodi, in te, profectum ecclesie, malediccionem anathematis); damaged type (sta u, uod, m tivum, mne, quorum unque,
  d → ad); abusum; [?] markers; stray ^19; horum trium; consequencium; xiii. 11.
- ▶ **NEXT: stage 9 close-out** — `CLOSEOUT-TODO.md` (untraced rows, deferred note questions, the explicits at 442.10 ff.
  and 460.13 that fall outside every chunk's Latin, the 1/i ambiguity), the final reader's pass, then stage 10 site
  build. Push to main and the deploy each need Wilson's per-action OK.

## ✅ Stage 9 (close-out) DONE 2026-11-24 (Wilson: "Go with your plan")
- CLOSEOUT-TODO swept (37 items: settled or closed-untraced with places named; `_review/TODO-A.md`, `TODO-B.md`).
- Explicits added as the last paragraph of 44-l (442.10–14) and reg-d (460.13–14). 1/i rule recorded in CLOSEOUT-TODO.
- Four-class reading of all 124 chunks (Sonnet, 21 batches, `_review/REVIEW-R01..R21.md`), every row verified against
  the Latin by Opus before applying (each review file ends "Verified and applied"). New stage-9 rulings: *communicare*
  CONTEXTUAL (goods share / church communion communicate), *invidia* CONTEXTUAL, *fucus sophisticus* one ruling,
  1 Tim 6:17 "lends" only in ch. 20, *penalis-hard* and *redarguere-of* keys (the site build resolves a shared key
  to the first row — check the key reaches the sense). Lint 124/0. PLAN cost row re-measured.
- ▶ **NEXT: stage 10 site** — `site/build.py` (add the volume to READ_NOW), then CLI deploy. ⛔ push to main and the
  deploy each need Wilson's per-action OK. The *De eucharistia* site also gains 3 *penalis-hard* tag fixes at that deploy.

## ✅ Stage 10 (site) DONE 2026-11-25 — LIVE at wyclif.wrootpress.com/civ-dom-1/
- Built with `site/build.py` (works entry, *registrum* slugs, READ_NOW, scrub() for process wording); 124 chunks, 460 page anchors.
- Deployed once (Wilson: "Both"): `dpl_HzYuwo2yFB1k59goRiQqacfuwMfr`, READY; index, prologus, cap/1/a, cap/44/l, registrum/d return 200; no process wording in the built volume.
- Pushed 13a2c315 to origin/main.
- ⬜ Site-wide: no OG image/tags on any wyclif page (pre-existing). ▶ Next volume recommended: *De officio regis* (queue 6).
