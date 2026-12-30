"""After a § C2 run: apply '## Text changes' (each once), then the note changes, uncurl, lint.
.venv/bin/python chunks/civ-dom-2/_verify/finish.py W [--skip "old text start" ...]"""
import re,sys,glob,subprocess
W=sys.argv[1]; skip=sys.argv[3:] if '--skip' in sys.argv else []
D='chunks/civ-dom-2/'; t=open(D+f'_verify/RESULTS-{W}.md').read(); ids=set(re.findall(r'\b(\d\d-[a-z]|reg-[a-z])\b',t))
if '## Text changes' in t:
    for l in t.split('## Text changes')[1].split('\n## ')[0].split('\n'):
        m=re.match(r'\|[^|]*\| (\S+): "(.*?)" → "(.*?)" \|',l.replace('\\"','"'))
        if not m:
            if l.startswith('| ') and '→' in l: print('BY HAND',l[:200])
            continue
        if any(m[2].startswith(x) for x in skip): print('SKIP',m[2][:60]); continue
        f=D+f'wyc-civ-dom-2-{m[1]}.md'; s=open(f).read(); n=s.count(m[2])
        if n==1: open(f,'w').write(s.replace(m[2],m[3])); print('text',m[1],m[2][:50],'->',m[3][:50])
        else: print('REFUSED',n,m[2][:80])
print(subprocess.run([sys.executable,D+'_verify/apply.py',W],capture_output=True,text=True))
rows=set(re.findall(r'^\| M(\d\d[a-z])-',t,re.M)); fs=[D+f'wyc-civ-dom-2-{r[:2]}-{r[2]}.md' for r in sorted(rows)]
for f in fs:
    s=open(f).read(); open(f,'w').write(s.replace('“','"').replace('”','"'))
print(subprocess.run([sys.executable,'scripts/w3/lint.py',*fs],capture_output=True,text=True).stdout[-300:])
