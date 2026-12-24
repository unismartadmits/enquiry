/* Media Manager (founder's photo page). Google sign-in; the server checks the email on every call.
 * Nothing reaches visitors before "Make live". */
{
const EXEC = 'https://script.google.com/macros/s/AKfycbyAn6Qen6Fv8gFO_hShxO6vNw-QiLlLMx7Of1HcnGBABBVheT2uyEynhe9NlkbEso6Jog/exec';
const CLIENT_ID = '815892404036-ele4doejrvrtk3451dt70rc35nomom55.apps.googleusercontent.com';
const ENV = /unismartadmits\.com$/.test(location.hostname) ? 'live' : 'test', KEY = 'us_mm';
const API = window.MM_API || EXEC; // MM_API: local tests only
window.USMediaManager = 1;
const $ = i => document.getElementById(i), esc = t => String(t == null ? '' : t).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const svi = p => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const plus = svi('<path d="M12 5v14M5 12h14"/>'), play = '<i><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></i>';
const ic = {card: '<path d="M3 6h18v12H3zM3 10h18"/>', form: '<path d="M6 3h12v18H6zM9 8h6M9 12h6M9 16h3"/>', web: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5 5 13 0 18c-5-5-5-13 0-18"/>'};
const GROUPS = [['Main pages', [['index', 'Home'], ['about', 'About us'], ['contact', 'Contact']]],
  ['Study', [['undergraduate', 'Undergraduate'], ['medicine', 'Medicine (MBBS)'], ['masters', 'Masters (MS / MSc)'], ['mba', 'MBA'], ['universities', 'Universities'], ['study-route', 'Study Route']]],
  ['Countries', [['countries', 'All countries'], ['usa', 'USA'], ['uk', 'UK'], ['canada', 'Canada'], ['germany', 'Germany'], ['france', 'France'], ['italy', 'Italy'], ['ireland', 'Ireland'], ['luxembourg', 'Luxembourg'], ['sweden', 'Sweden'], ['switzerland', 'Switzerland'], ['dubai', 'Dubai'], ['singapore', 'Singapore'], ['australia', 'Australia'], ['new-zealand', 'New Zealand']]],
  ['Tests', [['ielts', 'IELTS'], ['toefl', 'TOEFL'], ['gre', 'GRE'], ['gmat', 'GMAT'], ['sat', 'SAT']]],
  ['Services', [['loans', 'Education loans'], ['profile-check', 'Profile checker'], ['tools', 'Calculators']]]];
const PAGES = GROUPS.flatMap(g => g[1]), NAME = Object.fromEntries(PAGES);
const NM = {'office-group': 'Round table at our office', 'teach-boardroom': 'Small-group session', 'corridor-chat': 'After the talk', 'parents-session': 'Session for parents', 'lecture-podium': 'Lecture hall talk', 'lecture-hall': 'Study abroad talk', 'study-laptops': 'Application work', 'student-group': 'Counsellor with students', 'hall-audience': 'Full house', 'office-talk': 'Office session', 'seminar-hall': 'Campus seminar', 'session-ringlight': 'Counselling session', hero: 'Your own counsellor', about: 'Counsellor in the office', steps: 'One counsellor, one plan'};
/* the smart cards: one per person, the logo is shared */
const CARDS = [{k: 'founder', name: 'Sukrut Bhaskar', role: 'Founder', path: 'card/', u: 'card/founder.webp'}, {k: 'bhavika', name: 'Bhavika Mehta', role: 'Operations', path: 'card/bhavika/', u: 'card/bhavika/photo.webp'}];
const cardU = k => k === 'logo' ? 'card/logo.png' : CARDS.find(c => c.k === k).u;
/* per kind of spot: note, can add, own caption, shape (width / height), words sit on the photo */
const T = {
  hx: {h: 'Top of the page', n: 'Slides change one after another. Removing a photo also hides the words of that slide', as: .818},
  top: {h: 'Top of the page', n: 'The first photo people see on a laptop', as: .818},
  sx: {n: 'Two videos and a photo card. You can change the cover photo or remove a card', as: 1.1},
  deep: {n: 'Beside the call-back form (laptop only)', nat: 1}, stk: {n: 'Beside the four steps (laptop only)', nat: 1},
  ab: {n: 'Row of photos', add: 1, as: .818}, gal: {n: 'Photo gallery. The first photo is the big one', add: 1, cap: 1, as: 1},
  sn: {n: 'Photos that slide sideways', add: 1, cap: 2, as: .82, txt: 1}, pp: {n: 'Photo cards near the end of the page', add: 1, cap: 2, as: 1, txt: 1},
  zz: {n: 'Each photo sits beside its own text', as: 1}, cta: {n: 'Beside the call button at the end of the page (laptop only)', as: 1},
  one: {h: 'Info picture', n: 'Picture card beside the text', nat: 1},
  fo: {as: 1}, lo: {}, e: {as: 1.15}
};
let token = '', S = null, WEB = {}, DRAW = {}, tab = 'web', page = 'index', man = 0, act = 0, actI = -1, lap = innerWidth > 1100 ? 1 : 0, busy = 0, E = null, img = null, dg = null, sl = 0;
try { token = sessionStorage.getItem(KEY) || ''; } catch (e) {}

/* ---------- server ---------- */
async function api(op, extra) {
  let r;
  try { r = await fetch(API, {method: 'POST', credentials: 'omit', headers: {'Content-Type': 'text/plain;charset=utf-8'}, body: JSON.stringify(Object.assign({media: op, env: ENV, token}, extra))}).then(x => x.json()); }
  catch (e) { throw new Error('No connection to the server. Please check the internet and try again.'); }
  if (r.relogin) { gate('Please sign in again.'); throw new Error('Please sign in again.'); }
  if (r.stale) { await open(); throw new Error(r.error); }
  if (!r.ok) throw Object.assign(new Error(r.error || 'Something went wrong. Please try again.'), r);
  return r;
}
function gate(msg) { token = ''; try { sessionStorage.removeItem(KEY); } catch (e) {} S = null; ['tabs', 'main', 'bar', 'me', 'dlg'].forEach(i => $(i).hidden = true); $('gate').hidden = false; $('gmsg').textContent = msg || ''; $('gmsg').hidden = !msg; button(); }
let gsi = 0;
function button() {
  if (gsi) return; if (!CLIENT_ID) { $('gmsg').textContent = 'Google sign-in is not set up yet.'; $('gmsg').hidden = false; return; }
  gsi = 1; const s = document.createElement('script'); s.src = 'https://accounts.google.com/gsi/client'; s.async = true;
  s.onload = () => { google.accounts.id.initialize({client_id: CLIENT_ID, callback: r => signin(r.credential), auto_select: false}); google.accounts.id.renderButton($('gbtn'), {theme: 'outline', size: 'large', text: 'signin_with', shape: 'pill', width: 280}); };
  s.onerror = () => { gsi = 0; $('gmsg').textContent = 'Google sign-in could not load. Please refresh the page.'; $('gmsg').hidden = false; }; document.head.appendChild(s);
}
async function signin(cred) {
  $('gmsg').hidden = false; $('gmsg').textContent = 'Checking your account...';
  try { const r = await api('signin', {cred}); token = r.token; try { sessionStorage.setItem(KEY, token); } catch (e) {} $('gmsg').textContent = 'Opening your photos...'; await open(); }
  catch (e) { gate(e.denied ? `No access for ${e.email}. Ask UniSmart to add this email, or sign in with another account.` : e.message); }
}
async function open() {
  const r = await api('get');
  if (!Object.keys(WEB).length) await pages();
  S = r; $('gate').hidden = true; ['tabs', 'main', 'bar', 'me'].forEach(i => $(i).hidden = false); $('mail').textContent = S.email; $('who').hidden = !S.isMain; $('testing').hidden = ENV === 'live'; draw();
}
async function pages() {
  const P = new DOMParser();
  await Promise.all(PAGES.map(async ([f]) => { const h = await fetch(`../${f === 'index' ? 'index' : f}.html`).then(r => { if (!r.ok) throw new Error('A page could not be opened.'); return r.text(); }); WEB[f] = USMedia.scan(P.parseFromString(h, 'text/html'), f + '.html'); }));
  const css = await fetch('../enquiry/assets/style.css').then(r => r.text()).catch(() => '');
  for (const [k, id] of [['course', 'csheet'], ['country', 'sheet']]) { const m = css.match(new RegExp('#' + id + ' \\.sh\\{background:#fff url\\("(data:image/svg[^"]+)"')); DRAW[k] = m ? m[1] : ''; }
}

/* ---------- photos: what the page shows with the saved draft ---------- */
const url = u => !u ? '' : /^(assets|card)\//.test(u) ? '../' + u : u, thumb = u => url(u).replace(/=w\d+$/, '=w500');
const bg = u => u ? `background-image:url(&quot;${esc(thumb(u))}&quot;)` : '';
const baseItems = s => s.units.map((u, i) => ({i})), clean = x => { const o = {}; for (const k of ['i', 'n', 'u', 'c', 's']) if (x[k] != null) o[k] = x[k]; return o; };
function items(s) { const v = S.draft.web[s.key]; return (v && v.b.join() === s.sig.join() ? v.items : baseItems(s)).map(clean); }
const srcOf = (s, x) => x.u || s.units[x.i].src, idOf = (s, x) => x.u && !/^assets\//.test(x.u) ? x.u : USMedia.base(srcOf(s, x));
function capOf(s, x) { const u = x.i != null && s.units[x.i]; if (T[s.type].cap) { const c = x.c != null ? x.c : u ? u.cap : ''; return c || 'No caption'; } return u && u.title && s.type !== 'hx' ? u.title : NM[USMedia.base(srcOf(s, x))] || (u && u.alt) || 'Your photo'; }
function pack(s, list) { list = list.map(clean); return JSON.stringify(list) === JSON.stringify(baseItems(s)) ? null : {b: s.sig, items: list}; }
/* one list of sections for all three tabs */
function secs() {
  if (tab === 'web') return WEB[page].map(s => { const t = T[s.type], l = items(s), list = /^(hx|sx|gal|sn|pp|ab)$/.test(s.type);
    return {s, t: s.type, h: t.h || (s.type === 'zz' ? 'Photos beside text' : s.title), n: t.n, add: t.add || (!list && l.length < s.units.length), norm: s.type === 'hx' && l.length < 2, ph: l.map(x => ({x, u: srcOf(s, x), c: capOf(s, x), v: x.i != null && s.units[x.i].video}))}; });
  const f = k => k in S.draft.form ? S.draft.form[k] : S.formLive.form[k];
  if (tab === 'card') { const m = CARDS[man], fo = m.k in S.draft.card ? S.draft.card[m.k] : m.u, lo = S.draft.card.logo || 'card/logo.png';
    return [{t: 'fo', h: `${m.name.split(' ')[0]}'s photo`, n: 'The round photo at the top of this card', add: !fo, ph: fo ? [{k: m.k, u: fo, c: m.name}] : []}, {t: 'lo', h: 'Logo', n: 'The same logo shows on both cards. It can be changed, but not removed', norm: 1, ph: [{k: 'logo', u: lo, c: 'UniSmart logo'}]}]; }
  const one = (k, c) => ({k, u: f(k), c, d: f(k) ? '' : k === 'course' ? DRAW.course : DRAW.country, blank: !f(k), sub: f(k) ? '' : k[1] === ':' ? 'Uses the Country picture' : 'Built-in drawing'});
  return [{t: 'e', h: 'When a student opens Course', n: 'Picture behind the course list', ph: [one('course', 'Course')]}, {t: 'e', h: 'When a student opens Country', n: 'Shown until a country is picked', ph: [one('country', 'Country')]},
    {t: 'e', h: 'When a student picks a country', n: 'Each country can have its own picture', ph: S.countries.map(c => one('c:' + c, c))}];
}
const count = f => WEB[f].reduce((a, s) => a + items(s).length, 0);
function uses(id) { let n = new Set(); for (const f in WEB) WEB[f].forEach(s => items(s).forEach(x => { if (idOf(s, x) === id) n.add(f); })); return n.size; }

/* ---------- drawing ---------- */
function draw() {
  if (!S) return;
  const total = PAGES.reduce((a, [f]) => a + count(f), 0), names = {card: ['Smart card', '2 cards: ' + CARDS.map(c => c.name.split(' ')[0]).join(' and ')], form: ['Enquiry form', '16 picture spots'], web: ['Website', `${total} photos, ${PAGES.length} pages`]};
  $('tabs').innerHTML = Object.keys(names).map(k => `<button data-tab="${k}" class="${k === tab ? 'on' : ''}" aria-pressed="${k === tab}">${svi(ic[k])}<div><b>${names[k][0]}</b><span>${names[k][1]}</span></div></button>`).join('');
  $('main').classList.toggle('nop', tab !== 'web'); $('main').classList.toggle('lap', !!lap);
  document.querySelectorAll('[data-view]').forEach(b => { b.classList.toggle('on', +b.dataset.view === lap); b.setAttribute('aria-pressed', +b.dataset.view === lap); });
  $('pages').innerHTML = GROUPS.map(([g, ps]) => `<h4>${g}</h4>` + ps.map(([f, t]) => `<button data-page="${f}" class="${f === page ? 'on' : ''}">${esc(t)}<span>${count(f)}</span></button>`).join('')).join('');
  $('list').innerHTML = (tab === 'web' ? `<select class="pick" id="pick" aria-label="Page">${GROUPS.map(([g, ps]) => `<optgroup label="${g}">${ps.map(([f, t]) => `<option value="${f}" ${f === page ? 'selected' : ''}>${esc(t)}</option>`).join('')}</optgroup>`).join('')}</select>` : tab === 'card' ? `<div class="sw who" role="group" aria-label="Whose card">${CARDS.map((c, i) => `<button data-man="${i}" class="${i === man ? 'on' : ''}" aria-pressed="${i === man}"><span>${esc(c.name)}<small>${c.role}</small></span></button>`).join('')}</div>` : '') +
    secs().map((s, i) => `<div class="sec" data-sec="${i}"><h3>${esc(s.h)}</h3><p>${esc(s.n)}</p><div class="g">${s.ph.map((x, j) => `<div class="it ${i === act && j === actI ? 'sel' : ''}" data-i="${i}" data-j="${j}"><button class="im ${x.d || s.t === 'one' ? 'fit' : s.t === 'lo' ? 'logo' : ''}" aria-label="Show ${esc(x.c)} in the preview" style="${x.d ? `background-image:url(&quot;${esc(x.d)}&quot;)` : bg(x.u)}">${x.v ? play : ''}</button><div class="cp">${esc(x.c)}${x.sub ? ` · ${x.sub}` : ''}</div><div class="act"><button data-do="ch">${x.blank ? 'Add photo' : 'Edit'}</button>${s.norm || x.blank ? '' : '<button class="rm" data-do="rm">Remove</button>'}</div></div>`).join('')}${s.add ? `<button class="add" data-do="add" data-i="${i}">${plus}Add photo</button>` : ''}</div></div>`).join('');
  status(); preview();
}
function status() {
  const n = S.n; $('st').innerHTML = busy ? 'Saving...<small>Please keep this page open</small>' : n ? `${n} change${n > 1 ? 's' : ''} not live yet<small>Saved. Check the preview, then make them live</small>` : 'Everything is live<small>Visitors see exactly what is shown here</small>';
  $('live').disabled = !n || !!busy; $('bin').textContent = `Removed (${S.bin.length})`;
}
let tm = 0, undo = null;
function toast(t, u) { undo = u || null; $('toast').innerHTML = esc(t) + (u ? '<button data-do="undo">Undo</button>' : ''); $('toast').hidden = false; clearTimeout(tm); tm = setTimeout(() => $('toast').hidden = true, u ? 9000 : 5000); }

/* ---------- preview: the real page in a frame, with the saved draft on top ---------- */
let fr = null, frk = '';
const root = new URL('../', location.href).href;
function preview(focus = true) {
  const box = $('ph'); if (!box.clientWidth) return;
  const path = tab === 'web' ? `../${page}.html?mm=1` : tab === 'card' ? `../${CARDS[man].path}index.html?mm=1&stay=1` : '../enquiry/index.html?mm=1', k = path + lap;
  $('pvn').textContent = tab === 'web' ? NAME[page] + ' page' : tab === 'card' ? CARDS[man].name.split(' ')[0] + "'s card" : 'Enquiry form';
  if (k !== frk) { frk = k; if (fr) fr.remove(); $('wait').hidden = false; fr = document.createElement('iframe'); fr.title = 'Preview'; fr.src = path;
    const me = fr, want = new URL(path, location.href).pathname; me.onload = () => { if (me !== fr) return;
      if (me.contentWindow.location.pathname !== want) { toast('That button opens another page for visitors.'); frk = ''; preview(); return; } // a script on the page tried to leave
      me.ok = 1; me.used = 0; const st = me.contentDocument.createElement('style'); st.textContent = '.mm-now{outline:5px solid #AC070D!important;outline-offset:-5px}'; me.contentDocument.head.appendChild(st);
      playable(me); $('wait').hidden = true; paintFrame(); for (const t of [300, 900]) setTimeout(() => me === fr && paintFrame(!me.used), t); };
    box.appendChild(fr); }
  const big = $('pv').classList.contains('big'), W = $('pv').clientWidth, w = lap ? (big ? Math.max(1280, W) : 1280) : 390;
  box.style.width = big && !lap ? Math.min(W, 390) + 'px' : '';
  const z = box.clientWidth / w; fr.style.width = w + 'px'; fr.style.height = Math.ceil(box.clientHeight / z) + 'px'; fr.style.transform = `scale(${z})`;
  if (fr.ok) { if (focus) fr.used = 0; paintFrame(focus); }
}
/* the page in the preview works like the real one (scroll, sliders, dots, menus), but it can't send anything or lead away */
function playable(me) {
  const w = me.contentWindow, d = me.contentDocument, get = w.fetch.bind(w);
  w.fetch = (u, o) => o && o.method && o.method.toUpperCase() !== 'GET' ? Promise.resolve(new w.Response('{}')) : get(u, o);
  w.navigator.sendBeacon = () => true; w.open = () => null;
  for (const n of ['pointerdown', 'wheel', 'touchstart', 'keydown']) w.addEventListener(n, () => { me.used = 1; }, {capture: true, passive: true});
  w.addEventListener('keydown', e => { if (e.key === 'Escape') full(false); });
  w.addEventListener('pagehide', () => { if (me === fr) $('wait').hidden = false; });
  w.addEventListener('submit', e => { if (!e.target.querySelector('input[type=tel]')) return; e.preventDefault(); e.stopImmediatePropagation(); toast('This is a preview, so the form was not sent.'); }, true);
  w.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href]'); if (!a) return; const h = a.href, u = h.split('#')[0].split('?')[0];
    if (a.getAttribute('href')[0] === '#' || (u === w.location.href.split('?')[0].split('#')[0] && a.hash)) return;
    e.preventDefault(); const f = u === root ? 'index' : u.startsWith(root) ? u.slice(root.length).replace(/\.html$/, '') : '';
    if (NAME[f] && tab === 'web') { setTimeout(() => { page = f; act = 0; actI = -1; draw(); $('list').scrollTop = 0; }); return; }
    toast(/^tel:/.test(h) ? 'Visitors can call from here. The preview does not call.' : /wa\.me|whatsapp/.test(h) ? 'Visitors open WhatsApp from here. The preview stays on the page.' : /^mailto:/.test(h) ? 'Visitors can write an email from here.' : a.download ? 'Visitors save the contact from here.' : 'Visitors open another page from here. The preview stays on this one.');
  }, true);
  if (tab === 'form') d.addEventListener('click', () => formPics(d));
}
/* full screen: the whole window (and the whole monitor where the browser allows it), laptop pages at their real size */
function full(on) {
  const pv = $('pv'); if (on === pv.classList.contains('big')) return;
  pv.classList.toggle('big', on); $('full').lastChild.textContent = on ? (innerWidth > 860 ? 'Close full screen' : 'Close') : 'Full screen'; (on ? pv : document.body).appendChild($('toast'));
  if (on) pv.requestFullscreen && pv.requestFullscreen().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
  preview(!(fr && fr.used));
}
/* the draft pictures behind the form's course and country lists */
function formPics(d) {
  const all = secs(), on = [...d.querySelectorAll('#sheet button.on')].map(b => b.textContent.trim());
  const own = all[2].ph.filter(x => !x.blank && on.some(t => t.endsWith(x.c))).pop();
  [['csheet', 'course', all[0].ph[0]], ['sheet', 'country', own || all[1].ph[0]]].forEach(([id, n, x]) => {
    const el = d.getElementById(id).querySelector('.sh'), k = (S.draft.strength && n in S.draft.strength ? S.draft : S.formLive).strength[n];
    el.style.backgroundImage = x.u ? `url("${url(x.u)}")` : ''; el.classList.toggle('custom', !!x.u); el.style.setProperty('--fade', String(1 - k / 100)); });
}
function paintFrame(focus = true) {
  const w = fr && fr.contentWindow, d = fr && fr.contentDocument; if (!S || !d || !d.body) return;
  try {
    if (tab === 'form') {
      if (focus) { const co = act === 0, pick = act === 2 && actI >= 0 ? secs()[2].ph[actI].c : '', sh = d.getElementById('sheet'); d.getElementById('csheet').hidden = !co; sh.hidden = co;
        sh.querySelectorAll('button').forEach(b => { if (!/^go/.test(b.className)) b.classList.toggle('on', !!pick && b.textContent.trim().endsWith(pick)); }); }
      formPics(d); return;
    }
    if (!w.USMedia) return;
    w.USMedia.apply({web: S.draft.web, card: S.draft.card});
    if (tab !== 'web' || !focus) return;
    d.querySelectorAll('.mm-now').forEach(e => e.classList.remove('mm-now'));
    const s = w.USMedia.sections()[act]; if (!s) return;
    const row = secs()[act], it = actI >= 0 && row.ph[actI]; let t = null, a = 0;
    if (it) { const L = items(WEB[page][act]); for (let q = 0; q < actI; q++) if (L[q].n) a++; t = it.x.i != null ? s.units[it.x.i].img : (e => e && (e.tagName === 'IMG' ? e : e.querySelector('img')))((s.added || [])[a]); }
    w.usHold = !!it; // the home slider waits on the slide being edited; its dots still work
    d.documentElement.style.scrollBehavior = 'auto';
    const go = y => { y = Math.max(0, y); if (w.usLenis) w.usLenis.scrollTo(y, {immediate: true, force: true}); w.scrollTo(0, y); };
    const top = e => e.getBoundingClientRect().top + w.scrollY;
    go(act === 0 ? 0 : top(s.el) - 70);
    if (t) { const visible = t.offsetParent; t.classList.add('mm-now');
      const rail = t.closest('#hx,.sx,.sn,.ab-pics,.pp');
      if (rail && visible && rail.scrollWidth > rail.clientWidth + 5 && !rail.classList.contains('pinned-rail')) { // a home slide is lined up by the whole slide: its photo sits on the right half, and lining up the photo snapped to the next slide
        const x = rail.scrollLeft + (t.closest('.hx-slide') || t).getBoundingClientRect().left - rail.getBoundingClientRect().left - (rail.id === 'hx' ? 0 : 20);
        rail.style.scrollSnapType = 'none'; rail.style.scrollBehavior = 'auto'; w.Element.prototype.scrollTo.call(rail, {left: x, behavior: 'instant'});
        w.requestAnimationFrame(() => w.requestAnimationFrame(() => { rail.style.scrollSnapType = rail.style.scrollBehavior = ''; })); }
      const pin = rail && rail.classList.contains('pinned-rail') && w.ScrollTrigger && w.ScrollTrigger.getAll().find(x => x.pin && x.trigger.contains(rail)); // this rail moves sideways while the page scrolls down
      if (pin) { const q = [...rail.children].findIndex(c => c.contains(t)); go(pin.start + (pin.end - pin.start) * q / Math.max(1, rail.children.length - 1)); }
      else if (visible && (act || actI >= 0)) { const r = t.getBoundingClientRect(); if (r.bottom > w.innerHeight || r.top < 70) go(w.scrollY + r.top - Math.max(90, (w.innerHeight - r.height) / 2)); } }
    const hid = !lap && /^(deep|stk|cta|top)$/.test(row.t); $('pvn').textContent = NAME[page] + ' page' + (hid ? ' (this photo shows on laptop only)' : '');
  } catch (e) { console.warn('preview', e); }
}
/* ---------- saving ---------- */
async function commit(patch, msg, back, dn = 1) {
  busy++; status(); $('main').classList.add('busy');
  try { const r = await api('save', Object.assign({rev: S.rev, n: Math.max(0, S.n + dn)}, patch)); S = r; if (msg) toast(msg, back); return true; }
  catch (e) { toast(e.message); return false; }
  finally { busy--; $('main').classList.remove('busy'); if (S) draw(); }
}
addEventListener('beforeunload', e => { if (busy) e.preventDefault(); });
const OURS = /^(https:\/\/lh3\.googleusercontent\.com\/d\/[\w-]+=w\d+|https:\/\/images\.unsplash\.com\/photo-[\w-]+(\?[\w=&.,-]*)?|assets\/img\/[\w-]+\.\w+|card\/([\w-]+\/)?\w+\.\w+)$/;
function remove(i, j) {
  const s = secs()[i], x = s.ph[j], b = {t: tab, j, w: tab === 'web' ? NAME[page] : tab === 'card' ? (s.t === 'lo' ? 'Smart card' : CARDS[man].name.split(' ')[0] + "'s smart card") : 'Enquiry form', c: x.c, u: OURS.test(x.u) ? x.u : ''}, patch = {};
  if (tab === 'web') { const l = items(s.s); b.k = s.s.key; b.x = l.splice(j, 1)[0]; patch.web = {[b.k]: pack(s.s, l)}; }
  else { b.k = x.k; patch[tab] = {[x.k]: ''}; }
  patch.bin = [b, ...S.bin]; act = i; actI = -1;
  commit(patch, 'Photo removed', () => putBack(0, -1));
}
function putBack(q, dn = 1) {
  const b = S.bin[q], patch = {bin: S.bin.filter((_, i) => i !== q)}; $('dlg').hidden = true; if (!b) return;
  tab = b.t;
  if (b.t === 'web') { page = b.k.split('#')[0]; const i = WEB[page].findIndex(s => s.key === b.k), s = WEB[page][i]; if (!s) return toast('That part of the page no longer exists.'); let l = items(s);
    if (b.x.i != null) { if (b.x.i >= s.units.length) return toast('That part of the page has changed.'); l = l.filter(x => x.i !== b.x.i); } l.splice(Math.min(b.j, l.length), 0, b.x); patch.web = {[b.k]: pack(s, l)}; act = i; actI = Math.min(b.j, l.length - 1); }
  else if (b.t === 'card') { man = Math.max(0, CARDS.findIndex(c => c.k === b.k)); patch.card = {[b.k]: b.u === cardU(b.k) ? null : b.u}; act = 0; actI = 0; }
  else { patch.form = {[b.k]: b.u}; act = b.k === 'course' ? 0 : b.k === 'country' ? 1 : 2; actI = act === 2 ? S.countries.indexOf(b.k.slice(2)) : 0; }
  commit(patch, 'Photo is back', null, dn);
}

/* ---------- the photo each spot started with ---------- */
const FORM0 = {'USA': 'https://images.unsplash.com/photo-1485871981521-5b1fd3805eee?w=1200&q=70&auto=format&fit=crop', 'UK': 'https://images.unsplash.com/photo-1486299267070-83823f5448dd?w=1200&q=70&auto=format&fit=crop', 'Canada': 'https://lh3.googleusercontent.com/d/1dGm7ND4zkLh-zYbfkO7CGQm9f2aSylgF=w1200', 'Germany': 'https://lh3.googleusercontent.com/d/1tc9SaKrKR7Wam1yXiJPhQ2fxi871fwfM=w1200', 'France': 'https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=1200&q=70&auto=format&fit=crop', 'Italy': 'https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=1200&q=70&auto=format&fit=crop', 'Ireland': 'https://lh3.googleusercontent.com/d/1uBzleXcHq7zdEr2i9Pr6ZVH_cwaJYYfq=w1200', 'Luxembourg': 'https://lh3.googleusercontent.com/d/1wwjVwKVX3ls0WaOenlSu8hguRYqlv0q6=w1200', 'Sweden': 'https://lh3.googleusercontent.com/d/14AloV_ZDoxf8-gYXl1XjGC1beJ7cbgmO=w1200', 'Switzerland': 'https://lh3.googleusercontent.com/d/1SgWSlTmu8Nzv3l4Tkm7eeDVUjwpHbiRz=w1200', 'Dubai': 'https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=1200&q=70&auto=format&fit=crop', 'Singapore': 'https://images.unsplash.com/photo-1525625293386-3f8f99389edd?w=1200&q=70&auto=format&fit=crop', 'Australia': 'https://lh3.googleusercontent.com/d/1GT4wbyyhX1uGnuF2YDb2ytO2CJwmQ9k_=w1200', 'New Zealand': 'https://lh3.googleusercontent.com/d/1SNE-0MIRG9ae-Ypa4NqJ6Axd8ikBAnl4=w1200'}; // country pictures of the enquiry form as they were on 23 Dec 2026
function orig() { // {u} a photo, {d} the built-in drawing, null for a photo the user added
  if (tab === 'web') { const s = E.s.s, l = items(s), i = E.x ? E.x.x.i : T[s.type].add ? null : s.units.findIndex((_, q) => !l.some(y => y.i === q)); return i != null && s.units[i] ? {u: s.units[i].src, c: s.units[i].cap, s: s.units[i].sub} : null; }
  if (tab === 'card') return {u: cardU(E.k)};
  const c = FORM0[E.k.slice(2)]; return c ? {u: c} : E.x.blank ? null : {d: E.k === 'course' ? DRAW.course : DRAW.country};
}
function useOrig() {
  const o = orig(); if (!o) return; if (!o.u) { $('dlg').hidden = true; return remove(E.i, E.j); } // back to the drawing, the photo waits in Removed
  keep(); push(); E.f = o.u; E.e = D0(); if (T[E.t].cap) { E.c = o.c || ''; E.c2 = o.s || ''; } loadImg();
}
function origBox() {
  const o = orig(); if (!o) return ''; const on = o.u && E.f === o.u && same(E.e, D0());
  return `<div class="og"><i class="${E.t === 'lo' ? 'logo' : ''}" style="${o.d ? `background-image:url(&quot;${esc(o.d)}&quot;)` : bg(o.u)}"></i><div><b>Original ${o.d ? 'drawing' : E.t === 'lo' ? 'logo' : 'photo'}</b><small>${on ? 'You are using it now' : 'What this spot started with'}</small></div>${on ? '' : '<button class="b" data-do="og">Use original</button>'}</div>`;
}

/* ---------- photo editor ---------- */
const SH = [['fit', 'Best fit'], ['1', 'Square'], ['0.8', 'Tall'], ['1.777', 'Wide']];
const D0 = () => ({sh: 'fit', z: 1, x: 0, y: 0, r: 0, fh: 1, fv: 1, br: 100, ct: 100, op: 100, dk: 0});
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const kst = () => E.k === 'course' ? 'course' : 'country', strength = k => k in S.draft.strength ? S.draft.strength[k] : S.formLive.strength[k];
const I = {photo: svi('<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="8.5" cy="9.5" r="1.6"/><path d="M4 18l6-5 4 3 3-2 4 3"/>'), crop: svi('<path d="M6 2v16h16M2 6h16v16"/>'), light: svi('<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>'), text: svi('<path d="M5 6V4h14v2M12 4v16M9 20h6"/>'), l: svi('<path d="M4 4v6h6M4.500 10a8 8 0 1 1-.5 4"/>'), r: svi('<path d="M20 4v6h-6M19.500 10a8 8 0 1 0 .5 4"/>'), h: svi('<path d="M12 3v18M9 7L3 17h6zM15 7l6 10h-6z"/>'), v: svi('<path d="M3 12h18M7 9L17 3v6zM7 15l10 6v-6z"/>')};
function edit(i, j) {
  const s = secs()[i], x = j >= 0 ? s.ph[j] : null, has = x && !x.blank, t = T[s.t], src = has && S.src[x.u], u = x && x.x && x.x.i != null ? s.s.units[x.x.i] : null;
  let as = t.as; if (t.nat) { const q = (u || s.s.units[0]).img; as = (+q.getAttribute('width') || 1) / (+q.getAttribute('height') || 1); }
  E = {i, j, s, x, t: s.t, k: x ? x.k : s.t === 'fo' ? CARDS[man].k : '', as, f: has ? (src ? src.o : x.u) : '', c: '', c2: '', all: false, e: Object.assign(D0(), src ? src.e : {}), h: [], tab: has && s.t !== 'lo' ? 'crop' : 'photo', data: null};
  if (t.cap) { E.c = x ? (x.x.c != null ? x.x.c : u ? u.cap : '') : ''; E.c2 = x ? (x.x.s != null ? x.x.s : u ? u.sub : '') : ''; }
  if (s.t === 'e') E.st = strength(kst()); E.f0 = E.f; E.e0 = {...E.e}; E.c0 = E.c; E.c20 = E.c2; E.st0 = E.st; act = i; actI = j; draw(); loadImg();
}
const cacheImg = {};
async function loadImg() {
  const me = E; img = null; me.err = ''; if (!me.f) return ed(); me.load = 1; ed();
  try {
    let u = me.f; if (/^https:/.test(u)) u = cacheImg[u] || (cacheImg[u] = /^https:\/\/lh3\./.test(u) ? (await api('file', {url: u})).data : u); else u = url(u);
    const m = new Image(); if (/^https:/.test(u)) m.crossOrigin = 'anonymous'; await new Promise((a, b) => { m.onload = a; m.onerror = () => b(new Error('This photo could not be opened.')); m.src = u; }); if (E !== me) return; img = m;
  } catch (e) { if (E === me) me.err = e.message; }
  me.load = 0; if (E === me && !$('dlg').hidden) ed();
}
function push() { E.h.push(JSON.stringify([E.f, E.e, E.st])); if (E.h.length > 40) E.h.shift(); }
const sld = (k, n, a, b, v) => `<div class="sl"><label for="s-${k}">${n}</label><output id="o-${k}">${k === 'z' ? v.toFixed(1) + '×' : v + '%'}</output><div class="zm"><button data-st="${k},-1" aria-label="Less ${n}">−</button><input type="range" id="s-${k}" data-k="${k}" min="${a}" max="${b}" step="${k === 'z' ? .05 : 1}" value="${v}"><button data-st="${k},1" aria-label="More ${n}">+</button></div></div>`;
function lib() { const m = new Set(); for (const f in WEB) WEB[f].forEach(s => s.units.forEach(u => { if (!/^(g-|story)/.test(u.base)) m.add(u.base); })); return [...m]; }
function ed() {
  const t = T[E.t], lo = E.t === 'lo', old = E.x && !E.x.blank, n = tab === 'web' && old ? uses(idOf(E.s.s, E.x.x)) : 1, TB = [['photo', old ? 'Replace' : 'Photo']];
  if (img && !lo) TB.push(['crop', 'Crop'], ['light', 'Light']); if (img && (t.txt || E.t === 'e')) TB.push(['text', 'Behind text']); if (!TB.some(x => x[0] === E.tab) && !E.load) E.tab = 'photo';
  const p = {photo: () => `<div class="src"><label class="b p">From this device<input type="file" id="file" accept="image/*" hidden></label>${lo ? '' : `<button class="b" data-do="lib">Website photos</button>`}</div>${origBox()}<div class="lib" ${E.lib ? '' : 'hidden'}>${E.lib ? lib().map(f => `<button data-lib="${f}" aria-label="${esc(NM[f] || f)}" style="${bg('assets/img/' + f + '.jpg')}"></button>`).join('') : ''}</div>${t.cap ? `<label for="cap">Caption</label><input type="text" id="cap" maxlength="80" value="${esc(E.c)}">` : ''}${t.cap === 2 ? `<label for="cap2">Small line under it</label><input type="text" id="cap2" maxlength="140" value="${esc(E.c2)}">` : ''}`,
    crop: () => `${E.t === 'fo' ? '' : `<label>Shape</label><div class="chs">${SH.map(([k, m]) => `<button data-sh="${k}" class="${E.e.sh === k ? 'on' : ''}"><i style="aspect-ratio:${k === 'fit' ? E.as : k}"></i>${m}</button>`).join('')}</div>`}${sld('z', 'Zoom', 1, 3, E.e.z)}<label>Turn and flip</label><div class="chs"><button data-tr="l">${I.l}Left</button><button data-tr="r">${I.r}Right</button><button data-tr="h">${I.h}Mirror</button><button data-tr="v">${I.v}Flip</button></div>`,
    light: () => sld('br', 'Brightness', 50, 150, E.e.br) + sld('ct', 'Contrast', 50, 150, E.e.ct),
    text: () => E.t === 'e' ? `<p class="hint">Words sit on top of this photo, so it is kept faint.${E.k === 'course' ? '' : ' This setting is shared by all country pictures.'}</p>` + sld('st', 'Photo strength (opacity)', 5, 60, E.st) : `<p class="hint">Words sit on top of this photo. Use these so they stay easy to read.</p>` + sld('op', 'Photo strength (opacity)', 20, 100, E.e.op) + sld('dk', 'Dark layer', 0, 80, E.e.dk)}[E.tab] || (() => '');
  $('dlg').hidden = false;
  $('dlg').innerHTML = `<div class="box edb" role="dialog" aria-modal="true" aria-label="Photo editor"><div class="edh"><h2>${old ? 'Edit this picture' : 'Add a photo'}</h2><button data-do="un" id="un">Undo</button><button data-do="rs" id="rs">Reset</button></div><div class="two"><div class="stage"><div class="cvw ${E.t === 'fo' ? 'c' : ''} ${lo ? 'lo' : ''}">${img ? `<canvas id="cv" aria-label="Photo, drag to move"></canvas>${t.cap ? `<span id="cvt">${esc(E.c)}</span>` : E.t === 'e' ? `<b id="cvt">${E.k === 'course' ? 'Courses' : 'Countries'} you like</b>` : ''}` : `<em>${E.load ? 'Opening the photo...' : esc(E.err || 'Choose a photo to start')}</em>`}</div>${img && !lo ? `<div class="cmp"><span>${E.e.sh === 'fit' ? 'Drag the photo to move it' : 'The page trims this shape to fit its spot'}</span><button id="cmp">Hold to compare</button></div>` : ''}</div><div><div class="edt">${TB.map(([k, m]) => `<button data-et="${k}" class="${k === E.tab ? 'on' : ''}">${I[k]}${m}</button>`).join('')}</div><div class="pan">${p()}</div>${n > 1 ? `<div class="allp"><span>Used on ${n} pages. Change</span><div class="sw"><button data-all="0" class="${E.all ? '' : 'on'}">Only here</button><button data-all="1" class="${E.all ? 'on' : ''}">All ${n} pages</button></div></div>` : ''}</div></div><div class="end"><button class="b" data-do="no">Cancel</button><button class="b p" data-do="ok" id="ok" ${img ? '' : 'disabled'}>${old ? 'Use this picture' : 'Add photo'}</button></div></div>`;
  paint();
}
function render(cv, e, W, orig) {
  const lo = E.t === 'lo', as = lo ? (img.naturalWidth / img.naturalHeight || 1.4) : e.sh === 'fit' ? E.as : +e.sh, H = Math.round(W / as), g = cv.getContext('2d', {willReadFrequently: true}), iw = img.naturalWidth || 400, ih = img.naturalHeight || 300, q = e.r % 2; cv.width = W; cv.height = H;
  const s = Math.max(W / (q ? ih : iw), H / (q ? iw : ih)) * e.z, sx = ((q ? ih : iw) * s - W) / 2, sy = ((q ? iw : ih) * s - H) / 2;
  if (!lo) { g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); } g.save(); g.translate(W / 2 + e.x * sx, H / 2 + e.y * sy); g.scale(e.fh, e.fv); g.rotate(e.r * Math.PI / 2); g.imageSmoothingQuality = 'high'; g.drawImage(img, -iw * s / 2, -ih * s / 2, iw * s, ih * s); g.restore();
  const op = E.t === 'e' && cv.id === 'cv' && !orig ? E.st : e.op;
  if (e.br !== 100 || e.ct !== 100 || op !== 100 || e.dk) { const L = new Uint8ClampedArray(256); for (let i = 0; i < 256; i++) { const v = Math.min(255, Math.max(0, (i * e.br / 100 - 128) * e.ct / 100 + 128)); L[i] = (v * op / 100 + 255 * (1 - op / 100)) * (1 - e.dk / 100); } const d = g.getImageData(0, 0, W, H), a = d.data; for (let i = 0; i < a.length; i += 4) { a[i] = L[a[i]]; a[i + 1] = L[a[i + 1]]; a[i + 2] = L[a[i + 2]]; } g.putImageData(d, 0, 0); }
  return [sx, sy];
}
const touched = () => E.f !== E.f0 || !same(E.e, E.e0) || E.c !== E.c0 || E.c2 !== E.c20 || E.st !== E.st0;
function paint(o) {
  if ($('un')) { $('un').disabled = !E.h.length; $('rs').disabled = E.f === E.f0 && same(E.e, D0()) && E.st === E.st0; }
  if (!img || !$('cv')) return; E.sl = render($('cv'), o ? Object.assign(D0(), {sh: E.e.sh}) : E.e, 560, o);
  const c = $('cvt'); if (c) { const g = ($('cv').parentNode.clientHeight - $('cv').offsetHeight) / 2; c.style[E.t === 'e' ? 'marginTop' : 'marginBottom'] = g + 6 + 'px'; }
}
function setk(k, v) { const i = $('s-' + k); v = Math.min(+i.max, Math.max(+i.min, v)); if (k === 'st') E.st = v; else E.e[k] = v; i.value = v; $('o-' + k).textContent = k === 'z' ? v.toFixed(1) + '×' : v + '%'; paint(); }
function keep() { if ($('cap')) E.c = $('cap').value.trim(); if ($('cap2')) E.c2 = $('cap2').value.trim(); }
function pickf(f) { keep(); push(); E.f = f; const k = E.e.sh; E.e = D0(); E.e.sh = k; loadImg(); }
function shrink(file, max, type) { return new Promise((ok, bad) => { const u = URL.createObjectURL(file), m = new Image(); m.onload = () => { const k = Math.min(1, max / Math.max(m.naturalWidth, m.naturalHeight)), c = document.createElement('canvas'); c.width = Math.max(1, Math.round(m.naturalWidth * k)); c.height = Math.max(1, Math.round(m.naturalHeight * k)); const g = c.getContext('2d'); if (type === 'image/jpeg') { g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); } g.imageSmoothingQuality = 'high'; g.drawImage(m, 0, 0, c.width, c.height); URL.revokeObjectURL(u); ok(c.toDataURL(type, .88)); }; m.onerror = () => { URL.revokeObjectURL(u); bad(new Error('That file is not a photo we can open. Please use JPG or PNG.')); }; m.src = u; }); }
async function ok() {
  keep(); const me = E, og = orig(), old = me.x && !me.x.blank;
  if (old && !touched()) { $('dlg').hidden = true; return; }
  const bt = $('ok'); bt.disabled = true; bt.textContent = 'Saving...'; busy++; status(); $('dlg').firstChild.classList.add('busy');
  const patch = {src: {}}; let u;
  try {
    const photo = !old || me.f !== me.f0 || !same(me.e, me.e0);
    if (photo) {
      const fresh = /^data:/.test(me.f);
      if (!fresh && same(me.e, D0()) && me.f === (og && og.u)) u = me.f; // the original is used as it is
      else if (me.t === 'lo') u = fresh ? (await api('upload', {data: me.f})).url : me.f;
      else if (!fresh && same(me.e, D0()) && !T[me.t].nat && (tab === 'web' || me.t === 'fo' && /^card\//.test(me.f))) u = me.f; // an untouched website photo is used as it is
      else { const c = document.createElement('canvas'), W = me.t === 'fo' ? 520 : (me.e.sh === 'fit' ? me.as : +me.e.sh) < 1 ? 1000 : 1200; render(c, me.e, W); const data = c.toDataURL('image/jpeg', .86);
        const [a, b] = await Promise.all([api('upload', {data}), fresh ? api('upload', {data: me.f}) : {url: me.f}]); u = a.url; if (OURS.test(b.url)) patch.src[u] = {o: b.url, e: me.e}; if (fresh) cacheImg[b.url] = me.f; }
    }
  } catch (e) { busy--; if (S) status(); if (E === me && $('ok')) { bt.disabled = false; bt.textContent = 'Try again'; $('dlg').firstChild.classList.remove('busy'); toast(e.message); } return; }
  busy--;
  if (tab === 'web') {
    const s = me.s.s, l = items(s), tt = T[me.t], put = x => { if (u) { if (x.i != null && u === s.units[x.i].src) delete x.u; else x.u = u; } }; patch.web = {};
    if (old) { const x = l[me.j], bu = x.i != null ? s.units[x.i] : null, id = idOf(s, x); put(x); if (tt.cap) { if (bu && me.c === bu.cap) delete x.c; else x.c = me.c; if (tt.cap === 2) { if (bu && me.c2 === bu.sub) delete x.s; else x.s = me.c2; } }
      const setu = (q, y) => { const b = y.i != null && q.units[y.i].src; if (b && /^assets\//.test(u) && USMedia.base(b) === USMedia.base(u)) delete y.u; else y.u = u; };
      if (me.all && u) for (const f in WEB) WEB[f].forEach(q => { if (q === s) { l.forEach(y => { if (idOf(s, y) === id) setu(s, y); }); return; } const m = items(q); let hit = 0; m.forEach(y => { if (idOf(q, y) === id) { setu(q, y); hit = 1; } }); if (hit) patch.web[q.key] = pack(q, m); }); }
    else { const x = tt.add ? {n: 1} : {i: s.units.findIndex((_, q) => !l.some(y => y.i === q))}; x.u = u; if (tt.cap) x.c = me.c; if (tt.cap === 2) x.s = me.c2; if (tt.add) l.push(x); else { l.push(x); l.sort((a, b) => a.i - b.i); } actI = l.indexOf(x); }
    patch.web[s.key] = pack(s, l);
  } else if (tab === 'card') { patch.card = {[me.k]: u === cardU(me.k) ? null : u}; actI = 0; }
  else { if (u) patch.form = {[me.k]: u}; if (me.st !== me.st0) patch.strength = {[me.k === 'course' ? 'course' : 'country']: me.st}; }
  $('dlg').hidden = true; commit(patch, old ? (me.all ? 'Changed on every page' : 'Picture updated') : 'Photo added');
}

/* ---------- dialogs ---------- */
const dlg = h => { $('dlg').hidden = false; $('dlg').innerHTML = `<div class="box" role="dialog" aria-modal="true">${h}</div>`; };
function binDlg() { dlg(`<h2>Removed photos</h2>${S.bin.map((b, i) => `<div class="binr"><i style="${bg(b.u)}"></i><b>${esc(b.c)}<br><small>${esc(b.w)}</small></b><button class="b" data-back="${i}">Put back</button></div>`).join('') || '<p>Nothing removed yet. Removed photos wait here, so a wrong tap is never a problem.</p>'}<div class="end"><button class="b p" data-do="no">Close</button></div>`); }
function whoDlg(r, msg) { dlg(`<h2>Who can sign in</h2><p>These Google accounts can open the Media Manager. Changes here work at once.</p><div class="usr"><b>${esc(r.main)}</b><em>Main email, manages this list</em></div>${r.users.map(u => `<div class="usr"><b>${esc(u)}</b><button class="b" data-du="${esc(u)}">Remove</button></div>`).join('')}<form class="addu" id="addu"><input type="text" inputmode="email" autocomplete="off" id="nu" aria-label="Google email to add" placeholder="name@gmail.com" maxlength="100"><button class="b p">Add</button></form><p role="status" style="min-height:22px;margin:10px 0 0;font-weight:700">${esc(msg || '')}</p><div class="end"><button class="b" data-do="no">Close</button></div>`); }
async function who(op, email, msg) { const b = $('dlg').firstChild; if (b && b.classList) b.classList.add('busy'); try { whoDlg(await api(op, {email}), msg); } catch (e) { if (b && b.classList) b.classList.remove('busy'); const p = $('dlg').querySelector('[role=status]'); if (p && !$('dlg').hidden) p.textContent = e.message; else toast(e.message); } }
function liveDlg() { dlg(`<h2>Make ${S.n} change${S.n > 1 ? 's' : ''} live?</h2><p>${ENV === 'live' ? 'Visitors will see the new photos within about 10 minutes. You can still change or put back any photo later.' : 'This is the test website, so only the test pages will change.'}</p><div class="end"><button class="b" data-do="no">Not yet</button><button class="b p" data-do="golive">Make live</button></div>`); }
async function goLive() { $('dlg').hidden = true; busy++; status(); try { S = await api('publish', {rev: S.rev}); try { localStorage.removeItem('us_media_' + ENV); } catch (e) {} toast(ENV === 'live' ? 'Done. Your changes are live' : 'Done. The test pages are updated'); } catch (e) { toast(e.message); } busy--; if (S) draw(); }

/* ---------- events ---------- */
document.addEventListener('click', e => {
  if (e.target.id === 'dlg' && !busy) { $('dlg').hidden = true; return; }
  const t = e.target.closest('[data-tab],[data-page],[data-man],[data-lib],[data-do],[data-back],[data-view],[data-et],[data-sh],[data-tr],[data-st],[data-all],[data-du],[data-sec]'); if (!t || !S) return; const d = t.dataset;
  if (d.view) { lap = +d.view; draw(); } else if (d.et) { keep(); E.tab = d.et; ed(); } else if (d.sh) { push(); E.e.sh = d.sh; ed(); }
  else if (d.tr) { push(); const q = E.e; if (d.tr === 'h') q.fh *= -1; else if (d.tr === 'v') q.fv *= -1; else { q.r = (q.r + (d.tr === 'r' ? 1 : 3)) % 4; q.x = q.y = 0; } paint(); }
  else if (d.st) { push(); const [k, n] = d.st.split(','); setk(k, (k === 'st' ? E.st : E.e[k]) + n * (k === 'z' ? .2 : 5)); } else if (d.all) { keep(); E.all = d.all === '1'; ed(); }
  else if (d.tab || d.page || d.man) { if (d.tab) tab = d.tab; else if (d.man) man = +d.man; else page = d.page; act = 0; actI = -1; $('toast').hidden = true; draw(); $('list').scrollTop = 0; }
  else if (d.lib) pickf('assets/img/' + d.lib + '.jpg'); else if (d.back != null) putBack(+d.back); else if (d.du) who('deluser', d.du, 'Removed. That account can no longer make changes.');
  else if (d.do) { const it = t.closest('.it'), i = +(it || t).dataset.i, j = it ? +it.dataset.j : -1;
    ({ch: () => edit(i, j), add: () => edit(i, -1), rm: () => remove(i, j), no: () => { $('dlg').hidden = true; }, ok, golive: goLive, lib: () => { keep(); E.lib = !E.lib; ed(); }, og: useOrig, undo: () => { $('toast').hidden = true; const u = undo; undo = null; u && u(); },
      un: () => { if (!E.h.length) return; keep(); const [f, q, st] = JSON.parse(E.h.pop()); E.e = q; E.st = st; if (f !== E.f) { E.f = f; loadImg(); } else ed(); }, rs: () => { keep(); push(); const f = E.f; E.f = E.f0 || E.f; E.e = D0(); E.st = E.st0; if (f !== E.f) loadImg(); else ed(); }})[d.do]?.(); }
  else if (d.sec != null) { act = +d.sec; const it = e.target.closest('.it'); actI = it ? +it.dataset.j : -1; document.querySelectorAll('.it.sel').forEach(x => x.classList.remove('sel')); if (it) it.classList.add('sel'); preview(); }
});
document.addEventListener('submit', e => { if (e.target.id === 'addu') { e.preventDefault(); const v = $('nu').value.trim(); if (v) who('adduser', v, 'Added. They can sign in now.'); } });
document.addEventListener('change', async e => {
  if (e.target.id === 'pick') { page = e.target.value; act = 0; actI = -1; draw(); }
  if (e.target.id === 'file' && e.target.files[0]) { const f = e.target.files[0]; try { pickf(await shrink(f, E.t === 'lo' ? 700 : 1800, E.t === 'lo' ? 'image/png' : 'image/jpeg')); } catch (x) { toast(x.message); } }
  if (e.target.dataset.k) sl = 0;
});
document.addEventListener('pointerdown', e => { if (e.target.id === 'cmp') { paint(1); return; } if (e.target.id === 'cv' && E.t !== 'lo') { push(); dg = [e.clientX, e.clientY, E.e.x, E.e.y]; e.target.setPointerCapture(e.pointerId); } });
document.addEventListener('pointermove', e => { if (!dg || !$('cv')) return; const q = 560 / $('cv').offsetWidth, k = v => Math.min(1, Math.max(-1, v)), [a, b] = E.sl; if (a > 1) E.e.x = k(dg[2] + (e.clientX - dg[0]) * q / a); if (b > 1) E.e.y = k(dg[3] + (e.clientY - dg[1]) * q / b); paint(); });
for (const n of ['pointerup', 'pointercancel']) document.addEventListener(n, () => { if (dg && E.h.length && E.h.at(-1) === JSON.stringify([E.f, E.e, E.st])) E.h.pop(); dg = null; if ($('cv') && !$('dlg').hidden) paint(); });
document.addEventListener('input', e => { const k = e.target.dataset.k; if (k) { if (!sl) { push(); sl = 1; } setk(k, +e.target.value); } if (e.target.id === 'cap' && $('cvt')) $('cvt').textContent = e.target.value; });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !busy) { if (!$('dlg').hidden) $('dlg').hidden = true; else if ($('pv').classList.contains('big')) full(false); else $('pv').classList.remove('open'); } });
addEventListener('resize', () => S && preview(!(fr && fr.used)));
$('full').onclick = () => full(!$('pv').classList.contains('big')); document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) full(false); });
$('see').onclick = () => { $('toast').hidden = true; $('pv').classList.add('open'); preview(); }; $('x').onclick = () => { full(false); $('pv').classList.remove('open'); };
$('bin').onclick = binDlg; $('live').onclick = liveDlg; $('who').onclick = () => { dlg('<p>Opening the list...</p>'); who('users'); };
$('out').onclick = async () => { api('signout').catch(() => {}); try { google.accounts.id.disableAutoSelect(); } catch (e) {} gate('You are signed out.'); };

if (window.top !== window) document.body.textContent = 'Please open the Media Manager in its own tab.';
else if (token) { $('gmsg').hidden = false; $('gmsg').textContent = 'Opening your photos...'; open().catch(e => { if (token) gate(e.message); }); } else gate();
window.MMtest = {signin};
}
