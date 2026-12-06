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

## Rest of tome 1 — STARTED 2026-12-05 (Wilson: "Continue de civili opus go"; Opus coordinator, Sonnet transcribers)
- Scope: pp. 14–378 (tome 1 ends inside ch. XVIII; tome 2 opens at p. 379). `plate_offsets.tsv` last_page → 378.
  p. 200 = n0211 plate-checked (offset 11 holds).
- Stage 1–2: vote re-run over pp. 1–378: plate queue 4,616 (42/1,000 words), THIN 1.5%; pp. 377–378 do not exist: the text
  ends on p. 376 with a tailpiece (n0388 blank, n0389 binding); last_page → 376. Tome 2 opens at ch. XIX.
- Stage 2B: leaves fetched pp. 14–378; Sonnet transcribers 10 pp. each, ~4 at a time. Reports below.
- pp. 24–33 done: heading counted on p. 30 (ch. III = l. 22); markers absent where a siglum stands (p. 32 l. 15, p. 33
  ll. 24–25); p. 25 *evangeliȝant* written with ȝ (tailed z? plate at bplus); p. 29/30 damaged letters normalised
  (*ablacionem*, *potentes*); printed ". . ." kept.
- pp. 14–23 done (≈121K): no marks; the print's z has a curled tail (p. 14 *zelus*, *baptizavit*) = plain z. p. 25's ȝ
  normalised to z by the coordinator (same type). Agents ≈120K each (≈12K/page).
- pp. 34–43 done: siglum/capital-letter margins (14ᵃ, D–K) replace numbers on some lines (pp. 34, 35, 37, 40); forms
  *quoa*, *vecorditer*, *armonitatis*, *mititas*, *quitquam* kept. pp. 44–53 done: p. 48 the printed "0" for 10 →
  `10|`; ch. IV heading p. 49 counted (l. 21); p. 45 a merged line split by the agent; p. 47 *Ex doctrina* not indented.
- pp. 74–83 done: ch. VI heading p. 77 counted (l. 15); p. 75 stray "O" margin mark at l. 28 (no marker); right-margin
  numbers on pp. 74, 76, 80–82 matched the count.
- pp. 54–63 done: ch. V heading p. 60 written `25| # …` (parses); specks normalised (pp. 56, 57, 59: *mensis*, *cupimus*,
  *sertim*, *elegit*, *sapiencia*: bplus checks); kept *lingwa* p. 59, *hereridatem* p. 61 (plate?), *Thim.* p. 63.
- pp. 64–73 done: sigla in place of numbers p. 65 l. 15/40, p. 67 l. 10, p. 73 l. 15; p. 69 l. 4 *inquit. erat* (stop as
  printed?); p. 71 l. 32 *dum . . . et isti* (lacuna, apparatus).
- pp. 94–103 done: odd forms kept (*apporiamur* ×2, *usibilium*, *philocofinis*: plate?); p. 103 l. 35 siglum M.
- pp. 84–93 done: ch. VII heading p. 88 l. 24 (counted); margin letters A–L and an "I" (p. 85 l. 36) left out as sigla.
- pp. 104–113 done: ch. VIII heading p. 108 l. 19; *Ardmachanus* (110, 113) vs *Armachanus* (108) as printed; *in ordinata*
  two words p. 110 l. 36 (plate?).
- pp. 114–123 done: damaged type normalised (p. 115 *Christns*→*Christus*, p. 116 *ipsani*→*ipsam*: bplus checks); p. 122
  l. 10 under siglum 50c. pp. 124–133 done: ch. IX heading p. 125 = l. 1; p. 128 *pre | stat* joined to *prestat* by the
  coordinator (bar inside a word).
- pp. 134–143 done: p. 135 *Geḑi* = *Gezi* (tailed z; coordinator); p. 142 centred verse *Cantabit vacuus coram latrone
  viator*; p. 142 *pal-* read from worn *pai-*.
- pp. 144–153 done: ch. X heading p. 148 = `35| #` (printed); sigla in place of numbers pp. 148–150, 153; p. 152 stray mark
  after *victui* dropped.
- pp. 154–163 done: p. 161 reported 44 lines (check line count at bplus); *mendicacionen* p. 158 l. 10 kept (plate?);
  *Ardmacanus* (third spelling).
- pp. 174–183 done: lacunae *tamquam . . .;* p. 179, *secundo . . . prima* p. 181; p. 183 stray mark after *quanto* dropped
  (coordinator).
- pp. 164–173 done: p. 164 l. 39 *preposituris* (or *prepositur is*? plate); ch. XI heading p. 173 l. 13; lacunae pp. 166–167.
- pp. 194–203 done: lacunae p. 199 l. 12, p. 200 l. 35 (seven dots); p. 203 l. 15 under siglum 83ᵇ.
- pp. 184–193 done: ch. XII heading p. 193 l. 21; agent removed three ¶ it had added (pp. 185–186: check ¶ at boundaries).
- pp. 204–213 done: odd forms kept *mimina* p. 204, *neccessiatis* p. 205 (plate?), *leudes*; lacunae pp. 207–208.
- pp. 214–223 done: ch. XIII heading p. 215 l. 11; *thezauros* p. 223.
- pp. 234–243 done: ch. XIV heading p. 235 `20| #`; p. 238 l. 34 *I. Petri III, 115 parati* (= III, 15? plate); p. 238 l. 25
  *iufluenciam* kept (misprint? plate).
- pp. 224–233 done: damaged letters read by sense (p. 227 *sic*, *misit*; p. 231 *infirmo*): bplus checks.
- pp. 244–253 done: p. 249 l. 2 *2ⁱ* (raised i, ordinal); p. 251 l. 38 printed *iᵃ* written *1ᵃ* (check); p. 250 *quo niam*
  spacing joined.
- pp. 254–263 done: p. 258 rewritten by Edit after a short first write (word count matches the vote); p. 261 l. 29
  *ad | versacioni* joined to *adversacioni* (or *ad versacioni*? plate); ch. XV heading p. 263 l. 33; *seminandem* p. 262.
- pp. 264–273 done: lacuna p. 272; *cathechisatur* p. 273; p. 272 raised f in *fratrem* normalised.
- pp. 274–283 done: p. 278 margin "63" (siglum? misprint?) written `33|` (= count, harmless); p. 283 *cum plurimos...,*.
- pp. 294–303 done: ch. XVI heading p. 296 l. 27; *libertatus* p. 298, *pecieritis* p. 299 kept (plate?).
- pp. 284–293 done: p. 292 l. 10 *paupeitatem* (damaged r? plate); p. 293 l. 37 *sa | tu rabuntur* → *saturabuntur*.
- pp. 304–313 done: figure 1 vs small-cap I judged in refs (p. 311 *XLV, 11*, *LXX, 15*); *rasio/rasionis* kept (plate?).
- pp. 314–323 done: p. 322 l. 34 *ante | cedencia* joined → *antecedencia* (coordinator); *spente* p. 319 l. 3, *apostastancium*
  p. 319 l. 30, *sopiendis* p. 322 kept (plate?); p. 319 l. 6 *3q* read 39.
- pp. 324–333 done: ch. XVII heading p. 324 l. 9; one mark `[?magistratus]` p. 325 l. 23 (plate at bplus); damaged type read
  by sense pp. 324–328 (*sic*, *di-*, *decimis*, *genti*).
- pp. 344–353 done: ch. XVIII heading p. 351 l. 1 (ch. XVIII runs to the end of tome 1, p. 376; tome 2 opens with XIX).
- pp. 354–363 done: *quam es in loculis* p. 359 (= *quam est*? plate); *epykeia* p. 363; lacuna p. 361.
- pp. 334–343 done: markers recounted on pp. 334, 338, 340 (check at bplus); specks read as letters (*intellexit*, *aliud*).
- bplus run 1 (pp. 1–363): 105,558 words, 105,047 supported, 366 ruled (303 runs), queue 135 (BT-ONLY 31, SUB 104). Count
  mismatches = headings, plus pp. 116 and 266 where every right-margin marker from 20/30 down was one line late (even
  pages; plate-checked) → re-placed by the coordinator.

## ✅ Stages 2B–6 DONE 2026-12-05 — Latin established, 96 new scaffolds
- Transcription: 37 Sonnet agents ≈ 4.5M (≈ 122K each, ≈ 12K/page). bplus: 109,310 words, 108,759 supported, 329 ruled
  runs (only 1 ≥ 6 words: OCR spacing), queue 143 → 18 crop sheets, 2 Sonnet readers ≈ 0.21M → **12 transcription
  errors** (*ordini*, *afflicionis*, *pecunia* for *peccunia*, *appropient*, *capituli*, *sententiam*, *propriis*, *1ᵃ*,
  *humimilitatis*, *maledicionis*, *digentissimus* …); queue 0. Chapter I Latin unchanged (relatin dry: 0).
- Tome 1 = chapters I–XVIII, pp. 1–376; tailpiece on p. 376. Chapter openings: II 13, III 30, IV 49, V 60, VI 77,
  VII 88, VIII 108, IX 125, X 148, XI 173, XII 193, XIII 215, XIV 235, XV 263, XVI 296, XVII 324, XVIII 351.
- `chapters.py`: 96 chunks 02-a … 18-f (105,821 words); boundaries 0; italics 1,896 runs. CARD scope paragraph
  updated (whole tome). `WAVES.md` (29 waves W2–W30) and `WAVE-PROMPTS.md` (adapted from *De apost.*) written.
- ⬜ Close-out: 01-a headnote says only chapter I is translated: rewrite when the tome is done; site PARTIAL/home card.

## Stage 7 (Opus translators; Sonnet connectives; Opus ledger) — plan `WAVES.md`
- W2 translating (02-a–02-c).
- W2 done (02-a–02-c, Opus ≈ 0.30M; 46 notes; 24 B rows; 14 glossary rows ruled, incl. *seculum* vs cloister = the world,
  logical *specifice*, *stat* + inf. = it is possible). Doubts left as printed with notes: 15.2, 16.4 *mamona*, 17.5–6,
  18.30, 20.13–14, 21.18, 22.36. Editor's "p. 459" for Book I ch. 44 (13.25) ≠ Poole (p. 394): note cites 44-a.
- W3 translating (02-d–03-b); W2 connectives (Sonnet) + ledger (Opus) running.
- W2 checks: connectives 27/1 change; ledger 24 rows (22 verified, 2 editor), 23 note fixes (Gratian C. 3 q. 4 c. 2;
  Aug. *Sermo* 355; Bernard *De praec.* 16.47). 25.24 *ac neutrum* plate = print (Bernard *actu neutrum*): note added.
- W3 done (02-d–03-b, Opus ≈ 0.27M; 45 notes; 20 B rows; 20 glossary rows). bt fixes: p. 29 *cor-* (line-end split
  without hyphen), p. 272 *allegata*, p. 374 *copulative* (bar splits; whole-volume join scan found no others; p. 290
  *ex planacione* is two words in the print); p. 374 decisions re-keyed; queue 0; 2 draft chunks refreshed; 02-e
  Latin + notes patched by hand.
- W3 checks: connectives 36/0; ledger 20 rows (16 verified, 4 untraced: B02d-2, B02e-4, B03b-2, B03b-4), 20 note
  fixes. B02d-4 = Gratian's dictum after C. 17 q. 4 c. 43 → 02-d 27.14/27.18 emended after Gratian (*ab Apostolo …
  tempus redimere*; *non dico reddantur*), T note "our emendation" (coordinator). B03a-5 *IV huius* = Book II c. 13.
- W4 done (03-c–03-e, Opus ≈ 0.26M; 39 notes; 15 B rows; 11 glossary rows). Accepted: 49.3 *perceperunt* (ours, MS
  *percepero*); raw margin-OCR scaffold line removed from 03-e; 41.9 supply "[last in] rest" after Grosseteste (ours);
  43.18–23 garbled clauses = print (plate n0054); 43.26 Loserth's *circa* in brackets.
- W4 checks: connectives 35/0; ledger 15 rows (13 verified, 1 untraced B03c-1 Grosseteste *Beati pauperes*, B03e-4
  *Claustonia* unidentified), 17 note fixes. Hugh = *Miscellanea* I tit. 185 (B03c-4) → 03-d 42.36–43.1 *igitur* ×2
  emended to *cur* after the source (ours, coordinator); 43.14–22 garble left as printed, source scheme in the note.
  "Bernard" on Advent = Hugh, *Misc.* I tit. 55 (B03d-2). 03-e *infra capitulo VIII* likely slip for IV (note only).
- W5 done (04-a–04-c, Opus ≈ 0.25M; 43 notes; 16 B rows; 14 glossary rows). Print misprints kept: 52.38 *cupitulo*,
  57.27 *hona* (all scans agree), 52.10 *patet..*. Ours: 57.12 *aut* = *autem*; supplies 51.5, 51.22, 52.10.
- W5 checks: connectives 36/0; ledger 16 rows (15 verified), 19 note fixes. 04-a: MS *De speculo peccatorum* restored in
  the English against Loserth's *monachorum* (= *Speculum peccatoris*, PL 40, 991; T note). Bede = *De mand. div.* c. 20
  (body keeps the print's "2", note). *De vera rel.* "XXIX" = c. 16 throughout.
- W6 done (05-a–05-c, Opus ≈ 0.29M; 48 notes; 14 B rows; 13 glossary rows). Accepted: 61.2 supply [not] (ours);
  italics bounds departures noted. **Ruling (coordinator):** the card's "modern references" covers book names: 1–2 Sam.,
  1–2 Kgs, 1–2 Chr., Ezra/Neh.; psalms Vulgate numbering. Conformed 02-a, 03-d, 03-e, 05-b (11 lines); CARD updated.
  ⚠ Other volumes are mixed (civ-dom-1, off. reg. Douay+modern): a cross-volume conform is a separate decision.
- W6 checks: connectives 49/1; ledger 14/14 verified, 16 note fixes (FitzRalph *Summa* IV.15 confirms the [not] at
  61.2; Ambrose IX not X; Aug. tract. 115). Kept: FitzRalph quotation marks (editor's italics, tracked not verified);
  05-c "made Christ" as printed (Augustine *homo factus est* in the note).
- W7 done (05-d–06-b, Opus ≈ 0.24M; 48 notes; 20 B rows; 17 glossary rows). bt fix p. 83 *precio sum* → *preciosum*
  (bar split between two REAL words: the join scan cannot see these; translators' plate checks are the net); 06-b Latin
  patched by hand. Accepted: 82.6 *esce* (ours, after Augustine's Rule); editor's corrections 73.27, 80.23, 83.28 (T).
- W7 checks: connectives 54/7 (one applied by hand: tagged term); ledger 20/20 verified, 23 note fixes. B05e-2: editor's
  pp. 8/42 wrong → *De civ. dom.* I c. 27 (Hos. 13:9–11). B06b-8 Comestor *dispositissima* (English keeps the print).
  06-b n9: an unchecked Augustine quotation replaced by a description (PL 39 not on disk).
- W8 done (06-c–07-c, Opus ≈ 0.29M; 53 notes; 30 B rows; 18 glossary rows). OCR apparatus incomplete on pp. 87, 96:
  the translator read the plate feet. ⚠ 100.3–5 prints Wyclif calling his own reading "not catholic" (negative
  likely lost); English keeps the print with a doubt note: a stage-9 review item. *persecucio consilii* = pursuing.
- W8 checks: connectives 44/0; ledger 30 rows (20 verified, 3 untraced, rest editor), 31 note fixes. **100.3–5 emended
  in the English** ("to [deny]" for *asserere*; T note): context fixes the sense, plate has no help (CONVENTIONS § 5:
  makes Wyclif contradict himself). *Doctor solemnis* (B07a-3) left open: Wyclif's title for Henry of Ghent elsewhere.
- W9 done (07-d–08-b, Opus ≈ 0.31M; 57 notes; 49 B rows; 30 glossary rows). Accepted 103.17 *pre inedia*, 113.11 [and
  not] (ours, T). 110.36 *in ordinata* is two words on the plate = the print; bt untouched, English reads *inordinata* (note).
- W10 done (08-c–08-e, Opus ≈ 0.25M; 38 notes; 29 B rows; 14 glossary rows). Accepted 120.6 *proporcionaliter* + five
  bracketed supplies (ours, T). Apparatus missing on pp. 118, 123 (plate-read). Chapter VIII complete.
- W9 checks: connectives 43/1; ledger 49 rows (40 verified, 3 untraced), 50 note fixes. Grosseteste *Dictum* 94 is the
  source of 08-a ¶¶2–6 and 112.33–113.4 (Westermann–Goering transcript, ordered-universe.com). **English emended after
  it (§ 5, ours, T):** *minimus*→excessive, *moraliter*→materially (08-a); *auferre*→confer, *evidentes*→instructive
  (08-b). Kept print: "Augustine" at 102.4 (= Gregory, note), Leo *operibus*, Maximus *Aliter*, Bede quote marks.
- W10 checks: connectives 36/0; ledger 29 rows (21 verified, 6 untraced — FitzRalph DPS VI unprinted), 36 note fixes.
  B08c-3 = *Dictum* 94 (not 44). 119.5 English follows Cod. *minus* (§ 5.2, confirmed by *Opus imperfectum*; T).
  115.26 *doni* kept (construes; decretal *praecipue* in the note).
- W11 done (09-a–09-c, Opus ≈ 0.28M; 50 notes; 27 B rows; 16 glossary rows). Accepted 137.36 *aperiens* (ours, T).
  Apparatus OCR wrong/missing on pp. 127, 131, 133, 137 (plate-read). 133.9 *devincta* text / *divincta* foot lemma:
  both on the OCR, bt correct.
- Downloaded checker sources now kept in sources/aux/ (gitignored; README there). Later ledger prompts point to it.
- W11 checks: connectives 37/1; ledger 27 rows (17 verified, 4 untraced, 6 editor), 21 note fixes. B09c-4: the editor's
  "not in Bede" is wrong: Bede *Ep. ad Ecgberctum*, PL 94, 668B. No English decisions raised.
- W12 done (09-d–10-a, Opus ≈ 0.32M; 62 notes; 48 B rows; 16 glossary rows). bt fix p. 140 *inpertinencium fortitudine*
  (glued by transcription); 09-d Latin hand-patched; bplus queue 0. Accepted *voluit* 140.32 (⚠ the note's Augustine
  paraphrase was from memory: W12 ledger asked to verify), *decere* 142.15, *Indie* 143.35 (ours, T). Chapter IX done.
- W12 checks: connectives 53/1; ledger 48 rows (38 verified, 6 editor, 4 untraced), 43 note fixes. 140.32 *voluit*
  CONFIRMED from *De cons. ev.* II.30.73 (PL 34, 1113). "Marcus" 142.19 = Comestor (*Mag.*?), *Hist. schol.* Acts 95.
- W13 done (10-b–10-d, Opus ≈ 0.28M; 50 notes; 32 B rows; 11 glossary rows). Accepted 162.8 Cod. *si quis* and
  162.16 *homo* (§ 5.2), *ex possessione* 160.22 and supply 162.38 (ours, T).
- W13 checks: connectives 48/2; ledger 32 rows (27 verified, 3 untraced, 2 editor), 29 note fixes. 156.20 = Bede *In
  Luc.* I (PL 92, 307), Cod. *ut in mirum* = Bede's *ut nimirum* (note); 154.19 Jerome Ep. 55; 159.18 Aug. tract. 116.
  10-d *dictus doctor* = FitzRalph. Aquinas II-II qq. 61–78 + Chrysostom hom. 88 saved in sources/aux.
- W14 done (10-e–11-a, Opus ≈ 0.30M; 52 notes; 27 B rows; 25 glossary rows). Chapter X done. Apparatus OCR missing on
  pp. 164, 168–172, 177 (all plate-read). Accepted *semiviros* (editor's foot), print *dignatur* kept, supplies (ours).
- W14 checks: connectives 39/0; ledger 27 rows (20 verified, 1 untraced, 4 editor), 25 note fixes. B10f-2 = ST II-II
  q. 188 a. 7. 167.25 command to Nebuchadnezzar = *De civ. dom.* II c. 6 (note). ⭐ FitzRalph *DPS* V–VII found:
  S. E. Lahey's transcription, sources/aux/fitzralph-dps-5-7-lahey.xml → a sweep of the earlier untraced FitzRalph rows.
- W15 done (11-b–11-d, Opus ≈ 0.30M; 50 notes; 32 B rows; 19 glossary rows). Accepted 182.29 *inedia*, 183.38
  *seiungit* (ours), 182.29–30 as a question, quotation bounds 178.19–30 (noted departure). *clarius* stays Latin.
- **FitzRalph sweep (RESULTS-F, Opus ≈ 0.28M):** 28 DPS rows, all now traced in Lahey's transcription of Brock's ed.
  (V–VII); 31 note fixes. Wyclif's book-VI numerals often drop an X (II→20, XII→22, XIX→29, …). 112.11 English now
  "[nor]" (nec, after FitzRalph + Wyclif's own 130 quotation; T). Kept print: 112.1–4 *si nisi*/*adductus*, 116.35 *exemplatum*.
- W15 checks: connectives 34/0; ledger 32 rows (24 verified, 2 part, 2 untraced, 4 editor), 30 note fixes. 13 civil acts
  = *De dom. div.* III c. 1, p. 198. *clarius* not in DMLBS/Du Cange (Logeion API works for both) → stays Latin.
  178.30 *a prophetis* kept (construes; Gratian *a philosophis* in note).
- W16 done (11-e–12-b, Opus ≈ 0.33M; 60 notes; 38 B rows; 18 glossary rows). Chapter XI done. 11-e's "Chrysostom" =
  *Opus imperfectum* hom. 35 (PG 56, 850–851), which fills the lacunae at 190.15, 192.19 (English, ours, T).
- W16 checks: connectives 55/2; ledger 38 rows (35 verified incl. earlier, 3 untraced), note fixes applied. Wrong
  internal refs: 192.10 "V" = ch. 3 (40); 199.12 blank = ch. 2 (Comestor sermon on Augustine, 18–19); 201.7 "II" = 163.
  Jerome Ep. 52 quote bounds kept (editor's italics; note says Jerome's words end at *dominos*).
- W17 done (12-c–12-e, Opus ≈ 0.36M; 45 notes; 21 B rows, 10 already verified; 15 glossary rows). Chapter XII done.
  Accepted *hec* 203.15 (after Gratian), *deobligat* 204.29, *existo* 209.9 (print splits it), *lendes* 213.37 (ours).
- W17 checks: connectives 54/2; ledger 21 rows (1 untraced), note fixes. 205.38 FitzRalph "III c. 3" fits c. 13
  (Poole 402). John's *Sol, luna* sermon = *Legenda aurea* c. 9 (saved). ⚠ Stage 9: B12a-5 Book I half (untraced in W16)
  is probably *De civ. dom.* I c. 20, p. 142 (per RESULTS-17 B12d-1) — update 12-a's note then.
- W18 done (13-a–13-c, Opus ≈ 0.31M; 46 notes; 26 B rows, 16 verified by the translator; 13 glossary rows). Accepted
  *imminuens* 221.11 (after FitzRalph), *infidelibus* 215.27 (print breaks without hyphen; ours), FitzRalph quote closed
  before *et in isto iudicio* (noted). Feet of pp. 219, 224 missing in OCR (plate-read).
- W18 checks: connectives 44/0; ledger 27 rows (18 verified, 5 untraced), 10 note fixes. 224.35 *Dudum* = Clem. 3.7.2
  (Friedberg II 1161–64), not C. 18 q. 2 c. 27. "Ep. XXXIII" 216.30 = Aug. Ep. 153.26. ⚠ Stage 9: in ch. XIII Wyclif's
  *II / secundi / primo* all seem to mean ch. XI (a new count from a section start?) — test across chs. XI–XVIII.
- W19 done (13-d–14-a, Opus ≈ 0.29M; 43 notes; 27 B rows, 8 verified; 25 glossary rows). Chapter XIII done. Accepted
  four emendations + one supply (ours, T); 1 Pet. 3:15 *fide* kept in the quotation (S note). p. 238 foot absent from OCR.
- W19 checks: connectives 31/0; ledger 27 rows (12+ verified, 4 untraced), note fixes. 228.26 *secundo huius* = ch. XI
  (183.15–28; 13 + 3 = 16 acts). CARD rule added: in chs. XIII ff. "II" often = XI. ⚠ Stage 9: recheck chs. XII–XIII
  notes that send *capitulo II* to ch. 2.
- W20 done (14-b–14-d, Opus ≈ 0.34M; 46 notes; 38 B rows, 26 verified; 7 glossary rows). 246.19 English emended after
  Gratian *minime* (print makes nonsense; ours, T). Three passages the editor gives to canons are Gratian's dicta.
- W20 checks: connectives 39/1; ledger 38 rows (3 untraced), note fixes. Ordinary glosses read on page images (Rome
  1582/1584; sources/aux/glossa-plates): 241.14 *Bernhardus* = Bernard of Parma on X 3.26.9; 248.10 gloss on C. 12 q. 1.
  Dig. 41.4.7.3, not 18.1.6.1. CARD: "II" = XI holds for Book I too.
- W21 done (14-e–14-g, Opus ≈ 0.35M; 52 notes; 27 B rows; 9 glossary rows). Chapter XIV done. bt fix p. 255
  *renuncciacio* (a crop-read decision had normalised it against all three OCR + plate); 14-e Latin patched; queue 0.
  "Bernard" 14-f = Geoffrey of Auxerre; "Origen *De mendacio*" = Augustine *De mendacio* 15.30.
- W21 checks: connectives 36/1; ledger to-verify rows closed (9 verified, 3 untraced), note fixes. 251.33 *Si quis* =
  C. 1 q. 2 c. 8 (Pomerius); 259.11 *capitulo Consuevit* = a paragraph of Hostiensis *Summa* III *De decimis*, not a
  decretal; Joachim *Concordia* II.1.2.
- W22 done (15-a–15-d, Opus ≈ 0.34M; 57 notes; 32 B rows, 23 verified; 24 glossary rows). bt fix p. 266.2 *venit,*
  (stop → comma, plate); 15-a Latin patched; queue 0. Accepted 265.13 *enim dacio*, 276.12 *[in]conveniens* (ours).
- W22 checks: connectives 41/0; ledger 32 rows, 9 note fixes. 276.7 English follows Cod. *II q. VII* (C. 2 q. 7, Paul
  of Dyaclina; Wyclif's own use in II c. 7) against the editor's conjectured *XXXII q. V, Ad Deum* (§ 5.2, T).
- W23 done (15-e–15-h, Opus ≈ 0.10M reported; 53 notes; 24 B rows, 22 verified; 18 glossary rows). bt fix p. 285.34
  *hu-* (was *humi-* → joined *humimilitatis*); queue 0. Accepted 286.14 Cod. *Et credo*, 284.22 *hominem* (ours).
  ⚠ Stage 9: 284.36 print *opera Trinitatis non sunt indivisa ad extra* contradicts the axiom — check the plate/MS sense.
- W23 checks: connectives 51/1; ledger 24/24 verified (B15h-3 probable: *De ente* II tr. 3 c. 16), 3 note fixes.
  B15f-1 gloss signed *Ioan.* in Rome 1584 (Johannes Teutonicus). 282.33 = *De civ. dom.* I ch. 1 (01-b).
  ⭐ WILSON'S CALL at stage 9: 284.36 *non sunt indivisa* — plate clear, apparatus silent; context (*tota Trinitas
  solvit precium*) and Wyclif's own statements elsewhere (Eccl. 247, Dom. div. 57–58, Civ. dom. III 590) want
  *sunt indivisa*. Kept as printed with the evidence in 15-g n6; an emendation would be doctrinal, so his decision.
- W24 done (15-i–16-b, Opus ≈ 0.34M; 62 notes; 21 B rows, 12 verified; 15 glossary rows). Chapter XV done. Accepted
  297.14 *conduccionem* (Matt. 20 proof), supplies 303.9, 304.16 (ours). No transcription slips.
- W24 checks: connectives 53/1; ledger 8 to-verify → 5 verified, 3 untraced (seven sacks B15i-3; FitzRalph *Summa* VII
  B16b-9 — chs. 1–13 unread, ~6 pp. on the 1512 plates, stage 9 may close it; *primo huius capitulo* B16a-3).
- W25 done (16-c–16-e, Opus ≈ 0.34M; 50 notes; 26 B rows, 13 verified; 10 glossary rows). 5 emendations accepted
  (ours, T). Brief apparatus p. 310 was "(none)" — plate has three entries (translator added). No bt slips.
- W25 checks: connectives 29/0; ledger 26 rows (6 to-verify closed, 2 untraced), note fixes. 313.32 *capitulo
  secundi huius* = *De civ. dom.* I ch. 26, 189 (the king's fourfold office) — *huius* = this work, not this book.
  *Duo sunt* (C. 12 q. 1 c. 7) behind both "Jerome" tonsure places. ⭐ `sources/aux/pg56/patrologiaecurs76migngoog.txt`
  is a READABLE Latin PG 56 (Op. imp.) — stage 9: close earlier "pg56 unusable" rows against it.
- W26 done (16-f–17-a, Opus ≈ 0.32M; 49 notes; 23 B rows; 18 glossary rows). Ch. XVI done. bt fixes: p. 319.3
  *sponte* (was *spente*), p. 325.20 *dili-* (was *di-*), p. 325.26 *corruptusque* (bar split); chunks patched; queue 0.
  Accepted 325.27 *honores* (ours), *deponere* CONTEXTUAL.
- W26 checks: connectives 26/0; ledger 16 verified, 3 untraced, 1 in sense. 321.10 *III libro c. VII* = *De civ. dom.*
  I ch. 5 (Summa book-count: Mand. div. = 1) — rule added to CARD. FitzRalph's eleven contradictions counted (DPS VII
  cc. 5–17). Eve's debt = ps.-Aug. *Hypomnesticon* V.1.2.
- W27 done (17-b–17-d, Opus ≈ 0.34M; 60 notes; 34 B rows, 15 verified, 14 to-verify; 13 glossary rows). 4 emendations
  + 1 supply accepted (ours). No bt slips. 332.12 Wyclif's *Non licet* vs Gratian's *Licet itaque* kept, noted.
- W27 checks: connectives 35/2; ledger 34/34 verified (B17b-8, B17b-10 as probable/nearest), 21 note fixes.
  336.18–337.6 is from FitzRalph DPS VII cc. 8–10 (incl. his *Quoniam vir reprobus* chapter numbers). B17b-3 gloss is
  *Apostoli* on C. 25 q. 1 c. 6. ⚠ Stage 9: 258 (14-f) printed *moraliter* looks like *melius* — check 14-f.
- W28 done (17-e–18-a, Opus ≈ 0.34M; 58 notes; 36 B rows, 24 verified; 17 glossary rows). Ch. XVII done. Supply 350.1
  (ours). No bt slips. 343.28 *sermone IX De verbis Domini* = Aug. Sermo 70. 348.12 "Alexander" for Innocent V noted.
- W28 checks: connectives 45/2; ledger 36/36 verified, note fixes. ⭐ 351.24 ff. is copied from ps.-Scotus *De
  perfectione statuum* (Vivès 26, reply to arg. 22) — editor's italics stop short (editor's call; noted). 349.36 *IV* →
  this book ch. 14 (254, 256); 352.19 *VIII* → ch. 9 (126). Both probable numeral slips, in notes.
- W29 done (18-b–18-d, Opus ≈ 0.31M; 52 notes; 26 B rows; 18 glossary rows). No bt slips. Supply [not] 362.37 (ours).
  *usurarius* row extended to the civil user of goods. ⚠ Stage 9: 16-d 310.12 T note calls *usuarius* "our emendation"
  — with *usurarius* now ruled this book's form for "user", recast that note as a spelling, not an emendation.
- W29 checks: connectives 41/0; ledger 26/26 verified, 13 note fixes + 17-g n9 page (251). All four "unfound" Augustine
  places found (Wyclif's *Contra Donatistas* = *Contra Adimantum* 20.1). 361.6 blank = ch. 13 (230, 232).
- W30 done (18-e–18-f, Opus ≈ 0.27M; 36 notes; 18 B rows; 19 glossary rows). ⭐ STAGE 7 COMPLETE: all 99 chunks
  translated, lint clean, tome 1 ends at 376.26 with ch. XVIII. 369.6 follows Cod. *sequitur* (§ 5.2, T). bt fix
  p. 374.10 *contra* (no hyphen on the plate; was *contra-* → joined *contravenit*); bplus decision 374/303 re-keyed to
  304 (*con-/strui* across 374–375); queue 0. Open in W30 rows: *Quia quorundam* houses-and-fields; *Quia vir reprobus*
  (Raynaldus not on disk); 375.21 *XXXIX huius capitulo* (Summa count: *huius* may be I — test I ch. 39).
- W30 checks: connectives 31/0; ledger 18/18 verified, note fixes. Houses-and-fields and Judea estates are in *Quia vir
  reprobus* (Bull. Franc. V no. 820, pp. 411–412; now in `sources/aux/`), so Wyclif's *Quia quorundam* there is a
  misnamed title. 375.21 *XXXIX* = Book I ch. 20 (p. 139), numeral unexplained. ⭐ STAGES 7–8 COMPLETE for tome 1.
  NEXT (stage 9, Wilson's scope call): the ⚠ items logged above, 01-a headnote, then stage 10 site.
- ⭐ STAGE 9 DONE (2026-12-06, Wilson: "spot and items review, keep the print and note"). Spot four-class reading of
  the 18 longest chunks (Sonnet ×3, 39 rows; Opus verify: 23 applied, 11 adjusted, 5 rejected; the one error row, 83.12
  *Unde … testamentum*, now a question, plate's full stop noted). TODO sweep (Opus): 7 settled, 2 closed untraced;
  6 protected-chunk changes applied by the coordinator. 284.36 kept as printed by Wilson's decision, evidence in 15-g n6.
  01-a headnote rewritten (tome 1 scope). Stage 10: build.py PARTIAL cleared, lede/caption/card updated, n=99; build OK.
  Pushed through 93881af2. DEPLOY awaits Wilson's per-deploy OK.
