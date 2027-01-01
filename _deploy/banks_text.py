# -*- coding: utf-8 -*-
import re, sys, json
f = 'c/banks.html'
t = open(f, encoding='utf-8').read()
errs = []

t = t.replace('<nav class="sx-crumbs" aria-label="مسار التصفح"><a href="/">الرئيسية</a> ‹ <strong>صيدليات</strong></nav>',
              '<nav class="sx-crumbs" aria-label="مسار التصفح"><a href="/">الرئيسية</a> ‹ <strong>بنوك</strong></nav>')
t = t.replace('قائمة صيدليات المسجلة في دليل تشتاوي داخل مركز أبوتشت (قنا)، بأرقامها وعناوينها المعلنة. الأنواع المسجلة: صيدلية.',
              'قائمة البنوك ومكتب البريد المسجلة في دليل تشتاوي داخل مركز أبوتشت (قنا)، بعناوينها وأرقامها المعلنة. الأنواع المسجلة: بنك، صراف آلي، بريد.')
t = t.replace('خريطة صيدليات في أبوتشت', 'خريطة بنوك في أبوتشت')
# breadcrumb JSON-LD
t = re.sub(r'("name":\s*")صيدليات(")', lambda m: m.group(1) + 'بنوك' + m.group(2), t)

if 'صيدلي' in t:
    left = [x for x in re.findall(r'[^<>]*صيدلي[^<>]*', t) if x.strip()]
    errs.append('pharmacy wording still present: %s' % left[:3])
if '<h1>بنوك وبريد في أبوتشت</h1>' not in t: errs.append('h1 changed')
if 'خريطة بنوك في أبوتشت' not in t: errs.append('map heading not updated')
if 'بنوك' not in t: errs.append('no بنوك wording')
rows = re.findall(r'<a class="sx-item" href="/b/(\d+)\.html"', t)
if len(rows) != 15: errs.append('rows %d != 15' % len(rows))
if errs:
    print('BUILD FAILED'); [print(' -', e) for e in errs]; sys.exit(1)
open(f, 'w', encoding='utf-8').write(t)
print('banks page text fixed; rows', len(rows))
