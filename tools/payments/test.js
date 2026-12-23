// Runs the real page against the real Payments.gs with fake Google + fake Razorpay
const fs=require('fs'),vm=require('vm'),http=require('http'),path=require('path'),crypto=require('crypto'),assert=require('assert');
const {chromium}=require('playwright');
const rows=[],tg=[],cache={},props={RZP_KEY_ID:'rzp_test_x',RZP_KEY_SECRET:'sec',TG_TOKEN:'t',TG_CHAT_ID:'c'},orders={},pays={};let n=0,has=false;
const rng=(r,c,h=1,w=1)=>{const o={getValues:()=>Array.from({length:h},(_,i)=>(rows[r-1+i]||[]).slice(c-1,c-1+w)),setValue:v=>{rows[r-1][c-1]=v;return o},setValues:v=>{v.forEach((x,i)=>{rows[r-1+i]=rows[r-1+i]||[];x.forEach((y,j)=>rows[r-1+i][c-1+j]=y)});return o},setFontWeight:()=>o,setBackground:()=>o,setNumberFormat:()=>o};return o};
const sheet={getRange:rng,getLastRow:()=>rows.length,getMaxRows:()=>1000,setFrozenRows(){},appendRow:r=>rows.push(r),getName:()=>'Payments'};
const env={console:{error:m=>console.log('  log:',m)},SHEET_ID:'x',TZ:'Asia/Kolkata',tgSend_:(a,b,m)=>tg.push(m),
SpreadsheetApp:{flush(){},openById:()=>({getSheetByName:()=>has?sheet:null,insertSheet:()=>(has=true,sheet)})},LockService:{getScriptLock:()=>({waitLock(){},releaseLock(){}})},
CacheService:{getScriptCache:()=>({get:k=>cache[k]||null,put:(k,v)=>cache[k]=v})},PropertiesService:{getScriptProperties:()=>({getProperty:k=>props[k]||null})},
Utilities:{base64Encode:s=>Buffer.from(s).toString('base64'),formatDate:()=>'23 Dec 2026, 8:45 PM',computeHmacSha256Signature:(m,k)=>[...crypto.createHmac('sha256',k).update(m).digest()].map(b=>b>127?b-256:b)},
UrlFetchApp:{fetch:(u,o)=>{assert.equal(o.headers.Authorization,'Basic '+Buffer.from('rzp_test_x:sec').toString('base64'));const p=u.split('/v1/')[1],b=o.payload&&JSON.parse(o.payload);let r;
 if(p==='orders'){const id='order_'+(++n);r=orders[id]={id,amount:b.amount,created_at:Date.now()/1000}}
 else if(/capture$/.test(p)){const x=pays[p.split('/')[1]];x.status='captured';r=x}
 else if(/^payments/.test(p))r=pays[p.split('/')[1]];
 else if(/payments$/.test(p))r={items:Object.values(pays).filter(x=>x.order_id===p.split('/')[1])};
 else r=orders[p.split('/')[1]];
 return{getResponseCode:()=>r?200:400,getContentText:()=>JSON.stringify(r)}}}};
vm.createContext(env);vm.runInContext(fs.readFileSync(__dirname+'/Payments.gs','utf8')+';this.pay=pay_;this.re=payRecheck_;this.items=PAY_ITEMS',env);
const mkpay=(o,st='captured',am)=>{const id='pay_'+o;pays[id]={id,order_id:o,amount:am||orders[o].amount,currency:'INR',status:st,method:'upi'};return{order:o,payment:id,signature:crypto.createHmac('sha256','sec').update(o+'|'+id).digest('hex')}};
const b=x=>({pay:'order',item:'other',amount:7500,who:'student',student:'Asha',phone:'919000000001',email:'a@b.co',agree:true,...x});
// server
assert(!env.pay(b({item:'counselling'})).ok);assert(!env.pay(b({item:'__proto__'})).ok);assert(!env.pay(b({amount:1.5})).ok);assert(!env.pay(b({amount:9e6})).ok);assert(!env.pay(b({agree:false})).ok);assert(!env.pay(b({email:'x'})).ok);
env.items.counselling.price=1234;let r=env.pay(b({item:'counselling',amount:1}));assert.equal(r.amount,123400);
let v=mkpay(r.order);assert(!env.pay({pay:'verify',...v,signature:'bad'}).ok);assert.equal(rows[1][1],'Started');
assert(env.pay({pay:'verify',...v}).ok);assert(env.pay({pay:'verify',...v}).ok);assert.equal(rows[1][1],'Paid');assert.equal(tg.length,1);
r=env.pay(b({student:'=HACK()'}));assert.equal(rows[2][2],"'=HACK()");v=mkpay(r.order,'captured',100);assert(!env.pay({pay:'verify',...v}).ok,'wrong amount');
r=env.pay(b());mkpay(r.order,'authorized');env.re();assert.equal(rows[3][1],'Paid');assert.equal(rows[2][1],'Started');assert.equal(tg.length,2);
r=env.pay(b());orders[r.order].created_at=1;env.re();assert.equal(rows[4][1],'Not paid');
env.pay(b());env.pay(b());assert(!env.pay(b()).ok,'flood');
console.log('server ok\n'+tg[0]);
// page
const ROOT=process.argv[2],T={html:'text/html',js:'text/javascript',css:'text/css',png:'image/png'};let real=false,down=false;
http.createServer((q,s)=>{const u=new URL(q.url,'http://x');if(u.pathname==='/api'){let d='';q.on('data',x=>d+=x).on('end',()=>{if(down){s.statusCode=500;return s.end('x')}s.end(JSON.stringify(env.pay(JSON.parse(d))))});return}
 let p=path.join(ROOT,u.pathname);if(p.endsWith('/'))p+='index.html';let f;try{f=fs.readFileSync(p)}catch(e){s.statusCode=404;return s.end()}if(real&&p.endsWith('pay.js'))f=String(f).replace("PAY_URL = ''","PAY_URL = '/api'");s.setHeader('content-type',T[p.split('.').pop()]||'text/plain');s.end(f)}).listen(8123,async()=>{
 const br=await chromium.launch();const O=__dirname+'/';
 const open=async(w,h)=>{const p=await br.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>{console.log('PAGE ERROR',e.message);process.exitCode=1});
  await p.route('https://checkout.razorpay.com/**',x=>x.fulfill({contentType:'text/javascript',body:`window.Razorpay=function(o){this.on=(e,f)=>this.f=f;this.open=()=>{window.rz={o,fail:()=>this.f({})}}}`}));await p.goto('http://localhost:8123/pay/');return p};
 const fillIn=async p=>{await p.fill('#amt','7a500');await p.fill('#student','Asha <b>Rao</b>');await p.fill('#phone','90000 00009');await p.fill('#email','a@b.co');await p.check('#ok')};
 for(const[t,w,h]of[['p',375,812],['s',360,700],['d',1280,850]]){const p=await open(w,h);await p.waitForTimeout(300);await p.screenshot({path:O+t+'1.png',fullPage:true});
  await p.click('#go');await p.click('.seg label:nth-child(2)');await p.screenshot({path:O+t+'2.png',fullPage:true});assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0);
  await p.click('.seg label:nth-child(1)');await fillIn(p);await p.click('.opt:first-child');await p.click('#go');console.log(await p.textContent('#err'));await p.click('.opt:last-child');await p.click('#go');await p.click('#t-no');assert(await p.isVisible('#v-failed'));await p.click('#v-failed .back');assert.equal(await p.inputValue('#amt'),'7500');await p.click('#go');await p.click('#t-ok');await p.screenshot({path:O+t+'3.png',fullPage:true})}
 real=true;let p=await open(375,812);await fillIn(p);const go=async()=>{for(const k in cache)delete cache[k];await p.evaluate(()=>delete window.rz);await p.click('#go');await p.waitForFunction(()=>window.rz)};
 await go();await p.evaluate(()=>rz.o.modal.ondismiss());console.log(await p.textContent('#err'));assert(await p.isEnabled('#go'));
 await go();await p.evaluate(()=>{rz.fail();rz.o.modal.ondismiss()});assert(await p.isVisible('#v-failed'));await p.click('#v-failed .back');
 await go();let o=await p.evaluate(()=>rz.o.order_id),m=mkpay(o);await p.evaluate(m=>rz.o.handler({razorpay_payment_id:m.payment,razorpay_signature:m.signature}),m);await p.waitForSelector('#v-paid:not([hidden])');assert.equal(await p.textContent('#r-p'),m.payment);assert.equal(await p.textContent('#r-s'),'Asha <b>Rao</b>');assert.equal(rows.at(-1)[1],'Paid');
 p=await open(375,812);await fillIn(p);await go();o=await p.evaluate(()=>rz.o.order_id);m=mkpay(o);down=true;await p.evaluate(m=>rz.o.handler({razorpay_payment_id:m.payment,razorpay_signature:m.signature}),m);await p.waitForSelector('#v-check:not([hidden])');down=false;env.re();assert.equal(rows.at(-1)[1],'Paid');
 down=true;p=await open(375,812);await fillIn(p);await p.click('#go');await p.waitForFunction(()=>/could not open/.test(document.getElementById('err').textContent));assert(await p.isEnabled('#go'));
 console.log('page ok');await br.close();process.exit()});
