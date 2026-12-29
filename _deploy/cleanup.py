# -*- coding: utf-8 -*-
import os, re, shutil, sys, glob, json

REMOVE = ['_deploy/adfix.py', 'tools/gen.py', 'tools/img.py', 'arqam-8f3c1d/index.html']
REMOVE_DIRS = ['tools', 'arqam-8f3c1d']
SELF = '_deploy/cleanup.py'

removed = []
for p in REMOVE:
    if os.path.exists(p):
        os.remove(p); removed.append(p)
for d in REMOVE_DIRS:
    if os.path.isdir(d) and not os.listdir(d):
        os.rmdir(d); removed.append(d + '/')
print('removed:', removed)

errs = []
# nothing left behind
for p in REMOVE:
    if os.path.exists(p): errs.append('still present: %s' % p)
for d in REMOVE_DIRS:
    if os.path.isdir(d): errs.append('dir still present: %s' % d)
if os.path.isdir('_deploy'):
    left = [x for x in os.listdir('_deploy') if os.path.join('_deploy', x) != SELF]
    if left: errs.append('_deploy still holds: %s' % left)

# no site page links to anything removed
names = ['adfix', 'gen.py', 'img.py', 'arqam-8f3c1d']
hits = []
for f in glob.glob('*.html') + glob.glob('*/*.html'):
    t = open(f, encoding='utf-8').read()
    for n in names:
        if n in t: hits.append((f, n))
if hits: errs.append('site pages still mention removed files: %s' % hits[:5])

# site integrity unchanged
sm = open('sitemap.xml', encoding='utf-8').read()
if sm.count('<loc>') != 186: errs.append('sitemap locs %d != 186' % sm.count('<loc>'))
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
items = json.loads(s[j:k+1])['items']
b_live = [f for f in glob.glob('b/*.html') if 'http-equiv="refresh"' not in open(f, encoding='utf-8').read(4000)]
if len(b_live) != len(items): errs.append('b live %d != DATA %d' % (len(b_live), len(items)))
if len(items) != 137: errs.append('DATA %d != 137' % len(items))
if errs:
    print('BUILD FAILED'); [print(' -', e) for e in errs[:10]]; sys.exit(1)
print('CLEANUP OK: removed %d paths; sitemap 186; b pages %d = DATA %d' % (len(removed), len(b_live), len(items)))
