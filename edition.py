"""한국어판 빌드(site/)의 파일을 영문판으로 바꾼다. page(경로) 가 바뀐 내용을 돌려준다. 원본 폴더는 환경변수 VP_SITE."""
import html, json, os, random, re
from functools import lru_cache
from pathlib import Path

from names_en import SUB, dist_name, page_name
from strings import S

SITE = Path(os.environ.get("VP_SITE", "source/site"))
HOST = "https://en.vertapedia.org/"
HAN = re.compile("[가-힣ㄱ-ㅎ]")
TITLE = "Vertebrates of the World"
rd = lambda p: (SITE / p).read_text(encoding="utf-8").replace("\r\n", "\n")
js = lambda p: json.loads(rd(p))
bundle = lru_cache(24)(js)
dump = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":"))

# ---- 이름: 종 영명, 과 영명 ----
TREE = js("data/tree.json")
EN, FAM = {}, {}


def cap(s):
    return s[:1].upper() + s[1:] if s else s


for r in js("data/names.min.json"):
    if r[1] == "s":
        EN[r[2]] = cap(r[4])
    elif r[1] == "f":
        FAM[r[2]] = cap(r[4])


def tree(n):
    if not isinstance(n[3], list):
        return [n[0], EN.get(n[0]) or None, None, n[3]]
    ko = FAM.get(n[1]) if n[0] == "f" else None
    sci = "Unassigned" if HAN.search(n[1]) else n[1]
    return [n[0], sci, ko, [tree(c) for c in n[3]], *n[4:]]


# ---- 문자열 바꾸기 ----
PAIRS = {k: sorted(v.items(), key=lambda x: -len(x[0])) for k, v in S.items()}


def strip_comments(t):
    t = re.sub(r"/\*(?!META|HOME|CITE)[^*]*[가-힣](?:[^*]|\*(?!/))*\*/", "", t)
    return re.sub(r"(^|[\s;{}])//[^\n]*[가-힣][^\n]*", r"\1", t)


def tr(t, *keys):
    t = strip_comments(t)
    for k in keys:
        for a, b in PAIRS[k]:
            t = t.replace(a, b)
    return re.sub(r'(?<!href)lang="ko"', 'lang="en"', t).replace("'ko-KR'", "'en'")


def cut_between(t, a, b, new):
    i = t.index(a)
    return t[:i] + new + t[t.index(b, i):]


# ---- 종 문서 ----
def author(a):
    return re.sub(r"[A-ZÀ-Þ]{3,}", lambda m: m[0].capitalize(), a) if a and a.upper() == a else a


def taxon(x):
    if not x:
        return x
    x = {k: x.get(k) for k in ("sci", "type")}
    if x["sci"] and HAN.search(x["sci"]):
        return None
    return x


def spd(sci_):
    t = rd(f"sp/{sci_}.html")
    i = t.index('id="spd"')
    return t, json.loads(t[t.index("{", i):t.index("</script>", i)])


def en_sections(d):
    w = d.get("wiki")
    if not w:
        return []
    if w.get("en") is not None:
        return bundle(f"data/en/{w['en']}.json").get(d["sci"], [])
    return w.get("sections") or []


def species(d):
    w = d.get("wiki")
    secs = en_sections(d)
    for s in secs:
        s["paras"] = [p if isinstance(p, str) else [x if isinstance(x, str) else ["", *x[1:]] for x in p] for p in s["paras"]]
    side = lambda x: x and dict(sci=x["sci"], name=EN.get(x["sci"]))
    dist = d.get("dist")
    if dist:
        dist = {**dist, "mk": [dist_name(c) for c in dist["m"][:len(dist["mk"])]], "ik": [dist_name(c) for c in (dist.get("i") or [])[:len(dist["ik"])]]}
    ph = [{**p, "place": None if HAN.search(p.get("place") or "") else p.get("place")} for p in d.get("photos") or []]
    for p in ph:
        if p.get("artist"):
            p["artist"] = re.sub(r"\s외(?=\s|$)", " et al.", p["artist"])
    out = {k: d.get(k) for k in ("group", "sci", "type_species", "synonyms", "ebird", "range", "iucn", "inat", "fetched", "pos")}
    out.update(name=EN.get(d["sci"]), en=None, author=author(d.get("author")), dist=dist, photos=ph, refs={},
               prev=side(d.get("prev")), next=side(d.get("next")),
               subspecies=[dict(sci=s["sci"], author=author(s.get("author"))) for s in d.get("subspecies") or []],
               wiki=w and {**{k: v for k, v in w.items() if k in ("title", "url", "revision", "genus_doc", "extract")}, "sections": secs or None})
    for k in ("order", "suborder", "superfamily", "family", "genus", "subfamily", "subgenus"):
        out[k] = taxon(d.get(k))
    if out["family"]:
        out["family"].update(name=None, en=FAM.get(out["family"]["sci"]))
    return out


def plain(p):
    t = p if isinstance(p, str) else "".join(x if isinstance(x, str) else (x[5] if len(x) > 5 and x[5] else "") + x[1] for x in p)
    return re.sub(r"\s+", " ", t).strip()


def lead(d, n):
    t = ""
    for s in en_sections(d):
        if s.get("h"):
            break
        t += " ".join(plain(p) for p in s["paras"]) + " "
    t = t.strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def head(t, title, desc, url):
    t = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)} · Vertapedia</title>", t, flags=re.S)
    t = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", t, flags=re.S)
    e = html.escape
    for k, v in (('name="description"', desc), ('property="og:title"', title), ('property="og:description"', desc), ('property="og:image:alt"', title)):
        t = re.sub(rf'<meta {k} content="[^"]*">', lambda m: f'<meta {k} content="{e(v)}">', t)
    t = t.replace("https://vertapedia.org/", HOST).replace('hreflang="ko" href="' + HOST, 'hreflang="ko" href="https://vertapedia.org/')
    return t.replace('<script src="comments.js"></script>', "<script>window.VTalk={mount:function(){}}</script>")


def links(o):
    e, a = html.escape, []
    if o["family"]:
        a.append(f"<a href=\"fam/{o['family']['sci']}.html\">{e(o['family']['en'] or o['family']['sci'])}</a>")
    a += [f"<a href=\"sp/{x['sci'].replace(' ', '_')}.html\">{e(x['name'] or x['sci'])}</a>" for x in (o["prev"], o["next"]) if x]
    w = o["wiki"]
    src = f"<p>Source: <a href=\"{e(w['url'])}\">Wikipedia, {e(w['title'])}</a>, CC BY-SA 4.0</p>" if w and w.get("sections") else ""
    return src + "<p>" + " · ".join(a) + "</p>"


def sp_page(sci_):
    t, d = spd(sci_)
    o = species(d)
    nm = o["name"] or o["sci"]
    body = "".join((f"<h2>{html.escape(s['h'])}</h2>" if s.get("h") else "") + "".join(f"<p>{html.escape(plain(p))}</p>" for p in s["paras"]) for s in (o["wiki"] or {}).get("sections") or [])
    t = cut_between(t, '<p class="crumb">', "</main>", f"<h1>{html.escape(nm)}</h1><p class=\"sci\"><i>{o['sci']}</i> {html.escape(o['author'] or '')}</p><div class=\"seo-more\">{body}{links(o)}</div>")
    i = t.index("{", t.index('id="spd"'))
    t = t[:i] + dump(o).replace("</", "<\\/") + t[t.index("</script>", i):]
    j = t.index('id="spd"')
    ti = f"{nm} ({o['sci']})" if o["name"] else o["sci"]
    return head(tr(t[:j], "head"), ti, lead(d, 180) or f"{ti}: photos, range map and conservation status.", sci_) + t[j:].replace('lang="ko"', 'lang="en"')


# ---- 과 문서 ----
def fam_json(f):
    d = js(f"fam/{f}.json")
    side = lambda x: x and dict(sci=x["sci"], name=FAM.get(x["sci"]))
    sub = lambda k: "Unassigned" if k and HAN.search(k) else k
    gen = [dict(sci=g["sci"], name=None, type=g.get("type"), subfamily=g.get("subfamily"), subgenera={},
                species=[[s[0], EN.get(s[0]), None, "", s[4], *[sub(k) for k in s[5:6]]] for s in g["species"]]) for g in d["genera"]]
    return dict(group=d["group"], sci=d["sci"], name=FAM.get(d["sci"]), en=None, order=taxon(d["order"]), suborder=taxon(d.get("suborder")),
                superfamily=taxon(d.get("superfamily")), subfamilies=[dict(sci=s["sci"], name=cap(s.get("en"))) for s in d["subfamilies"]],
                genera=gen, counts=d["counts"], prev=side(d.get("prev")), next=side(d.get("next")), pos=d["pos"], refs={})


# ---- 지역 ----
def regions():
    out = []
    for r in js("data/regions.json"):
        q = lambda c: [c, page_name(c)]
        ids = lambda v: [p[0] if isinstance(p, list) else p for p in v]
        out.append({**r, "name": page_name(r["id"]), "sub": SUB[r["sub"]], "parent": r["parent"] and q(r["parent"][0]),
                    "parts": [q(c) for c in ids(r["parts"])], "main": r["main"] and dist_name(r["id"])})
    return sorted(out, key=lambda r: r["name"])


def region(c):
    d = js(f"data/region/{c}.json")
    q = lambda p: [p[0], page_name(p[0])]
    return {**d, "name": page_name(c), "sub": SUB[d["sub"]], "parent": d["parent"] and q(d["parent"]), "parts": [q(p) for p in d["parts"]],
            "main": d["main"] and dist_name(c), "sp": [[r[0], r[1], EN.get(r[1]), None, r[4], FAM.get(r[4]), *r[6:]] for r in d["sp"]]}


def embedded(t, name):
    i = t.index("const " + name + "=") + len(name) + 7
    d, n = json.JSONDecoder().raw_decode(t[i:])
    return d


# ---- 메인 ----
def big(u):
    return ("https://inaturalist-open-data.s3.amazonaws.com/photos/" + u[1:]) if u and u[0] == "~" else u


@lru_cache(None)
def home():
    d = embedded(rd("index.html"), "HOME")
    L = [r for r in js("data/regions.json") if not r["parent"]]
    endemic, cr = {}, {}
    for r in L:
        rows = [x for x in region(r["id"])["sp"] if x[6] == "e" and x[8] and x[2]]
        endemic[r["id"]] = rows
        for x in rows:
            if x[9] == "CR":
                cr[x[1]] = dict(sci=x[1], name=x[2], ph=big(x[8]), at=page_name(r["id"]))
    rnd = random.Random(7)
    item = lambda x: dict(sci=x[1], name=x[2], ph=big(x[8]))
    top = sorted(L, key=lambda r: -r["n"]["e"])
    E = [dict(id=r["id"], name=page_name(r["id"]), sp=[item(x) for x in endemic[r["id"]][:12]]) for r in top[:12]]
    return dict(hero=[{**{k: h[k] for k in ("sci", "ph", "cr")}, "name": EN[h["sci"]]} for h in d["hero"] if EN.get(h["sci"])],
                counts=d["counts"], famn=d["famn"], fams={g: [dict(sci=f["sci"], name=FAM.get(f["sci"]), n=f["n"], rep=f["rep"]) for f in v] for g, v in d["fams"].items()},
                cr=rnd.sample(sorted(cr.values(), key=lambda x: x["sci"]), min(40, len(cr))), en=E,
                top=[dict(id=r["id"], name=page_name(r["id"]), n=r["n"]["e"]) for r in top[:9]])


def template(name, *keys):
    return tr(rd(f"{name}.template.html"), "head", *keys)


def page(p):
    """(내용, 형식) 또는 None(원래 파일 그대로)"""
    H, J, C = "text/html", "application/json", "text/javascript"
    if p in ("", "index.html"):
        t = re.sub(r'(<footer class="foot">).*?(</footer>)', r'\1\n    <span>Taxonomy: AviList (birds), The Reptile Database (reptiles)</span>\n    <span>Text: English Wikipedia, CC BY-SA 4.0</span>\n    <span><a hreflang="ko" href="https://vertapedia.org/">한국어판</a></span>\n  \2',
                   rd("index.template.html"), flags=re.S)
        t = tr(t, "head", "index")
        t = head(t, "Vertapedia", "Photos, range maps, phylogenies and conservation status for the world's birds and reptiles.", "").replace("<title>Vertapedia · Vertapedia", f"<title>Vertapedia · {TITLE}")
        return t.replace("/*HOME*/null", dump(home()).replace("</", "<\\/")), H
    if p == "find.html":
        return head(template("find", "find"), "Browse taxa", "Browse every bird and reptile by rank or phylogeny, or search by common or scientific name.", "").replace("/*META*/null", dump(embedded(rd("find.html"), "META"))), H
    if p == "region.html":
        t = re.sub(r"const SUBS=\[.*?\]", "const SUBS=" + dump(list(SUB.values())), rd("region.template.html"), flags=re.S)
        return head(tr(t, "head", "region"), "Regions", "Birds and reptiles by country and region: native, endemic and introduced species.", ""), H
    if p == "random.html":
        return head(tr(rd("random.html"), "head", "misc"), "Random species", "Open a random species.", ""), H
    if m := re.fullmatch(r"sp/([\w.-]+)\.html", p):
        t = rd(p)
        if 'id="spd"' not in t:  # 옛 학명 → 새 학명으로 넘기는 문서
            return t.replace("https://vertapedia.org/", HOST), H
        return sp_page(m[1]), H
    if m := re.fullmatch(r"fam/([\w-]+)\.html", p):
        t = tr(rd(p), "head", "fam")
        f = fam_json(m[1])
        ti = f"{f['name']} ({f['sci']})" if f["name"] else f["sci"]
        t = cut_between(t, '<main class="wrap" id="main">', "</main>", f'<main class="wrap" id="main"><h1>{html.escape(f["name"] or f["sci"])}</h1><p class="sci">{f["sci"]}</p><ul>' + "".join(f"<li><a href=\"sp/{x[0].replace(' ', '_')}.html\">{html.escape(x[1] or x[0])}</a> <i>{x[0]}</i></li>" for g in f["genera"] for x in g["species"]) + "</ul>")
        return head(t, ti, f"{ti}: {f['counts']['genera']} genera, {f['counts']['species']} species.", ""), H
    if m := re.fullmatch(r"fam/([\w-]+)\.json", p):
        return dump(fam_json(m[1])), J
    if m := re.fullmatch(r"data/region/([\w-]+)\.json", p):
        return dump(region(m[1])), J
    if m := re.fullmatch(r"data/hero/([\w.-]+)\.txt", p):
        return lead(spd(m[1])[1], 520), "text/plain"
    if p == "404.html":
        t = rd(p).replace("찾을 수 없습니다", "Page not found").replace("문서를 찾지 못했습니다", "Page not found").replace('lang="ko"', 'lang="en"')
        return re.sub(r"<p>.*?</p>", '<p>The scientific name may have changed. <a href="/find.html">Browse or search all species</a>.</p>', t), H
    if p == "manifest.webmanifest":
        return json.dumps({**js(p), "name": f"Vertapedia: {TITLE}", "description": TITLE, "lang": "en"}, indent=1), "application/manifest+json"
    if p == "data/random.json":
        pool = []
        walk = lambda n: [walk(c) for c in n[3]] if isinstance(n[3], list) else n[3] and EN.get(n[0]) and pool.append(n[0])
        [walk(n) for v in TREE.values() for n in v]
        return dump(sorted(random.Random(1).sample(pool, min(8000, len(pool))))), J
    if p == "data/regions.json":
        return dump(regions()), J
    if p == "data/tree.json":
        return dump({g: [tree(n) for n in v] for g, v in TREE.items()}), J
    if p == "data/names.min.json":
        return dump([[r[0], r[1], r[2], EN.get(r[2]) if r[1] == "s" else FAM.get(r[2]) if r[1] == "f" else None, None, "", r[6], None, FAM.get(r[6]), r[9], None]
                     for r in js(p) if not HAN.search(r[2])]), J
    if p == "data/world.json":
        w = js(p)
        for f in w["features"]:
            f["properties"]["n"] = page_name(f["properties"]["c"])
        return dump(w), J
    if re.fullmatch(r"data/phylo_[ARX]\.json", p):
        d = js(p)
        d["cite"] = tr(d["cite"], "phylo")
        return dump(d), J
    if p == "sp.js":
        t = rd("sp.js")
        # 한국어판에만 있는 기능(번역문·주석·명칭 근거·국가기관 지정명)은 코드째 뺀다
        t = cut_between(t, "const koText=", "// 원문 보기", "")
        t = cut_between(t, "function descKo(d){", "const IUCN={", "const descKo=()=>'',langTog=()=>'';\n")
        t = cut_between(t, "const KOS=", "const credit=", "const KOS={};\n")
        t = cut_between(t, "function memo(t){", "const nm=x=>", "")
        t = cut_between(t, "const CITE=", "function render(d){", "")
        t = cut_between(t, "  if(d.kr)chips", "  if(d.type_species)", "")
        t = cut_between(t, "  const why=d.rationale", "  const ssp=", "")
        t = tr(t, "sp")
        return t, C
    if p in ("tree.js", "suggest.js", "phylo.js", "theme.js"):
        return tr(rd(p), p[:-3]), C
    return None
