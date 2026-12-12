{
  // mobile menu
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', e => {
      if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }
  // dropdowns: tap to open on phones, click or keyboard on desktop
  const dds = [...document.querySelectorAll('.dd')];
  dds.forEach(dd => {
    const b = dd.querySelector('.dd-btn');
    b.addEventListener('click', e => {
      e.stopPropagation();
      const open = !dd.classList.contains('open');
      dds.forEach(o => { o.classList.remove('open'); o.querySelector('.dd-btn').setAttribute('aria-expanded', 'false'); });
      if (open) { dd.classList.add('open'); b.setAttribute('aria-expanded', 'true'); }
    });
  });
  document.addEventListener('click', e => { if (!e.target.closest('.dd')) dds.forEach(o => o.classList.remove('open')); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') dds.forEach(o => o.classList.remove('open')); });
  // footer year
  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // sticky header shadow
  const top = document.querySelector('.top');
  const onScroll = () => top && top.classList.toggle('scrolled', window.scrollY > 8);
  window.addEventListener('scroll', onScroll, {passive: true}); onScroll();
  // reveal on scroll (content stays visible if anything fails)
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const els = document.querySelectorAll('main .band .head, main .card, main .dcard, main .ticket, main .route li, main .counters div, main .faq');
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), {rootMargin: '0px 0px -8% 0px'});
    els.forEach((el, i) => { if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('rv'); el.style.transitionDelay = (i % 4) * 70 + 'ms'; io.observe(el); } });
  }
  // count-up numbers
  document.querySelectorAll('.counters b').forEach(b => {
    const m = b.textContent.match(/^(\d+)(.*)$/); if (!m || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const end = +m[1], rest = m[2]; let started = false;
    const go = () => { if (started) return; started = true; const t0 = performance.now();
      const f = t => { const k = Math.min(1, (t - t0) / 1200); b.textContent = Math.round(end * (1 - (1 - k) ** 3)) + rest; if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
    if ('IntersectionObserver' in window) { const o = new IntersectionObserver(es => { if (es[0].isIntersecting) { go(); o.disconnect(); } }); o.observe(b); } 
  });
  // rail arrows
  document.querySelectorAll('[data-rail]').forEach(n => {
    const r = document.getElementById(n.dataset.rail); if (!r) return;
    n.querySelectorAll('button').forEach(btn => btn.addEventListener('click', () => r.scrollBy({left: (btn.dataset.d === 'p' ? -1 : 1) * r.clientWidth * 0.8, behavior: 'smooth'})));
  });
}
