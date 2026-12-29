# -*- coding: utf-8 -*-
import json, re, html, sys, os
from collections import Counter, defaultdict
def esc(s): return html.escape(str(s), quote=True)

AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
def ar_num(n): return str(n).translate(AR_DIGITS)

s = open('index.html', encoding='utf-8').read()
j = s.find('{', s.find('var DATA = '))
d=0;k=j;instr=None;es=False
while k<len(s):
    ch=s[k]
    if instr:
        if es: es=False
        elif ch=='\\': es=True
        elif ch==instr: instr=None
    else:
        if ch in '"\'': instr=ch
        elif ch=='{': d+=1
        elif ch=='}':
            d-=1
            if d==0: break
    k+=1
DATA=json.loads(s[j:k+1]); items=DATA['items']
TOTAL=len(items)
cc=Counter(x['c'] for x in items)
ac=Counter(x.get('ar') or '' for x in items if (x.get('ar') or '').strip())
NCAT=len(cc); NAREA=len(ac)
cat_order=[c for c,_ in cc.most_common()]
area_order=[a for a,_ in ac.most_common()]
print('DATA: total', TOTAL, 'categories', NCAT, 'areas', NAREA)

# --- head descriptions (Arabic-Indic digits)
s=re.sub(r'(دليل أبوتشت الإلكتروني: )[٠-٩0-9]+( نشاط وخدمة في )[٠-٩0-9]+( تصنيف)',
         lambda m: m.group(1)+ar_num(TOTAL)+m.group(2)+ar_num(NCAT)+m.group(3), s)
# --- hero fact line + intro
s=re.sub(r'<p class="file-fact">[^<]*</p>',
         '<p class="file-fact">%d نشاط · %d تصنيف · %d منطقة</p>'%(TOTAL,NCAT,NAREA), s, count=1)
s=re.sub(r'<p class="file-intro">دليل أنشطة وخدمات أبوتشت: \d+ نشاط في \d+ تصنيف',
         '<p class="file-intro">دليل أنشطة وخدمات أبوتشت: %d نشاط في %d تصنيف'%(TOTAL,NCAT), s, count=1)

# --- chips
chips='<div class="tw-chips" id="chips"><button type="button" class="tw-chip is-on" data-cat="">الكل (%d)</button>%s</div>'%(
    TOTAL, ''.join('<button type="button" class="tw-chip" data-cat="%s">%s (%d)</button>'%(esc(c),esc(c),cc[c]) for c in cat_order))
ci=s.find('<div class="tw-chips" id="chips">'); ce=s.find('</div>', ci)+6
s=s[:ci]+chips+s[ce:]

# --- area select
si=s.find('<select class="tw-select" id="area"'); se=s.find('</select>', si)+9
head=s[si:s.find('>', si)+1]
s=s[:si]+head+'<option value="">كل المناطق</option>'+''.join('<option value="%s">%s (%d)</option>'%(a,a,ac[a]) for a in area_order)+'</select>'+s[se:]

# --- index section
i=s.find('<section class="sx-index"'); e=s.find('</section>', i)+10
sec=s[i:e]
catmap={n.strip():h for h,n in re.findall(r'<li><a href="(/c/[a-z0-9-]+\.html)">([^<(]+) \(\d+\)</a></li>', sec)}
areamap={n.strip():h for h,n in re.findall(r'<li><a href="(/a/[a-z0-9-]+\.html)">([^<(]+) \(\d+\)</a></li>', sec)}
bycat=defaultdict(list)
for x in items: bycat[x['c']].append(x)
parts=['<section class="sx-index" aria-label="فهرس الأنشطة">','<h2>فهرس الأنشطة والخدمات</h2>',
 '<p>كل الأنشطة المسجلة، مقسمة بالتصنيف والمنطقة، وكل نشاط له صفحة فيها عنوانه ورقمه ومصدره.</p>',
 '<h3>حسب التصنيف</h3><ul class="sx-chips">']
parts+=['<li><a href="%s">%s (%d)</a></li>'%(catmap[c],esc(c),cc[c]) for c in cat_order]
parts.append('</ul><h3>حسب المنطقة</h3><ul class="sx-chips">')
parts+=['<li><a href="%s">%s (%d)</a></li>'%(areamap[a],esc(a),ac[a]) for a in area_order]
parts.append('</ul><h3>كل الأنشطة (%d)</h3>'%TOTAL)
for c in cat_order:
    xs=sorted(bycat[c], key=lambda x:x['id'])
    parts.append('<details class="sx-details"><summary>%s (%d)</summary><ul>'%(esc(c),len(xs)))
    parts+=['<li><a href="/b/%d.html">%s</a> — <span style="color:#6b7d73">%s</span></li>'%(x['id'],esc(x['n']),esc(x.get('ar') or '')) for x in xs]
    parts.append('</ul></details>')
parts.append('</section>')
s=s[:i]+'\n'.join(parts)+s[e:]

open('index.html','w',encoding='utf-8').write(s)

# ---------------- ASSERTIONS (fail the build) ----------------
errs=[]
t=open('index.html',encoding='utf-8').read()
m=re.search(r'data-cat="">الكل \((\d+)\)<', t)
if not m or int(m.group(1))!=TOTAL: errs.append('chip total %s != %d'%(m and m.group(1),TOTAL))
m=re.search(r'<h3>كل الأنشطة \((\d+)\)</h3>', t)
if not m or int(m.group(1))!=TOTAL: errs.append('index total %s != %d'%(m and m.group(1),TOTAL))
i=t.find('<section class="sx-index"'); e=t.find('</section>', i)+10
ids=re.findall(r'href="/b/(\d+)\.html"', t[i:e])
if len(ids)!=TOTAL or len(set(ids))!=TOTAL: errs.append('index links %d/%d != %d'%(len(ids),len(set(ids)),TOTAL))
if set(int(x) for x in ids)!={x['id'] for x in items}: errs.append('index ids != DATA ids')
for c,n in re.findall(r'class="tw-chip[^"]*" data-cat="([^"]*)">[^<]*\((\d+)\)<', t):
    if not c: continue
    if int(n)!=cc.get(c,0): errs.append('chip %s %s != %d'%(c,n,cc.get(c,0)))
for a,n in re.findall(r'/a/[a-z0-9-]+\.html">([^<(]+) \((\d+)\)</a>', t):
    if int(n)!=ac.get(a.strip(),0): errs.append('area chip %s %s != %d'%(a,n,ac.get(a.strip(),0)))
m=re.search(r'<p class="file-fact">(\d+) نشاط · (\d+) تصنيف · (\d+) منطقة</p>', t)
if not m or (int(m.group(1)),int(m.group(2)),int(m.group(3)))!=(TOTAL,NCAT,NAREA): errs.append('file-fact %s'%(m and m.groups()))
m=re.search(r'دليل أبوتشت الإلكتروني: ([٠-٩]+) نشاط وخدمة في ([٠-٩]+) تصنيف', t)
tr=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
if not m or (int(m.group(1).translate(tr)),int(m.group(2).translate(tr)))!=(TOTAL,NCAT): errs.append('meta description %s'%(m and m.groups()))
m=re.search(r'<p class="file-intro">دليل أنشطة وخدمات أبوتشت: (\d+) نشاط في (\d+) تصنيف', t)
if not m or (int(m.group(1)),int(m.group(2)))!=(TOTAL,NCAT): errs.append('file-intro %s'%(m and m.groups()))
# sitemap consistency
sm=open('sitemap.xml',encoding='utf-8').read()
bids={int(x) for x in re.findall(r'/b/(\d+)\.html', sm)}
missing=({x['id'] for x in items} - bids)
if missing: errs.append('sitemap missing ids: %s'%sorted(missing))
for extra in sorted(bids-{x['id'] for x in items}):
    if not os.path.exists('b/%d.html'%extra): errs.append('sitemap lists b/%d.html but the file is gone'%extra)
if errs:
    print('BUILD FAILED:'); [print(' -',e) for e in errs]; sys.exit(1)
print('ALL COUNTS OK: total',TOTAL,'cats',NCAT,'areas',NAREA,'sitemap ids ok')
