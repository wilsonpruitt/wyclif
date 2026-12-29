"""A third witness for a volume with fewer than three scans: Tesseract (lat) on the primary scan's leaf images.

    .venv/bin/python scripts/w3/tesswit.py SLUG        (free; ~20 s for 70 pages, 6 processes)

The main column is cut out with the primary OCR's own token boxes (so the apparatus and margins stay out), then
read fresh: character errors are independent of the archive.org OCR, layout errors are not (M2 lesson 2).
Writes text/SLUG/witnesses/tesseract.jsonl in witness.py's format. Needs fetchleaves.py run first.
"""
import csv, io, json, os, subprocess, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from witness import join_hyphens, ROOT   # noqa: E402

slug = sys.argv[1]
o = {r['slug']: r for r in csv.DictReader(open(f'{ROOT}/catalog/plate_offsets.tsv'), delimiter='\t')}[slug]
base, off = f'{ROOT}/text/{slug}', int(o['offset'])
lo, hi = int(o['first_page']) + off, int(o['last_page']) + off
boxes = defaultdict(list)
for l in open(f'{base}/witnesses/{o["item"]}.jsonl', encoding='utf-8'):
    t = json.loads(l)
    if lo <= t['leaf'] <= hi and t.get('box'):
        boxes[t['leaf']].append(t['box'])


def read(leaf):
    im = Image.open(f'{base}/raw/leaves/n{leaf:04d}.jpg').convert('L')
    xs = sorted(min(b[0], b[2]) for b in boxes[leaf]); xe = sorted(max(b[0], b[2]) for b in boxes[leaf])
    ys = sorted(min(b[1], b[3]) for b in boxes[leaf]); ye = sorted(max(b[1], b[3]) for b in boxes[leaf])
    k = SCALE
    h = 26 * k
    c = im.crop((int(xs[len(xs) // 50] * k - 12), int(ys[0] * k - h * .5), int(xe[-1 - len(xe) // 50] * k + 14), int(ye[-1] * k + h * .5)))
    buf = io.BytesIO(); c.save(buf, 'PNG')
    env = dict(os.environ, OMP_THREAD_LIMIT='1')
    r = subprocess.run(['tesseract', '-', '-', '-l', 'lat', '--psm', '6', 'tsv'], input=buf.getvalue(), capture_output=True, env=env)
    out, lines = [], []
    for row in csv.DictReader(io.StringIO(r.stdout.decode()), delimiter='\t', quoting=csv.QUOTE_NONE):
        if row['level'] != '5' or not (row['text'] or '').strip():
            continue
        key = (row['block_num'], row['par_num'], row['line_num'])
        if not lines or lines[-1] != key:
            lines.append(key)
            if out: out[-1]['eol'] = True
        x, y, w, hh = (int(row[f]) for f in ('left', 'top', 'width', 'height'))
        out.append(dict(t=row['text'], leaf=leaf, line=len(lines) - 1, box=[x, y, x + w, y + hh], para=False, head=False, eol=False))
    if out: out[-1]['eol'] = True
    return out


lf0 = max(boxes, key=lambda l: len(boxes[l]))
w0 = Image.open(f'{base}/raw/leaves/n{lf0:04d}.jpg').size[0]
mx = max(max(b[0], b[2]) for b in boxes[lf0])
SCALE = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
assert mx * SCALE <= w0 * 1.02, f'box x {mx} outside the {w0}-px image: pass a scale'
print('image width', w0, 'max box x', mx)
with ThreadPoolExecutor(6) as ex:
    toks = [t for page in ex.map(read, sorted(boxes)) for t in page]
toks = join_hyphens(toks)
with open(f'{base}/witnesses/tesseract.jsonl', 'w', encoding='utf-8') as f:
    for t in toks:
        f.write(json.dumps(t, ensure_ascii=False) + '\n')
print(len(boxes), 'leaves,', len(toks), 'tokens')
