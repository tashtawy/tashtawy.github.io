#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحة «مصالح حكومية في أبوتشت» — نسخة معاينة أو نهائية."""
import sys, os, html

mode = sys.argv[2] if len(sys.argv) > 2 else 'apply'
root = sys.argv[1] if len(sys.argv) > 1 else '.'
os.chdir(root)

SITE = 'https://tashtawy.github.io'
E = lambda t: html.escape(t, quote=False)

CITY = [
    dict(name='الوحدة المحلية لمركز ومدينة أبوتشت', kind='وحدة محلية',
         addr='مدينة أبوتشت', hours='مش معلنة',
         phone='0966710345 — فاكس 0966710307',
         services=['تراخيص المباني بأنواعها ومحاضر مخالفات المباني',
                   'تراخيص المحلات التجارية والصناعية',
                   'رخص إشغالات الطرق',
                   'توصيل المرافق للمنازل',
                   'حجز الوحدات السكنية وتحصيل الأقساط',
                   'بحث شكاوى المواطنين ومتابعتها',
                   'محاضر المخالفات البيئية والتفتيش على المنشآت',
                   'القروض الدوارة وقروض صندوق التنمية'],
         src_name='محافظة قنا — بيانات مركز أبوتشت + خدمات الوحدة المحلية',
         src='http://www.qena.gov.eg/areas/DistrictData.aspx?DID=70',
         src2='http://www.qena.gov.eg/areas/Lists/List4/DispForm.aspx?ID=10',
         note='موقع المحافظة بيطبع الرقم ناقص رقم (096670345)؛ الرقم الصحيح 0966710345 من كارت المكان على خرائط جوجل.'),
    dict(name='مكتب الشهر العقاري والتوثيق — أبوتشت', kind='شهر عقاري وتوثيق',
         addr='شارع المركز، مدينة أبوتشت', hours='مش معلنة', phone='غير معلن',
         services=['خدمات الشهر العقاري والتوثيق', 'يعمل بنظام الشباك الواحد'],
         src_name='المصري اليوم — افتتاح المقر بعد تطويره (٩ يونيو ٢٠٢٤)',
         src='https://www.almasryalyoum.com/news/details/3189319',
         note='الافتتاح بحضور محافظ قنا ومساعد وزير العدل للشهر العقاري والتوثيق.'),
    dict(name='السجل المدني — أبوتشت', kind='سجل مدني',
         addr='شارع المحطة، داخل مركز شرطة أبوتشت', hours='مش معلنة', phone='غير معلن',
         services=['تسجيل وقائع الميلاد والوفاة والزواج والطلاق',
                   'إصدار صور من وثائق الحالة المدنية',
                   'بطاقة الرقم القومي',
                   'صورة القيد العائلي المميكن',
                   'تصحيح الأخطاء في واقعتي الميلاد والوفاة'],
         src_name='وزارة الداخلية — قطاع الأحوال المدنية (خدمات القطاع)، والعنوان من أدلة منشورة',
         src='https://cso.moi.gov.eg/about',
         note='العنوان متكرر في أكثر من دليل منشور، ومحتاج تأكيد من المكتب نفسه.'),
    dict(name='مركز شرطة أبوتشت', kind='قسم شرطة',
         addr='شارع المحطة، مدينة أبوتشت', hours='٢٤ ساعة', phone='الخط الساخن 122',
         services=['خدمات الشرطة والمحاضر'],
         src_name='دليل شوية + دليل مدينة (أدلة منشورة)',
         src='https://eg.shewaya.com/listing/%D9%85%D8%B1%D9%83%D8%B2-%D8%B4%D8%B1%D8%B7%D8%A9-%D8%A7%D8%A8%D9%88-%D8%AA%D8%B4%D8%AA',
         note='المواعيد «٢٤ ساعة» من الدليل، مش من مصدر رسمي.'),
    dict(name='مستشفى أبو تشت المركزي', kind='مستشفى حكومي',
         addr='شارع المستشفى، بجوار صيدلية د. رزق، مدينة أبوتشت', hours='٢٤ ساعة (طوارئ)',
         phone='096-6710605 — فاكس 096-6712131',
         services=['طوارئ وخدمات علاجية'],
         src_name='healtheg + قناوي + دليل طوارئ مصر (أدلة منشورة)',
         src='https://healtheg.com',
         note='الرقم والمواعيد من أدلة منشورة، محتاجة تأكيد من المستشفى.'),
]

VILLAGE = [
    dict(name='مجمع خدمات المواطنين — بخانس', kind='مجمع خدمات حكومية',
         addr='قرية بخانس، مركز أبوتشت', hours='مش معلنة', phone='غير معلن',
         services=['مركز تكنولوجي', 'سجل مدني', 'شهر عقاري', 'مكتب بريد',
                   'وحدة محلية', 'مجلس محلي', 'مكتب تموين', 'مكتب تضامن اجتماعي'],
         src_name='المصري اليوم — بدء التشغيل التجريبي (٢٧ مارس ٢٠٢٣)',
         src='https://www.almasryalyoum.com/news/details/2851584',
         note='المجمع ٣ طوابق على مساحة ٤٥٠ م تقريبًا.'),
    dict(name='مجمع الخدمات الحكومية والزراعية — القارة', kind='مجمع خدمات حكومية',
         addr='قرية القارة، مركز أبوتشت', hours='مش معلنة', phone='غير معلن',
         services=['مركز تكنولوجي', 'مكتب سجل مدني', 'مكتب شهر عقاري', 'مكتب بريد',
                   'مكتب تموين', 'مجلس محلي', 'وحدة محلية', 'وحدة تضامن اجتماعي'],
         src_name='أخبار اليوم — بدء التشغيل التجريبي (٦ أغسطس ٢٠٢٣)',
         src='https://akhbarelyom.com/news/newdetails/4163675/1/',
         note='المصدر بيذكر إنه واحد من ٥ مجمعات خدمات تم إنشاؤها بمركز أبوتشت.'),
]

def card(o):
    rows = ['<div><span>النوع</span><b>%s</b></div>' % E(o['kind']),
            '<div><span>العنوان</span><b>%s</b></div>' % E(o['addr']),
            '<div><span>المواعيد</span><b>%s</b></div>' % E(o['hours']),
            '<div><span>التليفون</span><b>%s</b></div>' % E(o['phone']),
            '<div><span>الخدمات</span><b>%s</b></div>' % E('، '.join(o['services']))]
    rows.append('<div><span>المصدر</span><b><a href="%s" rel="nofollow noopener" target="_blank">%s</a></b></div>'
                % (E(o['src']), E(o['src_name'])))
    note = ''
    if o.get('note'):
        note = '<p class="sx-intro" style="margin-top:10px">%s</p>' % E(o['note'])
    return ('<article class="sx-item" style="display:block">'
            '<h2 style="margin:0 0 6px;font-size:17px">%s</h2>'
            '<div class="facts">%s</div>%s</article>' % (E(o['name']), ''.join(rows), note))

DESC = ('مصالح حكومية في مدينة أبوتشت وقرى المركز: الوحدة المحلية، الشهر العقاري والتوثيق، '
        'السجل المدني، مركز الشرطة، المستشفى المركزي، ومجمعات خدمات بخانس والقارة. '
        'العنوان والمواعيد والخدمات، ومصدر كل معلومة مذكور.')

page = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0f5c43">
<title>مصالح حكومية في أبوتشت — العناوين والمواعيد والخدمات | تشتاوي</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{site}/masaleh-hokoumiya.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="تشتاوي">
<meta property="og:title" content="مصالح حكومية في أبوتشت — العناوين والمواعيد والخدمات">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{site}/masaleh-hokoumiya.html">
<meta property="og:image" content="{site}/og.png">
<meta property="og:locale" content="ar_EG">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/dir.css">
<script data-goatcounter="https://tashtawy.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
<script src="/assets/count.js" defer></script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"CollectionPage","@id":"{site}/masaleh-hokoumiya.html#collection","name":"مصالح حكومية في أبوتشت","url":"{site}/masaleh-hokoumiya.html","description":"{desc_esc}","inLanguage":"ar","isPartOf":{{"@type":"WebSite","name":"تشتاوي","url":"{site}/"}}}}</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"الرئيسية","item":"{site}/"}},{{"@type":"ListItem","position":2,"name":"مصالح حكومية في أبوتشت"}}]}}</script>
</head>
<body>
<div class="app">
<header class="sx-head">
  <a class="sx-brand" href="/">تشتاوي<span>دليل أنشطة وخدمات أبوتشت</span></a>
  <a class="sx-brand" href="/" style="font-size:12.5px;font-weight:600;color:#0f5c43">كل الأنشطة</a>
</header>
<nav class="sx-crumbs" aria-label="مسار التصفح"><a href="/">الرئيسية</a> ‹ <strong>مصالح حكومية في أبوتشت</strong></nav>
<main class="sx-card">
<h1>مصالح حكومية في أبوتشت</h1>
<p class="sx-sub">مدينة أبوتشت وقرى المركز · المواعيد المعلنة ومصدر كل معلومة</p>
<p class="sx-intro">المصالح الحكومية اللي بتخدم مركز أبوتشت: فين مكانها، إمتى بتفتح، وإيه اللي تقدر تعمله فيها. كل معلومة مكتوب جنبها مصدرها وتاريخه، والمواعيد اللي مش منشورة في أي مصدر مكتوب إنها مش معلنة — مفيش تخمين. مفيش أي رسوم مكتوبة في الصفحة.</p>

<section class="sx-sec"><h2>في مدينة أبوتشت</h2>
{city}
</section>

<section class="sx-sec"><h2>مجمعات خدمات القرى</h2>
<p class="sx-intro">مجمعات خدمات حكومية اتفتحت بقرى المركز ضمن «حياة كريمة»، وكل واحد فيهم بيضم أكتر من مكتب في مكان واحد.</p>
{village}
</section>

<section class="sx-sec"><h2>ملاحظات مهمة</h2>
<p class="sx-intro">المصالح اللي مش في مركز أبوتشت (زي وحدات المرور) مش مكتوبة هنا، لأن مفيش مصدر بيقول فين بيروح أهالي المركز بالظبط. لو عندك معلومة موثقة عن مكتب ناقص أو عنوان اتغير، ابعتها وهنصححها.</p>
</section>
<p style="margin:8px 0 0"><a href="/c/government.html" style="color:#0f5c43;font-weight:700;text-decoration:none">شوف كمان: كل المصالح والخدمات في الدليل</a></p>
</main>
<footer class="sx-foot">تشتاوي دليل أنشطة وخدمات أبوتشت (مركز أبوتشت، قنا). البيانات من مصادر معلنة ومكتوب مصدر كل معلومة. الناقص مكتوب إنه غير معلن.</footer>
</div>
</body>
</html>
'''

out = page.format(desc=E(DESC), desc_esc=DESC.replace('"', '\\"'), site=SITE,
                  city='\n'.join(card(o) for o in CITY),
                  village='\n'.join(card(o) for o in VILLAGE))
if mode == 'preview':
    out = out.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
    fn = 'preview-gov.html'
    open(fn, 'w', encoding='utf-8').write(out)
    print('wrote', fn, len(out), 'bytes')
else:
    fn = 'masaleh-hokoumiya.html'
    open(fn, 'w', encoding='utf-8').write(out)
    print('wrote', fn, len(out), 'bytes')

    # sitemap
    sm = open('sitemap.xml', encoding='utf-8').read()
    loc = SITE + '/masaleh-hokoumiya.html'
    if loc not in sm:
        entry = ('  <url><loc>%s</loc><lastmod>2026-12-25</lastmod>'
                 '<changefreq>monthly</changefreq><priority>0.9</priority></url>\n' % loc)
        sm = sm.replace('</urlset>', entry + '</urlset>')
        open('sitemap.xml', 'w', encoding='utf-8').write(sm)
        print('sitemap urls:', sm.count('<loc>'))

    # link from the government category page
    gp = 'c/government.html'
    g = open(gp, encoding='utf-8').read()
    if '/masaleh-hokoumiya.html' not in g:
        link = ('<p style="margin:8px 0 0"><a href="/masaleh-hokoumiya.html" '
                'style="color:#0f5c43;font-weight:700;text-decoration:none">'
                'شوف كمان: مصالح حكومية في أبوتشت — العناوين والمواعيد والخدمات</a></p>\n</main>')
        g = g.replace('</main>', link, 1)
        open(gp, 'w', encoding='utf-8').write(g)
        print('link added to c/government.html')

    if os.path.exists('preview-gov.html'):
        os.remove('preview-gov.html')
        print('removed preview-gov.html')
