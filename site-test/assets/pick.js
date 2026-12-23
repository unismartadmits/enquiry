/* Profile checker: pick by country, university or course, right after the photo (22 Dec 2026).
   School fit data (assets/school.js) is optional: without it every university gets its country's checklist.
   On a school's fit page (?school=) that school is already picked, its fit check follows, and any other pick leaves that page. */
(function(){
if(!window.usPC||!window.QS27)return;
var D=QS27,C=D.courses,PT=window.usPartner||{on:false,has:function(){return true}},L=D.s.map(function(s,i){return [s,i]}).filter(function(x){return PT.has(x[0])}),LG=window.US_LOGOS||{},Q=new URLSearchParams(location.search);
var FL={'USA':'🇺🇸','UK':'🇬🇧','Canada':'🇨🇦','Germany':'🇩🇪','France':'🇫🇷','Italy':'🇮🇹','Ireland':'🇮🇪','Luxembourg':'🇱🇺','Sweden':'🇸🇪','Switzerland':'🇨🇭','Dubai / UAE':'🇦🇪','Singapore':'🇸🇬','Australia':'🇦🇺','New Zealand':'🇳🇿'};
// Countries without a checklist of their own get these: the items our existing lists share.
usPC.lists.push(
 {id:'gen-pg',n:'General master\'s list',i:['Certificates','Internship or work experience','2 NGO / volunteering activities','LinkedIn profile','Resume','2 recommendation letters (LORs)','IELTS or TOEFL score','SOP','Passport']},
 {id:'gen-ug',n:'General bachelor\'s list',i:['Certificates','Awards','Clubs or communities','Internship','NGO / volunteering activity','Project work','Research paper','Recommendation letters (LORs)','IELTS or TOEFL score','SOP','Passport']});
// study level -> country -> [checklist id, button text when there is more than one]
var MAP={
 pg:{USA:[['us-direct','Direct admission'],['us-ivy-pg','Ivy League']],UK:[['uk-direct','Direct admission'],['uk-rg','Russell Group']],Germany:[['de-daad']],Ireland:[['ie-pg']],Sweden:[['se-pg']],Switzerland:[['gen-pg','Business and other'],['ch-hosp','Hospitality']]},
 ug:{USA:[['us-ivy-ug']],UK:[['uk-direct','Direct admission'],['uk-rg','Russell Group']]},
 med:{Ireland:[['ie-mbbs']],Germany:[['de-mbbs']]}};
var fit=document.querySelector('.fitp'),FS=fit&&Q.get('school');
var LV=[['pg','Master\'s / MBA'],['ug','Bachelor\'s'],['med','Medicine']];
var st={tab:'country',lv:'pg',c:'',k:'',u:'',r:0},more=false;
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function slug(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')}
function mark(s){var g=LG[slug(s[0])];return g?'<span class="lg im"><img src="'+(/^https?:/.test(g)?g:'assets/logos/'+slug(s[0])+'.'+g)+'" alt="" referrerpolicy="no-referrer"></span>':''}
function the(c){return {USA:'the US',UK:'the UK','Dubai / UAE':'the UAE'}[c]||c}
function btn(a,v,t,on){return '<button type="button" data-'+a+'="'+esc(v)+'" aria-pressed="'+on+'">'+t+'</button>'}
function chips(a,items,cur,ask){return '<div class="chips">'+(cur===''?btn(a,'',ask,true):'')+items.map(function(x){return btn(a,x[0],x[1],x[0]===cur)}).join('')+'</div>'}
function flag(c){return [c,FL[c]+' '+c]}

var sec=document.createElement('section');sec.className='srp pk';sec.id='pick';
sec.innerHTML='<div class="wrap"><div class="res" id="sr"><h2 class="pkh">What do you want to check?</h2><div class="seg" role="tablist" aria-label="Choose by">'+[['country','By country'],['university','By university'],['course','By course']].map(function(x){return '<button type="button" role="tab" data-tab="'+x[0]+'">'+x[1]+'</button>'}).join('')+'</div><div id="sr-body"></div><div id="pk-opt"></div><div id="pk-res" aria-live="polite"></div></div></div>';
var band=document.querySelector('.pc-cur').closest('section');band.parentNode.insertBefore(sec,fit||band);document.body.classList.add('has-pick');
var intro=document.querySelector('.ph-txt h1 + p');if(intro)intro.textContent='Pick a country, university or course, tick what you already have, and see what\'s still missing. This is the same checklist our counsellors use.';
var B=document.getElementById('sr-body'),O=document.getElementById('pk-opt'),R=document.getElementById('pk-res');

function draw(){
 var s=st.tab==='university'&&st.u!==''?D.s[+st.u]:null,lv=st.tab==='country'?st.lv:'pg',o='';
 if(st.tab==='country'){
  B.innerHTML=chips('c',(lv==='med'?Object.keys(MAP.med):D.countries).map(flag),st.c,'👆 Pick a country');
  o='<div class="lv" role="group" aria-label="Study level"><span>Going for</span>'+LV.map(function(x){return btn('lv',x[0],x[1],lv===x[0])}).join('')+'</div>';
 }else if(st.tab==='university'){
  var top=L.slice(0,24).map(function(x){return [String(x[1]),mark(x[0])+esc(x[0][0])]});if(s&&!top.some(function(x){return x[0]===st.u}))top.unshift([st.u,mark(s)+esc(s[0])]);
  B.innerHTML=chips('u',top,st.u,'⭐ Top');
  o='<input class="srch" id="pk-q" type="search" autocomplete="off" placeholder="Or type any of '+L.length+' universities" aria-label="Search a university"><div class="pkf" id="pk-f"></div><p class="pkt">University names and logos are trademarks of their owners, used for identification only. No affiliation with or endorsement of UniSmart is implied.</p>';
 }else{
  B.innerHTML=chips('k',C.map(function(c,i){return [String(i),c]}),st.k,'👆 Pick a course');
  if(st.k!==''){var all=D.countries,few=innerWidth<=600&&!more&&all.indexOf(st.c)<6;o='<div class="lv" role="group" aria-label="Country">'+(few?all.slice(0,6):all).map(function(c){return btn('c',c,flag(c)[1],c===st.c)}).join('')+(few?'<button type="button" data-more="1">+'+(all.length-6)+' more</button>':'')+'</div>'}
 }
 O.innerHTML=o;
 sec.querySelectorAll('[role=tab]').forEach(function(b){b.setAttribute('aria-selected',b.dataset.tab===st.tab)});
 if(fit)document.body.classList.remove('no-pick');else result(s,lv);
 try{localStorage.setItem('us-pick',JSON.stringify(st))}catch(e){}
}
function result(s,lv){
 var c=s?s[1]:st.tab==='course'&&st.k===''?'':st.c;document.body.classList.toggle('no-pick',!c);
 if(!c){R.innerHTML='<p class="pkw">Your checklist opens here once you pick a '+(st.tab==='university'?'university':st.tab==='course'&&st.k===''?'course':'country')+'.</p>';return}
 var own=MAP[lv][c],wt=s&&window.usSchool&&usSchool.load(slug(s[0]),function(){if(D.s[+st.u]===s&&st.tab==='university')result(s,lv)}),X=s&&window.usSchool&&usSchool.get(slug(s[0])),F1=X&&X.courses.filter(function(c){return c.fit})[0],r=own?own[Math.min(st.r,own.length-1)]:[lv==='ug'?'gen-ug':'gen-pg'],h,name;
 if(s){if(X)r=[X.route];name=s[0];
  h='<h3>'+esc(s[0])+'</h3>'+(wt?'':F1?'<p>We have numbers from this school for some courses, so you can compare your scores.</p><a class="b1" href="'+usSchool.fitUrl(slug(s[0]),st.u,F1.id)+'">Check my fit</a><p style="margin-top:12px">Below is what to prepare for any university in '+the(c)+'.</p>':
   '<p>We don\'t have this school\'s own score numbers yet.'+(own?' Below is what to prepare for any university in '+the(c)+'.':'')+'</p>');
 }else{
  name=st.tab==='course'?C[+st.k]+' in '+the(c):({pg:'universities in ',ug:'a bachelor\'s in ',med:'medicine in '})[lv]+the(c);
  h='<h3>What to prepare for '+esc(name)+'</h3>';
  if(own&&own.length>1)h+='<div class="lv" role="group" aria-label="Type">'+own.map(function(x,i){return btn('r',i,x[1],x===r)}).join('')+'</div>';
 }
 if(/^gen-/.test(r[0]))h+='<p>'+(own?'This is our general list.':'We don\'t have a separate list for '+the(c)+' yet, so this is our general list.')+' Your counsellor adds what your university needs.</p>';
 R.innerHTML='<div class="pkr">'+h+'</div>';usPC.show(r[0],name+(r[1]&&!s?', '+r[1]:''));
}
sec.addEventListener('click',function(e){var b=e.target.closest('button'),d=b&&b.dataset,k;if(!b)return;
 if(d.more)more=true;
 else if(d.tab){if(d.tab===st.tab)return;st={tab:d.tab,lv:'pg',c:'',k:'',u:'',r:0}}
 else if(d.lv){st.lv=d.lv;if(d.lv==='med'&&!MAP.med[st.c])st.c='';st.r=0}
 else if(d.c){st.c=d.c;st.r=0}else if(d.k)st.k=d.k;else if(d.u)st.u=d.u;else if(d.r)st.r=+d.r;else return;
 draw();if(fit){location.href='profile-check.html#pick';return}
 k=Object.keys(d)[0];var f=sec.querySelector(d.more?'#pk-opt [data-c="'+D.countries[6]+'"]':'[data-'+k+'="'+d[k]+'"]');if(f)f.focus({preventScroll:true})});
sec.addEventListener('input',function(e){if(e.target.id!=='pk-q')return;var q=e.target.value.trim().toLowerCase(),F=document.getElementById('pk-f');if(q.length<2){F.innerHTML='';return}
 var m=L.filter(function(x){return (x[0][0]+' '+x[0][1]).toLowerCase().indexOf(q)>-1}).slice(0,6);
 F.innerHTML=m.map(function(x){return '<button type="button" data-u="'+x[1]+'">'+mark(x[0])+'<span>'+esc(x[0][0])+'</span><small>'+esc(x[0][1])+'</small></button>'}).join('')||'<p>No business school with this name here. <a href="contact.html#call" data-call>Ask a counsellor</a>.</p>'});
// phone: leave room above the keyboard for the search results
sec.addEventListener('focusin',function(e){if(e.target.id==='pk-q'&&innerWidth<=600)window.scrollTo({top:e.target.getBoundingClientRect().top+scrollY-84,behavior:'smooth'})});
sec.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.id==='pk-q'){var b=document.querySelector('#pk-f button');if(b)b.click()}});

// Where the student starts: the link they came from (?route= & ?for=), else their last choice on this device, else nothing picked
(function(){
 if(fit){st.tab='university';st.u=String(D.s.findIndex(function(s){return slug(s[0])===FS}));return}
 var rt=Q.get('route'),fr=Q.get('for')||'',i,c;
 if(rt||fr){
  i=D.s.findIndex(function(s){return fr===s[0]||fr.indexOf(s[0]+' (')===0||fr.indexOf(s[0]+', ')===0});if(i>-1){st.tab='university';st.u=String(i);return}
  i=C.findIndex(function(x){return fr===x||fr.indexOf(x+' in ')===0});c=D.countries.filter(function(x){return fr.slice(-x.length-1)===' '+x})[0];
  if(i>-1){st.tab='course';st.k=String(i);if(c)st.c=c;return}
  Object.keys(MAP).forEach(function(l){Object.keys(MAP[l]).forEach(function(k){MAP[l][k].forEach(function(x,n){if(x[0]===rt&&!st.c){st.lv=l;st.c=k;st.r=n}})})});
  if(!st.c&&c)st.c=c;return}
 try{var o=JSON.parse(localStorage.getItem('us-pick')||'null');
  if(o&&['country','university','course'].indexOf(o.tab)>-1&&MAP[o.lv]&&(!o.c||(FL[o.c]&&(o.lv!=='med'||MAP.med[o.c])))&&(o.u===''||D.s[+o.u])&&(o.k===''||C[+o.k])&&o.r>=0)st=o}catch(e){}
})();
draw();
if(location.hash==='#pick')sec.scrollIntoView();
})();
