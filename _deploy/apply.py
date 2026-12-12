import subprocess
import re, json, html

PAGES = {
 2: {"intro": "مكتب استشارات هندسية في مدينة أبوتشت، على شارع المستشفى أمام مجلس مدينة أبوتشت الجديد. للتواصل: 01094979840.",
     "addr": "شارع المستشفى، أمام مجلس مدينة أبوتشت الجديد"},
 8: {"intro": "مركز لطب الفم والأسنان في مدينة أبوتشت، شرق المستشفى العام، أعلى مركز د. حسام عيسى. للتواصل: 01090319122.",
     "addr": "شرق المستشفى العام، أعلى مركز د. حسام عيسى"},
 9: {"intro": "معرض دهانات جي إل سي (GLC Paints) في مدينة أبوتشت، شارع الجيش بجوار المزلقان. للتواصل: 01096160736.",
     "addr": "شارع الجيش، بجوار المزلقان"},
 19: {"intro": "صيدلية في مدينة أبوتشت، شارع الحميات بجوار مدرسة المحطة الابتدائية. للتواصل: 01288682002.",
      "addr": "شارع الحميات، بجوار مدرسة المحطة الابتدائية"},
 46: {"intro": "عيادة لطب الفم وتجميل الأسنان في مدينة أبوتشت، شارع المستشفى العام أمام البنزينة. للتواصل: 01016884793.",
      "addr": "شارع المستشفى العام، أمام البنزينة"},
 58: {"intro": "المعاون للأثاث وصناعة الأخشاب والألوميتال في مدينة أبوتشت. للتواصل: 01102576102.",
      "addr": "غير معلن"},
 81: {"intro": "مطعم في مدينة أبوتشت، شارع مصطفى كامل عند ميدان الساعة. للتواصل: 01083192420.",
      "addr": "شارع مصطفى كامل، عند ميدان الساعة"},
 91: {"intro": "مكتب محاماة للمستشار هشام عبد الواحد رافع الدليو، محامٍ بالنقض، في مدينة أبوتشت، شارع المحامين، عمارة علي الشريف، الدور الثالث علوي. للتواصل: 01010969263.",
      "addr": "شارع المحامين، عمارة علي الشريف، الدور الثالث علوي"},
 123: {"intro": "معمل تحاليل طبية في مدينة أبوتشت، بجوار الإسعاف، أعلى صيدلية د. محمد برعي. للتواصل: 01154525118.",
       "addr": "بجوار الإسعاف، أعلى صيدلية د. محمد برعي، أعلى عيادة د. ناهد طانيوس"},
 129: {"intro": "عيادة مخ وأعصاب للدكتورة سمر جبريل الشريف في مدينة أبوتشت، أمام المستشفى العام مباشرة. للتواصل: 01011859801.",
       "addr": "أمام المستشفى العام مباشرة"},
}

for k, v in PAGES.items():
    i = int(k)
    p = "b/%d.html" % i
    s = open(p, encoding="utf-8").read()
    intro = html.escape(v["intro"], quote=False)
    addr = html.escape(v["addr"], quote=False)
    s = re.sub(r'<p class="sx-intro">.*?</p>', '<p class="sx-intro">%s</p>' % intro, s, count=1, flags=re.S)
    s = re.sub(r'(<span>العنوان</span><b>).*?(</b>)', lambda m: m.group(1) + addr + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'"description":"[^"]*"', lambda m: '"description":%s' % json.dumps(v["intro"], ensure_ascii=False), s)
    s = re.sub(r'"streetAddress":"[^"]*"', lambda m: '"streetAddress":%s' % json.dumps(v["addr"], ensure_ascii=False), s)
    open(p, "w", encoding="utf-8").write(s)

h = open("index.html", encoding="utf-8").read()
m = re.search(r"var DATA = (\{.*?\});", h, re.S)
data = json.loads(m.group(1))
for it in data["items"]:
    if str(it["id"]) in PAGES:
        it["d"] = PAGES[str(it["id"])]["intro"]
        it["a"] = PAGES[str(it["id"])]["addr"]
h = h[:m.start(1)] + json.dumps(data, ensure_ascii=False) + h[m.end(1):]
open("index.html", "w", encoding="utf-8").write(h)
print("patched", len(PAGES))

subprocess.run(["git", "config", "user.email", "office@tashtawy.github.io"], check=True)
subprocess.run(["git", "config", "user.name", "tashtawy"], check=True)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "Clean descriptions and addresses on 10 sales-ready pages"], check=True)
subprocess.run(["git", "push"], check=True)
