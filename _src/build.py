#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Battery shop site generator.
Everything lives in _src/config.json (site name, phones, founder, company)
and _src/catalog.json (brands + products). Run:  python3 _src/build.py
Swapping the shop name = edit config.json -> rebuild. Nothing else names the shop.
"""
import json, os, html, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_src")
CFG = json.load(open(os.path.join(SRC, "config.json"), encoding="utf-8"))
CAT = json.load(open(os.path.join(SRC, "catalog.json"), encoding="utf-8"))

NAME = CFG["name"]
BASE = CFG["base_url"].rstrip("/") + "/"
PH1 = CFG["phones"][0]
PH2 = CFG["phones"][1]
FOUNDER = CFG["founder"]
COMPANY = CFG["company"]
UPDATED = CFG["updated"]

BRANDS = {b["key"]: b for b in CAT["brands"]}
PRODUCTS = CAT["products"]

AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def ar(n):
    return str(n).translate(AR_DIGITS)


FAMILIES = {
    "car": {
        "slug": "sizes-passenger", "title": "ملاكي", "sub": "عربيات الركوب",
        "range": "٣٥ لـ ١٠٥ أمبير",
        "lead": "بطاريات كل العربيات الملاكي — من الهاتشباك الصغيرة للعربية العائلية والـ SUV. مقاسات جافة وسائلة وEFB وAGM.",
        "icon": '<path d="M2.5 15.2v-3c0-.4.2-.8.7-.9l3.1-.9 2.4-2.6c.2-.2.5-.3.8-.3h4c.3 0 .6.1.8.3l2.3 2.6 3.1.9c.4.1.7.5.7.9v3"/><path d="M7.2 8.5h4.1l1.9 2.2H5.4z"/><circle cx="7.4" cy="16.9" r="1.7"/><circle cx="16.6" cy="16.9" r="1.7"/>',
    },
    "truck": {
        "slug": "sizes-truck", "title": "نقل ونص نقل", "sub": "شاحنات وقلاب وأتوبيسات",
        "range": "١٠٠ لـ ٢٣٠ أمبير",
        "lead": "بطاريات النقل والنص نقل: مقاسات كبيرة ١٠٠ و١٢٠ و١٥٠ و١٨٠ و٢٠٠ و٢٢٠ و٢٣٠ أمبير، تشغيل قوي في الحر والبرد.",
        "icon": '<path d="M2.5 7h11v9h-11z"/><path d="M13.5 10.5h4l3 3.2V16h-7z"/><circle cx="6" cy="18" r="1.4"/><circle cx="17.5" cy="18" r="1.4"/>',
    },
    "moto": {
        "slug": "sizes-moto", "title": "موتوسيكل واسكوتر", "sub": "دراجات واسكوتر وتوك توك",
        "range": "٤ لـ ١٤ أمبير",
        "lead": "بطاريات الموتوسيكل والاسكوتر والتوك توك — مقاسات صغيرة ٤ و٦ و٩ و١٢ أمبير، جافة ومحكمة.",
        "icon": '<circle cx="5.5" cy="17" r="3"/><circle cx="18.5" cy="17" r="3"/><path d="M8.5 17h5l3-6h-4l-2 3H7"/><path d="M14 6h3"/>',
    },
    "forklift": {
        "slug": "sizes-forklift", "title": "كلارك ولودر", "sub": "معدات ومناولة",
        "range": "٢٤ و٤٨ و٨٠ فولت",
        "lead": "بطاريات الكلارك واللودر (تراكشن) بأنظمة ٢٤ و٤٨ و٨٠ فولت — خلايا وبنوك بطاريات بالطلب.",
        "icon": '<path d="M2.8 15.6v-4.4h5.4v4.4z"/><path d="M4.6 11.2V7.6h3.2v3.6"/><path d="M8.2 11.6 13.6 9.6"/><path d="M8.4 14.6 13.8 12.4"/><path d="M13.6 9.6h4.2l-1.4 4.6h-3.4z"/><circle cx="5.2" cy="16.6" r="1.7"/><circle cx="11" cy="16.6" r="1.7"/>',
    },
    "agri": {
        "slug": "sizes-agri", "title": "جرارات ومعدات زراعية", "sub": "جرارات وحصادات ومواتير ري",
        "range": "٨٨ لـ ١٥٠ أمبير",
        "lead": "بطاريات الجرارات والحصادات ومواتير الري — مقاسات ٨٨ و١٠٠ و١٢٠ و١٥٠ أمبير، تتحمل الشغل الطويل.",
        "icon": '<path d="M3.4 13.4v-1.9h5.4v1.9"/><path d="M9.2 13.4V7.2h4.1v6.2"/><path d="M13.3 12.4h2.7"/><path d="M10.6 7.2V5.2"/><circle cx="5.6" cy="16.6" r="2.2"/><circle cx="16.2" cy="15.2" r="3.4"/>',
    },
    "solar": {
        "slug": "sizes-solar", "title": "طاقة شمسية وUPS", "sub": "ديب سايكل وجل",
        "range": "٢٥ لـ ٢٠٠ أمبير",
        "lead": "بطاريات الطاقة الشمسية والـ UPS والإنارة — ديب سايكل وجل، مقاسات من ٢٥ لـ ٢٠٠ أمبير.",
        "icon": '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.6M12 18.8v2.6M2.6 12h2.6M18.8 12h2.6M5.4 5.4l1.8 1.8M16.8 16.8l1.8 1.8M18.6 5.4l-1.8 1.8M7.2 16.8l-1.8 1.8"/>',
    },
}

# الصفحات المستقلة لكل أمبير — المقاسات اللي الناس بتدور عليها
CAR_RATINGS = [35, 40, 45, 50, 55, 60, 62, 65, 70, 74, 80, 90, 100]
TRUCK_RATINGS = [120, 150, 180, 200, 220, 230]
MOTO_RATINGS = [6, 9, 12]

RATING_FAMILY = {}
for a in CAR_RATINGS:
    RATING_FAMILY[a] = "car"
for a in TRUCK_RATINGS:
    RATING_FAMILY[a] = "truck"
for a in MOTO_RATINGS:
    RATING_FAMILY[a] = "moto"
RATINGS = sorted(RATING_FAMILY)


def esc(s):
    return html.escape(s, quote=True)


def brand_name(key):
    return BRANDS[key]["ar"]


def brand_en(key):
    return BRANDS[key]["en"]


def wa_link(msg, idx=0):
    p = CFG["phones"][idx]
    from urllib.parse import quote
    return "https://wa.me/%s?text=%s" % (p["intl"], quote(msg))


def card(p, family):
    b = BRANDS[p["brand"]]
    tech = p.get("tech", "SMF")
    cca = p.get("cca")
    msg = "سلام عليكم، عايز أعرف سعر بطارية %s %s — %s أمبير — من موقع %s" % (
        b["ar"], p.get("model") or "", ar(p["ah"]), NAME)
    model = p.get("model") or "الموديل حسب المتوفر"
    sub = []
    if cca:
        sub.append('<span class="pcard__cca" dir="ltr">CCA %s</span>' % ar(cca))
    sub.append('<span class="pcard__tech">%s</span>' % tech)
    return (
        '<article class="pcard">'
        '<div class="pcard__top">'
        '<span class="pcard__brand" style="--bc:%s">%s<small>%s</small></span>'
        '<span class="pcard__ah"><b>%s</b><i>أمبير</i></span>'
        '</div>'
        '<div class="pcard__model">%s</div>'
        '<div class="pcard__meta">%s</div>'
        '<a class="pcard__cta" data-wa href="%s">اسأل عن السعر على واتساب</a>'
        '</article>'
    ) % (b["color"], esc(b["ar"]), esc(b["en"]), ar(p["ah"]), esc(model),
         "".join(sub), esc(wa_link(msg)))


def brand_chip(key, extra=""):
    b = BRANDS[key]
    return ('<a class="bchip" data-wa href="%s" style="--bc:%s"><b>%s</b><small>%s</small></a>'
            % (esc(wa_link("سلام عليكم، عايز أعرف المتاح من بطاريات %s — من موقع %s" % (b["ar"], NAME))),
               b["color"], esc(b["ar"]), esc(extra or b["from"])))


def brands_covering(family, ah):
    out = []
    for b in CAT["brands"]:
        rng = b["ranges"].get(family)
        if rng and rng[0] <= ah <= rng[1]:
            out.append(b["key"])
    return out


def products_for(family, ah):
    return [p for p in PRODUCTS if p["family"] == family and p["ah"] == ah]


# ---------------------------------------------------------------- page shell
NAV = [
    ("index.html", "الرئيسية"),
    ("sizes-passenger.html", "ملاكي"),
    ("sizes-truck.html", "نقل"),
    ("sizes-moto.html", "موتوسيكل"),
    ("sizes-forklift.html", "كلارك"),
    ("sizes-agri.html", "جرارات"),
    ("sizes-solar.html", "طاقة شمسية"),
]


def shell(title, desc, body, canonical, jsonld="", extra_head="", nav_active=""):
    ld = ('<script type="application/ld+json">%s</script>' % jsonld) if jsonld else ""
    return """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#06070B">
<link rel="canonical" href="%s">
<link rel="stylesheet" href="styles.css">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="icon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_EG">
<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%sog.jpg">
<meta name="twitter:card" content="summary_large_image">
%s%s
</head>
<body data-nav="%s">
<div id="chrome-top"></div>
<main id="page">
%s
</main>
<div id="chrome-bottom"></div>
<script src="data.js"></script>
<script src="app.js"></script>
</body>
</html>
""" % (esc(title), esc(desc), esc(BASE + canonical), esc(NAME), esc(title), esc(desc),
       esc(BASE + canonical), BASE, ld, extra_head, nav_active, body)


def crumbs(items):
    parts = ['<nav class="crumbs"><a href="index.html">الرئيسية</a>']
    for href, label in items:
        parts.append('<span>›</span>')
        if href:
            parts.append('<a href="%s">%s</a>' % (href, esc(label)))
        else:
            parts.append('<span>%s</span>' % esc(label))
    parts.append('</nav>')
    return "".join(parts)


def callus(msg="سلام عليكم، عايز أستشير في بطارية"):
    return ('<section class="callus"><div class="wrap">'
            '<div class="callus__head"><b>مش عارف مقاس بطاريتك؟</b>'
            '<span>ابعتلنا صورة البطارية القديمة أو قولنا نوع العربية وموديلها، وإحنا نقولك المقاس الصح والسعر.</span></div>'
            '<a class="btn btn--gold btn--wide" data-wa href="%s">كلّمنا على واتساب</a>'
            '</div></section>') % esc(wa_link(msg))


def tiles(exclude=None):
    out = ['<div class="vtypes">']
    for key, f in FAMILIES.items():
        if key == exclude:
            continue
        cls = "vtype vtype--wide" if key == "car" else "vtype"
        out.append(
            '<a class="%s" href="%s.html">'
            '<span class="vtype__icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">%s</svg></span>'
            '<span class="vtype__t">%s</span><span class="vtype__s">%s</span></a>'
            % (cls, f["slug"], f["icon"], esc(f["title"]), esc(f["range"])))
    out.append('</div>')
    return "".join(out)


def rating_chips(ratings, active=None):
    out = ['<div class="amprow">']
    for a in ratings:
        cls = "ampchip ampchip--on" if a == active else "ampchip"
        out.append('<a class="%s" href="size-%d.html">%s أمبير</a>' % (cls, a, ar(a)))
    out.append('</div>')
    return "".join(out)


# ---------------------------------------------------------------- pages
def build_index():
    chips = "".join(
        '<a class="ampbig" href="size-%d.html"><b>%s</b><i>أمبير</i><span>%s</span></a>'
        % (a, ar(a), esc(FAMILIES[RATING_FAMILY[a]]["title"]))
        for a in [45, 55, 60, 70, 80, 100, 120, 150, 200, 220])
    body = """
<header class="hero">
  <div class="wrap hero__in">
    <span class="eyebrow">%s</span>
    <h1>بطارية عربيتك<br><span class="hl">تمشي بيها مطمن</span></h1>
    <p class="lead">بطاريات بضمان الوكيل، من بطارية الموتوسيكل الصغيرة لحد بطارية النقل والكلارك. اختار المقاس أو قولنا نوع عربيتك، والسعر والمقاس بيوصلك على واتساب في دقيقة.</p>
    <div class="hero__cta">
      <a class="btn btn--gold" data-wa href="%s">اطلب على واتساب</a>
      <a class="btn btn--ghost" href="#types">شوف الأنواع</a>
    </div>
    <ul class="chips">
      <li>ضمان الوكيل</li><li>فحص البطارية</li><li>تركيب في نفس اليوم</li>
    </ul>
    <form class="search" id="ampSearch" action="size-45.html">
      <label for="ampSel">بطارية كام أمبير؟</label>
      <div class="search__row">
        <select id="ampSel" name="amp">%s</select>
        <button class="btn btn--gold" type="submit">شوف المقاس</button>
      </div>
    </form>
  </div>
</header>

<section class="sec" id="types">
  <div class="wrap">
    <h2>اختار نوع عربيتك</h2>
    <p class="sub">دوس على النوع وتشوف المقاسات والبطاريات اللي بتناسبها.</p>
    %s
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2>الماركات اللي بنشتغل بيها</h2>
    <p class="sub">ألماني وكوري وياباني ومصري — كل ماركة ومقاساتها.</p>
    <div class="bstrip">%s</div>
    <a class="more" href="brands.html">كل الماركات ←</a>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <h2>المقاسات الأكثر طلبًا</h2>
    <p class="sub">من ٤٥ أمبير للملاكي لحد ٢٢٠ أمبير للنقل.</p>
    <div class="ampgrid">%s</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2>بنشتغل إزاي</h2>
    <ol class="steps">
      <li><b>قولنا نوع عربيتك</b><span>أو ابعت صورة البطارية القديمة على واتساب.</span></li>
      <li><b>نقولك المقاس والسعر</b><span>بنأكد المقاس المناسب والقدرة، والسعر وقت الطلب.</span></li>
      <li><b>تركيب أو توصيل</b><span>تركيب في طنطا، وتوصيل حسب مكانك — التفاصيل على واتساب.</span></li>
    </ol>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <h2>أسئلة بتتكرر</h2>
    <div class="faq">
      <details><summary>إزاي أعرف مقاس بطارية عربيتي؟</summary><p>قولنا نوع العربية وسنة الصنع والموديل على واتساب، أو ابعت صورة البطارية القديمة — بنقرأ المكتوب عليها ونقولك المقاس الصح والقدرة المطلوبة.</p></details>
      <details><summary>ليه مفيش أسعار على الموقع؟</summary><p>أسعار البطاريات بتتغير مع سعر الدولار والشحن، فبنقولك السعر الحالي وقت الطلب على واتساب عشان يبقى مظبوط مش رقم قديم.</p></details>
      <details><summary>البطاريات بضمان؟</summary><p>أيوه، البطاريات بضمان الوكيل، ومدة الضمان بتختلف حسب الماركة والمقاس وبنقولك عليها قبل الشراء.</p></details>
      <details><summary>بتشتغلوا فين وبتوصلوا فين؟</summary><p>إحنا في طنطا (الغربية)، والتركيب عند شركة متعاقدة معانا. التوصيل لباقي المحافظات بيتحدد على واتساب حسب المكان ونوع البطارية.</p></details>
    </div>
  </div>
</section>

%s
""" % (
        esc(CFG["tagline"]),
        esc(wa_link(CFG["wa_greeting"])),
        "".join('<option value="size-%d.html">%s أمبير — %s</option>'
                % (a, ar(a), esc(FAMILIES[RATING_FAMILY[a]]["title"]))
                for a in [35, 45, 55, 60, 70, 80, 90, 100, 120, 150, 180, 200, 220, 230]),
        tiles(),
        "".join(brand_chip(k) for k in ["varta", "bosch", "acdelco", "chloride", "rocket", "hankook", "energizer", "exide", "yuasa"]),
        chips,
        callus(),
    )

    ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "@id": BASE + "#org", "name": NAME, "url": BASE,
             "logo": BASE + "icon-512.png", "areaServed": "EG",
             "address": {"@type": "PostalAddress", "addressLocality": CFG["city"],
                         "addressRegion": CFG["governorate"], "addressCountry": "EG"}},
            {"@type": "WebSite", "@id": BASE + "#site", "name": NAME, "url": BASE,
             "inLanguage": "ar-EG", "publisher": {"@id": BASE + "#org"}},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": "إزاي أعرف مقاس بطارية عربيتي؟",
                 "acceptedAnswer": {"@type": "Answer", "text": "قولنا نوع العربية وسنة الصنع والموديل على واتساب، أو ابعت صورة البطارية القديمة، وبنقولك المقاس الصح والقدرة المطلوبة."}},
                {"@type": "Question", "name": "ليه مفيش أسعار على الموقع؟",
                 "acceptedAnswer": {"@type": "Answer", "text": "أسعار البطاريات بتتغير، فبنقولك السعر الحالي وقت الطلب على واتساب."}},
                {"@type": "Question", "name": "البطاريات بضمان؟",
                 "acceptedAnswer": {"@type": "Answer", "text": "أيوه، بضمان الوكيل، ومدة الضمان بتختلف حسب الماركة والمقاس."}},
            ]},
        ]
    }, ensure_ascii=False)

    title = "%s — بطاريات عربيات ونقل وموتوسيكل وكلارك | السعر على واتساب" % NAME
    desc = ("بطاريات أصلية لكل أنواع العربيات: ملاكي ونقل وموتوسيكل وكلارك وجرارات وطاقة شمسية. "
            "اختار المقاس من ٤ لـ ٢٣٠ أمبير، والسعر والمقاس على واتساب. طنطا، الغربية.")
    return "index.html", shell(title, desc, body, "", ld, nav_active="home")


def build_family(key):
    f = FAMILIES[key]
    ps = [p for p in PRODUCTS if p["family"] == key]
    ahs = sorted({p["ah"] for p in ps})
    # المقاسات المعروضة في الصفحة: من المنتجات + مدى العائلة
    cards = "".join(card(p, key) for p in ps)

    spec = ""
    if key == "forklift":
        spec = """
<div class="specgrid">
  <div class="spec"><b>٢٤ فولت</b><span>١٢ خلية ٢ فولت — كلارك كهربا ولودر</span><a data-wa href="%s">اسأل عن السعر</a></div>
  <div class="spec"><b>٤٨ فولت</b><span>٢٤ خلية — كلارك ٢.٥ لـ ٣ طن</span><a data-wa href="%s">اسأل عن السعر</a></div>
  <div class="spec"><b>٨٠ فولت</b><span>٤٠ خلية — معدات مناولة أكبر</span><a data-wa href="%s">اسأل عن السعر</a></div>
</div>""" % (
            esc(wa_link("سلام عليكم، عايز بطارية كلارك ٢٤ فولت — من موقع " + NAME)),
            esc(wa_link("سلام عليكم، عايز بطارية كلارك ٤٨ فولت — من موقع " + NAME)),
            esc(wa_link("سلام عليكم، عايز بطارية كلارك ٨٠ فولت — من موقع " + NAME)),
        )
    elif key == "solar":
        spec = """
<div class="specgrid">
  <div class="spec"><b>١٠٠ أمبير جل</b><span>ديب سايكل للطاقة الشمسية</span><a data-wa href="%s">اسأل عن السعر</a></div>
  <div class="spec"><b>١٥٠ أمبير جل</b><span>منظومات شمسية وأنارة</span><a data-wa href="%s">اسأل عن السعر</a></div>
  <div class="spec"><b>٢٠٠ أمبير جل</b><span>منظومات كبيرة وUPS</span><a data-wa href="%s">اسأل عن السعر</a></div>
</div>""" % (
            esc(wa_link("سلام عليكم، عايز بطارية جل ١٠٠ أمبير للطاقة الشمسية — من موقع " + NAME)),
            esc(wa_link("سلام عليكم، عايز بطارية جل ١٥٠ أمبير — من موقع " + NAME)),
            esc(wa_link("سلام عليكم، عايز بطارية جل ٢٠٠ أمبير — من موقع " + NAME)),
        )
    elif key == "agri":
        spec = """
<div class="specgrid">
  <div class="spec"><b>٨٨ أمبير</b><span>جرارات صغيرة ومواتير ري</span><a data-wa href="%s">اسأل عن السعر</a></div>
  <div class="spec"><b>١٢٠ أمبير</b><span>جرارات وحصادات</span><a data-wa href="%s">اسأل عن السعر</a></div>
  <div class="spec"><b>١٥٠ أمبير</b><span>معدات زراعية كبيرة</span><a data-wa href="%s">اسأل عن السعر</a></div>
</div>""" % (
            esc(wa_link("سلام عليكم، عايز بطارية ٨٨ أمبير لمعدة زراعية — من موقع " + NAME)),
            esc(wa_link("سلام عليكم، عايز بطارية ١٢٠ أمبير لجرار — من موقع " + NAME)),
            esc(wa_link("سلام عليكم، عايز بطارية ١٥٠ أمبير لمعدة زراعية — من موقع " + NAME)),
        )

    brandrow = "".join(brand_chip(k) for k in brands_covering(key, ahs[0] if ahs else 70) if k in BRANDS)
    others = "".join(
        '<a class="ampchip" href="size-%d.html">%s أمبير</a>' % (a, ar(a))
        for a in sorted(RATING_FAMILY) if RATING_FAMILY[a] == key
    )
    if ps:
        product_section = ('<section class="sec"><div class="wrap">'
                           '<h2>بطاريات %s عندنا</h2>'
                           '<p class="sub">دوس على أي بطارية تسأل عن سعرها ومقاسها على واتساب. اللي مش لاقيه اسألنا عليه.</p>'
                           '<div class="pcards">%s</div>'
                           '<div class="bstrip bstrip--sm">%s</div>'
                           '</div></section>') % (esc(f["title"]), cards, brandrow)
    elif brandrow:
        product_section = ('<section class="sec"><div class="wrap">'
                           '<h2>ماركات في %s</h2>'
                           '<p class="sub">كلّمنا على واتساب نقولك المقاس المتاح والسعر.</p>'
                           '<div class="bstrip bstrip--sm">%s</div>'
                           '</div></section>') % (esc(f["title"]), brandrow)
    else:
        product_section = ""

    body = """
<section class="phead">
  <div class="wrap">
    %s
    <h1>بطاريات %s</h1>
    <p class="lead">%s</p>
    <div class="phead__meta"><span>المدى: %s</span>%s<span>الأسعار على واتساب</span></div>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    %s
  </div>
</section>
%s
%s
%s
""" % (
        crumbs([(None, f["title"])]),
        esc(f["title"]), esc(f["lead"]), esc(f["range"]),
        ('<span>%s موديل</span>' % ar(len(ps))) if ps else ('<span>%s ماركة</span>' % ar(len(brands_covering(key, 70)))) if brands_covering(key, 70) else "",
        ('<div class="amprow">%s</div>' % others) if others else "",
        spec,
        product_section,
        callus("سلام عليكم، عايز أستشير في بطارية " + f["title"]),
    )
    title = "بطاريات %s — مقاسات %s | %s" % (f["title"], f["range"], NAME)
    desc = "%s %s — مقاسات وأسعار على واتساب. %s" % (f["title"], f["range"], f["lead"])
    ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": f["title"], "item": BASE + f["slug"] + ".html"},
        ],
    }, ensure_ascii=False)
    return f["slug"] + ".html", shell(title, desc, body, f["slug"] + ".html", ld, nav_active=key)


def build_size(a):
    fam = RATING_FAMILY[a]
    f = FAMILIES[fam]
    ps = products_for(fam, a)
    extra = [p for p in PRODUCTS if p["ah"] == a and p["family"] != fam]
    cards = "".join(card(p, fam) for p in ps) or ""
    allcards = cards + "".join(card(p, p["family"]) for p in extra)
    brands = brands_covering(fam, a)
    brandrow = "".join(brand_chip(k, "اسأل") for k in brands)
    intro_by_fam = {
        "car": "مقاس %s أمبير من أشهر مقاسات الملاكي في مصر — بيركب على عربيات كتير من الهاتشباك للسيدان والـ SUV." % ar(a),
        "truck": "مقاس %s أمبير للنقل والنص نقل — بطاريات تشغيل قوية بتستحمل الشغل اليومي والأحمال العالية." % ar(a),
        "moto": "مقاس %s أمبير للموتوسيكل والاسكوتر — بطارية محكمة صغيرة بتستحمل الاهتزاز." % ar(a),
    }
    intro = intro_by_fam.get(fam, "")
    nxt = [x for x in RATINGS if x > a][:3]
    prv = [x for x in RATINGS if x < a][-3:]
    near = "".join('<a class="ampchip" href="size-%d.html">%s أمبير</a>' % (x, ar(x)) for x in prv + nxt)
    body = """
<section class="phead">
  <div class="wrap">
    %s
    <h1>بطارية %s أمبير</h1>
    <p class="lead">%s</p>
    <div class="phead__meta"><span>%s</span><span>%d ماركة</span><span>السعر على واتساب</span></div>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <div class="amprow">%s</div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <h2>بطاريات %s أمبير المتاحة</h2>
    <p class="sub">ماركات وموديلات حقيقية في المقاس ده. دوس على البطاقة تسأل عن السعر والمقاس على واتساب.</p>
    <div class="pcards">%s</div>
    <div class="bstrip bstrip--sm">%s</div>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <h2>مقاسات قريبة</h2>
    <div class="amprow">%s</div>
  </div>
</section>
%s
""" % (
        crumbs([(f["slug"] + ".html", f["title"]), (None, "%s أمبير" % ar(a))]),
        ar(a), esc(intro), esc(f["title"]), len(brands),
        rating_chips([x for x in RATINGS if RATING_FAMILY[x] == fam], a),
        ar(a), allcards, brandrow, near,
        callus("سلام عليكم، عايز بطارية %s أمبير — من موقع %s" % (ar(a), NAME)),
    )
    title = "بطارية %s أمبير — أنواع وأسعار | %s" % (ar(a), NAME)
    desc = "بطاريات %s أمبير لـ%s: ماركات وموديلات حقيقية، والسعر والمقاس على واتساب. %s" % (
        ar(a), f["title"], intro)
    ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": f["title"], "item": BASE + f["slug"] + ".html"},
            {"@type": "ListItem", "position": 3, "name": "بطارية %s أمبير" % ar(a), "item": BASE + "size-%d.html" % a},
        ],
    }, ensure_ascii=False)
    return "size-%d.html" % a, shell(title, desc, body, "size-%d.html" % a, ld, nav_active=fam)


def build_brands():
    rows = []
    for b in CAT["brands"]:
        fams = [FAMILIES[k]["title"] for k in b["families"]]
        rng = b["ranges"]
        rtxt = " · ".join("%s %s–%s أمبير" % (FAMILIES[k]["title"], ar(v[0]), ar(v[1]))
                          for k, v in rng.items())
        rows.append(
            '<div class="brow" style="--bc:%s">'
            '<div class="brow__logo"><b>%s</b><small>%s</small></div>'
            '<div class="brow__body"><span class="brow__from">%s</span>'
            '<span class="brow__rng">%s</span>'
            '<div class="brow__fams">%s</div></div>'
            '<a class="brow__cta" data-wa href="%s">اسأل</a>'
            '</div>' % (
                b["color"], esc(b["ar"]), esc(b["en"]), esc(b["from"]), esc(rtxt),
                "".join('<span>%s</span>' % esc(x) for x in fams),
                esc(wa_link("سلام عليكم، عايز أعرف المتاح من بطاريات %s — من موقع %s" % (b["ar"], NAME))),
            ))
    body = """
<section class="phead">
  <div class="wrap">
    %s
    <h1>ماركات البطاريات</h1>
    <p class="lead">بنشتغل في ماركات ألماني وكوري وياباني ومصري. كل ماركة ومداها بالمقاسات، والسعر والمتوفر على واتساب.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap"><div class="brows">%s</div></div>
</section>
%s
""" % (crumbs([(None, "الماركات")]), "".join(rows),
       callus("سلام عليكم، عايز أعرف المتاح من الماركات — من موقع " + NAME))
    title = "ماركات البطاريات — فارتا وبوش وكلورايد وروكيت وهانكوك | %s" % NAME
    desc = "ماركات البطاريات اللي بنشتغل بيها: فارتا، بوش، إيه سي ديلكو، كلورايد، روكيت، هانكوك، إنجرجايزر، إكسايد، يواسا وغيرها. الأسعار على واتساب."
    return "brands.html", shell(title, desc, body, "brands.html", "", nav_active="brands")


DOCS = {
    "about": {
        "title": "من نحن",
        "lead": "%s — بطاريات لكل أنواع العربيات، من طنطا، والطلب كله على واتساب." % NAME,
        "body": """
<h2>إحنا مين</h2>
<p>%s موقع لبيع بطاريات العربيات أونلاين. الفكرة بسيطة: بدل ما تلف على محلات البطاريات تدوّر على مقاسك، تختار المقاس على الموقع، تسأل عن السعر على واتساب، وتستلم أو تركّب.</p>
<p>بنشتغل من طنطا (الغربية) مع شركة متعاقدة متخصصة في الكاوتش والبطاريات، والبضاعة بتوصل لكل المحافظات حسب الاتفاق على واتساب.</p>
<h2>بنشتغل إزاي</h2>
<ul>
  <li>الموقع كتالوج: المقاسات والماركات والموديلات، من غير أسعار منشورة.</li>
  <li>السعر بيتحدد على واتساب وقت الطلب، لأن أسعار البطاريات بتتغير مع السوق.</li>
  <li>مفيش دفع على الموقع ومفيش سلة — الاتفاق كله على واتساب.</li>
  <li>بنرد على واتساب في أي وقت، وبنقولك المقاس الصح لعربيتك قبل ما تشتري.</li>
</ul>
<h2>التركيب</h2>
<p>التركيب عند شركة متعاقدة معانا: %s في %s (%s). <a href="partners.html">شوف الشركات المتعاقدة</a>.</p>
""" % (NAME, COMPANY["name"], COMPANY["city"], COMPANY["what"]),
    },
    "partners": {
        "title": "شركات متعاقدة",
        "lead": "بنشتغل مع شركة متخصصة في الكاوتش والبطاريات في طنطا.",
        "body": """
<h2>الشركة المتعاقدة</h2>
<div class="partner">
  <b>%s</b>
  <span>%s — %s</span>
  <p>التركيب والفحص والتوريد بيتم من خلال الشركة دي. لو عايز تركّب بطارية جديدة أو تفحص القديمة، كلّمنا على واتساب ونظبطلك الميعاد.</p>
</div>
<h2>التوصيل</h2>
<p>لو مكانك بعيد عن طنطا، بنتفق على طريقة التوصيل والتكلفة على واتساب حسب المكان ونوع البطارية.</p>
<p><a class="doc__cta" data-wa href="%s">كلّمنا على واتساب</a></p>
""" % (COMPANY["name"], COMPANY["city"], COMPANY["what"], esc(wa_link(CFG["wa_greeting"]))),
    },
    "contact": {
        "title": "كلّمنا",
        "lead": "رقمين واتساب — اختار اللي تحبه، وبنرد في أي وقت.",
        "body": """
<h2>واتساب</h2>
<div class="crow"><span>واتساب ١</span><a dir="ltr" href="%s">%s</a></div>
<div class="crow"><span>واتساب ٢</span><a dir="ltr" href="%s">%s</a></div>
<h2>مؤسس الموقع</h2>
<div class="crow"><span>%s</span><a dir="ltr" href="%s">%s</a></div>
<h2>المكان</h2>
<p>%s، %s. مفيش معرض بيع للجمهور — الشغل أونلاين والتركيب عند الشركة المتعاقدة.</p>
""" % (
            esc(wa_link(CFG["wa_greeting"], 0)), PH1["disp"],
            esc(wa_link(CFG["wa_greeting"], 1)), PH2["disp"],
            esc(FOUNDER["name"]), esc(wa_link("سلام عليكم يا أحمد — من موقع " + NAME)), FOUNDER["phone_disp"],
            CFG["city"], CFG["governorate"]),
    },
    "shipping": {
        "title": "التوصيل والتركيب",
        "lead": "تركيب في طنطا، وتوصيل لباقي المحافظات بالاتفاق.",
        "body": """
<h2>التركيب</h2>
<p>التركيب عند الشركة المتعاقدة في طنطا: %s. بنفك البطارية القديمة ونتأكد من الدينامو والتوصيلات قبل تركيب الجديدة.</p>
<h2>التوصيل</h2>
<p>البطاريات تقيلة، فالتوصيل بيتحدد حسب المكان ونوع البطارية. كلّمنا على واتساب بقولنا مكانك وإحنا نقولك التكلفة والمدة قبل ما تأكد الطلب.</p>
<h2>الدفع</h2>
<p>الدفع عند الاستلام أو بالاتفاق على واتساب. مفيش دفع أونلاين على الموقع.</p>
""" % COMPANY["name"],
    },
    "policies": {
        "title": "الخصوصية والشروط",
        "lead": "بنحترم بياناتك، وبنوضح هنا الشروط ببساطة.",
        "body": """
<h2>الخصوصية</h2>
<p>إحنا مش بنجمع بيانات على الموقع نفسه. لما تكلّمنا على واتساب، بنستخدم اللي بتقولنا عليه (نوع العربية، المقاس، مكانك) عشان نرد على طلبك بس.</p>
<h2>الشروط</h2>
<ul>
  <li>الأسعار والمقاسات المتاحة بتتأكد على واتساب وقت الطلب.</li>
  <li>الضمان حسب ماركة البطارية ومدتها بنقولك عليها قبل الشراء.</li>
  <li>التركيب عند الشركة المتعاقدة، والتوصيل بالاتفاق حسب المكان.</li>
  <li>مفيش أسعار منشورة على الموقع، ومفيش بيع مباشر أونلاين.</li>
</ul>
""",
    },
}


def build_doc(slug):
    d = DOCS[slug]
    body = """
<section class="doc"><div class="wrap">
  %s
  <h1 class="doc__h1">%s</h1>
  <p class="doc__lead">%s</p>
  <div class="doc__body">%s</div>
</div></section>
""" % (crumbs([(None, d["title"])]), esc(d["title"]), esc(d["lead"]), d["body"])
    title = "%s — %s" % (d["title"], NAME)
    return slug + ".html", shell(title, d["lead"], body, slug + ".html", "", nav_active="")


def build_404():
    body = """
<section class="sec"><div class="wrap" style="text-align:center;padding:48px 0">
  <h1 style="font-size:26px;margin:0 0 8px">الصفحة مش موجودة</h1>
  <p style="color:var(--muted);font-size:14px;margin:0 0 18px">يمكن اللينك قديم. ارجع للرئيسية أو كلّمنا على واتساب.</p>
  <a class="btn btn--gold" href="index.html">الرئيسية</a>
</div></section>
"""
    return "404.html", shell("الصفحة مش موجودة — %s" % NAME, "الصفحة مش موجودة.", body, "404.html")


def build_sitemap(pages):
    today = datetime.date.today().isoformat()
    urls = []
    for p in pages:
        pr = "1.0" if p == "index.html" else ("0.8" if p.startswith("sizes-") else "0.6")
        urls.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>"
                    % (BASE, "" if p == "index.html" else p, today, pr))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(urls) + "\n</urlset>\n")


def build_robots():
    return "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE


def main():
    pages = []
    written = []

    def w(name, content):
        open(os.path.join(ROOT, name), "w", encoding="utf-8").write(content)
        written.append(name)

    n, c = build_index(); w(n, c); pages.append(n)
    for key in FAMILIES:
        n, c = build_family(key); w(n, c); pages.append(n)
    for a in RATINGS:
        n, c = build_size(a); w(n, c); pages.append(n)
    n, c = build_brands(); w(n, c); pages.append(n)
    for slug in DOCS:
        n, c = build_doc(slug); w(n, c); pages.append(n)
    n, c = build_404(); w(n, c)

    w("sitemap.xml", build_sitemap(pages))
    w("robots.txt", build_robots())

    # data.js — كل حاجة متغيرة في مكان واحد
    data = {
        "site": {
            "name": NAME,
            "tagline": CFG["tagline"],
            "phones": CFG["phones"],
            "founder": FOUNDER,
            "company": COMPANY,
            "social": CFG.get("social", []),
            "updated": UPDATED,
            "city": CFG["city"],
        "gov": CFG["governorate"],
            "greeting": CFG["wa_greeting"],
        },
        "nav": NAV,
        "ratings": [{"ah": a, "slug": "size-%d.html" % a, "family": RATING_FAMILY[a]} for a in RATINGS],
        "families": [{"key": k, "title": v["title"], "slug": v["slug"] + ".html", "range": v["range"]}
                     for k, v in FAMILIES.items()],
        "brands": [{"key": b["key"], "ar": b["ar"], "en": b["en"], "color": b["color"],
                    "from": b["from"]} for b in CAT["brands"]],
    }
    w("data.js", "window.SITE_DATA = %s;\n" % json.dumps(data, ensure_ascii=False, indent=1))

    print("wrote %d files" % len(written))
    for x in written:
        print("  ", x)


if __name__ == "__main__":
    main()
