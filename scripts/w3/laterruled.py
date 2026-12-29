"""Later-ruled sweep at a tract's end: glossary rows ruled on or after DATE by OTHER works whose lemma stands in this tract's Latin,
with the paragraph's English when it lacks the ruled word.   laterruled.py SLUG "Own short title" DATE"""
import re, glob, sys
slug, own, date = sys.argv[1:4]
rows = [l for l in open('GLOSSARY.md') if (m := re.search(r'Ruled (\d{4}-\d\d-\d\d)', l)) and m.group(1) >= date and own not in l]
paras = []
for f in sorted(glob.glob(f'chunks/{slug}/wyc-*.md')):
    for b in re.split(r'\n(?=## )', open(f).read()):
        if not b.startswith('## ¶'): continue
        la = ' '.join(l[2:] for l in b.split('\n') if l.startswith('> ')); en = ' '.join(l for l in b.split('\n')[1:] if l and not l.startswith('>'))
        paras.append((f.split(slug + '-')[-1][:-3], b.split(' ·')[0][3:], re.sub(r'[⁰¹²³⁴⁵⁶⁷⁸⁹]', '', la), en))
print(len(rows), 'rows;', len(paras), 'paragraphs'); n = 0
for l in rows:
    c = [x.strip() for x in l.strip('| \n').split(' | ')]
    ws = [w for w in re.findall(r'[a-z]+', re.sub(r'\(.*?\)', '', c[0]).split(';')[0].split('/')[0].lower()) if len(w) > 3]
    if not ws: continue
    st = [w[:max(4, len(w) - 3)] for w in ws]; key = [w[:5].lower() for w in re.findall(r'[A-Za-z]+', re.sub(r'\(.*?\)', '', c[1])) if len(w) > 3]
    for f, k, la, en in paras:
        s = la.lower()
        if all(re.search(r'\b' + x, s) for x in st) and not any(w in en.lower() for w in key):
            i = re.search(r'\b' + st[0], s).start(); n += 1
            print(f'  {c[0][:48]} = {c[1][:44]} | {f} {k} | …{la[max(0, i-30):i+50].strip()}…')
print(n, 'to look at')
