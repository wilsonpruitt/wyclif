# Foot check: the editor's page-foot apparatus, plate against OCR (*De blasphemia*)

The translators work from an OCR copy of Dziewicki's page-foot apparatus. Measured on earlier volumes, that OCR drops
whole entries and sometimes whole feet, and a translator then reads the gap as "no such entry". Your job: find every
entry the OCR lacks or has cut short, and copy it from the plate.

**Input, per page NNN:** `~/wyclif/text/blasphemia/foot_check/pNNN.jpg` (the lower part of the printed page) and
`pNNN.ocr.txt` (the OCR of that page's foot). If the foot plainly starts above the crop, open the full page
`~/wyclif/text/blasphemia/raw/leaves/nLLLL.jpg` (LLLL = NNN + 43, four digits).

**The apparatus** is keyed by LINE number (`17. opera tua CDE; ib. tua deest A.`; `ib.` = same line). It has tiers:
readings of MSS A–E (small type); then, after a gap, the editor's notes (English, or sources: `12. St. Aug. Enarratio
in Ps. CXLVI (Migne, t. XXXVII, p. 1899).`). Every tier counts.

**Compare entry by entry** (a line-number key, or an `ib.` entry). Report a row when, on the plate:
- `dropped`: an entry (or an `ib.` sub-entry) is wholly absent from the OCR;
- `truncated`: an entry stops short in the OCR (words lost at a line end or the foot's end);
- `miskeyed`: the OCR's line number is wrong in a way a reader would follow (`g autem` for `9.` is fine to leave:
  obvious; `11` for `17` is not);
- `garbled`: a word or siglum in the OCR is wrong so that the sense changes (`deest A` vs `deest B`; a Latin reading
  that is a different word). Ordinary OCR noise a reader sees through (`Dco`, `iingua`, `/'« marg.`) is NOT a row.
- `nofoot`: the OCR has text but the page prints no foot, or the OCR text belongs to another page.

**Output:** append rows to `~/wyclif/chunks/blasphemia/_feet/feet-PART.tsv` (PART = your part name, given in your task),
tab-separated, header `page	line	status	foot_as_printed	note` written once at the top. `foot_as_printed` = the
whole entry as the plate prints it, from its key to its end (`17. opera tua CDE; ib. tua deest A.`); italics as plain
text. A page with nothing to report gets one row: `NNN	-	ok	-	-`. Write the file in a few appends as you go
(every ~10 pages), never only at the end. Touch no other file.

Report at the end: pages done, rows by status, any page you could not read.
