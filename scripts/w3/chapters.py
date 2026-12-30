"""Cut a volume's established Latin into chapter chunk scaffolds (CONVENTIONS §§1, 2, 13).

    .venv/bin/python scripts/w3/chapters.py SLUG [--force]

Reads text/<slug>/pNNN.tok.jsonl (vote.py), linemarks.tsv (linemarks.py), the primary witness
(row positions), sidenotes/<slug>.tsv and plate_decisions.tsv, and writes one scaffold per
chapter to chunks/<slug>/wyc-<slug>-NN.md: front matter filled mechanically, the Latin by the
editor's paragraphs with page.line ranges and [p. N] breaks, an [ENGLISH] slot after each, the
editor's side-notes as an OCR DRAFT keyed to page.line, and the transcription notes the pipeline
knows (plate readings, omitted margin matter). The translator fills the English, the notes, the
title and the headnote, and corrects the side-note draft.

A scaffold that already exists is never overwritten without --force (it may hold a translation).
"""
import csv, glob, itertools, json, os, re, statistics as st, sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
META = {  # per volume: what the scaffold cannot derive
    'dialogus': dict(work_la='Dialogus sive Speculum ecclesie militantis',
                     work_en='Dialogue, or The Mirror of the Church Militant',
                     short='Dial.', editor='Alfred W. Pollard', year=1886, label='Dialogus',
                     # a heading the extraction drops (a half-title read as a running head), checked on the plate
                     extra_heads=[(86, 'EPILOGUS', 'epil', 'Epilogus')]),
    'ecclesia': dict(work_la='Tractatus de ecclesia', work_en='On the Church', short='De eccl.',
                     editor='Johann Loserth', year=1886, label='De ecclesia',
                     pilot='pilots/wyc-ecclesia-01a.md'),
    'potestate-pape': dict(work_la='Tractatus de potestate pape', work_en='On the Power of the Pope',
                           short='De pot. pape', editor='Johann Loserth', year=1907, label='De potestate pape',
                           pilot='pilots/wyc-ecclesia-01a.md',
                           # the medieval compendium of the chapters after the Explicit (pp. 398-406)
                           extra_heads=[(398, 'Incipit Sentencia libri de Potestate Pape', 'comp', 'Compendium')]),
    'incarnacione': dict(work_la='Tractatus de benedicta incarnacione', work_en='On the Blessed Incarnation',
                         short='De incarn.', editor='Edward Harris', year=1886, label='De benedicta incarnacione',
                         pilot='pilots/wyc-ecclesia-01a.md',
                         # pp. 1-2 are a Prologus under the work's title, before Cap. I (B+ volume: the
                         # transcription flags headings and the editor's bracketed arguments itself)
                         prologue=True,
                         # Harris's margin is a running English abstract of the whole treatise (~21,500 words),
                         # not short notes: NOT reproduced (Wilson, 2026-10-21); the headnote says so once
                         sidenotes=False),
    'eucharistia': dict(work_la='Tractatus de eucharistia', work_en='On the Eucharist',
                        short='De euch.', editor='Johann Loserth', year=1892, label='De eucharistia',
                        pilot='pilots/wyc-ecclesia-01a.md',
                        # pp. 1-10 are the medieval compendium of the chapters, under 'Prologus', before Cap. I
                        prologue=True,
                        # the volume's second work restarts at Cap. I (p. 329; its title page is p. 327)
                        parts=[(327, 'pen', 'De eucharistia et penitencia')],
                        # the Questio ad fratres after the Explicit of De penitencia (pp. 347-348; p. 345 is its title)
                        extra_heads=[(347, 'Questio ad fratres de sacramento altaris', 'quest', 'Questio ad fratres')]),
    'civ-dom-1': dict(work_la='Tractatus de civili dominio, liber primus', work_en='On Civil Lordship, Book I',
                      short='De civ. dom. I', editor='Reginald Lane Poole', year=1885, label='De civili dominio I',
                      pilot='pilots/wyc-ecclesia-01a.md',
                      # p. 1: the incipit and the two principles (Ius divinum…, Dominium naturale…) before Cap. I
                      prologue=True,
                      # Poole heads chapters with the bare numeral (I., XXIII.), not 'Capitulum' (B+ '# ' lines)
                      roman_heads=True,
                      # the medieval registrum (summary of the 44 chapters) after the Explicit, pp. 443-460
                      extra_heads=[(443, 'Registrum', 'reg', 'Registrum')],
                      # Poole's margin is a running English abstract (~24,700 words): NOT reproduced (as De incarn.;
                      # Wilson's 'Go' 2026-11-24 took the recommendation, reversible)
                      sidenotes=False),
    'officio-regis': dict(work_la='Tractatus de officio regis', work_en='On the Office of the King',
                          short='De off. reg.', editor='Alfred W. Pollard and Charles Sayle', year=1887,
                          label='De officio regis', pilot='pilots/wyc-ecclesia-01a.md',
                          # p. 1 carries only the work's title: chapter I begins under it, unheaded
                          # chapter III begins at p. 46.5 (small-capital HABITO) with NO printed heading
                          unheaded=[(46, 'Habito')],
                          # the margin is a running English abstract (~8,000 OCR lines): NOT reproduced (as De incarn.,
                          # De civ. dom.; default taken 2026-11-28, reversible)
                          sidenotes=False),
    'apostasia': dict(work_la='Tractatus de apostasia', work_en='On Apostasy',
                      short='De apost.', editor='Michael Henry Dziewicki', year=1889,
                      label='De apostasia', pilot='pilots/wyc-ecclesia-01a.md',
                      # seventeen chapters, CAPITULUM PRIMUM. … SEPTEMDECIMUM.; II and VIII also print a title line
                      # under the heading (De Symonia Religiosorum.; De multiplicacione corporis Christi.)
                      # the margin is a running English abstract (10,137 OCR lines): NOT reproduced (as De incarn.,
                      # De civ. dom., De off. reg.; default taken 2026-12-01, reversible)
                      sidenotes=False),
    'blasphemia': dict(work_la='Tractatus de blasfemia', work_en='On Blasphemy',
                       short='De blasph.', editor='Michael Henry Dziewicki', year=1893,
                       label='De blasphemia', pilot='pilots/wyc-ecclesia-01a.md',
                       # eighteen chapters, CAPITULUM PRIMUM. … OCTAVUMDECIMUM.; p. 270 an italic in-column rubric
                       # (Septem inprecaciones …) as a sub-heading inside its chapter; p. 288 the scribe's colophon.
                       # The margin is a running English abstract (11,676 OCR lines): NOT reproduced (as De apost.)
                       sidenotes=False),
    'fundatione-sectarum': dict(work_la='De fundacione sectarum', work_en='On the Foundation of the Sects',
                                short='De fund. sect.', editor='Rudolf Buddensieg', year=1883,
                                label='De fundatione sectarum', pilot='pilots/wyc-ecclesia-01a.md',
                                # Polemical Works I, tract 1 (pp. 13-80): each tract of the two volumes is its own work here.
                                # p. 13 prints the title and a scrambled colophon line above CAP. I. (told in the headnote);
                                # Buddensieg prints no side-notes
                                sidenotes=False),
    'ordinatione-fratrum': dict(work_la='De ordinacione fratrum', work_en='On the Ordaining of the Friars',
                                short='De ord. frat.', editor='Rudolf Buddensieg', year=1883,
                                label='De ordinatione fratrum', pilot='pilots/wyc-ecclesia-01a.md',
                                # Polemical Works I, tract 2 (pp. 88-106), four chapters; p. 106 scrambled colophon in the column
                                sidenotes=False),
    'nova-praevaricantia': dict(work_la='De nova prevaricancia mandatorum', work_en='On the New Transgression of the Commandments',
                                short='De nov. praev.', editor='Rudolf Buddensieg', year=1883,
                                label='De nova praevaricantia mandatorum', pilot='pilots/wyc-ecclesia-01a.md',
                                # Polemical Works I, tract 3 (pp. 116-150), eight chapters; scrambled colophon in the column, p. 150
                                sidenotes=False),
    'triplici-vinculo': dict(work_la='De triplici vinculo amoris', work_en='On the Threefold Bond of Love',
                             short='De tripl. vinc.', editor='Rudolf Buddensieg', year=1883,
                             label='De triplici vinculo amoris', pilot='pilots/wyc-ecclesia-01a.md',
                             # Polemical Works I, tract 4 (pp. 161-198), ten chapters; scrambled colophon in the column, p. 198
                             sidenotes=False),
    'septem-donis': dict(work_la='De septem donis spiritus sancti', work_en='On the Seven Gifts of the Holy Spirit',
                         short='De sept. don.', editor='Rudolf Buddensieg', year=1883,
                         label='De septem donis Spiritus sancti', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works I, tract 5 (pp. 208-230), nine chapters; scrambled colophon in the column, p. 230
                         sidenotes=False),
    'quattuor-sectis': dict(work_la='De quattuor sectis novellis', work_en='On the Four New Sects',
                         short='De quatt. sect.', editor='Rudolf Buddensieg', year=1883,
                         label='De quattuor sectis novellis', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works I, tract 6 (pp. 241-290), twelve chapters
                         sidenotes=False),
    'purgatorium-sectae': dict(work_la='Purgatorium sectae Christi', work_en='The Purgatory of the Sect of Christ',
                         short='Purg. sect.', editor='Rudolf Buddensieg', year=1883,
                         label='Purgatorium sectae Christi', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works I, tract 7 (pp. 298-316), twelve chapters, one manuscript (Ash)
                         sidenotes=False),
    'novis-ordinibus': dict(work_la='De novis ordinibus', work_en='On the New Orders',
                         short='Nov. ord.', editor='Rudolf Buddensieg', year=1883,
                         label='De novis ordinibus', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works I, tract 8 (pp. 323-336), three chapters, three manuscripts (E, beta, gamma)
                         sidenotes=False),
    'oratione-et-purgatione': dict(work_la='De oratione et ecclesiae purgatione', work_en='On Prayer and the Purging of the Church',
                         short='Orat.', editor='Rudolf Buddensieg', year=1883,
                         label='De oratione et ecclesiae purgatione', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works I, tract 9 (pp. 342-354), five chapters, one manuscript (E)
                         sidenotes=False),
    'diabolo-et-membris': dict(work_la='De diabolo et membris eius', work_en='On the Devil and His Members',
                         short='Diab.', editor='Rudolf Buddensieg', year=1883,
                         label='De diabolo et membris eius', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works I, tract 10 (pp. 361-374), five chapters
                         sidenotes=False),
    'detectione-perfidiarum': dict(work_la='De detectione perfidiarum Antichristi', work_en='On the Detection of the Treacheries of Antichrist',
                         short='Detect.', editor='Rudolf Buddensieg', year=1883,
                         label='De detectione perfidiarum Antichristi', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works I, tract 11 (pp. 380-384), one chapter
                         sidenotes=False),
    'solutione-satanae': dict(work_la='De solutione Satanae', work_en='On the Loosing of Satan',
                         short='Sol. Sath.', editor='Rudolf Buddensieg', year=1883,
                         label='De solutione Satanae', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XII (pp. 391-400)
                         sidenotes=False),
    'mendaciis-fratrum': dict(work_la='De mendaciis fratrum', work_en='On the Lies of the Friars',
                         short='Mend. frat.', editor='Rudolf Buddensieg', year=1883,
                         label='De mendaciis fratrum', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XIII (pp. 405-406)
                         sidenotes=False),
    'descriptio-fratris': dict(work_la='Descriptio fratris', work_en='A Description of a Friar',
                         short='Descr. frat.', editor='Rudolf Buddensieg', year=1883,
                         label='Descriptio fratris', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XIV (pp. 409-409)
                         sidenotes=False),
    'daemonio-meridiano': dict(work_la='De daemonio meridiano', work_en='On the Noonday Demon',
                         short='Daem. merid.', editor='Rudolf Buddensieg', year=1883,
                         label='De daemonio meridiano', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XV (pp. 417-425)
                         sidenotes=False),
    'duobus-haereticis': dict(work_la='De duobus generibus haereticorum', work_en='On the Two Kinds of Heretics',
                         short='Duob. haer.', editor='Rudolf Buddensieg', year=1883,
                         label='De duobus generibus haereticorum', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XVI (pp. 431-432)
                         sidenotes=False),
    'religionibus-vanis': dict(work_la='De religionibus vanis monachorum', work_en='On the Vain Religions of the Monks',
                         short='Rel. van.', editor='Rudolf Buddensieg', year=1883,
                         label='De religionibus vanis monachorum', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XVII (pp. 437-440)
                         sidenotes=False),
    'perfectione-statuum': dict(work_la='De perfectione statuum', work_en='On the Perfection of the States of Life',
                         short='Perf. stat.', editor='Rudolf Buddensieg', year=1883,
                         label='De perfectione statuum', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XVIII (pp. 449-482)
                         sidenotes=False),
    'religione-privata-1': dict(work_la='De religione privata I', work_en='On Private Religion, I',
                         short='Rel. priv. I', editor='Rudolf Buddensieg', year=1883,
                         label='De religione privata I', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XIX (pp. 491-518)
                         sidenotes=False),
    'religione-privata-2': dict(work_la='De religione privata II', work_en='On Private Religion, II',
                         short='Rel. priv. II', editor='Rudolf Buddensieg', year=1883,
                         label='De religione privata II', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XX (pp. 524-536)
                         sidenotes=False),
    'citationibus-frivolis': dict(work_la='De citationibus frivolis', work_en='On Frivolous Citations',
                         short='Cit. friv.', editor='Rudolf Buddensieg', year=1883,
                         label='De citationibus frivolis', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XXI (pp. 546-564)
                         sidenotes=False),
    'dissensione-paparum': dict(work_la='De dissensione paparum', work_en='On the Schism of the Popes',
                         short='Diss. pap.', editor='Rudolf Buddensieg', year=1883,
                         label='De dissensione paparum', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XXII (pp. 570-576)
                         sidenotes=False),
    'cruciata': dict(work_la='Cruciata', work_en='The Crusade',
                         short='Cruc.', editor='Rudolf Buddensieg', year=1883,
                         label='Cruciata', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XXIII (pp. 588-632)
                         sidenotes=False),
    'christo-et-adversario': dict(work_la='De Christo et suo adversario Antichristo', work_en='On Christ and His Adversary Antichrist',
                         short='Christ. adv.', editor='Rudolf Buddensieg', year=1883,
                         label='De Christo et suo adversario Antichristo', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XXIV (pp. 653-692)
                         sidenotes=False),
    'contrarietate-dominorum': dict(work_la='De contrarietate duorum dominorum', work_en='On the Contrariety of Two Lords',
                         short='Contr. dom.', editor='Rudolf Buddensieg', year=1883,
                         label='De contrarietate duorum dominorum', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XXV (pp. 698-713)
                         sidenotes=False),
    'quattuor-imprecationes': dict(work_la='Quattuor imprecationes', work_en='Four Imprecations',
                         short='Quatt. impr.', editor='Rudolf Buddensieg', year=1883,
                         label='Quattuor imprecationes', pilot='pilots/wyc-ecclesia-01a.md',
                         # Polemical Works II, tract XXVI (pp. 713-714)
                         sidenotes=False),
    'civ-dom-2': dict(work_la='Tractatus de civili dominio, liber secundus', work_en='On Civil Lordship, Book II',
                      short='De civ. dom. II', editor='Johann Loserth', year=1900, label='De civili dominio II',
                      pilot='pilots/wyc-ecclesia-01a.md',
                      # Book II (Wyclif Society 1900): chapters I-XVIII, pp. 1-274, then the MS's table of chapters
                      # 'Incipiunt capitula libri 4ti' (pp. 275-283). Side-notes (Poole and Matthew) dropped as on every
                      # B+ volume (reversible)
                      table_head='CAPITULA LIBRI',
                      sidenotes=False),
    'civ-dom-3a': dict(work_la='Tractatus de civili dominio, liber tercius', work_en='On Civil Lordship, Book III',
                       short='De civ. dom. III', editor='Johann Loserth', year=1903, label='De civili dominio III',
                       pilot='pilots/wyc-ecclesia-01a.md',
                       # tome 1 of Book III (Wyclif Society 1903): chapters I-XVIII, pp. 1-376 (chapter I done 2026-12-01
                       # for De apostasia c. 1, A01a-5; the rest from 2026-12-05). Short English side-notes in the
                       # right margin: dropped here as on every B+ volume so far (reversible)
                       sidenotes=False),
    'civ-dom-3b': dict(work_la='Tractatus de civili dominio, liber tercius', work_en='On Civil Lordship, Book III',
                       short='De civ. dom. III', editor='Johann Loserth', year=1904, label='De civili dominio III',
                       pilot='pilots/wyc-ecclesia-01a.md',
                       # tome 2 of Book III (Wyclif Society 1904): chapters XIX-XXVII, pp. 377-647, then the MS's table of
                       # chapters 'Incipiunt capitula libri quinti' (p. 648 to its end), translated as Civ. dom. I's registrum.
                       # Chapter count continues tome 1's. Side-notes dropped as on every B+ volume (reversible)
                       first_chapter=19,
                       table_head='CAPITULA LIBRI',   # the split fires on CAPITULA; INCIPIUNT, a heading token before it, is dropped
                       sidenotes=False),
}
TO_SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
MS_MARK = re.compile(r'^[A-D][¹1l]?\s*\.?\s*\d{1,3}\s*[a-d]\s*\.?$|^\d{2,3}\s*[a-d]?\s*\.$')
BOOKS = ('Gen', 'Exod', 'Lev', 'Num', 'Deut', 'Josh', 'Judg', 'Ruth', 'Sam', 'Kings', 'Chron', 'Ezra',
         'Neh', 'Esth', 'Job', 'Ps', 'Prov', 'Eccl', 'Cant', 'Isa', 'Jer', 'Lam', 'Ezek', 'Dan', 'Hos',
         'Joel', 'Amos', 'Obad', 'Jon', 'Mic', 'Nah', 'Hab', 'Zeph', 'Hag', 'Zech', 'Mal', 'Macc', 'Matt',
         'Mark', 'Luke', 'John', 'Acts', 'Rom', 'Cor', 'Gal', 'Eph', 'Phil', 'Col', 'Thess', 'Tim',
         'Tit', 'Philem', 'Heb', 'James', 'Pet', 'Jude', 'Rev', 'Apoc', 'Isaiah', 'Malachi', 'Ecclesiasti',
         'Greg', 'Aug', 'Past', 'Decret', 'Grat')


def pg_line(marks, offset, leaf, row):
    """Printed page.line for a main-text row, corrected by the nearest printed line mark."""
    ms = marks.get(leaf, [])
    above = [(r, n) for r, n in ms if r <= row]
    ref = max(above) if above else (min(ms) if ms else None)
    off = (ref[1] - (ref[0] + 1)) if ref else 0
    return leaf - offset, row + 1 + off


def main(slug, force=False):
    meta = META[slug]
    off = {r['slug']: r for r in csv.DictReader(open(f'{ROOT}/catalog/plate_offsets.tsv'), delimiter='\t')}[slug]
    item, offset = off['item'], int(off['offset'])
    base = f'{ROOT}/text/{slug}'
    marks = defaultdict(list)
    if os.path.exists(f'{base}/linemarks.tsv'):
        for r in csv.DictReader(open(f'{base}/linemarks.tsv'), delimiter='\t'):
            marks[int(r['leaf'])].append((int(r['row']), int(r['printed'])))
    # row baselines of the primary scan, to place side-notes
    rowy = defaultdict(list)
    for l in open(f'{base}/witnesses/{item}.jsonl'):
        t = json.loads(l)
        rowy[(t['leaf'], t['line'])].append(t['box'][3])
    rowy = {k: st.median(v) for k, v in rowy.items()}
    witnesses = sorted(os.path.basename(p)[:-6] for p in glob.glob(f'{base}/witnesses/*.jsonl'))

    toks = []
    for p in sorted(glob.glob(f'{base}/p*.tok.jsonl')):
        pg = int(re.search(r'p(\d+)\.tok', p).group(1))
        if off.get('last_page') and pg > int(off['last_page']):
            continue                    # the body only: no index or back matter
        for l in open(p):
            t = json.loads(l)
            t['pg'] = pg
            if 'ln' in t:               # B+ (bplus.py): the printed line, counted on the transcription
                t['page'] = pg
            else:
                t['page'], t['ln'] = pg_line(marks, offset, t['leaf'], t['row'])
            toks.append(t)
    bplus = os.path.exists(f'{base}/BPLUS')     # WORKFLOW § B+: the transcription is the text; its check tables differ
    # chapters: split at heading runs that begin with CAPITULUM (a B+ transcription flags every heading itself, so
    # a 'capitulum 12' in running text never counts: De incarn. 1.19)
    chapters, cur, head, dropped = [], [], None, {}
    i = 0
    while i < len(toks):
        t = toks[i]
        numbered = not bplus and ((t['t'].upper() == 'CAPITULUM' or t['t'] == 'CAP.') and i + 1 < len(toks)
                    and (re.fullmatch(r'[0-9IVXLivxl]+[°m.ᵐ]*\.?', toks[i + 1]['t'])
                         # an unflagged heading in capitals with an ordinal WORD (De pot. pape XI, XII), never the
                         # compendium's running 'Capitulum primum premittens' (2026-10-07)
                         or (t['t'] == 'CAPITULUM' and re.fullmatch(r'(UN|DUO)?(PRIMUM|SECUNDUM|TERCIUM|QUARTUM|QUINTUM|SEXTUM|'
                                                                    r'SEPTIMUM|OCTAVUM|NONUM|DECIMUM)\.?', toks[i + 1]['t']))))
        # (B+ heading tokens all carry ln 0, so no line test: a heading word that is ONLY a numeral is the chapter's)
        roman = meta.get('roman_heads') and t['head'] and re.fullmatch(r'[IVXL]+\.?', t['t'])
        if (t['head'] and t['t'].upper().lstrip('[').startswith(('CAPITUL', 'CAP.'))) or numbered or roman:   # '[CAPITULUM II.]' (De off. reg.)
            j = i + 1
            while j < len(toks) and (toks[j]['head'] or (numbered and j == i + 1)):
                j += 1
            if cur or head:
                chapters.append((head, cur))
            head = (' '.join(x['t'] for x in toks[i:j]), toks[i])
            cur = []
            i = j
            continue
        # a chapter the print begins with no heading (De off. reg. III: small capitals only), from META 'unheaded'
        if (not t['head'] and cur and t.get('para')
                and any(t['page'] == pg and t['t'].startswith(w) for pg, w in meta.get('unheaded', []))):
            chapters.append((head, cur))
            head, cur = None, []
        if not t['head']:
            cur.append(t)
        else:                       # a heading that opens no chapter: NOT put in any scaffold, so say so (270.23, 398.1)
            dropped.setdefault(t['page'], []).append(t['t'])
        i += 1
    chapters.append((head, cur))
    for pg, ws in dropped.items():
        print(f"⚠ RUBRIC NOT IN ANY SCAFFOLD, p. {pg}: {' '.join(ws)}  (add it by hand to the chunk, Latin and English)",
              file=sys.stderr)
    units = []                          # (id, label, divisions, heading, body)
    if meta.get('prologue') and chapters and chapters[0][0] is None:
        _, body = chapters.pop(0)
        lead = ' '.join(x['t'] for x in itertools.takewhile(lambda x: x['head'], toks))
        units.append(('prol', 'prologue', f"prologus (heading '{lead}' at {toks[0]['page']}.{toks[0]['ln']})", (lead, toks[0]), body))
    # a second work bound in the volume restarts the chapter count under its own id prefix (De euch.: De penitencia)
    parts_from = sorted(meta.get('parts', []))      # (first page, id prefix, label)
    n, cur_part = meta.get('first_chapter', 1) - 1, None
    for head, body in chapters:
        pg0 = (head[1] if head else body[0])['page']
        part = next((p for p in reversed(parts_from) if pg0 >= p[0]), None)
        if head and meta.get('table_head') and head[0].upper().startswith(meta['table_head']):
            # a closing table of chapters printed under its own heading (Civ. dom. III t. 2: INCIPIUNT CAPITULA ...)
            units.append(('reg', 'Capitula', f"capitula (heading '{head[0]}' at {head[1]['page']}.{head[1]['ln']})", head, body))
            continue
        n = meta.get('first_chapter', 1) if part != cur_part else n + 1      # a later tome continues the count (Civ. dom. III t. 2: XIX)
        cur_part = part
        pre, plab = (part[1], part[2] + ', chapter') if part else ('', 'chapter')
        units.append((f'{pre}{n:02d}', f'{plab} {n}',
                      f"cap. {n}" + (f" (heading '{head[0]}' at {head[1]['page']}.{head[1]['ln']})" if head else ' (unheaded in print)'),
                      head, body))

    def paras_of(body):
        ps, c = [], []
        for t in body:
            if t['para'] and c:
                ps.append(c); c = []
            c.append(t)
        return ps + ([c] if c else [])

    sections = []                       # (id, title label, divisions text, heading, paragraphs)
    for ucid, ulab, udivs, head, body in units:
        cut = None
        for pg, htxt, tag, lab in meta.get('extra_heads', []):
            k = next((i for i, t in enumerate(body) if t['pg'] == pg), None)
            if k:
                cut = (k, htxt, tag, lab)
        parts = [(ucid, ulab, udivs, head, body[:cut[0]] if cut else body)]
        if cut:
            k, htxt, tag, lab = cut
            parts.append((tag, lab, f"{lab} (heading '{htxt}' above {body[k]['page']}.{body[k]['ln']}, read on the plate)",
                          None, body[k:]))
        for cid, lab, divs, hd, bd in parts:
            ps = paras_of(bd)
            span_pages = bd[-1]['page'] - bd[0]['page'] + 1
            k = -(-span_pages // 5) if span_pages > 6 else 1      # CONVENTIONS §1: split long ones at ¶ (≤5 pp, Wilson 2026-09-30)
            if k == 1 or len(ps) < 2:
                sections.append((cid, lab, divs, hd, ps)); continue
            # greedy at the editor's ¶: close a part before the ¶ that would take it past 5 printed pages
            # (a single ¶ longer than that stays whole); a short tail joins the part before it
            groups, g = [], []
            for x in ps:
                if g and x[-1]['page'] - g[0][0]['page'] + 1 > 5:
                    groups.append(g); g = []
                g.append(x)
            if g:
                if groups and sum(len(y) for y in g) < 300 and g[-1][-1]['page'] - groups[-1][0][0]['page'] + 1 <= 6:
                    groups[-1] += g
                else:
                    groups.append(g)
            for j, g in enumerate(groups):
                sections.append((f'{cid}-{"abcdefghijklmnopqrstuvwxyz"[j]}', f'{lab}, part {j + 1}',
                                 divs + f"; part {j + 1} of {len(groups)}, split at the editor's ¶ (CONVENTIONS §1)",
                                 hd if j == 0 else None, g))

    decisions =list(csv.DictReader(open(f'{base}/{"bplus" if bplus else "plate"}_decisions.tsv'), delimiter='\t'))
    checks = {}
    for p in glob.glob(f'{base}/p*.check.tsv'):
        pg = int(re.search(r'p(\d+)\.check', p).group(1))
        checks[pg] = [r for r in csv.DictReader(open(p), delimiter='\t')]
    byrule = defaultdict(list)                  # B+: runs both witnesses garbled, stood by rule (page -> word positions)
    if bplus:
        for r in csv.DictReader(open(f'{base}/bplus_rules.tsv'), delimiter='\t'):
            byrule[int(r['page'])].append(int(r['pos']))
    notes = [r for r in csv.DictReader(open(f'{ROOT}/sidenotes/{slug}.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE)]

    OUT = os.environ.get('CHUNKS_OUT', f'{ROOT}/chunks/{slug}')
    os.makedirs(OUT, exist_ok=True)
    for cid, lab, divs, head, paras in sections:
        body = [t for p_ in paras for t in p_]
        path = f'{OUT}/wyc-{slug}-{cid}.md'
        if os.path.exists(path) and not force:
            print('keep', os.path.basename(path)); continue
        first, last = body[0], body[-1]
        span = f"{first['page']}.{first['ln']}–{last['page']}.{last['ln']}"
        # check counts over the pivot positions this chapter covers, page by page
        rng = defaultdict(lambda: [10 ** 9, -1])
        key = 'wi' if bplus else 'pos'          # B+ check tables are keyed by word index, not token position
        for t in body:
            if t.get(key) is not None and not t.get('foot'):
                r = rng[t['pg']]; r[0] = min(r[0], t[key]); r[1] = max(r[1], t[key])
        rules = Counter()
        for pg, (a, b) in rng.items():
            for r in checks.get(pg, []):
                if a <= int(r['pos']) <= b:
                    rules[r['rule']] += 1
        plate = [d for d in decisions if int(d['page']) in rng and rng[int(d['page'])][0] <= int(d['pos']) <= rng[int(d['page'])][1]
                 or (head and d['rule'] == 'HEAD' and int(d['page']) == head[1]['pg'])]
        words = sum(1 for t in body if not t.get('foot'))
        settled = sum(v for k, v in rules.items() if k in ('R2', 'R3a', 'R3b', 'R5a', 'R6a', 'DEL', 'INS'))
        leaves = sorted({t['leaf'] for t in body})
        if bplus:
            stood = sum(1 for pg, (a, b) in rng.items() for p in byrule.get(pg, []) if a <= p <= b)
            fordham = slug not in ('eucharistia',)   # volumes with no Fordham witness: the vote alone
            source = f'latin_source: B+ (blind transcription, checked against {"Fordham and " if fordham else ""}the vote)'
            check = (f'check: "{words} words; {words - stood - len(plate)} confirmed by {"Fordham or " if fordham else ""}the vote; {stood} runs stood by '
                     f'rule{" (both witnesses garbled)" if fordham else ""}; {len(plate)} read on the plate (see Transcription notes)"')
        else:
            source = 'latin_source: three-witness'
            check = (f'check: "{words} words; {words - settled - len(plate)} unanimous or majority-real; {settled} settled by vote '
                     f'({", ".join(f"{k} {v}" for k, v in sorted(rules.items()) if k in ("R2", "R3a", "R3b", "R5a", "R6a", "DEL", "INS"))}); '
                     f'{len(plate)} read on the plate (see Transcription notes)"')
        out = ['---', f'chunk_id: wyc-{slug}-{cid}', f"work_la: {meta['work_la']}", f"work_en: {meta['work_en']}",
               f'volume_slug: {slug}', f"editor: {meta['editor']}", f"year: {meta['year']}", f'pages: "{span}"',
               f'divisions: "{divs}"', source, f'witnesses: [{", ".join(witnesses)}]', check,
               'italics: none', f'plates: "archive.org {item}, leaves n{leaves[0]}–n{leaves[-1]} (printed p. = leaf {'−' if int(offset) >= 0 else '+'} {abs(int(offset))})"',
               'status: draft', '---', '', f"# *{meta['label']}*, {lab}: [TITLE]", '']
        if cid == sections[0][0]:
            out += ['## Headnote', '', f"[HEADNOTE: see {meta.get('pilot', 'pilots/wyc-dialogus-01.md')}]", '']
        for k, par in enumerate(paras, 1):
            a, b = par[0], par[-1]
            out.append(f"## ¶{k} · {a['page']}.{a['ln']}–{b['page']}.{b['ln']}")
            out.append('')
            if all(t.get('arg') for t in par):
                out += ["<!-- the editor's bracketed argument at the chapter head: a Latin summary, then his own English",
                        '     summary in the same bracket (see the volume CARD for what is translated) -->', '']
            words, pg = [], None
            for t in par:
                if t['page'] != pg:
                    if pg is not None or t is not body[0]:
                        words.append(f"[p. {t['page']}]")
                    pg = t['page']
                if t.get('foot'):               # Harris's footnote figure, keyed to his apparatus: on the word before it
                    if words and not words[-1].startswith('[p.'):
                        words[-1] += t['t'].translate(TO_SUP)
                    continue
                words.append(t['t'])
            if words and words[0].startswith('[p.'):
                words = words[1:] if a is body[0] else words
            text = ' '.join(words)
            if a is body[0]:
                text = f"[p. {a['page']}] " + text
            out += ['> ' + text, '', '[ENGLISH]', '']
        # side-notes: group lines, place at page.line
        pages = {t['leaf'] for t in body}
        grp, groups = [], []
        rows_by_leaf = defaultdict(list)
        for (lf, rw), y in rowy.items():
            rows_by_leaf[lf].append((y, rw))
        for r in notes:
            lf, y, x, txt = int(r['leaf']), float(r['y']), float(r['x']), r['text'].strip()
            if lf not in pages:
                continue
            if grp and lf == grp[-1][0] and abs(x - grp[-1][2]) < 80 and y - grp[-1][1] < 70:
                grp.append((lf, y, x, txt))
            else:
                if grp:
                    groups.append(grp)
                grp = [(lf, y, x, txt)]
        if grp:
            groups.append(grp)
        side, margin = [], []
        for g in groups:
            lf, y = g[0][0], g[0][1]
            txt = ''
            for _, _, _, s in g:
                s = re.sub(r'\s+\d{1,2}\s*$', '', s)          # a glued line number
                txt = txt[:-1] + s if txt.endswith('-') else (txt + ' ' + s).strip()
            ry = min(rows_by_leaf.get(lf, [(y, 0)]), key=lambda v: abs(v[0] - y))[1]
            pgl = pg_line(marks, offset, lf, ry)
            where = f'{pgl[0]}.{pgl[1]}'
            if MS_MARK.match(txt) or re.fullmatch(r'[\d\s.]+', txt):
                margin.append(f'MS mark {txt} ({where})')
            elif any(txt.startswith(b) or f' {b}' in txt[:14] for b in BOOKS) and len(txt) < 40:
                margin.append(f'reference {txt} ({where})')
            else:
                side.append(f'- {where}: {txt}')
        if meta.get('sidenotes', True):
            out += [f"## {meta['editor'].split()[-1]}'s side-notes (PD, verbatim; not our translation)", '',
                    '<!-- OCR DRAFT, grouped by machine: correct every note against the plate (leaf images in',
                    f'     text/{slug}/raw/leaves/ or archive.org/download/{item}/page/nLEAF.jpg), fix the',
                    '     page.line where a note is misplaced, and delete this comment. -->', ''] + side + ['']
        else:
            side = []
        out += ['## Notes', '', '## Transcription notes', '']
        if plate:
            out.append('- **Plate readings** (CONVENTIONS §3.4; page · reading · note):')
            for d in plate:
                out.append(f"  - {d['page']}: *{d['reading']}*" + (f" ({d['note']})" if d['note'] else '') + f" [{d['rule']}]")
        if margin:
            out.append('- **Omitted per §3.5 / kept in the English** (margin matter): ' + '; '.join(margin) + '.')
        out.append('')
        open(path, 'w').write('\n'.join(out))
        print(f"wrote {os.path.basename(path)}: {span}, {len(body)} words, {len(paras)} ¶, {len(side)} side-notes, {len(plate)} plate")


if __name__ == '__main__':
    main(sys.argv[1], '--force' in sys.argv)
