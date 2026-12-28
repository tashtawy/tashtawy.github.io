# -*- coding: utf-8 -*-
import re, os
AREA = {112:'قصير بخانس', 117:'مدينة أبوتشت', 118:'قصير بخانس', 119:'مدينة أبوتشت',
        124:'قصير بخانس', 127:'مدينة أبوتشت'}
for i, area in AREA.items():
    p = 'b/%d.html' % i
    s = open(p, encoding='utf-8').read()
    before = s
    s = re.sub(r'(<p class="sx-sub">[^<·]*· )مركز أبوتشت(</p>)', r'\g<1>%s\g<2>' % area, s, count=1)
    s = s.replace('<div><span>المنطقة</span><b>غير معلن</b></div>',
                  '<div><span>المنطقة</span><b>%s</b></div>' % area, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(i, area, 'changed' if s != before else 'NO CHANGE')
