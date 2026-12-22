const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const O='/home/user/mm/out/';require('fs').mkdirSync(O,{recursive:true});
const cred=e=>'a.'+Buffer.from(JSON.stringify({aud:'815892404036-ele4doejrvrtk3451dt70rc35nomom55.apps.googleusercontent.com',iss:'https://accounts.google.com',email:e,email_verified:'true',exp:String(Date.now()/1000+999|0)})).toString('base64url')+'.c';
const mk=async(w,h)=>{const c=await b.newContext({viewport:{width:w,height:h}});await c.addInitScript(()=>{window.MM_API='/api'});
 await c.route(/^https?:\/\/(?!localhost|lh3)/,async r=>{const u=r.request().url();if(/exec\?media=/.test(u)){const x=await (await fetch('http://localhost:8099/api?media=test')).text();return r.fulfill({body:x,contentType:'application/json',headers:{'access-control-allow-origin':'*'}})}
  const m=u.match(/lh3\.googleusercontent\.com\/d\/([\w-]+)=/);if(m){}r.abort()});
await c.route(/^https:\/\/lh3\./,async r=>{const id=r.request().url().match(/\/d\/([\w-]+)=/)[1];const x=await fetch('http://localhost:8099/pic/'+id);r.fulfill({status:x.status,body:Buffer.from(await x.arrayBuffer()),contentType:x.headers.get('content-type')||'image/jpeg'})}); const p=await c.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>/preview/.test(m.text())&&console.log('C',m.text()));return p};
const p=await mk(1440,860);
await p.goto('http://localhost:8099/media/');await p.screenshot({path:O+'0.png'});
await p.evaluate(c=>MMtest.signin(c),cred('bad@x.com'));await p.waitForTimeout(400);console.log('denied:',await p.textContent('#gmsg'));
await p.evaluate(c=>MMtest.signin(c),cred('main@test.com'));await p.waitForSelector('.sec');await p.waitForTimeout(3500);await p.screenshot({path:O+'1.png'});
console.log(await p.textContent('#tabs'),await p.textContent('#st'));
global.p=p;await require('/home/user/mm/steps.js')(p,mk,cred,O,b);await b.close()})().catch(e=>{console.log(e);process.exit(1)});
