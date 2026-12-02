# RESUME — *De civili dominio* III, tome 1 (ed. J. Loserth 1903; queue 14; B+)

*Wilson 2026-12-01: "Let's do chapter 1" — chapter I only (pp. 1–13.13), so that *De apostasia* 01-a n. 11
(LEDGER A01a-5, *ut alias diffuse exposui*, Jas. 1:27) can point to our English. The rest of the volume
(≈ 21M est.) is NOT started; it needs its own "which model, and go?".*

## Done 2026-12-01
- **Volume:** archive.org `latinworks06wycl`, **leaf = page + 11** (visual: p. 1 = n0012, p. 13 = n0024).
  `catalog/plate_offsets.tsv` row has last_page 13 (the current scope): raise it to extend the volume.
  Witnesses: 3 scans (`latinworks06wycl`, `bwb_S0-DFL-028`, `iohanniswyclifd00mattgoog`), no Fordham.
- **Introduction** is in tome 2 (`sources/ia-ocr/latinworks07wycl.txt` ll. 674–860): one MS, Vienna 1340; Loserth's
  emendation list for ch. I in his n. 1 (p. xx). Card's volume section written from it.
- **B+:** 2 Sonnet transcribers (pp. 1–7, 8–13) ≈ 168K. bplus: 3,596 words, 3,575 supported, 18 ruled (12 short
  runs, all OCR garble), queue 2 → both plate-read = bt (p. 1 heading; p. 2 *Gal. III*). p. 4 markers were all one
  line late (right-margin numbers, even page): shifted by the coordinator on the plate. Boundaries 0.
- **Scaffolds:** 01-a 1.2–5.22 (1,232 w), 01-b 5.23–9.20 (1,140), 01-c 9.21–13.14 (1,081). The chapter-2 scaffold
  (13.15–13.34) was deleted (out of scope).
- **Card:** `CARD.md` = the reviewed *De apostasia* card's body + a new volume section. Ledger prefix **B**.
- **Site:** `site/build.py` WORKS `civ-dom-3a` (n=3), READ_NOW, `PARTIAL` (shelf/catalogue say "Chapter I in
  English"), home card + caption, scrub rule for B-ids, and a `[text](/path/)` link syntax in notes (new).

## Done 2026-12-01 (cont.)
- Translated 01-a–01-c (one Opus agent ≈ 301K); ledger check (Opus ≈ 139K): 16 rows verified, 18 note fixes; connectives (Sonnet ≈ 85K): 3 changes. Stage 9 skipped (short chunks). Headnote verify marks cleared. Built: civ-dom-3a 3 chunks; leak scan clean (new generic bare-id scrub). *De apostasia* 01-a n. 11 now links `/civ-dom-3a/cap/1/a/`; A01a-5 updated. Three stale apostasia transcription notes (05-a, 06-a, 17-b) reworded.

## Done 2026-12-01 (live)
- Pushed `386c9f75..4163594c`; deployed once, `dpl_24MQfFy3JEuVq9pn9bLvHj4szDgK` READY; live pages and the
  apostasia n. 11 link verified 200.

## Next
- Rest of Book III (chs. II–…, ≈ 21M est. for tome 1): its own "which model, and go?". Raise last_page in
  `catalog/plate_offsets.tsv`, fetch leaves, transcribe from p. 13 (chapter II opens at 13.15).
