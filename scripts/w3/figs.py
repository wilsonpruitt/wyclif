"""Footnote figures (bt vs chunks) and gaps between the ¶ ranges: figs.py SLUG FIRST LAST"""
import re,glob,sys
S,P0,P1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
sup=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹','0123456789')
fs=sorted(glob.glob(f'chunks/{S}/wyc-*.md'))
A=[]; prev=None
for f in fs:
    s=open(f).read()
    for l in s.split('\n'):
        if l.startswith('>'):
            for m in re.finditer(r'\[p\. (\d+)\]|([⁰¹²³⁴⁵⁶⁷⁸⁹]+)',l):
                if m.group(1): pg=int(m.group(1))
                else: A.append((pg,m.group(2).translate(sup)))
        m=re.match(r'## ¶\d+ · (\d+)\.(\d+)–(\d+)\.(\d+)',l)
        if m:
            a=tuple(map(int,m.groups()))
            if prev and not (a[0]==prev[2] and a[1]==prev[3]+1 or a[0]==prev[2]+1 and a[1]==1): print('gap',f[-9:],prev,a)
            prev=a
B=[]
for p in range(P0,P1+1):
    for l in open(f'text/{S}/bt/p{p:03}.txt'):
        if l.startswith('#'): continue
        for m in re.finditer(r'\^(\d+)',l): B.append((p,m.group(1)))
from collections import Counter
print('in bt not chunks',sorted((Counter(B)-Counter(A)).elements())); print('in chunks not bt',sorted((Counter(A)-Counter(B)).elements())); print(len(A),len(B))
