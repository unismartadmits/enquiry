/* Lead features: finder, call request, intake reminders, nearest branch, WhatsApp with ref codes.
   DPDP: a number is sent only after the visitor ticks the required consent boxes, with the consent
   wording version and time. Rows go to the "Website Actions" tab through Apps Script (US_LEAD_URL).
   With no US_LEAD_URL (the demo), nothing leaves the page. */
{
  const WA_NO = '918108772314';
  const LEAD_URL = window.US_LEAD_URL || '';
  const CONSENT_VERSION = 'web-v2 (14 Dec 2026)'; // v2: age question first; under 18 needs a parent/guardian's name, mobile and tick
  const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  const wa = t => `https://wa.me/${WA_NO}?text=${encodeURIComponent(t)}`;
  const $ = id => document.getElementById(id);
  // any number is accepted (Indian or international); unusual ones are flagged for the team, never refused
  const digits = v => String(v || '').replace(/\D/g, '').slice(0, 15);
  const cleanNo = v => { const x = String(v || '').replace(/[^\d+]/g, ''); return (x.startsWith('+') ? '+' : '') + digits(x); };
  const phoneOk = v => digits(v).length >= 8;
  const isIndian = v => { const d = digits(v); return /^[6-9]\d{9}$/.test(d) || /^91[6-9]\d{9}$/.test(d); };
  const ten = v => { let d = String(v || '').replace(/\D/g, ''); if (d.length > 10 && /^(91|0)/.test(d)) d = d.replace(/^(91|0)/, ''); return d.slice(0, 10); };
  const phoneFlag = v => isIndian(v) ? '' : 'Check number: not a standard Indian mobile. ';
  const page = (location.pathname.split('/').pop() || 'index.html').replace('.html', '') || 'index';

  // source: ?src= or utm_source on the first page of the visit, else the referring site
  let source = 'website';
  try {
    const q = new URLSearchParams(location.search), s = (q.get('src') || q.get('utm_source') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 30);
    const ref = document.referrer && !document.referrer.includes(location.host) ? new URL(document.referrer).hostname.replace(/^www\./, '') : '';
    source = sessionStorage.getItem('us-src') || s || ref || 'website';
    sessionStorage.setItem('us-src', source);
  } catch (e) {}

  const post = data => {
    if (!LEAD_URL) return Promise.resolve('demo');
    const body = JSON.stringify({web: 1, page, source, ...data});
    return fetch(LEAD_URL, {method: 'POST', mode: 'no-cors', headers: {'Content-Type': 'text/plain'}, body}).then(() => 'sent').catch(() => 'failed');
  };

  window.usPost = post;

  // ---------- WhatsApp with context and a ref code (no number reaches us; the code links the chat to the row) ----------
  const pageTopic = (document.querySelector('main h1')?.textContent || 'studying abroad').trim().slice(0, 80);
  let topic = pageTopic;
  const secs = [...document.querySelectorAll('[data-wa]')];
  if (secs.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) topic = e.target.dataset.wa; }), {rootMargin: '-45% 0px -45% 0px'});
    secs.forEach(s => {
      io.observe(s);
      if (s.querySelector('.fd,.bk-card')) return;
      const a = document.createElement('a'); a.className = 'wa-ask'; a.dataset.topic = s.dataset.wa; a.href = `https://wa.me/${WA_NO}`;
      a.innerHTML = '<svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z" fill="currentColor"/></svg>Ask about this on WhatsApp';
      (s.querySelector('.wrap') || s).appendChild(a);
    });
  }
  // every WhatsApp link carries its text BEFORE the tap (page + section + ref), so it works even where a tap opens the link directly
  const pageName = page === 'index' ? 'Home' : (document.title.split('|')[0] || pageTopic).trim().slice(0, 60);
  // the section in the middle of the screen right now (works with pinned sections too)
  const curTopic = () => { const m = innerHeight / 2; const s = secs.find(x => { const r = x.getBoundingClientRect(); return r.top <= m && r.bottom >= m; }); if (s) topic = s.dataset.wa; else if (scrollY < innerHeight * 0.6) topic = pageTopic; return topic; };
  const newRef = () => 'W-' + String(Math.floor(1000 + Math.random() * 9000));
  let REF = newRef();
  const waText = t => `Hi UniSmart, I was on your website (${pageName} page), reading about ${t}. (Ref ${REF})`;
  const waLinks = () => [...document.querySelectorAll(`a[href^="https://wa.me/${WA_NO}"]`)].filter(a => !a.dataset.keep && (a.dataset.us || !a.href.includes('text=')));
  const paintWa = () => waLinks().forEach(a => { a.dataset.us = '1'; a.href = wa(waText(a.dataset.topic || curTopic())); });
  window.usPaintWa = paintWa;
  paintWa();
  if (secs.length && 'IntersectionObserver' in window) {
    const io2 = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) paintWa(); }, {rootMargin: '-45% 0px -45% 0px'});
    secs.forEach(s => io2.observe(s));
    let tw = null; addEventListener('scroll', () => { clearTimeout(tw); tw = setTimeout(paintWa, 200); }, {passive: true});
  }
  document.addEventListener('click', e => {
    const a = e.target.closest(`a[href^="https://wa.me/${WA_NO}"]`); if (!a || a.dataset.keep) return;
    const t = a.dataset.topic || curTopic();
    if (a.dataset.us) a.href = wa(waText(t));
    post({action: 'whatsapp', ref: REF, section: t + ' · ' + pageName});
    setTimeout(() => { REF = newRef(); paintWa(); }, 1500);
  }, true);

  // ---------- consent, shared by every number field ----------
  const ls = $('ls');
  let pending = null;
  // ---------- age question first (DPDP s.9): 18+ ticks their own box; under 18 needs a parent or guardian ----------
  const istNow = () => new Date().toLocaleString('en-IN', {timeZone: 'Asia/Kolkata', day: 'numeric', month: 'short', year: 'numeric', hour: 'numeric', minute: '2-digit'}) + ' IST';
  const pTen = v => String(v || '').replace(/\D/g, '').replace(/^(91|0)(?=\d{10}$)/, '').slice(0, 10);
  const ageBits = root => { const b = root.querySelector('[data-agebox]'); return b && {b, age: b.dataset.age || '', self: b.querySelector('[name=c-call]'), par: b.querySelector('[name=c-par]'), pn: b.querySelector('[name=p-name]'), pp: b.querySelector('[name=p-phone]')}; };
  const ageEvt = b => b.dispatchEvent(new Event('agechange', {bubbles: true}));
  document.querySelectorAll('[data-agebox]').forEach(b => {
    const self = b.querySelector('[name=c-call]'), par = b.querySelector('[name=c-par]'), pp = b.querySelector('[name=p-phone]'), pn = b.querySelector('[name=p-name]');
    self.checked = false; par.checked = false; // consent is always given fresh on this visit
    b.querySelector('.ag-seg').addEventListener('click', e => {
      const x = e.target.closest('button[data-age]'); if (!x) return;
      b.dataset.age = x.dataset.age;
      b.querySelectorAll('.ag-seg button').forEach(y => { y.classList.toggle('on', y === x); y.setAttribute('aria-checked', y === x ? 'true' : 'false'); });
      b.querySelector('.ag-self').hidden = x.dataset.age !== '18+'; b.querySelector('.ag-par').hidden = x.dataset.age !== 'Under 18';
      b.classList.remove('need'); ageEvt(b);
    });
    self.addEventListener('change', () => { b.dataset.selfAt = self.checked ? istNow() : ''; ageEvt(b); });
    par.addEventListener('change', () => { b.dataset.parAt = par.checked ? istNow() : ''; ageEvt(b); });
    const ppMsg = document.createElement('small'); ppMsg.className = 'ag-msg'; ppMsg.hidden = true; pp.closest('label').after(ppMsg);
    pp.addEventListener('input', () => { pp.value = pTen(pp.value); const bad = pp.value.length === 10 && !/^[6-9]/.test(pp.value); ppMsg.hidden = !bad; ppMsg.textContent = bad ? 'This does not look like an Indian mobile number. It should start with 6, 7, 8 or 9.' : ''; ageEvt(b); });
    /* Send to my parent on WhatsApp (pl-v1, 14 Dec 2026): opens the student's WhatsApp to the parent with a confirm link */
    const pwa = document.createElement('a'); pwa.className = 'pwa'; pwa.target = '_blank'; pwa.rel = 'noopener'; pwa.hidden = true; pwa.textContent = '📲 Send to my parent on WhatsApp';
    const pwaN = document.createElement('small'); pwaN.className = 'pwa-n'; pwaN.hidden = true;
    ppMsg.after(pwa, pwaN); let pwaFor = '', pwaK = '';
    const rid = () => { const a = new Uint8Array(14); crypto.getRandomValues(a); return Array.from(a, x => 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789'[x % 56]).join(''); };
    const pwaSet = () => { const ok = /^[6-9]\d{9}$/.test(pp.value); pwa.hidden = !ok; if (!ok) { pwaN.hidden = true; return; }
      if (pwaFor !== pp.value) { pwaFor = pp.value; pwaK = 'p.' + rid(); pwaN.hidden = true; }
      pwa.href = 'https://wa.me/91' + pp.value + '?text=' + encodeURIComponent("Hi, I'm enquiring with UniSmart Admits (study abroad counselling, Mumbai). Because I'm under 18, they need a parent's OK before they call. Please confirm with one tap: https://unismartadmits.github.io/enquiry/parent/?k=" + pwaK); };
    pp.addEventListener('input', pwaSet);
    pwa.addEventListener('click', () => {
      const f = b.closest('form') || document, nm = f.querySelector('#ls-nm, #q-name');
      let when = ''; try { if (b.closest('#ls') && typeof whenText === 'function') when = whenText(); } catch (e) {}
      if (LEAD_URL) fetch(LEAD_URL, {method: 'POST', mode: 'no-cors', keepalive: true, headers: {'Content-Type': 'text/plain'}, body: JSON.stringify({pc: 1, op: 'mk', k: pwaK, pphone: pp.value, pname: pn.value.trim(), child: nm ? nm.value.trim() : '', src: 'website · ' + (b.closest('#ls') ? 'book a call' : 'homepage form'), when})}).catch(() => {});
      pwaN.textContent = 'Sent it? Your parent can confirm from that link. Carry on with this form.'; pwaN.hidden = false;
    });
    pn.addEventListener('input', () => ageEvt(b));
  });
  const consentOk = root => {
    const a = ageBits(root), upd = root.querySelector('[name=c-upd]');
    if (!a || !a.age) return {err: 'Please answer the first question: is the student 18 or older?', step: 'age'};
    const base = {consent: true, age: true, ageGroup: a.age, updates: !!(upd && upd.checked), consentVersion: CONSENT_VERSION};
    if (a.age === '18+') {
      if (!a.self.checked) return {err: 'Please tick the box so we can call or WhatsApp you.', step: 'self'};
      return {...base, consentTime: a.b.dataset.selfAt || istNow()};
    }
    if (!a.pn.value.trim()) return {err: "Please add the parent or guardian's name.", step: 'pname'};
    if (!/^[6-9]\d{9}$/.test(pTen(a.pp.value))) return {err: "Please add the parent or guardian's 10-digit mobile number.", step: 'pphone'};
    if (!a.par.checked) return {err: 'The parent or guardian needs to tick their box.', step: 'par'};
    const at = a.b.dataset.parAt || istNow();
    return {...base, consentTime: at, parentName: a.pn.value.trim().slice(0, 80), parentPhone: pTen(a.pp.value), parentConsent: true, parentConsentTime: at};
  };
  const minorNote = c => c && c.ageGroup === 'Under 18' ? `Under 18: call the parent first (${c.parentName}, ${c.parentPhone}). ` : '';
  const tipFor = c => ({age: 'Answer the age question at the top to start', self: 'Tick the box at the top to start', pname: "Add the parent or guardian's name and mobile, and tick their box to start", pphone: "Add the parent or guardian's name and mobile, and tick their box to start", par: "Add the parent or guardian's name and mobile, and tick their box to start"})[c.step] || '';
  window.usSend = lead => post({action: lead.kind, ref: 'S-' + Date.now().toString(36).slice(-5).toUpperCase(), phone: lead.phone, name: lead.name || '', told: minorNote(lead.consent) + (lead.note || ''), interest: lead.interest || '', section: lead.section || topic, ...lead.consent});
  const finish = (lead, res) => {
    $('ls-f').hidden = true; $('ls-done').hidden = false;
    if (lead.consent && lead.consent.ageGroup === 'Under 18') lead = {...lead, doneText: lead.doneText.replace(/will call you/, 'will call your parent or guardian first, then you,')};
    $('ls-dt').textContent = res === 'demo' ? `Demo: on the live site this reaches the UniSmart team now. ${lead.doneText}` : res === 'failed' ? 'We could not send it just now. Please message us on WhatsApp.' : `Done. ${lead.doneText}`;
    $('ls-wa').dataset.topic = lead.section || topic; paintWa();
    if (pending && pending.onDone) pending.onDone(lead);
  };
  // ---------- call window picker inside the pop-up (Book a Call on every page) ----------
  const WIN = [['Morning', '10 AM to 1 PM', 13], ['Afternoon', '1 PM to 4 PM', 16], ['Evening', '4 PM to 7 PM', 19]];
  const fmtD = (d, o) => d.toLocaleDateString('en-IN', o);
  const niceD = d => (d.toDateString() === new Date().toDateString() ? 'Today, ' : '') + fmtD(d, {weekday: 'long', day: 'numeric', month: 'long'});
  const openWins = d => WIN.filter(w => new Date(d.getFullYear(), d.getMonth(), d.getDate(), w[2] - 1) > new Date());
  const callDays = () => { const L = [], d0 = new Date(); for (let i = 0; L.length < 5 && i < 10; i++) { const d = new Date(d0.getFullYear(), d0.getMonth(), d0.getDate() + i); if (d.getDay() !== 0 && openWins(d).length) L.push(d); } return L; };
  let lwDays = [], lwDay = 0, lwWin = null;
  const drawWhen = () => {
    if (!lwDays.length) lwDays = callDays();
    const box = $('lw-days'), tm = $('lw-times'); if (!box) return;
    box.innerHTML = lwDays.map((d, i) => `<button type="button" role="tab" aria-selected="${i === lwDay}" data-d="${i}"><small>${d.toDateString() === new Date().toDateString() ? 'Today' : fmtD(d, {weekday: 'short'})}</small><b>${d.getDate()}</b></button>`).join('');
    const ow = openWins(lwDays[lwDay]); if (lwWin && !ow.find(w => w[0] === lwWin)) lwWin = null;
    tm.innerHTML = ow.map(w => `<button type="button" data-w="${w[0]}" class="${w[0] === lwWin ? 'on' : ''}"><b>${w[0]}</b><small>${w[1]}</small></button>`).join('');
  };
  const whenText = () => { const w = WIN.find(x => x[0] === lwWin); return w ? `${niceD(lwDays[lwDay])}, ${lwWin.toLowerCase()} (${w[1]})` : ''; };
  document.addEventListener('click', e => {
    const d = e.target.closest('#lw-days button'); if (d) { lwDay = +d.dataset.d; drawWhen(); return; }
    const t = e.target.closest('#lw-times button'); if (t) { lwWin = t.dataset.w; drawWhen(); $('ls-e').hidden = true; if (window.usTry) window.usTry(); }
  });
  window.usCall = () => window.usLead({kind: 'call request', when: true, section: 'book a call · ' + page, title: 'When should we call you?', text: 'Pick a day and a time of day. A counsellor calls you in that window.', button: 'Request my call', doneText: 'A counsellor will call you in that window.'});
  document.addEventListener('click', e => { const a = e.target.closest('[data-call]'); if (a && ls) { e.preventDefault(); window.usCall(); } });
  if (location.hash === '#call' && ls) setTimeout(() => window.usCall(), 500);

  // ---------- instant capture: the number goes out as soon as it is complete and both consent boxes are ticked ----------
  let sentNow = false, lockPh = () => {};
  const st = (msg, ok) => { const e = $('ls-st'); if (!e) return; e.hidden = !msg; e.textContent = msg || ''; e.classList.toggle('ok', !!ok); };
  const showErr = (msg, el) => { const err = $('ls-e'); err.textContent = msg; err.hidden = false; (el || err).classList.add('shake'); setTimeout(() => (el || err).classList.remove('shake'), 500); (el || err).scrollIntoView({block: 'center', behavior: 'smooth'}); };
  const buildLead = c => { const ph = $('ls-ph').value, lead = {...pending, phone: ph, name: $('ls-nm').value.trim(), consent: c}; if (pending.when) lead.note = 'Call ' + whenText(); lead.note = phoneFlag(ph) + (lead.note || ''); return lead; };
  const tryInstant = () => {
    if (!pending || sentNow) return;
    const phone = $('ls-ph').value;
    if (digits(phone).length < 10) { st(''); return; }
    const c = consentOk($('ls-f'));
    if (c.err) { st(tipFor(c) + ', then your number goes to our team.'); return; }
    if (pending.when && !lwWin) { st('Last step: pick Morning, Afternoon or Evening above and your number goes to our team.'); $('lw-times').classList.add('shake'); setTimeout(() => $('lw-times').classList.remove('shake'), 500); $('ls-when').scrollIntoView({block: 'nearest', behavior: 'smooth'}); return; }
    sentNow = true;
    window.usSend(buildLead(c)).then(r => st(r === 'demo' ? 'Demo: on the live site your number reaches our team now.' : r === 'failed' ? 'Could not send. Please tap the button below or WhatsApp us.' : '✓ Sent to the UniSmart team. Tap the button below to confirm.', r !== 'failed'));
    if (sentNow) $('ls-e').hidden = true;
  };
  window.usLead = opts => {
    pending = opts; sentNow = false; st('');
    if (!ls) return;
    lockPh();
    const lw = $('ls-when'); if (lw) { lw.hidden = !opts.when; if (opts.when) drawWhen(); }
    $('ls-h').textContent = opts.title; $('ls-p').textContent = opts.text || '';
    $('ls-b').textContent = opts.button || 'Send it'; $('ls-f').hidden = false; $('ls-done').hidden = true; $('ls-e').hidden = true;
    ls.hidden = false;
  };
  if (ls) {
    const close = () => { ls.hidden = true; };
    $('ls-x').addEventListener('click', close);
    ls.addEventListener('click', e => { if (e.target === ls) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !ls.hidden) close(); });
    let tIn = null;
    const ph = $('ls-ph'), mx = $('ls-max');
    const maxMsg = on => { mx.hidden = !on; if (on) { mx.classList.remove('shake'); void mx.offsetWidth; mx.classList.add('shake'); } };
    ph.addEventListener('beforeinput', e => {
      if (ph.readOnly) return;
      if (/^insert/.test(e.inputType) && ten(ph.value).length === 10 && ph.selectionStart === ph.selectionEnd && /\d/.test(e.data || '')) { e.preventDefault(); maxMsg(true); }
    });
    ph.addEventListener('input', () => {
      const raw = ph.value.replace(/\D/g, ''), v = ten(ph.value);
      if (raw.length > v.length && v.length === 10 && !/^(91|0)/.test(raw)) maxMsg(true); else if (v.length < 10) maxMsg(false);
      ph.value = v; clearTimeout(tIn);
      if (v.length === 10) tryInstant(); else st('');
    });
    const locked = () => !!consentOk($('ls-f')).err;
    const nudge = () => { const c = $('ls-f').querySelector('[data-agebox]'); c.classList.add('shake', 'need'); setTimeout(() => c.classList.remove('shake'), 500); st(tipFor(consentOk($('ls-f'))) + ', then type your number.'); };
    ph.addEventListener('pointerdown', () => { if (ph.readOnly) nudge(); });
    ph.addEventListener('focus', () => { if (ph.readOnly) nudge(); });
    ph.addEventListener('keydown', e => { if (ph.readOnly && e.key.length === 1) nudge(); });
    lockPh = () => {
      const L = locked(); ph.readOnly = L; ph.closest('label').classList.toggle('locked', L);
      const minor = ($('ls-f').querySelector('[data-agebox]').dataset.age === 'Under 18');
      ph.placeholder = L ? 'Answer the question above first' : minor ? "Student's 10-digit mobile" : '10-digit mobile number';
      ph.closest('label').firstChild.textContent = minor ? "Student's WhatsApp number" : 'WhatsApp number';
      if (!L) { $('ls-f').querySelector('[data-agebox]').classList.remove('need'); if (/^(Answer|Tick|Add)/.test($('ls-st').textContent)) st(''); }
      return L;
    };
    $('ls-f').addEventListener('agechange', () => { const was = ph.readOnly; if (!lockPh() && was && !ph.value && document.activeElement?.name !== 'p-phone' && document.activeElement?.name !== 'p-name') setTimeout(() => ph.focus(), 30); tryInstant(); });
    $('ls-f').addEventListener('change', e => { if (e.target.name === 'c-upd') tryInstant(); });
    window.usTry = tryInstant;
    $('ls-f').addEventListener('submit', e => {
      e.preventDefault();
      const phone = $('ls-ph').value, name = $('ls-nm').value.trim(), err = $('ls-e');
      if (pending.when && !lwWin) { showErr('Pick a time of day for our call (Morning, Afternoon or Evening).', $('lw-times')); return; }
      const c = consentOk($('ls-f')); if (c.err) { showErr(c.err, $('ls-f').querySelector('[data-agebox]')); return; }
      if (digits(phone).length !== 10) { showErr('Enter your 10-digit mobile number.', $('ls-ph')); $('ls-ph').focus(); return; }
      const lead = buildLead(c);
      if (sentNow) { finish(lead, LEAD_URL ? 'sent' : 'demo'); return; }
      sentNow = true; $('ls-b').disabled = true; window.usSend(lead).then(r => { $('ls-b').disabled = false; finish(lead, r); });
    });
  }

  // ---------- reach-out form: saves right here, same consent ----------
  const rf = $('enq');
  if (rf) {
    const ph = $('q-phone'), qf = $('q-fields');
    ph.addEventListener('input', () => { ph.value = ten(ph.value); });
    // every field stays locked until the age question and the right consent box are done
    const qLock = () => { const c = consentOk(rf), L = !!c.err; qf.classList.toggle('locked', L); qf.querySelectorAll('input,select').forEach(x => { x.disabled = L; }); $('q-tip').textContent = L ? tipFor(c) : 'Your consent is saved with the date and time'; if (!L) $('q-err').hidden = true; };
    rf.addEventListener('agechange', qLock); qLock();
    qf.addEventListener('pointerdown', () => { if (qf.classList.contains('locked')) { const b = rf.querySelector('[data-agebox]'); b.classList.add('shake', 'need'); setTimeout(() => b.classList.remove('shake'), 500); } });
    rf.addEventListener('submit', e => {
      e.preventDefault(); const err = $('q-err');
      const c = consentOk(rf); if (c.err) { err.textContent = c.err; err.hidden = false; return; }
      if (digits(ph.value).length !== 10) { err.textContent = c.ageGroup === 'Under 18' ? "Enter the student's 10-digit mobile number." : 'Enter your 10-digit mobile number.'; err.hidden = false; ph.focus(); return; }
      err.hidden = true;
      const v = id => $(id).value;
      const told = [v('q-course'), v('q-country'), [v('q-month'), v('q-year')].filter(Boolean).join(' ')].filter(Boolean).join(' · ') || 'Asked for a call back';
      const btn = rf.querySelector('button[type=submit]'); btn.disabled = true;
      window.usSend({kind: 'form', phone: ph.value, name: v('q-name').trim(), note: phoneFlag(ph.value) + told, interest: v('q-country'), section: 'reach-out form', consent: c}).then(r => {
        btn.hidden = true; const d = $('q-done'); d.hidden = false;
        d.textContent = r === 'demo' ? 'Demo: on the live site this reaches the UniSmart team now. A counsellor will call you.' : r === 'failed' ? 'We could not send it just now. Please WhatsApp us on +91 81087 72314.' : (c.ageGroup === 'Under 18' ? 'Thank you. A UniSmart counsellor will call your parent or guardian soon.' : 'Thank you. A UniSmart counsellor will call you soon.');
      });
    });
  }

  // ---------- finder ----------
  const fd = $('fd-body');
  if (fd) {
    // rough yearly cost in Indian rupees lakh (tuition + living), for guidance only
    const C = [
      ['Germany', 'germany', 10, 14, 'Public universities charge little or no tuition. Many master\'s are taught in English.'],
      ['Italy', 'italy', 10, 15, 'Low public tuition, with income-based fee cuts and regional scholarships.'],
      ['France', 'france', 12, 20, 'Low public fees, plus business and engineering schools with English programmes.'],
      ['Luxembourg', 'luxembourg', 12, 18, 'Low public tuition and a small, international university.'],
      ['Dubai', 'dubai', 15, 25, 'Branch campuses of UK and Australian universities, close to home.'],
      ['Sweden', 'sweden', 18, 28, 'English-taught master\'s with a strong research and sustainability focus.'],
      ['Ireland', 'ireland', 22, 32, 'English-speaking, with tech and pharma hubs and a 2-year stay-back for master\'s.'],
      ['Canada', 'canada', 22, 35, 'Co-op programmes and post-study work permits.'],
      ['United Kingdom', 'uk', 28, 40, 'One-year master\'s and a 2-year Graduate Route visa.'],
      ['New Zealand', 'new-zealand', 25, 35, 'Smaller classes and post-study work rights.'],
      ['Singapore', 'singapore', 25, 40, 'Top-ranked Asian universities, close to India.'],
      ['Australia', 'australia', 30, 45, 'Post-study work rights and strong student cities.'],
      ['Switzerland', 'switzerland', 35, 50, 'World-famous hospitality schools and top technical universities.'],
      ['USA', 'usa', 35, 60, 'The widest choice of universities, plus STEM work options after study.'],
    ];
    const LEVEL = {ug: null, pg: null, mba: ['USA', 'United Kingdom', 'Canada', 'France', 'Singapore', 'Dubai', 'Australia', 'Ireland'], med: ['United Kingdom', 'Ireland', 'Germany', 'Italy']};
    const Q = [
      ['lvl', 'What do you want to study?', [['ug', 'Bachelor\'s (after 12th)'], ['pg', 'Master\'s (MS / MSc)'], ['mba', 'MBA'], ['med', 'Medicine (MBBS)']]],
      ['mk', 'Your latest marks (12th or degree)?', [['a', 'Below 60%'], ['b', '60 to 70%'], ['c', '70 to 80%'], ['d', 'Above 80%']]],
      ['bud', 'Yearly budget for fees and living?', [['15', 'Under ₹15 lakh'], ['25', '₹15 to 25 lakh'], ['40', '₹25 to 40 lakh'], ['99', 'Above ₹40 lakh']]],
      ['en', 'English test?', [['no', 'Not taken yet'], ['mid', 'IELTS 6 to 6.5 (or similar)'], ['hi', 'IELTS 7 or more']]],
      ['in', 'When do you want to start?', [['j27', 'January 2027'], ['s27', 'September 2027'], ['j28', 'January 2028'], ['s28', 'September 2028 or later']]],
    ];
    const A = {}; let step = 0, unlocked = false;
    const prog = $('fd-prog');
    const ask = () => {
      const [k, q, opts] = Q[step]; prog.style.width = (step / Q.length * 100) + '%';
      fd.innerHTML = `<p class="fd-n">Question ${step + 1} of ${Q.length}</p><h3>${q}</h3><div class="fd-opts">${opts.map(([v, l]) => `<button type="button" data-v="${v}" ${A[k] === v ? 'class="on"' : ''}>${l}</button>`).join('')}</div>${step ? '<button type="button" class="fd-back">Back</button>' : ''}`;
    };
    const label = k => Q.find(q => q[0] === k)[2].find(o => o[0] === A[k])[1];
    const result = () => {
      prog.style.width = '100%';
      const max = +A.bud, allow = LEVEL[A.lvl];
      let list = C.filter(c => !allow || allow.includes(c[0])).map(c => ({c, fit: c[2] <= max ? 2 : c[2] <= max * 1.25 ? 1 : 0})).filter(x => x.fit);
      list.sort((a, b) => b.fit - a.fit || (A.mk === 'd' ? b.c[3] - a.c[3] : a.c[2] - b.c[2]));
      const near = list.length > 0;
      if (!near) list = C.filter(c => !allow || allow.includes(c[0])).sort((a, b) => a[2] - b[2]).slice(0, 3).map(c => ({c, fit: 0}));
      const card = ({c, fit}) => `<a class="fd-c" href="${c[1]}.html"><b>${c[0]}</b><span>${c[4]}</span><small>About ₹${c[2]} to ${c[3]} lakh a year${fit === 1 ? ', a stretch: a loan can bridge it' : fit === 0 ? ', above your budget' : ''}</small></a>`;
      const tips = [];
      if (A.en === 'no') tips.push('Book your IELTS or TOEFL early. Most offers need the score.');
      if (A.lvl === 'med') tips.push('To practise in India later, you must qualify NEET-UG and follow NMC rules.');
      if (A.mk === 'a') tips.push('With marks below 60%, we look at universities that weigh your full profile, not marks alone.');
      if (A.in === 'j27') tips.push('January 2027 is close. Apply this month where intakes are still open.');
      const top = list[0], rest = list.slice(1, 6);
      const told = `${label('lvl')} · ${label('mk')} · ${label('bud')} · ${label('en')} · ${label('in')}`;
      const interest = [top, ...rest].map(x => x.c[0]).join(', ');
      fd.innerHTML = `<p class="fd-n">Your best match</p>${card(top)}
        ${rest.length ? `<div class="fd-more ${unlocked ? '' : 'lock'}"><p class="fd-n">${near ? `${rest.length} more ${rest.length === 1 ? 'country' : 'countries'} within or near your budget` : 'Closest options, above your budget'}</p><div class="fd-list">${rest.map(card).join('')}</div>
        ${unlocked ? '' : `<div class="fd-gate"><p>See all ${rest.length + 1} ${near ? 'matches' : 'options'} and your document checklist</p><button class="btn btn-red" type="button" id="fd-unlock">WhatsApp me my full list</button></div>`}</div>` : ''}
        ${unlocked ? `<p class="fd-tip"><a href="profile-check.html">Open your document checklist</a></p>` : ''}
        ${tips.length ? `<ul class="fd-tips">${tips.map(t => `<li>${t}</li>`).join('')}</ul>` : ''}
        <p class="fd-fine">Costs are rough yearly ranges for fees and living, as a guide only. A counsellor will confirm them for your course.</p>
        <div class="fd-acts"><button type="button" class="btn btn-ol" id="fd-again">Start again</button><a class="btn btn-ol" href="https://wa.me/${WA_NO}" data-topic="my finder result: ${esc(told)}, top match ${esc(top.c[0])}">Discuss on WhatsApp</a></div>`;
      const u = $('fd-unlock');
      if (u) u.addEventListener('click', () => window.usLead({kind: 'finder', section: 'finder', title: 'Where should we WhatsApp your full list?', text: 'We send your matches and document checklist to this number.', button: 'Send my list', note: told, interest, doneText: 'Your full list is open below.', onDone: () => { unlocked = true; result(); }}));
    };
    fd.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.v) { A[Q[step][0]] = b.dataset.v; step++; step < Q.length ? ask() : result(); }
      else if (b.classList.contains('fd-back')) { step--; ask(); }
      else if (b.id === 'fd-again') { step = 0; ask(); }
    });
    ask();
  }

  // ---------- "When should we call you?": a day and a time of day; we set the exact time ----------
  const days = $('bk-days');
  if (days) {
    const WIN = [['Morning', '10 AM to 1 PM', 13], ['Afternoon', '1 PM to 4 PM', 16], ['Evening', '4 PM to 7 PM', 19]];
    const list = []; const d0 = new Date();
    for (let i = 0; list.length < 6 && i < 10; i++) { const d = new Date(d0.getFullYear(), d0.getMonth(), d0.getDate() + i); if (d.getDay() !== 0) list.push(d); }
    let day = 0, win = null;
    const fmt = (d, o) => d.toLocaleDateString('en-IN', o);
    const nice = d => (d.toDateString() === new Date().toDateString() ? 'Today, ' : '') + fmt(d, {weekday: 'long', day: 'numeric', month: 'long'});
    const draw = () => {
      days.innerHTML = list.map((d, i) => `<button type="button" role="tab" aria-selected="${i === day}" data-d="${i}"><small>${i === 0 ? 'Today' : fmt(d, {weekday: 'short'})}</small><b>${d.getDate()}</b><small>${fmt(d, {month: 'short'})}</small></button>`).join('');
      const d = list[day], now = new Date();
      const open = WIN.filter(w => new Date(d.getFullYear(), d.getMonth(), d.getDate(), w[2] - 1) > now);
      if (win && !open.find(w => w[0] === win)) win = null;
      $('bk-times').innerHTML = open.length ? open.map(w => `<button type="button" data-w="${w[0]}" ${w[0] === win ? 'class="on"' : ''}><b>${w[0]}</b><small>${w[1]}</small></button>`).join('') : '<p class="bk-none">Too late for today. Pick another day.</p>';
      $('bk-go').disabled = !win;
      const w = WIN.find(x => x[0] === win);
      $('bk-note').textContent = win ? `${nice(d)}, ${win.toLowerCase()} (${w[1]}).` : 'Pick a day and a time of day. We call you in that window.';
    };
    days.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { day = +b.dataset.d; draw(); } });
    $('bk-times').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { win = b.dataset.w; draw(); } });
    $('bk-go').addEventListener('click', () => {
      const when = $('bk-note').textContent;
      window.usLead({kind: 'call request', section: 'when should we call you', title: 'Where should we call you?', text: `${when} A counsellor calls this number in that window.`, button: 'Request my call', note: `Call ${when.replace(/\.$/, '')}`, doneText: 'A counsellor will call you in that window.', onDone: () => { $('bk-note').textContent = 'Requested: ' + when; $('bk-go').disabled = true; }});
    });
    draw();
  }

  // ---------- intake countdown ----------
  const cd = $('cd');
  if (cd) {
    const I = [['UK', 'January 2027', '2027-01-25'], ['Canada', 'January 2027', '2027-01-11'], ['USA', 'Fall 2027', '2027-08-23'], ['UK', 'September 2027', '2027-09-20'], ['Ireland', 'September 2027', '2027-09-13'], ['Canada', 'September 2027', '2027-09-07'], ['Germany', 'Winter 2027', '2027-10-01'], ['Australia', 'February 2028', '2028-02-21']];
    const now = new Date(); const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    const todo = m => m > 12 ? 'Plan your tests and shortlist' : m > 8 ? 'Take your tests and start your SOP' : m > 5 ? 'Apply now: deadlines are closing' : m > 3 ? 'Accept your offer, arrange the loan and funds' : m > 1 ? 'Visa file and travel' : 'Very close: look at the next intake';
    const rows = I.map(([c, n, d]) => { const [y, mo, da] = d.split('-').map(Number); const days = Math.round((new Date(y, mo - 1, da) - today) / 864e5); return {c, n, days, m: days / 30.4}; }).filter(r => r.days > 0);
    cd.innerHTML = rows.map(r => `<div class="cd-c"><small>${esc(r.c)} · ${esc(r.n)}</small><b>${r.days}</b><span>days to go</span><p>${todo(r.m)}</p><button type="button" class="btn btn-ol" data-c="${esc(r.c)}" data-n="${esc(r.n)}">Remind me on WhatsApp</button></div>`).join('') + '<p class="cd-fine">Start dates are typical. Each university sets its own, and application deadlines come months earlier.</p>';
    cd.addEventListener('click', e => { const b = e.target.closest('button[data-c]'); if (!b) return;
      const what = `${b.dataset.c} ${b.dataset.n}`;
      window.usLead({kind: 'intake reminder', section: 'intake countdown', interest: b.dataset.c, title: `Reminders for ${what}`, text: 'We WhatsApp you before each deadline for this intake.', button: 'Remind me', note: `Reminders for ${what} intake`, doneText: `You will get reminders for ${what}.`, onDone: () => { b.textContent = 'Reminders on'; b.disabled = true; }}); });
  }

  // ---------- Remove my details: a request the team confirms on WhatsApp before deleting ----------
  const rm = $('rm-f');
  if (rm) {
    const ph = $('rm-ph'); ph.addEventListener('input', () => { ph.value = cleanNo(ph.value); });
    rm.addEventListener('submit', e => {
      e.preventDefault(); const err = $('rm-e');
      if (!phoneOk(ph.value)) { err.textContent = 'Enter the number you gave us.'; err.hidden = false; return; }
      err.hidden = true; const what = rm.querySelector('[name=rm-what]:checked').value;
      post({action: 'withdraw request', ref: 'R-' + Date.now().toString(36).slice(-5).toUpperCase(), phone: ph.value, told: what, section: 'remove my details'}).then(r => {
        rm.hidden = true; const d = $('rm-done'); d.hidden = false;
        d.textContent = r === 'demo' ? 'Demo: on the live site this request reaches the UniSmart team now.' : r === 'failed' ? 'We could not send it just now. Please WhatsApp "REMOVE" to +91 81087 72314.' : 'Request received. We will WhatsApp this number to confirm, then act on it within 7 days.';
      });
    });
  }

  // ---------- "Find the nearest branch near me": the location is used on this phone only, never sent ----------
  const nb = $('nb-go');
  if (nb) {
    const B = [['BKC', 19.0660, 72.8650], ['Churchgate', 18.9440, 72.8270], ['Andheri East', 19.1136, 72.8697], ['Ghatkopar West', 19.0860, 72.9080], ['Thane', 19.2183, 72.9781], ['Virar', 19.4559, 72.8114]];
    const km = (a, b, c, d) => { const r = x => x * Math.PI / 180; const h = Math.sin(r(c - a) / 2) ** 2 + Math.cos(r(a)) * Math.cos(r(c)) * Math.sin(r(d - b) / 2) ** 2; return 2 * 6371 * Math.asin(Math.sqrt(h)); };
    const mark = (name, extra) => {
      document.querySelectorAll('.ofc a').forEach(a => a.classList.toggle('near', a.dataset.b === name));
      $('nb-out').textContent = `Your nearest branch is ${name}${extra || ''}.`;
      const el = document.querySelector(`.ofc a[data-b="${name}"]`); if (el) el.scrollIntoView({behavior: 'smooth', block: 'center'});
    };
    const pick = $('nb-area');
    pick.addEventListener('change', () => { if (pick.value) mark(pick.value); });
    nb.addEventListener('click', () => {
      $('nb-out').textContent = 'Finding you…';
      const fail = () => { $('nb-out').textContent = 'We could not get your location. Choose your area instead.'; $('nb-pick').hidden = false; pick.focus(); };
      if (!navigator.geolocation) return fail();
      try {
        navigator.geolocation.getCurrentPosition(p => {
          const best = B.map(b => [b[0], km(p.coords.latitude, p.coords.longitude, b[1], b[2])]).sort((a, b) => a[1] - b[1])[0];
          mark(best[0], `, about ${Math.max(1, Math.round(best[1]))} km away`);
        }, fail, {timeout: 8000, maximumAge: 600000});
      } catch (e) { fail(); }
    });
  }
}
