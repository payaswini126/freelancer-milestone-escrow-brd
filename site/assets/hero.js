// KeptWord hero: ₹ coins drift between client and freelancer. Move to scatter, drag to fling, scroll to lock them in escrow.
(() => {
  const c = document.getElementById('vault'); if (!c) return;
  const ctx = c.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hudXY = document.getElementById('hud-xy'), hudLock = document.getElementById('hud-lock');
  let W = 0, H = 0, dpr = 1, coins = [], mouse = { x: -999, y: -999, vx: 0, vy: 0, down: false }, lock = 0, running = true;
  const COLORS = ['#F9D65C', '#DFFF3A', '#F7A8D8', '#BDEFD5', '#F6F5F1'];
  function size() {
    const r = c.getBoundingClientRect(); dpr = Math.min(devicePixelRatio || 1, 2);
    W = r.width; H = r.height; c.width = W * dpr; c.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const n = Math.round(Math.min(70, Math.max(26, W * H / 16000)));
    coins = Array.from({ length: n }, (_, i) => ({
      x: Math.random() * W, y: Math.random() * H, vx: 0, vy: 0, r: 9 + Math.random() * 12,
      a: Math.random() * 6.28, spin: (Math.random() - .5) * .04, col: COLORS[i % COLORS.length], side: i % 2, ph: Math.random() * 6.28,
    }));
  }
  const vault = () => { const r = Math.min(W, H) * .14; return W < 700 ? { x: W * .5, y: H - r * 1.25 - 96, r } : { x: W * .72, y: H * .55, r }; };
  function anchors() { return W < 700 ? [{ x: W * .2, y: H - 150 }, { x: W * .8, y: H - 170 }] : [{ x: W * .66, y: H * .25 }, { x: W * .9, y: H * .8 }]; }
  function step(t) {
    const v = vault(), A = anchors();
    for (const k of coins) {
      const home = A[k.side];
      const amp = W < 700 ? .06 : .2, ox = home.x + Math.cos(t / 1400 + k.ph) * W * (W < 700 ? .16 : .13), oy = home.y + Math.sin(t / 1700 + k.ph) * H * amp;
      // target blends from "loose between the two sides" to "locked in the vault ring" as you scroll
      const ang = k.ph + t / 2600, tx = v.x + Math.cos(ang) * v.r * (.55 + (k.r % 5) / 10), ty = v.y + Math.sin(ang) * v.r * (.55 + (k.r % 5) / 10);
      const gx = ox + (tx - ox) * lock, gy = oy + (ty - oy) * lock;
      k.vx += (gx - k.x) * .0016; k.vy += (gy - k.y) * .0016;
      const dx = k.x - mouse.x, dy = k.y - mouse.y, d2 = dx * dx + dy * dy;
      if (d2 < 16000) {
        const d = Math.sqrt(d2) || 1, f = (1 - d / 126) * (mouse.down ? .2 : 1.1) * (1 - lock * .6);
        k.vx += dx / d * f; k.vy += dy / d * f;
        if (mouse.down) { k.vx += mouse.vx * .05; k.vy += mouse.vy * .05; }
      }
      k.vx *= .93; k.vy *= .93; k.x += k.vx; k.y += k.vy; k.a += k.spin + k.vx * .01;
    }
  }
  function draw() {
    ctx.clearRect(0, 0, W, H);
    const v = vault();
    // vault ring
    ctx.save(); ctx.translate(v.x, v.y);
    ctx.lineWidth = 3; ctx.strokeStyle = '#15131F';
    ctx.setLineDash([10, 10]); ctx.lineDashOffset = -performance.now() / 60 * (reduce ? 0 : 1);
    ctx.beginPath(); ctx.arc(0, 0, v.r * 1.25, 0, 6.283); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = lock > .5 ? '#DFFF3A' : '#F6F5F1'; ctx.beginPath(); ctx.arc(0, 0, v.r * .9, 0, 6.283); ctx.fill(); ctx.stroke();
    // padlock
    ctx.fillStyle = '#15131F'; const s = v.r * .32;
    ctx.beginPath(); ctx.roundRect(-s, -s * .2, s * 2, s * 1.5, s * .3); ctx.fill();
    const lift = (1 - lock) * s * .55; // shackle drops shut as the coins lock in
    ctx.lineWidth = s * .28; ctx.strokeStyle = '#15131F'; ctx.beginPath(); ctx.arc(0, -s * .2 - lift, s * .62, Math.PI, 0, false); ctx.stroke();
    ctx.restore();
    for (const k of coins) {
      ctx.save(); ctx.translate(k.x, k.y); ctx.rotate(k.a);
      ctx.fillStyle = k.col; ctx.strokeStyle = '#15131F'; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.ellipse(0, 0, k.r * Math.abs(Math.cos(k.a * .7)) + k.r * .25, k.r, 0, 0, 6.283); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#15131F'; ctx.font = `700 ${k.r}px Space Grotesk, sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('₹', 0, 1); ctx.restore();
    }
  }
  function loop(t) { if (running) { step(t); draw(); } requestAnimationFrame(loop); }
  function onScroll() {
    const r = c.getBoundingClientRect();
    lock = Math.max(0, Math.min(1, -r.top / (r.height * .55)));
    if (hudLock) hudLock.textContent = `ESCROW LOCK ${String(Math.round(lock * 100)).padStart(3, '0')}%`;
  }
  c.addEventListener('pointermove', e => {
    const r = c.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
    mouse.vx = x - mouse.x; mouse.vy = y - mouse.y; mouse.x = x; mouse.y = y;
    if (hudXY) hudXY.textContent = `X ${String(Math.round(x)).padStart(4, '0')} · Y ${String(Math.round(y)).padStart(4, '0')}`;
  });
  c.addEventListener('pointerdown', () => { mouse.down = true; });
  addEventListener('pointerup', () => { mouse.down = false; });
  c.addEventListener('pointerleave', () => { mouse.x = mouse.y = -999; });
  addEventListener('resize', size); addEventListener('scroll', onScroll, { passive: true });
  new IntersectionObserver(([e]) => { running = e.isIntersecting; }).observe(c);
  size(); onScroll();
  if (reduce) { for (let i = 0; i < 300; i++) step(i * 16); draw(); } else requestAnimationFrame(loop);
})();
