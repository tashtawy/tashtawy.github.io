# -*- coding: utf-8 -*-
import os, sys, re
sm = open('sitemap.xml', encoding='utf-8').read()
add = ''
pages = sorted(f for f in os.listdir('a') if f.endswith('.html'))
for f in pages:
    u = '/a/%s' % f
    if ('https://tashtawy.github.io%s' % u) not in sm:
        add += '  <url><loc>https://tashtawy.github.io%s</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>\n' % u
if add:
    sm = sm.replace('</urlset>', add + '</urlset>')
    open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print('area pages on disk', len(pages), 'added', add.count('<url>'), 'sitemap locs', sm.count('<loc>'))
errs = []
for f in pages:
    if ('/a/%s' % f) not in sm:
        errs.append('missing %s' % f)
if errs:
    print('FAILED', errs[:5]); sys.exit(1)
print('SITEMAP OK')
