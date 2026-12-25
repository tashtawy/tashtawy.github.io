/* عدّاد زيارات تشتاوي — بيعد كل فتحة صفحة، بتوقيت القاهرة.
   بيشتغل بعد تحميل الصفحة (defer + load) فمش بيبطّأ حاجة، ولو الخدمة وقعت الصفحة مش بتتأثر. */
(function () {
  var NS = 'tashtawy-dir-a7f3';
  var HIT = 'https://abacus.jasoncameron.dev/hit/' + NS + '/';

  function cairoDay() {
    try {
      return new Intl.DateTimeFormat('en-CA', {
        timeZone: 'Africa/Cairo', year: 'numeric', month: '2-digit', day: '2-digit'
      }).format(new Date());
    } catch (e) {
      return new Date().toISOString().slice(0, 10);
    }
  }

  function hit(key) {
    try {
      fetch(HIT + key, { method: 'GET', mode: 'cors', cache: 'no-store', keepalive: true })['catch'](function () {});
    } catch (e) {}
  }

  function run() {
    try {
      if (/\/arqam-[0-9a-f]{6}\//.test(location.pathname)) return; // صفحة الأرقام نفسها مش بتتحسب
      hit('total');
      hit('d-' + cairoDay());
    } catch (e) {}
  }

  if (document.readyState === 'complete') setTimeout(run, 0);
  else window.addEventListener('load', run);
})();
