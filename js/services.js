/* Servicios: paneles «Lo que construyo» (se abren solos, al pasar el ratón o al pulsar, y se inclinan)
   y «Cómo trabajamos» (cuatro pasos, cada uno con una demo que se puede tocar). Estilos: svviz.py. */
import { tx } from './i18n.js?v=e3975f52';

const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine = window.matchMedia && window.matchMedia('(hover: hover)').matches;

function initShowcase() {
  const sc = document.querySelector('.sv-sc');
  if (!sc) return;
  const ps = Array.from(sc.querySelectorAll('.sv-pn'));
  let cur = 0, t = null, held = false;
  const set = function (k) {
    cur = k;
    ps.forEach(function (p, j) {
      p.classList.toggle('sv-on', j === k);
      const b = p.querySelector('.sv-cl');
      if (b) b.setAttribute('aria-expanded', j === k ? 'true' : 'false');
    });
  };
  const arm = function () {
    clearInterval(t);
    if (reduce) return;
    t = setInterval(function () { if (!held) set((cur + 1) % ps.length); }, 5400);
  };
  ps.forEach(function (p, k) {
    if (fine) p.addEventListener('pointerenter', function () { held = true; set(k); });
    p.addEventListener('click', function (e) { if (e.target.closest('a')) return; held = true; set(k); });
    p.addEventListener('focusin', function () { held = true; set(k); });
    const v = p.querySelector('.sv-vis'), tl = p.querySelector('.sv-tl3');
    if (fine && v && tl) {
      v.addEventListener('pointermove', function (e) {
        const r = v.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        tl.style.setProperty('--ry', (x * 8) + 'deg');
        tl.style.setProperty('--rx', (-y * 6) + 'deg');
      });
      v.addEventListener('pointerleave', function () { tl.style.setProperty('--ry', '0deg'); tl.style.setProperty('--rx', '0deg'); });
    }
  });
  sc.addEventListener('pointerleave', function () { held = false; arm(); });
  // solo gira mientras está a la vista
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (en) { held = !en[0].isIntersecting; }, { threshold: 0.25 }).observe(sc);
  }
  arm();
}

function initHow() {
  const hw = document.querySelector('.sv-hw');
  if (!hw) return;
  const rs = Array.from(hw.querySelectorAll('.sv-rs')), dm = Array.from(hw.querySelectorAll('.sv-dmx')), ii = Array.from(hw.querySelectorAll('.sv-ii'));
  const MS = 8000;
  let k = 0, t = null, hover = false, off = reduce, visible = true;

  // 1 · conversación
  const ch = hw.querySelector('.sv-ch');
  const bub = function (c, x) {
    const d = document.createElement('div');
    d.className = 'sv-bbl sv-' + c;
    d.innerHTML = x;
    ch.appendChild(d);
    while (ch.children.length > 4) ch.removeChild(ch.firstChild);
    return d;
  };
  const esc = function (s) { return s.replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; }); };
  const rChat = function () { ch.innerHTML = ''; bub('me', esc(tx('sv_c0'))); };
  hw.querySelectorAll('[data-q]').forEach(function (b) {
    b.addEventListener('click', function () {
      const q = +b.dataset.q;
      bub('cl', esc(b.textContent));
      const ty = bub('ty', '<u></u><u></u><u></u>');
      setTimeout(function () { ty.remove(); bub('me', esc(tx('sv_r' + (q + 1)))); }, 900);
    });
  });

  // 2 · presupuesto
  const qi = Array.from(hw.querySelectorAll('.sv-qi')), stamp = hw.querySelector('.sv-stamp');
  qi.forEach(function (b) { b.addEventListener('click', function () { b.classList.toggle('sv-ck'); }); });
  hw.querySelector('.sv-acc').addEventListener('click', function () { stamp.classList.remove('sv-on'); void stamp.offsetWidth; stamp.classList.add('sv-on'); });
  const rQ = function () { qi.forEach(function (b, j) { b.classList.toggle('sv-ck', j < 4); }); stamp.classList.remove('sv-on'); };

  // 3 · desarrollo
  const bw = hw.querySelector('.sv-bw'), bh = hw.querySelector('.sv-bt h4'), bim = hw.querySelector('.sv-bim'), tag = hw.querySelector('.sv-tag'), ver = hw.querySelector('.sv-ver');
  const COL = ['#2457E6', '#E4572E', '#1FA45A', '#7B3FE4'];
  const TIT = ['sv_bh1', 'sv_bh2', 'sv_bh3'];
  const IM = ['linear-gradient(135deg,var(--ac),#8DD4FF)', 'linear-gradient(160deg,#0B1F3A,var(--ac))', 'radial-gradient(circle at 30% 30%,#FFD36B,var(--ac))'];
  let ci = 0, ti = 0, mi = 0, vn = 1;
  const ap = function () {
    bw.style.setProperty('--ac', COL[ci % 4]);
    bh.textContent = tx(TIT[ti % 3]);
    bim.style.background = IM[mi % 3];
    ver.textContent = tx('sv_ver') + ' ' + vn;
  };
  hw.querySelectorAll('[data-c]').forEach(function (b) {
    b.addEventListener('click', function () {
      const c = +b.dataset.c;
      if (c === 0) ci++;
      if (c === 1) ti++;
      if (c === 2) mi++;
      vn++;
      ap();
      tag.classList.remove('sv-on'); void tag.offsetWidth; tag.classList.add('sv-on');
    });
  });
  const rB = function () { ci = ti = mi = 0; vn = 1; ap(); tag.classList.remove('sv-on'); };

  // 4 · entrega
  const lns = Array.from(hw.querySelectorAll('.sv-ln')), gl = hw.querySelector('.sv-gl'), pub = hw.querySelector('.sv-pub');
  let pt = [];
  const rL = function () {
    pt.forEach(clearTimeout); pt = [];
    lns.forEach(function (l) { l.className = 'sv-ln'; });
    gl.classList.remove('sv-on');
    pub.disabled = false;
    pub.textContent = tx('sv_pub');
  };
  pub.addEventListener('click', function () {
    rL();
    pub.disabled = true;
    lns.forEach(function (l, j) {
      pt.push(setTimeout(function () { l.classList.add('sv-run'); }, j * 850));
      pt.push(setTimeout(function () { l.classList.remove('sv-run'); l.classList.add('sv-done'); }, j * 850 + 750));
    });
    pt.push(setTimeout(function () { gl.classList.add('sv-on'); pub.disabled = false; pub.textContent = tx('sv_rep'); }, lns.length * 850 + 100));
  });

  const R = [rChat, rQ, rB, rL];
  const arm = function () {
    clearInterval(t);
    if (off) return;
    t = setInterval(function () { if (!hover && visible) go((k + 1) % 4); }, MS);
  };
  const ring = function () {
    rs.forEach(function (r, j) {
      const g = r.querySelector('.sv-rg');
      g.style.animation = 'none';
      g.style.opacity = 0;
      if (j === k && !off) {
        void g.getBoundingClientRect();
        g.style.opacity = 1;
        g.style.animation = 'svringp ' + MS + 'ms linear forwards';
        g.style.animationPlayState = hover ? 'paused' : 'running';
      }
    });
  };
  const go = function (n) {
    k = n;
    hw.dataset.a = k;
    rs.forEach(function (r, j) {
      r.classList.toggle('sv-act', j === k);
      r.classList.toggle('sv-done', j < k);
      r.setAttribute('aria-selected', j === k ? 'true' : 'false');
    });
    dm.forEach(function (d, j) { d.classList.toggle('sv-on', j === k); });
    ii.forEach(function (d, j) { d.classList.remove('sv-on'); if (j === k) { void d.offsetWidth; d.classList.add('sv-on'); } });
    R[k]();
    ring();
    arm();
  };
  rs.forEach(function (r, j) { r.addEventListener('click', function () { go(j); }); });
  hw.querySelector('.sv-pv').addEventListener('click', function () { go((k + 3) % 4); });
  hw.querySelector('.sv-nx').addEventListener('click', function () { go((k + 1) % 4); });
  const pp = hw.querySelector('.sv-pp');
  pp.classList.toggle('sv-off', off);
  pp.addEventListener('click', function () { off = !off; pp.classList.toggle('sv-off', off); arm(); ring(); });
  const stg = hw.querySelector('.sv-stg');
  stg.addEventListener('pointerenter', function () { hover = true; ring(); });
  stg.addEventListener('pointerleave', function () { hover = false; arm(); ring(); });
  stg.addEventListener('focusin', function () { hover = true; ring(); });
  stg.addEventListener('focusout', function () { hover = false; ring(); });
  hw.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') go((k + 1) % 4);
    if (e.key === 'ArrowLeft') go((k + 3) % 4);
  });
  // solo avanza solo cuando se ve en pantalla
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }, { threshold: 0.2 }).observe(hw);
  }
  go(0);
}

export function initServices() {
  initShowcase();
  initHow();
}
