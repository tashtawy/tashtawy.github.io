# -*- coding: utf-8 -*-
import json, re, html

def esc(s): return html.escape(str(s), quote=True)

idx = open('index.html', encoding='utf-8').read()
j = idx.find('[', idx.find('var DATA'))
depth = 0; k = j; instr = None; escd = False
while k < len(idx):
    ch = idx[k]
    if instr:
        if escd: escd = False
        elif ch == '\\': escd = True
        elif ch == instr: instr = None
    else:
        if ch in '"\'': instr = ch
        elif ch == '[': depth += 1
        elif ch == ']':
            depth -= 1
            if depth == 0: break
    k += 1
DATA = json.loads(idx[j:k+1])
BY = {x['id']: x for x in DATA}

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
 89: ('مواد بناء وعدد', 'دهانات'),
 9: ('مواد بناء وعدد', 'دهانات'),
}
OLD = {i: (BY[i]['c'], BY[i].get('s')) for i in RECAT}

PAGES = [
 dict(slug='ceramics', final='c/ceramics.html', name='سيراميك وتشطيبات',
      ids=[75, 68, 9],
      intro='محلات السيراميك والبورسلين والدهانات والنجف اللي بتخدم تشطيب البيت في مركز أبوتشت. الاسم والعنوان والرقم من مصادر معلنة، والناقص مكتوب إنه غير معلن.'),
 dict(slug='mobile', final='c/mobile.html', name='موبايلات وإكسسوارات',
      ids=[36, 39, 40, 41],
      intro='محلات الموبايلات وإكسسواراتها في مركز أبوتشت: بيع أجهزة وصيانة وإكسسوارات. الأرقام والعناوين المعلنة، والمصدر مذكور لكل نشاط.'),
 dict(slug='poultry-fish', final='c/poultry-fish.html', name='فراخ بلدي وأسماك',
      ids=[74, 84],
      intro='فراخ بلدي وأسماك نيل طازة في مركز أبوتشت، من مصادر معلنة. المواعيد مش معلنة، فاتصل قبل ما تروح.'),
]

base = open('c/building-materials.html', encoding='utf-8').read()
BANNER = ('<div style="background:#fff3cd;border:1px solid #ffe08a;color:#7a5b00;padding:10px 12px;'
          'border-radius:10px;margin:0 0 12px;font-weight:700">نسخة تجريبية للمراجعة — مش منشورة على الموقع</div>')

def item_html(x):
    sub = RECAT.get(x['id'], (x['c'], x.get('s')))[1]
    ph = x.get('p') or ''
    phone = '<i>%s</i>' % esc(ph) if ph else '<span style="color:#8a978f">الرقم غير معلن</span>'
    return ('<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s · %s</span>%s</a>'
            % (x['id'], esc(x['n']), esc(sub), esc(x.get('ar') or ''), phone))

def build_page(p):
    items = [BY[i] for i in p['ids']]
    n = len(items)
    cw = 'نشاطين' if n == 2 else ('%d أنشطة' % n)
    suf = 'بأرقامهم' if n == 2 else 'بأرقامها'
    title = '%s في أبوتشت — %s %s | تشتاوي' % (p['name'], cw, suf)
    desc = '%s في أبوتشت، مركز أبوتشت (قنا): %s مسجل في دليل تشتاوي. العناوين والأرقام المعلنة، والمصدر مذكور لكل نشاط.' % (p['name'], cw)
    url = 'https://tashtawy.github.io/' + p['final']
    s = base
    s = s.replace('<title>مواد بناء وعدد في أبوتشت — 2 مواد بناء وعدد بأرقامها | تشتاوي</title>', '<title>%s</title>' % esc(title))
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), s, count=1)
    s = s.replace('<meta name="robots" content="index,follow,max-image-preview:large">',
                  '<meta name="robots" content="noindex,nofollow">', 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % esc(url), s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(title), s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % esc(url), s, count=1)
    s = re.sub(r'"name": "مواد بناء وعدد في أبوتشت"', '"name": "%s"' % p['name'], s)
    s = re.sub(r'"url": "https://tashtawy.github.io/c/building-materials.html"', '"url": "%s"' % url, s)
    s = re.sub(r'"@id": "https://tashtawy.github.io/c/building-materials.html#collection"',
               '"@id": "%s#collection"' % url, s)
    s = re.sub(r'"description": "[^"]*"', '"description": "%s"' % desc.replace('"', ''), s, count=1)
    s = re.sub(r'"numberOfItems": \d+', '"numberOfItems": %d' % n, s)
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"BreadcrumbList".*?</script>',
               '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"الرئيسية","item":"https://tashtawy.github.io/"},{"@type":"ListItem","position":2,"name":"%s"}]}</script>' % p['name'], s, flags=re.S)
    main = ('<main class="sx-card">\n%s<h1>%s في أبوتشت</h1>\n<p class="sx-sub">%d نشاط مسجل · مركز أبوتشت، قنا</p>\n'
            '<p class="sx-intro">%s</p>\n<section class="sx-sec"><h2>القائمة</h2>\n%s\n</section>\n'
            '<section class="sx-sec"><h2>المناطق</h2><ul class="sx-list">\n%s\n</ul></section>\n</main>') % (
        BANNER, p['name'], n, p['intro'], '\n'.join(item_html(x) for x in items),
        '\n'.join('<li>%s <em>(%d)</em></li>' % (esc(a), sum(1 for x in items if (x.get('ar') or '') == a))
                  for a in sorted({x.get('ar') or '' for x in items})))
    s = s.replace('<strong>مواد بناء وعدد</strong>', '<strong>%s</strong>' % p['name'])
    s = re.sub(r'<main class="sx-card">.*?</main>', main, s, flags=re.S)
    open('preview-%s.html' % p['slug'], 'w', encoding='utf-8').write(s)
    return p['slug'], n

for p in PAGES:
    print('built', build_page(p))

# change-review page
rows = []
for i in sorted(RECAT):
    oc, os_ = OLD[i]
    nc, ns = RECAT[i]
    page = ''
    for p in PAGES:
        if i in p['ids']: page = p['name']
    if i == 89: page = 'سيراميك وتشطيبات (مدموج مع 9)'
    rows.append('<tr><td>%d</td><td>%s</td><td>%s / %s</td><td>%s / %s</td><td>%s</td></tr>'
                % (i, esc(BY[i]['n']), esc(oc), esc(os_), esc(nc), esc(ns), esc(page or '—')))
from collections import Counter
cnt = Counter()
for x in DATA:
    c = RECAT.get(x['id'], (x['c'], x.get('s')))[0]
    cnt[c] += 1
cnt_rows = ''.join('<li>%s: <b>%d</b></li>' % (esc(k), v) for k, v in cnt.most_common(6))
rev = '''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>مراجعة إعادة التصنيف — تشتاوي</title><link rel="stylesheet" href="/assets/dir.css">
<style>table{width:100%%;border-collapse:collapse;font-size:13px}td,th{border-bottom:1px solid #e6ece8;padding:6px;text-align:right}th{background:#f5f8f6}</style>
</head><body><div class="app"><main class="sx-card">
%s<h1>مراجعة إعادة التصنيف</h1>
<p class="sx-intro">الصفوف اللي كانت «متاجر متنوعة» وإيه اللي بقيت عليه. العدادات محسوبة من الـDATA بعد التعديل.</p>
<table><thead><tr><th>id</th><th>الاسم</th><th>قبل</th><th>بعد</th><th>الصفحة</th></tr></thead><tbody>%s</tbody></table>
<h2>العدادات بعد التعديل</h2><ul>%s</ul>
<p class="sx-intro">الصفحات الجديدة: <a href="/preview-ceramics.html">سيراميك وتشطيبات</a> · <a href="/preview-mobile.html">موبايلات وإكسسوارات</a> · <a href="/preview-poultry-fish.html">فراخ بلدي وأسماك</a></p>
</main></div></body></html>''' % (BANNER, '\n'.join(rows), cnt_rows)
open('preview-recat.html', 'w', encoding='utf-8').write(rev)
print('built recat', len(rows))
