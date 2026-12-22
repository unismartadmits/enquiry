/* Detailed university page + "Check my fit" (22 Dec 2026).
   TEST ONLY: get() returns nothing on unismartadmits.com, so publishing the test copy does not show it on live.
   To go live after approval, delete the LIVE check below.
   Facts: use only what the school publishes. Leave a field out when the school gives no number. No fees or costs. */
(function(){
var LIVE=/(^|\.)unismartadmits\.com$/.test(location.hostname);
var W='https://upload.wikimedia.org/wikipedia/commons/thumb/',CM='https://commons.wikimedia.org/wiki/File:';
var S={
 'harvard-business-school':{
  name:'Harvard Business School',short:'Harvard',course:'MBA',country:'USA',route:'us-direct',
  site:'https://www.hbs.edu/',host:'hbs.edu',
  photos:[
   {f:'1/19/Harvard_Business_School_-_Baker_Library_%2854939977732%29.jpg',c:'Baker Library',by:'ajay_suresh',l:'CC BY 4.0',lu:'https://creativecommons.org/licenses/by/4.0/'},
   {f:'0/02/Aerial_of_the_Harvard_Business_School_campus.jpeg',c:'Campus from above',by:'HBS1908',l:'CC BY-SA 3.0',lu:'https://creativecommons.org/licenses/by-sa/3.0/'},
   {f:'9/9a/Harvard_Business_School_and_the_Charles_River_after_snow_%2851306076857%29.jpg',c:'Charles River side',by:'Chris Rycroft',l:'CC BY 2.0',lu:'https://creativecommons.org/licenses/by/2.0/'}],
  intake:{s:'Fall 2027',t:'The next MBA class to apply for starts in fall 2027.'},
  deadlines:[{n:'Round 1',d:'2026-09-09T16:00:00Z',t:'9 Sep 2026'},{n:'Round 2',d:'2027-01-05T17:00:00Z',t:'5 Jan 2027',x:'10:30 PM IST'}],
  fit:{gpa4:3.77,gmat:[645,735],gmatOld:[690,770],greV:[157,168],greQ:[159,170],ielts:7.5,toefl:109,toeflNew:5,work:[3,7]},
  career:{s:'94% got offers',big:'94%',t:'of job seekers in the Class of 2026 had an offer within 3 months',by:[['Finance','27%'],['Technology','25%'],['Consulting','20%']],src:'HBS report via Clear Admit, Dec 2026'},
  aid:{s:'Based on need',t:'About half of MBA students get a scholarship from the school. It is based on financial need.'},
  src:'hbs.edu, Dec 2026'}
};
function get(k){return LIVE?null:(S[k]||null)}
function rg(a){return a[0]+'–'+a[1]}
var IC={cal:'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',clk:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',chk:'<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 9l1.500 1.500L12 8M8 15l1.500 1.500L12 14M15 10h2M15 16h2"/>',bag:'<rect x="3" y="7" width="18" height="13" rx="3"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/>',cup:'<path d="M2 9l10-5 10 5-10 5zM6 11.500V16c3 3 9 3 12 0v-4.500M22 9v6"/>'};
function fd(id,ic,t,s,b,src){return '<div class="xfd"><button type="button" aria-expanded="false" aria-controls="xb-'+id+'"><svg class="xic" viewBox="0 0 24 24" aria-hidden="true">'+IC[ic]+'</svg><span class="xt">'+t+'</span><span class="xs">'+s+'</span><svg class="xcv" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><div class="xbd" id="xb-'+id+'"><div><div class="xin">'+b+'<p class="xsrc">Source: '+src+'</p></div></div></div></div>'}
function tile(l,n,s){return '<div><small>'+l+'</small><b>'+n+'</b>'+(s?'<span>'+s+'</span>':'')+'</div>'}
function site(x){return '<a class="xsite" href="'+x.site+'" target="_blank" rel="noopener"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg><span><b>Official website</b><small>'+x.host+'</small></span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a>'}
function photos(x){if(!x.photos)return '';return '<h4 class="dh">Photos</h4><div class="xph" data-k="'+Object.keys(S).filter(function(k){return S[k]===x})[0]+'">'+x.photos.map(function(p,i){return '<figure><button type="button" data-ph="'+i+'" aria-label="Open photo: '+p.c+'"><img src="'+W+p.f+'/'+(i?960:1280)+'px-'+p.f.split('/')[2]+'" alt="'+x.name+': '+p.c+'" referrerpolicy="no-referrer"></button><figcaption>'+p.c+'</figcaption></figure>'}).join('')+'</div><p class="xcr">Photos: '+x.photos.map(function(p){return '<a href="'+CM+p.f.split('/')[2]+'" target="_blank" rel="noopener">'+p.c+'</a> by '+p.by+' (<a href="'+p.lu+'" target="_blank" rel="noopener">'+p.l+'</a>)'}).join(' · ')+', cropped, via Wikimedia Commons.</p>'}
function folds(x){var f=x.fit,now=Date.now(),nx=x.deadlines.filter(function(d){return Date.parse(d.d)>now})[0],t='';
 if(f.gpa4)t+=tile('CGPA',f.gpa4+'<i>/4</i>','average, US colleges');if(f.gmat)t+=tile('GMAT',rg(f.gmat),'most students');if(f.greV)t+=tile('GRE Verbal',rg(f.greV),'most students')+tile('GRE Quant',rg(f.greQ),'most students');if(f.ielts)t+=tile('IELTS',f.ielts+'+','advised by school');if(f.toefl)t+=tile('TOEFL',f.toefl+'+','or '+f.toeflNew+'+ on new scale');
 return '<h4 class="dh">'+x.course+' at a glance</h4><div class="xfold">'+
 fd('in','cal','Intake',x.intake.s,'<p>'+x.intake.t+'</p>',x.src)+
 fd('dl','clk','Deadlines',nx?'Next: '+nx.t:'See dates','<dl>'+x.deadlines.map(function(d){return '<dt>'+d.n+'</dt><dd>'+d.t+' <em>'+(Date.parse(d.d)>now?(d.x||''):'closed')+'</em></dd>'}).join('')+'</dl>',x.src)+
 fd('er','chk','Entry requirements','See scores','<p>No minimum CGPA, GMAT or GRE. Latest class scores, and the English scores the school advises:</p><div class="xsc">'+t+'</div><p><b>Work experience:</b> '+f.work[0]+' to '+f.work[1]+' years for most students</p><p>IELTS or TOEFL is not needed if your degree was taught only in English.</p>',x.src)+
 fd('co','bag','Career outcomes',x.career.s,'<div class="xsc xj"><div class="xw"><b>'+x.career.big+'</b><span>'+x.career.t+'</span></div>'+x.career.by.map(function(b){return tile(b[0],b[1])}).join('')+'</div>',x.career.src)+
 fd('sc','cup','Scholarships',x.aid.s,'<p>'+x.aid.t+'</p>',x.src)+'</div>'}
function fitUrl(k,i){var x=S[k];return 'profile-check.html?school='+k+'&i='+i+'&route='+x.route+'&for='+encodeURIComponent(x.name+' ('+x.course+'), '+x.country)}
function fitCard(k,i){var x=S[k];return '<div class="xfit"><div><b>Is this the right fit for you?</b><span>Put your scores next to '+x.short+'\'s latest class.</span></div><a class="b1" href="'+fitUrl(k,i)+'">Check my fit for this university</a></div>'}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.xfd>button');if(!b)return;var f=b.parentNode,on=!f.classList.contains('on');f.parentNode.querySelectorAll('.xfd').forEach(function(y){y.classList.remove('on');y.firstChild.setAttribute('aria-expanded','false')});if(on){f.classList.add('on');b.setAttribute('aria-expanded','true')}});
/* full-screen photos: tap a photo; arrows, swipe or Esc */
var LB=null;
function lightbox(x,i,from){
 if(!LB){LB=document.createElement('dialog');LB.className='xlb';LB.setAttribute('aria-label','Photos');LB.setAttribute('data-lenis-prevent','');
  LB.innerHTML='<img alt="" referrerpolicy="no-referrer"><button type="button" class="lx" aria-label="Close">×</button><button type="button" class="lp" aria-label="Previous photo">‹</button><button type="button" class="ln" aria-label="Next photo">›</button><p></p>';document.body.appendChild(LB);
  LB.addEventListener('click',function(e){var b=e.target.closest('button');if(b&&b.className==='lp')LB.go(-1);else if(b&&b.className==='ln')LB.go(1);else if(b||e.target===LB)LB.close()});
  LB.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')LB.go(-1);if(e.key==='ArrowRight')LB.go(1)});
  var sx=null,sy=0;LB.addEventListener('touchstart',function(e){sx=e.touches.length===1?e.touches[0].clientX:null;sy=e.touches[0].clientY},{passive:true});
  LB.addEventListener('touchend',function(e){if(sx===null)return;var d=e.changedTouches[0].clientX-sx,y=e.changedTouches[0].clientY-sy;sx=null;if(Math.abs(d)>45&&Math.abs(d)>Math.abs(y))LB.go(d<0?1:-1)});
  LB.addEventListener('close',function(){document.documentElement.style.overflow='';if(LB.from)LB.from.focus({preventScroll:true})})}
 LB.from=from;LB.i=i;
 LB.go=function(d){var n=x.photos.length;LB.i=(LB.i+d+n)%n;var p=x.photos[LB.i],m=LB.querySelector('img');m.src=W+p.f+'/1280px-'+p.f.split('/')[2];m.alt=x.name+': '+p.c;LB.querySelector('p').textContent=p.c+' · '+(LB.i+1)+' of '+n+' · Photo: '+p.by+', '+p.l};
 LB.go(0);document.documentElement.style.overflow='hidden';LB.showModal();LB.querySelector('.lx').focus()}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.xph [data-ph]');if(b)lightbox(S[b.closest('.xph').dataset.k],+b.dataset.ph,b)});
window.usSchool={get:get,site:site,photos:photos,folds:folds,fitCard:fitCard,fitUrl:fitUrl};

/* ---- Fit check on profile-check.html?school=<slug>. Everything stays in the page: nothing is stored or sent. ---- */
function fitPage(){
 var k=new URLSearchParams(location.search).get('school')||'',x=Object.prototype.hasOwnProperty.call(S,k)?get(k):null,main=document.querySelector('main');if(!x||!main)return;
 var bi=new URLSearchParams(location.search).get('i')||'',f=x.fit,hero=main.querySelector('.ph'),sec=document.createElement('section');if(hero)hero.hidden=true;document.body.classList.add('us-school');
 document.title='Check my fit: '+x.name+' | UniSmart Admits';
 function num(id,l,ph,max,step){return '<label class="ff" for="'+id+'"><span>'+l+'</span><input id="'+id+'" type="number" inputmode="decimal" min="0" max="'+max+'" step="'+step+'" placeholder="'+ph+'" autocomplete="off"><small class="fe" id="'+id+'-e" role="alert"></small></label>'}
 function seg(n,o,l){return '<div class="fs" role="radiogroup" aria-label="'+l+'" data-seg="'+n+'">'+o.map(function(a,i){return '<button type="button" role="radio" data-v="'+a[0]+'" aria-checked="'+(!i)+'">'+a[1]+'</button>'}).join('')+'</div>'}
 sec.className='fitp';sec.innerHTML='<div class="wrap"><a class="fback" href="study-route.html#'+(/^\d+$/.test(bi)?'school/'+bi:'university')+'">‹ Back to '+x.name+'</a><h1>Do you fit <b>'+x.name+'</b>?</h1><p class="flead">Enter your scores and see them next to the latest '+x.course+' class.</p><div class="fg"><form class="fc" id="fit-f" autocomplete="off"><h2>Your scores</h2>'+
 '<div class="fr"><p>College marks</p>'+seg('gpa',[['10','CGPA /10'],['100','%'],['4','GPA /4']],'Marks scale')+num('f-gpa','Your CGPA','e.g. 8.2',100,'any')+'</div>'+
 '<div class="fr"><p>Entrance test</p>'+seg('test',[['gmat','GMAT'],['gre','GRE'],['none','Not taken yet']],'Entrance test')+'<div data-show="gmat">'+num('f-gmat','GMAT total','e.g. 655',805,'any')+'</div><div data-show="gre" class="f2" hidden>'+num('f-grev','Verbal','e.g. 158',170,1)+num('f-greq','Quant','e.g. 165',170,1)+'</div></div>'+
 '<div class="fr"><p>English test</p>'+seg('eng',[['ielts','IELTS'],['toefl','TOEFL'],['none','Not taken yet']],'English test')+'<div data-show="ielts">'+num('f-ielts','IELTS overall','e.g. 7.5',9,.5)+'</div><div data-show="toefl" hidden>'+num('f-toefl','TOEFL total','e.g. 110',120,'any')+'</div></div>'+
 '<div class="fr">'+num('f-work','Full-time work experience, in years','e.g. 3',45,'any')+'</div>'+
 '<p class="fpriv">Your scores stay on this screen. We don\'t save or send them.</p><div class="fb"><button type="button" class="fsee">See my comparison</button><button type="reset" class="fre">Clear all</button></div></form>'+
 '<div class="fc fres" id="fit-r"><h2>You and '+x.short+'\'s latest class</h2><p class="fsum" id="fit-s" aria-live="polite"></p><div id="fit-rows"></div><div class="fkey"><span><i class="k1"></i>Where most students were</span><span><i class="k2"></i>You</span></div><p class="fnote">This is a comparison, not a prediction. '+x.short+' has no minimum CGPA, GMAT or GRE and looks at your whole application. Class numbers: '+x.src+'.</p><a class="b1" href="contact.html#call" data-call>Talk to a counsellor about my fit</a></div></div>'+
 '<h2 class="fnext">Next: your document checklist</h2></div>';
 main.insertBefore(sec,main.firstChild);
 var F=sec.querySelector('#fit-f'),st={gpa:'10',test:'gmat',eng:'ielts'},$=function(i){return document.getElementById(i)};
 function val(id,lo,hi,chk){var el=$(id),v=el.value.trim(),bad='';if(v==='')bad=el.validity.badInput?'Enter a number':'';else{v=+v;if(!(v>=lo&&v<=hi))bad='Enter a number from '+lo+' to '+hi;else if(chk)bad=chk(v)||''}$(id+'-e').textContent=bad;el.setAttribute('aria-invalid',!!bad);return bad||v===''?null:v}
 function cmp(v,a){return v<a[0]?'lo':v>a[1]?'hi':'in'}
 var TX={'in':'In the usual range',hi:'Above the usual range',lo:'Below the usual range'};
 function row(l,you,sch,lo,hi,a,v,c,tx,help){var p=function(n){return Math.max(0,Math.min(100,(n-lo)/(hi-lo)*100))};
  return '<div class="fw'+(c?' '+c:'')+'"><div class="fh"><b>'+l+'</b>'+(c?'<em>'+tx+'</em>':'')+'</div><div class="fv"><span>You<strong>'+you+'</strong></span><span>'+x.short+'<strong>'+sch+'</strong></span></div>'+(a?'<div class="fbar" aria-hidden="true"><i style="left:'+p(a[0])+'%;width:'+(p(a[1])-p(a[0]))+'%"></i>'+(v!=null?'<u style="left:'+p(v)+'%"></u>':'')+'</div>':'')+(help?'<small>'+help+'</small>':'')+'</div>'}
 function range(l,v,a,lo,hi,extra){var c=v==null?'':cmp(v,a);return {c:c,h:row(l,v==null?'–':v,rg(a),lo,hi,a,v,c,TX[c],(c==='lo'?'Some students were below this too. ':'')+(extra||''))}}
 function draw(){var R=[],n=st.gpa;
  $('f-gpa').previousElementSibling.textContent={10:'Your CGPA',100:'Your percentage',4:'Your GPA'}[n];$('f-gpa').placeholder={10:'e.g. 8.2',100:'e.g. 76',4:'e.g. 3.6'}[n];
  sec.querySelectorAll('[data-show]').forEach(function(d){var g=d.dataset.show;d.hidden=!(g===st.test||g===st.eng)});
  if(f.gpa4){var g=val('f-gpa',0,+n),yo=g==null?'–':g+(n==='100'?'%':'/'+n),sc=f.gpa4+'/4';
   if(n==='4'){var c=g==null?'':g>=f.gpa4?'in':'lo';R.push({k:1,h:row('College marks',yo,sc,2,4,[f.gpa4-.012,f.gpa4+.012],g,c,c==='in'?'At or above the average':'Below the average','The class average is for US colleges.')})}
   else R.push({k:1,h:row('College marks',yo,sc,0,1,null,null,g==null?'':'ask','Counsellor checks this','The school\'s average is on the US 4-point scale. There is no exact way to convert Indian marks, so a counsellor compares them for your college.')})}
  if(st.test==='gmat'){var m=val('f-gmat',200,805,function(v){return v%5?'GMAT totals end in 5, or in 0 on the older test':''}),old=m!=null&&m%10===0;R.push(range(old?'GMAT (older test)':'GMAT',m,old?f.gmatOld:f.gmat,old?500:505,old?800:805,old?'Totals ending in 0 are from the older GMAT, so we use that range.':''))}
  else if(st.test==='gre'){R.push(range('GRE Verbal',val('f-grev',130,170),f.greV,140,170));R.push(range('GRE Quant',val('f-greq',130,170),f.greQ,140,170))}
  else R.push({k:1,h:row('Entrance test','Not yet','GMAT '+rg(f.gmat),0,1,null,null,'ask','Still to do','GMAT or GRE is a must. '+x.short+' accepts both equally.')});
  if(st.eng==='none')R.push({k:1,h:row('English test','Not yet','IELTS '+f.ielts+'+',0,1,null,null,'ask','Still to do','Not needed if your degree was taught only in English.')});
  else{var ie=st.eng==='ielts',e=ie?val('f-ielts',0,9,function(v){return v*2%1?'IELTS scores go in steps of 0.5':''}):val('f-toefl',0,120),nw=!ie&&e!=null&&e<=6,need=ie?f.ielts:nw?f.toeflNew:f.toefl,mx=ie?9:nw?6:120,mn=ie?5:nw?1:60,ec=e==null?'':e>=need?'in':'lo';
   R.push({c:ec,h:row(ie?'IELTS':'TOEFL',e==null?'–':e,need+'+',mn,mx,[need,mx],e,ec,ec==='in'?'Meets the advised score':'Below the advised score',ec==='lo'?'The school advises against applying below '+need+'. You can retake the test.':'')})}
  R.push(range('Work years',val('f-work',0,45),f.work,0,12));
  $('fit-rows').innerHTML=R.map(function(r){return r.h}).join('');
  var d=R.filter(function(r){return r.c}),ok=d.filter(function(r){return r.c!=='lo'}).length;
  $('fit-s').innerHTML=d.length?'<b>'+ok+' of '+d.length+'</b> meet or beat '+x.short+'\'s usual numbers':'Your scores appear here as you type.'}
 F.addEventListener('input',draw);F.addEventListener('submit',function(e){e.preventDefault()});
 F.addEventListener('reset',function(){setTimeout(function(){st={gpa:'10',test:'gmat',eng:'ielts'};F.querySelectorAll('[data-seg]').forEach(function(s){[].forEach.call(s.children,function(b,i){b.setAttribute('aria-checked',!i)})});draw();$('f-gpa').focus()},0)});
 F.addEventListener('click',function(e){var b=e.target.closest('[data-seg] button');if(b){st[b.parentNode.dataset.seg]=b.dataset.v;[].forEach.call(b.parentNode.children,function(y){y.setAttribute('aria-checked',y===b)});draw()}else if(e.target.closest('.fsee')){var y=$('fit-r').getBoundingClientRect().top+scrollY-90;window.scrollTo({top:y,behavior:'smooth'})}});
 draw()}
if(/profile-check/.test(location.pathname))fitPage();
})();
