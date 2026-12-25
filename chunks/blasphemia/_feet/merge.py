"""Append the plate-read foot entries (feet-A/B/C.tsv) to apparatus.json, page by page. Idempotent: keeps the
original OCR in apparatus.ocr.json and rebuilds from it."""
import csv, json, os, shutil
ROOT = os.path.expanduser('~/wyclif'); OFF = 43; d = f'{ROOT}/text/blasphemia'
if not os.path.exists(f'{d}/apparatus.ocr.json'):
    shutil.copy(f'{d}/apparatus.json', f'{d}/apparatus.ocr.json')
app = json.load(open(f'{d}/apparatus.ocr.json'))
rows = {}
for part in 'ABC':
    for r in csv.DictReader(open(f'{ROOT}/chunks/blasphemia/_feet/feet-{part}.tsv'), delimiter='\t'):
        if r['status'] != 'ok':
            rows.setdefault(int(r['page']), []).append(r)
for pg, rs in rows.items():
    k = str(pg + OFF)
    block = '\n'.join(f"{r['foot_as_printed'].strip()}" for r in rs)
    app[k] = (app.get(k, '').rstrip() + '\n\n[Read from the plate (the OCR above lost or garbled these entries; '
              'where they differ, these govern):]\n' + block + '\n')
json.dump(app, open(f'{d}/apparatus.json', 'w'), ensure_ascii=False, indent=0)
print(len(rows), 'pages amended,', sum(map(len, rows.values())), 'entries')
