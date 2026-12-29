"""Coordinator's reading copy: Latin / English / notes, tags and [p.]-doubles stripped. readview.py SLUG ID [ID …]"""
import re, sys
s = sys.argv[1]
for c in sys.argv[2:]:
    t = open(f'chunks/{s}/wyc-{s}-{c}.md').read()
    t = t.split('\n---\n', 1)[-1].split('\n## Transcription notes')[0]
    t = re.sub(r'\{g:[^}]*\}', '', t); t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'\[([^\]\n\^]{1,60})\](?!\()', lambda m: '[' + m.group(1) + ']' if re.match(r'p\. |\d+$', m.group(1)) else m.group(1), t)
    print(f'######## {c}'); print(re.sub(r'\n\s*\n+', '\n', t))
