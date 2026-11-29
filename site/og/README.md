Source for `site/static/og.png` (1200x630), the social-preview card, drawn in the site's own look (see `../DESIGN.md`):
linen paper, iron-gall ink, Libre Caslon (the four `fonts/*.woff2` files, latin subset, SIL OFL), and the Dialogus
disputation strip taken from the real chapter data. To regenerate (needs Google Chrome for the screenshot):

    .venv/bin/python site/build.py && .venv/bin/python site/og/make_og.py

`make_og.py` reads `site/dist/dialogus/index.html`, writes `og.html` here and `../static/og.png`. The page tags
(og:*, twitter:*) are written by `page()` in `site/build.py`; `og.png` is copied to `/og.png` by `render_static`.
