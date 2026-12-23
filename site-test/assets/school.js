/* Detailed university page + "Check my fit" (22 Dec 2026).
   One data file per finished school: assets/schools/<slug>.js, listed in assets/schools/index.js. Schools not in the list keep the short page.
   Both are built by tools/schools/build.py. Facts: only what the school publishes; a missing field is simply left out. No fees or costs. */
(function(){
var IX=window.US_SCHOOLS||{},CM='https://commons.wikimedia.org/wiki/File:';
function has(k){return Object.prototype.hasOwnProperty.call(IX,k)}
function get(k){return has(k)&&(window.usSchoolData||{})[k]||null}
function src(k){return 'assets/schools/'+k+'.js?v='+IX[k]}
// Fetches a finished school's data. true = on its way, cb runs once it is there (or could not be read). false = nothing to wait for.
var WAIT={};
function load(k,cb){if(!has(k)||get(k))return false;if(WAIT[k]){WAIT[k].push(cb);return true}
 var t=document.createElement('script'),end=function(){var w=WAIT[k];delete WAIT[k];if(!get(k))delete IX[k];w.forEach(function(f){f()})};WAIT[k]=[cb];t.src=src(k);t.onload=t.onerror=end;document.head.appendChild(t);return true}
function rg(a){return a[0]+'–'+a[1]}
var IC={cal:'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',clk:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',chk:'<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 9l1.500 1.500L12 8M8 15l1.500 1.500L12 14M15 10h2M15 16h2"/>',bag:'<rect x="3" y="7" width="18" height="13" rx="3"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/>',cup:'<path d="M2 9l10-5 10 5-10 5zM6 11.500V16c3 3 9 3 12 0v-4.500M22 9v6"/>'};
function fd(id,ic,t,s,b,src){return '<div class="xfd"><button type="button" aria-expanded="false" aria-controls="xb-'+id+'"><svg class="xic" viewBox="0 0 24 24" aria-hidden="true">'+IC[ic]+'</svg><span class="xt">'+t+'</span><span class="xs">'+s+'</span><svg class="xcv" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><div class="xbd" id="xb-'+id+'"><div><div class="xin">'+b+(src?'<p class="xsrc">Source: '+src+'</p>':'')+'</div></div></div></div>'}
function tile(l,n,s){return '<div><small>'+l+'</small><b>'+n+'</b>'+(s?'<span>'+s+'</span>':'')+'</div>'}
function site(x){return '<a class="xsite" href="'+x.site+'" target="_blank" rel="noopener"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg><span><b>Official website</b><small>'+x.host+'</small></span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a>'}
function pic(x,i,small){return 'assets/schools/img/'+key(x)+'-'+(i+1)+(small?'s':'')+'.webp'}
function photos(x){if(!x.photos)return '';var N=x.photos.length;return '<h4 class="dh">Photos</h4><div class="xph n'+N+'" data-k="'+key(x)+'">'+x.photos.map(function(p,i){return '<figure><button type="button" data-ph="'+i+'" aria-label="Open photo: '+p.c+'"><img src="'+pic(x,i,1)+'" srcset="'+pic(x,i,1)+' 640w, '+pic(x,i)+' 1280w" sizes="'+(N===1?'(min-width:900px) 1000px, 100vw':i?'(min-width:900px) 340px, 33vw':'(min-width:900px) 680px, 66vw')+'" alt="'+x.name+': '+p.c+'"></button><figcaption>'+p.c+'</figcaption></figure>'}).join('')+'</div><p class="xcr">Photo'+(N>1?'s':'')+': '+x.photos.map(function(p){return '<a href="'+CM+encodeURIComponent(p.f.replace(/ /g,'_'))+'" target="_blank" rel="noopener">'+p.c+'</a> by '+p.by+' ('+(p.lu?'<a href="'+p.lu+'" target="_blank" rel="noopener">'+p.l+'</a>':p.l)+')'}).join(' · ')+', resized and cropped, via Wikimedia Commons.</p>'}
// Deadline date and time in IST, e.g. "5 Jan 2027" and "10:30 PM IST"
function ist(d){var t=new Date(Date.parse(d.d)+198e5),h=t.getUTCHours(),m=t.getUTCMinutes();return {t:t.getUTCDate()+' '+'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ')[t.getUTCMonth()]+' '+t.getUTCFullYear(),x:d.day?'':(h%12||12)+':'+(m<10?'0':'')+m+(h<12?' AM':' PM')+' IST'}}
// Whole days to a deadline, counted on the Indian calendar
function left(d){var day=function(ms){return Math.floor((ms+198e5)/864e5)},n=day(Date.parse(d.d))-day(Date.now());return n<1?'closes today':n===1?'1 day left':n+' days left'}
// Intake + Deadlines lines, from assets/school-dates.js. States: next date known / not announced yet / check the official website
function dates(x){var D=(window.usSchoolDates||{})[key(x)];if(!D)return '';
 var now=Date.now(),nx=D.rounds.filter(function(d){return Date.parse(d.d)>now})[0],n=nx&&ist(nx),ck=D.check,ro=!ck&&D.roll,
 go='<a class="xgo" href="'+D.url+'" target="_blank" rel="noopener">Check the official website</a>',
 note='<p class="xnote">We took '+(ro?'this':'these dates')+' from the <a class="xgo" href="'+D.url+'" target="_blank" rel="noopener">official website</a> on '+ist({d:D.checked+'T00:00:00Z'}).t+'. Please recheck there before you apply.</p>',
 box=function(b,s,r){return '<div class="xnx"><div>'+b+'<span>'+s+'</span></div>'+(r||'')+'</div>'};
 return fd('in','cal','Intake',ck||nx||ro?D.intake:D.intake+' closed','<p>'+(ck?'Please check the intake on the official website.':nx||ro?'The next '+D.course+' class to apply for starts in '+D.intake.replace(/^F/,'f')+'.':'Applications for '+D.intake.replace(/^F/,'f')+' have closed. The next intake is not announced yet.')+'</p>',D.src)+
 fd('dl','clk','Deadlines',ck?'Check official site':ro?ro[0]:nx?'<span class="xdl">'+n.t+'<b>'+left(nx)+'</b></span>':'Not announced yet',
  ck?box('<b>Check the official website</b>','We could not confirm the current dates.')+'<p>'+go+'</p>':ro?box('<b>'+ro[0]+'</b>',ro[1])+note:
  (nx?box('<small>Next: '+nx.n+'</small><b>'+n.t+'</b>',n.x,'<strong>'+left(nx)+'</strong>'):box('<b>Next dates not announced yet</b>','The last dates were:'))+
  '<dl>'+D.rounds.map(function(d){var i=ist(d);return '<dt>'+d.n+'</dt><dd>'+i.t+' <em>'+(Date.parse(d.d)>now?i.x:'closed')+'</em></dd>'}).join('')+'</dl>'+note,'')}
function key(x){var d=window.usSchoolData;return Object.keys(d).filter(function(k){return d[k]===x})[0]}
// One number: r = usual range, avg = class average or median, min = advised or required
function val1(m){return m.r?rg(m.r):m.avg!=null?m.avg:m.min+'+'}
function sub1(m){return m.r?'most students':m.avg!=null?m.m||'average':'advised'}
function engl(E){return tile('IELTS',E.ielts+'+',E.hard?'needed':E.usual?'most admitted':'advised by school')+(E.toefl?tile('TOEFL',E.toefl+'+',E.toeflNew?'or '+E.toeflNew+'+ on new scale':E.hard?'needed':'out of 120'):E.toeflNew?tile('TOEFL',E.toeflNew+'+','new scale, out of 6'):'')}
function years(f){var w=f.work,t=!w?'':w.r?w.r[0]+' to '+w.r[1]+' years for most students.':w.avg!=null?'about '+w.avg+' years on average.':'at least '+w.min+' years.';return (t+' '+(f.workNote||'')).trim()}
function entry(x,f){if(!f)return x.facts?'<p>'+x.facts+'</p>':'';var t='',g=f.gpa,y=years(f),en=f.engNote||(f.eng&&f.eng.note);
 if(g)t+=g.avg4?tile('CGPA',g.avg4+'<i>/4</i>',(g.m||'average')+', US colleges'):g[100]?(g[10]?tile('CGPA',g[10]+'<i>/10</i>','guide for India'):'')+tile('Percentage',g[100]+'%',g.low?g.low.t||'less for IITs and similar':'guide for India'):tile('GPA',g[4]+'+<i>/4</i>','needed');
 if(f.gmat||f.gmatOld)t+=tile(f.gmat?'GMAT':'GMAT (older)',val1(f.gmat||f.gmatOld),sub1(f.gmat||f.gmatOld));if(f.greV)t+=tile('GRE Verbal',val1(f.greV),sub1(f.greV));if(f.greQ)t+=tile('GRE Quant',val1(f.greQ),sub1(f.greQ));if(f.eng)t+=engl(f.eng);
 return '<p>'+(x.facts?x.facts+' ':'')+f.note+'</p>'+(t?'<div class="xsc">'+t+'</div>':'')+(y?'<p><b>Work experience:</b> '+y+'</p>':'')+(en?'<p><b>English:</b> '+en+'</p>':'')}
function folds(x){var f=crs(x,x.main).fit,e=entry(x,f),c=x.career,h=dates(x)+
 (e?fd('er','chk','Entry requirements',/class="xsc"/.test(e)?'See scores':'See details',e,f?f.src:x.src):'')+
 (c?fd('co','bag','Career outcomes',c.s,'<div class="xsc xj'+(c.by.length?'':' x1')+'"><div class="xw"><b>'+c.big+'</b><span>'+c.t+'</span></div>'+c.by.map(function(b){return tile(b[0],b[1])}).join('')+'</div>',c.src):'')+
 (x.aid?fd('sc','cup','Scholarships',x.aid.s,'<p>'+x.aid.t+'</p>',x.aid.src||x.host+', Dec 2026'):'');
 return h?'<h4 class="dh">'+x.course+' at a glance</h4><div class="xfold">'+h+'</div>':''}
function crs(x,id){return x.courses.filter(function(c){return c.id===id})[0]||x.courses[0]}
function long(c){return c.n+(c.full?' ('+c.full+')':'')}
function fitUrl(k,i,id){var x=get(k),c=crs(x,id);return 'profile-check.html?school='+k+'&course='+c.id+'&i='+i+'&route='+x.route+'&for='+encodeURIComponent(x.name+', '+c.n+', '+x.country)}
/* courses with a QS 2027 rank come first, best rank first; the rest are the school's own list, unranked */
function fitCard(k,i){var x=get(k),c0=x.courses[0],top=x.courses.filter(function(c){return c.rank}).slice(0,3);
 return '<div class="xfit" data-k="'+k+'" data-i="'+i+'" data-c="'+c0.id+'"><div class="xf-h"><b>Which course do you want at '+x.short+'?</b><span>Best QS 2027 rank first</span></div><div class="xq">'+top.map(function(c,n){return '<button type="button" data-course="'+c.id+'" aria-pressed="'+(!n)+'">'+c.n+' <b>#'+c.rank+'</b></button>'}).join('')+'</div>'+
 '<div class="xcb"><input type="text" role="combobox" aria-label="Choose your course" aria-expanded="false" aria-controls="xcl" aria-autocomplete="list" autocomplete="off" spellcheck="false" placeholder="Type or pick a course" value="'+long(c0)+'"><button type="button" class="xcx" tabindex="-1" aria-label="Show all courses"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><ul id="xcl" role="listbox" aria-label="Courses" data-lenis-prevent hidden></ul></div>'+
 '<a class="b1" href="'+fitUrl(k,i,c0.id)+'">Check my fit for '+c0.n+'</a></div>'}
function pick(w,id){var k=w.dataset.k,c=crs(get(k),id),u=fitUrl(k,w.dataset.i,id),a=w.querySelector('.b1'),ra=document.getElementById('sr-ready');if(w.dataset.c!==id)document.dispatchEvent(new CustomEvent('us-course',{detail:{i:+w.dataset.i,q:c.q,n:c.n}}));w.dataset.c=id;w.querySelector('input').value=long(c);a.href=u;a.textContent='Check my fit for '+c.n;if(ra)ra.href=u;w.querySelectorAll('[data-course]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.course===id)});shut(w)}
function shut(w){var l=w.querySelector('#xcl'),n=w.querySelector('input');l.hidden=true;n.setAttribute('aria-expanded','false');n.removeAttribute('aria-activedescendant')}
function list(w,q){var x=get(w.dataset.k),l=w.querySelector('#xcl'),n=w.querySelector('input');q=q.trim().toLowerCase();var m=x.courses.filter(function(c){return long(c).toLowerCase().indexOf(q)>-1});
 l.innerHTML=m.map(function(c){return '<li role="option" id="xo-'+c.id+'" data-id="'+c.id+'" aria-selected="'+(c.id===w.dataset.c)+'"><span>'+long(c)+'</span>'+(c.rank?'<b>QS #'+c.rank+'</b>':'')+'</li>'}).join('')||'<li class="xno">No course with that name here. Pick another, or ask a counsellor.</li>';l.hidden=false;n.setAttribute('aria-expanded','true')}
function act(w,d){var o=[].slice.call(w.querySelectorAll('#xcl [role=option]'));if(!o.length)return;var i=o.findIndex(function(y){return y.classList.contains('on')});o.forEach(function(y){y.classList.remove('on')});i=i<0?(d>0?0:o.length-1):(i+d+o.length)%o.length;o[i].classList.add('on');o[i].scrollIntoView({block:'nearest'});w.querySelector('input').setAttribute('aria-activedescendant',o[i].id)}
document.addEventListener('click',function(e){var T=e.target;if(!T.closest)return;var w=T.closest('.xfit'),o;
 document.querySelectorAll('.xfit').forEach(function(y){if(!T.closest('.xcb')&&!y.querySelector('#xcl').hidden)pick(y,y.dataset.c)});if(!w)return;
 if(o=T.closest('[data-course]'))pick(w,o.dataset.course);else if(o=T.closest('#xcl [role=option]'))pick(w,o.dataset.id);
 else if(T.closest('.xcx')){if(w.querySelector('#xcl').hidden){list(w,'')}else pick(w,w.dataset.c)}
 else if(T.matches('.xcb input')){T.select();list(w,'')}});
document.addEventListener('input',function(e){var w=e.target.closest&&e.target.closest('.xfit');if(w)list(w,e.target.value)});
document.addEventListener('focusout',function(e){var w=e.target.closest&&e.target.closest('.xcb');if(w&&e.relatedTarget&&!w.contains(e.relatedTarget)){w=w.closest('.xfit');pick(w,w.dataset.c)}});
document.addEventListener('keydown',function(e){var n=e.target;if(!n.matches||!n.matches('.xcb input'))return;var w=n.closest('.xfit'),l=w.querySelector('#xcl'),o;
 if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(l.hidden)list(w,'');act(w,e.key==='ArrowDown'?1:-1)}
 else if(e.key==='Enter'){e.preventDefault();o=l.hidden?null:l.querySelector('.on')||l.querySelector('[role=option]');if(o)pick(w,o.dataset.id)}
 else if(e.key==='Escape')pick(w,w.dataset.c)});
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.xfd>button');if(!b)return;var f=b.parentNode,on=!f.classList.contains('on');f.parentNode.querySelectorAll('.xfd').forEach(function(y){y.classList.remove('on');y.firstChild.setAttribute('aria-expanded','false')});if(on){f.classList.add('on');b.setAttribute('aria-expanded','true')}});
/* full-screen photos: tap a photo; arrows, swipe or Esc */
var LB=null;
function lightbox(x,i,from){
 if(!LB){LB=document.createElement('dialog');LB.className='xlb';LB.setAttribute('aria-label','Photos');LB.setAttribute('data-lenis-prevent','');
  LB.innerHTML='<img alt=""><button type="button" class="lx" aria-label="Close">×</button><button type="button" class="lp" aria-label="Previous photo">‹</button><button type="button" class="ln" aria-label="Next photo">›</button><p></p>';document.body.appendChild(LB);
  LB.addEventListener('click',function(e){var b=e.target.closest('button');if(b&&b.className==='lp')LB.go(-1);else if(b&&b.className==='ln')LB.go(1);else if(b||e.target===LB)LB.close()});
  LB.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')LB.go(-1);if(e.key==='ArrowRight')LB.go(1)});
  var sx=null,sy=0;LB.addEventListener('touchstart',function(e){sx=e.touches.length===1?e.touches[0].clientX:null;sy=e.touches[0].clientY},{passive:true});
  LB.addEventListener('touchend',function(e){if(sx===null)return;var d=e.changedTouches[0].clientX-sx,y=e.changedTouches[0].clientY-sy;sx=null;if(Math.abs(d)>45&&Math.abs(d)>Math.abs(y))LB.go(d<0?1:-1)});
  LB.addEventListener('close',function(){document.documentElement.style.overflow='';if(LB.from)LB.from.focus({preventScroll:true})})}
 LB.from=from;LB.i=i;
 LB.go=function(d){var n=x.photos.length;LB.i=(LB.i+d+n)%n;var p=x.photos[LB.i],m=LB.querySelector('img');m.src=pic(x,LB.i);m.alt=x.name+': '+p.c;LB.querySelector('p').textContent=p.c+' · '+(LB.i+1)+' of '+n+' · Photo: '+p.by+', '+p.l};
 LB.querySelectorAll('.lp,.ln').forEach(function(b){b.hidden=x.photos.length<2});LB.go(0);document.documentElement.style.overflow='hidden';LB.showModal();LB.querySelector('.lx').focus()}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.xph [data-ph]');if(b)lightbox(get(b.closest('.xph').dataset.k),+b.dataset.ph,b)});
window.usSchool={ist:ist,has:has,get:get,load:load,site:site,photos:photos,folds:folds,fitCard:fitCard,fitUrl:fitUrl};

/* ---- Fit check on profile-check.html?school=<slug>. Everything stays in the page: nothing is stored or sent. ---- */
function fitPage(){
 var P=new URLSearchParams(location.search),k=P.get('school')||'',x=get(k),main=document.querySelector('main');if(!x||!main)return;
 var bi=P.get('i')||'',co=crs(x,P.get('course')),f=co.fit,hero=main.querySelector('.ph'),sec=document.createElement('section');if(hero)hero.hidden=true;document.body.classList.add('us-school');
 document.title='Check my fit: '+co.n+', '+x.name+' | UniSmart Admits';
 function num(id,l,ph,max,step){return '<label class="ff" for="'+id+'"><span>'+l+'</span><input id="'+id+'" type="number" inputmode="decimal" min="0" max="'+max+'" step="'+step+'" placeholder="'+ph+'" autocomplete="off"><small class="fe" id="'+id+'-e" role="alert"></small></label>'}
 function seg(n,o,l){return '<div class="fs" role="radiogroup" aria-label="'+l+'" data-seg="'+n+'">'+o.map(function(a,i){return '<button type="button" role="radio" data-v="'+a[0]+'" aria-checked="'+(!i)+'">'+a[1]+'</button>'}).join('')+'</div>'}
 var tst=f&&(f.gmat||f.gmatOld||f.greQ),head='<div class="wrap"><a class="fback" href="study-route.html#'+(/^\d+$/.test(bi)?'school/'+bi:'university')+'">‹ Back to '+x.name+'</a><h1>Do you fit <b>'+x.name+'</b>?</h1><div class="fco"><label for="f-co">Course</label><select id="f-co">'+x.courses.map(function(c){return '<option value="'+c.id+'"'+(c===co?' selected':'')+'>'+long(c)+(c.rank?' · QS 2027 #'+c.rank:'')+'</option>'}).join('')+'</select></div>',tail='<h2 class="fnext" id="f-prep"></h2><p class="fnsub" id="f-psub"></p></div>';
 sec.className='fitp';
 if(f)sec.innerHTML=head+'<div class="fg"><form class="fc" id="fit-f" autocomplete="off"><h2>Your scores</h2>'+
 (f.gpa?'<div class="fr"><p>College marks</p>'+seg('gpa',[['10','CGPA /10'],['100','%'],['4','GPA /4']],'Marks scale')+num('f-gpa','Your CGPA','e.g. 8.2',100,'any')+'</div>':'')+
 (tst?'<div class="fr"><p>Entrance test</p>'+seg('test',[['gmat','GMAT'],['gre','GRE'],['none','Not taken yet']],'Entrance test')+'<div data-show="gmat">'+num('f-gmat','GMAT total',f.gmat?'e.g. 655':'e.g. 740',805,'any')+'</div><div data-show="gre" class="'+(f.greV?'f2':'')+'" hidden>'+(f.greV?num('f-grev','Verbal','e.g. 158',170,1):'')+num('f-greq',f.greV?'Quant':'GRE Quant','e.g. 165',170,1)+'</div></div>':'')+
 (f.eng?'<div class="fr"><p>English test</p>'+seg('eng',[['ielts','IELTS'],['toefl','TOEFL'],['none','Not taken yet']],'English test')+'<div data-show="ielts">'+num('f-ielts','IELTS overall','e.g. 7.5',9,.5)+'</div><div data-show="toefl" hidden>'+num('f-toefl','TOEFL total',f.eng.toefl||!f.eng.toeflNew?'e.g. 110':'e.g. 5',f.eng.toefl||!f.eng.toeflNew?120:6,'any')+'</div></div>':'')+
 (f.work?'<div class="fr">'+num('f-work','Full-time work experience, in years','e.g. 3',45,'any')+'</div>':'')+
 '<p class="fpriv">Your scores stay on this screen. We don\'t save or send them.</p><div class="fb"><button type="button" class="fsee">See my comparison</button><button type="reset" class="fre">Clear all</button></div></form>'+
 '<div class="fc fres" id="fit-r"><h2>You and '+x.short+'\'s numbers for '+co.n+'</h2><p class="fsum" id="fit-s" aria-live="polite"></p><div id="fit-rows"></div><div class="fkey"><span><i class="k1"></i>'+x.short+'\'s numbers</span><span><i class="k2"></i>You</span></div><p class="fnote">This is a comparison, not a prediction. '+[f.note,f.workNote,f.engNote].filter(Boolean).join(' ')+' Source: '+f.src+'.</p><a class="b1" href="contact.html#call" data-call>Talk to a counsellor about my fit</a></div></div>'+tail;
 else sec.innerHTML=head+'<div class="fc fnone"><h2>We don\'t have '+x.short+'\'s numbers for this course yet</h2><p>So we won\'t guess what you need for '+long(co)+'. A counsellor checks the current requirements with you, or you can see them on the school\'s own website.</p><div class="fb"><a class="b1" href="contact.html#call" data-call>Talk to a counsellor</a><a class="b2" href="'+x.site+'" target="_blank" rel="noopener">Open '+x.host+'</a></div></div>'+tail;
 main.insertBefore(sec,main.firstChild);
 // The older route checklist sits below, named for this school's own country.
 var U={USA:'US',UK:'UK'}[x.country],prep=function(){if(window.usPC)usPC.show(x.route,x.name+', '+co.n)};document.getElementById('f-prep').textContent='What to prepare for '+(U?U+' universities':'universities in '+x.country);document.getElementById('f-psub').textContent='A general list for any '+(U?U+' university':'university in '+x.country)+', not '+x.short+'\'s own list.';
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',prep);else prep();
 document.getElementById('f-co').addEventListener('change',function(e){location.replace(fitUrl(k,bi,e.target.value))});
 if(!f)return;
 var F=sec.querySelector('#fit-f'),st={gpa:'10',test:'gmat',eng:'ielts'},$=function(i){return document.getElementById(i)};
 function val(id,lo,hi,chk){var el=$(id),v=el.value.trim(),bad='';if(v==='')bad=el.validity.badInput?'Enter a number':'';else{v=+v;if(!(v>=lo&&v<=hi))bad='Enter a number from '+lo+' to '+hi;else if(chk)bad=chk(v)||''}$(id+'-e').textContent=bad;el.setAttribute('aria-invalid',!!bad);return bad||v===''?null:v}
 function row(l,you,sch,lo,hi,a,v,c,tx,help){var p=function(n){return Math.max(0,Math.min(100,(n-lo)/(hi-lo)*100))};
  return '<div class="fw'+(c?' '+c:'')+'"><div class="fh"><b>'+l+'</b>'+(c?'<em>'+tx+'</em>':'')+'</div><div class="fv"><span>You<strong>'+you+'</strong></span><span>'+x.short+'<strong>'+sch+'</strong></span></div>'+(a?'<div class="fbar" aria-hidden="true"><i style="left:'+p(a[0])+'%;width:'+(p(a[1])-p(a[0]))+'%"></i>'+(v!=null?'<u style="left:'+p(v)+'%"></u>':'')+'</div>':'')+(help?'<small>'+help+'</small>':'')+'</div>'}
 /* m = {r:[lo,hi]} usual range | {min:n} advised | {avg:n} class average; hard = a real requirement */
 function met(l,v,m,lo,hi,extra,hard){var c='',tx='',s,a,h='';
  if(m.r){a=m.r;s=rg(m.r);if(v!=null){c=v<a[0]?'lo':v>a[1]?'hi':'in';tx={'in':'In the usual range',hi:'Above the usual range',lo:'Below the usual range'}[c];if(c==='lo')h='Some students were below this too. '}}
  else if(m.avg!=null){a=[m.avg-(hi-lo)*.006,m.avg+(hi-lo)*.006];s=m.avg+' <span>'+(m.m||'average')+'</span>';if(v!=null){c=v>=m.avg?'in':'lo';tx=(c==='in'?'At or above the ':'Below the ')+(m.m||'average')}}
  else{a=[m.min,hi];s=m.min+'+';if(v!=null){c=v>=m.min?'in':'lo';tx=hard?(c==='in'?'Meets the requirement':'Below the requirement'):(c==='in'?'Meets the advised score':'Below the advised score')}}
  return {c:c,h:row(l,v==null?'–':v,s,lo,hi,a,v,c,tx,h+(extra||''))}}
 // the school takes this test but gives no number for it
 function miss(l,v,why){return {h:row(l,v==null?'–':v,'Not given',0,1,null,null,v==null?'':'ask','Counsellor checks this',why)}}
 function draw(){var R=[],n=st.gpa;
  if(f.gpa){$('f-gpa').previousElementSibling.textContent={10:'Your CGPA',100:'Your percentage',4:'Your GPA'}[n];$('f-gpa').placeholder={10:'e.g. 8.2',100:'e.g. 76',4:'e.g. 3.6'}[n]}
  sec.querySelectorAll('[data-show]').forEach(function(d){var g=d.dataset.show;d.hidden=!(g===st.test||g===st.eng)});
  if(f.gpa){var g=val('f-gpa',0,+n),yo=g==null?'–':g+(n==='100'?'%':'/'+n),G=f.gpa;
   if(G.avg4){if(n==='4'){var c=g==null?'':g>=G.avg4?'in':'lo';R.push({c:c,h:row('College marks',yo,G.avg4+'/4',2,4,[G.avg4-.012,G.avg4+.012],g,c,(c==='in'?'At or above the ':'Below the ')+(G.m||'average'),'The class '+(G.m||'average')+' is for US colleges.')})}
    else R.push({h:row('College marks',yo,G.avg4+'/4',0,1,null,null,g==null?'':'ask','Counsellor checks this','The school\'s number is on the US 4-point scale. There is no exact way to convert Indian marks, so a counsellor compares them for your college.')})}
   else if(!G[n])R.push({h:row('College marks',yo,G[4]?G[4]+'+/4':G[10]?G[10]+'+/10':G[100]+'%',0,1,null,null,g==null?'':'ask','Counsellor checks this',G.src+(G[4]?'':G[10]?', in CGPA or percentage.':', in percentage.')+' There is no exact way to convert Indian marks, so a counsellor compares them for your college.')});
   else{var th=G[n],mid=G.low&&g!=null&&g<th&&g>=G.low[n],cc=g==null?'':g>=th?'in':mid?'ask':'lo',hi=+n;R.push({c:mid?'':cc,h:row('College marks',yo,n==='100'?th+'%+':th+'+/'+n,{10:5,100:40,4:2}[n],hi,[th,hi],g,cc,cc==='in'?'Meets the guide':mid?'Depends on your college':'Below the guide',G.src+(n==='4'?'.':G['h'+n]))})}}
  if(tst){if(st.test==='gmat'){var m=val('f-gmat',200,805,function(v){return v%5?'GMAT totals end in 5, or in 0 on the older test':''}),old=m!=null?m%10===0:!f.gmat,M=old?f.gmatOld:f.gmat,l=old?'GMAT (older test)':'GMAT';
    R.push(M?met(l,m,M,old?500:505,old?800:805,old&&m!=null?'Totals ending in 0 are from the older GMAT, so we use that number.':''):miss(l,m,f.gmat||f.gmatOld?x.short+' gives a number only for the '+(f.gmat?'current GMAT, whose totals end in 5.':'older GMAT, whose totals end in 0.'):x.short+' gives GRE numbers only.'))}
   else if(st.test==='gre'){if(f.greV)R.push(met('GRE Verbal',val('f-grev',130,170),f.greV,140,170));if(f.greQ)R.push(met('GRE Quant',val('f-greq',130,170),f.greQ,140,170));else R.push(miss('GRE Quant',val('f-greq',130,170),x.short+' gives GMAT numbers only.'))}
   else{var q=f.gmat||f.gmatOld;R.push({h:row('Entrance test','Not yet',q?'GMAT '+(q.avg!=null&&!q.r?q.avg+' <span>'+(q.m||'average')+'</span>':val1(q)):'GRE Quant '+val1(f.greQ),0,1,null,null,'ask','Still to do','You need a GMAT or GRE score.')})}}
  if(f.eng){var E=f.eng;if(st.eng==='none')R.push({h:row('English test','Not yet','IELTS '+E.ielts+'+',0,1,null,null,'ask','Still to do',E.note)});
   else if(st.eng==='toefl'&&!E.toefl&&!E.toeflNew)R.push(miss('TOEFL',val('f-toefl',0,120),x.short+' lists an IELTS score. A counsellor checks which TOEFL score matches it.'));
   else{var ie=st.eng==='ielts',e=ie?val('f-ielts',0,9,function(v){return v*2%1?'IELTS scores go in steps of 0.5':''}):val('f-toefl',0,120,function(v){return !E.toefl&&!E.toeflNew?'':!E.toeflNew&&v<=6?'Enter your total out of 120':!E.toefl&&v>6?'Enter your total on the new scale, 1 to 6':''}),nw=!ie&&(e!=null?e<=6:!E.toefl),need=ie?E.ielts:nw?E.toeflNew:E.toefl,mx=ie?9:nw?6:120,ec=e==null?'':e>=need?'in':'lo';
    R.push({c:ec,h:row(ie?'IELTS':'TOEFL',e==null?'–':e,need+'+',ie?5:nw?1:60,mx,[need,mx],e,ec,ec==='in'?(E.hard?'Meets the requirement':E.usual?'In line with admitted students':'Meets the advised score'):(E.hard?'Below the requirement':E.usual?'Below most admitted students':'Below the advised score'),(ec==='lo'?'You can retake the test. ':'')+(E.hard?E.note:''))})}}
  if(f.work)R.push(met('Work years',val('f-work',0,45),f.work,0,12,'',1));
  $('fit-rows').innerHTML=R.map(function(r){return r.h}).join('');
  var d=R.filter(function(r){return r.c}),ok=d.filter(function(r){return r.c!=='lo'}).length;
  $('fit-s').innerHTML=d.length?'<b>'+ok+' of '+d.length+'</b> meet or beat '+x.short+'\'s numbers':'Your scores appear here as you type.'}
 F.addEventListener('input',draw);F.addEventListener('submit',function(e){e.preventDefault()});
 F.addEventListener('reset',function(){setTimeout(function(){st={gpa:'10',test:'gmat',eng:'ielts'};F.querySelectorAll('[data-seg]').forEach(function(s){[].forEach.call(s.children,function(b,i){b.setAttribute('aria-checked',!i)})});draw();var a=F.querySelector('input:not([hidden])');if(a)a.focus()},0)});
 F.addEventListener('click',function(e){var b=e.target.closest('[data-seg] button');if(b){st[b.parentNode.dataset.seg]=b.dataset.v;[].forEach.call(b.parentNode.children,function(y){y.setAttribute('aria-checked',y===b)});draw()}else if(e.target.closest('.fsee')){var y=$('fit-r').getBoundingClientRect().top+scrollY-90;window.scrollTo({top:y,behavior:'smooth'})}});
 draw()}
window.usSchool.fitPage=fitPage;
// The school's data must be here before pick.js runs, so it is written straight into the page while it loads.
if(/profile-check/.test(location.pathname)){var fk=new URLSearchParams(location.search).get('school')||'';if(has(fk))document.write('<script src="'+src(fk)+'"><\/script><script>usSchool.fitPage()<\/script>')}
})();
