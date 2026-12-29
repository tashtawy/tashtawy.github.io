# -*- coding: utf-8 -*-
import json, re, os, html
from collections import Counter, defaultdict
def esc(s): return html.escape(str(s), quote=True)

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
removed=[x for x in items if x['id']==119]
assert removed, '119 not in DATA'
pending=removed[0].copy()
pending['ar']=''            # no area without proof
pending['status']='محتاج إثبات إن فيه فرع في أبوتشت'
pending['reason']='اللينك المخزّن (findhealthclinics) بيرجع 403، والوحيد على الخرائط بنفس الاسم في نجع حمادي، ومفيش أثر لفرع في أبوتشت.'
items=[x for x in items if x['id']!=119]
DATA['items']=items
s=s[:j]+json.dumps(DATA, ensure_ascii=False)+s[k+1:]

cc=Counter(x['c'] for x in items); ac=Counter(x.get('ar') or '' for x in items)
cat_order=[c for c,_ in cc.most_common()]

# chips
chips='<div class="tw-chips" id="chips"><button type="button" class="tw-chip is-on" data-cat="">الكل (%d)</button>%s</div>' % (
    len(items), ''.join('<button type="button" class="tw-chip" data-cat="%s">%s (%d)</button>'%(esc(c),esc(c),cc[c]) for c in cat_order))
ci=s.find('<div class="tw-chips" id="chips">'); ce=s.find('</div>', ci)+6
s=s[:ci]+chips+s[ce:]

# area select
si=s.find('<select class="tw-select" id="area"'); se=s.find('</select>', si)+9
head=s[si:s.find('>', si)+1]
s=s[:si]+head+'<option value="">كل المناطق</option>'+''.join('<option value="%s">%s (%d)</option>'%(a,a,ac[a]) for a,_ in ac.most_common() if a)+'</select>'+s[se:]

# index section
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
parts+=['<li><a href="%s">%s (%d)</a></li>'%(areamap[a],esc(a),ac[a]) for a,_ in ac.most_common() if a]
parts.append('</ul><h3>كل الأنشطة (%d)</h3>'%len(items))
for c in cat_order:
    xs=sorted(bycat[c], key=lambda x:x['id'])
    parts.append('<details class="sx-details"><summary>%s (%d)</summary><ul>'%(esc(c),len(xs)))
    parts+=['<li><a href="/b/%d.html">%s</a> — <span style="color:#6b7d73">%s</span></li>'%(x['id'],esc(x['n']),esc(x.get('ar') or '')) for x in xs]
    parts.append('</ul></details>')
parts.append('</section>')
s=s[:i]+'\n'.join(parts)+s[e:]
open('index.html','w',encoding='utf-8').write(s)
print('index ok, items', len(items))

# area page مدينة أبوتشت
def rebuild_area(path, area):
    t=open(path,encoding='utf-8').read()
    xs=[x for x in items if (x.get('ar') or '')==area]
    n=len(xs)
    t=re.sub(r'<p class="sx-sub">\d+ نشاط', '<p class="sx-sub">%d نشاط'%n, t, count=1)
    byc=defaultdict(list)
    for x in xs: byc[x['c']].append(x)
    order=[c for c,_ in Counter(x['c'] for x in xs).most_common()]
    types='، '.join('%s (%d)'%(esc(c),len(byc[c])) for c in order)
    intro=('<p class="sx-intro">كل الأنشطة والخدمات المسجلة في دليل تشتاوي داخل %s (مركز أبوتشت، قنا)، مقسمة بالتصنيف. '
           'المسجل حاليًا: %s. الأرقام والعناوين المعلنة، والمصدر مذكور في صفحة كل نشاط.</p>')%(esc(area), types)
    body=['<main class="sx-card">','<h1>أنشطة وخدمات %s</h1>'%esc(area),
          '<p class="sx-sub">%d نشاط · مركز أبوتشت، قنا</p>'%n, intro]
    for c in order:
        body.append('<section class="sx-sec"><h2>%s (%d)</h2>'%(esc(c),len(byc[c])))
        for x in sorted(byc[c], key=lambda y:y['id']):
            ph=x.get('p') or ''
            phone='<i>%s</i>'%esc(ph) if ph else '<span style="color:#8a978f">الرقم غير معلن</span>'
            body.append('<a class="sx-item" href="/b/%d.html"><b>%s</b><span>%s</span>%s</a>'%(x['id'],esc(x['n']),esc(x.get('s') or ''),phone))
        body.append('</section>')
    t=re.sub(r'<main class="sx-card">.*?(?=<section class="sx-sec sx-mapbox">)', '\n'.join(body)+'\n', t, count=1, flags=re.S)
    open(path,'w',encoding='utf-8').write(t)
    print('area', area, n)
rebuild_area('a/abu-tesht.html','مدينة أبوتشت')

# category pages
def drop_row(path):
    t=open(path,encoding='utf-8').read()
    t2=re.sub(r'\n?<a class="sx-item" href="/b/119\.html">.*?</a>', '', t, flags=re.S)
    open(path,'w',encoding='utf-8').write(t2)
    return t!=t2

c='c/clinics.html'
t=open(c,encoding='utf-8').read()
t=re.sub(r'\n?<a class="sx-item" href="/b/119\.html">.*?</a>', '', t, flags=re.S)
t=t.replace('32 نشاط مسجل','31 نشاط مسجل').replace('32 عيادات وأطباء','31 عيادات وأطباء')
t=t.replace('<em>(12)</em>','<em>(11)</em>')
t=re.sub(r'"numberOfItems": 32', '"numberOfItems": 31', t)
open(c,'w',encoding='utf-8').write(t)
print('clinics done')

c='c/ezam.html'
t=open(c,encoding='utf-8').read()
t=re.sub(r'\n?<a class="sx-item" href="/b/119\.html">.*?</a>', '', t, flags=re.S)
t=t.replace('2 مسجل','1 مسجل').replace('أرقام عيادتين','أرقام عيادة واحدة')
t=re.sub(r'"numberOfItems": 2', '"numberOfItems": 1', t)
open(c,'w',encoding='utf-8').write(t)
print('ezam done')


# remove 119 from JSON-LD ItemLists and renumber
import glob
def fix_ld(path):
    t=open(path,encoding='utf-8').read()
    out=[]
    changed=False
    def repl(m):
        nonlocal changed
        try:
            obj=json.loads(m.group(1))
        except Exception:
            return m.group(0)
        def walk(o):
            nonlocal changed
            if isinstance(o,dict):
                if 'itemListElement' in o and isinstance(o['itemListElement'],list):
                    els=[e for e in o['itemListElement'] if not (isinstance(e,dict) and str(e.get('url','')).endswith('/b/119.html'))]
                    if len(els)!=len(o['itemListElement']):
                        changed=True
                        for n,e in enumerate(els,1): e['position']=n
                        o['itemListElement']=els
                        o['numberOfItems']=len(els)
                for v in o.values(): walk(v)
            elif isinstance(o,list):
                for v in o: walk(v)
        walk(obj)
        return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False, separators=(', ', ': '))
    t2=re.sub(r'<script type="application/ld\+json">(\{.*?\})</script>', repl, t, flags=re.S)
    if changed:
        open(path,'w',encoding='utf-8').write(t2)
    return changed
for f in ('c/clinics.html','c/ezam.html'):
    print('ld fixed', f, fix_ld(f))

# sitemap
sm=open('sitemap.xml',encoding='utf-8').read()
sm=re.sub(r'\s*<url><loc>https://tashtawy\.github\.io/b/119\.html</loc>.*?</url>', '', sm)
open('sitemap.xml','w',encoding='utf-8').write(sm)
print('sitemap locs', sm.count('<loc>'))

# delete b/119
if os.path.exists('b/119.html'):
    os.remove('b/119.html'); print('b/119.html removed')

# pending file
os.makedirs('_deploy', exist_ok=True)
pend={'note':'صفوف مسحوبة من الدليل ومستنية إثبات. مش منشورة على الموقع.',
      'items':[pending]}
open('_deploy/pending.json','w',encoding='utf-8').write(json.dumps(pend, ensure_ascii=False, indent=1))
print('pending written', pending['n'][:40])
