"""Per-wave coordinator bookkeeping for De apost. (2026-11-28, from De civ. dom. I's).
  .venv/bin/python chunks/civ-dom-2/coord.py W PREV_LAST_LEDGER_PREFIX "card line" [skip-term ...]
Appends _verify/rows-W.md to LEDGER.md after the last row whose id starts with PREV_LAST_LEDGER_PREFIX; adds every
_glossary/props-W.md proposal (term — rendering — where — why) as a GLOSSARY row (coordinator ruling, delegated)
after the last apostasia ruling, except terms listed to skip; appends the card line to the CARD vocabulary item."""
import sys, re
W, prev, cardline = sys.argv[1], sys.argv[2], sys.argv[3]
skip = set(sys.argv[4:])
D = 'chunks/civ-dom-2/'
rows = [l for l in open(f'{D}_verify/rows-{W}.md').read().split('\n') if l.startswith('| M')]
L = open('LEDGER.md').read().split('\n')
i = max(k for k, l in enumerate(L) if l.startswith(f'| {prev}'))
L[i+1:i+1] = rows; open('LEDGER.md', 'w').write('\n'.join(L))
import datetime
R = f"Ruled {datetime.date.today()} (coordinator, delegated; *Civ. dom.* II wave {W}, proposed by the translator)."
new = []
for l in open(f'{D}_glossary/props-{W}.md').read().split('\n'):
    p = [x.strip() for x in l.split(' — ')]
    if len(p) < 4 or p[0] in skip: continue
    why = ' — '.join(p[3:])[:170].rstrip('.').replace('|', '/')
    new.append(f"| {p[0]} | {p[1]} | {why}. {R} |")
g = open('GLOSSARY.md').read().split('\n')
hits = [k for k, l in enumerate(g) if '*Civ. dom.* II wave' in l] or [k for k, l in enumerate(g) if 'Civ. dom.* III wave' in l] or [k for k, l in enumerate(g) if 'Apost.* wave' in l] or [k for k, l in enumerate(g) if 'Off. reg.* wave' in l]
i = max(hits)
g[i+1:i+1] = new; open('GLOSSARY.md', 'w').write('\n'.join(g))
c = open(f'{D}CARD.md').read()
k = c.index('\n', c.rindex('   Wave '))      # end of the last Wave line
c = c[:k] + '\n   ' + cardline + c[k:]
open(f'{D}CARD.md', 'w').write(c)
print(len(rows), 'ledger rows;', len(new), 'glossary rows; card line added')
