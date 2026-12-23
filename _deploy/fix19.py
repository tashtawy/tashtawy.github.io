#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تصحيح صف واحد: 19 — صيدلية د. احمد عبد المعز احمد.

بيستبدل الرقم القديم (01288682002) بالرقم اللي على كارت المكان (01060032868)،
ويغيّر العنوان من «ش الحميات» لـ «شارع الجيش، مدينة أبوتشت»، ويحدّث المصدر
لكارت المكان. آمن يتشغل أكتر من مرة.
"""
import re, json, os, sys, glob

root = sys.argv[1] if len(sys.argv) > 1 else "."
os.chdir(root)

OLD_PHONE = '01288682002'; NEW_PHONE = '01060032868'
OLD_TEL = '+201288682002';  NEW_TEL = '+201060032868'
OLD_ADDR = 'ش الحميات، ابو طشت، قنا بجوار مدرسة المحطة الابتدائية'
NEW_ADDR = 'شارع الجيش، مدينة أبوتشت'
OLD_ADDR2 = 'شارع الحميات بجوار مدرسة المحطة الابتدائية'   # جوه الجملة
OLD_ADDR2_NEW = 'شارع الجيش'
OLD_ADDR3 = 'شارع الحميات، بجوار مدرسة المحطة الابتدائية'   # streetAddress
OLD_SRC = 'https://www.dawaagate.com/pharmacy/dr-ahmed-abdel-moez-ahmed-pharmacy-547403/branches/qena-547403'
NEW_SRC = 'https://www.google.com/maps/place/?q=place_id:ChIJ_QczD6XOSBQR0uXL-GIi010'
OLD_SN = 'دواء جيت (dawaagate.com)'; NEW_SN = 'خرائط جوجل (كارت المكان)'

# 1) صفحة النشاط
p = 'b/19.html'
t = open(p, encoding='utf-8').read(); o = t
t = t.replace(OLD_TEL, NEW_TEL)
t = t.replace(OLD_PHONE, NEW_PHONE)
t = t.replace(OLD_ADDR, NEW_ADDR)
t = t.replace(OLD_ADDR2, OLD_ADDR2_NEW)
t = t.replace(OLD_ADDR3, NEW_ADDR)
t = t.replace(OLD_SRC, NEW_SRC)
t = t.replace(OLD_SN, NEW_SN)
if t != o:
    open(p, 'w', encoding='utf-8').write(t)
print('b/19 patched:', t != o)

# 2) الكروت في باقي الصفحات
n = 0
for f in glob.glob('**/*.html', recursive=True):
    if f == 'b/19.html':
        continue
    t = open(f, encoding='utf-8').read(); o = t
    t = t.replace('<i>%s</i>' % OLD_PHONE, '<i>%s</i>' % NEW_PHONE)
    if t != o:
        open(f, 'w', encoding='utf-8').write(t); n += 1
print('card files patched:', n)

# 3) بيانات DATA في index.html
p = 'index.html'
s = open(p, encoding='utf-8').read()
m = re.search(r'^var DATA = (\{.*\});$', s, re.M)
data = json.loads(m.group(1))
touched = 0
for it in data['items']:
    if it['id'] == 19:
        it['p'] = NEW_PHONE; it['wa'] = '2' + NEW_PHONE
        it['a'] = NEW_ADDR; it['src'] = NEW_SRC; it['sn'] = NEW_SN
        touched += 1
s = s[:m.start(1)] + json.dumps(data, ensure_ascii=False) + s[m.end(1):]
open(p, 'w', encoding='utf-8').write(s)
print('DATA rows:', touched)

# تحقق
bad = []
for f in glob.glob('**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read()
    for needle, label in ((OLD_PHONE, 'old-phone'), (OLD_ADDR, 'old-addr'),
                          (OLD_ADDR2, 'old-addr2'), (OLD_ADDR3, 'old-addr3'),
                          ('dawaagate.com/pharmacy/dr-ahmed', 'old-src')):
        if needle in t:
            bad.append((f, label))
print('residual:', len(bad), bad[:5])
