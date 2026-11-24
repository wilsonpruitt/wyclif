"""Cut, for every page of De civ. dom. I, a strip of the plate from just below the last line of Latin text (anchored by
matching the transcription's last line against a tesseract layout read) down 470 px: Poole's readings block
("cod. ...", "2da manu", "suspicor ...") and the start of his commentary. Why (2026-11-24, wave 1): apparatus.json
(the scans' OCR) kept the English commentary but lost the small-type Latin readings block on most pages, so the
translators read the readings from these strips. Regenerate: zsh chunks/civ-dom-1/readings_tess.sh per page
(seq 1 460 | xargs -P 8 -n1 zsh chunks/civ-dom-1/readings_tess.sh), then python3 chunks/civ-dom-1/readings_strips.py
from the repo root. Outputs are gitignored (text/civ-dom-1/readings_strips/, foot_tess/)."""
import csv,json,statistics,collections,os,re,difflib
from PIL import Image
D='text/civ-dom-1/'; O=D+'readings_strips/'
def n(s): return re.sub(r'[^a-z]','',s.lower())
rep=[]
for p in range(1,461):
    rows=[r for r in csv.DictReader(open(D+f'foot_tess/p{p:03d}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE) if r['level']=='5' and r['text'].strip()]
    L=collections.OrderedDict()
    for r in rows: L.setdefault((r['block_num'],r['par_num'],r['line_num']),[]).append(r)
    lines=sorted((min(int(w['top']) for w in ws),max(int(w['top'])+int(w['height']) for w in ws),' '.join(w['text'] for w in ws)) for ws in L.values())
    bt=[re.sub(r'^\d+\|\s*|^[#>]\s*|¶','',l).strip() for l in open(D+f'bt/p{p:03d}.txt').read().split('\n') if l.strip()]
    last=n(bt[-1])[-40:]; prev=n(bt[-2])[-40:] if len(bt)>1 else ''
    best=(0,None)
    for t,b,x in lines:
        s=max(difflib.SequenceMatcher(None,last,n(x)).ratio(), 0.9*difflib.SequenceMatcher(None,prev,n(x)).ratio())
        if s>best[0]: best=(s,(t,b,x))
    im=Image.open(D+f'raw/leaves/n{p+39:04d}.jpg'); W,H=im.size
    t,b,x=best[1]
    if difflib.SequenceMatcher(None,prev,n(x)).ratio()*0.9>=difflib.SequenceMatcher(None,last,n(x)).ratio(): b+=62  # matched the line before the last
    y0=b+4; y1=min(H,y0+470)
    im.crop((0,y0,W,y1)).save(O+f'p{p:03d}.jpg',quality=82)
    rep.append((round(best[0],2),p,y0))
low=[r for r in rep if r[0]<0.6]
print('low-confidence anchors',len(low),low)
