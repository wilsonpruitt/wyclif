#!/usr/bin/env python3
"""LEDGER.md source identifications -> xrefs/<work>.tsv (STUDIUM-RETROFIT.md).

Converts only: no new identifications. Fix the ledger or this script and re-run;
never edit a TSV by hand.   Usage: python3 scripts/xrefs.py
"""
import collections, glob, os, re

COLS = ["from", "cue", "to_as_printed", "to", "kind", "status", "note", "comment", "chunk"]

# id prefix -> work (longest prefix first)
PREFIX = [("Kpen", "eucharistia"), ("Kquest", "eucharistia"), ("Lreg", "civ-dom-1"),
          ("DEA", "dialogus"), ("DEB", "dialogus"), ("V", None), ("D", "dialogus"),
          ("E", "ecclesia"), ("P", "potestate-pape"), ("I", "incarnacione"), ("K", "eucharistia"),
          ("L", "civ-dom-1"), ("O", "officio-regis"), ("A", "apostasia"), ("B", "civ-dom-3a"), ("M", "civ-dom-2")]

# slug: (kind, regex of the names the ledger uses)
AUTHORS = {
 "fitzralph": ("adversary", r"FitzRalph|Fitzralph|Ardmac\w+|Ardmach\w+|Armachan\w*|[Ll]ord of Armagh"),
 "thomas": ("adversary", r"Thomas Aquinas|Aquinas|St\.? Thomas|Thomas(?! (?:Becket|of|Brinton|Winterton|Netter|Arundel|Walsingham))"),
 "scotus": ("adversary", r"Duns Scotus|Scotus|Subtle Doctor|Doctor [Ss]ubtilis"),
 "henry": ("adversary", r"Henry of Ghent|Henricus Gandavensis|Gandavensis"),
 "giles": ("adversary", r"Giles of Rome|Aegidius(?: Romanus)?|Egidius"),
 "godfrey": ("adversary", r"Godfrey of Fontaines"),
 "bonaventure": ("adversary", r"Bonaventure|Bonaventura"),
 "ockham": ("adversary", r"Ockham|Occam"),
 "bradwardine": ("adversary", r"Bradwardine"),
 "uthred": ("adversary", r"Uthred(?: of Boldon)?"),
 "woodford": ("adversary", r"(?:William )?Woodford"),
 "kenningham": ("adversary", r"Kenningham|Kynyngham|Cunningham"),
 "augustine": ("source", r"(?:Ps\.[- ]?|Pseudo[- ])?(?:Augustine\w*|Aug\.|August\.)"),
 "gregory": ("source", r"Gregory(?: the Great)?(?! (?:VII|IX|XI|X\b|of))|Greg\."),
 "jerome": ("source", r"(?:Ps\.[- ])?Jerome|Hieronymus"),
 "ambrose": ("source", r"(?:Ps\.[- ])?Ambrose"),
 "chrysostom": ("source", r"(?:Ps\.[- ])?Chrysostom|Chrys\."),
 "bernard": ("source", r"(?:Ps\.[- ])?Bernard(?! (?:Gui|of Parma|de Deo))(?:'s)?"),
 "anselm": ("source", r"Anselm(?! of (?:Laon|Lucca))"),
 "aristotle": ("source", r"(?:Ps\.[- ])?Aristotle|Arist\.|the Philosopher"),
 "grosseteste": ("source", r"(?:Robert )?Grosseteste|Lincolniensis|Lincoln(?='s| (?:on|in|Dict|Ep|Serm))"),
 "lombard": ("source", r"Peter Lombard|Lombard(?!y)|Master of the Sentences"),
 "gratian": ("source", r"Gratian"),
 "hugh": ("source", r"Hugh of St\.? Victor|Hugh(?= )"),
 "isidore": ("source", r"Isidore"), "bede": ("source", r"Bede"), "cyprian": ("source", r"Cyprian"),
 "origen": ("source", r"Origen"), "hilary": ("source", r"Hilary"), "boethius": ("source", r"Boethius"),
 "averroes": ("source", r"Averroes|the Commentator"), "avicenna": ("source", r"Avicenna"),
 "dionysius": ("source", r"(?:Ps\.[- ])?Dionysius(?! (?:Exiguus))"),
 "damascene": ("source", r"(?:John (?:of )?)?Damascene"),
 "leo": ("source", r"Leo the Great|Pope Leo I\b"),
 "seneca": ("source", r"Seneca"), "cicero": ("source", r"Cicero|Tully"),
 "rabanus": ("source", r"Rabanus"), "lyra": ("source", r"(?:Nicholas of )?Lyra"),
 "peraldus": ("source", r"Peraldus"), "higden": ("source", r"Higden"),
}
AUTHOR_RE = re.compile("|".join(rf"(?P<{k}>\b(?:{v})(?!\w))" for k, (_, v) in AUTHORS.items()))

# canon law has no author name in front of it
CANON = re.compile(r"(?P<decretum>\b(?:De cons\.|De pen\.)\s*D\.\s?\d+(?:\s*cc?\.\s?\d+)?"
                   r"|\bC\.\s?\d+\s*q\.\s?\d+(?:\s*cc?\.\s?\d+)?"
                   r"|\bD\.\s?\d+\s*cc?\.\s?\d+)"
                   r"|(?P<x>\bX\s\d+\.\d+\.\d+)|(?P<vi>\bVI\s\d+\.\d+\.\d+)|(?P<clem>\bClem\.\s\d+\.\d+\.\d+)")

FITZ = [("pauperie", r"[Dd]e [Pp]aup(?:erie|\.)(?:\s+Salv(?:atoris|\.))?|\bDPS\b"),
        ("summa", r"Summa(?:\s+(?:de|in)\s+(?:quaest(?:ionibus|\.)|questionibus|qq?\.)\s*(?:Armen(?:orum|\.)))?|[Dd]e (?:[Qq]uaestionibus|[Qq]uest\.|[Qq]uaest\.) Armen(?:orum|\.)?"),
        ("defensio", r"Defens(?:io|orium)(?:\s+curatorum)?"),
        ("sermo", r"[Ss]ermo(?:n|nes)?\b")]

# works written without italics
PLAIN_WORKS = (r"Enarr\. in Ps\.|In Ioh\. tr\.|Tract\. in Ioh\.|De civ\. Dei|De civitate Dei|De Trin(?:\.|itate)|"
               r"De doctr(?:\.|ina)(?: chr(?:\.|ist\.|istiana))?|Ep\.|Epp\.|Serm(?:\.|o|on)|Conf\.|Enchiridion|"
               r"Retract(?:\.|ationes)|Moralia|Mor\.|Hom\.(?: in [A-Z]\w+\.?)?|Ethics|Eth\.|EN|Physics|Phys\.|"
               r"Metaph(?:\.|ysics)|Topics|Pol(?:\.|itics)|Soph\. El\.|De anima|De caelo|Gloss|ST|Sent(?:\.|ences)|"
               r"Post\. An\.|Prior An\.|De int\.|Categories|Meteor(?:\.|ology)|Rep\. Par\.|Ord\.|In (?:I|II|III|IV) Sent\.|"
               r"Hom\. in Ev\.|Opus imperf(?:ectum|\.)|Regist(?:rum|\.)|De vera rel(?:\.|igione)|QVNT|"
               r"Cur Deus homo|Monologion|Proslogion|De consideratione|Summa")

LOCUS = re.compile(r"^[\s,]*((?:(?:[IVXL]+(?:-[IVXL]+)?|\d+[a-z]?|pref\.)(?:[.:]\d+(?:[–-]\d+)?)*"
                   r"(?:[ ,]+(?:(?:qq?|aa?|cc?|d|dist|tr|lib|bk|ch|chs|n)\.?\s?|§+\s?)\d+(?:[–-]\d+)?)*)"
                   r"|(?:(?:(?:qq?|aa?|cc?|d|dist|tr|ch)\.\s?|§+\s?)\d+(?:[–-]\d+)?"
                   r"(?:[ ,]+(?:(?:qq?|aa?|cc?|d)\.\s?|§+\s?)\d+(?:[–-]\d+)?)*))")


def roman(s):
    v = {"I": 1, "V": 5, "X": 10, "L": 50}
    t = 0
    for i, c in enumerate(s):
        t += -v[c] if i + 1 < len(s) and v[s[i + 1]] > v[c] else v[c]
    return t


def fitz_id(seg):
    for slug, pat in FITZ:
        m = re.search(pat, seg)
        if not m:
            continue
        rest = seg[m.end():].lstrip(" *,")
        if slug in ("pauperie", "summa"):
            rest = re.sub(r"^[ivxl]+(?=[.,])", lambda m: m.group(0).upper(), rest)
            l = re.match(r"(?:\(Wyclif [IVXL]+\)\s*)?([IVXL]+|\d+)(?:\s*(?:cc?\.|ch\.|\.|,)\s*(\d+))?", rest)
            if l:
                book = l.group(1) if l.group(1).isdigit() else str(roman(l.group(1)))
                ch = f".{l.group(2)}" if l.group(2) else ""
                if slug == "pauperie":  # keep the roman book the scholarship uses
                    book = l.group(1)
                return slug, f"fitzralph.{slug}:{book}{ch}", m.group(0) + " " + l.group(0)
        return slug, f"fitzralph.{slug}", m.group(0)
    return None, "", ""


# an italic phrase is a work only if it starts like a title; otherwise it is quoted Latin
TITLE = re.compile(r"^(?:De|Contra|C\.|In|Ad|Super|Enarr|En\.|Ep|Epp|Epist|Serm|Tract|Conf|Summa|Cur|Moral|Mor\.|Hom|"
                   r"Dial|Quaest|Liber|Libri|Expos|Comm|Retract|Enchir|Solil|Monolog|Proslog|Apolog|Registrum|Regula|"
                   r"Hexa|Etymol|Etym|Phys|Metaph|Eth|EN\b|Pol|Top|Soph|Cat|Meteor|Post|Prior|An\.|Gen\.|Historia|HE\b|"
                   r"Glossa|Gloss|Didasc|Dict|Opus|Vita|Homil|Lib\.|Moralia|CDH|Secretum|Sent)")

# variant spellings in the ledger -> one slug per work
ALIAS = {
    "de-civitate-dei": "de-civ-dei", "civ-dei": "de-civ-dei",
    "enarrationes-in-ps": "enarr-in-ps", "en-in-ps": "enarr-in-ps", "enarr": "enarr-in-ps",
    "de-doctrina-christiana": "de-doctr-chr", "de-doctr-christ": "de-doctr-chr", "de-doctr-christiana": "de-doctr-chr",
    "de-doctr": "de-doctr-chr", "de-doctrina-chr": "de-doctr-chr",
    "de-trin": "de-trinitate", "epp": "ep", "epistola": "ep", "serm": "sermo", "sermon": "sermo",
    "mor": "moralia", "conf": "confessiones", "eth": "ethics", "en": "ethics", "phys": "physics",
    "metaph": "metaphysics", "pol": "politics", "in-ioh-tr": "in-ioh", "tract-in-ioh": "in-ioh",
    "in-ioh-ev-tract": "in-ioh", "retract": "retractationes", "cdh": "cur-deus-homo",
    "de-gen-ad-litt": "de-gen-ad-litteram", "gen-ad-litt": "de-gen-ad-litteram",
    "de-off": "de-officiis", "de-sacr": "de-sacramentis", "de-div-qu-83": "de-div-qq-83",
    "de-div-quaest-83": "de-div-qq-83", "de-div-qq-lxxxiii": "de-div-qq-83",
    "de-serm-dom": "de-sermone-domini", "de-serm-dom-in-monte": "de-sermone-domini",
    "de-sermone-domini-in-monte": "de-sermone-domini", "sentences": "sent",
}


def work_slug(w):
    w = re.sub(r"[*.]", "", w).strip().lower()
    w = re.sub(r"[^a-z0-9]+", "-", w).strip("-")
    return ALIAS.get(w, w)


def places(claim):
    """-> list of (printed, id, author, kind, comment)."""
    out = []
    # modern editors are not authorities: drop what follows "the editor/Loserth/Poole ..."
    hits = [(m.start(), m.end(), "A", m.lastgroup, m.group(0)) for m in AUTHOR_RE.finditer(claim)]
    hits += [(m.start(), m.end(), "C", m.lastgroup, m.group(0)) for m in CANON.finditer(claim)]
    hits.sort()
    for i, (s, e, typ, slug, text) in enumerate(hits):
        if typ == "C":
            work = {"decretum": "gratian.decretum", "x": "decretals.x", "vi": "decretals.vi",
                    "clem": "decretals.clem"}[slug]
            loc = re.sub(r"^(X|VI|Clem\.)\s", "", text)
            out.append((text, f"{work}:{loc}", work.split(".")[0], "source", ""))
            continue
        kind = AUTHORS[slug][0]
        nxt = next((h[0] for h in hits[i + 1:] if h[2] == "A"), len(claim))
        seg = claim[e:nxt]
        seg = re.split(r";|\bLoserth\b|\bPoole\b|\bPollard\b", seg)[0]
        seg, _, identified = seg.partition(" = ")   # "Wyclif's words = the identification"
        pseudo = "attributed (pseudonymous)" if re.match(r"(Ps\.|Pseudo)", text) else ""
        if slug == "fitzralph":
            _, pid, pr = fitz_id(seg[:120])
            if not pid:
                _, pid, pr = fitz_id(claim)          # "Summa 7.21 of FitzRalph"
            out.append((f"{text} {pr}".strip(), pid, slug, kind, "" if pid else "author only, work not named"))
            continue
        head = seg[:80]
        m = re.match(r"(?:'s)?[\s,]*(?:on\s+)?\*([^*]{2,60})\*", head)
        if m and not TITLE.match(m.group(1)):
            m = None
        if not m:
            m = re.search(rf"(?<!\w)(?:{PLAIN_WORKS})(?!\w)", head)
        if not m and identified:
            head = identified[:80]
            m = re.search(rf"(?<!\w)(?:{PLAIN_WORKS})(?!\w)", head)
        if m:
            raw = m.group(1) if m.re.groups else m.group(0)
            after = head[m.end():].lstrip("*")
            l = LOCUS.match(after)
            loc = l.group(1).strip(" ,.") if l else ""
            printed = f"{text} {raw}" + (f" {loc}" if loc else "")
            if slug == "thomas" and raw.startswith(("ST", "Summa")):
                q = re.match(r"(I-II|II-II|III|II|I)[a]?[\s,]*q\.\s?(\d+)(?:[\s,]*a\.\s?(\d+))?", after.strip(" ,"))
                if q:
                    out.append((printed, f"thomas.st:{q.group(1)}.q{q.group(2)}" + (f"a{q.group(3)}" if q.group(3) else ""),
                                slug, kind, pseudo))
                    continue
            if slug == "henry" and raw.startswith("Summa"):
                q = re.search(r"a\.\s?(\d+)[\s,]*q\.\s?(\d+)", after)
                if q:
                    out.append((printed, f"henry.summa:a{q.group(1)}q{q.group(2)}", slug, kind, pseudo))
                    continue
            ws = work_slug(raw)
            if not ws or len(ws) > 45:
                out.append((text, "", slug, kind, "author only"))
                continue
            out.append((printed, f"{slug}.{ws}" + (f":{loc}" if loc else ""), slug, kind, pseudo))
        else:
            out.append((text, "", slug, kind, "; ".join(x for x in ("author only", pseudo) if x)))
    # one row per distinct target; an author-only mention adds nothing beside a located one
    located = {a for _, pid, a, _, _ in out if pid}
    seen, keep = set(), []
    for p in out:
        key = (p[2], p[1])
        if key in seen or (not p[1] and p[2] in located):
            continue
        seen.add(key)
        keep.append(p)
    return keep


def chunk_refs(ref, work):
    """'ecclesia-01-b / n20', '32-b n. 8', 'prol / headnote' -> [(chunk stem, note|'headnote'|None)]."""
    out = []
    for part in ref.split(";"):
        part = part.strip()
        m = re.match(r"(?:wyc-)?([\w-]+?)(?:\s*/\s*|\s+)(nn?\.?\s?(\d+)|(¶\s?\d+)|headnote)", part)
        stem, note = (m.group(1), m.group(3) or (m.group(4) or "").replace(" ", "") or "headnote") if m else (part.split()[0] if part else "", None)
        w = work
        mm = re.match(r"(apostasia|civ-dom-1|civ-dom-2|civ-dom-3a|dialogus|ecclesia|eucharistia|incarnacione|officio-regis|potestate-pape)-(.*)", stem)
        if mm:
            w, stem = mm.group(1), mm.group(2)
        if not w:
            continue
        for rank, cand in enumerate((stem, re.sub(r"^(\d+)([a-z])$", r"\1-\2", stem), re.sub(r"(\d+)([a-z])$", r"\1", stem))):
            f = f"chunks/{w}/wyc-{w}-{cand}.md"
            if os.path.exists(f):
                out.append((rank, (w, f, note)))
                break
    # a reference naming the file as it is now beats an older pilot numbering
    return [x for _, x in sorted(out, key=lambda r: r[0])]


_cache = {}


def locate(work, path, note):
    """Page.line range of the paragraph holding the note marker."""
    if path not in _cache:
        _cache[path] = open(path, encoding="utf-8").read()
    t = _cache[path]
    stem = os.path.basename(path)[len(f"wyc-{work}-"):-3]
    if note == "headnote":
        return f"wyclif.{work}:{stem}/headnote"
    if note:
        if note.startswith("¶"):
            m = re.search(rf"(?m)^## +{note}(?!\d).*\n", t)
            m = re.compile(r"(?s).").search(t, m.end()) if m else None
        else:
            m = re.search(rf"\[\^{note}\](?!:)", t)
        if not m:
            return f"wyclif.{work}:{stem}"
        heads = [h for h in re.finditer(r"(?m)^## +(.*)$", t) if h.start() < m.start()]
        if heads:
            h = heads[-1].group(1)
            r = re.search(r"·\s*(\d+\.\d+(?:\s*[–-]\s*\d+(?:\.\d+)?)?)", h)   # "¶1 · 9.11–10.24", "Truth · 1.2–2.3"
            if r:
                return f"wyclif.{work}:{r.group(1).replace(' ', '')}"
            if h.startswith("Headnote"):
                return f"wyclif.{work}:{stem}/headnote"
            p = re.match(r"(¶\s*\d+)", h)
            return f"wyclif.{work}:{stem}/{p.group(1).replace(' ', '')}" if p else f"wyclif.{work}:{stem}"
    return f"wyclif.{work}:{stem}"


def main():
    out, review = collections.defaultdict(list), []
    skipped = total = 0
    for line in open("LEDGER.md", encoding="utf-8"):
        if not line.startswith("|") or re.match(r"\|[-:\s|]+$", line):
            continue
        c = [x.strip() for x in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(c) < 5 or c[0] == "id":
            continue
        total += 1
        rid, ref, claim, status = c[0], c[1], c[2], c[3]
        found = places(claim)
        if not found:
            skipped += 1
            continue
        work = next((w for p, w in PREFIX if rid.startswith(p)), None)
        mb = re.match(r"B(\d\d)", rid)                    # B ids span both tomes of De civ. dom. III
        if work == "civ-dom-3a" and (rid.startswith("Breg") or (mb and int(mb.group(1)) >= 19)):
            work = "civ-dom-3b"
        refs = chunk_refs(ref, work)
        if not refs:
            review.append((rid, ref, "chunk not found", claim))
            continue
        w, path, note = refs[0]
        frm = locate(w, path, note)
        for printed, pid, author, kind, comment in found:
            out[w].append([frm, claim, printed, pid, kind, status, note if note and note.isdigit() else "",
                           "; ".join(x for x in (f"ledger {rid}", f"author {author}", comment) if x),
                           os.path.basename(path)[:-3]])
    os.makedirs("xrefs", exist_ok=True)
    for w, rows in out.items():
        with open(f"xrefs/{w}.tsv", "w", encoding="utf-8") as fh:
            fh.write("\t".join(COLS) + "\n")
            for r in rows:
                fh.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    with open("xrefs/REVIEW.md", "w", encoding="utf-8") as fh:
        fh.write("# Rows the converter could not place\n\nFix the ledger or the script and re-run.\n\n")
        for rid, ref, why, claim in review:
            fh.write(f"- **{rid}** ({ref}): {why}. {claim}\n")
    print(f"ledger rows {total}, not citations {skipped}, review {len(review)}")
    for w in sorted(out):
        print(f"  {w:16s}{len(out[w]):5d} places")


if __name__ == "__main__":
    main()
