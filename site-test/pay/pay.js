/* UniSmart payment page. Prices live in TWO places that must match: ITEMS here (what the student sees)
 * and PAY_ITEMS in Payments.gs (what is really charged). The server never trusts the amount of a priced item.
 * price: null = the Team has not given the price yet, so it cannot be paid.
 * PAY_URL: the Apps Script address. While it is empty, the test site runs a pretend payment and the live site says "not open yet". */
(function () {
  var PAY_URL = '';
  var ITEMS = [
    { id: 'counselling', name: 'Counselling package', about: 'One-to-one guidance and shortlisting', price: null },
    { id: 'application', name: 'Application support', about: 'Applications, SOP and LOR guidance', price: null },
    { id: 'testprep', name: 'Test preparation', about: 'IELTS, TOEFL, GRE, GMAT or SAT', price: null },
    { id: 'other', name: 'Another amount', about: 'As agreed with your counsellor', price: 0 }
  ];
  var MAX = 500000, LIVE = /(^|\.)unismartadmits\.com$/.test(location.hostname), PRETEND = !PAY_URL && !LIVE;
  var $ = function (i) { return document.getElementById(i); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  var rs = function (n) { return '₹' + n.toLocaleString('en-IN'); };
  var cur = ITEMS[ITEMS.length - 1], busy = false, last = null;

  $('items').innerHTML = ITEMS.map(function (x) {
    var tag = x.price === null ? '<em>Price to be added</em>' : x.price ? rs(x.price) : '';
    return '<label class="opt"><input type="radio" name="item" value="' + x.id + '"' + (x === cur ? ' checked' : '') + '><span><b>' + x.name + '</b><small>' + x.about + '</small></span><strong>' + tag + '</strong></label>';
  }).join('');
  if (PRETEND) bar('Test page. No money is taken and nothing you type is sent. Packages and prices are not final.');
  if (!PAY_URL && LIVE) { $('form').hidden = true; $('soon').hidden = false; }

  function bar(t) { $('bar-t').textContent = t; $('bar').hidden = false; $('r-test').hidden = false; }
  function who() { return document.querySelector('[name=who]:checked').value; }
  function total() { return cur.price === 0 ? +$('amt').value || 0 : cur.price || 0; }
  function draw() {
    $('own').hidden = cur.price !== 0; $('pr').hidden = who() !== 'parent';
    var t = total(); $('s-n').textContent = cur.name; $('s-t').textContent = rs(t); $('go').textContent = t ? 'Pay ' + rs(t) : 'Pay';
  }
  function show(v) { all('main>section').forEach(function (s) { s.hidden = s.id !== 'v-' + v; }); scrollTo(0, 0); var h = document.querySelector('#v-' + v + ' h1'); h.tabIndex = -1; h.focus({ preventScroll: true }); }
  function setErr(id, m) { $('e-' + id).textContent = m || ''; $(id).setAttribute('aria-invalid', m ? 'true' : 'false'); return m ? $(id) : null; }
  function phone() { var p = $('phone').value.replace(/\D/g, ''); if (/^0[6-9]\d{9}$/.test(p)) p = p.slice(1); if (/^[6-9]\d{9}$/.test(p)) p = '91' + p; return p; }

  function check() {
    var t = total(), p = phone(), bad = [
      cur.price === 0 && setErr('amt', !t ? 'Enter the amount.' : t > MAX ? 'The most you can pay here at once is ' + rs(MAX) + '.' : ''),
      setErr('student', $('student').value.trim().length < 2 ? "Enter the student's name." : ''),
      setErr('parent', who() === 'parent' && $('parent').value.trim().length < 2 ? "Enter the parent or guardian's name." : ''),
      setErr('phone', p.length < 11 || p.length > 15 ? 'Enter a 10-digit number, or add the country code.' : ''),
      setErr('email', /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test($('email').value.trim()) ? '' : 'Enter a valid email.')
    ].filter(Boolean);
    var m = cur.price === null ? 'The price for this is not added yet. Please choose another option.' : bad.length ? 'Please check the boxes marked in red.' : !$('ok').checked ? 'Please tick the box above to continue.' : '';
    $('err').textContent = m;
    if (bad[0]) bad[0].focus(); else if (m && cur.price !== null) $('ok').focus();
    return !m;
  }
  function post(o) {
    return fetch(PAY_URL, { method: 'POST', body: JSON.stringify(o) }).then(function (r) { return r.json(); });
  }
  function fill(id) {
    all('.x-n').forEach(function (e) { e.textContent = last.item; }); all('.x-t').forEach(function (e) { e.textContent = rs(last.amount); });
    $('r-s').textContent = last.student; $('r-p').textContent = $('c-p').textContent = id || '';
    $('r-d').textContent = new Date().toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
    var t = (PRETEND ? 'TEST. ' : '') + 'Hi, payment to UniSmart Admits\nFor: ' + last.item + '\nStudent: ' + last.student + '\nAmount: ' + rs(last.amount) + '\n' + (id ? 'Payment ID: ' + id : 'The payment did not go through');
    all('.wal').forEach(function (a) { a.href = 'https://wa.me/918108772314?text=' + encodeURIComponent(t); });
  }
  function idle(m) { busy = false; $('go').disabled = false; draw(); $('err').textContent = m || ''; }
  function loadRzp() {
    if (window.Razorpay) return Promise.resolve();
    return new Promise(function (ok, no) { var s = document.createElement('script'); s.src = 'https://checkout.razorpay.com/v1/checkout.js'; s.onload = ok; s.onerror = function () { s.remove(); no(new Error('load')); }; document.head.appendChild(s); });
  }

  function pay() {
    busy = true; $('go').disabled = true; $('go').textContent = 'Opening secure payment…';
    var body = { pay: 'order', item: cur.id, amount: total(), who: who(), student: $('student').value.trim(), parent: who() === 'parent' ? $('parent').value.trim() : '', phone: phone(), email: $('email').value.trim(), agree: true };
    Promise.all([post(body), loadRzp()]).then(function (a) {
      var o = a[0]; if (!o || !o.ok) throw new Error('order');
      if (/^rzp_test_/.test(o.key)) bar('Razorpay test mode. No real money is taken.');
      last.amount = o.amount / 100;
      var done = false, failed = false;
      var z = new window.Razorpay({
        key: o.key, order_id: o.order, amount: o.amount, currency: 'INR', name: 'UniSmart Admits', description: last.item,
        prefill: { name: body.parent || body.student, contact: '+' + body.phone, email: body.email }, theme: { color: '#AC070D' },
        handler: function (r) {
          done = true; $('go').textContent = 'Confirming your payment…'; fill(r.razorpay_payment_id);
          var msg = { pay: 'verify', order: o.order, payment: r.razorpay_payment_id, signature: r.razorpay_signature };
          post(msg).catch(function () { return new Promise(function (k) { setTimeout(k, 2000); }).then(function () { return post(msg); }); })
            .then(function (v) { idle(); show(v && v.ok ? 'paid' : 'check'); }, function () { idle(); show('check'); });
        },
        modal: { ondismiss: function () { if (done) return; fill(''); idle(failed ? '' : 'The payment window was closed before a payment was confirmed. If money left your account, WhatsApp us before paying again.'); if (failed) show('failed'); } }
      });
      z.on('payment.failed', function () { failed = true; });
      z.open();
    }).catch(function () { idle('We could not open the payment window. No money was taken. Please try again, or WhatsApp us.'); });
  }

  $('items').addEventListener('change', function (e) { cur = ITEMS.filter(function (x) { return x.id === e.target.value; })[0]; $('err').textContent = ''; draw(); });
  $('amt').addEventListener('input', function (e) { e.target.value = e.target.value.replace(/\D/g, '').replace(/^0+/, ''); draw(); });
  $('form').addEventListener('input', function (e) { if (e.target.getAttribute('aria-invalid') === 'true') setErr(e.target.id, ''); $('err').textContent = ''; });
  all('[name=who]').forEach(function (r) { r.addEventListener('change', draw); });
  $('form').addEventListener('submit', function (e) {
    e.preventDefault(); if (busy || !check()) return;
    last = { item: cur.name, amount: total(), student: $('student').value.trim() };
    if (PRETEND) { fill(''); show('window'); } else if (PAY_URL) pay();
  });
  $('t-ok').addEventListener('click', function () { fill('TEST-0001'); show('paid'); });
  $('t-no').addEventListener('click', function () { fill(''); show('failed'); });
  all('.back').forEach(function (b) { b.addEventListener('click', function () { show('pay'); }); });
  draw();
})();
