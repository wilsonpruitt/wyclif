"""Foot-check sheets (WORKFLOW standing trap): for each page, the lower part of the plate + the OCR foot text."""
import json, os, sys
from PIL import Image
ROOT = os.path.expanduser('~/wyclif'); SLUG = 'blasphemia'; OFF = 43
out = f'{ROOT}/text/{SLUG}/foot_check'; os.makedirs(out, exist_ok=True)
app = json.load(open(f'{ROOT}/text/{SLUG}/apparatus.json'))
for pg in range(1, 289):
    src = f'{ROOT}/text/{SLUG}/raw/leaves/n{pg+OFF:04d}.jpg'
    if not os.path.exists(src) or os.path.exists(f'{out}/p{pg:03d}.jpg'):
        continue
    im = Image.open(src); w, h = im.size
    try:
        c = im.crop((0, int(h * 0.42), w, h))
    except OSError:          # still downloading
        continue
    c.thumbnail((1500, 2000)); c.save(f'{out}/p{pg:03d}.jpg', quality=88)
    open(f'{out}/p{pg:03d}.ocr.txt', 'w').write(app.get(str(pg + OFF), '(no OCR foot)') + '\n')
print(len([f for f in os.listdir(out) if f.endswith('.jpg')]), 'sheets')
