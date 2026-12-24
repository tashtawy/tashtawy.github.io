#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تصليح فهرس الرئيسية: نسخة واحدة بس مبنية من DATA، وتصحيح العدادات.

الاستخدام:
  python3 home.py .            # يطبّق التصليح على index.html ويشيل نسخة المعاينة
  python3 home.py . preview    # يكتب نسخة معاينة في preview-home.html بس (index.html مايتلمسش)

آمن يتشغل أكتر من مرة.
"""
import re, json, os, sys, html
from collections import Counter, OrderedDict

root = sys.argv[1] if len(sys.argv) > 1 else "."
mode = sys.argv[2] if len(sys.argv) > 2 else "apply"
os.chdir(root)

src = open('index.html', encoding='utf-8').read()
m = re.search(r'^var DATA = (\{.*\});$', src, re.M)
D = json.loads(m.group(1))
items = D['items']

def esc(t):
    return html.escape(t, quote=True)

cat_slug, area_slug = {}, {}
for mm in re.finditer(r'<a href="/c/([a-z0-9\-]+)\.html">([^<]*)</a>', src):
    cat_slug.setdefault(re.sub(r'\s*\(\d+\)\s*$', '', mm.group(2)).strip(), mm.group(1))
for mm in re.finditer(r'<a href="/a/([a-z0-9\-]+)\.html">([^<]*)</a>', src):
    area_slug.setdefault(re.sub(r'\s*\(\d+\)\s*$', '', mm.group(2)).strip(), mm.group(1))

cats = Counter(i['c'] for i in items)
areas = Counter(i['ar'] for i in items if i['ar'])

def chips(counter, slugmap, prefix):
    out = []
    for name, n in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0])):
        slug = slugmap.get(name)
        if slug:
            out.append('<li><a href="/%s/%s.html">%s (%d)</a></li>' % (prefix, slug, esc(name), n))
        else:
            out.append('<li>%s (%d)</li>' % (esc(name), n))
    return '<ul class="sx-chips">\n' + '\n'.join(out) + '\n</ul>'

bycat = OrderedDict()
for i in sorted(items, key=lambda x: x['id']):
    bycat.setdefault(i['c'], []).append(i)

det = []
for name, n in sorted(cats.items(), key=lambda kv: (-kv[1], kv[0])):
    lis = []
    for it in bycat[name]:
        line = '<li><a href="/b/%d.html">%s</a>' % (it['id'], esc(it['n']))
        if it['ar']:
            line += ' — <span style="color:#6b7d73">%s</span>' % esc(it['ar'])
        line += '</li>'
        lis.append(line)
    det.append('<details class="sx-details"><summary>%s (%d)</summary><ul>\n%s\n</ul></details>'
               % (esc(name), n, '\n'.join(lis)))

n_items, n_cats, n_areas = len(items), len(cats), len(areas)

section = ('<section class="sx-index" aria-label="فهرس الأنشطة">\n'
           '<h2>فهرس الأنشطة والخدمات</h2>\n'
           '<p>كل الأنشطة المسجلة، مقسمة بالتصنيف والمنطقة، وكل نشاط له صفحة فيها عنوانه ورقمه ومصدره.</p>\n'
           '<h3>حسب التصنيف</h3>' + chips(cats, cat_slug, 'c') + '\n'
           '<h3>حسب المنطقة</h3>' + chips(areas, area_slug, 'a') + '\n'
           '<h3>كل الأنشطة (%d)</h3>\n' % n_items + '\n'.join(det) + '\n</section>')

s = src
ranges = []
pos = 0
while True:
    a = s.find('<section class="sx-index"', pos)
    if a < 0:
        break
    b = s.index('</section>', a) + len('</section>')
    ranges.append((a, b))
    pos = b
assert ranges, 'no sx-index section found'
# أول قسم = الجديد، والباقي بيتشال
out = []
prev = 0
for k, (a, b) in enumerate(ranges):
    out.append(s[prev:a])
    if k == 0:
        out.append(section)
    prev = b
out.append(s[prev:])
s = ''.join(out)

# العدادات النصية (regex، عشان تتصلح لو اتشغلت تاني)
s = re.sub(r'<p class="file-fact">[^<]*</p>',
           '<p class="file-fact">%d نشاط · %d تصنيف · %d منطقة</p>' % (n_items, n_cats, n_areas), s, count=1)
s = re.sub(r'(<p class="file-intro">[^<]*?)\d+ نشاط في \d+ تصنيف',
           lambda mm: mm.group(1) + '%d نشاط في %d تصنيف' % (n_items, n_cats), s, count=1)
AR = '٠١٢٣٤٥٦٧٨٩'
def ar(n):
    return ''.join(AR[int(d)] for d in str(n))
s = re.sub(r'(<meta name="description" content="[^"]*?)[٠-٩]+ نشاط وخدمة في [٠-٩]+ تصنيف',
           lambda mm: mm.group(1) + '%s نشاط وخدمة في %s تصنيف' % (ar(n_items), ar(n_cats)), s, count=1)
s = re.sub(r'(<meta property="og:description" content="[^"]*?)[٠-٩]+ نشاط وخدمة في [٠-٩]+ تصنيف',
           lambda mm: mm.group(1) + '%s نشاط وخدمة في %s تصنيف' % (ar(n_items), ar(n_cats)), s, count=1)

# شرائح الفلتر وقائمة المناطق (كانت أرقامها قديمة)
chip_html = ['<button type="button" class="tw-chip is-on" data-cat="">الكل (%d)</button>' % n_items]
for name, n in sorted(cats.items(), key=lambda kv: (-kv[1], kv[0])):
    chip_html.append('<button type="button" class="tw-chip" data-cat="%s">%s (%d)</button>' % (esc(name), esc(name), n))
s = re.sub(r'(<div class="tw-chips" id="chips">).*?(</div>)',
           lambda mm: mm.group(1) + ''.join(chip_html) + mm.group(2), s, count=1, flags=re.S)

opt_html = ['<option value="">كل المناطق</option>']
for name, n in sorted(areas.items(), key=lambda kv: (-kv[1], kv[0])):
    opt_html.append('<option value="%s">%s (%d)</option>' % (esc(name), esc(name), n))
s = re.sub(r'(<select class="tw-select" id="area" aria-label="المنطقة">).*?(</select>)',
           lambda mm: mm.group(1) + ''.join(opt_html) + mm.group(2), s, count=1, flags=re.S)

if mode == 'preview':
    prev_html = s.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
    open('preview-home.html', 'w', encoding='utf-8').write(prev_html)
    print('wrote preview-home.html', len(prev_html), 'bytes')
else:
    open('index.html', 'w', encoding='utf-8').write(s)
    if os.path.exists('preview-home.html'):
        os.remove('preview-home.html')
    print('index.html updated', len(s), 'bytes')

t = open('preview-home.html' if mode == 'preview' else 'index.html', encoding='utf-8').read()
ids = re.findall(r'href="/b/(\d+)\.html"', t)
print('sx-index sections:', t.count('<section class="sx-index"'))
print('index links:', len(ids), 'unique:', len(set(ids)))
print('file-fact:', re.search(r'<p class="file-fact">([^<]*)</p>', t).group(1))
print('meta desc:', re.search(r'<meta name="description" content="([^"]{0,60})', t).group(1))
