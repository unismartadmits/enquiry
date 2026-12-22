module.exports=async(p,mk,cred,O)=>{const S=()=>p.waitForFunction(()=>!/Saving/.test(document.getElementById('st').textContent)&&document.getElementById('dlg').hidden);
const sec=t=>p.locator('.sec',{has:p.locator('h3',{hasText:t})});
// remove in gallery
await sec('Inside UniSmart').locator('.it').nth(0).locator('.rm').click();await S();await p.waitForTimeout(1200);await p.screenshot({path:O+'2.png'});console.log('rm',await p.textContent('#st'),await p.textContent('#toast'));
await p.click('#toast button');await S();console.log('undo',await p.textContent('#st'),await p.textContent('#bin'));
await sec('Inside UniSmart').locator('.it').nth(1).locator('.rm').click();await S();
// add photo
await sec('Inside UniSmart').locator('.add').click();await p.setInputFiles('#file','/home/user/enquiry/site-test/assets/img/reach.jpg');await p.waitForSelector('#cv');await p.fill('#cap','Our <b>new</b> photo');await p.click('[data-et=light]');await p.click('[data-st="br,1"]');await p.waitForTimeout(300);await p.screenshot({path:O+'3.png'});await p.click('#ok');await S();await p.waitForTimeout(1500);await p.screenshot({path:O+'4.png'});console.log('add',await p.textContent('#st'));
// edit header photo, website photo all pages
await p.click('[data-page=about]');await p.waitForTimeout(2500);await p.locator('.it').nth(0).locator('[data-do=ch]').click();await p.waitForSelector('#cv');await p.click('[data-tr=h]');await p.click('[data-all="1"]');await p.waitForTimeout(200);await p.screenshot({path:O+'5.png'});await p.click('#ok');await S();await p.waitForTimeout(1500);await p.screenshot({path:O+'6.png'});
// single removed on about, zz + cta
await sec('Photos beside').locator('.rm').nth(1).click();await S();await p.waitForTimeout(1000);await p.screenshot({path:O+'7.png'});
await sec('Talk to').locator('.rm').click();await S();await p.waitForTimeout(1000);await p.screenshot({path:O+'8.png'});
// reopen edited keeps edits
await p.locator('.it').nth(0).locator('[data-do=ch]').click();await p.waitForSelector('#cv');console.log('reset enabled',await p.isEnabled('#rs'));await p.click('[data-do=no]');
// home hero removal
await p.click('[data-page=index]');await p.waitForTimeout(2500);await p.locator('.it').nth(1).locator('.rm').click();await S();await p.waitForTimeout(1000);await p.screenshot({path:O+'9.png'});
// form + card
await p.click('[data-tab=form]');await p.waitForTimeout(1500);await p.locator('.it').nth(0).locator('[data-do=ch]').click();await p.setInputFiles('#file','/home/user/enquiry/site-test/assets/img/lecture-hall.jpg');await p.waitForSelector('#cv');await p.click('[data-et=text]');await p.click('[data-st="st,1"]');await p.waitForTimeout(200);await p.screenshot({path:O+'10.png'});await p.click('#ok');await S();await p.waitForTimeout(1200);await p.screenshot({path:O+'11.png'});
await p.click('[data-tab=card]');await p.waitForTimeout(1800);await p.screenshot({path:O+'12.png'});await p.locator('.rm').click();await S();await p.waitForTimeout(800);await p.screenshot({path:O+'13.png'});await p.locator('.add').click();await p.setInputFiles('#file','/home/user/enquiry/site-test/assets/img/hero.jpg');await p.waitForSelector('#cv');await p.click('#ok');await S();
await p.click('#bin');await p.waitForTimeout(200);await p.screenshot({path:O+'14.png'});await p.click('[data-do=no]');
await p.click('#who');await p.waitForSelector('#nu');await p.fill('#nu','Founder@Gmail.com');await p.click('#addu button');await p.waitForTimeout(300);await p.screenshot({path:O+'15.png'});await p.click('[data-do=no]');
const q=await mk(390,844);
await q.goto('http://localhost:8099/index.html');await q.waitForTimeout(800);console.log('before live gallery',await q.locator('#gal figure').count());
await p.click('#live');await p.click('[data-do=golive]');await S();console.log('live',await p.textContent('#st'));
await q.evaluate(()=>localStorage.clear());await q.reload();await q.waitForTimeout(900);console.log('after live',await q.locator('#gal figure').count(),await q.locator('#gal figcaption').allTextContents(),await q.locator('.hx-slide').count());
await q.goto('http://localhost:8099/media/');await q.evaluate(c=>MMtest.signin(c),cred('founder@gmail.com'));await q.waitForSelector('.sec');await q.waitForTimeout(800);await q.screenshot({path:O+'16.png'});console.log('who hidden for founder',await q.isHidden('#who'),'overflow',await q.evaluate(()=>document.documentElement.scrollWidth));
await q.click('#see');await q.waitForTimeout(3000);await q.screenshot({path:O+'17.png'});await q.click('#x');await q.locator('[data-do=ch]').first().click();await q.waitForSelector('#cv');await q.waitForTimeout(300);await q.screenshot({path:O+'18.png'});await q.click('[data-do=no]');
await p.click('#who');await p.waitForSelector('[data-du]');await p.click('[data-du]');await p.waitForTimeout(300);await p.click('[data-do=no]');await q.locator('.rm').first().click();await q.waitForTimeout(500);console.log('removed user:',await q.textContent('#gmsg'));
};
