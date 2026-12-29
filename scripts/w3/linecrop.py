"""Crop printed lines that contain given strings: linecrop.py SLUG OFFSET OUT.png PAGE:string [PAGE:string …]  (about ±1 line)"""
import sys
from PIL import Image
S, off, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; o = []
for a in sys.argv[4:]:
    p, w = a.split(':', 1); p = int(p)
    L = [l for l in open(f'text/{S}/bt/p{p:03}.txt').read().split('\n') if l.strip()]
    im = Image.open(f'text/{S}/raw/leaves/n{p+off:04d}.jpg'); k = im.size[1] / 2406
    i = next(n for n, l in enumerate(L) if w in l); y = int((252 + i * 51.6) * k)
    o.append(im.crop((150, max(0, y - int(75*k)), im.size[0], y + int(80*k))))
W = max(x.size[0] for x in o); H = sum(x.size[1] + 16 for x in o); c = Image.new('RGB', (W, H), 'red'); y = 0
for x in o: c.paste(x, (0, y)); y += x.size[1] + 16
c.resize((1500, int(H * 1500 / W))).save(out)
