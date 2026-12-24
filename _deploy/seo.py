#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تحسين تقني لمحركات البحث في دليل تشتاوي (بدون أي تغيير مرئي).

- يبني وصف كل صفحة نشاط من بيانات DATA نفسها (اسم، تصنيف، منطقة، عنوان، رقم).
- يقصّر العناوين اللي أطول من ٧٠ حرف على قاعدة: الاسم ٤٠ حرف + التخصص + المنطقة.
- يصلح عناوين صفحات التخصصات السبعة ويضيف لها CollectionPage + ItemList + BreadcrumbList.
- يعيد بناء ItemList في صفحات التصنيف والمنطقة من الكروت الفعلية.
- يحدّث lastmod في sitemap.xml.
آمن يتشغل أكتر من مرة.
"""
import re, json, os, sys, glob, html

root = sys.argv[1] if len(sys.argv) > 1 else "."
os.chdir(root)
DATE = '2026-12-24'
SITE = 'https://tashtawy.github.io'

s = open('index.html', encoding='utf-8').read()
m = re.search(r'^var DATA = (\{.*\});$', s, re.M)
D = json.loads(m.group(1))
byid = {i['id']: i for i in D['items']}


def esc(t):
    return html.escape(t, quote=True)


def cut(t, n):
    if len(t) <= n:
        return t
    t = t[:n]
    if ' ' in t:
        t = t[:t.rfind(' ')]
    return t.rstrip(' ،,-') + '…'


def b_desc(it):
    name, sub, area, addr, phone = it['n'], it['s'], it['ar'], it['a'], it['p']
    mid = ('%s في %s' % (sub, area)) if area else sub
    tail = ('تليفون: %s' % phone) if phone else 'الرقم غير معلن'
    base = '. '.join([name, mid, tail]) + '.'
    d = base
    if addr:
        full = '. '.join([name, mid, 'العنوان: %s' % addr, tail]) + '.'
        if len(full) <= 158:
            d = full
        else:
            avail = 158 - len(base) - len('العنوان: ') - 3
            if avail >= 28:
                d = '. '.join([name, mid, 'العنوان: %s' % cut(addr, avail), tail]) + '.'
    if len(d) > 158:
        d = '. '.join([cut(name, 40), mid, tail]) + '.'
    if len(d) < 80:
        d = d + ' دليل تشتاوي لأنشطة وخدمات أبوتشت.'
    return d


changed = {'b': 0, 'c': 0, 'a': 0, 'sitemap': 0}

# ---------- 1) صفحات الأنشطة ----------
for p in sorted(glob.glob('b/*.html')):
    iid = int(re.search(r'(\d+)\.html$', p).group(1))
    it = byid.get(iid)
    if not it:
        continue
    t = open(p, encoding='utf-8').read()
    o = t
    desc = b_desc(it)
    t = re.sub(r'(<meta name="description" content=")[^"]*(")',
               lambda mm: mm.group(1) + esc(desc) + mm.group(2), t, count=1)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*(")',
               lambda mm: mm.group(1) + esc(desc) + mm.group(2), t, count=1)
    tm = re.search(r'<title>([^<]*)</title>', t)
    if tm and len(tm.group(1)) > 70:
        area = it['ar'] or 'أبوتشت'
        nm = re.sub(r'\s*[\(（][^\)）]*[\)）]\s*', ' ', it['n']).strip()
        nm = re.sub(r'\s{2,}', ' ', nm)
        new = '%s — %s في %s' % (nm, it['s'], area)
        if len(new) > 64:
            new = '%s — %s في %s' % (cut(nm, 34).replace('…', ''), it['s'], area)
        if len(new) > 64:
            new = '%s — %s' % (cut(nm, 40).replace('…', ''), area)
        t = t[:tm.start(1)] + new + t[tm.end(1):]
    if t != o:
        open(p, 'w', encoding='utf-8').write(t)
        changed['b'] += 1

# ---------- 2) صفحات التخصصات السبعة ----------
SPEC = {
    'c/atfal.html':          ('أطباء أطفال في أبوتشت', 'أطباء ومراكز', 'طبيبين ومركزين'),
    'c/nisa-w-tawlid.html':  ('أطباء نساء وتوليد في أبوتشت', 'دكاترة', 'دكتورتين'),
    'c/ezam.html':           ('أطباء عظام في أبوتشت', 'عيادات', 'عيادتين'),
    'c/ash3a.html':          ('مراكز أشعة في أبوتشت', 'مراكز', 'مركزين'),
    'c/ma3amel.html':        ('معامل تحاليل في أبوتشت', 'معامل', 'معملين'),
    'c/makh-w-a3sab.html':   ('أطباء مخ وأعصاب في أبوتشت', 'أطباء', 'طبيبين'),
    'c/hadana.html':         ('حضانات في أبوتشت', 'حضانات', 'حضانتين'),
}


def cards(t):
    seen, out = set(), []
    for x in re.findall(r'href="/b/(\d+)\.html"', t):
        if x not in seen:
            seen.add(x)
            out.append(int(x))
    return out


def itemlist(ids):
    return {
        "@type": "ItemList",
        "numberOfItems": len(ids),
        "itemListElement": [
            {"@type": "ListItem", "position": n + 1,
             "url": "%s/b/%d.html" % (SITE, i),
             "name": byid[i]['n'] if i in byid else str(i)}
            for n, i in enumerate(ids)
        ],
    }


for p, (base, noun3, noun2) in SPEC.items():
    t = open(p, encoding='utf-8').read()
    o = t
    ids = cards(t)
    n = len(ids)
    if n >= 3:
        title = '%s — أرقام %d %s | تشتاوي' % (base, n, noun3)
    elif n == 2:
        title = '%s — أرقام %s | تشتاوي' % (base, noun2)
    else:
        title = '%s — الأرقام والعناوين | تشتاوي' % base
    t = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % esc(title), t, count=1)
    if '"CollectionPage"' not in t:
        dm = re.search(r'<meta name="description" content="([^"]*)"', t)
        desc = dm.group(1) if dm else title
        coll = {
            "@context": "https://schema.org", "@type": "CollectionPage",
            "@id": "%s/%s#collection" % (SITE, p),
            "name": base, "url": "%s/%s" % (SITE, p), "description": desc,
            "inLanguage": "ar",
            "isPartOf": {"@type": "WebSite", "name": "تشتاوي", "url": SITE + "/"},
            "mainEntity": itemlist(ids),
        }
        crumb = {
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "عيادات وأطباء", "item": "%s/c/clinics.html" % SITE},
                {"@type": "ListItem", "position": 3, "name": base},
            ],
        }
        block = ('<script type="application/ld+json">%s</script>\n'
                 '<script type="application/ld+json">%s</script>\n</head>'
                 % (json.dumps(coll, ensure_ascii=False), json.dumps(crumb, ensure_ascii=False)))
        t = t.replace('</head>', block, 1)
    if t != o:
        open(p, 'w', encoding='utf-8').write(t)
        changed['c'] += 1

# ---------- 3) إعادة بناء ItemList في صفحات التصنيف والمنطقة ----------
for p in sorted(glob.glob('c/*.html') + glob.glob('a/*.html')):
    t = open(p, encoding='utf-8').read()
    o = t
    ids = cards(t)
    def fix(mm):
        try:
            obj = json.loads(mm.group(1))
        except Exception:
            return mm.group(0)
        if obj.get('@type') != 'CollectionPage':
            return mm.group(0)
        obj['mainEntity'] = itemlist(ids)
        return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False)
    t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, t, flags=re.S)
    if t != o:
        open(p, 'w', encoding='utf-8').write(t)
        changed['a'] += 1

# ---------- 4) sitemap ----------
sm = open('sitemap.xml', encoding='utf-8').read()
new = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>%s</lastmod>' % DATE, sm)
if new != sm:
    open('sitemap.xml', 'w', encoding='utf-8').write(new)
    changed['sitemap'] = 1

print('changed:', changed)
print('sitemap urls:', sm.count('<loc>'))

# ---------- 5) ملف مفتاح IndexNow (مش صفحة، ملف نصي بس) ----------
KEY = 'a9f4c2e7b1d84530a9f4c2e7b1d84530'
if not os.path.exists(KEY + '.txt'):
    open(KEY + '.txt', 'w', encoding='utf-8').write(KEY + '\n')
    print('wrote indexnow key file')
