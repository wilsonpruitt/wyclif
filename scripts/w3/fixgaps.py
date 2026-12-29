"""Scaffold ¶ ranges that stop one line short because the last word is split: extend them. fixgaps.py SLUG (drafts only)."""
import re, sys, glob
s = sys.argv[1]; n = 0
for f in sorted(glob.glob(f'chunks/{s}/wyc-{s}-*.md')):
    t = open(f).read()
    if 'status: draft' not in t: continue
    H = list(re.finditer(r'^## ¶(\d+) · (\d+)\.(\d+)–(\d+)\.(\d+)$', t, re.M))
    for a, b in reversed(list(zip(H, H[1:]))):
        if a[4] == b[2] and int(b[3]) - int(a[5]) == 2:
            new = f'## ¶{a[1]} · {a[2]}.{a[3]}–{a[4]}.{int(a[5]) + 1}'; t = t[:a.start()] + new + t[a.end():]; n += 1
    open(f, 'w').write(t)
print(n, 'ranges extended')
