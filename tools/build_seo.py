#!/usr/bin/env python3
"""Sinh trang tĩnh cho SEO: 78 lá bài, các bài viết, sitemap, thẻ meta.

Chạy:  python3 tools/build_seo.py            (lấy bài viết từ Google Sheet)
       python3 tools/build_seo.py posts.json (dùng file JSON đã tải sẵn)
Nội dung lá bài lấy nguyên văn từ tarot/cards.js, không sửa chữ nào.
"""
import base64, html, json, re, subprocess, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / "tarot"
BASE = "https://nguyenthanhvo16.github.io/tarot"
API = "https://script.google.com/macros/s/AKfycbykw6GABNCRNm-WMa7NPi1V-BAPmDQZTkP0KrfVozlc8SImh__tYsKPq2MfCg7L0tlVOQ/exec?posts=1"
SITE = "Chuyện người Nguyên kể"
TODAY = date.today().isoformat()
esc = html.escape


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# ---------- dữ liệu ----------
src = (T / "cards.js").read_text(encoding="utf-8")
CARDS = json.loads(re.search(r"window\.CARDS\s*=\s*(\[.*?\]);\s*\n?window\.CARD_AREAS", src, re.S).group(1))
AREAS = json.loads(re.search(r"window\.CARD_AREAS\s*=\s*(\[.*?\]);", src, re.S).group(1))
TIP = re.search(r'window\.CARD_TIP\s*=\s*"(.*?)";', src, re.S).group(1)
assert len(CARDS) == 78 and len(AREAS) == 5

if len(sys.argv) > 1:
    POSTS = json.load(open(sys.argv[1], encoding="utf-8"))["posts"]
else:
    raw = subprocess.run(["curl", "-sL", "--max-time", "60", API], capture_output=True, check=True).stdout
    POSTS = json.loads(raw)["posts"]
POSTS.sort(key=lambda p: p["date"], reverse=True)

GROUPS = [("Ẩn chính (Major Arcana)", 0, 22), ("Bộ Gậy (Wands)", 22, 36), ("Bộ Cốc (Cups)", 36, 50),
          ("Bộ Kiếm (Swords)", 50, 64), ("Bộ Tiền (Pentacles)", 64, 78)]
CATIMG = {"Tarot": "cat-tarot", "Trải bài theo năm sinh": "cat-namsinh", "Trải bài chung": "cat-chung", "Tản mạn": "cat-tanman"}

NAV = ('<header class="nav"><a class="brand" href="/tarot/">' + SITE + '</a><nav>'
       '<a class="opt" href="/tarot/">Trang chủ</a><a href="/tarot/thong-diep/">Hôm nay</a>'
       '<a href="/tarot/goc-viet/">Góc viết</a><a href="/tarot/ve-nguyen/">Về Nguyên</a>'
       '<a href="/tarot/hanh-phuc-tu-than/">Hạnh phúc</a><a href="/tarot/gan-ket-cong-viec/">Đi làm</a></nav></header>')
CREDIT = ('<br><small>Ảnh lá bài: bộ Rider-Waite (1909), phạm vi công cộng, nguồn '
          '<a href="https://commons.wikimedia.org/wiki/Category:Rider-Waite_tarot_deck" target="_blank" rel="noopener">Wikimedia Commons</a>.</small>')


def head(title, desc, path, image=None, typ="article", ld=None):
    url = BASE + path
    img = image or BASE + "/images/og.jpg"
    out = ['<!doctype html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           "<title>%s</title>" % esc(title),
           '<meta name="description" content="%s">' % esc(desc, True),
           '<link rel="canonical" href="%s">' % url,
           '<meta property="og:type" content="%s">' % typ,
           '<meta property="og:site_name" content="%s">' % SITE,
           '<meta property="og:locale" content="vi_VN">',
           '<meta property="og:title" content="%s">' % esc(title, True),
           '<meta property="og:description" content="%s">' % esc(desc, True),
           '<meta property="og:url" content="%s">' % url,
           '<meta property="og:image" content="%s">' % img,
           '<meta name="twitter:card" content="summary_large_image">',
           '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Mali:wght@500;600&display=swap" rel="stylesheet">',
           '<link rel="stylesheet" href="/tarot/style.css?v=20261220b">',
           '<script src="/tarot/ga.js"></script>']
    for block in (ld or []):
        out.append('<script type="application/ld+json">%s</script>' % json.dumps(block, ensure_ascii=False))
    out.append("</head>")
    return "\n".join(out)


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)]}


AUTHOR = {"@type": "Person", "name": "Nguyên", "url": BASE + "/ve-nguyen/"}


def page(headhtml, body, scripts=""):
    return (headhtml + '\n<body>\n<div class="wrap">\n' + NAV + "\n" + body + "\n" + scripts +
            '\n</div>\n<script src="/tarot/book.js"></script>\n</body>\n</html>\n')


def write(rel, content):
    f = T / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")


urls = []  # (path, lastmod)

# ---------- 78 trang lá bài ----------
def card_page(i):
    en, vi, up, rev, areas = CARDS[i]
    s = slug(en)
    path = "/la-bai/%s/" % s
    num = "%02d" % i
    title = "Lá bài %s (%s): ý nghĩa xuôi và ngược · %s" % (vi, en, SITE)
    desc = "Ý nghĩa lá %s (%s) trong Tarot Rider-Waite: tổng quan xuôi và ngược, tình yêu, công việc, tài chính, bạn bè, gia đình, kèm lời khuyên." % (vi, en)
    img = "%s/images/cards/%s.webp" % (BASE, num)
    ld = [crumbs_ld([("Trang chủ", "/"), ("78 lá bài", "/la-bai/"), (vi, path)]),
          {"@context": "https://schema.org", "@type": "Article", "headline": "Lá bài %s (%s): ý nghĩa xuôi và ngược" % (vi, en),
           "description": desc, "image": img, "inLanguage": "vi", "datePublished": "2026-12-20", "dateModified": TODAY,
           "author": AUTHOR, "mainEntityOfPage": BASE + path}]
    b = []
    b.append('<nav class="crumbs" aria-label="Breadcrumb"><a href="/tarot/">Trang chủ</a> › <a href="/tarot/la-bai/">78 lá bài</a> › %s</nav>' % esc(vi))
    b.append('<section class="cp-top"><img class="cp-img" src="/tarot/images/cards/%s.webp" alt="%s (%s)" width="420" height="720">'
             '<div><p class="eyebrow">Ý nghĩa lá bài</p><h1 class="cp-h1">%s <span class="cp-en">(%s)</span></h1>'
             '<div class="cp-box"><span class="cp-tag">Xuôi</span><h2 class="cp-h2">Ý nghĩa tổng quát</h2><p>%s</p></div>'
             '<div class="cp-box"><span class="cp-tag rev">Ngược</span><h2 class="cp-h2">Ý nghĩa tổng quát</h2><p>%s</p></div></div></section>'
             % (num, esc(vi, True), esc(en, True), esc(vi), esc(en), esc(up), esc(rev)))
    b.append('<h2 class="sec">Ý nghĩa theo từng lĩnh vực</h2>')
    for a, (ux, ax, rx, arx) in zip(AREAS, areas):
        b.append('<section class="cp-area"><h3>%s</h3><div class="cp-cols">'
                 '<div class="cp-box"><span class="cp-tag">Xuôi</span><p>%s</p><p class="cp-adv"><i>Lời khuyên</i>%s</p></div>'
                 '<div class="cp-box"><span class="cp-tag rev">Ngược</span><p>%s</p><p class="cp-adv"><i>Lời khuyên</i>%s</p></div>'
                 '</div></section>' % (esc(a), esc(ux), esc(ax), esc(rx), esc(arx)))
    b.append('<p class="tip">%s</p>' % esc(TIP))
    b.append('<div class="cp-cta"><a class="btn" href="/tarot/thong-diep/">Rút bài hôm nay</a>'
             '<a class="btn mint" href="/tarot/dat-lich/" data-pos="la-bai">Đặt lịch xem bài</a></div>')
    prev_i, next_i = (i - 1) % 78, (i + 1) % 78
    b.append('<div class="cp-nav"><a class="btn ghost" href="/tarot/la-bai/%s/">← %s</a><a class="btn ghost" href="/tarot/la-bai/%s/">%s →</a></div>'
             % (slug(CARDS[prev_i][0]), esc(CARDS[prev_i][1]), slug(CARDS[next_i][0]), esc(CARDS[next_i][1])))
    g = next(g for g in GROUPS if g[1] <= i < g[2])
    b.append('<h2 class="sec">Các lá khác trong %s</h2><div class="cp-grid">%s</div>' % (esc(g[0]), "".join(
        '<a class="cp-thumb" href="/tarot/la-bai/%s/"><img loading="lazy" src="/tarot/images/cards/%02d.webp" alt="%s" width="420" height="720"><span>%s</span></a>'
        % (slug(CARDS[j][0]), j, esc(CARDS[j][1], True), esc(CARDS[j][1])) for j in range(g[1], g[2]) if j != i)))
    b.append('<footer class="footer">© %s<br><small><a href="/tarot/la-bai/">Tra cứu 78 lá bài</a> · <a href="/tarot/goc-viet/">Góc viết</a></small>%s</footer>' % (SITE, CREDIT))
    write("la-bai/%s/index.html" % s, page(head(title, desc, path, img, "article", ld), "\n".join(b)))
    urls.append((path, TODAY))


for i in range(78):
    card_page(i)

# ---------- trang chỉ mục lá bài ----------
def card_index():
    path = "/la-bai/"
    title = "Ý nghĩa 78 lá bài Tarot Rider-Waite: tra cứu xuôi và ngược · " + SITE
    desc = "Tra cứu ý nghĩa 78 lá bài Tarot Rider-Waite, xuôi và ngược, theo tình yêu, công việc, tài chính, bạn bè, gia đình, kèm lời khuyên."
    ld = [crumbs_ld([("Trang chủ", "/"), ("78 lá bài", path)])]
    b = ['<nav class="crumbs" aria-label="Breadcrumb"><a href="/tarot/">Trang chủ</a> › 78 lá bài</nav>',
         '<section class="hero" style="padding:20px 0 12px"><p class="eyebrow">Tra cứu</p><h1 style="font-size:clamp(32px,7vw,52px)">Ý nghĩa <span class="hl">78 lá bài</span> Tarot</h1>'
         '<p>Chọn một lá để đọc ý nghĩa xuôi và ngược, theo từng lĩnh vực, kèm lời khuyên.</p></section>']
    for name, a, z in GROUPS:
        b.append('<h2 class="sec">%s</h2><div class="cp-grid">%s</div>' % (esc(name), "".join(
            '<a class="cp-thumb" href="/tarot/la-bai/%s/"><img loading="lazy" src="/tarot/images/cards/%02d.webp" alt="%s (%s)" width="420" height="720"><span>%s</span></a>'
            % (slug(CARDS[j][0]), j, esc(CARDS[j][1], True), esc(CARDS[j][0], True), esc(CARDS[j][1])) for j in range(a, z))))
    b.append('<div class="cp-cta"><a class="btn" href="/tarot/thong-diep/">Rút bài hôm nay</a><a class="btn mint" href="/tarot/dat-lich/" data-pos="la-bai">Đặt lịch xem bài</a></div>')
    b.append('<footer class="footer">© %s%s</footer>' % (SITE, CREDIT))
    write("la-bai/index.html", page(head(title, desc, path, None, "website", ld), "\n".join(b)))
    urls.append((path, TODAY))


card_index()

# ---------- bài viết ----------
def strip_tags(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def fmt(d):
    y, m, dd = d.split("-")
    return "%s/%s/%s" % (dd, m, y)


(T / "images" / "posts").mkdir(parents=True, exist_ok=True)
for old in (T / "images" / "posts").glob("*.jpg"):
    old.unlink()
for p in POSTS:
    pid = p["id"]
    path = "/goc-viet/%s/" % pid
    cover = p.get("cover") or ""
    m = re.match(r"data:image/(jpeg|png|webp);base64,(.+)$", cover, re.S)
    if m:
        ext = "jpg" if m.group(1) == "jpeg" else m.group(1)
        (T / "images" / "posts" / ("%s.%s" % (pid, ext))).write_bytes(base64.b64decode(m.group(2)))
        cover_path = "/tarot/images/posts/%s.%s" % (pid, ext)
    else:
        cover_path = "/tarot/images/%s.webp" % CATIMG.get(p["cat"], "cat-tarot")
    desc = (p.get("excerpt") or "").strip() or strip_tags(p["body"])[:155].rsplit(" ", 1)[0] + "…"
    title = "%s · %s" % (p["title"], SITE)
    ld = [crumbs_ld([("Trang chủ", "/"), ("Góc viết", "/goc-viet/"), (p["title"], path)]),
          {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": desc,
           "image": "https://nguyenthanhvo16.github.io" + cover_path, "inLanguage": "vi", "datePublished": p["date"],
           "dateModified": p["date"], "author": AUTHOR, "mainEntityOfPage": BASE + path}]
    others = [q for q in POSTS if q["id"] != pid]
    others.sort(key=lambda q: (q["cat"] != p["cat"], q["date"]), reverse=False)
    same = [q for q in POSTS if q["id"] != pid and q["cat"] == p["cat"]][:3] or others[:3]
    rel = "".join('<a class="post" href="/tarot/goc-viet/%s/"><div class="meta">%s · %s</div><h3>%s</h3></a>'
                  % (q["id"], esc(q["cat"]), fmt(q["date"]), esc(q["title"])) for q in same)
    b = ['<nav class="crumbs" aria-label="Breadcrumb"><a href="/tarot/">Trang chủ</a> › <a href="/tarot/goc-viet/">Góc viết</a></nav>',
         '<a class="back" href="/tarot/goc-viet/">← Tất cả bài viết</a>',
         '<article class="article"><div class="meta" style="color:var(--muted);font-size:14px">%s · %s</div><h1>%s</h1>'
         '<img class="cover" src="%s" alt="%s"><div class="body">%s</div></article>'
         % (esc(p["cat"]), fmt(p["date"]), esc(p["title"]), cover_path, esc(p["title"], True), p["body"]),
         '<div class="cp-cta"><a class="btn" href="/tarot/thong-diep/">Rút bài hôm nay</a>'
         '<a class="btn ghost" href="/tarot/la-bai/">Tra cứu 78 lá bài</a>'
         '<a class="btn mint" href="/tarot/dat-lich/" data-pos="bai-viet">Đặt lịch xem bài</a></div>']
    if rel:
        b.append('<h2 class="sec">Đọc tiếp</h2><div class="post-list">%s</div>' % rel)
    b.append('<footer class="footer">© %s</footer>' % SITE)
    track = ("<script>window.track&&window.track('doc_bai',{bai:%s,chuyen_muc:%s});window.trackView&&window.trackView(%s)</script>"
             % (json.dumps(p["title"], ensure_ascii=False), json.dumps(p["cat"], ensure_ascii=False), json.dumps(p["title"], ensure_ascii=False)))
    write("goc-viet/%s/index.html" % pid, page(head(title, desc, path, "https://nguyenthanhvo16.github.io" + cover_path, "article", ld), "\n".join(b), track))
    urls.append((path, p["date"]))

write("static-posts.js", "/* tự sinh bởi tools/build_seo.py */\nwindow.STATIC_POSTS=%s;\n" % json.dumps([p["id"] for p in POSTS]))

# ---------- sitemap ----------
fixed = [("/", TODAY), ("/goc-viet/", TODAY), ("/thong-diep/", TODAY), ("/ve-nguyen/", TODAY), ("/dat-lich/", TODAY),
         ("/hanh-phuc-tu-than/", TODAY), ("/gan-ket-cong-viec/", TODAY)]
allu = fixed + urls
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (BASE, u, d) for u, d in allu) + "</urlset>\n")

# ---------- thẻ meta cho các trang có sẵn ----------
EXISTING = {"index.html": "/", "goc-viet/index.html": "/goc-viet/", "thong-diep/index.html": "/thong-diep/",
            "ve-nguyen/index.html": "/ve-nguyen/", "dat-lich/index.html": "/dat-lich/",
            "hanh-phuc-tu-than/index.html": "/hanh-phuc-tu-than/", "gan-ket-cong-viec/index.html": "/gan-ket-cong-viec/"}
LD_EXTRA = {
    "/": {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE + "/", "inLanguage": "vi"},
    "/ve-nguyen/": {"@context": "https://schema.org", "@type": "Person", "name": "Nguyên", "url": BASE + "/ve-nguyen/",
                    "jobTitle": "Tarot Reader", "description": "Tarot Reader với gần 10 năm làm nghề và hơn 1.000 cuộc hẹn."},
}
for rel, path in EXISTING.items():
    f = T / rel
    h = f.read_text(encoding="utf-8")
    if 'rel="canonical"' in h:
        continue
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
    d = re.search(r'<meta name="description" content="(.*?)">', h, re.S)
    d = d.group(1) if d else ""
    add = ['<link rel="canonical" href="%s">' % (BASE + path)]
    if "og:title" not in h:
        add += ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="%s">' % SITE,
                '<meta property="og:locale" content="vi_VN">', '<meta property="og:title" content="%s">' % t,
                '<meta property="og:description" content="%s">' % d, '<meta property="og:url" content="%s">' % (BASE + path),
                '<meta property="og:image" content="%s/images/og.jpg">' % BASE, '<meta name="twitter:card" content="summary_large_image">']
    if path in LD_EXTRA:
        add.append('<script type="application/ld+json">%s</script>' % json.dumps(LD_EXTRA[path], ensure_ascii=False))
    h = h.replace("</title>", "</title>\n" + "\n".join(add), 1)
    f.write_text(h, encoding="utf-8")

# ---------- liên kết bài viết: dùng trang tĩnh khi có ----------
g = T / "goc-viet" / "index.html"
h = g.read_text(encoding="utf-8")
if "STATIC_POSTS" not in h:
    h = h.replace('<script>\n(function(){\n  var app=document.getElementById(\'app\')',
                  '<script src="/tarot/static-posts.js"></script>\n<script>\n(function(){\n  var SP=window.STATIC_POSTS||[];function pl(id){return SP.indexOf(id)>=0?"/tarot/goc-viet/"+id+"/":"#"+id}\n  var app=document.getElementById(\'app\')', 1)
    assert "var SP=" in h, "goc-viet: không tìm thấy điểm chèn"
    h = h.replace("""'<a class="post" href="#'+p.id+'">""", """'<a class="post" href="'+pl(p.id)+'">""", 1)
    h = h.replace("function route(){var id=location.hash.slice(1);id?one(id):list()}",
                  "function route(){var id=location.hash.slice(1);if(id&&SP.indexOf(id)>=0){location.replace('/tarot/goc-viet/'+id+'/');return}id?one(id):list()}", 1)
    assert "pl(p.id)" in h and "location.replace" in h
    g.write_text(h, encoding="utf-8")

ix = T / "index.html"
h = ix.read_text(encoding="utf-8")
if "STATIC_POSTS" not in h:
    h = h.replace("""href="/tarot/goc-viet/#'+p.id+'">""", """href="'+((window.STATIC_POSTS||[]).indexOf(p.id)>=0?'/tarot/goc-viet/'+p.id+'/':'/tarot/goc-viet/#'+p.id)+'">""", 1)
    assert "STATIC_POSTS" in h
    h = h.replace('<script src="/tarot/blog-api.js', '<script src="/tarot/static-posts.js"></script>\n<script src="/tarot/blog-api.js', 1)
    assert 'static-posts.js' in h, "index: không thấy blog-api.js"
    ix.write_text(h, encoding="utf-8")

# ---------- thong-diep: liên kết sang trang lá bài ----------
td = T / "thong-diep" / "index.html"
h = td.read_text(encoding="utf-8")
if "la-bai/" not in h:
    old = """</details><p class="tip">'+window.CARD_TIP"""
    new = """</details><p style="text-align:center;margin:18px 0 0"><a class="btn ghost" href="/tarot/la-bai/'+c[0].toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+'/">Đọc đầy đủ ý nghĩa lá này</a></p><p class="tip">'+window.CARD_TIP"""
    assert old in h, "thong-diep: không thấy điểm chèn"
    td.write_text(h.replace(old, new, 1), encoding="utf-8")

# ---------- CSS ----------
css = T / "style.css"
c = css.read_text(encoding="utf-8")
if "/* la-bai */" not in c:
    c += """
/* la-bai */
.crumbs{font:600 13px var(--sans);color:var(--muted);margin:18px 0 0}.crumbs a{color:inherit}
.cp-top{display:grid;grid-template-columns:minmax(180px,260px) 1fr;gap:24px;align-items:start;margin:14px 0 28px}
@media(max-width:640px){.cp-top{grid-template-columns:1fr;justify-items:center}.cp-top>div{width:100%}}
.cp-img{width:100%;max-width:260px;height:auto;border:3px solid var(--line);border-radius:22px;box-shadow:var(--pop);display:block}
.cp-h1{font:800 clamp(30px,6vw,46px)/1.1 var(--sans);letter-spacing:-.02em;margin:4px 0 16px}.cp-en{font-weight:600;color:var(--ink-soft);font-size:.55em;white-space:nowrap}
.cp-h2{font:800 17px var(--sans);margin:8px 0 6px}
.cp-box{background:var(--surface);border:2px solid var(--line);border-radius:16px;padding:14px 16px;box-shadow:3px 3px 0 var(--line);margin:0 0 12px}
.cp-box p{margin:6px 0 0;font-size:15.5px;line-height:1.75}
.cp-tag{display:inline-block;font:700 12px var(--sans);padding:3px 12px;border-radius:99px;border:2px solid var(--line);background:var(--mint);color:#1f1b2e}.cp-tag.rev{background:var(--coral)}
.cp-area h3{font:800 20px var(--sans);margin:22px 0 10px}
.cp-cols{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:640px){.cp-cols{grid-template-columns:1fr}}
.cp-cols .cp-box{margin:0}
.cp-adv{margin-top:10px!important;padding-top:10px;border-top:1.5px dashed var(--soft-line)}.cp-adv i{display:block;font:700 11.5px var(--sans);letter-spacing:.08em;text-transform:uppercase;font-style:normal;color:var(--muted);margin-bottom:3px}
.cp-cta{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0}.cp-cta .btn{margin:0}
.cp-nav{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:8px 0 26px}.cp-nav .btn{margin:0}
.cp-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:14px;margin:0 0 30px}
.cp-thumb{text-decoration:none;color:inherit;text-align:center;font:600 13px/1.3 var(--sans)}.cp-thumb img{width:100%;height:auto;border:2px solid var(--line);border-radius:12px;box-shadow:3px 3px 0 var(--line);display:block;margin-bottom:6px;transition:transform .15s}.cp-thumb:hover img{transform:translate(-2px,-2px)}
.tip{font-size:13px;color:var(--muted);margin-top:18px}
"""
    css.write_text(c, encoding="utf-8")

print("OK: %d lá bài, %d bài viết, %d URL trong sitemap" % (78, len(POSTS), len(allu)))
