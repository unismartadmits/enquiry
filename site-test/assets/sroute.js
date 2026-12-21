/* Your Study Route: one card at a time + phone fidget spinner (18 Dec 2026) */
(()=>{
document.querySelectorAll('.sr [data-t]').forEach(e=>{const t=document.getElementById(e.dataset.t);if(t)e.innerHTML=t.innerHTML});
/* calm turns + fidget spinner */
(()=>{const POSE=3400,UP=450,PLAY=4000,DOWN=450,TURN=UP+PLAY+DOWN+500,ORDER=[0,3,2,3,1,3],SPIN=2400,TAU=480,TURNS=360;
const all=[...document.querySelectorAll('.sr .card,.sr .node')];
const groups=all.map(u=>({u,box:u.classList.contains('card')?u:u.querySelector('.ic'),an:[...u.querySelectorAll('.art *,.mini *')].flatMap(e=>e.getAnimations())}));
groups.forEach(g=>{g.an.forEach(a=>a.pause());g.box.style.position='relative';g.box.style.willChange='transform'});
const ez=x=>x<0?0:x>1?1:(x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2);
const back=x=>{x=x<0?0:x>1?1:x;const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const sp=document.querySelector('.sr .sp'),nodes=[...document.querySelectorAll('.sr .spin .node')];
nodes.forEach(n=>n.p0=[parseFloat(n.style.left),parseFloat(n.style.top)]);
window.setSpin=(th,vel)=>{if(!sp)return;sp.style.transform=`rotate(${th}deg)`;const bl=Math.min(Math.abs(vel||0)/900,1)*1.6;sp.style.filter=bl>.05?`blur(${bl}px)`:'';
 const r=th*Math.PI/180;nodes.forEach(n=>{const dx=n.p0[0]-179,dy=n.p0[1]-215;n.style.left=(179+dx*Math.cos(r)-dy*Math.sin(r))+'px';n.style.top=(215+dx*Math.sin(r)+dy*Math.cos(r))+'px'})};
// load spin: fast then friction; ends exactly at 720deg so layout is tidy
const k=1/(1-Math.exp(-SPIN/TAU));
window.spinAt=t=>{if(t>=SPIN)return[TURNS,0];return[TURNS*k*(1-Math.exp(-t/TAU)),TURNS*k*Math.exp(-t/TAU)/TAU*1000]};
let force=null,forceAt=0,REST=TURNS;
window.turns=(t,vis)=>{let kk=ORDER[Math.floor(t/TURN)%ORDER.length],loc=t%TURN;
 if(force!==null){loc=t-forceAt;kk=force;if(loc>=TURN)force=null}
 vis.forEach((g,i)=>{const on=t>=0&&(i%4)===kk;let p=0;
  if(on){p=loc<UP?back(loc/UP):loc<UP+PLAY?1:1-ez((loc-UP-PLAY)/DOWN)}
  const ph=g.u.classList.contains('node');
  g.box.style.transform=p?`translateY(${-(ph?6:12)*p}px) scale(${1+(ph?(g.u.classList.contains('ctr')?.08:.16):.06)*p})`:'';
  g.box.style.zIndex=p?3:'';g.u.classList.toggle('now',p>.3);
  const tt=on&&loc>=UP&&loc<UP+PLAY?loc-UP:POSE; g.an.forEach(a=>a.currentTime=tt)})};
window.stepTo=t=>{const vis=groups.filter(g=>g.u.offsetParent);const ph=vis.length&&vis[0].u.classList.contains('node');
 if(ph){const [th,v]=spinAt(t);setSpin(t>=SPIN?REST:th,t>=SPIN?0:v);turns(t-SPIN-300,vis)}else turns(t,vis)};
if(matchMedia('(prefers-reduced-motion: reduce)').matches){groups.forEach(g=>g.an.forEach(a=>a.currentTime=POSE));return}
let st=null,live=true,now0=0,seen=false,vis=false;const secEl=document.getElementById('routes');
if(secEl&&'IntersectionObserver' in window){new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting;if(vis)seen=true}),{threshold:.15}).observe(secEl)}else{seen=vis=true}
groups.forEach((g,i)=>{const go=()=>{if(force===i%4)return;force=i%4;forceAt=now0};g.u.addEventListener('mouseenter',go);g.u.addEventListener('click',go)});
/* playable: flick the spinner, it coasts and settles back to its tidy position */
let flick=null;const box=document.querySelector('.sr .spin');
if(box){let last=null,drag=false,sx=0,sy=0,base=TURNS,eat=false;const angOf=e=>{const r=box.getBoundingClientRect();return Math.atan2(e.clientY-r.top-215,e.clientX-r.left-179)*180/Math.PI};
 box.addEventListener('pointerdown',e=>{sx=e.clientX;sy=e.clientY;drag=false;last={a:angOf(e),t:performance.now(),v:0,th:flick?flick.th:REST,id:e.pointerId}});
 box.addEventListener('pointermove',e=>{if(!last)return;
  if(!drag){const mx=e.clientX-sx,my=e.clientY-sy;if(Math.hypot(mx,my)<8)return;if(Math.abs(my)>Math.abs(mx)){last=null;return}drag=true;try{box.setPointerCapture(last.id)}catch(_){}}
  const a=angOf(e),now=performance.now();let d=a-last.a;if(d>180)d-=360;if(d<-180)d+=360;const dt=Math.max(now-last.t,1);last.v=last.v*.4+(d/dt*1000)*.6;last.th+=d;last.a=a;last.t=now;flick={th:last.th,v:0,drag:true};setSpin(last.th,0)});
 const end=()=>{if(!last)return;if(drag){flick={th:last.th,v:Math.max(-900,Math.min(900,last.v)),drag:false};eat=true;setTimeout(()=>eat=false,350)}last=null;drag=false};
 box.addEventListener('pointerup',end);box.addEventListener('pointercancel',()=>{if(drag)end();else last=null});
 box.addEventListener('click',e=>{if(eat){e.preventDefault();e.stopPropagation()}},true)}
let prev=null;
function loop(ts){if(!seen||!vis){prev=null;if(st!==null)st+=0;requestAnimationFrame(loop);return}if(st===null)st=ts;now0=ts-st;const dt=prev===null?0:(ts-prev)/1000;prev=ts;
 if(live){if(flick&&!flick.drag){flick.th+=flick.v*dt;flick.v*=Math.pow(.08,dt);
   if(Math.abs(flick.v)<40){const tgt=Math.round(flick.th/120)*120;flick.th+=(tgt-flick.th)*Math.min(1,dt*6);if(Math.abs(tgt-flick.th)<.3){flick.th=tgt;REST=tgt;setSpin(tgt,0);flick=null}}
   if(flick)setSpin(flick.th,flick.v)}
  if(flick){const vis=groups.filter(g=>g.u.offsetParent);turns(-1,vis)}else stepTo(now0)}
 requestAnimationFrame(loop)}requestAnimationFrame(loop);
window.STOPLIVE=()=>{live=false};
})();
})();
