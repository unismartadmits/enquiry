/**
 * UniSmart payments (Razorpay) -> "Payments" tab in the Enquiry Log + Telegram message when money arrives.
 * NOT DEPLOYED YET (written 23 Dec 2026). To switch on, after the Team sends prices and Razorpay approves the KYC:
 *  1. Put the confirmed prices in PAY_ITEMS below AND in pay/pay.js (they must match).
 *  2. Add this file to the "UniSmart Enquiry Page" Apps Script project (it reuses SHEET_ID, TZ, webJson_, tgSend_).
 *  3. Script properties: RZP_KEY_ID and RZP_KEY_SECRET. The owner types them there. Never in code, chat or the sheet.
 *  4. In doPost, next to the d.web line:  if (d && d.pay) return webJson_(pay_(d));
 *  5. Run setupPayments once, deploy a new version, put the /exec address in PAY_URL in pay/pay.js.
 *  6. Try it first with Razorpay TEST keys (rzp_test_...), then swap in the live keys.
 *
 * Safety: the server sets the amount of a priced item, checks Razorpay's signature with the secret key,
 * then asks Razorpay itself for the payment's order, amount and status before a row says Paid.
 * Card and UPI details never reach this script.
 */
const PAY_TAB = 'Payments';
const PAY_HEAD = ['Date & time (IST)', 'Status', 'Student', 'Parent / guardian', 'WhatsApp', 'Email', 'For', 'Amount (₹)', 'Order ID', 'Payment ID', 'Paid at', 'Paid by', 'Agreed to terms', 'Mode', 'Notes'];
const PAY_MAX = 500000;
// price in rupees. null = not confirmed yet, cannot be paid. 0 = the student types the agreed amount.
const PAY_ITEMS = {
  counselling: { name: 'Counselling package', price: null },
  application: { name: 'Application support', price: null },
  testprep: { name: 'Test preparation', price: null },
  other: { name: 'Another amount', price: 0 },
};

function setupPayments() {
  const sh = payTab_();
  if (!ScriptApp.getProjectTriggers().some(t => t.getHandlerFunction() === 'payRecheck_')) ScriptApp.newTrigger('payRecheck_').timeBased().everyMinutes(10).create();
  return sh.getName();
}

function payTab_() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  let sh = ss.getSheetByName(PAY_TAB);
  if (sh) return sh;
  sh = ss.insertSheet(PAY_TAB);
  sh.getRange(1, 1, 1, PAY_HEAD.length).setValues([PAY_HEAD]).setFontWeight('bold').setBackground('#f5f1f0');
  sh.setFrozenRows(1);
  sh.getRange(2, 5, sh.getMaxRows() - 1, 1).setNumberFormat('@');
  return sh;
}

function pay_(d) {
  try {
    if (d.pay === 'order') return payOrder_(d);
    if (d.pay === 'verify') return payVerify_(d);
  } catch (e) { console.error('pay: ' + e.message); }
  return { ok: false };
}

function payRzp_(method, path, body) {
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('RZP_KEY_ID'), secret = p.getProperty('RZP_KEY_SECRET');
  if (!id || !secret) throw new Error('Razorpay keys are not set');
  const o = { method: method, muteHttpExceptions: true, headers: { Authorization: 'Basic ' + Utilities.base64Encode(id + ':' + secret) } };
  if (body) { o.contentType = 'application/json'; o.payload = JSON.stringify(body); }
  const r = UrlFetchApp.fetch('https://api.razorpay.com/v1/' + path, o);
  if (r.getResponseCode() !== 200) throw new Error('Razorpay ' + path.split('/')[0] + ' answered ' + r.getResponseCode());
  return JSON.parse(r.getContentText());
}

function payNow_() { return Utilities.formatDate(new Date(), TZ, 'd MMM yyyy, h:mm a'); }

function payOrder_(d) {
  const clean = (v, n) => String(v == null ? '' : v).replace(/[\u0000-\u001f]/g, ' ').trim().replace(/^[=+\-@]/, "'$&").slice(0, n);
  const item = Object.prototype.hasOwnProperty.call(PAY_ITEMS, d.item) ? PAY_ITEMS[d.item] : null;
  if (!item || item.price === null || d.agree !== true) return { ok: false };
  const rupees = item.price || Number(d.amount);
  if (!Number.isInteger(rupees) || rupees < 1 || rupees > PAY_MAX) return { ok: false };
  const student = clean(d.student, 60), parent = d.who === 'parent' ? clean(d.parent, 60) : '', phone = String(d.phone || '').replace(/\D/g, ''), email = clean(d.email, 100);
  if (student.length < 2 || (d.who === 'parent' && parent.length < 2) || phone.length < 11 || phone.length > 15 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return { ok: false };

  // flood guard: at most 6 tries per number in 10 minutes
  const cache = CacheService.getScriptCache(), k = 'pay_' + phone, n = Number(cache.get(k) || 0);
  if (n >= 6) return { ok: false };
  cache.put(k, String(n + 1), 600);

  const o = payRzp_('post', 'orders', { amount: rupees * 100, currency: 'INR', receipt: 'US-' + Utilities.formatDate(new Date(), TZ, 'yyMMdd-HHmmss'), notes: { for: item.name, student: student } });
  const key = PropertiesService.getScriptProperties().getProperty('RZP_KEY_ID');
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    payTab_().appendRow([payNow_(), 'Started', student, parent, phone, email, item.name, rupees, o.id, '', '', '', 'Yes', /^rzp_test_/.test(key) ? 'TEST' : 'Live', '']);
    SpreadsheetApp.flush();
  } finally { lock.releaseLock(); }
  return { ok: true, key: key, order: o.id, amount: o.amount };
}

function payVerify_(d) {
  const order = String(d.order || ''), payment = String(d.payment || '');
  if (!/^order_\w+$/.test(order) || !/^pay_\w+$/.test(payment)) return { ok: false };
  const secret = PropertiesService.getScriptProperties().getProperty('RZP_KEY_SECRET');
  if (!secret) return { ok: false };
  const sig = Utilities.computeHmacSha256Signature(order + '|' + payment, secret).map(b => ('0' + (b & 255).toString(16)).slice(-2)).join('');
  if (sig !== String(d.signature || '')) return { ok: false };
  return { ok: paySettle_(order, payRzp_('get', 'payments/' + payment)) };
}

/** Marks the row Paid once Razorpay says the money is captured. Safe to call twice: one message only. */
function paySettle_(order, p) {
  const lock = LockService.getScriptLock(); lock.waitLock(15000);
  let row, r;
  try {
    const sh = payTab_(), last = sh.getLastRow();
    if (last < 2) return false;
    const v = sh.getRange(2, 1, last - 1, PAY_HEAD.length).getValues();
    r = v.findIndex(x => x[8] === order) + 2;
    if (r < 2) return false;
    row = v[r - 2];
    if (row[1] === 'Paid') return true;
    if (p.order_id !== order || p.amount !== Math.round(Number(row[7]) * 100) || p.currency !== 'INR') return false;
    if (p.status === 'authorized') {
      try { p = payRzp_('post', 'payments/' + p.id + '/capture', { amount: p.amount, currency: 'INR' }); }
      catch (e) { p = payRzp_('get', 'payments/' + p.id); } // Razorpay may have captured it by itself a moment earlier
    }
    if (p.status !== 'captured') return false;
    sh.getRange(r, 2).setValue('Paid');
    sh.getRange(r, 10, 1, 3).setValues([[p.id, payNow_(), p.method || '']]);
    SpreadsheetApp.flush();
  } finally { lock.releaseLock(); }
  try { payAlert_(row, p); } catch (e) { console.error('pay alert: ' + e.message); }
  return true;
}

/** Every 10 minutes: catches students who paid but closed the page before it could tell us (looks back 3 days). */
function payRecheck_() {
  const sh = payTab_(), last = sh.getLastRow();
  if (last < 2) return;
  const from = Math.max(2, last - 199), v = sh.getRange(from, 1, last - from + 1, PAY_HEAD.length).getValues(), old = Date.now() / 1000 - 3 * 86400;
  v.forEach((x, i) => {
    if (x[1] !== 'Started') return;
    try {
      const o = payRzp_('get', 'orders/' + x[8] + '/payments'), good = (o.items || []).find(p => p.status === 'captured' || p.status === 'authorized');
      if (good) paySettle_(x[8], good);
      else if (payRzp_('get', 'orders/' + x[8]).created_at < old) sh.getRange(from + i, 2).setValue('Not paid');
    } catch (e) { console.error('pay recheck: ' + e.message); }
  });
}

function payAlert_(row, p) {
  const s = PropertiesService.getScriptProperties(), token = s.getProperty('TG_TOKEN'), chat = s.getProperty('TG_CHAT_ID');
  if (!token || !chat) return;
  const esc = t => String(t || '').replace(/^'/, '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  tgSend_(token, chat, [
    (row[13] === 'TEST' ? '🧪 TEST ' : '') + '💰 <b>PAYMENT RECEIVED</b>',
    '₹' + Number(row[7]).toLocaleString('en-IN') + ' · ' + esc(row[6]),
    '👤 ' + esc(row[2]) + (row[3] ? ' (paid by ' + esc(row[3]) + ')' : ''),
    '🧾 ' + esc(p.id), '📞 +' + esc(row[4]),
  ].join('\n'));
}
