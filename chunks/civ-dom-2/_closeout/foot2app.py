"""The page foot as read from the plates (text/civ-dom-2/foot/) → apparatus.json (keyed by leaf), replacing the OCR foot.
Entries that are only the manuscript's marginal contents notes ('In marg.: Equus scabiosus.') are left out of the brief,
except short ones (≤ 2 words), which may be corrections of the text ('14. In marg.: debent.')."""
import glob, json, os, re, shutil
B = 'text/civ-dom-2'
if not os.path.exists(f'{B}/apparatus_ocr.json'): shutil.copy(f'{B}/apparatus.json', f'{B}/apparatus_ocr.json')
app, kept, dropped, bad = {}, 0, 0, []
for f in sorted(glob.glob(f'{B}/foot/p*.txt')):
    pg = int(re.search(r'p(\d+)', os.path.basename(f)).group(1)); out = []
    for l in open(f, encoding='utf-8').read().split('\n'):
        l = l.strip()
        if not l or l == '(no foot)': continue
        m = re.match(r'^[\d,\-–— ]+(?:et \d+)?\.? *[Ii]n marg\.? ?:? *(.*)$', l)
        if m and 'cod' not in l.lower() and 'manu' not in l and len(m.group(1).split()) > 2: dropped += 1; continue
        if l != '---' and not re.match(r'^\d', l): bad.append((pg, l[:70]))
        kept += l != '---'; out.append(l)
    app[str(pg + 7)] = '\n'.join(out)
json.dump(app, open(f'{B}/apparatus.json', 'w'), ensure_ascii=False, indent=0)
print(len(app), 'pages;', kept, 'entries kept;', dropped, 'marginal contents notes left out')
for b in bad: print('no line number:', b)
