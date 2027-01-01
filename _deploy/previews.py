# -*- coding: utf-8 -*-
import json, re, sys, glob, html, os

def esc(v): return html.escape(str(v), quote=True)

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
DATA = json.loads(s[j:k+1])
items = DATA['items']

AREAPATH = {}
for f in glob.glob('a/*.html'):
    h = re.search(r'<h1>أنشطة وخدمات ([^<]*)</h1>', open(f, encoding='utf-8').read())
    if h: AREAPATH[h.group(1).strip()] = '/a/' + os.path.basename(f)

by_area = {}
for x in items:
    a = (x.get('ar') or '').strip()
    if a: by_area[a] = by_area.get(a, 0) + 1
areas_sorted = sorted(by_area.items(), key=lambda t: (-t[1], t[0]))

SHELL = open('c/banks.html', encoding='utf-8').read()
def head_of(title, desc, url):
    t = SHELL
    t = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % esc(title), t, count=1)
    t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), t, count=1)
    t = t.replace('<meta name="robots" content="index,follow,max-image-preview:large">',
                  '<meta name="robots" content="noindex,nofollow">')
    t = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://tashtawy.github.io%s">' % url, t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), t, count=1)
    t = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="https://tashtawy.github.io%s">' % url, t, count=1)
    t = re.sub(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(title), t, count=1)
    t = re.sub(r'<nav class="sx-crumbs"[^>]*>.*?</nav>', '<nav class="sx-crumbs" aria-label="مسار التصفح"><a href="/">الرئيسية</a> ‹ <strong>%s</strong></nav>' % esc(title.split('—')[0].strip()), t, count=1, flags=re.S)
    t = re.sub(r'<main[^>]*>.*?</main>', '@@MAIN@@', t, count=1, flags=re.S)
    return t

BANNER = ('<div style="background:#fff3cd;border:1px solid #ffe08a;color:#7a5b00;padding:10px 12px;'
          'border-radius:10px;margin:0 0 12px;font-weight:700">نسخة معاينة للمراجعة — مش منشورة في الموقع ومش مفهرسة</div>')

# ---------- page 1: قرى مركز أبوتشت ----------
rows = '\n'.join('<li><a href="%s">%s</a> <em>(%d)</em></li>' % (AREAPATH.get(a, '/'), esc(a), n)
                 for a, n in areas_sorted)
main1 = (BANNER +
 '<h1>قرى مركز أبوتشت</h1>\n'
 '<p class="sx-sub">%d منطقة · %d نشاط مسجل · مركز أبوتشت، قنا</p>\n'
 '<p class="sx-intro">المناطق اللي فيها أنشطة مسجلة في دليل تشتاوي، وكل منطقة بعدد الأنشطة اللي فيها ولينك لصفحتها. '
 'العدد بيتحدّث لوحده من قاعدة الدليل كل ما يضاف نشاط جديد.</p>\n'
 '<section class="sx-sec"><h2>المناطق (%d)</h2><ul class="sx-list">\n%s\n</ul></section>\n'
 '<section class="sx-sec"><h2>ملاحظة عن التقسيم</h2>'
 '<p class="sx-intro">المناطق اللي فوق هي اللي فيها أنشطة مسجلة عندنا. التقسيم الإداري الرسمي لمركز أبوتشت — حسب صفحة مركز أبو تشت على موقع محافظة قنا — '
 '٥ قرى رئيسية و٢٨ قرية تابعة. <a href="http://www.qena.gov.eg/areas/DispInfo.aspx?ID=10" rel="nofollow noopener" target="_blank">المصدر: محافظة قنا</a>.</p></section>\n'
 '<section class="sx-sec"><h2>المصدر</h2><p class="sx-intro">أعداد الأنشطة والمناطق من قاعدة بيانات الدليل نفسها، وعدد القرى الرسمي من موقع محافظة قنا.</p></section>') % (
     len(areas_sorted), len(items), len(areas_sorted), rows)
t1 = head_of('قرى مركز أبوتشت — المناطق والأنشطة | تشتاوي',
             'قرى ومناطق مركز أبوتشت اللي فيها أنشطة مسجلة في دليل تشتاوي، كل منطقة بعدد أنشطتها ولينك لصفحتها.',
             '/preview-qora.html').replace('@@MAIN@@', '<main class="sx-card">\n' + main1 + '\n</main>')
open('preview-qora.html', 'w', encoding='utf-8').write(t1)

# ---------- page 2: عن أبوتشت ----------
GOV = 'http://www.qena.gov.eg/areas/DispInfo.aspx?ID=10'
SRC_GOV = '<a href="%s" rel="nofollow noopener" target="_blank">محافظة قنا — معلومات عن مركز أبو تشت</a>' % GOV
main2 = (BANNER +
 '<h1>عن أبوتشت</h1>\n'
 '<p class="sx-sub">مركز أبوتشت · محافظة قنا · مصر</p>\n'
 '<p class="sx-intro">معلومات أساسية عن مركز أبوتشت من مصادر رسمية، وكل رقم مكتوب جانبه مصدره.</p>\n'
 '<section class="sx-sec"><h2>التسمية</h2><p class="sx-intro">كانت في العهد الفرعوني مكان راحة للقوافل التجارية العابرة من شرق الوادي لغربه، '
 'وسميت «ايو نست» أي مكان الراحة، ثم حُرّفت في العهد الروماني إلى «ابو نست»، ثم «ابو طشت»، '
 'وفي ١٩٦٠ مع تطبيق نظام الإدارة المحلية استقر الاسم على «ابو تشت». المصدر: %s.</p></section>\n'
 '<section class="sx-sec"><h2>الموقع والحدود</h2><p class="sx-intro">الحد البحري والشرقي: الوحدة المحلية لقرية قصير بخانس. '
 'الحد القبلي: الوحدة المحلية لقرية بخانس. الحد الغربي: السكة الحديد ثم الوحدة المحلية لقرية القارة. المصدر: %s.</p></section>\n'
 '<section class="sx-sec"><h2>المساحة</h2><ul class="sx-list">'
 '<li>المساحة الكلية <em>٢٠٥٫٣٩ كم²</em></li>'
 '<li>المساحة المأهولة بالسكان <em>١٩٩٫٤ كم²</em></li>'
 '<li>المساحة المنزرعة <em>٤٣٬٥٥٧ فدان</em></li>'
 '</ul><p class="sx-note">المصدر: %s.</p></section>\n'
 '<section class="sx-sec"><h2>القرى</h2><p class="sx-intro">٥ قرى رئيسية و٢٨ قرية تابعة. المصدر: %s.</p></section>\n'
 '<section class="sx-sec"><h2>أهم الأنشطة والصناعات</h2><p class="sx-intro">الزراعة والتجارة والصناعات الحرفية. '
 'ومن أهم الصناعات: صناعة العسل الأسود، وتجارة الأثاث، والصناعات المعدنية والهندسية. المصدر: %s.</p></section>\n'
 '<section class="sx-sec"><h2>الموقف</h2><p class="sx-intro">مجمع مواقف أبوتشت الجديد بمنطقة الزرايب، افتتح في أكتوبر ٢٠٢٥، '
 'على مساحة ١١٬٣٠٠ متر مربع، وفيه ٦٧ باكية تحميل على ١٤ خط سير، ويخدم الحركة بين مراكز قنا والمحافظات، وقرى شرق المدينة. '
 'وتم تخصيص خط سرفيس داخلي بـ١٥ سيارة يربط المواقف بشارع المستشفى العام وشارع بورسعيد وشارع الجيش. '
 'المصادر: <a href="https://www.almasryalyoum.com/news/details/3574126" rel="nofollow noopener" target="_blank">المصري اليوم (بيان المحافظة)</a> · '
 '<a href="https://www.elaosboa.com/2405519/" rel="nofollow noopener" target="_blank">الأسبوع</a>.</p></section>\n'
 '<section class="sx-sec"><h2>الاسم بالإنجليزي</h2><p class="sx-intro">بيتكتب <b>Abu Tesht</b>، وفي بيانات البريد المصري بيتكتب <b>Abu Tisht</b>. '
 'المصدر: دليل مكاتب البريد المصري.</p></section>\n'
 '<section class="sx-sec"><h2>المصادر</h2><p class="sx-intro">%s · <a href="https://www.almasryalyoum.com/news/details/3574126" rel="nofollow noopener" target="_blank">المصري اليوم</a> · '
 '<a href="https://www.elaosboa.com/2405519/" rel="nofollow noopener" target="_blank">الأسبوع</a>.</p>'
 '<p class="sx-note">الصفحة دي معاينة للمراجعة. الأرقام اللي ملهاش مصدر رسمي (المسافات للمحافظات، الكود البريدي) مش مكتوبة هنا.</p></section>') % (
     SRC_GOV, SRC_GOV, SRC_GOV, SRC_GOV, SRC_GOV, SRC_GOV)
t2 = head_of('عن أبوتشت — المركز في محافظة قنا | تشتاوي',
             'معلومات عن مركز أبوتشت: التسمية، الموقع والحدود، المساحة، القرى، أهم الأنشطة والصناعات، والموقف الجديد، بمصادر رسمية.',
             '/preview-about.html').replace('@@MAIN@@', '<main class="sx-card">\n' + main2 + '\n</main>')
open('preview-about.html', 'w', encoding='utf-8').write(t2)

# ---------------- ASSERTIONS ----------------
errs = []
for f in ('preview-qora.html', 'preview-about.html'):
    t = open(f, encoding='utf-8').read()
    if 'noindex,nofollow' not in t: errs.append('%s not noindex' % f)
    if '@@MAIN@@' in t: errs.append('%s main not replaced' % f)
    if '/preview-' not in t: errs.append('%s canonical wrong' % f)
sm = open('sitemap.xml', encoding='utf-8').read()
if 'preview-qora' in sm or 'preview-about' in sm: errs.append('preview pages must stay out of the sitemap')
for f in glob.glob('*.html') + glob.glob('*/*.html'):
    if f.startswith('preview-'):
        continue
    if 'preview-qora.html' in open(f, encoding='utf-8').read() or 'preview-about.html' in open(f, encoding='utf-8').read():
        errs.append('%s links to a preview page' % f)
q = open('preview-qora.html', encoding='utf-8').read()
if len(re.findall(r'<li><a href="/a/[^"]+">', q)) != len(areas_sorted):
    errs.append('area list count mismatch')
a = open('preview-about.html', encoding='utf-8').read()
for must in ('٢٠٥٫٣٩', '١٩٩٫٤', '٤٣٬٥٥٧', '٦٧ باكية', '١٤ خط سير', 'Abu Tesht', 'Abu Tisht'):
    if must not in a: errs.append('about page missing %s' % must)
if errs:
    print('BUILD FAILED'); [print(' -', e) for e in errs[:12]]; sys.exit(1)
print('PREVIEWS OK: %d areas, %d activities' % (len(areas_sorted), len(items)))
