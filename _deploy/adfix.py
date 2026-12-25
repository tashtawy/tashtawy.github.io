#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""إعلان المكتب في الرئيسية: العنوان والسطر التوضيحي بكلام مدو نفسه.

  python3 adfix.py .            # يطبّق على index.html
  python3 adfix.py . preview    # يكتب نسخة معاينة في preview-ad.html بس

باقي البلوك (الشرائح والأزرار والعنوان) مايتغيّرش. آمن يتشغل أكتر من مرة.
"""
import re, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
mode = sys.argv[2] if len(sys.argv) > 2 else "apply"
os.chdir(root)

HEAD = 'ورقك مش محتاج تعبك.'
LINE = ('سجل مدني، مصالح حكومية، تصديقات، جوازات — من أول خطوة لآخر خطوة، '
        'وإنت في مكانك. كلمنا: 01220458034')

s = open('index.html', encoding='utf-8').read()
o = s

hits_h = len(re.findall(r'<h2 class="tw-hero-name">[^<]*</h2>', s))
hits_l = len(re.findall(r'<p class="tw-hero-line">[^<]*</p>', s))
s = re.sub(r'(<h2 class="tw-hero-name">)[^<]*(</h2>)', lambda m: m.group(1) + HEAD + m.group(2), s, count=1)
s = re.sub(r'(<p class="tw-hero-line">)[^<]*(</p>)', lambda m: m.group(1) + LINE + m.group(2), s, count=1)

if mode == 'preview':
    prev = s.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
    open('preview-ad.html', 'w', encoding='utf-8').write(prev)
    print('wrote preview-ad.html', len(prev), 'bytes')
else:
    open('index.html', 'w', encoding='utf-8').write(s)
    if os.path.exists('preview-ad.html'):
        os.remove('preview-ad.html')
    print('index.html updated', len(s), 'bytes')

t = open('preview-ad.html' if mode == 'preview' else 'index.html', encoding='utf-8').read()
print('headline matches:', hits_h, '| line matches:', hits_l, '| changed:', t != o)
print('headline now:', re.search(r'<h2 class="tw-hero-name">([^<]*)</h2>', t).group(1))
print('line now:', re.search(r'<p class="tw-hero-line">([^<]*)</p>', t).group(1))
print('tag:', re.search(r'<span class="tw-hero-tag">([^<]*)</span>', t).group(1))
print('call btn:', re.search(r'tw-hero-call" href="tel:(\d+)">([^<]*)</a>', t).groups())
print('meta:', re.search(r'<p class="tw-hero-meta">([^<]{0,60})', t).group(1))
