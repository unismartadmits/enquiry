/* ───────────── Partner view (unismartadmits.com/partner) ─────────────
 * Sends the partner list ONLY after Google's sign-in check and the same allowed-email list as the Media Manager.
 * The list lives in the tab "Partner universities" of the private Enquiry Log, never in this file or on the website.
 * Columns: A University | B Country | C Name on website | D Show (Yes / No) */
const PARTNER_TAB = 'Partner universities';

function partnerApi_(d) {
  const email = mediaGoogle_(d.cred);
  if (!mediaAllowed_(email)) return { ok: false, denied: true, email: email, error: 'No access' };
  const sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(PARTNER_TAB);
  if (!sh || sh.getLastRow() < 2) return { ok: true, email: email, names: [] };
  const names = sh.getRange(2, 1, sh.getLastRow() - 1, 4).getValues()
    .filter(r => String(r[2]).trim() && String(r[3]).trim().toLowerCase() === 'yes').map(r => String(r[2]).trim());
  return { ok: true, email: email, names: names };
}
