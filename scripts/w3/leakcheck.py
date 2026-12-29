"""Working marks left in the built pages.   leakcheck.py WORD   (WORD = part of the page path, e.g. praevaricantia)"""
import glob, re, sys
bad = re.compile(r'\[verify\]|to-verify|\bto be checked\b|LEDGER|CONTEXTUAL|\[ENGLISH\]|\{g:|\[TITLE\]|RESULTS-|YEAR')
fs = [f for f in glob.glob('site/dist/**/*.html', recursive=True) if sys.argv[1] in f] + ['site/dist/index.html']; n = 0
for f in fs:
    t = re.sub(r'<(script|style).*?</\1>|<[^>]+>', ' ', open(f).read(), flags=re.S)
    for m in bad.finditer(t): n += 1; print(f[-60:], t[max(0, m.start()-60):m.end()+30].strip())
print(len(fs), 'pages;', n, 'working marks')
