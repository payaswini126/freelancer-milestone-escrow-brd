// KeptWord showcase interactions: Lenis, reveals, count-ups, nav, toggles, filters.
(() => {
  document.documentElement.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && window.Lenis) {
    const lenis = new Lenis({ duration: 1.1, easing: t => 1 - Math.pow(1 - t, 4) });
    const raf = t => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf);
    document.querySelectorAll('a[href^="#"], a[href^="/#"]').forEach(a => a.addEventListener('click', e => {
      const id = a.getAttribute('href').replace('/', ''); const el = document.querySelector(id);
      if (el && location.pathname === '/') { e.preventDefault(); lenis.scrollTo(el, { offset: -80 }); }
    }));
  }
  const nav = document.querySelector('.nav');
  const onS = () => nav && nav.classList.toggle('small', scrollY > 60); addEventListener('scroll', onS, { passive: true }); onS();

  // reveal + count-up + bars
  const fmt = (n, el) => { const d = +(el.dataset.dec || 0); const v = n.toFixed(d); return (el.dataset.pre || '') + (el.dataset.inr ? Number(v).toLocaleString('en-IN') : v) + (el.dataset.suf || ''); };
  const count = el => {
    const to = +el.dataset.count; if (reduce) { el.textContent = fmt(to, el); return; }
    const t0 = performance.now(); const tick = t => { const p = Math.min(1, (t - t0) / 1300); el.textContent = fmt(to * (1 - Math.pow(1 - p, 3)), el); if (p < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  };
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; const el = e.target; el.classList.add('in');
    el.querySelectorAll('[data-count]').forEach(count);
    el.querySelectorAll('[data-v]').forEach(b => b.style.setProperty('--v', b.dataset.v));
    io.unobserve(el);
  }), { threshold: .15 });
  document.querySelectorAll('.rv').forEach((el, i) => { el.style.transitionDelay = `${(i % 4) * 70}ms`; io.observe(el); });

  // pill toggles (sliding indicator); optional view transition
  const vt = fn => (!reduce && document.startViewTransition) ? document.startViewTransition(fn) : fn();
  document.querySelectorAll('.toggle').forEach(tg => {
    const ind = tg.querySelector('.ind'), bs = [...tg.querySelectorAll('button')];
    const place = b => { ind.style.width = b.offsetWidth + 'px'; ind.style.transform = `translateX(${b.offsetLeft - 4}px)`; };
    bs.forEach(b => b.addEventListener('click', () => {
      bs.forEach(x => x.setAttribute('aria-pressed', x === b)); place(b);
      const target = tg.dataset.target, val = b.dataset.val;
      vt(() => document.querySelectorAll(`[data-group="${target}"]`).forEach(p => { p.hidden = p.dataset.val !== val; }));
    }));
    requestAnimationFrame(() => place(bs.find(b => b.getAttribute('aria-pressed') === 'true') || bs[0]));
    addEventListener('resize', () => place(bs.find(b => b.getAttribute('aria-pressed') === 'true') || bs[0]));
  });
  // chart series toggle restarts bars
  document.querySelectorAll('[data-group="adv"]').forEach(p => new MutationObserver(() => {
    if (!p.hidden) p.querySelectorAll('[data-v]').forEach(b => { b.style.setProperty('--v', 0); requestAnimationFrame(() => requestAnimationFrame(() => b.style.setProperty('--v', b.dataset.v))); });
  }).observe(p, { attributes: true, attributeFilter: ['hidden'] }));

  // requirement filters
  const chips = [...document.querySelectorAll('.chip[data-f]')];
  const reqs = [...document.querySelectorAll('.req')];
  const out = document.getElementById('req-count');
  chips.forEach(ch => ch.addEventListener('click', () => {
    const grp = ch.dataset.g; chips.filter(c => c.dataset.g === grp).forEach(c => c.setAttribute('aria-pressed', c === ch));
    const area = chips.find(c => c.dataset.g === 'area' && c.getAttribute('aria-pressed') === 'true')?.dataset.f || 'all';
    const pr = chips.find(c => c.dataset.g === 'pr' && c.getAttribute('aria-pressed') === 'true')?.dataset.f || 'all';
    let n = 0; vt(() => reqs.forEach(r => { const ok = (area === 'all' || r.dataset.area === area) && (pr === 'all' || r.dataset.pr === pr); r.hidden = !ok; n += ok; }));
    if (out) setTimeout(() => out.textContent = `${reqs.filter(r => !r.hidden).length} requirements shown`, 30);
  }));

  // RTM search
  const q = document.getElementById('rtm-q');
  if (q) q.addEventListener('input', () => { const v = q.value.toLowerCase().trim(); document.querySelectorAll('#rtm tbody tr').forEach(tr => { tr.hidden = v && !tr.textContent.toLowerCase().includes(v); }); });

  // magnetic buttons
  if (!reduce && matchMedia('(pointer:fine)').matches) document.querySelectorAll('.btn,.cta').forEach(b => {
    b.addEventListener('pointermove', e => { const r = b.getBoundingClientRect(); b.style.translate = `${(e.clientX - r.left - r.width / 2) * .15}px ${(e.clientY - r.top - r.height / 2) * .25}px`; });
    b.addEventListener('pointerleave', () => { b.style.translate = ''; });
  });
  // Motion (CDN) stagger on hero words, if loaded
  if (!reduce && window.Motion) {
    const { animate, stagger } = Motion; animate('.hero h1 .w', { opacity: [0, 1], y: [40, 0], filter: ['blur(10px)', 'blur(0px)'] }, { delay: stagger(.08), duration: .9, easing: [.22, 1, .36, 1] });
  }
})();
