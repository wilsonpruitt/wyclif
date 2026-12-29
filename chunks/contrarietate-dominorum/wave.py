"""Build one translation wave for De blasph.: the brief (scripts/w3/brief.py) plus, appended to it, the runs
that stood by rule (B+, both witnesses garbled) on each chunk's pages, which the card (C10) says the transcription
notes must identify. Usage: .venv/bin/python chunks/contrarietate-dominorum/wave.py 01-b 02-a 02-b 02-c"""
import csv, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ids = sys.argv[1:]
out = subprocess.run([f'{ROOT}/.venv/bin/python', f'{ROOT}/scripts/w3/brief.py', 'contrarietate-dominorum', *ids],
                     capture_output=True, text=True, cwd=ROOT)
print(out.stdout[-600:], out.stderr[-600:])
brief = re.search(r'(/\S+_briefs/\S+\.md)', out.stdout).group(1)
rules = list(csv.DictReader(open(f'{ROOT}/text/contrarietate-dominorum/bplus_rules.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE))
add = ['\n\n## Runs that stood by rule (B+), for your transcription notes\n',
       'Both OCR witnesses garbled these; the blind transcription stands (card C10). Name each in its chunk\'s\n'
       'transcription notes as page + printed words ("stood by rule"); a run longer than a line was read by the\n'
       'transcriber alone: say so.\n']
for cid in ids:
    fm = open(f'{ROOT}/chunks/contrarietate-dominorum/wyc-contrarietate-dominorum-{cid}.md').read()
    m = re.search(r'pages: "(\d+)\.(\d+)–(\d+)\.(\d+)"', fm)
    p0, p1 = int(m.group(1)), int(m.group(3))
    rows = [r for r in rules if p0 <= int(r['page']) <= p1]
    add.append(f'- **{cid}** (pp. {p0}–{p1}): ' + ('; '.join(f'p. {r["page"]} *{r["transcription"][:80]}*' for r in rows)
                                                  if rows else 'none') + '\n')

open(brief, 'a').write(''.join(add))
print('appended rule runs to', brief)
