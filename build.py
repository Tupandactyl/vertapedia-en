"""영문판 전체를 만든다: 한국어판 빌드(source/site) → out/
  python build.py [원본 site 폴더] [결과 폴더]
"""
import hashlib, os, re, shutil, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "source/site").resolve()
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else "out").resolve()
os.environ["VP_SITE"] = str(SRC)

COPY = """icon16.svg icon32.svg logo.svg logo-light.svg logo-dark.svg og.png app-192.png app-512.png app-mask-512.png app-touch-180.png
sp.css vp.css tree.css google504176d259e0394f.html""".split()  # google…: Search Console ownership file, keep
MAKE = """index.html find.html region.html random.html 404.html manifest.webmanifest sp.js tree.js suggest.js phylo.js theme.js data/regions.json data/tree.json
data/names.min.json data/random.json data/world.json data/phylo_A.json data/phylo_R.json data/phylo_X.json""".split()
HAN = re.compile("[가-힣]")


def make(paths):
    import edition
    left, h = [], []
    for p in paths:
        t = edition.page(p)[0]
        f = OUT / p
        f.write_text(t, encoding="utf-8", newline="\n")
        if p != "find.html":  # 갱신 날짜가 매일 바뀌므로 비교에서 뺀다
            h.append(p + hashlib.sha256(t.encode()).hexdigest())
        # 사진가 이름과 한국어판 링크 말고는 한글이 남으면 안 된다
        rest = re.sub(r'"(attribution|artist|title|page|url|cr)":"(?:[^"\\]|\\.)*"|한국어판', "", t)
        if p.startswith("sp/") and HAN.search(rest):  # 영어 위키백과 원문에 적힌 한국 이름(durumi 두루미)은 괜찮다
            own = " ".join(edition.plain(q) for sec in edition.en_sections(edition.spd(p[3:-5])[1]) for q in sec["paras"])
            rest = re.sub("[가-힣]+", lambda m: "" if m[0] in own else m[0], rest)
        if m := HAN.search(rest):
            left.append(f"{p}: {rest[max(0, m.start() - 60):m.start() + 60]!r}")
    return left, h


def main():
    t0 = time.time()
    for d in ("sp", "fam", "data/region", "data/hero"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    for f in COPY:
        shutil.copyfile(SRC / f, OUT / f)
    names = lambda d, x: sorted(f"{d}/{f.name}" for f in (SRC / d).glob("*." + x))
    sp, fam = names("sp", "html"), names("fam", "html")
    # 메인 첫 사진은 영명이 있는 종만 쓰므로 설명도 그 종만
    import edition
    hero = [f"data/hero/{h['sci'].replace(' ', '_')}.txt" for h in edition.home()["hero"]]
    jobs = [MAKE[i::4] for i in range(4)] + [hero, fam, names("fam", "json"), names("data/region", "json")] + [sp[i:i + 400] for i in range(0, len(sp), 400)]
    left, hs = [], []
    with ProcessPoolExecutor(int(os.environ.get("JOBS", "4"))) as ex:
        for a, b in ex.map(make, jobs):
            left += a
            hs += b
    assert len(sp) > 20000 and len(fam) > 300, "원본이 모자랍니다"
    live = [p for p in sp if 'http-equiv="refresh"' not in (OUT / p).read_text(encoding="utf-8")[:200]]
    urls = ["", "find.html", "region.html"] + fam + live + [f"region.html?r={p[12:-5]}" for p in names("data/region", "json")]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                     "".join(f"<url><loc>{edition.HOST}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {edition.HOST}sitemap.xml\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    hs += [hashlib.sha256((OUT / f).read_bytes()).hexdigest() for f in COPY]
    Path("digest.txt").write_text(hashlib.sha256("".join(sorted(hs)).encode()).hexdigest() + "\n")
    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
    print(f"종 {len(sp)} · 과 {len(fam)} · 주소 {len(urls)} · {size:.0f}MB · {time.time() - t0:.0f}초")
    if left:
        print("\n".join(left[:40]))
        sys.exit(f"한글이 남은 파일 {len(left)}개")
    assert size < 950, "GitHub Pages 한도(1GB)에 가깝습니다"


if __name__ == "__main__":
    main()
