# -*- coding: utf-8 -*-
import json, re, sys, glob, os, html

def esc(v): return html.escape(str(v), quote=True)
AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
def ar_num(n): return str(n).translate(AR_DIGITS)

s = open('index.html', encoding='utf-8').read()
j = s.find('{', s.find('var DATA = '))
d = 0; k = j; instr = None; es = False
while k < len(s):
    ch = s[k]
    if instr:
        if es: es = False
        elif ch == '\\': es = True
        elif ch == instr: instr = None
    else:
        if ch in '"\'': instr = ch
        elif ch == '{': d += 1
        elif ch == '}':
            d -= 1
            if d == 0: break
    k += 1
DATA = json.loads(s[j:k+1])
items = DATA['items']
BY = {x['id']: x for x in items}

# ---- row 56: phone only (area stays بخانس per instruction) ----
x56 = BY[56]
if (x56.get('p') or '') == '':
    x56['p'] = '01101536022'
    x56['wa'] = '201101536022'
    print('row 56 phone set')
else:
    print('row 56 already has', x56.get('p'))
new_json = json.dumps(DATA, ensure_ascii=False, separators=(', ', ': '))
open('index.html', 'w', encoding='utf-8').write(s[:j] + new_json + s[k+1:])

# ---- rebuild b/56 page ----
TPL = open('b/112.html', encoding='utf-8').read()
STRIP = ('<p class="sx-needline" style="margin:6px 0 0;font-size:12.5px;color:#5b6b63">'
         'محتاج حاجة تانية؟ '
         '<a href="/ehktiyaj.html" style="color:#0f5c43;font-weight:700;text-decoration:none">اختار الحاجة اللي محتاجها</a>'
         ' · '
         '<a href="/mawaid.html" style="color:#0f5c43;font-weight:700;text-decoration:none">شوف المواعيد المعلنة</a></p>')
CAT_PAGE = {'متاجر': '/c/stores.html', 'خدمات': '/c/services.html', 'عيادات وأطباء': '/c/clinics.html',
            'صيدليات': '/c/pharmacies.html', 'مطاعم وكافيهات': '/c/restaurants.html',
            'تعليم وتدريب': '/c/education.html', 'مكاتب محامين': '/c/lawyers.html',
            'مكاتب وشركات': '/c/companies.html', 'مصالح حكومية وخدمات عامة': '/c/government.html',
            'سيارات وخدماتها': '/c/cars.html', 'عقارات': '/c/realestate.html',
            'مواد بناء وعدد': '/c/building-materials.html', 'رياضة ولياقة': '/c/sports.html',
            'خدمات عامة': '/c/public-services.html', 'خدمات حكومية': '/c/gov-services.html'}
def make_bpage(x):
    name, sub, area = x['n'], x['s'], x['ar']
    phone = x.get('p') or ''
    title = '%s — %s في أبوتشت | تشتاوي' % (name, sub)
    desc = '%s. %s. %s.' % (name, sub, ('الرقم ' + phone) if phone else 'الرقم غير معلن')
    url = 'https://tashtawy.github.io/b/%d.html' % x['id']
    t = TPL
    t = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % esc(title), t, count=1)
    t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), t, count=1)
    t = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, t, count=1)
    t = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(title), t, count=1)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, t, count=1)
    facts = [('التصنيف', '%s — %s' % (x['c'], sub)), ('المنطقة', area), ('العنوان', x.get('a') or 'غير معلن'),
             ('التليفون', phone or 'غير معلن'), ('المواعيد', x.get('h') or 'غير معلن')]
    facts_html = ''.join('<div><span>%s</span><b>%s</b></div>' % (esc(kk), esc(vv)) for kk, vv in facts)
    src_html = '<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (esc(x.get('src') or '#'), esc(x.get('sn') or 'المصدر'))
    map_html = 'https://www.google.com/maps/search/?api=1&query=' + esc((name + ' أبو تشت قنا').replace(' ', '+'))
    others = [o for o in items if o['c'] == x['c'] and o['id'] != x['id']]
    rel = ''.join('<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s</span>%s</a>' % (
        o['id'], esc(o['n']), esc(o['s']), ('<i>%s</i>' % esc(o['p'])) if o.get('p') else '<span style="color:#8a978f">الرقم غير معلن</span>')
        for o in others[:3])
    acts = ''
    if phone:
        acts += '<a class="sx-call" href="tel:%s">اتصل %s</a>' % (esc(phone), esc(phone))
    acts += '<a class="sx-map" href="%s" rel="nofollow noopener" target="_blank">افتح على خرائط جوجل</a><a href="/#/b/%d">افتح في الدليل</a>' % (map_html, x['id'])
    main = ('<main class="sx-card">\n'
            '<nav class="sx-crumbs" aria-label="مسار التصفح"><a href="/">الرئيسية</a> ‹ <a href="%s">%s</a></nav>\n'
            '<h1>%s</h1>\n<p class="sx-sub">%s</p>\n'
            '<p class="sx-intro">%s</p>\n'
            '<div class="sx-acts">%s</div>\n' + STRIP + '\n'
            '<div class="facts">%s<div><span>المصدر</span><b>%s</b></div></div>\n'
            '<section class="sx-sec"><h2>أنشطة تانية في أبوتشت</h2>%s</section>\n'
            '</main>') % (CAT_PAGE.get(x['c'], '/c/stores.html'), esc(x['c']), esc(name), (esc(sub) if not (area or '').strip() else '%s · %s' % (esc(sub), esc(area))), esc(x.get('d') or desc),
                          acts, facts_html, src_html, rel)
    t = re.sub(r'<main class="sx-card">.*?</main>', main, t, flags=re.S)
    open('b/%d.html' % x['id'], 'w', encoding='utf-8').write(t)
make_bpage(x56)
print('b/56 rebuilt')
for x in items:
    if not (x.get('ar') or '').strip():
        make_bpage(x)
        print('b/%d rebuilt (no area)' % x['id'])

# ---- category pages: rows, counts, chips from DATA ----
AREAPATH = {}
for f in glob.glob('a/*.html'):
    h = re.search(r'<h1>أنشطة وخدمات ([^<]*)</h1>', open(f, encoding='utf-8').read())
    if h: AREAPATH[h.group(1).strip()] = 'https://tashtawy.github.io/' + f

def row_html(x):
    phone = x.get('p') or ''
    area = (x.get('ar') or '').strip()
    label = esc(x['s']) if not area else '%s · %s' % (esc(x['s']), esc(area))
    tail = ('<i>%s</i>' % esc(phone)) if phone else '<span style="color:#8a978f">الرقم غير معلن</span>'
    return '<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s</span>%s</a>' % (
        x['id'], esc(x['n']), label, tail)

ROW_RE = re.compile(r'<a class="sx-item" href="/b/(\d+)\.html">.*?</a>', re.S)
pages = 0
for f in sorted(glob.glob('c/*.html')):
    t = open(f, encoding='utf-8').read()
    ids = [int(m.group(1)) for m in ROW_RE.finditer(t)]
    ids_u = []
    for i in ids:
        if i not in ids_u: ids_u.append(i)
    if not ids_u:
        print(' !! no rows', f); continue
    # replace each row in place with fresh data
    def sub_row(m):
        i = int(m.group(1))
        return row_html(BY[i]) if i in BY else m.group(0)
    t = ROW_RE.sub(sub_row, t)
    n = len(ids_u)
    # counts: all three number styles used on these pages
    t = re.sub(r'(<p class="sx-sub">)([٠-٩]+|\d+)(\s)', lambda m: m.group(1) + ar_num(n) + m.group(3), t, count=1)
    t = re.sub(r'"numberOfItems": \d+', '"numberOfItems": %d' % n, t, count=1)
    # JSON-LD item list
    m = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "CollectionPage".*?)</script>', t, re.S)
    if m:
        obj = json.loads(m.group(1))
        els = []
        for pos, i in enumerate(ids_u, 1):
            if i not in BY: continue
            els.append({'@type': 'ListItem', 'position': pos,
                        'url': 'https://tashtawy.github.io/b/%d.html' % i, 'name': BY[i]['n']})
        obj.setdefault('mainEntity', {})['itemListElement'] = els
        obj['mainEntity']['numberOfItems'] = len(els)
        t = t[:m.start(1)] + json.dumps(obj, ensure_ascii=False, separators=(', ', ': ')) + t[m.end(1):]
    # area chips
    mem_areas = {}
    for i in ids_u:
        a = (BY[i].get('ar') or '').strip() if i in BY else ''
        mem_areas[a] = mem_areas.get(a, 0) + 1
    def fix_ul(mm):
        block = mm.group(0)
        if '/a/' not in block: return block
        lis = re.findall(r'<li><a href="(https://tashtawy\.github\.io/a/[^"]*)">([^<]*)</a>\s*<em>\((\d+)\)</em></li>', block)
        if not lis: return block
        out = []; seen = set()
        for href, name, cnt in lis:
            nm2 = html.unescape(name).strip()
            if nm2 not in mem_areas: continue
            seen.add(nm2)
            out.append('<li><a href="%s">%s</a> <em>(%d)</em></li>' % (href, name, mem_areas[nm2]))
        for a, cnt in mem_areas.items():
            if a in seen: continue
            href = AREAPATH.get(a)
            if href: out.append('<li><a href="%s">%s</a> <em>(%d)</em></li>' % (href, esc(a), cnt))
        head = block[:block.find('<li>')]
        tail = block[block.rfind('</li>') + 5:]
        return head + ''.join(out) + tail
    t = re.sub(r'<ul class="sx-list">.*?</ul>', fix_ul, t, flags=re.S)
    open(f, 'w', encoding='utf-8').write(t)
    pages += 1
print('category pages processed', pages)

# ---------------- ASSERTIONS ----------------
errs = []
for f in sorted(glob.glob('c/*.html')):
    t = open(f, encoding='utf-8').read()
    ids = [int(m.group(1)) for m in ROW_RE.finditer(t)]
    for m2 in ROW_RE.finditer(t):
        i = int(m2.group(1)); x = BY.get(i)
        if not x: errs.append('%s row b/%d not in DATA' % (f, i)); continue
        blk = m2.group(0)
        nm = re.search(r'<b>(.*?)</b>', blk, re.S); sp = re.search(r'<span>(.*?)</span>', blk, re.S)
        ph = re.search(r'<i>(.*?)</i>', blk, re.S)
        got_name = html.unescape(nm.group(1)).strip() if nm else None
        got_phone = html.unescape(ph.group(1)).strip() if ph else ''
        got_area = None
        if sp:
            parts = [p.strip() for p in html.unescape(sp.group(1)).split('·')]
            got_area = parts[1] if len(parts) > 1 else ''
        if got_name != x['n']: errs.append('%s b/%d name mismatch' % (f, i))
        if got_area != (x.get('ar') or ''): errs.append('%s b/%d area %r != %r' % (f, i, got_area, x.get('ar')))
        if got_phone != (x.get('p') or ''): errs.append('%s b/%d phone %r != %r' % (f, i, got_phone, x.get('p')))
    m = re.search(r'<p class="sx-sub">([٠-٩]+|\d+)\s', t)
    if not m: errs.append('%s no count line' % f)
    else:
        v = int(m.group(1).translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')))
        if v != len(ids): errs.append('%s count %d != %d rows' % (f, v, len(ids)))
    m = re.search(r'"numberOfItems": (\d+)', t)
    if m and int(m.group(1)) != len(ids): errs.append('%s numberOfItems %s != %d' % (f, m.group(1), len(ids)))
    mem_areas = {}
    for i in ids:
        a = (BY[i].get('ar') or '').strip() if i in BY else ''
        mem_areas[a] = mem_areas.get(a, 0) + 1
    for href, name, cnt in re.findall(r'<li><a href="(https://tashtawy\.github\.io/a/[^"]*)">([^<]*)</a>\s*<em>\((\d+)\)</em></li>', t):
        nm2 = html.unescape(name).strip()
        if mem_areas.get(nm2, 0) != int(cnt):
            errs.append('%s area chip %s %s != %d' % (f, nm2, cnt, mem_areas.get(nm2, 0)))
# global
t56 = open('b/56.html', encoding='utf-8').read()
if '01101536022' not in t56: errs.append('b/56 missing the new phone')
if 'بخانس' not in t56: errs.append('b/56 area changed unexpectedly')
sm = open('sitemap.xml', encoding='utf-8').read()
if sm.count('<loc>') != 186: errs.append('sitemap locs != 186')
b_live = [f for f in glob.glob('b/*.html') if 'http-equiv="refresh"' not in open(f, encoding='utf-8').read(4000)]
if len(b_live) != len(items): errs.append('b live %d != DATA %d' % (len(b_live), len(items)))
if errs:
    print('BUILD FAILED'); [print(' -', e) for e in errs[:25]]; sys.exit(1)
print('CATEGORY PAGES OK: %d pages, %d activities, all row fields match DATA' % (pages, len(items)))
