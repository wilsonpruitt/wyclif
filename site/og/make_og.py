"""Render site/static/og.png (1200x630), the social-preview card, in the site's own look (site/DESIGN.md):
cool linen paper, iron-gall ink, Libre Caslon, and the Dialogus disputation strip drawn from the real chapter data.

    .venv/bin/python site/build.py && .venv/bin/python site/og/make_og.py

Reads site/dist/dialogus/index.html (so build first), writes site/og/og.html and site/static/og.png (headless Chrome).
"""
import os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

src = open(os.path.join(ROOT, 'site', 'dist', 'dialogus', 'index.html'), encoding='utf-8').read()
groups = []
for mv in re.findall(r'<div class="mv"><div class="cols">(.*?)</div><p class="mv-t">', src, re.S):
    cols = []
    for h, bar in re.findall(r'<a class="col"[^>]*style="--h:([0-9.]+)"[^>]*><span class="bar">(.*?)</span><span class="cn">', src and mv, re.S):
        segs = ''.join(f'<span class="seg {k}" style="flex-grow:{v}"></span>'
                       for k, v in re.findall(r'<span class="seg (\w+)" style="flex-grow:(\d+)">', bar))
        cols.append(f'<span class="col" style="--h:{h}"><span class="bar">{segs}</span></span>')
    groups.append(f'<div class="mv" style="flex:{len(cols)}"><div class="cols">{"".join(cols)}</div></div>')
assert len(groups) == 5 and sum(g.count('class="col"') for g in groups) == 38, 'the Dialogus strip changed shape (expected 10+13+10+3+2 columns)'

html = f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:"Libre Caslon Display";src:url("./fonts/LibreCaslonDisplay-normal-400.woff2")}}
@font-face{{font-family:"Libre Caslon Text";src:url("./fonts/LibreCaslonText-normal-400.woff2");font-weight:400;font-style:normal}}
@font-face{{font-family:"Libre Caslon Text";src:url("./fonts/LibreCaslonText-italic-400.woff2");font-weight:400;font-style:italic}}
*{{box-sizing:border-box;margin:0}}
html,body{{width:1200px;height:630px;background:#E7EAE2}}
body{{position:relative;overflow:hidden;font-family:"Libre Caslon Text",Georgia,serif;color:#33291F;font-variant-numeric:oldstyle-nums}}
.wrap{{position:absolute;left:72px;right:72px;top:50px;bottom:44px;display:flex;flex-direction:column}}
h1{{font-family:"Libre Caslon Display",serif;font-weight:400;font-size:92px;line-height:1.04;letter-spacing:-.005em}}
h1 em{{font-family:"Libre Caslon Text",serif;font-style:italic;font-size:80px;color:#7C3F24}}
.sub{{font-size:27px;line-height:1.42;color:#5A5E55;margin-top:20px;max-width:900px}}
.strip{{margin-top:auto}}
.mvs{{display:flex;gap:22px;align-items:flex-start}}
.mv{{min-width:0}}
.cols{{display:flex;gap:3px;align-items:flex-end;height:150px;border-bottom:1.5px solid #33291F}}
.col{{flex:1;min-width:0;height:100%;display:flex;flex-direction:column;justify-content:flex-end}}
.bar{{display:flex;flex-direction:column;height:calc(var(--h)*100%)}}
.seg{{display:block;min-height:1px}}
.seg.truth{{background:#8E4A2B}} .seg.falsehood{{background:#B08A2E}} .seg.author{{background:#9A9D92}}
.foot{{display:flex;justify-content:space-between;align-items:baseline;margin-top:13px;font-size:20px;color:#5A5E55}}
.foot b{{font-weight:400;color:#33291F;font-size:23px}}
</style></head>
<body><div class="wrap">
  <h1>Wyclif&rsquo;s Latin works,<br><em>in English</em></h1>
  <p class="sub">The Latin of the Wyclif Society&rsquo;s edition, with a new English translation, notes and a glossary.</p>
  <div class="strip"><div class="mvs">{"".join(groups)}</div>
    <div class="foot"><span>The <i>Dialogus</i>, chapter by chapter: Truth speaks in russet, Falsehood in gilt.</span><b>wyclif.wrootpress.com</b></div>
  </div>
</div></body></html>'''
open(os.path.join(HERE, 'og.html'), 'w', encoding='utf-8').write(html)
out = os.path.join(ROOT, 'site', 'static', 'og.png')
subprocess.run([CHROME, '--headless', '--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=1200,630',
                f'--screenshot={out}', 'file://' + os.path.join(HERE, 'og.html')], check=True, capture_output=True)
print('wrote', out)
