# حزمة تحديث SEO — دليل تشتاوي (١١ ديسمبر ٢٠٢٦)

## إيه اللي في الحزمة

| المسار | إيه هو |
|---|---|
| `index.html` | الصفحة الرئيسية بعد التصحيح: canonical و og على tashtawy.github.io بدل surge.sh، عنوان ووصف جديدين، بيانات منظمة (WebSite + Organization)، فهرس ثابت لكل الأنشطة في آخر الصفحة، ووسوم صور محسّنة |
| `b/*.html` | ١٠٩ صفحة، صفحة لكل نشاط، فيها العنوان والتليفون والمصدر وبيانات LocalBusiness منظمة |
| `c/*.html` | ١٥ صفحة تصنيف («صيدليات في أبوتشت»، «محامي أبوتشت»…) |
| `a/*.html` | ١٤ صفحة منطقة (مدينة أبوتشت، بخانس، قصير بخانس…) |
| `assets/dir.css` | ستايل الصفحات الجديدة (نفس ستايل الموقع) |
| `sitemap.xml` | ١٣٩ رابط (كان رابط واحد) |
| `robots.txt` | مسموح للكل + سطر sitemap |
| `404.html` | صفحة مش موجودة بترجع للفهرس |
| `sw.js` | نسخة v2: بتخزّن الصفحة الرئيسية بس، وما بتخدمش صفحة قديمة مكان صفحة تانية |
| `ic-*.png`, `header-*.png`, `train-ad-*.png/webp`, `og.png` | نفس الصور بحجم أصغر (٦٤ بكسل للأيقونات اللي بتتعرض ٢٠ بكسل، وWebP للإعلانات) |
| `tools/gen.py`, `tools/img.py` | سكربتات التوليد، لإعادة بناء الصفحات لو DATA اتغيرت |

مفيش أي تغيير في `DATA` ولا في منطق التطبيق (القائمة، البحث، الشات، hash routes زي ما هي).

## طريقة النشر

1. انسخ محتوى الحزمة على جذر الريبو بنفس المسارات، واستبدل `index.html` و `sw.js` و `robots.txt` و `sitemap.xml` والصور.
2. `git add -A && git commit -m "SEO: canonical fix, static pages, structured data, sitemap" && git push`.
3. GitHub Pages بينشر تلقائي خلال دقيقة.

## التحقق بعد النشر

- https://tashtawy.github.io/ بتفتح زي الأول، والقائمة والبحث والشات شغالين.
- https://tashtawy.github.io/sitemap.xml فيها ١٣٩ رابط.
- https://tashtawy.github.io/b/0.html بتفتح صفحة نشاط.
- view-source للصفحة الرئيسية: `rel="canonical"` على `https://tashtawy.github.io/`، وفيها `<script type="application/ld+json">`.
- https://tashtawy.github.io/robots.txt فيه `Sitemap: https://tashtawy.github.io/sitemap.xml`.

## ملاحظات مهمة

- **الدومين:** `BASE` في `tools/gen.py` هو `https://tashtawy.github.io`. لو الموقع اتنقل لدومين مخصص، غيّره في السكربت وأعد توليد الصفحات والـsitemap — ما تعدلش canonical يدوي في صفحة واحدة.
- **إعادة التوليد:** شغّل `gen.py` الأول (بيقرأ DATA من index.html ويولّد b/ c/ a/ وsitemap وrobots و404)، وبعده `img.py` (بيولّد الصور ويعدّل وسومها في index.html).
- **الصور:** الأيقونات بقت ٦٤ بكسل بدل ٥١٢ (بتتعرض ٢٠ بكسل). الإعلانات بقت WebP مع PNG احتياطي في `<picture>`.
- **ملف قديم:** `train-banner.png` (٣٦٠ ك.ب) مش مستخدم في أي صفحة، ينفع يتشال من الريبو.
