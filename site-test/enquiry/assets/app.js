/* UniSmart Admits enquiry page, v9 (13 Dec 2026): under-18 step. The form first asks "Is the student 18 or older?".
 *   Yes = the student ticks the consent box. No = a parent/guardian gives name + mobile and ticks their own box.
 *   Fields unlock only after that. Each save carries age, parent name, parent mobile and the parent's tick time.
 * v8 (consent first, 3 Dec 2026).
 * DPDP: the consent box sits at the TOP and every field stays locked until it is ticked, so nothing is typed or saved before consent.
 * - after the tick, a row is saved as soon as the number is complete ("Partial (left form)") and updated on Submit ("New")
 * - each saved row carries consent = Yes, the time it was given and the wording version (CONSENT_VER)
 * - unticking the box stops any further saving
 * - location: only when they tap "Find for me" (phone GPS), which also picks the nearest branch.
 *   The rough city from the internet connection is looked up only after the tick.
 * - saves wait on the phone (outbox) when there's no network, and are sent later; nothing is dropped
 * - spam guard: max 10 different numbers a minute per phone, hidden bot trap
 * Change CONSENT_VER whenever the consent sentence in index.html changes.
 */
(function () {
  var EXEC = window.USA_PREVIEW ? '' : 'https://script.google.com/macros/s/AKfycbyAn6Qen6Fv8gFO_hShxO6vNw-QiLlLMx7Of1HcnGBABBVheT2uyEynhe9NlkbEso6Jog/exec';
  var CONSENT_VER = 'v3-13Dec2026'; // v3: age question first; under-18 needs the parent's name, mobile and tick
  var RATE_MAX = 10, RATE_MS = 60000;
  /* Rough branch spots, used only to pick the nearest one after "Find for me". Over 60 km away = Online. */
  var BRANCHES = [['BKC (HQ)', 19.0653, 72.8655], ['Andheri', 19.1197, 72.8468], ['Ghatkopar', 19.0860, 72.9081],
    ['Churchgate', 18.9353, 72.8270], ['Thane', 19.2183, 72.9781], ['Virar', 19.4559, 72.8114]];

  var Q = (function () { try { return new URLSearchParams(location.search); } catch (e) { return { get: function () { return ''; } }; } })();
  var SOURCE = (Q.get('src') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 30);

  /* parent page sits beside the form, so the link follows whichever address the form is on */
  var PARENT = location.origin + location.pathname.replace(/[^\/]*$/, '') + 'parent/';

  function $(i) { return document.getElementById(i); }
  function newId() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 8); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function store(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  var ID = newId(), savedNum = '', firstSent = false, done = false;
  var countries = [], courses = [], intake = '', timer = null, lastSent = '';
  var LOC = '', GPS = '', CONSENT_AT = '', ipAsked = false, AGE = '', P_AT = '', wasOn = false;

  function pphone() { return $('pphone').value.replace(/\D/g, ''); }
  function minor() { return AGE === 'Under 18'; }
  function agreed() {
    if (AGE === '18+') return $('consent').checked;
    if (minor()) return $('pconsent').checked && !!$('pname').value.trim() && /^[6-9]\d{9}$/.test(pphone());
    return false;
  }
  function cc() { return $('cc').value; }
  function lim() { return (cc() === '' || cc() === '91') ? 10 : 15; }
  function phone() { return $('phone').value.replace(/\D/g, ''); }
  function valid() { var n = phone().length; return lim() === 10 ? n === 10 : (n >= 6 && n <= 15); }
  function data(final) {
    return { id: ID, cc: cc(), phone: phone(), name: $('name').value.trim(), city: '',
      course: courses.join(', '), country: countries.join(', '), intake: intake, branch: $('branch').value,
      source: SOURCE, loc: LOC, gps: GPS, hp: ($('hp') || {}).value || '',
      consent: agreed() ? 'Yes' : '', consent_at: minor() ? P_AT : CONSENT_AT, consent_ver: CONSENT_VER, final: !!final,
      age: AGE, parent_name: minor() ? $('pname').value.trim() : '', parent_phone: minor() ? pphone() : '',
      parent_consent: minor() && agreed() ? 'Yes' : '', parent_consent_at: minor() ? P_AT : '' };
  }

  /* ---------- outbox: every save is kept on the phone until it has gone out ---------- */
  function outbox() { return load('usa_outbox', {}); }
  function put(p) { var o = outbox(); o[p.id] = p; store('usa_outbox', o); count(p.id); }
  function drop(p) { var o = outbox(); if (o[p.id] && o[p.id].t === p.t) { delete o[p.id]; store('usa_outbox', o); } status(); }

  var DAY = 'usa_saved_' + new Date().toISOString().slice(0, 10);
  function count(id) { var d = load(DAY, {}); if (!d[id]) { d[id] = 1; store(DAY, d); } status(); }
  function status() {
    var el = $('saved'); if (!el) return;
    var n = Object.keys(load(DAY, {})).length, w = Object.keys(outbox()).length;
    if (!n && !w) { el.style.display = 'none'; return; }
    var e = n + (n === 1 ? ' entry' : ' entries') + ' saved today on this phone';
    el.className = (!navigator.onLine || w) ? 'off' : '';
    el.textContent = !navigator.onLine ? '📴 Offline · ' + e + '. ' + (w ? w + ' will send when the internet is back.' : '')
      : w ? '⏳ ' + e + ' · ' + w + ' sending...' : '✓ ' + e;
    el.style.display = 'block';
  }
  window.addEventListener('offline', status);
  function admit(id) {
    var a = load('usa_admitted', {}), now = Date.now();
    if (a[id]) return true;
    var recent = 0;
    for (var k in a) { if (now - a[k] > 86400000) delete a[k]; else if (now - a[k] < RATE_MS) recent++; }
    if (recent >= RATE_MAX) { store('usa_admitted', a); return false; }
    a[id] = now; store('usa_admitted', a); return true;
  }
  function post(p, cb) {
    if (!EXEC) { drop(p); cb && cb(true); return; } // preview: nothing leaves the phone
    fetch(EXEC, { method: 'POST', mode: 'no-cors', credentials: 'omit', keepalive: !p.final,
      headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(p) })
      .then(function () { drop(p); cb && cb(true); })
      .catch(function () { cb && cb(false); });
  }
  var flushing = false;
  function flush() {
    if (flushing) return; var o = outbox(), list = [];
    for (var k in o) { if (o[k].consent === 'Yes') list.push(o[k]); else delete o[k]; } // old saves made before consent are never sent
    store('usa_outbox', o);
    if (!list.length) return;
    flushing = true; list.sort(function (a, b) { return a.t - b.t; });
    var left = list.length;
    list.forEach(function (p) {
      if (!admit(p.id)) { if (--left === 0) flushing = false; return; }
      post(p, function () { if (--left === 0) flushing = false; });
    });
  }
  window.addEventListener('online', function () { status(); flush(); });
  setInterval(flush, 15000);

  function send(final, cb) {
    if (!agreed()) { cb && cb(false); return; }
    var d = data(final), key = JSON.stringify(d);
    if (!final && key === lastSent) return; lastSent = key;
    d.t = Date.now(); put(d);
    if (!admit(d.id)) { cb && cb(true); return; }
    post(d, function (ok) { if (!ok) lastSent = ''; cb && cb(true); });
  }
  function soon() {
    if (!agreed() || !valid() || done) return; clearTimeout(timer); var k = phone();
    if (savedNum && k.indexOf(savedNum) !== 0 && savedNum.indexOf(k) !== 0) { ID = newId(); firstSent = false; lastSent = ''; }
    if (!firstSent) { firstSent = true; savedNum = k; send(false); return; }
    savedNum = k; timer = setTimeout(function () { send(false); }, 700);
  }
  function beacon() {
    if (!agreed() || !valid() || done) return; clearTimeout(timer);
    var d = data(false), key = JSON.stringify(d); if (key === lastSent) return; lastSent = key;
    d.t = Date.now(); put(d);
    if (!admit(d.id)) return;
    try { if (!EXEC) { drop(d); return; } if (navigator.sendBeacon && navigator.sendBeacon(EXEC, new Blob([JSON.stringify(d)], { type: 'text/plain;charset=utf-8' }))) return; } catch (e) {}
    post(d);
  }
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') beacon(); });
  window.addEventListener('pagehide', beacon);

  /* ---------- consent box ---------- */
  function istNow() {
    try { return new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata', day: 'numeric', month: 'short', year: 'numeric', hour: 'numeric', minute: '2-digit' }) + ' IST'; }
    catch (e) { return new Date().toISOString(); }
  }
  function gate() {
    var on = agreed();
    $('go').disabled = !on;
    $('fields').disabled = !on; $('lockw').classList.toggle('locked', !on);
    $('tip').textContent = on ? 'Your consent is saved with the date and time'
      : !AGE ? 'Answer the age question at the top to start'
      : minor() ? "Add the parent or guardian's name and mobile, and tick their box to start" : 'Tick the box at the top to start';
    if (on && !wasOn) { lastSent = ''; roughArea(); if (!phone()) setTimeout(function () { try { $('phone').focus(); } catch (e) {} }, 50); soon(); }
    if (!on) clearTimeout(timer);
    wasOn = on;
  }
  $('age').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    [].forEach.call($('age').querySelectorAll('button'), function (x) { x.classList.toggle('on', x === b); x.setAttribute('aria-checked', x === b ? 'true' : 'false'); });
    AGE = b.getAttribute('data-v'); lastSent = '';
    $('ckw').hidden = AGE !== '18+'; $('pw').hidden = !minor();
    gate();
  });
  $('consent').addEventListener('change', function () { CONSENT_AT = $('consent').checked ? istNow() : ''; gate(); });
  $('pconsent').addEventListener('change', function () { P_AT = $('pconsent').checked ? istNow() : ''; gate(); });
  $('pname').addEventListener('input', gate);
  $('pphone').addEventListener('input', function () {
    var p = $('pphone'), c = p.value.replace(/\D/g, '');
    if (c.length === 12 && c.indexOf('91') === 0) c = c.slice(2);
    c = c.slice(0, 10); if (c !== p.value) p.value = c;
    $('ppmsg').innerHTML = c.length === 10 && !/^[6-9]/.test(c) ? '<span class="err">Please enter a valid Indian mobile number.</span>' : '';
    gate();
  });
  /* Send to my parent on WhatsApp (pl-v1, 14 Dec 2026): opens the student's WhatsApp to the parent with a confirm link */
  var PWA_FOR = '', PWA_K = '';
  function rid() { var a = new Uint8Array(14), t = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789', o = ''; crypto.getRandomValues(a); for (var i = 0; i < a.length; i++) o += t[a[i] % 56]; return o; }
  function pwaSet() {
    var c = pphone(), ok = /^[6-9]\d{9}$/.test(c);
    $('pwa').hidden = !ok; if (!ok) { $('pwan').textContent = ''; return; }
    if (PWA_FOR !== c) { PWA_FOR = c; PWA_K = 'p.' + rid(); $('pwan').textContent = ''; }
    $('pwa').href = 'https://wa.me/91' + c + '?text=' + encodeURIComponent("Hi, I'm enquiring with UniSmart Admits (study abroad counselling, Mumbai). Because I'm under 18, they need a parent's OK before they call. Please confirm with one tap: " + PARENT + "?k=" + PWA_K);
  }
  $('pphone').addEventListener('input', pwaSet);
  $('pwa').addEventListener('click', function () {
    if (EXEC) try { fetch(EXEC, { method: 'POST', mode: 'no-cors', credentials: 'omit', keepalive: true, headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify({ pc: 1, op: 'mk', k: PWA_K, pphone: pphone(), pname: $('pname').value.trim(), child: $('name').value.trim(), src: 'enquiry form', when: '' }) }).catch(function () {}); } catch (e) {}
    $('pwan').textContent = 'Sent it? Your parent can confirm from that link. Carry on with this form.';
  });

  /* tapping the locked fields points them to the step they still need */
  $('lockw').addEventListener('click', function () {
    if (agreed()) return; var w = !AGE ? $('agew') : minor() ? $('pckw') : $('ckw');
    w.classList.remove('nudge'); void w.offsetWidth; w.classList.add('nudge'); setTimeout(function () { w.classList.remove('nudge'); }, 900);
  });
  $('consent').checked = false; $('pconsent').checked = false; gate(); // consent is always given fresh on this visit

  /* ---------- phone ---------- */
  function check(e) {
    var p = $('phone'), c = p.value.replace(/\D/g, '');
    if (c.length === 12 && c.indexOf('91') === 0 && (cc() === '' || cc() === '91')) { $('cc').value = '91'; showCode(); c = c.slice(2); }
    if (c.length > lim() && !(e && e.inputType === 'insertFromPaste') && !p.classList.contains('over')) c = c.slice(0, lim());
    if (c !== p.value) p.value = c;
    var m = $('pmsg'), over = c.length > lim(); p.classList.toggle('over', over);
    m.innerHTML = over ? '<span class="err">Enter ' + lim() + ' digits only' + (lim() === 10 ? '' : ' (max)') + '.</span>' : '';
    if (valid()) need('phw', false);
    soon();
  }
  $('phone').addEventListener('input', check);
  function flagSrc(f) { return (window.FLAG_URIS && window.FLAG_URIS[f]) || 'assets/flags/' + f + '.svg'; }
  function showCode() { // small flag pictures, because Windows browsers don't draw flag emoji
    var o = $('cc').options[$('cc').selectedIndex]; if (!o) return;
    $('ccflag').src = flagSrc(o.getAttribute('data-f')); $('cctxt').textContent = '+' + o.value;
  }
  showCode();
  $('cc').addEventListener('change', function (e) { showCode(); check(e); });
  $('name').addEventListener('input', function () { if ($('name').value.trim()) need('name', false); soon(); });
  $('name').addEventListener('blur', soon);

  /* ---------- branch dropdown ---------- */
  function shade(s) { s.classList.toggle('empty', !s.value); }
  shade($('branch'));
  $('branch').addEventListener('change', function () { shade($('branch')); soon(); });

  /* ---------- start year ---------- */
  $('intake').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    [].forEach.call($('intake').querySelectorAll('button'), function (x) { x.classList.remove('on'); x.setAttribute('aria-checked', 'false'); });
    b.classList.add('on'); b.setAttribute('aria-checked', 'true'); intake = b.textContent;
    need('intake', false); soon();
  });

  /* ---------- course + country: slide-up sheet with chips, pick any ---------- */
  function picker(btnId, sheetId, chipsId, okId, list) {
    function show() { $(btnId).textContent = list.length ? list.join(', ') : 'Choose'; $(btnId).classList.toggle('empty', !list.length); }
    show();
    $(btnId).addEventListener('click', function () { $(sheetId).hidden = false; });
    $(chipsId).addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var notSure = b.textContent === 'Not sure yet';
      [].forEach.call($(chipsId).querySelectorAll('button'), function (x) {
        if (x !== b && (notSure || x.textContent === 'Not sure yet')) x.classList.remove('on');
      });
      b.classList.toggle('on');
      list.length = 0;
      [].forEach.call($(chipsId).querySelectorAll('.on'), function (x) { list.push(x.textContent); });
    });
    function close() { $(sheetId).hidden = true; show(); if (list.length) need(btnId, false); soon(); }
    $(okId).addEventListener('click', close);
    $(sheetId).addEventListener('click', function (e) { if (e.target === $(sheetId)) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !$(sheetId).hidden) close(); });
  }
  picker('course', 'csheet', 'courses', 'csheetok', courses);
  picker('country', 'sheet', 'countries', 'sheetok', countries);

  /* ---------- location ---------- */
  function roughArea() { // only after the consent tick
    if (ipAsked) return; ipAsked = true;
    function set(a) { var t = a.filter(function (x) { return x; }).join(', '); if (t) { LOC = t.slice(0, 120); soon(); } }
    fetch('https://ipapi.co/json/').then(function (r) { return r.json(); }).then(function (j) { if (j.error) throw 0; set([j.city, j.region, j.country_name]); })
      .catch(function () { fetch('https://get.geojs.io/v1/ip/geo.json').then(function (r) { return r.json(); }).then(function (j) { set([j.city, j.region, j.country]); }).catch(function () {}); });
  }
  function km(a1, o1, a2, o2) {
    var r = Math.PI / 180, x = (o2 - o1) * r * Math.cos((a1 + a2) / 2 * r), y = (a2 - a1) * r;
    return Math.sqrt(x * x + y * y) * 6371;
  }
  function nearest(la, lo) {
    var best = null, d = 1e9;
    BRANCHES.forEach(function (b) { var k = km(la, lo, b[1], b[2]); if (k < d) { d = k; best = b[0]; } });
    return d > 60 ? 'Online' : best;
  }
  var fb = $('findme');
  if (!navigator.geolocation) fb.style.display = 'none';
  fb.addEventListener('click', function () {
    fb.disabled = true; fb.textContent = '📍 Finding...'; $('gmsg').textContent = '';
    navigator.geolocation.getCurrentPosition(function (pos) {
      var la = pos.coords.latitude, lo = pos.coords.longitude, ll = ' (' + la.toFixed(5) + ', ' + lo.toFixed(5) + ')';
      $('branch').value = nearest(la, lo); shade($('branch'));
      fb.disabled = false; fb.textContent = '✓ Found'; fb.classList.add('ok');
      function fin(t) { GPS = ((t || '') + ll).trim(); lastSent = ''; soon(); }
      fetch('https://api.bigdatacloud.net/data/reverse-geocode-client?latitude=' + la.toFixed(5) + '&longitude=' + lo.toFixed(5) + '&localityLanguage=en')
        .then(function (r) { return r.json(); })
        .then(function (j) { fin([j.locality, j.city, j.principalSubdivision].filter(function (x, i, a) { return x && a.indexOf(x) === i; }).join(', ')); })
        .catch(function () { fin(''); });
    }, function () {
      fb.disabled = false; fb.textContent = '📍 Find for me';
      $('gmsg').textContent = 'Location is off. Please pick a branch from the list.';
    }, { enableHighAccuracy: true, timeout: 15000, maximumAge: 300000 });
  });

  /* ---------- submit ---------- */
  function need(id, on) { var el = $(id); while (el && !el.classList.contains('f')) el = el.parentNode; if (el) el.classList.toggle('need', on); }
  $('f').addEventListener('submit', function (e) {
    e.preventDefault();
    if (!agreed()) return;
    var first = null;
    function miss(ok, id, focus) { need(id, !ok); if (!ok && !first) first = focus || id; }
    miss(valid(), 'phw', 'phone');
    miss(!!$('name').value.trim(), 'name');
    miss(courses.length > 0, 'course');
    miss(countries.length > 0, 'country');
    miss(!!intake, 'intake');
    if (!valid()) $('pmsg').innerHTML = '<span class="err">' + (phone().length > lim() ? 'Enter ' + lim() + ' digits only.' : 'Please enter the full mobile number.') + '</span>';
    if (first) { var f = $(first); if (f.focus) f.focus(); if (f.scrollIntoView) f.scrollIntoView({ block: 'center', behavior: 'smooth' }); return; }
    clearTimeout(timer); $('go').disabled = true; $('go').textContent = 'Saving...';
    send(true, function () {
      done = true;
      $('card').innerHTML = '<div class="done"><div style="font-size:44px">🎉</div><h2>Thank you, ' + $('name').value.trim().replace(/[<>&"]/g, '') +
        '!</h2><p>' + (minor() ? 'A UniSmart counsellor will call your parent or guardian within 24 hours.' : 'A UniSmart counsellor will call you within 24 hours.') + '</p><a class="wa" href="https://wa.me/918108772314?text=Hi%20UniSmart%2C%20I%20just%20filled%20the%20enquiry%20form">Chat on WhatsApp now</a></div>';
    });
  });

  /* ---------- slide-up pictures: changeable from the "Form Settings" tab in the Enquiry Log ----------
   * Blank cells = the built-in faint cap and plane. Last settings are remembered on the phone so the sheet opens instantly. */
  var LOOKS = null;
  function bg(id, url, k) {
    var sh = $(id).querySelector('.sh');
    if (/^https:\/\//.test(url || '')) { sh.style.backgroundImage = 'url("' + url.replace(/["\\]/g, '') + '")'; sh.classList.add('custom'); }
    else { sh.style.backgroundImage = ''; sh.classList.remove('custom'); }
    k = Number(k); if (k >= 5 && k <= 60) sh.style.setProperty('--fade', String(1 - k / 100)); else sh.style.removeProperty('--fade');
  }
  /* Countries slide-up: picture of the last picked country that has one, else the general Countries picture, else the plane.
   * A country's picture is only downloaded when that country is picked. */
  function countryLook() {
    var s = LOOKS || {}, pics = s.countryImages || {}, url = s.countryImage;
    for (var i = countries.length - 1; i >= 0; i--) if (pics[countries[i]]) { url = pics[countries[i]]; break; }
    bg('sheet', url, s.countryStrength || s.strength);
  }
  function looks(s) {
    if (!s) return; LOOKS = s;
    bg('csheet', s.courseImage, s.courseStrength || s.strength);
    countryLook();
  }
  $('countries').addEventListener('click', function (e) { if (e.target.closest('button')) countryLook(); });
  looks(load('usa_looks', null));
  if (EXEC) fetch(EXEC + '?settings=1' + (/unismartadmits\.com$/.test(location.hostname) ? '' : '&env=test'), { credentials: 'omit' }).then(function (r) { return r.json(); })
    .then(function (s) { if (s && s.ok) { store('usa_looks', s); looks(s); } }).catch(function () {});

  /* keep ?src= when someone opens the privacy or remove page and comes back to the form */
  if (SOURCE) [].forEach.call(document.querySelectorAll('a[href="privacy.html"],a[href="remove.html"]'), function (a) { a.href += '?src=' + SOURCE; });

  status(); flush(); // send anything left on this phone from earlier (consented saves only)
})();
