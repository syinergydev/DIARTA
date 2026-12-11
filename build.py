# -*- coding: utf-8 -*-
"""Bangun seluruh halaman statis dari content.py.  Jalankan:  python build.py"""
import json, os, urllib.parse
from html import escape as E
from PIL import Image
import content as C

ROOT = os.path.dirname(os.path.abspath(__file__))
S = C.SITE
C.PROJECTS = C.PROJECTS + C.MATERI  # semua foto DIARTA: proyek + materi promosi
ICONS = json.load(open(os.path.join(ROOT, "icons.json")))

def wa(msg=""):
    return f"https://wa.me/{S['wa']}" + ("?text=" + urllib.parse.quote(msg) if msg else "")
WA = f"https://wa.me/{S['wa']}"
WA_GEN = wa("Halo DIARTA, saya ingin konsultasi proyek interior.")

def img_size(n):
    return Image.open(os.path.join(ROOT, "img", n + ".jpg")).size

def svg(k, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="{ICONS[k]}"/></svg>'

def pic(n, alt, cls="", pos="50% 50%", eager=False):
    """Gambar yang mengisi bingkainya (object-fit: cover)."""
    w, h = img_size(n)
    ld = "" if eager else ' loading="lazy" decoding="async"'
    fp = ' fetchpriority="high"' if eager else ""
    return f'<img class="{cls}" src="{{R}}img/{n}.jpg" width="{w}" height="{h}" alt="{E(alt)}" style="object-position:{pos}"{ld}{fp}>'

def natural(n, alt, eager=False):
    """Gambar tanpa dipotong: lebar penuh, tinggi mengikuti rasio asli."""
    w, h = img_size(n)
    ld = "" if eager else ' loading="lazy" decoding="async"'
    return f'<img class="nat" src="{{R}}img/{n}.jpg" width="{w}" height="{h}" alt="{E(alt)}"{ld}>'

def fig(n, alt, cls="", pos="50% 50%", eager=False):
    return f'<figure class="fig {cls}">{pic(n, alt, pos=pos, eager=eager)}</figure>'

def split(media, inner, rev=False, sec="sec", sec_cls="", sec_id=""):
    idattr = f' id="{sec_id}"' if sec_id else ""
    return (f'<section class="{sec} {sec_cls}"{idattr}><div class="wrap split{" split-rev" if rev else ""}">'
            f'<div class="split-m" data-reveal>{media}</div><div class="split-t" data-reveal>{inner}</div></div></section>')

NAV = [("index.html", "Beranda"), ("tentang.html", "Tentang"), ("layanan.html", "Layanan"), ("portofolio.html", "Portofolio"),
       ("testimoni.html", "Testimoni"), ("artikel.html", "Artikel"), ("faq.html", "FAQ"), ("kontak.html", "Kontak")]
SECTION_OF = {"proyek": "portofolio.html", "artikel": "artikel.html"}

def page(fn, title, desc, body, depth=0, og="kitchen-aluminium-selesai", ld="", cls=""):
    R = "../" * depth
    cur = SECTION_OF[fn.split("/")[0]] if depth else fn.split("/")[-1]
    nav = "".join(f'<a href="{R}{h}"' + (' aria-current="page"' if h == cur else "") + f'>{t}</a>' for h, t in NAV)
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n} DIARTA Interior" class="soc">{svg(k)}</a>' for n, u, k in S["social"])
    locs = "".join(f'<li><strong>{E(l["k"])}</strong><span>{E(l["addr"])}</span></li>' for l in S["locations"])
    fnav = "".join(f'<li><a href="{R}{h}">{t}</a></li>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="id"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="img/{og}.jpg"><meta property="og:locale" content="id_ID"><meta name="theme-color" content="#F6F3EE">
<link rel="icon" href="{R}img/favicon.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap">
<link rel="stylesheet" href="{R}assets/style.css">
<!-- Motion enhancement is enabled by main.js only after GSAP is available. -->
{ld}</head>
<body class="{cls}">
<a class="skip" href="#main">Lewati ke konten</a>
<header class="hd"><div class="wrap hd-in">
<a class="brand" href="{R}index.html" aria-label="DIARTA Interior, beranda"><img src="{R}img/logo.jpg" width="44" height="44" alt=""><span>DIARTA<small>Interior</small></span></a>
<nav class="nav" id="nav" aria-label="Utama">{nav}</nav>
<a class="btn btn-sm hd-cta" href="{WA_GEN}" target="_blank" rel="noopener">Konsultasi</a>
<button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Buka menu"><span></span><span></span></button>
</div></header>
<main id="main">{body.replace("{R}", R)}</main>
<footer class="ft"><div class="wrap">
<div class="ft-top"><div class="ft-brand"><a class="brand" href="{R}index.html"><img src="{R}img/logo.jpg" width="44" height="44" alt=""><span>DIARTA<small>Interior</small></span></a>
<p>Interior architecture, custom furniture, dan design &amp; build sejak {S["since"]}. Surabaya · Sidoarjo · Gresik.</p></div>
<div><h2>Halaman</h2><ul class="ft-l">{fnav}</ul></div>
<div><h2>Kontak</h2><ul class="ft-l"><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp {S["wa_show"]}</a></li><li><a href="tel:+{S["wa"]}">Telepon {S["wa_show"]}</a></li><li><a href="mailto:{S["email"]}">{S["email"]}</a></li></ul></div>
<div><h2>Lokasi</h2><ul class="ft-l ft-loc">{locs}</ul></div></div>
<div class="ft-bot"><p>© 2026 DIARTA Interior. Hak cipta dilindungi.</p><div class="socs">{soc}</div></div>
</div></footer>
<a class="wa-fab" href="{WA_GEN}" target="_blank" rel="noopener" aria-label="Chat WhatsApp DIARTA">{svg("whatsapp")}</a>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="{R}assets/main.js"></script>
</body></html>'''
    path = os.path.join(ROOT, fn); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)

def cta(h="Ceritakan ruang yang ingin Anda wujudkan.", sub="Survey, konsep ide, dan sketsa layout gratis. Balasan cepat lewat WhatsApp."):
    return (f'<section class="cta"><div class="wrap cta-in"><h2 data-reveal>{h}</h2><div data-reveal><p>{sub}</p>'
            f'<div class="btns"><a class="btn btn-acc" data-mag href="{WA_GEN}" target="_blank" rel="noopener">Konsultasikan Proyek Anda</a>'
            f'<a class="btn btn-ghost-l" href="{{R}}portofolio.html">Lihat Hasil Pekerjaan</a></div></div></div></section>')

def phead(h1, lead, img=None, pos="50% 50%", extra="", crumb=""):
    """Header halaman. Dengan foto: teks kiri, satu foto kanan (50/50). Tanpa foto: teks saja."""
    t = f'{crumb}<h1 data-r>{h1}</h1><p class="lead" data-r>{lead}</p>{extra}'
    if img:
        return (f'<section class="phead has-img"><div class="wrap split split-head"><div class="ph-t">{t}</div>'
                f'<figure class="fig fig-head">{pic(img, h1, pos=pos, eager=True)}</figure></div></section>')
    return f'<section class="phead"><div class="wrap"><div class="ph-t">{t}</div></div></section>'

def stats3():
    return '<div class="stats3" data-reveal>' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in C.STATS) + '</div>'

def testi(i, big=False):
    n, o, q = C.TESTIMONIALS[i]
    return f'<blockquote class="q{" q-big" if big else ""}" data-reveal><p>“{E(q)}”</p><footer><strong>{E(n)}</strong><span>{E(o)}</span></footer></blockquote>'

def pcard(p):
    return (f'<figure class="pf" data-cat="{E(p["cat"])}" data-reveal><a href="{{R}}proyek/{p["id"]}.html" aria-label="{E(p["t"])}">'
            f'<span class="fig ph-43">{pic(p["img"], p["t"])}</span></a>'
            f'<figcaption><span>{E(p["t"])}</span><small>{E(p["cat"])}</small></figcaption></figure>')

def scard(s):
    return (f'<a class="scard" href="layanan.html#{s["id"]}" data-reveal><span class="fig">{pic(s["img"], s["t"])}</span>'
            f'<span class="scard-t"><span class="scard-h">{E(s["t"])}</span><span class="scard-d">{E(s["d"])}</span></span></a>')

# ---------------- BERANDA ----------------
slides = []
for i, s in enumerate(C.HERO):
    on = " is-on" if i == 0 else ""
    hid = "false" if i == 0 else "true"
    ld = 'fetchpriority="high"' if i == 0 else 'loading="lazy"'
    slides.append(f'<figure class="slide{on} fit-cover" aria-hidden="{hid}" aria-label="Slide {i+1} dari 3">'
                  f'<img class="fgimg" src="img/{s["img"]}.jpg" width="{s["w"]}" height="{s["h"]}" alt="{E(s["alt"])}" {ld}>'
                  f'<figcaption><small>{E(s["tag"])}</small><span>{E(s["cap"])}</span></figcaption></figure>')
dots = "".join(f'<button class="dot{" is-on" if i == 0 else ""}" aria-label="Tampilkan slide {i+1}" aria-current="{"true" if i == 0 else "false"}"></button>' for i in range(3))
hero = (f'<section class="hero"><div class="wrap">'
        f'<div class="hero-t"><h1 data-r>Interior dan furniture custom, dirancang dan dibangun untuk ruang Anda.</h1>'
        f'<div class="hero-side"><p class="lead" data-r>Interior Architecture, Custom Furniture, dan Design &amp; Build untuk rumah, kantor, dan fasilitas publik di Surabaya, Sidoarjo, dan Gresik. Sejak {S["since"]}.</p>'
        f'<div class="btns" data-r><a class="btn" data-mag href="{WA_GEN}" target="_blank" rel="noopener">Konsultasi Proyek</a><a class="btn btn-ghost" href="portofolio.html">Lihat Portofolio</a></div></div></div>'
        f'<div class="car" role="region" aria-roledescription="carousel" aria-label="Foto proyek DIARTA" tabindex="0">'
        f'<div class="slides">{"".join(slides)}</div>'
        f'<div class="car-ui"><div class="dots">{dots}</div><div class="arrows"><button class="prev" aria-label="Slide sebelumnya">←</button><button class="next" aria-label="Slide berikutnya">→</button></div></div>'
        f'<div class="car-bar" aria-hidden="true"><span class="car-prog"></span></div>'
        f'</div></div></section>')

profil = split(fig("kitchen-aluminium-pemasangan", "Tim DIARTA memasang kabinet kitchen set di lokasi klien", pos="50% 60%"),
               f'<h2 class="h2" data-reveal>Satu tim dari konsep sampai furniture terpasang.</h2>'
               f'<p class="body-l" data-reveal>{C.ABOUT[0]}</p><p data-reveal>{C.ABOUT[1]}</p>'
               f'<a class="link" href="tentang.html" data-reveal>Tentang DIARTA</a>' + stats3())

video_h = split(f'<div class="video" data-reveal><iframe title="{E(C.VIDEO["title"])}" src="https://www.youtube-nocookie.com/embed/{C.VIDEO["id"]}?rel=0&amp;modestbranding=1" '
                f'loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>',
                f'<h2 class="h2" data-reveal>{C.VIDEO["title"]}</h2><p data-reveal>{E(C.VIDEO["d"])}</p>'
                f'<a class="link" href="{S["social"][3][1]}" target="_blank" rel="noopener" data-reveal>Kunjungi kanal YouTube DIARTA</a>',
                rev=True, sec_cls="sec-alt")

layanan_h = (f'<section class="sec"><div class="wrap"><div class="sec-h"><h2 class="h2" data-reveal>Layanan utama</h2>'
             f'<a class="link" href="layanan.html">Semua layanan</a></div><div class="scards">{"".join(scard(s) for s in C.SERVICES)}</div></div></section>')

feat = [p for p in C.PROJECTS if p["id"] in ("kitchen-aluminium-selesai", "tv-backdrop", "rumah-sakit-lantai-1", "kitchen-koleksi", "tv-cabinet", "kitchen-aluminium-detail")]
porto_h = (f'<section class="sec sec-alt"><div class="wrap"><div class="sec-h"><h2 class="h2" data-reveal>Hasil pekerjaan pilihan</h2>'
           f'<a class="link" href="portofolio.html">Seluruh portofolio</a></div><div class="pgrid pgrid-3">{"".join(pcard(p) for p in feat)}</div></div></section>')

adv = "".join(f'<div data-reveal><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in C.ADVANTAGES)
adv_h = (f'<section class="sec sec-dark"><div class="wrap split split-adv"><div class="split-t" data-reveal>'
         f'<h2 class="h2">Mengapa DIARTA</h2><p>Survey, desain, produksi di workshop sendiri, hingga pemasangan dikerjakan satu tim.</p></div>'
         f'<div class="adv">{adv}</div></div></section>')

proc_items = "".join(f'<li data-reveal><span class="n">{i+1}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for i, (t, d) in enumerate(C.PROCESS))
proc_h = split(fig("kitchen-aluminium-selesai-2", "Kitchen set aluminium yang sudah selesai dipasang", pos="50% 50%"),
               f'<h2 class="h2" data-reveal>Dari konsultasi hingga instalasi</h2><ol class="steps">{proc_items}</ol>',
               rev=True, sec_cls="sec")

types = "".join(f'<li data-reveal><strong>{E(a)}</strong><span>{E(b)}</span></li>' for a, b in C.PROJECT_TYPES)
types_h = (f'<section class="sec sec-alt"><div class="wrap"><div class="sec-h"><h2 class="h2" data-reveal>Jenis proyek yang kami kerjakan</h2>'
           f'<a class="link" href="portofolio.html#referensi">Lihat referensi klien</a></div><ul class="types">{types}</ul></div></section>')

testi_h = (f'<section class="sec"><div class="wrap"><div class="sec-h"><h2 class="h2" data-reveal>Kata klien</h2>'
           f'<a class="link" href="testimoni.html">Semua testimoni</a></div><div class="qs">{"".join(testi(i) for i in C.HOME_TESTI)}</div></div></section>')

ld_home = json.dumps({"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": "DIARTA Interior", "telephone": "+" + S["wa"], "email": S["email"],
                      "foundingDate": str(S["since"]), "areaServed": ["Surabaya", "Sidoarjo", "Gresik"],
                      "address": {"@type": "PostalAddress", "streetAddress": "Jl. Bukit Kismadani 12 No. 47, Bluru Kidul", "addressLocality": "Sidoarjo", "postalCode": "61233", "addressCountry": "ID"},
                      "sameAs": [u for _, u, _ in S["social"]]}, ensure_ascii=False)
page("index.html", "DIARTA Interior | Interior Architecture, Custom Furniture & Design Build Surabaya",
     "Jasa interior architecture, custom furniture, kitchen set, dan design & build di Surabaya, Sidoarjo, dan Gresik. Berpengalaman sejak 2010.",
     hero + profil + video_h + layanan_h + porto_h + adv_h + proc_h + types_h + testi_h + cta(),
     ld=f'<script type="application/ld+json">{ld_home}</script>', cls="home")

# ---------------- TENTANG ----------------
scope = ["Survey dan dokumentasi", "Konsep dan konsultasi", "Desain 3D", "Gambar kerja", "Spesifikasi material", "Rencana anggaran biaya", "Produksi di workshop", "Pengiriman dan pemasangan"]
trio = "".join(f'<figure class="fig fig-sq" data-reveal>{pic(n, a)}</figure>' for n, a in [
    ("kitchen-aluminium-proses-2", "Pengerjaan kabinet di lokasi"), ("kitchen-aluminium-proses-3", "Perakitan kitchen set di lokasi"), ("kitchen-aluminium-pondasi", "Persiapan area dapur sebelum pemasangan")])
body = (phead("Tentang DIARTA", "Interior architecture dan custom furniture, dikerjakan dengan produksi sendiri.", img="kitchen-aluminium-proses-1")
        + split(fig("tv-cabinet", "TV cabinet custom buatan DIARTA", pos="50% 50%"),
                f'<p class="body-l" data-reveal>{C.ABOUT[0]}</p><p data-reveal>{C.ABOUT[1]}</p><p data-reveal>{C.ABOUT[2]}</p>' + stats3(), rev=True)
        + split(f'<h2 class="h2" data-reveal>Filosofi pelayanan</h2>',
                '<p class="body-l" data-reveal>Kenyamanan rumah dan produktivitas kantor ditentukan oleh tata ruang dan furniture yang tepat: ergonomis, fungsional, dan sesuai cara hidup penghuninya.</p>'
                '<p data-reveal>Karena itu kami memulai dari kebutuhan Anda, bukan dari katalog. Setiap ruang disurvey, diukur, lalu dirancang agar furniture menyatu dengan ruangnya.</p>', sec_cls="sec-alt")
        + split(f'<ul class="ticks" data-reveal>{"".join(f"<li>{x}</li>" for x in scope)}</ul>',
                '<h2 class="h2" data-reveal>Kemampuan desain dan produksi</h2><p data-reveal>Material utama multipleks atau plywood, finishing HPL. Alternatif: MDF, aluminium, besi, stainless, akrilik, kaca, dan gypsumboard.</p>', rev=True)
        + f'<section class="sec sec-dark"><div class="wrap"><h2 class="h2" data-reveal>Yang kami pegang</h2><ul class="ticks ticks-2" data-reveal>{"".join(f"<li>{x}</li>" for x in C.ADV_ALL)}</ul></div></section>'
        + f'<section class="sec"><div class="wrap"><div class="trio">{trio}</div></div></section>'
        + cta())
page("tentang.html", "Tentang DIARTA Interior | Interior Custom sejak 2010", "Profil DIARTA Interior: kontraktor interior dan furniture custom di Sidoarjo sejak 2010, produksi di workshop sendiri.", body)

# ---------------- LAYANAN ----------------
rows = "".join(split(fig(s["img"], s["t"], pos="50% 50%"),
                     f'<h2 class="h3" data-reveal>{E(s["t"])}</h2><p data-reveal>{E(s["d"])}</p>'
                     f'<a class="link" data-reveal href="{wa("Halo DIARTA, saya ingin konsultasi: " + s["t"])}" target="_blank" rel="noopener">Konsultasi layanan ini</a>',
                     rev=bool(i % 2), sec="sec-s", sec_id=s["id"]) for i, s in enumerate(C.SERVICES))
more = "".join(f'<div class="mcard" data-reveal><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in C.SERVICES_MORE)
lingkup = ["Kitchen set", "Cabinet bawah tangga", "Wardrobe built-in", "Partisi dan backdrop", "Pintu lipat dan geser", "Meja staf, manajer, direktur", "Meja meeting dan resepsionis", "Meja TV dan meja rias", "Meja makan dan coffee table", "Workstation dan partisi", "Credenza dan rak file", "Rak buku dan showcase", "Loker dan mobile drawer", "Sofa dan bench", "Signage dan letter logo", "Plafon, lantai vinyl, wallpaper"]
body = (phead("Layanan", "Dari rumah tinggal hingga rumah sakit, semua dikerjakan custom, dengan satu tim dari desain sampai instalasi.", img="tv-backdrop")
        + rows
        + f'<section class="sec sec-alt"><div class="wrap"><h2 class="h2" data-reveal>Layanan lainnya</h2><div class="mgrid">{more}</div></div></section>'
        + split(f'<ul class="ticks ticks-2" data-reveal>{"".join(f"<li>{x}</li>" for x in lingkup)}</ul>',
                f'<h2 class="h2" data-reveal>Lingkup pekerjaan</h2><p data-reveal>{E(S["price_note"])}. Estimasi biaya final diberikan setelah survey, karena bergantung pada material, tingkat kesulitan, dan jumlah pekerjaan.</p>', rev=True)
        + cta())
page("layanan.html", "Layanan Interior & Furniture Custom | DIARTA Interior", "Interior rumah tinggal, kantor, rumah sakit, kitchen set, custom furniture, dan design & build dari DIARTA Interior.", body)

# ---------------- PORTOFOLIO + DETAIL ----------------
cats = []
for p in C.PROJECTS:
    if p["cat"] not in cats: cats.append(p["cat"])
filt = '<div class="filt" role="group" aria-label="Filter kategori"><button class="is-on" data-f="*">Semua</button>' + "".join(f'<button data-f="{E(c)}">{E(c)}</button>' for c in cats) + "</div>"
refs = "".join(f'<div data-reveal><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in C.REFERENCES)
body = (phead("Portofolio", "Foto hasil pekerjaan DIARTA. Kami terus menambah dokumentasi proyek.", img="tv-backdrop", extra=filt)
        + f'<section class="sec sec-tight"><div class="wrap"><div class="pgrid" id="grid">{"".join(pcard(p) for p in C.PROJECTS)}</div>'
          f'<p class="vidlink" data-reveal>Video proses pengerjaan dan hasil proyek dapat dilihat di <a class="link" href="{S["social"][3][1]}" target="_blank" rel="noopener">kanal YouTube DIARTA Interior</a>.</p></div></section>'
        + split(f'<h2 class="h2" data-reveal>Referensi klien</h2><p class="lead" data-reveal>Beberapa institusi dan perusahaan yang pernah menggunakan jasa DIARTA.</p>',
                f'<dl class="refs" id="referensi">{refs}</dl>', sec_cls="sec-alt")
        + cta())
page("portofolio.html", "Portofolio Interior & Furniture Custom | DIARTA Interior", "Hasil pekerjaan DIARTA Interior: kitchen set, TV cabinet, custom furniture, dan interior rumah sakit.", body)

for i, p in enumerate(C.PROJECTS):
    nxt = C.PROJECTS[(i + 1) % len(C.PROJECTS)]
    gal = "".join(f'<figure class="fig fig-sq" data-reveal>{pic(n, p["t"] + ", foto tambahan")}</figure>' for n in p.get("more", []))
    body = (split(f'<figure class="big" data-reveal>{natural(p["img"], p["t"], eager=True)}</figure>',
                  f'<nav class="crumb" aria-label="Breadcrumb"><a href="{{R}}portofolio.html">Portofolio</a> / <span>{E(p["cat"])}</span></nav>'
                  f'<h1 class="h2" data-r>{E(p["t"])}</h1><p class="lead" data-r>{E(p["d"])}</p>'
                  f'<div class="btns" data-reveal><a class="btn" data-mag href="{WA_GEN}" target="_blank" rel="noopener">Konsultasi proyek serupa</a><a class="btn btn-ghost" href="{{R}}portofolio.html">Semua portofolio</a></div>',
                  sec="sec sec-d", sec_cls="")
            + (f'<section class="sec-tight"><div class="wrap"><div class="gal">{gal}</div></div></section>' if gal else "")
            + f'<section class="sec sec-alt sec-n"><div class="wrap sec-h"><div><h2 class="h3">Proyek berikutnya</h2><p>{E(nxt["t"])}</p></div><a class="btn btn-ghost" href="{{R}}proyek/{nxt["id"]}.html">Lihat proyek</a></div></section>'
            + cta())
    page(f"proyek/{p['id']}.html", f"{p['t']} | Portofolio DIARTA Interior", p["d"], body, depth=1, og=p["img"])

# ---------------- TESTIMONI ----------------
body = (phead("Testimoni", "Kata klien rumah sakit, perusahaan, toko, dan rumah tinggal yang pernah bekerja sama dengan DIARTA.", img="kitchen-aluminium-selesai")
        + f'<section class="sec sec-tight"><div class="wrap"><div class="qs qs-all">{"".join(testi(i, i < 3) for i in range(len(C.TESTIMONIALS)))}</div></div></section>' + cta())
page("testimoni.html", "Testimoni Klien | DIARTA Interior", "Testimoni klien DIARTA Interior dari rumah sakit, perusahaan, toko, dan rumah tinggal.", body)

# ---------------- FAQ ----------------
faq = "".join(f'<details data-reveal><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in C.FAQ)
fld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C.FAQ]}, ensure_ascii=False)
body = phead("Pertanyaan yang sering diajukan", "Belum menemukan jawabannya? Tanyakan langsung lewat WhatsApp.", img="gambar-kerja-kitchen") + f'<section class="sec sec-tight"><div class="wrap narrow">{faq}</div></section>' + cta()
page("faq.html", "FAQ | DIARTA Interior", "Pertanyaan umum tentang konsultasi, survey, desain custom, produksi, dan instalasi di DIARTA Interior.", body, ld=f'<script type="application/ld+json">{fld}</script>')

# ---------------- ARTIKEL ----------------
cards = "".join(split(fig(a["img"], a["t"], pos="50% 50%"),
                      f'<small class="kicker">{E(a["cat"])}</small><h2 class="h3"><a href="artikel/{a["id"]}.html">{E(a["t"])}</a></h2><p>{E(a["lead"])}</p><a class="link" href="artikel/{a["id"]}.html">Baca artikel</a>',
                      rev=bool(i % 2), sec="sec-s", sec_cls="") for i, a in enumerate(C.ARTICLES))
body = phead("Artikel & Inspirasi", "Tips memilih material dan furniture, panduan memulai proyek, serta dokumentasi pekerjaan.", img="kitchen-aluminium-detail") + cards + cta()
page("artikel.html", "Artikel & Inspirasi Interior | DIARTA Interior", "Tips memilih material dan furniture, kitchen set, dan dokumentasi proyek dari DIARTA Interior.", body)
for a in C.ARTICLES:
    gal = "".join(f'<figure class="fig fig-sq" data-reveal>{pic(n, a["t"] + ", dokumentasi")}</figure>' for n in a.get("gallery", []))
    prose = "".join(f"<p>{E(x)}</p>" for x in a["body"])
    body = (split(f'<figure class="big" data-reveal>{natural(a["img"], a["t"], eager=True)}</figure>',
                  f'<nav class="crumb" aria-label="Breadcrumb"><a href="{{R}}artikel.html">Artikel</a> / <span>{E(a["cat"])}</span></nav>'
                  f'<h1 class="h2" data-r>{E(a["t"])}</h1><p class="lead" data-r>{E(a["lead"])}</p><div class="prose" data-reveal>{prose}</div>',
                  sec="sec sec-d")
            + (f'<section class="sec-tight"><div class="wrap"><div class="gal">{gal}</div></div></section>' if gal else "")
            + cta())
    page(f"artikel/{a['id']}.html", f"{a['t']} | DIARTA Interior", a["lead"], body, depth=1, og=a["img"])

# ---------------- KONTAK ----------------
loc_h = "".join(f'<div data-reveal><h3>{E(l["name"])}</h3><p>{E(l["addr"])}</p><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query={urllib.parse.quote(l["addr"])}" target="_blank" rel="noopener">Buka di Google Maps</a></div>' for l in S["locations"])
opts = "".join(f"<option>{E(s['t'])}</option>" for s in C.SERVICES) + "".join(f"<option>{E(t)}</option>" for t, _ in C.SERVICES_MORE)
mapq = urllib.parse.quote(S["locations"][0]["addr"])
form = (f'<form class="form" id="cform" novalidate data-wa="{S["wa"]}" data-reveal><h2 class="h3">Formulir konsultasi</h2>'
        f'<p class="hint">Pesan akan dibuka di WhatsApp agar langsung terkirim ke tim kami.</p>'
        f'<label>Nama<input name="nama" autocomplete="name" required></label>'
        f'<label>Jenis layanan<select name="layanan"><option value="">Pilih layanan</option>{opts}</select></label>'
        f'<label>Lokasi proyek<input name="lokasi" autocomplete="address-level2" placeholder="Mis. Sidoarjo"></label>'
        f'<label>Kebutuhan Anda<textarea name="pesan" rows="4" required></textarea></label>'
        f'<p class="err" role="alert" hidden></p><button class="btn" type="submit" data-mag>Kirim lewat WhatsApp</button></form>')
contact = (f'<ul class="clist" data-reveal><li><span>WhatsApp</span><a href="{WA}" target="_blank" rel="noopener">{S["wa_show"]}</a></li>'
           f'<li><span>Telepon</span><a href="tel:+{S["wa"]}">{S["wa_show"]}</a></li><li><span>Email</span><a href="mailto:{S["email"]}">{S["email"]}</a></li></ul>'
           f'<div class="locs">{loc_h}</div>')
body = (phead("Kontak", "Ceritakan kebutuhan ruang Anda. Survey, konsep ide, dan sketsa layout gratis.", img="kitchen-aluminium-pemasangan")
        + split(contact, form, rev=True, sec_cls="sec-tight")
        + f'<section class="sec sec-tight"><div class="wrap"><div class="map" data-reveal><iframe title="Peta kantor DIARTA Sidoarjo" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={mapq}&amp;output=embed"></iframe></div></div></section>')
page("kontak.html", "Kontak & Lokasi | DIARTA Interior", "Hubungi DIARTA Interior lewat WhatsApp 0812-1371-8873. Kantor di Sidoarjo dan workshop di Jombang.", body)
print("OK")
