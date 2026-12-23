/* ───────────── Media Manager API (unismartadmits.com/media) ─────────────
 * Photos of the smart card, the enquiry form and the website.
 * Login = Google sign-in. Allowed emails live in Script properties, never in this code:
 *   MEDIA_CLIENT_ID = the Google sign-in client id (public)
 *   MEDIA_USERS     = {"main":"...","users":["..."]}  only "main" can change the list (page: Who can sign in)
 * Every call checks the email against the list again, so a removed person loses access at once.
 * State = one JSON file per site (test / live) in the private Drive folder "Website Media".
 * draft = what the manager shows, live = what visitors get (?media=live). "Make live" copies draft to live. */
const MEDIA_FOLDER = 'Website Media';
const MEDIA_HOURS = 6;

function mediaEnv_(v) { return v === 'live' ? 'live' : 'test'; }

/** Public, read only: just the live choices, no drafts, no names. */
function mediaPublic_(env) {
  env = mediaEnv_(env);
  const cache = CacheService.getScriptCache(), hit = cache.get('media_' + env);
  if (hit) return JSON.parse(hit);
  const s = mediaRead_(env), r = { ok: true, v: s.liveRev || 0, web: s.live.web, card: s.live.card };
  try { cache.put('media_' + env, JSON.stringify(r), 600); } catch (e) {}
  return r;
}

function mediaFolder_() {
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('MEDIA_FOLDER_ID');
  if (id) return DriveApp.getFolderById(id);
  const f = DriveApp.createFolder(MEDIA_FOLDER);
  p.setProperty('MEDIA_FOLDER_ID', f.getId());
  return f;
}
function mediaEmpty_() { return { rev: 0, liveRev: 0, draft: { web: {}, card: {}, form: {}, strength: {} }, live: { web: {}, card: {}, form: {}, strength: {} }, src: {}, bin: [], n: 0 }; }
function mediaRead_(env) {
  const id = PropertiesService.getScriptProperties().getProperty('MEDIA_FILE_' + env);
  if (!id) return mediaEmpty_();
  return JSON.parse(DriveApp.getFileById(id).getBlob().getDataAsString('UTF-8'));
}
function mediaWrite_(env, s) {
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('MEDIA_FILE_' + env), t = JSON.stringify(s);
  if (t.length > 4e6) throw new Error('Too many saved changes. Please tell the team.');
  if (id) DriveApp.getFileById(id).setContent(t);
  else p.setProperty('MEDIA_FILE_' + env, mediaFolder_().createFile('media-state-' + env + '.json', t, 'application/json').getId());
}

function mediaUsers_() {
  let u = {}; try { u = JSON.parse(PropertiesService.getScriptProperties().getProperty('MEDIA_USERS') || '{}'); } catch (e) {}
  return { main: String(u.main || '').toLowerCase(), users: (u.users || []).map(x => String(x).toLowerCase()) };
}
function mediaAllowed_(email) { const u = mediaUsers_(); return !!email && (email === u.main || u.users.indexOf(email) >= 0); }

/** Google's own check of the sign-in ticket. Returns the email, or throws. */
function mediaGoogle_(cred) {
  const cid = PropertiesService.getScriptProperties().getProperty('MEDIA_CLIENT_ID');
  if (!cid) throw new Error('Google sign-in is not set up yet.');
  if (!/^[\w-]+\.[\w-]+\.[\w-]+$/.test(String(cred || ''))) throw new Error('Please sign in with Google again.');
  const res = UrlFetchApp.fetch('https://oauth2.googleapis.com/tokeninfo?id_token=' + encodeURIComponent(cred), { muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error('Please sign in with Google again.');
  const t = JSON.parse(res.getContentText());
  if (t.aud !== cid || ['accounts.google.com', 'https://accounts.google.com'].indexOf(t.iss) < 0 ||
    String(t.email_verified) !== 'true' || Number(t.exp) * 1000 < Date.now()) throw new Error('Please sign in with Google again.');
  return String(t.email).toLowerCase();
}

/** Only our own uploads (Google picture links) or photos that already ship with the website. */
function mediaUrl_(u) {
  u = String(u || '');
  if (/^https:\/\/lh3\.googleusercontent\.com\/d\/[\w-]{20,80}=w\d{2,4}$/.test(u) || /^https:\/\/images\.unsplash\.com\/photo-[\w-]{10,80}(\?[\w=&.,-]{0,120})?$/.test(u) || /^assets\/img\/[\w-]+\.(jpg|png|webp)$/.test(u) || /^card\/([a-z]{2,20}\/)?(founder|logo|photo)\.(webp|png)$/.test(u)) return u;
  throw new Error('That picture link is not allowed.');
}
function mediaText_(t, n) { return String(t == null ? '' : t).replace(/[\u0000-\u001f<>]/g, ' ').slice(0, n); }
function mediaEdits_(e) {
  const o = {}, lim = { z: [1, 3], x: [-1, 1], y: [-1, 1], r: [0, 3], fh: [-1, 1], fv: [-1, 1], br: [50, 150], ct: [50, 150], op: [20, 100], dk: [0, 80] };
  Object.keys(lim).forEach(k => { const v = Number(e && e[k]); if (isFinite(v)) o[k] = Math.max(lim[k][0], Math.min(lim[k][1], v)); });
  o.sh = ['fit', '1', '0.8', '1.777'].indexOf(String(e && e.sh)) >= 0 ? String(e.sh) : 'fit';
  return o;
}
function mediaItem_(x) {
  const o = {};
  if (x.i != null) { o.i = Math.floor(Number(x.i)); if (!(o.i >= 0 && o.i < 60)) throw new Error('Bad photo'); } else o.n = 1;
  if (x.u) o.u = mediaUrl_(x.u); else if (o.n) throw new Error('Bad photo');
  if (x.c != null) o.c = mediaText_(x.c, 80);
  if (x.s != null) o.s = mediaText_(x.s, 140);
  return o;
}
function mediaSection_(v) {
  if (!v || !Array.isArray(v.b) || !Array.isArray(v.items) || v.b.length > 60 || v.items.length > 40) throw new Error('Bad section');
  return { b: v.b.map(b => mediaText_(b, 60)), items: v.items.map(mediaItem_) };
}
function mediaFormKind_(k) {
  k = String(k);
  if (k === 'course' || k === 'country' || (k.indexOf('c:') === 0 && ADMIN_COUNTRIES.indexOf(k.slice(2)) >= 0)) return k;
  throw new Error('Unknown setting');
}

/** Form pictures: live = the Form Settings tab (shared with the old enquiry admin page). */
function mediaFormLive_() {
  const sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(SETTINGS_TAB), o = { form: {}, strength: {} };
  const rows = sh.getRange(1, 1, sh.getLastRow(), 2).getValues(), get = l => { for (const r of rows) if (String(r[0]).trim() === l) return r[1]; return ''; };
  ['course', 'country'].forEach(k => { o.form[k] = pictureLink_(get(ADMIN_ROWS[k])); const n = Number(get(ADMIN_ROWS[k + '-strength'])); o.strength[k] = n >= 5 && n <= 60 ? n : 22; });
  ADMIN_COUNTRIES.forEach(c => { o.form['c:' + c] = pictureLink_(get('Picture: ' + c)); });
  return o;
}
function mediaFormPublish_(form, strength) {
  const sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(SETTINGS_TAB), a = sh.getRange(1, 1, sh.getLastRow(), 1).getValues().map(r => String(r[0]).trim());
  const set = (l, v) => { const i = a.indexOf(l); if (i < 0) throw new Error('Row "' + l + '" is missing.'); sh.getRange(i + 1, 2).setValue(v); };
  Object.keys(form).forEach(k => set(ADMIN_ROWS[k] || 'Picture: ' + k.slice(2), form[k]));
  Object.keys(strength).forEach(k => set(ADMIN_ROWS[k + '-strength'], strength[k]));
  CacheService.getScriptCache().remove('formSettings');
}

/** Test copy of the form (?settings=1&env=test): the real settings with the test site's own changes on top. */
function mediaTestSettings_() {
  const r = JSON.parse(JSON.stringify(formSettings_())), l = mediaRead_('test').live;
  if ('course' in l.form) r.courseImage = l.form.course;
  if ('country' in l.form) r.countryImage = l.form.country;
  if (l.strength.course) r.courseStrength = l.strength.course;
  if (l.strength.country) r.countryStrength = l.strength.country;
  Object.keys(l.form).forEach(k => { if (k.indexOf('c:') === 0) { if (l.form[k]) r.countryImages[k.slice(2)] = l.form[k]; else delete r.countryImages[k.slice(2)]; } });
  return r;
}

function mediaView_(env, s, email) {
  const f = mediaFormLive_(), u = mediaUsers_();
  if (env === 'test') { Object.assign(f.form, s.live.form); Object.assign(f.strength, s.live.strength); }
  return { ok: true, email: email, isMain: email === u.main, rev: s.rev, n: s.n || 0, draft: s.draft, src: s.src, bin: s.bin, formLive: f, countries: ADMIN_COUNTRIES };
}

function mediaApi_(d) {
  const cache = CacheService.getScriptCache(), op = String(d.media), env = mediaEnv_(d.env);
  if (op === 'partners') return partnerApi_(d); // Partner.gs
  if (op === 'signin') {
    const email = mediaGoogle_(d.cred);
    if (!mediaAllowed_(email)) return { ok: false, denied: true, email: email, error: 'No access' };
    const token = Utilities.getUuid() + Utilities.getUuid();
    cache.put('med_' + token, email, MEDIA_HOURS * 3600);
    return { ok: true, token: token, email: email };
  }
  const email = d.token ? cache.get('med_' + String(d.token)) : '';
  if (!email || !mediaAllowed_(email)) return { ok: false, relogin: true, error: 'Please sign in again.' };
  if (op === 'signout') { cache.remove('med_' + d.token); return { ok: true }; }
  if (op === 'get') return mediaView_(env, mediaRead_(env), email);

  if (op === 'users' || op === 'adduser' || op === 'deluser') {
    const u = mediaUsers_();
    if (email !== u.main) return { ok: false, error: 'Only the main email can see or change this list.' };
    if (op !== 'users') {
      const lock = LockService.getScriptLock(); lock.waitLock(15000);
      try {
        const now = mediaUsers_(), e = String(d.email || '').trim().toLowerCase();
        if (!/^[^@\s"'<>]+@[^@\s"'<>]+\.[^@\s"'<>]+$/.test(e) || e.length > 100) return { ok: false, error: 'That does not look like an email address.' };
        if (e === now.main) return { ok: false, error: op === 'adduser' ? 'That is already the main email.' : 'The main email cannot be removed.' };
        now.users = now.users.filter(x => x !== e);
        if (op === 'adduser') { if (now.users.length >= 20) return { ok: false, error: 'The list is full (20 people).' }; now.users.push(e); }
        PropertiesService.getScriptProperties().setProperty('MEDIA_USERS', JSON.stringify(now));
        u.users = now.users;
      } finally { lock.releaseLock(); }
    }
    return { ok: true, main: u.main, users: u.users };
  }

  if (op === 'upload') {
    const m = String(d.data || '').match(/^data:(image\/(?:jpeg|png|webp));base64,([A-Za-z0-9+\/=]+)$/);
    if (!m) throw new Error('Please pick a JPG, PNG or WEBP picture.');
    const bytes = Utilities.base64Decode(m[2]);
    if (bytes.length > 4 * 1024 * 1024) throw new Error('This picture is too big.');
    const file = mediaFolder_().createFile(Utilities.newBlob(bytes, m[1], 'photo-' + Utilities.formatDate(new Date(), TZ, 'yyyyMMdd-HHmmss') + '.' + m[1].split('/')[1]));
    file.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW);
    return { ok: true, url: 'https://lh3.googleusercontent.com/d/' + file.getId() + '=w1600' };
  }
  if (op === 'file') { // the original of one of OUR pictures, so it can be edited again
    const id = (mediaUrl_(d.url).match(/\/d\/([\w-]+)=/) || [])[1];
    if (!id) throw new Error('Not found');
    const file = DriveApp.getFileById(id), ps = file.getParents(); let ours = false;
    while (ps.hasNext()) { const p = ps.next(); if (p.getId() === mediaFolder_().getId() || p.getName() === PIC_FOLDER) ours = true; }
    const b = file.getBlob();
    if (!ours || !/^image\/(jpeg|png|webp)$/.test(b.getContentType())) throw new Error('Not found');
    return { ok: true, data: 'data:' + b.getContentType() + ';base64,' + Utilities.base64Encode(b.getBytes()) };
  }

  if (op === 'save' || op === 'publish') {
    const lock = LockService.getScriptLock(); lock.waitLock(20000);
    try {
      const s = mediaRead_(env);
      if (Number(d.rev) !== s.rev) return { ok: false, stale: true, error: 'Someone else changed the photos. The page was refreshed, please try again.' };
      if (op === 'save') {
        const web = d.web || {}, card = d.card || {}, form = d.form || {}, st = d.strength || {};
        Object.keys(web).forEach(k => { if (!/^[a-z0-9-]+#\d{1,2}$/.test(k)) throw new Error('Bad page'); if (web[k] === null) delete s.draft.web[k]; else s.draft.web[k] = mediaSection_(web[k]); });
        Object.keys(card).forEach(k => { if (!/^[a-z]{2,20}$/.test(k)) throw new Error('Bad card'); if (card[k] === null) delete s.draft.card[k]; else if (card[k] === '' && k !== 'logo') s.draft.card[k] = ''; else s.draft.card[k] = mediaUrl_(card[k]); });
        Object.keys(form).forEach(k => { s.draft.form[mediaFormKind_(k)] = form[k] ? mediaUrl_(form[k]) : ''; });
        ['course', 'country'].forEach(k => { if (k in st) s.draft.strength[k] = Math.max(5, Math.min(60, Math.round(Number(st[k])) || 22)); });
        Object.keys(d.src || {}).forEach(u => { s.src[mediaUrl_(u)] = { o: mediaUrl_(d.src[u].o), e: mediaEdits_(d.src[u].e) }; });
        if (Array.isArray(d.bin)) s.bin = d.bin.slice(0, 100).map(b => {
          const o = { t: ['web', 'card', 'form'].indexOf(b.t) >= 0 ? b.t : 'web', k: mediaText_(b.k, 60), j: Math.max(0, Math.min(60, Number(b.j) || 0)), w: mediaText_(b.w, 80), c: mediaText_(b.c, 80), u: b.u ? mediaUrl_(b.u) : '' };
          if (b.x) o.x = mediaItem_(b.x); return o; });
        s.n = Math.max(0, Math.min(999, Math.floor(Number(d.n)) || 0));
      } else {
        if (env === 'live') { mediaFormPublish_(s.draft.form, s.draft.strength); }
        else { Object.assign(s.live.form, s.draft.form); Object.assign(s.live.strength, s.draft.strength); }
        s.draft.form = {}; s.draft.strength = {};
        s.live.web = s.draft.web; s.live.card = s.draft.card; s.liveRev = (s.liveRev || 0) + 1; s.n = 0;
      }
      s.rev++;
      mediaWrite_(env, s);
      if (op === 'publish') cache.remove('media_' + env);
      return mediaView_(env, s, email);
    } finally { lock.releaseLock(); }
  }
  throw new Error('Unknown action');
}

/** Run once from the editor: sets the sign-in client id (public) and the main email if the list is empty. Shows the list in the log. */
function setupMedia() {
  const MAIN_EMAIL = ''; // typed in the script editor only (this file is public). Do not use Session here: it would ask for a new permission and stop the web app.
  const p = PropertiesService.getScriptProperties();
  if (!p.getProperty('MEDIA_USERS')) p.setProperty('MEDIA_USERS', JSON.stringify({ main: MAIN_EMAIL, users: [] }));
  if (!p.getProperty('MEDIA_CLIENT_ID')) p.setProperty('MEDIA_CLIENT_ID', '815892404036-ele4doejrvrtk3451dt70rc35nomom55.apps.googleusercontent.com');
  Logger.log('Main email: ' + mediaUsers_().main + ' · others: ' + mediaUsers_().users.length + ' · client id: ' + (p.getProperty('MEDIA_CLIENT_ID') ? 'set' : 'MISSING'));
}
