# Later-ruled close-out, list B: results

Sweep of `later-ruled-B.tsv` (54 candidates, 30 chunks, 07-c to 17-b): glossary rows ruled in a wave after the chunk was translated. Each candidate was checked against the chunk's Latin. `>` lines, note numbering and markers are untouched. Every touched chunk lints to 0 problems (`16 chunk(s), 0 problem(s)`), and the split-tag check (`\]{g:[^}]*}[A-Za-z]`) finds nothing. Not committed.

**Counts:** 1 applied substantive (capitalisation only) · 22 tag-only · 31 skipped (a false positive, or a different sense). 23 string edits in 16 chunks.

Legend: **Substantive** = the English rendering changed; **Tag-only** = the first occurrence in the chunk is tagged; **Skipped** = the row's sense is absent, with the reason.

Most of the generator's hits are stem collisions. *quest-* catches *questus* "gain", *confess-* catches *confessio*, *curat-* catches *curatus*, *sacramenta-* catches *sacramentalia / sacramentaliter*, and *confu-* catches *confundere*.

Keys used (all are lint-valid row keys; where blasphemia already had a key, that key was used): `confessor`, `rector`, `coaccio`, `officiarius`, `cerimonia`, `parrochianus`, `curator`, `occasio-data` (as in 16-a), `mamona`, `sanctitas`, `exorcista`.

## English-substance changes

| Chunk | Row | Before | After |
|---|---|---|---|
| 13-d | *mamona* "mammon" | `loves Mammon more` | `loves [mammon]{g:mamona} more` |

The only change is the lower case of the row (Douay "mammon"). The personification was not marked in the Latin (*plus amat mamonam*).

## 07-c

**Skipped**
- *cristicole* "Christians": only the singular *cristicola meretur*. It has its own row (*cristicola* "worshipper of Christ", wave 9), and the English already reads "the worshipper of Christ" (n. glosses it). I left it untagged because that row is outside this list (see coordinator note).

## 07-d

**Skipped**
- *in confuso (distribucio pecunie)*: no form; only *confundere / confundunt*
- *questor*: only *questum* "gain"

## 08-b

**Tag-only**
- `or each single such confessor, errs` → `or each single such [confessor]{g:confessor}, errs`

**Skipped**
- *in confuso (distribucio pecunie)*: only *confunditur*
- *curator*: only *curat* (the verb)

## 08-c

**Tag-only**
- `known to any priest confessor whatever` → `known to any priest [confessor]{g:confessor} whatever`
- `or rector or parish priest` → `or [rector]{g:rector} or parish priest`
- `would compel [men] to examine` → `would [compel]{g:coaccio} [men] to examine` (*cogerent*)

**Skipped**
- *questor*: only *questum*
- *curator*: only *curato / curatus* (the *curatus* row)

## 08-d

**Tag-only**
- `or any officer of the church whatever` → `or any [officer]{g:officiarius} of the church whatever` (*ecclesie officiarium*)
- `pay his confessor money` → `pay his [confessor]{g:confessor} money`

**Skipped**
- *questor*: only *questu / questum*
- *curator*: only *curatum / curatur*
- *sacramentare*: only the adjective *sacramentale*

## 09-b

**Skipped**
- *in confuso (distribucio pecunie)*: *in confuso* here is James's counsel to confess, addressed to priests and seculars alike, and has nothing to do with money. It is rendered "[indistinctly]{g:confuse}" (the *confuse* row), and n. 6 says so. It is not the row's sense.
- *confessor*: the print has only *confessio / confessus*; *Confessor* occurs only as A's variant at 136.9 (in the notes)

## 10-a

**Tag-only**
- `that the confessor carefully inquires` → `that the [confessor]{g:confessor} carefully inquires`

**Skipped**
- *questor*: only *questum*
- *curator*: *ex aliis factis curatorum* means parish clergy, rendered "[curates]{g:curatus}". That is not the row's *curator domorum / curatoris officium* (see coordinator note).
- *sacramentare*: only *sacramentaliter*

## 10-b

**Skipped**
- *confessor*: only *confessa / confessio*

## 10-c

**Tag-only**
- `that the confessor, with pious intention` → `that the [confessor]{g:confessor}, with pious intention`

## 10-d

**Tag-only**
- `nor rectors, nor provosts` → `nor [rectors]{g:rector}, nor provosts`

**Skipped**
- *curator*: only *curato*

## 11-a

**Tag-only**
- `the observances of ceremonies.` → `the observances of [ceremonies]{g:cerimonia}.` (¶7; the Latin there prints *erimoniarum*: see coordinator note). The ¶8 *cerimonias* then follows untagged.

**Skipped**
- *confessor*: only *confessio* forms
- *equivocantes*: only the finite verb *equivocant* "they equivocate", not the substantive
- *sacramentare*: only the noun *sacramenta*

## 12-c

**Tag-only**
- `Further, it seems that parishioners, since` → `Further, it seems that [parishioners]{g:parrochianus}, since`
- `religion of a rector, are bound` → `religion of a [rector]{g:rector}, are bound`
- `fails in the office of curator, sins` → `fails in the office of [curator]{g:curator}, sins` (*a curatoris officio*: the row's own phrase; the editor's reading, all the MSS *accusatoris*, n. 11)

**Skipped**
- *cerimonia*: only the adjective *decimacione cerimoniali* ("the ceremonial tithing")

## 12-d

**Tag-only**
- `the occasion was wrongly taken` → `the [occasion]{g:occasio-data} was wrongly taken` (*occasio male accepta*; English already the row's "occasion taken"). The earlier *occasione istius / incarnacionis* "on the occasion of" is the plain sense and is left untagged.

**Skipped**
- *curator*: *pompaticam curatorum* means parish clergy, rendered "[curates]{g:curatus}" (coordinator note)

## 13-b

**Skipped**
- *curator*: *curatorum secularium* "secular [curates]{g:curatus}" means parish clergy (coordinator note)

## 13-d

**Substantive**
- `loves Mammon more` → `loves [mammon]{g:mamona} more`

**Skipped**
- *curator*: only *curatos / curatum*

## 14-b

**Tag-only**
- `holiness of its persons` → `[holiness]{g:sanctitas} of its persons` (*personarum sanctitate*)
- `[idolatrous]{g:ydolatra} ceremonies` → `[idolatrous]{g:ydolatra} [ceremonies]{g:cerimonia}` (*cerimoniis ydolatris*)

**Skipped**
- *curator*: *in defectu curatorum* "in default of the [curates]{g:curatus}" means parish clergy (coordinator note)
- *sacramentare*: only *sacramentali / sacramentalia*

## 14-d

**Tag-only**
- `pretend holiness` → `pretend [holiness]{g:sanctitas}`

## 15-b

**Tag-only**
- `in sign of holiness` → `in sign of [holiness]{g:sanctitas}`

**Skipped**
- *sacramentare*: only *sacramentaliter*

## 15-c

**Tag-only**
- `a supereminence of holiness` → `a supereminence of [holiness]{g:sanctitas}`
- `the mammon of iniquity, the wiser` → `the [mammon]{g:mamona} of iniquity, the wiser` (Luke 16:9, Douay wording unchanged)

## 15-d

**Tag-only**
- `to the acolyte the exorcist, to` → `to the acolyte the [exorcist]{g:exorcista}, to`

**Skipped**
- *curator*: only *curatis*

## 16-b

**Tag-only**
- `holiness and knowledge` → `[holiness]{g:sanctitas} and knowledge`

## 16-d

**Skipped**
- *sacramentare*: only *sacramentaliter*

## 17-b

**Skipped**
- *curator*: only *curati*
- *sacramentare*: only the noun *sacramenta*

## For the coordinator

- **11-a ¶7, a transcription point (reported, not repaired):** the Latin reads *secundum erimoniarum observancias*, which is surely *cerimoniarum* with the initial *c* lost. Please check it against `text/blasphemia/bt/` and the plate (p. 159). The English ("observances of ceremonies") already takes it as *cerimoniarum*, and is now tagged.
- **The *curator* row against bare *curatores* "curates".** The row's qualifier (*domorum; curatoris officium*) and its note ("kept for the play with *curatus*") cover only 12-c's *curatoris officium*, which I tagged. Five other places have bare *curatores* in the plain sense of parish clergy, rendered "curates": 10-a, 12-d, 13-b and 14-b, each tagged `{g:curatus}`, a row whose lemma is not the Latin word; and 12-c ¶5 *decime curatorum* "the tithes of the curates", untagged. The older row *curatores animarum* "curators of souls" points the other way. I left all five alone. A ruling is wanted: either bare *curatores* = "curates" goes under its own row (or a CONTEXTUAL *curator* row), or the five become "curators".
- **07-c *cristicola*:** the singular has its own wave-9 row, which is older than 07-c's wave (W9). The English matches that row, but it is untagged. It is outside list B, so I did not tag it; `[worshipper of Christ]{g:cristicola}` would do it.
- **08-d ¶3 *suorum officiariorum*:** rendered "officers", but untagged under the older *officiarii* row. It is outside this list, so I left it.
- **Shared keys:** `occasio-data` serves both halves of the *occasio data / occasio accepta* row; 12-d's tag is on the *accepta* half. `coaccio` is used for the verb *cogere* (same row).
