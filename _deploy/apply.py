import subprocess
import re, json, html, glob, os, subprocess

SPECIAL = {
 "112": ("مفتوح ٢٤ ساعة", "البيانات من جوجل مابس، واتحققت في ١٢ ديسمبر ٢٠٢٦."),
 "114": ("يفتح ٩ صباحًا", "البيانات من جوجل مابس، واتحققت في ١٢ ديسمبر ٢٠٢٦."),
 "118": ("مفتوحة ٢٤ ساعة", "عيادة جراحة عظام. البيانات من جوجل مابس، واتحققت في ١٢ ديسمبر ٢٠٢٦."),
 "124": ("يغلق ١١ مساءً", "البيانات من جوجل مابس، واتحققت في ١٢ ديسمبر ٢٠٢٦."),
 "126": ("يغلق ٢ مساءً", "البيانات من جوجل مابس، واتحققت في ١٢ ديسمبر ٢٠٢٦."),
 "128": ("يغلق ٩ مساءً", "تقييم ٤٫٩ من ١٨. البيانات من جوجل مابس، واتحققت في ١٢ ديسمبر ٢٠٢٦."),
 "129": ("السبت والخميس صباحًا", "البيانات من findhealthclinics.org، واتحققت في ١٢ ديسمبر ٢٠٢٦."),
}
ROW = '<div><span>المواعيد</span><b>%s</b></div>'

touched = []
for p in glob.glob("b/*.html"):
    i = os.path.basename(p)[:-5]
    s = open(p, encoding="utf-8").read()
    if "<span>المواعيد</span>" in s:
        continue
    val = SPECIAL[i][0] if i in SPECIAL else "غير معلن"
    s = s.replace('<div><span>المصدر</span>', ROW % html.escape(val, quote=False) + '<div><span>المصدر</span>', 1)
    if i in SPECIAL:
        new_note = html.escape(SPECIAL[i][1], quote=False)
        s = re.sub(r'<p class="sx-srcnote">.*?</p>', '<p class="sx-srcnote">%s</p>' % new_note, s, count=1, flags=re.S)
    open(p, "w", encoding="utf-8").write(s)
    touched.append(i)

h = open("index.html", encoding="utf-8").read()
m = re.search(r"var DATA = (\{.*?\});", h, re.S)
data = json.loads(m.group(1))
for it in data["items"]:
    k = str(it["id"])
    if k in SPECIAL:
        it["h"] = SPECIAL[k][0]
        it["d"] = SPECIAL[k][1]
    elif it.get("h") in ("", None, "مش معلن"):
        it["h"] = "غير معلن"
h = h[:m.start(1)] + json.dumps(data, ensure_ascii=False) + h[m.end(1):]
open("index.html", "w", encoding="utf-8").write(h)
print("hours row added to", len(touched), "pages")

subprocess.run(["git", "config", "user.email", "office@tashtawy.github.io"], check=True)
subprocess.run(["git", "config", "user.name", "tashtawy"], check=True)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "Add hours row to item pages"], check=True)
subprocess.run(["git", "push"], check=True)
