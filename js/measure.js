/* Inicio: sección «Medido, no prometido». Pinta las notas, las barras y el peso a partir de las mediciones
   que vienen en el propio HTML (data-m), cambia entre móvil/escritorio e inicio/servicios y recorre el camino
   de un cambio hasta la web. Estilos: mzviz.py. */
import { tx, lang } from './i18n.js?v=13f60dac';

const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const LIMITS = { fcp: 1.8, lcp: 2.5, tbt: 200, cls: 0.1 }; // lo que Google da por «bueno»
const COLORS = { img: '#38BDF8', font: '#8B7CFF', js: '#F5B94A', css: '#7BE08C', page: '#FF8FA3' };

export function initMeasure() {
  const root = document.querySelector('.mz');
  if (!root) return;
  const D = JSON.parse(root.dataset.m);
  let dev = 'mobile', pg = 'home';
  const num = (v, d) => { const s = Number(v).toFixed(d); return lang === 'es' ? s.replace('.', ',') : s; };

  function counter(el, to) {
    const from = parseInt(el.textContent, 10) || 0;
    if (reduce || from === to) { el.textContent = to; return; }
    const t0 = performance.now();
    (function step(t) {
      const p = Math.min(1, (t - t0) / 1100);
      el.textContent = Math.round(from + (to - from) * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }

  function paint() {
    const d = D[pg + '-' + dev];
    ['p', 'a', 'b', 's'].forEach((k) => {
      root.querySelector('.mz-v[data-k="' + k + '"]').style.strokeDashoffset = 326.7 * (1 - d[k] / 100);
      counter(root.querySelector('.mz-ring b[data-n="' + k + '"]'), d[k]);
    });
    const rows = [['fcp', d.fcp, num(d.fcp, 1), ' s', num(LIMITS.fcp, 1) + ' s'], ['lcp', d.lcp, num(d.lcp, 1), ' s', num(LIMITS.lcp, 1) + ' s'],
      ['tbt', d.tbt, d.tbt, ' ms', '200 ms'], ['cls', d.cls, num(d.cls, d.cls ? 3 : 0), '', num(LIMITS.cls, 1)]];
    root.querySelector('.mz-mt').innerHTML = rows.map((r) => '<div class="mz-m"><i>' + tx('mz_m_' + r[0]) + '</i><b>' + r[2] + r[3] +
      '<small>' + tx('mz_of') + ' ' + r[4] + '</small></b><div class="mz-bar"><u data-w="' + Math.max(3, Math.min(100, r[1] / LIMITS[r[0]] * 100)) + '"></u></div></div>').join('');
    const R = d.res, sum = Object.keys(R).reduce((a, k) => a + R[k], 0);
    root.querySelector('.mz-wb').innerHTML = Object.keys(R).map((k) => '<u style="background:' + COLORS[k] + '" data-b="' + (R[k] / sum * 100) + '"></u>').join('');
    root.querySelector('.mz-lg').innerHTML = Object.keys(R).map((k) => '<span><i style="background:' + COLORS[k] + '"></i>' + tx('mz_r_' + k) + '<b>' + R[k] + ' KiB</b></span>').join('');
    root.querySelector('.mz-tot').innerHTML = '<div><strong>' + d.kib + ' KiB</strong>' + tx('mz_t_total') + '</div><div><strong>' + d.req + '</strong>' + tx('mz_t_req') +
      '</div><div><strong>' + d.tp + '</strong>' + tx('mz_t_tp') + '</div>';
    requestAnimationFrame(() => requestAnimationFrame(() => {
      root.querySelectorAll('.mz-bar u').forEach((u) => { u.style.width = u.dataset.w + '%'; });
      root.querySelectorAll('.mz-wb u').forEach((u) => { u.style.flexBasis = u.dataset.b + '%'; });
    }));
  }

  function bind(id, attr, set) {
    const g = root.querySelector('#' + id);
    g.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => {
      g.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      set(b.dataset[attr]);
      paint();
    }));
  }
  bind('mz-sd', 'd', (v) => { dev = v; });
  bind('mz-sp', 'p', (v) => { pg = v; });

  // Recorrido del cambio: se ilumina paso a paso mientras la sección está a la vista.
  const nodes = Array.from(root.querySelectorAll('.mz-nd')), fill = root.querySelector('.mz-fill');
  let step = 0, timer = null;
  function show(n) {
    nodes.forEach((el, k) => { el.classList.toggle('mz-on', k === n); el.classList.toggle('mz-dn', k < n); });
    fill.style.width = (n / (nodes.length - 1) * 80) + '%';
  }
  function tick() {
    show(step);
    step = (step + 1) % nodes.length;
    timer = setTimeout(tick, step === 0 ? 3600 : 1700);
  }
  function stop() { clearTimeout(timer); timer = null; }

  let started = false;
  const first = () => {
    if (started) return;
    started = true;
    if (!reduce) root.querySelectorAll('.mz-ring b').forEach((b) => { b.textContent = '0'; });
    paint();
  };
  if (reduce) {
    first();
    nodes.forEach((el) => el.classList.add('mz-dn'));
    return;
  }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((es) => {
      const vis = es[0].isIntersecting;
      if (vis) { first(); if (!timer) tick(); } else stop();
    }, { threshold: 0.25 }).observe(root);
  } else { first(); tick(); }
}
