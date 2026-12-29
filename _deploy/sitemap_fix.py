# -*- coding: utf-8 -*-
import json, os, re, sys, glob

# --- DATA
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
ids = {x['id'] for x in items}

# --- page inventory
def is_stub(path):
    t = open(path, encoding='utf-8').read(4000)
    return 'http-equiv="refresh"' in t or ('noindex' in t and '<link rel="canonical"' in t and '<main' not in t)

b_files = sorted(glob.glob('b/*.html'))
b_stub = {f for f in b_files if is_stub(f)}
b_live = {int(re.search(r'(\d+)', f).group(1)) for f in b_files if f not in b_stub}
stubs_rel = {f for f in b_files if f in b_stub}

# --- sitemap
sm = open('sitemap.xml', encoding='utf-8').read()
blocks = re.findall(r'\s*<url>.*?</url>', sm, re.S)
removed = []
keep = []
for blk in blocks:
    m = re.search(r'<loc>https://tashtawy\.github\.io(/[^<]*)</loc>', blk)
    if not m:
        keep.append(blk); continue
    p = m.group(1)
    rel = 'index.html' if p == '/' else p.lstrip('/')
    if rel in stubs_rel:
        removed.append(p); continue
    keep.append(blk)
sm2 = sm
for blk in blocks:
    if blk in keep: continue
    sm2 = sm2.replace(blk, '')
open('sitemap.xml', 'w', encoding='utf-8').write(sm2)
print('removed from sitemap:', removed)
print('sitemap locs now', sm2.count('<loc>'))

# ---------------- ASSERTIONS (fail the build) ----------------
errs = []
smx = open('sitemap.xml', encoding='utf-8').read()
locs = re.findall(r'<loc>https://tashtawy\.github\.io(/[^<]*)</loc>', smx)
if len(locs) != len(set(locs)): errs.append('duplicate locs in sitemap')
for p in locs:
    rel = 'index.html' if p == '/' else p.lstrip('/')
    if not os.path.exists(rel): errs.append('sitemap lists %s but no such file' % p)
    elif is_stub(rel): errs.append('sitemap lists redirect stub %s' % p)
sm_b = {int(x) for x in re.findall(r'/b/(\d+)\.html', smx)}
if sm_b != ids: errs.append('sitemap b ids != DATA ids (missing %s / extra %s)' % (sorted(ids - sm_b)[:5], sorted(sm_b - ids)[:5]))
if len(sm_b) != len(ids): errs.append('sitemap b count %d != DATA %d' % (len(sm_b), len(ids)))
if b_live != ids: errs.append('b/ live pages %d != DATA %d (missing %s / extra %s)' % (len(b_live), len(ids), sorted(ids - b_live)[:5], sorted(b_live - ids)[:5]))
if b_stub & ids: errs.append('a DATA id is served by a redirect stub: %s' % sorted(b_stub & ids))
if errs:
    print('BUILD FAILED'); [print(' -', e) for e in errs[:12]]; sys.exit(1)
print('SITEMAP OK: locs', len(locs), 'b pages', len(b_live), 'DATA', len(ids), 'stubs', len(b_stub))
