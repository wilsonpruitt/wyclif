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

## Stage 2B — IN PROGRESS
46 Sonnet agents × 10 pp, 4 at a time; prompt = BT-BRIEF + BT-VOLUME. Done ranges: (update as they land)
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
