/* Media Manager: shows the photos chosen in the Media Manager (media/) on every page.
 * Loads before site.js and edw.js. If nothing was changed, or the server can't be reached, the page keeps its built-in photos.
 * A saved change is only used when the section still has the same built-in photos as when it was saved.
 * ?mm=1 inside the Media Manager's own preview frame: nothing is fetched, the manager calls USMedia.apply(). */
(function () {
  var EXEC = 'https://script.google.com/macros/s/AKfycbyAn6Qen6Fv8gFO_hShxO6vNw-QiLlLMx7Of1HcnGBABBVheT2uyEynhe9NlkbEso6Jog/exec';
  var ENV = /unismartadmits\.com$/.test(location.hostname) ? 'live' : 'test', KEY = 'us_media_' + ENV, FRESH = 3e5;
  var ROOT = (document.currentScript && document.currentScript.src || '').replace(/assets\/media\.js.*$/, '');
  var LIST = 'gal,sn,pp,ab';

  function slug(p) { p = String(p).split('/').pop().replace(/\.html$/, ''); return p || 'index'; }
  function base(src) { return String(src).split('/').pop().replace(/\?.*$/, '').replace(/\.\w+$/, '').replace(/-sq$/, ''); }
  function near(el, q) { return el.closest(q); }

  /* one photo = one unit: the box that goes away when the photo is removed */
  function unit(img) {
    var x;
    if (x = near(img, '.hx-slide')) return ['hx', x];
    if (x = near(img, '.sx-card')) return ['sx', x];
    if (x = near(img, '.gal figure')) return ['gal', x];
    if (x = near(img, '.sn-c')) return ['sn', x];
    if (x = near(img, '.pp-c')) return ['pp', x];
    if (near(img, '.ab-pics')) return ['ab', img];
    if (x = near(img, '.zz')) return ['zz', img];
    if (x = near(img, '.ph-pic,.rx-pic,.stk-pic')) return [/ph-pic/.test(x.className) ? 'top' : /rx/.test(x.className) ? 'deep' : 'stk', x];
    if (near(img, '.cta2')) return ['cta', img];
    return ['one', img];
  }
  function scan(doc, page) {
    var out = [], n = 0;
    [].forEach.call(doc.querySelectorAll('section'), function (s) {
      var u = [].filter.call(s.querySelectorAll('img'), function (i) { return /^assets\/img\//.test(i.getAttribute('src') || ''); }).map(function (img) {
        var t = unit(img), f = img.closest('figure'), b = f && f.querySelector('figcaption b'), sp = f && f.querySelector('figcaption span'), fc = f && f.querySelector('figcaption');
        var card = t[0] === 'sx' ? t[1].querySelector('.who b') : t[0] === 'zz' ? img.closest('.zz').querySelector('h3') : t[0] === 'hx' ? t[1].querySelector('h1') : null;
        return { type: t[0], el: t[1], img: img, src: img.getAttribute('src'), base: base(img.getAttribute('src')), alt: img.alt, cap: b ? b.textContent : fc ? fc.textContent : '', sub: sp ? sp.textContent : '',
          title: card ? card.textContent.trim() : '', video: !!img.closest('[data-video]') };
      });
      if (!u.length) return;
      var h = s.querySelector('h1,h2');
      out.push({ key: slug(page) + '#' + n++, type: u[0].type, title: h ? h.textContent.trim() : '', sig: u.map(function (x) { return x.base; }), units: u, el: s });
    });
    return out;
  }

  function ok(u) { return /^https:\/\/lh3\.googleusercontent\.com\/d\/[\w-]+=w\d+$/.test(u) || /^assets\/img\/[\w-]+\.\w+$/.test(u) || /^card\/([\w-]+\/)?[\w-]+\.\w+$/.test(u) || (PREVIEW && /^(data:image\/|blob:)/.test(u)); }
  function full(u) { return /^(assets|card)\//.test(u) ? ROOT + u : u; }
  function paint(el, img, it, orig) { // it = {u,c,s}
    if (it.u && ok(it.u)) { img.src = full(it.u); img.removeAttribute('srcset'); img.style.objectFit = 'cover'; img.onerror = function () { img.onerror = null; if (orig) img.src = orig; else el.remove(); }; }
    var fc = el.querySelector && el.querySelector('figcaption');
    if (fc && (it.c != null || it.s != null)) {
      var b = fc.querySelector('b'), s = fc.querySelector('span');
      if (b) { if (it.c != null) b.textContent = it.c; if (s && it.s != null) s.textContent = it.s; } else if (it.c != null) fc.textContent = it.c;
      fc.style.display = fc.textContent.trim() ? '' : 'none';
    }
    if (it.c) img.alt = it.c;
  }

  var secs = [], PREVIEW = false, last = {};
  function reset(s) {
    if (s.added) s.added.forEach(function (e) { e.remove(); }); s.added = [];
    s.units.forEach(function (u) {
      u.img.onerror = null; if (u.img.getAttribute('src') !== u.src) u.img.src = u.src; u.img.alt = u.alt; u.img.style.objectFit = '';
      var fc = u.el.querySelector && u.el.querySelector('figcaption');
      if (fc) { var b = fc.querySelector('b'), sp = fc.querySelector('span'); if (b) { b.textContent = u.cap; if (sp) sp.textContent = u.sub; } else fc.textContent = u.cap; fc.style.display = ''; }
      if (s.mark && u.el.parentNode !== s.mark.parentNode) s.mark.parentNode.insertBefore(u.el, s.mark);
      else if (s.mark) s.mark.parentNode.insertBefore(u.el, s.mark);
      u.el.style.display = ''; var g = u.el.parentNode; if (g) g.classList.remove('mm-solo');
    });
    if (s.big) s.units.forEach(function (u, i) { u.el.classList.toggle('g-big', i === 0); });
    s.el.style.display = '';
  }
  function applySec(s, v) {
    var list = LIST.indexOf(s.type) >= 0 || s.type === 'hx' || s.type === 'sx';
    if (list && !s.mark) { // remembers where the photos sit, so they can leave and come back
      var L = s.units[s.units.length - 1].el; s.mark = document.createComment(''); L.parentNode.insertBefore(s.mark, L.nextSibling);
      s.big = s.type === 'gal'; s.tpl = s.units[s.units.length > 1 ? 1 : 0].el.cloneNode(true);
      [s.tpl].concat([].slice.call(s.tpl.querySelectorAll('*'))).forEach(function (e) { e.removeAttribute('data-a'); e.removeAttribute('style'); e.removeAttribute('id'); e.classList.remove('g-big'); });
    }
    reset(s);
    if (!v || v.b.join() !== s.sig.join()) return;
    var used = {}, order = [];
    v.items.forEach(function (it) {
      var u = it.i != null && s.units[it.i];
      if (u) { used[it.i] = 1; paint(u.el, u.img, it, u.src); order.push(u.el); return; }
      if (!it.n || !s.tpl || s.type === 'hx' || s.type === 'sx') return;
      var c = s.tpl.cloneNode(true), img = c.tagName === 'IMG' ? c : c.querySelector('img'); img.alt = ''; img.src = ''; img.removeAttribute('loading');
      var f = c.querySelector && c.querySelector('figcaption'); if (f) { var sp = f.querySelector('span'); if (sp) sp.textContent = ''; }
      paint(c, img, { u: it.u, c: it.c || '', s: it.s || '' }, ''); s.added.push(c); order.push(c);
    });
    s.units.forEach(function (u, i) {
      if (used[i]) return;
      if (list) u.el.remove(); else { u.el.style.display = 'none'; if (/^(top|cta|zz|stk|deep)$/.test(s.type)) u.el.parentNode.classList.add('mm-solo'); }
    });
    if (list) {
      order.forEach(function (e) { s.mark.parentNode.insertBefore(e, s.mark); });
      if (s.big) order.forEach(function (e, i) { e.classList.toggle('g-big', i === 0); });
      if (!order.length) s.el.style.display = 'none'; // an empty gallery is not shown at all
      if (s.type === 'hx') { var d = document.getElementById('hx-dots'); if (d) [].forEach.call(d.children, function (b, i) { b.style.display = i < order.length ? '' : 'none'; }); }
    }
  }
  var CARD = null;
  function applyCard(c) {
    if (!CARD) return; c = c || {};
    Object.keys(CARD).forEach(function (k) {
      var x = CARD[k]; if (!x) return; var u = c[k];
      x.img.onerror = null; x.img.style.display = u === '' ? 'none' : '';
      if (u && ok(u)) { x.img.src = full(u); x.img.onerror = function () { x.img.onerror = null; x.img.src = x.src; }; } else if (x.img.getAttribute('src') !== x.src) x.img.src = x.src;
    });
  }
  function apply(d) {
    d = d || {}; var w = d.web || {}, moved = false;
    secs.forEach(function (s) { var v = w[s.key] || null, j = JSON.stringify(v); if (j === (last[s.key] || 'null')) return; last[s.key] = j; moved = true; try { applySec(s, v); } catch (e) { try { reset(s); } catch (x) {} } });
    applyCard(d.card);
    if (moved && window.ScrollTrigger) setTimeout(function () { try { ScrollTrigger.refresh(); } catch (e) {} }, 60);
  }

  window.USMedia = { scan: scan, apply: apply, slug: slug, base: base, sections: function () { return secs; } };
  if (!document.currentScript || document.currentScript.dataset.lib) return; // the Media Manager only borrows scan()

  var css = document.createElement('style');
  css.textContent = '.mm-solo{grid-template-columns:1fr!important}';
  document.head.appendChild(css);
  secs = scan(document, location.pathname);
  var f = document.querySelector('.profile img[src="founder.webp"],.profile img[src="photo.webp"]'), l = document.querySelector('header .logo[src$="logo.png"]');
  if (f && l) { // card/ is the founder's card, card/<name>/ is a team member's
    var who = (location.pathname.match(/\/card\/([a-z]+)\//) || [])[1] || 'founder';
    CARD = { logo: { img: l, src: l.getAttribute('src') } }; CARD[who] = { img: f, src: f.getAttribute('src') };
  }
  if (!secs.length && !CARD) return;

  try { PREVIEW = window.top !== window && /[?&]mm=1/.test(location.search) && !!window.parent.USMediaManager; } catch (e) {}
  if (PREVIEW) {
    css.textContent += 'a,button,input,select,textarea,label{pointer-events:none!important}#toast,.wa-float,.toast{display:none!important}[data-a]{opacity:1!important;transform:none!important;transition:none!important}';
    return;
  }
  var c = null; try { c = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  if (c && c.d) apply(c.d);
  if (c && Date.now() - c.t < FRESH && !/[?&]fresh/.test(location.search)) return;
  fetch(EXEC + '?media=' + ENV, { credentials: 'omit' }).then(function (r) { return r.json(); }).then(function (j) {
    if (!j || !j.ok) return;
    var d = { web: j.web || {}, card: j.card || {} };
    try { localStorage.setItem(KEY, JSON.stringify({ t: Date.now(), d: d })); } catch (e) {}
    apply(d);
  }).catch(function () {});
})();
