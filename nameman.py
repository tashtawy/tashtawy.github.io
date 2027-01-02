# -*- coding: utf-8 -*-
"""Rename the civil-registry row from the English «Civil Registry» to Arabic.

The source (Egypt Yellow Pages, English profile) gives no Arabic name; the only
Arabic in the row is its sub-type «سجل مدني», so the name becomes «السجل المدني».
Only that one field changes: no new facts, no other row touched.
"""
import json, os, re, sys

OLD = 'Civil Registry'
NEW = 'السجل المدني'
P = 'index.html'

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
row = [x for x in DATA['items'] if x['id'] == 23][0]
assert row['n'] == OLD, 'row 23 name is %r' % row['n']
BEFORE = json.dumps(DATA, ensure_ascii=False, sort_keys=True)

# ---- rename in DATA ----
row['n'] = NEW
new_raw = json.dumps(DATA, ensure_ascii=False)
s = s[:j] + new_raw + s[e:]
open(P, 'w', encoding='utf-8').write(s)

# ---- rename everywhere else the name is printed ----
replaced = {}
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', '_deploy')]
    for fn in files:
        if not fn.endswith(('.html', '.xml', '.json', '.txt', '.md')):
            continue
        fp = os.path.join(root, fn)
        t = open(fp, encoding='utf-8').read()
        n = t.count(OLD)
        if n:
            open(fp, 'w', encoding='utf-8').write(t.replace(OLD, NEW))
            replaced[fp.lstrip('./')] = n

# ---------------- ASSERTIONS ----------------
errs = []
s2 = open(P, encoding='utf-8').read()
j2, e2 = data_span(s2)
D2 = json.loads(s2[j2:e2])
items = D2['items']
if len(items) != 151: errs.append('items %d != 151' % len(items))
cats = {x['c'] for x in items}
areas = {x['ar'] for x in items if (x.get('ar') or '').strip()}
if len(cats) != 16: errs.append('categories %d != 16' % len(cats))
if len(areas) != 16: errs.append('areas %d != 16' % len(areas))
# every field of every row unchanged except row 23's name
before = json.loads(BEFORE)
for a, b in zip(before['items'], items):
    if a['id'] != b['id']: errs.append('row order changed at %s' % a['id'])
    for k in a:
        if a[k] != b[k]:
            if a['id'] == 23 and k == 'n':
                continue
            errs.append('row %s field %s changed' % (a['id'], k))
if len(before['items']) != len(items): errs.append('row count changed')
# the old name is gone from every file
left = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d != '.git']
    for fn in files:
        if not fn.endswith(('.html', '.xml', '.json', '.txt', '.md')):
            continue
        fp = os.path.join(root, fn)
        if OLD in open(fp, encoding='utf-8').read():
            left.append(fp)
if left: errs.append('old name still in: %s' % left[:5])
# the pages that print it now print the Arabic name
b23 = open('b/23.html', encoding='utf-8').read()
if NEW not in re.search(r'<title>(.*?)</title>', b23, re.S).group(1): errs.append('b/23 title')
if NEW not in re.search(r'<h1[^>]*>(.*?)</h1>', b23, re.S).group(1): errs.append('b/23 h1')
for fp in ('c/government.html', 'a/abu-tesht.html', 'index.html'):
    if NEW not in open(fp, encoding='utf-8').read(): errs.append('%s missing the new name' % fp)
# index links and sitemap untouched
t = s2
i = t.find('<section class="sx-index"'); en = t.find('</section>', i) + 10
ids = re.findall(r'href="/b/(\d+)\.html"', t[i:en])
if len(ids) != 151 or len(set(ids)) != 151: errs.append('index links %d/%d' % (len(ids), len(set(ids))))
sm = open('sitemap.xml', encoding='utf-8').read()
if sm.count('<loc>') != 202: errs.append('sitemap locs %d != 202' % sm.count('<loc>'))
if errs:
    print('BUILD FAILED')
    for x in errs: print(' -', x)
    sys.exit(1)
print('RENAME OK: row 23 -> %s' % NEW)
print('files touched:', sorted(replaced.items()))
