"""Later-ruled-terms candidates: glossary rows ruled in Blasph. wave N whose lemma occurs in the Latin of a chunk
translated in an earlier wave, where that chunk does not already carry the row's tag. Mechanical list for a
verify-and-apply agent (most hits are false positives). Usage: later_ruled.py > later-ruled-terms.tsv"""
import re, unicodedata, pathlib
R = pathlib.Path(__file__).resolve().parents[3]; C = R/'chunks/blasphemia'
wave = {}
for l in (C/'WAVES.md').read_text().splitlines():
    m = re.match(r'- \[.\] W(\d+): ([\d\- a-z]+?) \(', l)
    if m:
        for c in m.group(2).split(): wave[c] = int(m.group(1))
def slug(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r'[^a-z0-9]+', '-', re.sub(r'\(.*?\)', '', s.lower())).strip('-')
def stem(w): return w[:max(5, len(w)-2)] if len(w) > 5 else w
rows = []
for l in (R/'GLOSSARY.md').read_text().splitlines():
    m = re.search(r'\*Blasph\.\* wave (\d+)', l)
    if not m or not l.startswith('|'): continue
    cells = [x.strip() for x in l.strip('|').split('|')]
    lemma, eng = cells[0], cells[1]
    alts = [a for a in re.split(r'\s*[/;,]\s*', re.sub(r'\(.*?\)', '', lemma)) if a.strip()]
    pats = []
    if alts:
        head = alts[0].split()
        alts = [alts[0]] + [(' '.join(head[:len(head)-len(a.split())] + a.split()) if len(a.split()) < len(head) else a) for a in alts[1:]]
    for a in alts:
        ws = [w for w in re.findall(r'[a-z]+', a.lower()) if len(w) > 2]
        if ws: pats.append([stem(w) for w in ws])
    rows.append((int(m.group(1)), lemma, eng, slug(alts[0]) if alts else slug(lemma), pats))
print('chunk\truled_in_wave\tlemma\trow_english\tlatin_hits')
for f in sorted(C.glob('wyc-blasphemia-*.md')):
    cid = f.stem.replace('wyc-blasphemia-', ''); w = wave.get(cid)
    if w is None: continue
    t = f.read_text(); lat = ' '.join(x[1:].lower() for x in t.splitlines() if x.startswith('>'))
    for rw, lemma, eng, key, pats in rows:
        if rw <= w or f'{{g:{key}}}' in t: continue
        hits = 0
        for p in pats:
            if len(p) == 1: hits += len(re.findall(r'\b' + re.escape(p[0]), lat))
            else:
                hits += len(re.findall(r'\b' + r'\w*\W+(?:\w+\W+){0,2}?'.join(re.escape(s) for s in p), lat))
        if hits: print(f'{cid}\t{rw}\t{lemma}\t{eng}\t{hits}')
