"""Carry the per-tract tooling of De fundatione sectarum to another tract of the Polemical Works.
    .venv/bin/python scripts/w3/port_tract.py SLUG PREFIX "Title" "Short." FIRST LAST
Copies wave.py, coord.py, the connective/ledger scripts, WAVE-PROMPTS.md and CARD.md with slug, ledger prefix, short title
and image range replaced; keeps any file already there. The CARD's '## The tract' section and first-chunk line are by hand."""
import os, re, sys
slug, pre, title, short, a, b = sys.argv[1:7]
S, D = 'chunks/fundatione-sectarum/', f'chunks/{slug}/'
for d in ('_verify', '_glossary', '_connectives', '_briefs'):
    os.makedirs(D + d, exist_ok=True)
for f in ('wave.py', 'coord.py', 'WAVE-PROMPTS.md', 'CARD.md', '_connectives/extract.py', '_connectives/apply.py', '_verify/apply.py'):
    if os.path.exists(D + f):
        print('kept', f); continue
    t = open(S + f).read()
    t = t.replace('fundatione-sectarum', slug).replace('*De fundatione sectarum*', f'*{title}*')
    if f != 'coord.py':
        t = t.replace('De fund. sect.', short)
    t = t.replace("startswith('| Q')", f"startswith('| {pre}')").replace('*Fund. sect.* wave', f'*{title[3:].capitalize()}* wave')
    t = t.replace("if 'Fund. sect.* ' in l]", f"if '*{title[3:].capitalize()}* wave' in l or 'Fund. sect.* ' in l]")
    t = t.replace(r"\| Q(?:\d\d", rf"\| {pre}(?:\d\d")
    t = re.sub(r'\bQ(?=\d\d|<chunk>|…)', pre, t)
    if f == 'CARD.md':
        t = t.replace('⚠ `Q`, since', f'⚠ `{pre}`: `Q` alone is *De fundatione sectarum*, and').replace('p. 14 = `n0133.jpg`', f'p. {a} = `n{int(a)+119:04d}.jpg`')
        t = t.replace('   Wave 0 (rulings made for this tract; each wave adds its line here):\n', '   Rulings of tract 1 (they stand here), then this tract\'s own waves:\n')
    if f == 'coord.py':                                       # wave lines go under their own heading in the ported card
        t = t.replace("k = c.index('\\n', c.rindex('   Wave '))      # end of the last Wave line", "k = c.index('\\n\\n', c.index('   Wave lines'))      # end of the wave list")
        assert 'Wave lines' in t
    if f == 'CARD.md':
        k = t.index('\n## ', t.index('**The page foot**')) + 1
        t = t[:k] + '## Settled in this tract, wave by wave\n\n   Wave lines (added by coord.py):\n\n' + t[k:]
    open(D + f, 'w').write(t); print('wrote', f)
