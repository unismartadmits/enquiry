{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const root = document.documentElement;

  // smooth scroll (Lenis) driven by GSAP's ticker, as on the reference site
  let lenis = null;
  if (!reduce && window.Lenis) {
    try {
      root.style.scrollBehavior = 'auto';
      lenis = new Lenis({duration: 1.1, smoothWheel: true}); window.usLenis = lenis;
      if (window.gsap) { gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }
      else { const raf = t => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
      if (window.ScrollTrigger) lenis.on('scroll', ScrollTrigger.update);
      document.addEventListener('click', e => {
        const a = e.target.closest('a[href^="#"],a[href^="index.html#"]');
        if (!a) return; const id = a.getAttribute('href').split('#')[1]; const el = id && document.getElementById(id);
        if (el && (a.getAttribute('href').startsWith('#') || /index\.html$|\/$/.test(location.pathname) || location.pathname.endsWith('/'))) { e.preventDefault(); lenis.scrollTo(el, {offset: -84}); }
      });
    } catch (e) { lenis = null; }
  }

  // fade-up on scroll (AOS-style); content stays visible if this never runs
  const els = [...document.querySelectorAll('[data-a]')];
  const small = matchMedia('(max-width: 900px)').matches;
  if (!reduce && !small && 'IntersectionObserver' in window && els.length) {
    root.classList.add('js-a');
    const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), {rootMargin: '0px 0px -10% 0px'});
    els.forEach((el, i) => { if (el.getBoundingClientRect().top < innerHeight) el.classList.add('in'); else { el.style.transitionDelay = (i % 4) * 80 + 'ms'; io.observe(el); } });
  }

  // hero slider: autoplay every 6 s, loops, dots
  const hx = document.getElementById('hx'), dots = document.getElementById('hx-dots');
  if (hx && dots) {
    const n = hx.children.length; let cur = 0, timer = null;
    const go = i => { cur = (i + n) % n; hx.scrollTo({left: cur * hx.clientWidth, behavior: reduce ? 'auto' : 'smooth'}); };
    const mark = () => { const i = Math.round(hx.scrollLeft / Math.max(1, hx.clientWidth)); cur = i; [...dots.children].forEach((d, k) => d.classList.toggle('on', k === i)); };
    hx.addEventListener('scroll', () => requestAnimationFrame(mark), {passive: true});
    [...dots.children].forEach((d, k) => d.addEventListener('click', () => { go(k); restart(); }));
    const restart = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => window.usHold || go(cur + 1), 6000); };
    hx.addEventListener('pointerdown', restart); restart();
    addEventListener('keydown', e => { if (e.target.closest('input,select,textarea')) return; const r = hx.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return; if (e.key === 'ArrowRight') { go(cur + 1); restart(); } if (e.key === 'ArrowLeft') { go(cur - 1); restart(); } });
  }

  // about photos: gentle autoplay
  const abr = document.getElementById('abr');
  const canPin = !reduce && window.gsap && window.ScrollTrigger;
  if (abr && !reduce && !canPin) setInterval(() => { const max = abr.scrollWidth - abr.clientWidth; if (max <= 0) return; abr.scrollTo({left: abr.scrollLeft >= max - 4 ? 0 : abr.scrollLeft + abr.children[0].clientWidth + 18, behavior: 'smooth'}); }, 3000);

  // count-up on the stats strip
  document.querySelectorAll('.stats b').forEach(b => {
    const m = b.textContent.match(/^(\d+)(.*)$/); if (!m || reduce || !('IntersectionObserver' in window)) return;
    const end = +m[1], rest = m[2];
    const o = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; o.disconnect(); const t0 = performance.now();
      const f = t => { const k = Math.min(1, (t - t0) / 1400); b.textContent = Math.max(1, Math.round(end * (1 - (1 - k) ** 3))) + rest; if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); });
    o.observe(b);
  });

  // destinations: side columns drift in opposite directions while you scroll past (scrubbed)
  if (!reduce && window.gsap && window.ScrollTrigger && document.getElementById('dx-l')) {
    gsap.registerPlugin(ScrollTrigger);
    const mm = gsap.matchMedia();
    false && mm.add('(min-width: 901px)', () => {  // 21 Dec: replaced by always-flowing columns
      const st = {trigger: '#destinations', start: 'top 85%', end: 'bottom top', scrub: 1};
      gsap.fromTo('#dx-l', {y: 120}, {y: -260, ease: 'none', scrollTrigger: st});
      gsap.fromTo('#dx-r', {y: -160}, {y: 220, ease: 'none', scrollTrigger: {...st}});
    });
  }

  // scroll snappers: a section stays pinned while the scroll plays its motion, then the page carries on.
  // Sideways galleries move sideways only (no up/down drift); a sideways swipe on them also moves them.
  if (canPin) {
    gsap.registerPlugin(ScrollTrigger);
    const hdr = () => (document.querySelector('.top') || {offsetHeight: 0}).offsetHeight;
    const settle = sec => sec.querySelectorAll('[data-a]').forEach(el => { el.classList.add('in'); el.style.transitionDelay = '0ms'; });
    const pinned = [];
    const order = el => [...document.querySelectorAll('section')].indexOf(el.closest('section') || el);
    const mm = gsap.matchMedia();
    // 1) sideways photo rails: homepage "Your partner for global education", About "Life at UniSmart"
    const rail = sec => {
      const sc = document.getElementById(sec.dataset.pin); if (!sc) return;
      settle(sec);
      const items = [...sc.children];
      const dist = () => Math.max(0, sc.scrollWidth - sc.clientWidth);
      if (dist() < 40) return;
      sc.classList.add('pinned-rail'); sc.scrollLeft = 0; sec._unrail = () => sc.classList.remove('pinned-rail');
      pinned.push(sec);
      gsap.to(items, {x: () => -dist(), ease: 'none', scrollTrigger: {trigger: sec, start: () => 'top top+=' + hdr(), end: () => '+=' + Math.max(innerHeight * .8, dist() * 1.15), pin: true, refreshPriority: -order(sec), scrub: .6, invalidateOnRefresh: true, anticipatePin: 1,
        snap: items.length > 1 ? {snapTo: 1 / (items.length - 1), duration: {min: .2, max: .5}, ease: 'power1.inOut', delay: .05} : false}});
    };
    mm.add('(min-width: 901px)', () => { document.querySelectorAll('[data-pin]').forEach(rail); return () => document.querySelectorAll('[data-pin]').forEach(s => s._unrail && s._unrail()); });
    // 2) 4 steps: cards slide up and stack, one per scroll
    const st = document.getElementById('journey'), cardsBox = st && st.querySelector('.stk-cards');
    if (cardsBox) mm.add('(min-width: 901px)', () => {  // phones use CSS sticky stacking instead (21 Dec)
      const phone = false;
      const cards = [...cardsBox.children];
      settle(st); st.classList.add('stk-pinned'); pinned.push(st);
      const size = () => { cardsBox.style.height = Math.max(...cards.map(c => c.offsetHeight)) + 'px'; };
      size(); addEventListener('resize', size);
      const tl = gsap.timeline({scrollTrigger: {trigger: st, start: () => 'top top+=' + hdr(), end: () => '+=' + innerHeight * (phone ? .45 : .75) * (cards.length - 1), pin: true, refreshPriority: -order(st), scrub: .6, invalidateOnRefresh: true, anticipatePin: 1,
        snap: {snapTo: 1 / (cards.length - 1), duration: {min: .2, max: .5}, ease: 'power1.inOut', delay: .05}}});
      cards.forEach((c, i) => { if (!i) return;
        tl.fromTo(c, {yPercent: 115, opacity: 0}, {yPercent: 0, opacity: 1, ease: 'power2.out', duration: 1}, i - 1)
          .to(cards[i - 1], {scale: .94, opacity: .45, duration: 1}, i - 1); });
      return () => { st.classList.remove('stk-pinned'); cardsBox.style.height = ''; };
    });
    // 3) card groups: next-step cards on every inner page, Inside UniSmart gallery
    document.querySelectorAll('[data-cards]').forEach(sec => {
      const box = document.getElementById(sec.dataset.cards); if (!box) return;
      const items = [...box.children];
      mm.add('(min-width: 901px) and (min-height: 640px)', () => {
        if (sec.offsetHeight > innerHeight - hdr()) return;
        settle(sec); pinned.push(sec);
        gsap.fromTo(items, {x: () => innerWidth * .35, opacity: 0, scale: .92}, {x: 0, opacity: 1, scale: 1, ease: 'power2.out', stagger: .25,
          scrollTrigger: {trigger: sec, start: () => 'top top+=' + hdr(), end: () => '+=' + innerHeight * .9, pin: true, refreshPriority: -order(sec), scrub: .6, invalidateOnRefresh: true, anticipatePin: 1}});
      });
      mm.add('(max-width: 900px)', () => {
        if (sec.dataset.cards !== 'nx') return;
        // phone: the next-step cards become a sideways rail, pinned like the photo rails
        box.classList.add('nx-rail');
        return () => box.classList.remove('nx-rail');
      });
    });
    // sideways swipe on a pinned sideways section scrolls the page, so the swipe drives the motion in its own direction
    let sx = 0, sy = 0, sideways = null;
    addEventListener('touchstart', e => { const t = e.touches[0]; sx = t.clientX; sy = t.clientY; sideways = null; }, {passive: true});
    addEventListener('touchmove', e => {
      const sec = e.target.closest && e.target.closest('[data-pin]'); if (!sec || !sec.querySelector('.pinned-rail')) return;
      const t = e.touches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (sideways === null && Math.abs(dx) + Math.abs(dy) > 8) sideways = Math.abs(dx) > Math.abs(dy);
      if (!sideways) return;
      e.preventDefault(); scrollBy(0, -dx * 1.4); sx = t.clientX; sy = t.clientY;
    }, {passive: false});
    ScrollTrigger.sort(); ScrollTrigger.refresh();
    addEventListener('load', () => { ScrollTrigger.sort(); ScrollTrigger.refresh(); });
  }

  // rotating help toast, bottom left (close hides it for this visit)
  const toast = document.getElementById('toast');
  if (toast) {
    const msgs = [
      ['Find the right country and course for your marks and budget', 'Talk to a counsellor', toast.querySelector('#toast-a').href],
      ['See which documents your university route still needs', 'Check my profile', 'profile-check.html'],
      ['Planning an education loan? Get your file ready early', 'Read the loan guide', 'loans.html'],
    ];
    let i = 0, off = false; try { off = sessionStorage.getItem('us-toast') === 'off'; } catch (e) {}
    const show = () => { if (off) return; const [t, l, h] = msgs[i++ % msgs.length]; toast.querySelector('#toast-t').textContent = t; const a = toast.querySelector('#toast-a'); a.textContent = l; a.href = h; toast.hidden = false; toast.style.animation = 'none'; void toast.offsetWidth; toast.style.animation = ''; };
    const nav = document.getElementById('nav'), menuOpen = () => nav && nav.classList.contains('open');
    let tt;
    if (small) {
      try { if (sessionStorage.getItem('us-toast-seen')) off = true; } catch (e) {}
      tt = setTimeout(() => { if (menuOpen()) return; show(); try { sessionStorage.setItem('us-toast-seen', '1'); } catch (e) {} setTimeout(() => { toast.hidden = true; }, 8000); }, 25000);
    } else tt = setTimeout(() => { show(); const iv = setInterval(() => { if (off) clearInterval(iv); else if (!menuOpen()) show(); }, 9000); }, 5000);
    if (nav) new MutationObserver(() => { if (menuOpen()) toast.hidden = true; }).observe(nav, {attributes: true, attributeFilter: ['class']});
    toast.querySelector('.toast-x').addEventListener('click', () => { off = true; toast.hidden = true; clearTimeout(tt); try { sessionStorage.setItem('us-toast', 'off'); } catch (e) {} });
  }
}

/* v5.6 header share fan-out: hover on laptop, tap on phone */
(function(){document.querySelectorAll('.top .cn').forEach(function(c){var b=c.querySelector('.cb');
function set(on){c.classList.toggle('on',on);b.setAttribute('aria-expanded',on?'true':'false')}
var hov=matchMedia('(hover:hover)').matches;
if(hov){c.addEventListener('mouseenter',function(){set(true)});c.addEventListener('mouseleave',function(){set(false)})}
b.addEventListener('click',function(e){e.stopPropagation();set(!c.classList.contains('on'))});
document.addEventListener('click',function(e){if(!c.contains(e.target))set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false)})})})();
/* v5.9 destinations: auto-gliding flag rows on phones (top row right-to-left, bottom left-to-right); 21 Dec: the row under the finger stops, the other keeps flowing */
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||!matchMedia('(max-width: 900px)').matches)return;
['dx-l','dx-r'].forEach(function(id){var c=document.getElementById(id);if(!c)return;var t=document.createElement('div');t.className='dx-track';
[].slice.call(c.children).forEach(function(a){t.appendChild(a)});
[].slice.call(t.children).forEach(function(a){var k=a.cloneNode(true);k.setAttribute('aria-hidden','true');k.tabIndex=-1;t.appendChild(k)});
c.appendChild(t);c.classList.add('dx-auto')})})();

/* 21 Dec: phone WhatsApp button smaller, hidden over the footer so it never covers contact details */
(function(){var w=document.querySelector('.wa-float'),f=document.querySelector('footer');if(!w||!f||!('IntersectionObserver' in window))return;
new IntersectionObserver(function(es){w.classList.toggle('wa-off',es[0].isIntersecting)},{threshold:0}).observe(f)})();

/* 21 Dec v2: flag rows are moved by JS. A row stays still the whole time a finger is on it and can be swiped by hand; the other row keeps flowing */
(function(){if(!matchMedia('(max-width: 900px)').matches)return;
var rows=[];['dx-l','dx-r'].forEach(function(id,k){var c=document.getElementById(id);if(!c||!c.classList.contains('dx-auto'))return;var t=c.querySelector('.dx-track');if(!t)return;
 var r={c:c,t:t,x:0,dir:k?1:-1,hold:false,lx:0,ly:0,side:null};rows.push(r);c.classList.add('dx-js');
 c.addEventListener('touchstart',function(e){r.hold=true;r.lx=e.touches[0].clientX;r.ly=e.touches[0].clientY;r.side=null},{passive:true});
 c.addEventListener('touchmove',function(e){var p=e.touches[0],dx=p.clientX-r.lx,dy=p.clientY-r.ly;
  if(r.side===null&&Math.abs(dx)+Math.abs(dy)>6)r.side=Math.abs(dx)>Math.abs(dy);
  if(r.side){if(e.cancelable)e.preventDefault();r.x+=dx;r.lx=p.clientX;r.ly=p.clientY}},{passive:false});
 var off=function(e){if(e.touches&&e.touches.length)return;r.hold=false};c.addEventListener('touchend',off);c.addEventListener('touchcancel',off)});
if(!rows.length)return;var prev=null;
function loop(ts){var dt=prev===null?0:Math.min(.05,(ts-prev)/1000);prev=ts;
 rows.forEach(function(r){var half=r.t.scrollWidth/2;if(!half)return;if(!r.hold)r.x+=r.dir*half/26*dt;
  r.x=((r.x%half)+half)%half-half;r.t.style.transform='translate3d('+r.x+'px,0,0)'});requestAnimationFrame(loop)}
requestAnimationFrame(loop)})();

/* 21 Dec: desktop flag columns flow on their own (left up, right down); the column under the mouse stops */
(function(){if(!matchMedia('(min-width: 901px)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var cols=[];['dx-l','dx-r'].forEach(function(id,k){var c=document.getElementById(id);if(!c)return;var t=document.createElement('div');t.className='dx-vtrack';
 [].slice.call(c.children).forEach(function(a){t.appendChild(a)});[].slice.call(t.children).forEach(function(a){var x=a.cloneNode(true);x.setAttribute('aria-hidden','true');x.tabIndex=-1;t.appendChild(x)});
 c.appendChild(t);var r={t:t,y:0,dir:k?1:-1,hold:false};cols.push(r);
 c.addEventListener('mouseenter',function(){r.hold=true});c.addEventListener('mouseleave',function(){r.hold=false})});
if(!cols.length)return;var prev=null;
function loop(ts){var dt=prev===null?0:Math.min(.05,(ts-prev)/1000);prev=ts;
 cols.forEach(function(r){var half=(r.t.scrollHeight+20)/2;if(half<10)return;if(!r.hold)r.y+=r.dir*half/30*dt;r.y=((r.y%half)+half)%half-half;r.t.style.transform='translate3d(0,'+r.y+'px,0)'});
 requestAnimationFrame(loop)}requestAnimationFrame(loop)})();
/* 21 Dec: office map pins open the matching office */
(function(){document.querySelectorAll('.br-map .pin').forEach(function(p){var go=function(){var a=document.querySelector('.ofc a[data-b="'+p.dataset.go+'"]');if(!a)return;var y=a.getBoundingClientRect().top+window.scrollY-(window.innerHeight-a.offsetHeight)/2;if(window.usLenis)window.usLenis.scrollTo(y,{duration:1.1});else window.scrollTo({top:y,behavior:'smooth'});document.querySelectorAll('.ofc a.hit').forEach(function(o){o.classList.remove('hit')});void a.offsetWidth;a.classList.add('hit');clearTimeout(a._ht);a._ht=setTimeout(function(){a.classList.remove('hit')},3200)};
 p.addEventListener('click',go);p.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})})})();

/* 22 Dec 2026: BKC "Call" buttons (data-callpick) open a choice: BKC office or Bhavika (admissions). Footer shows both lines. */
(function(){
var css='.fc-l{display:block;font-size:11.5px;opacity:.7;line-height:1.2}.cs-bg{position:fixed;inset:0;background:rgba(20,10,14,.45);z-index:9998}.cs{position:fixed;left:50%;bottom:0;transform:translateX(-50%);width:100%;max-width:440px;z-index:9999;background:#fff;border-radius:22px 22px 0 0;padding:10px 18px 24px;box-shadow:0 -10px 30px rgba(0,0,0,.15);font-family:Poppins,sans-serif;box-sizing:border-box}@media(min-width:700px){.cs{bottom:50%;transform:translate(-50%,50%);border-radius:22px}}.cs .gr{width:42px;height:5px;border-radius:3px;background:#e6dadd;margin:0 auto 14px}.cs h4{margin:0 0 4px;font-size:18px;color:#1c1416}.cs p{margin:0 0 14px;font-size:13px;color:#75666b}.cs a{display:flex;align-items:center;gap:14px;padding:14px;border:1.5px solid #efe3e6;border-radius:16px;margin-bottom:10px;text-decoration:none;color:#1c1416}.cs a:hover{border-color:#AC070D}.cs a i{flex:none;width:44px;height:44px;border-radius:50%;background:#AC070D;display:grid;place-items:center}.cs a b{display:block;font-size:15.5px}.cs a small{display:block;font-size:13px;color:#75666b}.cs a em{margin-left:auto;font-style:normal;color:#AC070D;font-weight:600;font-size:14px}.cs button{all:unset;display:block;width:100%;text-align:center;margin-top:6px;font-size:14px;color:#75666b;cursor:pointer;padding:6px 0}';
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
var ph='<svg width="20" height="20" viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>';
var L=[['BKC office','+91 98191 07882','+919819107882'],['Bhavika (admissions)','+91 81087 72314','+918108772314']];
function close(){var a=document.querySelector('.cs'),b=document.querySelector('.cs-bg');a&&a.remove();b&&b.remove();document.removeEventListener('keydown',esc)}
function esc(e){if(e.key==='Escape')close()}
function open(){close();var bg=document.createElement('div');bg.className='cs-bg';bg.onclick=close;
 var s=document.createElement('div');s.className='cs';s.setAttribute('role','dialog');s.setAttribute('aria-label','Who would you like to call?');
 s.innerHTML='<div class="gr"></div><h4>Who would you like to call?</h4><p>Both numbers reach the UniSmart team.</p>'+L.map(function(x){return '<a href="tel:'+x[2]+'"><i>'+ph+'</i><span><b>'+x[0]+'</b><small>'+x[1]+'</small></span><em>Call</em></a>'}).join('')+'<button type="button">Cancel</button>';
 s.querySelector('button').onclick=close;s.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setTimeout(close,300)})});
 document.body.appendChild(bg);document.body.appendChild(s);s.querySelector('a').focus();document.addEventListener('keydown',esc)}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-callpick]');if(!a)return;e.preventDefault();e.stopPropagation();open()},true);
})();
