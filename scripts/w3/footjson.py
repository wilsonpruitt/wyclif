"""foot/pNNN.txt -> apparatus_read.json, and compare each page's footnote figures in bt/ with its foot. footjson.py SLUG OFFSET"""
import json, re, glob, os, sys
S, off = sys.argv[1], int(sys.argv[2]); D = f'text/{S}/'
app = {}
for f in sorted(glob.glob(D + 'foot/p*.txt')):
    p = os.path.basename(f)[1:4]; ft = open(f).read().strip(); app[str(int(p) + off)] = ft
    b = re.findall(r'\^(\d+)', open(f'{D}bt/p{p}.txt').read())
    n = re.findall(r'^(\d+) ', ft.split('---', 1)[-1], re.M)
    if b != n: print(p, 'text only:', [x for x in b if x not in n], 'foot only:', [x for x in n if x not in b], '' if set(b) ^ set(n) else 'ORDER')
json.dump(app, open(D + 'apparatus_read.json', 'w'), ensure_ascii=False, indent=0); print(len(app), 'pages')
