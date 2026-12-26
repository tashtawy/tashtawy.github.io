# -*- coding: utf-8 -*-
import json, re, os, html

def esc(s): return html.escape(str(s), quote=True)

RECAT = {
 40: ('متاجر', 'موبايلات وإكسسوارات'),
 41: ('متاجر', 'موبايلات وإكسسوارات'),
 68: ('متاجر', 'نجف وإضاءة'),
 70: ('متاجر', 'منظفات ومبيدات'),
 71: ('متاجر', 'أدوات منزلية'),
 72: ('متاجر', 'ملابس وأحذية'),
 73: ('متاجر', 'أجهزة كهربائية'),
 74: ('متاجر', 'فراخ بلدي'),
 75: ('متاجر', 'سيراميك'),
 83: ('سيارات وخدماتها', 'قطع غيار سيارات'),
 84: ('متاجر', 'أسماك'),
 9:  ('مواد بناء وعدد', 'دهانات'),
}
MERGE = 89  # duplicate of 9

idx = open('index.html', encoding='utf-8').read()
start = idx.find('var DATA = ')
j = idx.find('{', start)
depth = 0; k = j; instr = None; escd = False
while k < len(idx):
    ch = idx[k]
    if instr:
        if escd: escd = False
        elif ch == '\\': escd = True
        elif ch == instr: instr = None
    else:
        if ch in '"\'': instr = ch
        elif ch == '{': depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0: break
    k += 1
DATA = json.loads(idx[j:k+1])
items = DATA['items']
OLD = {x['id']: (x['c'], x.get('s')) for x in items}

for x in items:
    if x['id'] in RECAT:
        x['c'], x['s'] = RECAT[x['id']]
items = [x for x in items if x['id'] != MERGE]
DATA['items'] = items
newjson = json.dumps(DATA, ensure_ascii=False)
idx2 = idx[:j] + newjson + idx[k+1:]

def recount(cat):
    return sum(1 for x in items if x['c'] == cat)

# home page chips
for cat, old in (('متاجر', 26), ('سيارات وخدماتها', 4), ('مواد بناء وعدد', 2)):
    idx2 = idx2.replace('%s (%d)' % (cat, old), '%s (%d)' % (cat, recount(cat)))
open('index.html', 'w', encoding='utf-8').write(idx2)
print('index ok; counts', {c: recount(c) for c in ('متاجر', 'سيارات وخدماتها', 'مواد بناء وعدد')}, 'items', len(items))

# b pages
byid = {x['id']: x for x in items}
for i, (nc, ns) in RECAT.items():
    if i not in byid: continue
    p = 'b/%d.html' % i
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8').read()
    oc, os_ = OLD[i]
    area = byid[i].get('ar') or ''
    s = s.replace('<p class="sx-sub">%s · %s</p>' % (os_, area), '<p class="sx-sub">%s · %s</p>' % (ns, area))
    s = s.replace('— %s في %s،' % (os_, area), '— %s في %s،' % (ns, area))
    s = s.replace('<span>التصنيف</span><b>%s — %s</b>' % (oc, os_), '<span>التصنيف</span><b>%s — %s</b>' % (nc, ns))
    def head_fix(m):
        return m.group(0).replace(os_, ns)
    s = re.sub(r'<(?:title|meta)[^>]*>[^<]*</title>|<meta[^>]*>', head_fix, s)
    s = re.sub(r'<(?:title|meta)[^>]*>', head_fix, s)
    open(p, 'w', encoding='utf-8').write(s)
print('b pages done')

# /b/89.html -> redirect
open('b/89.html', 'w', encoding='utf-8').write('''<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>تم نقل الصفحة — تشتاوي</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://tashtawy.github.io/b/9.html">
<meta http-equiv="refresh" content="0; url=/b/9.html">
<script>location.replace('/b/9.html');</script>
</head><body><p>الصفحة دي اتدمجت مع <a href="/b/9.html">صفحة معرض جي إل سي للدهانات</a>.</p></body></html>
''')
print('89 redirect written')

def rows_for(cat):
    out = []
    for x in sorted([y for y in items if y['c'] == cat], key=lambda y: y['n']):
        ph = x.get('p') or ''
        phone = '<i>%s</i>' % esc(ph) if ph else '<span style="color:#8a978f">الرقم غير معلن</span>'
        out.append('<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s · %s</span>%s</a>'
                   % (x['id'], esc(x['n']), esc(x.get('s') or ''), esc(x.get('ar') or ''), phone))
    return '\n'.join(out)

def types_for(cat):
    return '، '.join(sorted({(x.get('s') or '') for x in items if x['c'] == cat}))

def rebuild(path, cat, extra_links=''):
    s = open(path, encoding='utf-8').read()
    n = recount(cat)
    s = re.sub(r'<p class="sx-sub">\d+ نشاط مسجل', '<p class="sx-sub">%d نشاط مسجل' % n, s, count=1)
    s = re.sub(r'الأنواع المسجلة: [^<]*\.', 'الأنواع المسجلة: %s.' % types_for(cat), s, count=1)
    s = re.sub(r'<section class="sx-sec"><h2>القائمة</h2>.*?</section>',
               '<section class="sx-sec"><h2>القائمة</h2>\n%s\n</section>' % rows_for(cat), s, count=1, flags=re.S)
    s = s.replace('<title>%s في أبوتشت — %d %s' % (cat, 0, ''), s[:0])  # no-op guard
    if extra_links and extra_links not in s:
        s = s.replace('<section class="sx-sec"><h2>المناطق</h2>',
                      '%s\n<section class="sx-sec"><h2>المناطق</h2>' % extra_links, 1)
    open(path, 'w', encoding='utf-8').write(s)
    print('rebuilt', path, n)

LINKS = ('<section class="sx-sec"><h2>أقسام متخصصة</h2><ul class="sx-list">'
         '<li><a href="/c/ceramics.html">سيراميك وتشطيبات</a></li>'
         '<li><a href="/c/mobile.html">موبايلات وإكسسوارات</a></li>'
         '<li><a href="/c/poultry-fish.html">فراخ بلدي وأسماك</a></li></ul></section>')
rebuild('c/stores.html', 'متاجر', LINKS)
rebuild('c/cars.html', 'سيارات وخدماتها')
rebuild('c/building-materials.html', 'مواد بناء وعدد')

# new specialty pages from template
base = open('c/building-materials.html', encoding='utf-8').read()
PAGES = [
 dict(slug='ceramics', name='سيراميك وتشطيبات', ids=[75, 68, 9],
      intro='محلات السيراميك والبورسلين والدهانات والنجف اللي بتخدم تشطيب البيت في مركز أبوتشت. الاسم والعنوان والرقم من مصادر معلنة، والناقص مكتوب إنه غير معلن.'),
 dict(slug='mobile', name='موبايلات وإكسسوارات', ids=[36, 39, 40, 41],
      intro='محلات الموبايلات وإكسسواراتها في مركز أبوتشت: بيع أجهزة وصيانة وإكسسوارات. الأرقام والعناوين المعلنة، والمصدر مذكور لكل نشاط.'),
 dict(slug='poultry-fish', name='فراخ بلدي وأسماك', ids=[74, 84],
      intro='فراخ بلدي وأسماك نيل طازة في مركز أبوتشت، من مصادر معلنة. المواعيد مش معلنة، فاتصل قبل ما تروح.'),
]
for p in PAGES:
    its = [byid[i] for i in p['ids']]
    n = len(its)
    cw = 'نشاطين' if n == 2 else '%d أنشطة' % n
    suf = 'بأرقامهم' if n == 2 else 'بأرقامها'
    title = '%s في أبوتشت — %s %s | تشتاوي' % (p['name'], cw, suf)
    desc = '%s في أبوتشت، مركز أبوتشت (قنا): %s مسجل في دليل تشتاوي. العناوين والأرقام المعلنة، والمصدر مذكور لكل نشاط.' % (p['name'], cw)
    url = 'https://tashtawy.github.io/c/%s.html' % p['slug']
    s = base
    s = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % esc(title), s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % esc(url), s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(title), s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % esc(url), s, count=1)
    s = s.replace('"name": "مواد بناء وعدد في أبوتشت"', '"name": "%s في أبوتشت"' % p['name'])
    s = s.replace('"url": "https://tashtawy.github.io/c/building-materials.html"', '"url": "%s"' % url)
    s = s.replace('"@id": "https://tashtawy.github.io/c/building-materials.html#collection"', '"@id": "%s#collection"' % url)
    s = re.sub(r'"numberOfItems": \d+', '"numberOfItems": %d' % n, s)
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"BreadcrumbList".*?</script>',
               '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"الرئيسية","item":"https://tashtawy.github.io/"},{"@type":"ListItem","position":2,"name":"%s"}]}</script>' % p['name'], s, flags=re.S)
    s = s.replace('<strong>مواد بناء وعدد</strong>', '<strong>%s</strong>' % p['name'])
    rows = []
    for x in its:
        ph = x.get('p') or ''
        phone = '<i>%s</i>' % esc(ph) if ph else '<span style="color:#8a978f">الرقم غير معلن</span>'
        rows.append('<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s · %s</span>%s</a>'
                    % (x['id'], esc(x['n']), esc(x.get('s') or ''), esc(x.get('ar') or ''), phone))
    main = ('<main class="sx-card">\n<h1>%s في أبوتشت</h1>\n<p class="sx-sub">%d نشاط مسجل · مركز أبوتشت، قنا</p>\n'
            '<p class="sx-intro">%s</p>\n<section class="sx-sec"><h2>القائمة</h2>\n%s\n</section>\n'
            '<section class="sx-sec"><h2>المناطق</h2><ul class="sx-list">\n%s\n</ul></section>\n</main>') % (
        p['name'], n, p['intro'], '\n'.join(rows),
        '\n'.join('<li>%s <em>(%d)</em></li>' % (esc(a), sum(1 for x in its if (x.get('ar') or '') == a))
                  for a in sorted({x.get('ar') or '' for x in its})))
    s = re.sub(r'<main class="sx-card">.*?</main>', main, s, flags=re.S)
    open('c/%s.html' % p['slug'], 'w', encoding='utf-8').write(s)
    print('page', p['slug'], n)


# total count on home page
idx3 = open('index.html', encoding='utf-8').read()
idx3 = idx3.replace('129 نشاط', '%d نشاط' % len(items))
open('index.html', 'w', encoding='utf-8').write(idx3)
print('total count fixed ->', len(items))

# stale sub labels in related lists across pages
import glob
fixed = 0
for i, (nc, ns) in RECAT.items():
    oc, os_ = OLD[i]
    pat = re.compile(r'(/b/%d\.html\"><b>[^<]*</b><span>)%s( ·|</span>)' % (i, re.escape(os_)))
    for f in glob.glob('b/*.html') + glob.glob('a/*.html') + glob.glob('c/*.html'):
        t = open(f, encoding='utf-8').read()
        t2 = pat.sub(lambda m: m.group(1) + ns + m.group(2), t)
        if t2 != t:
            open(f, 'w', encoding='utf-8').write(t2); fixed += 1
print('related labels fixed in', fixed, 'files')
for i, (nc, ns) in RECAT.items():
    oc, os_ = OLD[i]
    if nc == oc: continue
    for f in glob.glob('b/*.html'):
        t = open(f, encoding='utf-8').read()
        t2 = t.replace('href="/c/stores.html"', 'href="/c/cars.html"').replace('كل متاجر في أبوتشت', 'كل سيارات وخدماتها في أبوتشت')
        if t2 != t: open(f, 'w', encoding='utf-8').write(t2)
print('category links fixed')

# sitemap
sm = open('sitemap.xml', encoding='utf-8').read()
add = ''.join('  <url><loc>https://tashtawy.github.io/c/%s.html</loc><lastmod>2026-12-26</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>\n' % p['slug'] for p in PAGES)
if 'c/ceramics.html' not in sm:
    sm = sm.replace('</urlset>', add + '</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print('sitemap locs', sm.count('<loc>'))

# cleanup previews
for f in ('preview-ceramics.html', 'preview-mobile.html', 'preview-poultry-fish.html', 'preview-recat.html'):
    if os.path.exists(f):
        os.remove(f); print('removed', f)
