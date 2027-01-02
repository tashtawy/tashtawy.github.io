# -*- coding: utf-8 -*-
"""1) chat: «مستشفى» stops meaning a clinic, and a two-word sub-type is matched as a phrase;
   the office shortcut steps aside when the directory has a real entry for the word.
2) content: Arabic addresses for ten rows, translated word for word from the source strings.

Two commits; the temporary script and workflow are folded into the second one.
"""
import json, os, re, subprocess, sys

P = 'index.html'

ADDRS = {
    24: ('El Mahkama St., Courts Complex, Abou tesht, Qena Inside Abou Tesht Court',
         'شارع المحكمة، مجمع المحاكم، أبوتشت، قنا — داخل محكمة أبوتشت'),
    25: ('El Mahatta St., Abou tesht, Qena In Front Of Family Court',
         'شارع المحطة، أبوتشت، قنا — أمام محكمة الأسرة'),
    26: ('El Madares st., Abou tesht, Qena Inside Abou Tesht Health Administration',
         'شارع المدارس، أبوتشت، قنا — داخل الإدارة الصحية بأبوتشت'),
    27: ('El Mostashfa St., Abou tesht, Qena Beside Dr. Rezk Pharmacy',
         'شارع المستشفى، أبوتشت، قنا — بجوار صيدلية د. رزق'),
    28: ('El Mahatta St., Abou tesht, Qena Beside Fever Hospital',
         'شارع المحطة، أبوتشت، قنا — بجوار مستشفى الحميات'),
    29: ('El Central El Qadim St., Abou tesht, Qena Beside Taha Hussein El Azhary Institute',
         'شارع السنترال القديم، أبوتشت، قنا — بجوار معهد طه حسين الأزهري'),
    1: ('In front of Educational Administration, 124 Port Said',
        'أمام الإدارة التعليمية، ١٢٤ بورسعيد'),
    5: ('El-Gaish', 'شارع الجيش'),
    12: ('El-Gaish', 'شارع الجيش'),
    53: ('Izbat Al Bousah', 'عزبة البوصة'),
}


def data_span(src):
    j = src.find('{', src.find('var DATA = '))
    d = 0; k = j; instr = None; es = False
    while k < len(src):
        ch = src[k]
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
    return j, k + 1


def git(*a):
    subprocess.run(['git'] + list(a), check=True)


# ============ 1) chat ============
s = open(P, encoding='utf-8').read()
orig = s
DATA_BEFORE = json.dumps(json.loads(s[slice(*data_span(s))]), sort_keys=True, ensure_ascii=False)
CHAT_START = '/* ---------- مساعد تشتاوي (chat) ---------- */'
CHAT_END = 'function openChat(){'
head_before = s[:s.index(CHAT_START)]
tail_before = s[s.index(CHAT_END):]

# a) «مستشفى» is not a clinic word any more
old = "'تحاليل','مستشفي','علاج'"
assert s.count(old) == 1, 'clinic word anchor'
s = s.replace(old, "'تحاليل','علاج'")

# b) a two-word sub-type in the question wins as a phrase
old_fn = s[s.index('function chatSubtypeToken(toks){'):s.index('function chatSearch(text, extraTerms){')]
new_fn = '''function chatSubtypeToken(q, toks){
  /* نوع من كلمتين («مكتب صحة»، «شهر عقاري») بيتطابق كجملة كاملة */
  for (var j=0;j<items.length;j++){
    var s2 = chatNorm(items[j].s);
    if (s2.indexOf(' ') !== -1 && s2.length > 4 && q.indexOf(s2) !== -1) return s2;
  }
  for (var i=0;i<toks.length;i++){
    var t = toks[i], n = 0;
    for (var k=0;k<items.length;k++){ if (chatNorm(items[k].s) === t) n++; }
    if (n >= 3) return t;
  }
  return '';
}
'''
assert old_fn.startswith('function chatSubtypeToken(toks){')
s = s.replace(old_fn, new_fn)
s = s.replace('var subtype = chatSubtypeToken(all);', 'var subtype = chatSubtypeToken(q, all);')

# c) the office shortcut steps aside when a real entry covers the word
old_oi = s[s.index('function chatOfficeIntent(q){'):s.index('function chatAnswer(text){')]
new_oi = '''function chatOfficeIntent(q){
  for (var i=0;i<OFFICE_WORDS.length;i++){
    var w = chatNorm(OFFICE_WORDS[i]);
    if (q.indexOf(w) === -1) continue;
    /* لو الخدمة دي ليها نشاط مسجل في الدليل، نوريه هو بدل كرت المكتب */
    var covered = false;
    for (var j=0;j<items.length;j++){
      if (chatNorm(items[j].s).indexOf(w) !== -1 || chatNorm(items[j].n).indexOf(w) !== -1){ covered = true; break; }
    }
    if (!covered) return true;
  }
  return false;
}
'''
assert old_oi.startswith('function chatOfficeIntent(q){')
s = s.replace(old_oi, new_oi)

# assertions for the chat part
errs = []
if json.dumps(json.loads(s[slice(*data_span(s))]), sort_keys=True, ensure_ascii=False) != DATA_BEFORE:
    errs.append('DATA changed by the chat fix')
if s[:s.index(CHAT_START)] != head_before or s[s.index(CHAT_END):] != tail_before:
    errs.append('page outside the chat block changed')
for marker in ("'تحاليل','علاج'", 'function chatSubtypeToken(q, toks){', 'لو الخدمة دي ليها نشاط مسجل'):
    if marker not in s: errs.append('missing: %s' % marker)
if 'مستشفي' in s[s.index('var CHAT_CAT_WORDS'):s.index('var CHAT_STOP')]:
    errs.append('«مستشفي» still a clinic word')
if errs:
    print('CHAT BUILD FAILED')
    for x in errs: print(' -', x)
    sys.exit(1)
open(P, 'w', encoding='utf-8').write(s)
git('commit', '-am', 'fix: chat matches «مستشفى» as a hospital and a two-word sub-type as a phrase')
print('chat commit done')

# ============ 2) addresses ============
s = open(P, encoding='utf-8').read()
j, e = data_span(s)
raw = s[j:e]
DATA = json.loads(raw)
assert json.dumps(DATA, ensure_ascii=False) == raw, 'DATA does not round-trip'
BY = {x['id']: x for x in DATA['items']}
BEFORE = json.loads(json.dumps(DATA, ensure_ascii=False))
for i, (old_a, new_a) in ADDRS.items():
    assert BY[i]['a'] == old_a, 'row %d address is %r' % (i, BY[i]['a'])
    BY[i]['a'] = new_a
s = s[:j] + json.dumps(DATA, ensure_ascii=False) + s[e:]
open(P, 'w', encoding='utf-8').write(s)

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', '_deploy')]
    for fn in files:
        if not fn.endswith(('.html', '.xml', '.json', '.txt', '.md')):
            continue
        fp = os.path.join(root, fn)
        t = open(fp, encoding='utf-8').read()
        o = t
        for old_a, new_a in ADDRS.values():
            t = t.replace(old_a, new_a)
        if t != o:
            open(fp, 'w', encoding='utf-8').write(t)

errs = []
s2 = open(P, encoding='utf-8').read()
items = json.loads(s2[slice(*data_span(s2))])['items']
if len(items) != 151: errs.append('items %d != 151' % len(items))
if len({x['c'] for x in items}) != 16: errs.append('categories changed')
if len({x['ar'] for x in items if (x.get('ar') or '').strip()}) != 16: errs.append('areas changed')
for a, b in zip(BEFORE['items'], items):
    for k in a:
        if a[k] != b[k] and not (a['id'] in ADDRS and k == 'a'):
            errs.append('row %s field %s changed' % (a['id'], k))
BY2 = {x['id']: x for x in items}
for i, (old_a, new_a) in ADDRS.items():
    if BY2[i]['a'] != new_a: errs.append('row %d address not set' % i)
left = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d != '.git']
    for fn in files:
        if not fn.endswith(('.html', '.xml', '.json', '.txt', '.md')):
            continue
        fp = os.path.join(root, fn)
        t = open(fp, encoding='utf-8').read()
        for old_a, _ in ADDRS.values():
            if old_a in t: left.append((fp, old_a))
if left: errs.append('old address still in: %s' % left[:3])
for i, (old_a, new_a) in ADDRS.items():
    if new_a not in open('b/%d.html' % i, encoding='utf-8').read():
        errs.append('b/%d.html missing the new address' % i)
i = s2.find('<section class="sx-index"'); en = s2.find('</section>', i) + 10
ids = re.findall(r'href="/b/(\d+)\.html"', s2[i:en])
if len(ids) != 151 or len(set(ids)) != 151: errs.append('index links %d/%d' % (len(ids), len(set(ids))))
if open('sitemap.xml', encoding='utf-8').read().count('<loc>') != 202: errs.append('sitemap locs changed')
if errs:
    print('ADDRESS BUILD FAILED')
    for x in errs: print(' -', x)
    sys.exit(1)
git('add', '-A')
git('commit', '-m', 'content: Arabic addresses for ten rows, translated word for word')
print('address commit done')

# fold the temporary files into that commit
for f in ('gov2.py', '.github/workflows/gov2.yml'):
    if os.path.exists(f): os.remove(f)
git('add', '-A')
git('commit', '--amend', '--no-edit')
git('push')
print('pushed')
