"""Build one translation wave for De civ. dom. I: the brief (scripts/w3/brief.py) plus, appended to it, the runs
that stood by rule (B+, both witnesses garbled) on each chunk's pages, which the card (C10) says the transcription
notes must identify. Usage: .venv/bin/python chunks/civ-dom-1/wave.py 01-b 02-a 02-b 02-c"""
import csv, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ids = sys.argv[1:]
out = subprocess.run([f'{ROOT}/.venv/bin/python', f'{ROOT}/scripts/w3/brief.py', 'civ-dom-1', *ids],
                     capture_output=True, text=True, cwd=ROOT)
print(out.stdout[-600:], out.stderr[-600:])
brief = re.search(r'(/\S+_briefs/\S+\.md)', out.stdout).group(1)
rules = list(csv.DictReader(open(f'{ROOT}/text/civ-dom-1/bplus_rules.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE))
add = ['\n\n## Runs that stood by rule (B+), for your transcription notes\n',
       'Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk\'s\n'
       'transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the\n'
       'transcriber alone: say so.\n']
for cid in ids:
    fm = open(f'{ROOT}/chunks/civ-dom-1/wyc-civ-dom-1-{cid}.md').read()
    m = re.search(r'pages: "(\d+)\.(\d+)–(\d+)\.(\d+)"', fm)
    p0, p1 = int(m.group(1)), int(m.group(3))
    rows = [r for r in rules if p0 <= int(r['page']) <= p1]
    add.append(f'- **{cid}** (pp. {p0}–{p1}): ' + ('; '.join(f'p. {r["page"]} *{r["transcription"][:80]}*' for r in rows)
                                                  if rows else 'none') + '\n')
open(brief, 'a').write(''.join(add))
print('appended rule runs to', brief)

# Poole's readings block (2026-11-24): the apparatus text above lost the small-type Latin readings on most pages.
strips = ['\n\n## Poole\'s textual readings: read them from the plate strips\n',
          'The apparatus text given above for each page is the scans\' OCR. It keeps Poole\'s English commentary but has\n'
          'LOST most of his small-type Latin readings block (the first lines under the text: "10. pro conversionis\n'
          'suspicor conversi", "22. xxxvii.: cod. 3a", "4. non 2da manu additum"), so "(none)" or a commentary-only\n'
          'apparatus above does NOT mean there are no readings. For EVERY page of your chunks, read the strip\n'
          '`text/civ-dom-1/readings_strips/pNNN.jpg` (NNN = page, three digits; one Read per page): it starts just\n'
          'under the page\'s last line of Latin. The strip decides; apply the card\'s apparatus rules to what it shows (a\n'
          'reading that changes the sense gets a T note; 2da manu per the card). If the block runs off the strip\'s foot,\n'
          'open the full plate `text/civ-dom-1/raw/leaves/nLLLL.jpg` (LLLL = page + 39, four digits).\n']
open(brief, 'a').write(''.join(strips))
print('appended readings-strip instructions to', brief)
