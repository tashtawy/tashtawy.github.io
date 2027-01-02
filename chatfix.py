# -*- coding: utf-8 -*-
"""Fix three defects in the directory chat (index.html only, no data changes).

1. area filter did nothing: an area named in the question only added 3 points,
   so results from other areas came back. It is now a hard filter.
2. the word «مكتب» hijacked every question through the office intent list.
3. «شهادة ميلاد» returned nothing: it now maps to the civil-registry entry.

Also: search tokens are normalised (أ/ا, ة/ه, ى/ي) so «أسنان» matches, bank
words map to the «بنوك» category, and hours are shown on a card when the
question asks about hours.
"""
import json, os, re, sys, html

P = 'index.html'
s = open(P, encoding='utf-8').read()
orig = s


def slice_between(src, a, b):
    i = src.index(a)
    j = src.index(b, i)
    return src[i:j]


# ---------- DATA fingerprint (must not change) ----------
def data_fingerprint(src):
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
    return json.dumps(json.loads(src[j:k+1]), sort_keys=True, ensure_ascii=False)


DATA_BEFORE = data_fingerprint(s)
CHAT_START = '/* ---------- مساعد تشتاوي (chat) ---------- */'
CHAT_END = 'function openChat(){'
head_before = s[:s.index(CHAT_START)]
tail_before = s[s.index(CHAT_END):]

# ---------- 1) bank words in the category list ----------
old = ",'عطاره'],'متاجر']\n];"
new = ",'عطاره'],'متاجر'],\n  [['بنك','بنوك','صراف','atm','ماكينه صراف'],'بنوك']\n];"
assert s.count(old) == 1, 'category tail anchor'
s = s.replace(old, new)

# ---------- 2) CHAT_AREAS: longest name first ----------
i = s.index('var CHAT_AREAS = ')
j = s.index('\n', i)
s = s[:i] + ("var CHAT_AREAS = (function(){ var seen={}, out=[]; for(var i=0;i<items.length;i++){ var a=items[i].ar; if(a && !seen[a]){ seen[a]=1; out.push(a);} }"
             " out.sort(function(x,y){ return chatNorm(y).length - chatNorm(x).length; }); return out; })();") + s[j:]

# ---------- 2b) area alias: «في أبوتشت» يعني مدينة أبوتشت ----------
old_am = slice_between(s, 'function chatAreaMatch(q){', 'function chatCatMatch(q){')
new_am = '''var CHAT_AREA_ALIAS = [['ابوتشت','مدينة أبوتشت']];
function chatAreaMatch(q){
  var keys = CHAT_AREAS;
  for (var i=0;i<keys.length;i++){
    var k = chatNorm(keys[i]);
    if (k && q.indexOf(k) !== -1) return keys[i];
  }
  for (var j=0;j<CHAT_AREA_ALIAS.length;j++){
    if (q.indexOf(chatNorm(CHAT_AREA_ALIAS[j][0])) !== -1 && keys.indexOf(CHAT_AREA_ALIAS[j][1]) !== -1) return CHAT_AREA_ALIAS[j][1];
  }
  return '';
}
'''
s = s.replace(old_am, new_am)

# ---------- 3) chatTokens: normalise each token ----------
old_tokens = slice_between(s, 'function chatTokens(q){', 'function chatSearch(text){')
new_tokens = '''function chatTokens(q){
  var out = [], parts = String(q||'').split(/[^0-9a-z\\u0600-\\u06FF]+/);
  for (var i=0;i<parts.length;i++){
    var t = chatNorm(parts[i]);
    if (t.indexOf('ال') === 0 && t.length > 4) t = t.slice(2);
    if (!t || t.length < 3) continue;
    if (CHAT_STOP.indexOf(t) !== -1) continue;
    out.push(t);
  }
  return out;
}

/* أسئلة ليها نفس المعنى بكلمات تانية: بنضيف كلمات البحث المكافئة */
var CHAT_SYNONYMS = [
  [['شهاده ميلاد','شهاده الميلاد','قيد ميلاد','شهاده مواليد','ميلاد جديد','ميلاد'], ['سجل','مدني']]
];
function chatSynTerms(q){
  for (var i=0;i<CHAT_SYNONYMS.length;i++){
    var say = CHAT_SYNONYMS[i][0];
    for (var j=0;j<say.length;j++){
      if (q.indexOf(chatNorm(say[j])) !== -1) return CHAT_SYNONYMS[i][1].slice(0);
    }
  }
  return [];
}
var CHAT_CATWORD_SET = (function(){ var o={}; for (var i=0;i<CHAT_CAT_WORDS.length;i++){ var w=CHAT_CAT_WORDS[i][0]; for (var j=0;j<w.length;j++){ o[chatNorm(w[j])]=1; } } return o; })();
function chatWantsHours(q){ return /مواعيد|امتي|بتفتح|ساعات|يفتح|يقفل|وقت/.test(q); }
function chatSubtypeToken(toks){
  for (var i=0;i<toks.length;i++){
    var t = toks[i], n = 0;
    for (var j=0;j<items.length;j++){ if (chatNorm(items[j].s) === t) n++; }
    if (n >= 3) return t;
  }
  return '';
}
'''
s = s.replace(old_tokens, new_tokens)

# ---------- 4) chatSearch: real area filter ----------
old_search = slice_between(s, 'function chatSearch(text){', 'function chatLogEntry(q, answered, ids){')
new_search = '''function chatSearch(text, extraTerms){
  var q = chatNorm(text);
  if (!q) return {items:[], cat:'', area:'', tokens:[], wantHours:false};
  var cat = chatCatMatch(q), area = chatAreaMatch(q);
  var all = chatTokens(q), extra = extraTerms || chatSynTerms(q);
  for (var e=0;e<extra.length;e++){ if (all.indexOf(extra[e]) === -1) all.push(extra[e]); }
  /* كلمة المنطقة نفسها مش بتتحسب ككلمة بحث، عشان ما ترجّحش نشاط لمجرد إن اسمه فيه اسم المنطقة */
  var areaWords = area ? chatNorm(area).split(' ') : [];
  var subtype = chatSubtypeToken(all);
  var toks = [];
  for (var a=0;a<all.length;a++){
    var t0 = all[a], inArea = false;
    for (var w=0;w<areaWords.length;w++){ if (areaWords[w] && areaWords[w].indexOf(t0) !== -1) inArea = true; }
    if (inArea) continue;
    /* كلمة التصنيف نفسها بتتحسب مرة واحدة في التصنيف، مش كمان في اسم النشاط */
    if (CHAT_CATWORD_SET[t0]) continue;
    toks.push(t0);
  }
  var wantsPhone = /رقم|تليفون|تلفون|نمره|موبايل|واتس/.test(q);
  var wantsHours = chatWantsHours(q);
  /* سؤال عن البنك نفسه مش عن ماكينة: ما نعرضش ماكينات الصراف */
  var skipAtm = /بنك|بنوك/.test(q) && !/صراف|ماكين|atm/.test(q);
  var ATM = chatNorm('صراف آلي');
  /* فلتر المنطقة: لو السؤال فيه منطقة، النتايج كلها من المنطقة دي بس */
  var pool = [];
  for (var i=0;i<items.length;i++){ if (area && items[i].ar !== area) continue; pool.push(items[i]); }
  var scored = [];
  for (var j=0;j<pool.length;j++){
    var it = pool[j], sc = 0;
    var nN = chatNorm(it.n), nS = chatNorm(it.s), nC = chatNorm(it.c), nD = chatNorm(it.d);
    if (skipAtm && nS === ATM) continue;
    if (area) sc += 2;
    if (cat && nC === chatNorm(cat)) sc += 4;
    if (subtype && nS === subtype) sc += 8;
    var nameHit = 0, subHit = 0, descHit = 0;
    for (var k=0;k<toks.length;k++){
      var t = toks[k];
      if (nN.indexOf(t) !== -1) nameHit++;
      else if (nS.indexOf(t) !== -1) subHit++;
      else if (nD.indexOf(t) !== -1) descHit++;
    }
    if (nameHit) sc += 6 + 2 * (nameHit - 1);
    else if (subHit) sc += 3 + (subHit - 1);
    else if (descHit) sc += 1;
    if (wantsPhone && it.p) sc += 1;
    if (sc > 0) scored.push({it:it, sc:sc});
  }
  scored.sort(function(a,b){ return b.sc - a.sc; });
  var top = scored.length ? scored[0].sc : 0;
  var keep = scored.filter(function(x){ return x.sc >= Math.max(3, top - 2); }).slice(0,5).map(function(x){ return x.it; });
  /* سؤال عن المنطقة بس، من غير تصنيف ولا كلمة تانية: نعرض اللي فيها */
  if (!keep.length && area && !cat && !toks.length) keep = pool.slice(0,5);
  return {items:keep, cat:cat, area:area, tokens:toks, wantHours:wantsHours};
}

'''
s = s.replace(old_search, new_search)

# ---------- 5) chatCard: show the hours when the question asks for them ----------
old_card = slice_between(s, 'function chatCard(it){', 'var OFFICE_WORDS')
new_card = '''function chatCard(it, withHours){
  var phone = it.p ? '<span class="tw-chat-ph">'+esc(it.p)+'</span>' : '<span class="tw-chat-ph">لا يوجد رقم معلن</span>';
  var hours = (withHours && it.h) ? '<span>'+esc(it.h)+'</span>' : '';
  return '<div class="tw-chat-card" data-id="'+it.id+'" role="button" tabindex="0"><b>'+esc(it.n)+'</b><span>'+esc(it.s)+' · '+esc(it.ar)+'</span>'+hours+phone+'</div>';
}
'''
s = s.replace(old_card, new_card)

# ---------- 6) «مكتب» no longer means the office ----------
old_off = slice_between(s, 'var OFFICE_WORDS', 'function chatOfficeIntent(q){')
new_off = """var OFFICE_WORDS = ['تصديق','توكيل','سجل مدني','مرور','شهر عقاري','تذاكر','تذكره','بطاقه','جواز','سجل تجاري','ورقه','اوراق','خدمات حكوميه','تجديد','رخصه','تموين','تامينات','شهرعقاري','قيد'];
"""
s = s.replace(old_off, new_off)

# ---------- 7) chatAnswer: synonyms win over the office shortcut, hours on cards ----------
old_ans = slice_between(s, 'function chatAnswer(text){', CHAT_END)
new_ans = '''function chatAnswer(text){
  var qn = chatNorm(text);
  var syn = chatSynTerms(qn);
  if (!syn.length && chatOfficeIntent(qn)){
    var office = null;
    for (var oi=0; oi<items.length; oi++){ if (items[oi].id === 0) { office = items[oi]; break; } }
    var wa = 'https://wa.me/'+OFFICE_WA+'?text='+encodeURIComponent('سؤال من دليل تشتاوي: '+text);
    var html2 = '<div>الخدمات دي بيقدمها المكتب مباشرة: تصديقات، توكيلات، سجل مدني، مرور، شهر العقاري، وحجز تذاكر.</div>'
      + (office ? '<div class="tw-chat-cards">'+chatCard(office)+'</div>' : '')
      + '<a class="tw-chat-wa" href="'+wa+'" target="_blank" rel="noreferrer">كلم المكتب على واتساب</a>';
    var node2 = chatBubble(html2, false);
    var c2 = node2.querySelectorAll('.tw-chat-card');
    for (var ci=0; ci<c2.length; ci++){ c2[ci].addEventListener('click', function(){ location.hash = '#/b/' + this.getAttribute('data-id'); closeChat(); }); }
    chatLogEntry(text, true, office ? [office.id] : []);
    return;
  }
  var r = chatSearch(text, syn);
  var ids = r.items.map(function(x){ return x.id; });
  if (r.items.length){
    var html = '<div>لقيت '+r.items.length+' نتيجة في الدليل:</div><div class="tw-chat-cards">'+r.items.map(function(x){ return chatCard(x, r.wantHours); }).join('')+'</div>';
    var node = chatBubble(html, false);
    var cards = node.querySelectorAll('.tw-chat-card');
    for (var i=0;i<cards.length;i++){
      cards[i].addEventListener('click', function(){ location.hash = '#/b/' + this.getAttribute('data-id'); closeChat(); });
    }
    chatLogEntry(text, true, ids);
    return;
  }
  var why = '';
  if (r.cat && r.area) why = 'مفيش '+r.cat+' مسجلة في '+r.area+' في الدليل لحد دلوقتي.';
  else if (r.cat) why = 'مفيش '+r.cat+' مطابقة في الدليل لحد دلوقتي.';
  else if (r.area) why = 'مفيش نتايج مطابقة في '+r.area+'.';
  else why = 'مش لاقي حاجة مطابقة في الدليل.';
  chatBubble('<div>'+esc(why)+'</div><div>جرّب تكتب اسم النشاط أو المنطقة بطريقة تانية، أو صيغة زي «صيدلية في بخانس».</div>', false);
  chatLogEntry(text, false, []);
}
'''
s = s.replace(old_ans, new_ans)

# ---------------- ASSERTIONS ----------------
errs = []
if data_fingerprint(s) != DATA_BEFORE:
    errs.append('DATA changed')
if s[:s.index(CHAT_START)] != head_before:
    errs.append('page head changed')
if s[s.index(CHAT_END):] != tail_before:
    errs.append('page tail changed')
if "'مكتب'" in slice_between(s, 'var OFFICE_WORDS', 'function chatOfficeIntent(q){'):
    errs.append('«مكتب» still in OFFICE_WORDS')
if 'CHAT_SYNONYMS' not in s or 'chatSynTerms' not in s:
    errs.append('synonyms missing')
if 'CHAT_AREA_ALIAS' not in s:
    errs.append('area alias missing')
if 'if (area && items[i].ar !== area) continue;' not in s:
    errs.append('area hard filter missing')
if "'بنوك'" not in slice_between(s, 'CHAT_CAT_WORDS', 'CHAT_STOP'):
    errs.append('bank category words missing')
if errs:
    print('BUILD FAILED')
    for e in errs: print(' -', e)
    sys.exit(1)

open(P, 'w', encoding='utf-8').write(s)
print('CHAT FIX OK: bytes %d -> %d' % (len(orig.encode('utf-8')), len(s.encode('utf-8'))))
