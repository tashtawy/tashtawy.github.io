#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate static SEO pages for دليل تشتاوي from DATA inside index.html."""
import re, json, os, html, shutil, unicodedata

BASE = "https://tashtawy.github.io"
REPO = "/tmp/preview"
OUT = "/tmp/preview"
TODAY = "2026-12-11"

src = open(os.path.join(REPO, "index.html"), encoding="utf-8").read()
data = json.loads(re.search(r"var DATA = (\{.*?\});", src, flags=re.S).group(1))
items = data["items"]
style = re.search(r"<style>(.*?)</style>", src, flags=re.S).group(1)

CAT_SLUG = {
    "متاجر": "stores",
    "عيادات وأطباء": "clinics",
    "تعليم وتدريب": "education",
    "مطاعم وكافيهات": "restaurants",
    "مصالح حكومية وخدمات عامة": "government",
    "مكاتب محامين": "lawyers",
    "مكاتب وشركات": "companies",
    "رياضة ولياقة": "sports",
    "صيدليات": "pharmacies",
    "سيارات وخدماتها": "cars",
    "خدمات عامة": "public-services",
    "مواد بناء وعدد": "building-materials",
    "خدمات": "services",
    "عقارات": "realestate",
    "خدمات حكومية": "gov-services",
}
AREA_SLUG = {
    "مدينة أبوتشت": "abu-tesht",
    "عزبة البوصة": "ezbat-el-bousa",
    "السليمات": "el-salimat",
    "الكرنك": "el-karnak",
    "كوم يعقوب": "kom-yaakoub",
    "العمرة": "el-omra",
    "الحبيلات الغربية": "el-habailat-el-gharbeya",
    "قصير بخانس": "qoseir-bakhans",
    "الحسينات": "el-husseinat",
    "الرزقة": "el-rezqa",
    "القارة": "el-qara",
    "بخانس": "bakhans",
    "الخوالد": "el-khawaled",
    "جزيرة الدوم": "geziret-el-dom",
}
SCHEMA = {
    "صيدليات": "Pharmacy",
    "عيادات وأطباء": "MedicalClinic",
    "مكاتب محامين": "LegalService",
    "تعليم وتدريب": "EducationalOrganization",
    "متاجر": "Store",
    "سيارات وخدماتها": "AutomotiveBusiness",
    "رياضة ولياقة": "SportsActivityLocation",
    "عقارات": "RealEstateAgent",
    "مواد بناء وعدد": "HardwareStore",
    "مكاتب وشركات": "ProfessionalService",
}
GOV_WORDS = ("مجلس", "مصلحة", "مديرية", "سجل مدني", "شهر عقاري", "مرور", "نيابة",
             "محكمة", "بريد", "تأمينات", "وحدة محلية", "إدارة", "ادارة", "مستشفى حكومي")

def e(s):
    return html.escape(s or "", quote=True)

def clip(s, n):
    s = re.sub(r"\s+", " ", (s or "").strip())
    if len(s) <= n:
        return s
    c = s[:n]
    c = c[:c.rfind(" ")] if " " in c else c
    return c.rstrip("،,.;:-") + "…"

def slug_for_category(c):
    return CAT_SLUG.get(c) or re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", c).encode("ascii", "ignore").decode()).strip("-") or "cat"

def schema_type(it):
    c, sub, n = it.get("c", ""), it.get("s", ""), it.get("n", "")
    if c == "مطاعم وكافيهات":
        return "CafeOrCoffeeShop" if ("كافيه" in sub or "مشروب" in sub or "كافية" in sub) else "Restaurant"
    if c in ("مصالح حكومية وخدمات عامة", "خدمات حكومية", "خدمات عامة", "خدمات"):
        if any(w in n for w in GOV_WORDS):
            return "GovernmentOffice"
        return "LocalBusiness"
    return SCHEMA.get(c, "LocalBusiness")

def tel_intl(p):
    p = re.sub(r"\D", "", p or "")
    if not p:
        return ""
    if p.startswith("00"):
        return "+" + p[2:]
    if p.startswith("0"):
        return "+20" + p[1:]
    if p.startswith("20"):
        return "+" + p
    return "+20" + p

by_cat = {}
by_area = {}
for it in items:
    by_cat.setdefault(it.get("c") or "غير مصنف", []).append(it)
    by_area.setdefault(it.get("ar") or "أبوتشت", []).append(it)

cat_url = {c: f"{BASE}/c/{slug_for_category(c)}.html" for c in by_cat}
area_url = {a: f"{BASE}/a/{AREA_SLUG.get(a, slug_for_category(a))}.html" for a in by_area}
item_url = {it["id"]: f"{BASE}/b/{it['id']}.html" for it in items}

EXTRA_CSS = """
.sx-head{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:2px 2px 12px}
.sx-brand{font-weight:800;font-size:18px;color:#0f2b1f;text-decoration:none}
.sx-brand span{display:block;font-weight:500;font-size:11.5px;color:#6b7d73;letter-spacing:.2px}
.sx-crumbs{font-size:12px;color:#6b7d73;margin:0 2px 10px;line-height:1.9}
.sx-crumbs a{color:#0f5c43}
.sx-card{background:#fff;border:1px solid #e6e1dc;border-radius:18px;padding:16px 15px 18px;box-shadow:0 1px 2px rgba(20,25,20,.04)}
.sx-card h1{margin:0;font-size:22px;color:#0f2b1f;line-height:1.35}
.sx-sub{margin:6px 0 0;font-size:13px;color:#0f5c43;font-weight:600}
.sx-intro{margin:10px 0 0;font-size:14px;color:#3d4a43;line-height:1.75}
.sx-acts{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 4px}
.sx-acts a{flex:1 1 130px;text-align:center;border-radius:12px;padding:11px 12px;font-size:14px;font-weight:700;border:1px solid #e3e7e2;background:#f4f6f3;color:#16241d;text-decoration:none}
.sx-acts a.sx-call{background:#0f5c43;border-color:#0f5c43;color:#fff}
.sx-acts a.sx-wa{background:#1faa59;border-color:#1faa59;color:#fff}
.sx-acts a.sx-map{background:#0b1b2b;border-color:#0b1b2b;color:#fff}
.sx-mapbtn{display:block;width:100%;margin:8px 0 0;border:1px solid #0b1b2b;background:#0b1b2b;color:#fff;border-radius:12px;padding:12px;font:inherit;font-weight:700;cursor:pointer}
.sx-mapwrap:not(:empty){margin-top:10px}
.sx-mapbox .sx-intro{margin:0 0 6px}
.sx-sec{margin:18px 0 0}
.sx-sec h2{font-size:16.5px;color:#0f2b1f;margin:0 0 8px}
.sx-list{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.sx-list li{font-size:13.5px;line-height:1.6}
.sx-list a{color:#0f5c43;font-weight:600;text-decoration:none}
.sx-list em{font-style:normal;color:#6b7d73;font-size:12.5px}
.sx-item{display:block;border:1px solid #e6e1dc;border-radius:14px;padding:11px 13px;margin:0 0 8px;background:#fff;text-decoration:none;color:inherit}
.sx-item b{display:block;font-size:15px;color:#0f2b1f}
.sx-item span{display:block;font-size:12.5px;color:#6b7d73;margin-top:2px}
.sx-item i{font-style:normal;display:block;font-size:12.5px;color:#0f5c43;font-weight:600;margin-top:3px;direction:ltr;text-align:right}
.sx-foot{margin:22px 2px 0;font-size:12px;color:#8a978f;line-height:1.8}
.sx-cta{border-top:1px solid #e6e1dc;padding-top:14px;margin-top:22px}
.sx-details{border:1px solid #e6e1dc;border-radius:12px;padding:9px 12px;margin:0 0 7px;background:#fff}
.sx-details summary{font-weight:700;font-size:14px;color:#0f2b1f;cursor:pointer}
.sx-details ul{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:5px}
.sx-details li{font-size:13px;line-height:1.6}
.sx-details a{color:#0f5c43;text-decoration:none}
.sx-index{margin-top:20px;border-top:1px solid #e6e1dc;padding-top:14px}
.sx-index h2{font-size:16.5px;margin:0 0 4px;color:#0f2b1f}
.sx-index h3{font-size:13.5px;margin:14px 0 6px;color:#0f5c43;letter-spacing:.2px}
.sx-index p{font-size:12.5px;color:#6b7d73;margin:0 0 6px;line-height:1.7}
.sx-chips{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0;padding:0}
.sx-chips li a{display:inline-block;border:1px solid #e3e7e2;background:#f4f6f3;border-radius:999px;padding:6px 11px;font-size:12.5px;color:#16241d;text-decoration:none}
"""

import sys as _sys
_sys.path.insert(0, "/tmp")
from pluscode import recover as _recover
from urllib.parse import quote as _quote

PLUS_RE = re.compile(r"([23456789CFGHJMPQRVWX]{4,8}\+[23456789CFGHJMPQRVWX]{2,3})")
MAPS_REF = (26.12, 32.09)

def maps_point(it):
    """Return (query, has_coords). Coordinates only from a published plus code."""
    m = PLUS_RE.search(it.get("a") or "")
    if m:
        c = _recover(m.group(1), *MAPS_REF)
        if c:
            return ("%.5f,%.5f" % (c[0], c[1])), True
    ar = it.get("ar") or ""
    q = " ".join(x for x in [it.get("n") or "", ar, ("" if "أبوتشت" in ar else "أبوتشت"), "قنا"] if x)
    return q, False

def maps_href(it):
    q, _ = maps_point(it)
    return "https://www.google.com/maps/search/?api=1&query=" + _quote(q)

TOWN = (26.12119, 32.09056)

def centre_of(its):
    pts = []
    for it in its:
        q, has = maps_point(it)
        if has:
            la, ln = q.split(",")
            pts.append((float(la), float(ln)))
    if pts:
        return (sum(x[0] for x in pts)/len(pts), sum(x[1] for x in pts)/len(pts), True)
    return (TOWN[0], TOWN[1], False)

def map_block(label, lat, lng, marker=True):
    d = 0.02
    bbox = "%.5f,%.5f,%.5f,%.5f" % (lng-d, lat-d*0.75, lng+d, lat+d*0.75)
    src = ("https://www.openstreetmap.org/export/embed.html?bbox=" + bbox +
           "&layer=mapnik" + ("&marker=%.5f,%.5f" % (lat, lng) if marker else ""))
    js = ("var d=this.nextElementSibling;if(d&&!d.firstChild){var f=document.createElement('iframe');"
          "f.src='" + src + "';f.loading='lazy';f.width='100%';f.height='320';"
          "f.style.border='0';f.style.borderRadius='14px';d.appendChild(f);}this.style.display='none'")
    return ('<section class="sx-sec sx-mapbox"><h2>خريطة ' + e(label) + '</h2>'
            '<p class="sx-intro">الخريطة بتتحمّل بس لما تدوس على الزرار — عشان الصفحة تفضل خفيفة على الموبايل.</p>'
            '<button class="sx-mapbtn" type="button" onclick="' + html.escape(js, quote=True) + '">اعرض الخريطة</button>'
            '<div class="sx-mapwrap"></div>'
            '<p class="sx-note">الخريطة من OpenStreetMap. زرار «افتح على خرائط جوجل» في كل نشاط بيفتح المكان على خرائط جوجل.</p></section>')

OFFICE_WA = "201220458034"

def office_cta(where="أبوتشت"):
    return ""

def page(title, desc, canonical, body, jsonld, og_type="website", extra_head=""):
    title = clip(title, 65)
    desc = clip(desc, 158)
    ld = "\n".join(
        '<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(",", ":"))
        for x in jsonld
    )
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0f5c43">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="تشتاوي">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ar_EG">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:image" content="{BASE}/og.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/dir.css">
{extra_head}
{ld}
</head>
<body>
<div class="app">
<header class="sx-head">
  <a class="sx-brand" href="/">تشتاوي<span>دليل أنشطة وخدمات أبوتشت</span></a>
  <a class="sx-brand" href="/" style="font-size:12.5px;font-weight:600;color:#0f5c43">كل الأنشطة</a>
</header>
{body}
<footer class="sx-foot">تشتاوي دليل أنشطة وخدمات أبوتشت (مركز أبوتشت، قنا). البيانات من مصادر معلنة، وآخر تحقق ١١ ديسمبر ٢٠٢٦. الناقص مكتوب أنه غير معلن، ومفيش رقم أو بيانات غير معلنة على الموقع.</footer>
</div>
</body>
</html>
"""

def crumbs(trail):
    parts = ['<a href="/">الرئيسية</a>']
    for label, url in trail:
        parts.append(f'<a href="{url}">{e(label)}</a>' if url else f"<strong>{e(label)}</strong>")
    return '<nav class="sx-crumbs" aria-label="مسار التصفح">' + " ‹ ".join(parts) + "</nav>"

def breadcrumb_ld(trail):
    els = [{"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE + "/"}]
    for i, (label, url) in enumerate(trail, start=2):
        el = {"@type": "ListItem", "position": i, "name": label}
        if url:
            el["item"] = url
        els.append(el)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els}

def item_card(it, show_area=True):
    bits = [it.get("s") or it.get("c") or "", it.get("ar") or ""] if show_area else [it.get("s") or it.get("c") or ""]
    meta = " · ".join(x for x in bits if x)
    phone = f'<i>{e(it["p"])}</i>' if it.get("p") else '<span style="color:#8a978f">الرقم غير معلن</span>'
    return (f'<a class="sx-item" href="/b/{it["id"]}.html"><b>{e(it["n"])}</b>'
            f'<span>{e(meta)}</span>{phone}</a>')

# ---------- activity pages ----------
os.makedirs(os.path.join(OUT, "b"), exist_ok=True)
os.makedirs(os.path.join(OUT, "c"), exist_ok=True)
os.makedirs(os.path.join(OUT, "a"), exist_ok=True)
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)

for it in items:
    iid = it["id"]
    name = it.get("n") or "نشاط"
    cat = it.get("c") or ""
    sub = it.get("s") or ""
    area = it.get("ar") or "أبوتشت"
    addr = it.get("a") or ""
    phone = it.get("p") or ""
    hours = it.get("h") or ""
    desc = it.get("d") or ""
    sname = it.get("sn") or ""
    surl = it.get("src") or ""
    wa = it.get("wa") or ""
    ourl = item_url[iid]
    cu = cat_url.get(cat, "")
    au = area_url.get(area, "")

    label = sub or cat or "نشاط"
    title = f"{name} — {label} في {area}"
    if len(title) + 10 <= 62:
        title = title + " | تشتاوي"
    elif len(title) > 65:
        short = f"{name} — {area}"
        title = short if len(short) <= 65 else name
    dparts = [f"{name}"]
    if sub or cat:
        dparts.append(f"{sub or cat} في {area}")
    dparts.append("مركز أبوتشت، قنا")
    if addr:
        dparts.append(f"العنوان: {addr}")
    if phone:
        dparts.append(f"تليفون: {phone}")
    else:
        dparts.append("الرقم غير معلن")
    if sname:
        dparts.append(f"البيانات من {sname}")
    desc_meta = ". ".join(dparts) + "."
    if len(desc_meta) > 158:
        cut = desc_meta[:158]
        cut = cut[:cut.rfind(" ")].rstrip("،,.") + "…"
        desc_meta = cut
        if len(dparts) > 2 and len(dparts[0]) + len(dparts[1]) < 120:
            pass

    trail = [(cat, cu), (area, au), (name, "")]
    body = [crumbs(trail), '<main class="sx-card">']
    body.append(f'<h1>{e(name)}</h1>')
    body.append(f'<p class="sx-sub">{e(label)} · {e(area)}</p>')
    if desc:
        body.append(f'<p class="sx-intro">{e(desc)}</p>')
    else:
        body.append(f'<p class="sx-intro">{e(name)} — {e(label)} مسجل في دليل تشتاوي داخل {e(area)}، مركز أبوتشت، قنا. '
                    f'البيانات دي من {e(sname) or "مصدر معلن"}، وكل اللي مش معلن مكتوب إنه غير معلن.</p>')
    acts = []
    if phone:
        acts.append(f'<a class="sx-call" href="tel:{e(phone)}">اتصل {e(phone)}</a>')
    _q, _has = maps_point(it)
    acts.append(f'<a class="sx-map" href="{maps_href(it)}" rel="nofollow noopener" target="_blank">افتح على خرائط جوجل</a>')
    acts.append(f'<a href="/#/b/{iid}">افتح في الدليل</a>')
    body.append('<div class="sx-acts">' + "".join(acts) + "</div>")
    rows = []
    rows.append(("التصنيف", f"{cat}" + (f" — {sub}" if sub else "")))
    rows.append(("المنطقة", area))
    rows.append(("العنوان", addr if addr else "غير معلن"))
    rows.append(("التليفون", phone if phone else "غير معلن"))
    if hours:
        rows.append(("المواعيد", hours))
    if surl:
        rows.append(("المصدر", f'<a href="{e(surl)}" rel="nofollow noopener" target="_blank">{e(sname) or "المصدر"}</a>'))
    body.append('<div class="facts">' + "".join(
        f"<div><span>{e(k)}</span><b>{v if k == 'المصدر' else e(v)}</b></div>" for k, v in rows) + "</div>")

    rel = [x for x in by_cat.get(cat, []) if x["id"] != iid]
    rel.sort(key=lambda x: (x.get("ar") != area,))
    if rel:
        body.append('<section class="sx-sec"><h2>' + e(cat) + " تانية في أبوتشت</h2>")
        body.append("".join(item_card(x) for x in rel[:8]))
        if cu:
            body.append(f'<p style="margin:8px 0 0"><a href="{cu}" style="color:#0f5c43;font-weight:700;text-decoration:none">كل {e(cat)} في أبوتشت</a></p>')
        body.append("</section>")
    near = [x for x in by_area.get(area, []) if x["id"] != iid]
    if near:
        body.append('<section class="sx-sec"><h2>أنشطة تانية في ' + e(area) + "</h2>")
        body.append("".join(item_card(x, show_area=False) for x in near[:6]))
        if au:
            body.append(f'<p style="margin:8px 0 0"><a href="{au}" style="color:#0f5c43;font-weight:700;text-decoration:none">كل أنشطة {e(area)}</a></p>')
        body.append("</section>")
    body.append(office_cta(area))
    body.append("</main>")

    ld = [{
        "@context": "https://schema.org",
        "@type": schema_type(it),
        "@id": ourl + "#business",
        "name": name,
        "url": ourl,
        "description": desc or f"{name} — {label} في {area}، مركز أبوتشت، قنا.",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": area,
            "addressRegion": "قنا",
            "addressCountry": "EG",
        },
        "areaServed": {"@type": "City", "name": "أبوتشت"},
    }]
    if addr:
        ld[0]["address"]["streetAddress"] = addr
    if phone:
        ld[0]["telephone"] = tel_intl(phone)
    if it.get("so"):
        ld[0]["sameAs"] = [it["so"]]
    ld.append(breadcrumb_ld(trail))

    open(os.path.join(OUT, "b", f"{iid}.html"), "w", encoding="utf-8").write(
        page(title, desc_meta, ourl, "\n".join(body), ld, og_type="website"))

# ---------- category pages ----------
for cat, its in by_cat.items():
    cu = cat_url[cat]
    subs = sorted({x.get("s") for x in its if x.get("s")})
    title = f"{cat} في أبوتشت — {len(its)} {cat} بأرقامها | تشتاوي"
    desc = (f"{cat} في أبوتشت، مركز أبوتشت (قنا): {len(its)} نشاط مسجل في دليل تشتاوي"
            + (f" — {('، '.join(subs[:5]))}" if subs else "")
            + ". العناوين والأرقام المعلنة، والمصدر مذكور لكل نشاط.")
    trail = [(cat, "")]
    body = [crumbs([(cat, "")]), '<main class="sx-card">']
    body.append(f"<h1>{e(cat)} في أبوتشت</h1>")
    body.append(f'<p class="sx-sub">{len(its)} نشاط مسجل · مركز أبوتشت، قنا</p>')
    intro = f"قائمة {cat} المسجلة في دليل تشتاوي داخل مركز أبوتشت (قنا)، بأرقامها وعناوينها المعلنة."
    if subs:
        intro += " الأنواع المسجلة: " + "، ".join(subs[:8]) + "."
    body.append(f'<p class="sx-intro">{e(intro)}</p>')
    _c = centre_of(its)
    body.append(map_block(cat + " في أبوتشت", _c[0], _c[1], _c[2]))
    body.append('<section class="sx-sec"><h2>القائمة</h2>')
    for x in sorted(its, key=lambda y: (y.get("ar") != "مدينة أبوتشت", y.get("n") or "")):
        body.append(item_card(x))
    body.append("</section>")
    areas_in = sorted({x.get("ar") for x in its if x.get("ar")})
    if len(areas_in) > 1:
        body.append('<section class="sx-sec"><h2>المناطق</h2><ul class="sx-list">')
        for a in areas_in:
            cnt = len([x for x in its if x.get("ar") == a])
            body.append(f'<li><a href="{area_url[a]}">{e(a)}</a> <em>({cnt})</em></li>')
        body.append("</ul></section>")
    body.append(office_cta())
    body.append("</main>")
    ld = [{
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": cu + "#collection",
        "name": f"{cat} في أبوتشت",
        "url": cu,
        "description": desc,
        "inLanguage": "ar",
        "isPartOf": {"@type": "WebSite", "name": "تشتاوي", "url": BASE + "/"},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(its),
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": item_url[x["id"]], "name": x.get("n")}
                for i, x in enumerate(its)
            ],
        },
    }, breadcrumb_ld(trail)]
    open(os.path.join(OUT, "c", f"{slug_for_category(cat)}.html"), "w", encoding="utf-8").write(
        page(title, desc, cu, "\n".join(body), ld))

# ---------- area pages ----------
for area, its in by_area.items():
    au = area_url[area]
    cats_in = {}
    for x in its:
        cats_in.setdefault(x.get("c") or "غير مصنف", []).append(x)
    title = f"أنشطة وخدمات {area} — دليل تشتاوي | أبوتشت، قنا"
    desc = (f"أنشطة وخدمات {area} (مركز أبوتشت، قنا): {len(its)} نشاط مسجل في دليل تشتاوي في "
            + "، ".join(list(cats_in)[:6]) + "، بأرقامها وعناوينها المعلنة.")
    trail = [(area, "")]
    body = [crumbs([(area, "")]), '<main class="sx-card">']
    body.append(f"<h1>أنشطة وخدمات {e(area)}</h1>")
    body.append(f'<p class="sx-sub">{len(its)} نشاط · مركز أبوتشت، قنا</p>')
    catbits = "، ".join(f"{c} ({len(v)})" for c, v in sorted(cats_in.items(), key=lambda kv: -len(kv[1])))
    body.append(f'<p class="sx-intro">كل الأنشطة والخدمات المسجلة في دليل تشتاوي داخل {e(area)} '
                f'(مركز أبوتشت، قنا)، مقسمة بالتصنيف. المسجل حاليًا: {e(catbits)}. '
                f'الأرقام والعناوين المعلنة، والمصدر مذكور في صفحة كل نشاط.</p>')
    for c in sorted(cats_in, key=lambda k: -len(cats_in[k])):
        body.append(f'<section class="sx-sec"><h2>{e(c)} ({len(cats_in[c])})</h2>')
        for x in cats_in[c]:
            body.append(item_card(x, show_area=False))
        body.append("</section>")
    _c2 = centre_of([x for x in items if x.get("ar") == area])
    body.append(map_block("أنشطة " + area, _c2[0], _c2[1], _c2[2]))
    body.append(office_cta(area))
    body.append("</main>")
    ld = [{
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": au + "#collection",
        "name": f"أنشطة وخدمات {area}",
        "url": au,
        "description": desc,
        "inLanguage": "ar",
        "isPartOf": {"@type": "WebSite", "name": "تشتاوي", "url": BASE + "/"},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(its),
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": item_url[x["id"]], "name": x.get("n")}
                for i, x in enumerate(its)
            ],
        },
    }, breadcrumb_ld(trail)]
    open(os.path.join(OUT, "a", f"{AREA_SLUG.get(area, slug_for_category(area))}.html"), "w", encoding="utf-8").write(
        page(title, desc, au, "\n".join(body), ld))

# ---------- shared css ----------
open(os.path.join(OUT, "assets", "dir.css"), "w", encoding="utf-8").write(style + EXTRA_CSS)

# ---------- index.html patch ----------
new = src
new = new.replace('<link rel="canonical" href="https://tashtawy.surge.sh/">',
                  f'<link rel="canonical" href="{BASE}/">')
new = new.replace('<meta property="og:url" content="https://tashtawy.surge.sh/">',
                  f'<meta property="og:url" content="{BASE}/">')
new = new.replace('<meta property="og:image" content="https://tashtawy.surge.sh/og.png">',
                  f'<meta property="og:image" content="{BASE}/og.png">')
new = new.replace('<meta name="twitter:image" content="https://tashtawy.surge.sh/og.png">',
                  f'<meta name="twitter:image" content="{BASE}/og.png">')
new = new.replace('<title>تشتاوي — دليل أبوتشت</title>',
                  '<title>تشتاوي — دليل أبوتشت الإلكتروني | أنشطة وخدمات أبوتشت، قنا</title>')
new = new.replace('<meta name="og:title"', '<meta name="og:title"')  # no-op
new = new.replace('<meta property="og:title" content="تشتاوي — دليل أبوتشت">',
                  '<meta property="og:title" content="تشتاوي — دليل أبوتشت الإلكتروني">')
new = new.replace('<meta name="twitter:title" content="تشتاوي — دليل أبوتشت">',
                  '<meta name="twitter:title" content="تشتاوي — دليل أبوتشت الإلكتروني">')

home_desc = ("دليل أبوتشت الإلكتروني: ١٠٩ نشاط وخدمة في ١٥ تصنيف — صيدليات، عيادات، محامين، "
             "مطاعم وكافيهات، متاجر ومصالح حكومية، بأرقامها وعناوينها المعلنة.")
new = re.sub(r'<meta name="description" content="[^"]*">',
             f'<meta name="description" content="{e(home_desc)}">', new, count=1)
new = re.sub(r'<meta property="og:description" content="[^"]*">',
             f'<meta property="og:description" content="{e(home_desc)}">', new, count=1)

# robots meta + ld+json before </head>
home_ld = [
    {"@context": "https://schema.org", "@type": "WebSite",
     "@id": BASE + "/#website", "url": BASE + "/", "name": "تشتاوي",
     "alternateName": ["دليل أبوتشت", "دليل تشتاوي", "دليل أبوتشت الإلكتروني"],
     "description": "دليل أنشطة وخدمات أبوتشت، مركز أبوتشت، محافظة قنا.",
     "inLanguage": "ar", "publisher": {"@id": BASE + "/#org"}},
    {"@context": "https://schema.org", "@type": "Organization",
     "@id": BASE + "/#org", "name": "تشتاوي — دليل أبوتشت", "url": BASE + "/",
     "logo": {"@type": "ImageObject", "url": BASE + "/icon-512.png", "width": 512, "height": 512},
     "areaServed": [{"@type": "City", "name": "أبوتشت"},
                    {"@type": "AdministrativeArea", "name": "قنا"}],
     "knowsLanguage": "ar"},
]
head_ld = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in home_ld)
new = new.replace('</head>', '<meta name="robots" content="index,follow,max-image-preview:large">\n' + head_ld + "\n</head>", 1)

# static index section inside #home: find matching close of <div id="home">
start = new.find('<div id="home">')
depth = 0
pos = start
while True:
    m = re.compile(r'<(/?)div\b').search(new, pos)
    if not m:
        raise SystemExit("home div not closed")
    if m.group(1) == "":
        depth += 1
    else:
        depth -= 1
        if depth == 0:
            close_idx = m.start()
            break
    pos = m.end()

idx = ['<section class="sx-index" aria-label="فهرس الأنشطة">']
idx.append('<h2>فهرس الأنشطة والخدمات</h2>')
idx.append('<p>كل الأنشطة المسجلة، مقسمة بالتصنيف والمنطقة، وكل نشاط له صفحة فيها عنوانه ورقمه ومصدره.</p>')
idx.append('<h3>حسب التصنيف</h3><ul class="sx-chips">')
for c, its in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
    idx.append(f'<li><a href="/c/{slug_for_category(c)}.html">{e(c)} ({len(its)})</a></li>')
idx.append('</ul>')
idx.append('<h3>حسب المنطقة</h3><ul class="sx-chips">')
for a, its in sorted(by_area.items(), key=lambda kv: -len(kv[1])):
    idx.append(f'<li><a href="/a/{AREA_SLUG.get(a, slug_for_category(a))}.html">{e(a)} ({len(its)})</a></li>')
idx.append('</ul>')
idx.append('<h3>كل الأنشطة (' + str(len(items)) + ')</h3>')
for c, its in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
    idx.append(f'<details class="sx-details"><summary>{e(c)} ({len(its)})</summary><ul>')
    for x in its:
        idx.append(f'<li><a href="/b/{x["id"]}.html">{e(x.get("n"))}</a> — <span style="color:#6b7d73">{e(x.get("ar") or "")}</span></li>')
    idx.append('</ul></details>')
idx.append('</section>')
new = new[:close_idx] + "\n" + "\n".join(idx) + "\n" + new[close_idx:]

# extra css inside inline style (before </style>)
new = new.replace('</style>', EXTRA_CSS + '\n</style>', 1)

open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(new)

# ---------- sitemap ----------
urls = [(BASE + "/", "1.0")]
for it in items:
    urls.append((item_url[it["id"]], "0.7"))
for c in by_cat:
    urls.append((cat_url[c], "0.8"))
for a in by_area:
    urls.append((area_url[a], "0.6"))
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, p in urls:
    sm.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>{p}</priority></url>")
sm.append("</urlset>")
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

# ---------- robots ----------
open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)

# ---------- 404 ----------
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(page(
    "الصفحة مش موجودة | تشتاوي — دليل أبوتشت",
    "الصفحة المطلوبة مش موجودة. ارجع لفهرس أنشطة أبوتشت في دليل تشتاوي.",
    BASE + "/404.html",
    '<main class="sx-card"><h1>الصفحة مش موجودة</h1><p class="sx-intro">اللينك اللي فتحته مش موجود في الدليل. '
    'ارجع للفهرس واختار التصنيف أو المنطقة اللي تدور عليها.</p>'
    '<div class="sx-acts"><a class="sx-call" href="/">افتح دليل تشتاوي</a></div></main>',
    [], extra_head='<meta name="robots" content="noindex,follow">'))

print("pages:", len(items), len(by_cat), len(by_area))
print("sitemap urls:", len(urls))
print("index.html bytes:", len(new.encode()))
