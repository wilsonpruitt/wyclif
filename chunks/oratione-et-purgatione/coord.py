"""Per-wave coordinator bookkeeping for De apost. (2026-11-28, from De civ. dom. I's).
  .venv/bin/python chunks/oratione-et-purgatione/coord.py W PREV_LAST_LEDGER_PREFIX "card line" [skip-term ...]
Appends _verify/rows-W.md to LEDGER.md after the last row whose id starts with PREV_LAST_LEDGER_PREFIX; adds every
_glossary/props-W.md proposal (term — rendering — where — why) as a GLOSSARY row (coordinator ruling, delegated)
after the last apostasia ruling, except terms listed to skip; appends the card line to the CARD vocabulary item."""
import sys, re
W, prev, cardline = sys.argv[1], sys.argv[2], sys.argv[3]
skip = set(sys.argv[4:])
D = 'chunks/oratione-et-purgatione/'
rows = [l for l in open(f'{D}_verify/rows-{W}.md').read().split('\n') if l.startswith('| QI')]
L = open('LEDGER.md').read().split('\n')
i = max(k for k, l in enumerate(L) if l.startswith(f'| {prev}'))
L[i+1:i+1] = rows; open('LEDGER.md', 'w').write('\n'.join(L))
import datetime
R = f"Ruled {datetime.date.today()} (coordinator, delegated; *Oratione et ecclesiae purgatione* wave {W}, proposed by the translator)."
g0 = open('GLOSSARY.md').read()
def stems(lemma):       # 'cristicole' and 'cristicola' -> the same key; one key per ';' alternative
    return {' '.join(re.sub(r'(arum|orum|ibus|iones|ionis|io|ium|ia|ii|ae|am|as|os|um|us|is|es|em|a|e|i|o)$', '', w)
                     for w in re.findall(r'[a-z]+', alt.lower())) for alt in re.sub(r'\(.*?\)', '', lemma).split(';')} - {''}
ruled = {}
for l in g0.split('\n'):
    c = [x.strip() for x in l.split(' | ')]
    if l.startswith('| ') and len(c) > 1:
        for s in stems(c[0][2:]): ruled.setdefault(s, f'{c[0][2:]} = {c[1]}')
new, dup, near = [], [], []
for l in open(f'{D}_glossary/props-{W}.md').read().split('\n'):
    p = [x.strip() for x in l.split(' — ')]
    if len(p) < 4 or p[0] in skip: continue
    if f'\n| {p[0]} |' in g0: dup.append(p[0]); continue
    near += [f'{p[0]} = {p[1]}  ~  {ruled[s]}' for s in stems(p[0]) if s in ruled]
    why = ' — '.join(p[3:])[:170].rstrip('.').replace('|', '/')
    new.append(f"| {p[0]} | {p[1]} | {why}. {R} |")
g = open('GLOSSARY.md').read().split('\n')
hits = [k for k, l in enumerate(g) if '*Oratione et ecclesiae purgatione* wave' in l or 'Fund. sect.* ' in l] or [k for k, l in enumerate(g) if 'Civ. dom.* III wave' in l] or [k for k, l in enumerate(g) if 'Apost.* wave' in l] or [k for k, l in enumerate(g) if 'Off. reg.* wave' in l]
i = max(hits)
g[i+1:i+1] = new; open('GLOSSARY.md', 'w').write('\n'.join(g))
c = open(f'{D}CARD.md').read()
k = c.index('\n\n', c.index('   Wave lines'))      # end of the wave list
c = c[:k] + '\n   ' + cardline + c[k:]
open(f'{D}CARD.md', 'w').write(c)
print(len(rows), 'ledger rows;', len(new), 'glossary rows; card line added')
if near: print('SAME WORD, OTHER FORM (added; reconcile the renderings):', *near, sep='\n  ')
if dup: print('ALREADY RULED (not added; check the chunk used the row):', '; '.join(dup))
