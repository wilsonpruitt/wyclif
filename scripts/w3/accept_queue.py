"""Record every open B+ queue item as 'print = transcription' AFTER the coordinator has read the crop sheets. accept_queue.py SLUG"""
import re, sys, datetime
S = f'text/{sys.argv[1]}/'
q = [l.rstrip('\n').split('\t') for l in open(S + 'bplus_queue.tsv')][1:]
with open(S + 'bplus_decisions.tsv', 'w') as f:
    f.write('page\tpos\trule\tforms\treading\tnote\n')
    for r in q: f.write('\t'.join([*r[:4], re.match(r'bt=(.*?) \| fordham', r[3]).group(1), f'print = bt (coordinator, plate {datetime.date.today()})']) + '\n')
print(len(q))
