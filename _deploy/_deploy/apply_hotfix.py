#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تصحيح أرقام التليفون المتولّدة من ID الصفحة (٤٤ صف).

بيتطبق على نسخة المستودع: بيعدّل صفحات الأنشطة b/*.html والكروت في كل الصفحات
وبيانات DATA في index.html. آمن يتشغل أكتر من مرة.
"""
import re, json, os, sys, glob

root = sys.argv[1] if len(sys.argv) > 1 else "."
os.chdir(root)

FIX = [(30,"01055930252","01110139883"),(31,"01088304246","01030797576"),(35,"01030677117","01222479286"),
(36,"01100220903","01025109474"),(37,"01034576916","01027800280"),(39,"01025493593",""),
(42,"01067526008","01112632272"),(43,"01193721811",""),(44,"01102199042","01117641204"),
(46,"01016884793",""),(47,"01100505543","01284166421"),(48,"01036566156",""),(49,"01051572490",""),
(50,"01198677744",""),(51,"01079834353",""),(52,"01535207832",""),(53,"01221001161",""),
(54,"01005024114","01145952513"),(55,"01120701006","01145654591"),(56,"01165157768",""),
(57,"01006895023",""),(59,"01072505142","01111150462"),(60,"01121437285",""),(62,"01057912987",""),
(63,"01077097682",""),(66,"01017732794",""),(68,"01003755818",""),(69,"01014410420",""),
(70,"01019588391","01152132828"),(71,"01028575594",""),(72,"01067007742",""),(73,"01068560754","01221703412"),
(74,"01019837783",""),(75,"01298486670",""),(80,"01014163049",""),(81,"01083192420","01016133344"),
(82,"01002438088",""),(83,"01017967812",""),(84,"01080013113",""),(85,"01049109756","01159574201"),
(86,"01020728329","01015056652"),(87,"01260477080",""),(88,"01011426129",""),(89,"01058147689","01096160736")]

UNK = 'غير معلن'
UNKSPAN = '<span style="color:#8a978f">الرقم غير معلن</span>'
changed = []

# 1) صفحات الأنشطة
for iid, old, new in FIX:
    p = 'b/%d.html' % iid
    if not os.path.exists(p):
        print('MISSING', p); continue
    t = open(p, encoding='utf-8').read(); o = t
    if new:
        t = t.replace(old, new)
    else:
        for pat in ('للتواصل: %s.' % old, 'تليفون: %s.' % old, 'تليفون: %s' % old):
            t = t.replace(pat, '')
        t = re.sub(r'(<span>التليفون</span><b[^>]*>)[^<]*(</b>)', lambda m: m.group(1) + UNK + m.group(2), t)
        t = re.sub(r'<a[^>]*href="tel:[0-9+]+"[^>]*>[^<]*</a>', '', t)
        t = re.sub(r'<a[^>]*href="https://wa\.me/[0-9]+"[^>]*>[^<]*</a>', '', t)
        t = t.replace(',"telephone":"+2%s"' % old, '')
        t = t.replace(', "telephone": "+2%s"' % old, '')
        t = t.replace(old, '')
        t = t.replace('<div class="sx-acts"></div>\n', '').replace('<div class="sx-acts"></div>', '')
        t = t.replace('قنا.  البيانات', 'قنا. البيانات').replace('.  ', '. ')
    if t != o:
        open(p, 'w', encoding='utf-8').write(t); changed.append(p)

# 2) الكروت في كل الصفحات
for p in glob.glob('**/*.html', recursive=True):
    t = open(p, encoding='utf-8').read(); o = t
    for iid, old, new in FIX:
        if new:
            t = t.replace('<i>%s</i>' % old, '<i>%s</i>' % new)
        else:
            t = t.replace('<i>%s</i>' % old, UNKSPAN)
    if t != o:
        open(p, 'w', encoding='utf-8').write(t)

# 3) بيانات DATA في index.html
p = 'index.html'
s = open(p, encoding='utf-8').read()
m = re.search(r'^var DATA = (\{.*\});$', s, re.M)
data = json.loads(m.group(1))
byid = {i['id']: i for i in data['items']}
touched = 0
for iid, old, new in FIX:
    it = byid.get(iid)
    if it is None:
        continue
    if new:
        it['p'] = new; it['wa'] = '2' + new
    else:
        it['p'] = ''; it['wa'] = ''
    touched += 1
s = s[:m.start(1)] + json.dumps(data, ensure_ascii=False) + s[m.end(1):]
open(p, 'w', encoding='utf-8').write(s)

res = [(p, old) for p in glob.glob('**/*.html', recursive=True) for _, old, _ in FIX
       if old and old in open(p, encoding='utf-8').read()]
print('item pages changed:', len(changed), '| DATA rows:', touched, '| residual old numbers:', len(res), res[:5])
