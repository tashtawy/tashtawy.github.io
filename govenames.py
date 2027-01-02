# -*- coding: utf-8 -*-
"""Arabic names for the six government rows (24-29) and the Arabic address for row 23.

Every Arabic name is built only from words already in the row: the sub-type
(`s`), the area (`ar`) or the row's own English name. No new facts.
"""
import json, os, re, sys

P = 'index.html'

# id -> (old name, new name)
NAMES = {
    24: ('Real Estate Registration Office - Abou Tesht', 'الشهر العقاري'),
    25: ('Abou Tesht Police Station', 'قسم شرطة أبوتشت'),
    26: ('Health Bureau - Abou Tesht', 'مكتب صحة أبوتشت'),
    27: ('Abou Tesht Central Hospital', 'المستشفى المركزي'),
    28: ('Abou Tesht Comprehensive Clinic', 'العيادة الشاملة'),
    29: ('Abou Tesht Educational Administration', 'الإدارة التعليمية'),
}
# row 23 address, translated word for word from the source string
ADDR = ('El Mahatta St., Abou tesht, Qena Inside Abou Tesht Police Station',
        'شارع المحطة، أبوتشت — داخل قسم شرطة أبوتشت')

s = open(P, encoding='utf-8').read()


def data_span(src):
    j = src.find('{', src.find('var DATA = '))
    d = 0; k = j; instr = None; es = False
    while k < len(src):
        ch = src[k]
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
    return j, k + 1


j, e = data_span(s)
raw = s[j:e]
DATA = json.loads(raw)
assert json.dumps(DATA, ensure_ascii=False) == raw, 'DATA does not round-trip'
BY = {x['id']: x for x in DATA['items']}
BEFORE = json.loads(json.dumps(DATA, ensure_ascii=False))

for i, (old, new) in NAMES.items():
    assert BY[i]['n'] == old, 'row %d name is %r' % (i, BY[i]['n'])
    BY[i]['n'] = new
assert BY[23]['a'] == ADDR[0], 'row 23 address is %r' % BY[23]['a']
BY[23]['a'] = ADDR[1]

s = s[:j] + json.dumps(DATA, ensure_ascii=False) + s[e:]
open(P, 'w', encoding='utf-8').write(s)

# ---- replace the printed text everywhere (address first: it contains row 25's old name) ----
replaced = {}
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', '_deploy')]
    for fn in files:
        if not fn.endswith(('.html', '.xml', '.json', '.txt', '.md')):
            continue
        fp = os.path.join(root, fn)
        t = open(fp, encoding='utf-8').read()
        o = t
        n = t.count(ADDR[0])
        t = t.replace(ADDR[0], ADDR[1])
        for i, (old, new) in NAMES.items():
            n += t.count(old)
            t = t.replace(old, new)
        if t != o:
            open(fp, 'w', encoding='utf-8').write(t)
            replaced[fp.lstrip('./')] = n

# ---------------- ASSERTIONS ----------------
errs = []
s2 = open(P, encoding='utf-8').read()
j2, e2 = data_span(s2)
items = json.loads(s2[j2:e2])['items']
if len(items) != 151: errs.append('items %d != 151' % len(items))
if len({x['c'] for x in items}) != 16: errs.append('categories changed')
if len({x['ar'] for x in items if (x.get('ar') or '').strip()}) != 16: errs.append('areas changed')
for a, b in zip(BEFORE['items'], items):
    if a['id'] != b['id']: errs.append('row order changed at %s' % a['id'])
    for k in a:
        if a[k] == b[k]:
            continue
        if a['id'] == 23 and k == 'a':
            continue
        if a['id'] in NAMES and k == 'n':
            continue
        errs.append('row %s field %s changed' % (a['id'], k))
# nothing Latin left in those names, and the old strings are gone from every file
BY2 = {x['id']: x for x in items}
for i, (old, new) in NAMES.items():
    if BY2[i]['n'] != new: errs.append('row %d name not set' % i)
    if re.search(r'[A-Za-z]', BY2[i]['n']): errs.append('row %d still has Latin' % i)
left = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d != '.git']
    for fn in files:
        if not fn.endswith(('.html', '.xml', '.json', '.txt', '.md')):
            continue
        fp = os.path.join(root, fn)
        t = open(fp, encoding='utf-8').read()
        for old in [ADDR[0]] + [v[0] for v in NAMES.values()]:
            if old in t:
                left.append((fp, old))
if left: errs.append('old text still in: %s' % left[:4])
# the pages that print them carry the Arabic names
for i, (old, new) in NAMES.items():
    b = open('b/%d.html' % i, encoding='utf-8').read()
    if new not in re.search(r'<title>(.*?)</title>', b, re.S).group(1): errs.append('b/%d title' % i)
    if new not in re.search(r'<h1[^>]*>(.*?)</h1>', b, re.S).group(1): errs.append('b/%d h1' % i)
gov = open('c/government.html', encoding='utf-8').read()
area = open('a/abu-tesht.html', encoding='utf-8').read()
for i, (old, new) in NAMES.items():
    if new not in gov: errs.append('c/government.html missing %s' % new)
    if new not in area: errs.append('a/abu-tesht.html missing %s' % new)
if ADDR[1] not in open('b/23.html', encoding='utf-8').read(): errs.append('b/23 address')
# counts untouched
i = s2.find('<section class="sx-index"'); en = s2.find('</section>', i) + 10
ids = re.findall(r'href="/b/(\d+)\.html"', s2[i:en])
if len(ids) != 151 or len(set(ids)) != 151: errs.append('index links %d/%d' % (len(ids), len(set(ids))))
sm = open('sitemap.xml', encoding='utf-8').read()
if sm.count('<loc>') != 202: errs.append('sitemap locs %d != 202' % sm.count('<loc>'))
if errs:
    print('BUILD FAILED')
    for x in errs: print(' -', x)
    sys.exit(1)
print('GOV NAMES OK')
for i in sorted(NAMES): print('  %d -> %s' % (i, NAMES[i][1]))
print('  row 23 address -> %s' % ADDR[1])
print('files touched:', sorted(replaced.items()))
