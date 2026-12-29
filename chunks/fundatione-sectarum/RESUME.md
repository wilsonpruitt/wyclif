# RESUME — *De fundatione sectarum* (Polemical Works I, tract 1; ed. Buddensieg 1883; B+)

*Wilson 2026-12-29: "Let's start it" = this first tract only, on Opus (Sonnet transcription + connectives), estimate ≈ 4.5M; then STOP
and show the measured cost. Push and deploy each need his own OK. Each tract of the two Polemical volumes is its own work/slug.*

- Volume: `latinworks28wycl`, leaf = page + 119; text pp. 13–80; sixteen chapters; ≈12,800 words. Only 2 free scans, no Fordham:
  `scripts/w3/tesswit.py` adds a local Tesseract witness (R1 0% → 83%). ABBYY not available (no italics file; the edition
  prints quotations in roman anyway).
- Stage 2B DONE 2026-12-29: 7 Sonnet transcribers ≈ 0.89M, who also copied both foot tiers (`foot/` → `apparatus_read.json`, which
  brief.py prefers): no separate foot check needed. bplus: 28 items read by the coordinator, all print = bt, 0 errors.
  Print's own slips: p. 28 foot "63" for 53; p. 37 foot n. 72 has no figure in the text.
- p. 13 *Plexitic de Sanetha Enciosolu* = *Explicit de Sathane Solucione*; p. 80 colophon = *Explicit tractatus de fundacione sectarum
  Cristo in oppositum introductarum*, 1409 (decoded by the coordinator; check against the foot, n. 124).
- Scaffolds: 17 chunks `01 … 15, 16-a, 16-b`. Ledger prefix **Q**. Later tracts: copy `witnesses/`, new row in plate_offsets.tsv, META entry.
- Waves: W1 = 01 (review gate) · W2 = 02–05 · W3 = 06–09 · W4 = 10–13 · W5 = 14–16-b.
- W1 (01) and W2 (02–05) DONE and read by the coordinator against the Latin, 0 errors. Connectives for 01–05 = RESULTS-2. Ledger check:
  ONE Opus pass over all Q rows after W5 (cheaper than one per wave; same coverage).
- 2026-12-29: `bplus.py` dropped a footnote figure on a word split over a page break; fixed (4 here; one each in incarnacione p. 36 and
  officio-regis p. 214, not regenerated: a re-run there shifts that page's positions in bplus_decisions by one).
- `chapters.py` ends a ¶ range at the line where its last word BEGINS; five ranges corrected by hand (05, 08, 12, 14 ×2).
- W3 (06–09) DONE, read by the coordinator, 0 errors. False 'Omitted per §3.5' lines (page-foot notes taken for margin matter) deleted from 05, 06, 15, 16-a. Connectives for 06–16 in ONE pass after W5.
- W4 (10–13) DONE, read by the coordinator, 0 errors. Doubled/omitted sigla in the feet of pp. 51, 52, 54, 56 are the PRINT's own (checked on the plates).
  61.5 *differencie* kept as printed, flagged in 12 n. 8. Ranges corrected: 11 ¶2 → 54.21, 13 ¶10 → 64.25; STILL TO DO 16-a ¶2 → 74.20.
- W5 (14–16-b) running. Then: connectives 06–16-b (Sonnet, extract.py W=5), ledger check over all Q rows (Opus), close-out, site entry, local build, STOP with cost.
- Site entry DONE and test-built 2026-12-29 (WORKS, READ_NOW, SHELF_PART for polemical-1, card, 'Eleven'). Two `[verify]` marks in the 01 headnote show on the page: settle at the ledger check, then remove. NOT pushed, NOT deployed.
- W5 (14–16-b) DONE, read by the coordinator, 0 errors. Changed at review: 53.7–8 *non* restored (our emendation, from 73.16; 10 n. 10); hymn line 1
  ("Take ye …"). Running: connectives 06–16-b (RESULTS-5), ledger 64 rows (_verify/RESULTS-all). After: apply both, settle the two [verify] marks in the 01
  headnote and add that the 1409 copy is C, four-class review of the longest chunks, rebuild, STOP with the cost.
- ✅ COMPLETE locally 2026-12-29. Connectives 06–16-b: 155 checked, 1 changed. Ledger: 64 rows (42 verified, 20 editor, 2 untraced: Q06-5, Q15-2),
  16 note changes applied; both [verify] marks settled (Thomson 1983 and Netter vols. II–III not read, and the headnote says so). Later-ruled sweep clean.
  Lint 0; site built locally, no working marks in the pages. ≈2.9M agent tokens. Pushed 2026-12-29. Deploy HELD until the whole volume is done (Wilson).
  Wilson 2026-12-29: "Go" for the remaining ten tracts, ≈10M tokens, Opus + Sonnet, book order, report the cost after each.
