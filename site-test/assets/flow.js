/* phone: selected country fixed on the left; the rest flow right to left into it; finger/mouse on the row stops it, lifting off starts it again */
(function(){
var body=document.getElementById('sr-body');if(!body)return;
var mqm={matches:true},off=0,raf=0,last=0,hold=false,el=null,setW=0;
var SPEED=28;/* px per second */
function build(){
  var c=body.querySelector('.chips:not(.mq)');if(!c||!c.querySelector('[data-c],[data-k],[data-u]')||!mqm.matches)return;
  var bs=[].slice.call(c.querySelectorAll('button')),sel=bs.filter(function(b){return b.getAttribute('aria-pressed')==='true'})[0]||bs[0];
  var rest=bs.filter(function(b){return b!==sel});if(rest.length<4)return;/* too few to flow */
  hold=false;c.classList.add('mq');c.innerHTML='';
  var pin=document.createElement('div');pin.className='mq-pin';pin.appendChild(sel);
  var t=document.createElement('div');t.className='mq-t';
  for(var k=0;k<3;k++)rest.forEach(function(b){t.appendChild(b.cloneNode(true))});
  c.appendChild(t);c.appendChild(pin);el=t;
  setW=t.scrollWidth/3;bind(c);place();
}
function place(){if(!el)return;off=((off%setW)+setW)%setW;el.style.transform='translateX('+(off-setW)+'px)'}
function tick(ts){if(!el||!document.body.contains(el)){raf=0;el=null;return}
  if(last&&!hold){off-=SPEED*Math.min(.05,(ts-last)/1000);place()}last=ts;raf=requestAnimationFrame(tick)}
function start(){if(!raf){last=0;raf=requestAnimationFrame(tick)}}
function bind(c){
  var sx=0,so=0,moved=false;
  c.addEventListener('touchstart',function(e){hold=true;sx=e.touches[0].clientX;so=off;moved=false},{passive:true});
  c.addEventListener('touchmove',function(e){var dx=e.touches[0].clientX-sx;if(Math.abs(dx)>6)moved=true;off=so+dx;place()},{passive:true});
  c.addEventListener('touchend',function(){hold=false});c.addEventListener('touchcancel',function(){hold=false});
  c.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')hold=true});c.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse')hold=false});
  c.addEventListener('click',function(e){if(moved){e.stopPropagation();e.preventDefault();moved=false}},true);
}
new MutationObserver(function(){build();if(el)start()}).observe(body,{childList:true});
build();if(el)start();
})();
