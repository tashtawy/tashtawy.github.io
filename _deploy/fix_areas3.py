# -*- coding: utf-8 -*-
import re, glob
AREA = {112:'قصير بخانس', 117:'مدينة أبوتشت', 118:'قصير بخانس', 119:'مدينة أبوتشت',
        124:'قصير بخانس', 127:'مدينة أبوتشت'}
files = glob.glob('c/*.html') + glob.glob('a/*.html')
total = 0
for i, area in AREA.items():
    pat = re.compile(r'(/b/%d\.html"><b>[^<]*</b><span>[^<]*· )([^<]*)(</span>)' % i)
    for f in files:
        t = open(f, encoding='utf-8').read()
        t2, n = pat.subn(lambda m: m.group(1) + area + m.group(3), t)
        if n:
            open(f, 'w', encoding='utf-8').write(t2); total += n
            print(f, i, '->', area)
print('replacements', total)
