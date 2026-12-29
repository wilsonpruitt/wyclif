"""Merge the briefs of several short tracts for ONE translator: the first brief whole, then for each other tract only its own
'## The tract' section, the glossary rows the first lacks, and its chunks.   mergebrief.py OUT BRIEF1 BRIEF2 ..."""
import re, sys
out, *fs = sys.argv[1:]
T = [open(f).read() for f in fs]
seen = set(l for l in T[0].split('\n') if l.startswith('| '))
parts = [f'<!-- MERGED BRIEF: {len(fs)} tracts, one translator. Card and glossary below serve all; each further tract follows with its own section. '
         'Where the card names a slug, ledger prefix or page, read the tract you are in. -->\n' + T[0]]
for f, t in zip(fs[1:], T[1:]):
    slug = re.search(r'chunks/([^/]+)/', f).group(1)
    tr = t[t.index('## The tract'):t.index('**The page foot**')]
    pre = re.search(r'Id `(Q[A-Z])<chunk>', t).group(1)
    rows = [l for l in t[t.index('## Glossary ('):t.index('\n## Chunk ')].split('\n') if l.startswith('| ') and l not in seen]
    seen |= set(rows)
    parts.append(f'\n\n# ===== NEXT TRACT: `{slug}` (ledger prefix {pre}) =====\n\n{tr}\n## Further glossary rows\n\n' + '\n'.join(rows) + '\n' + t[t.index('\n## Chunk '):])
open(out, 'w').write(''.join(parts)); print(out, len(''.join(parts)))
