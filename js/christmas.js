/* Decoración de Navidad: del 1 de diciembre al 6 de enero (con ?navidad=1 se ve fuera de fecha).
   Todo cuelga de la clase `xmas` en <html>: quitarla devuelve la web tal cual.
   - Gorro de Papá Noel sobre la M del logotipo (todas las páginas).
   - Dos postes de madera con la felicitación en tres idiomas y tres lugares (solo en el inicio).
   - Nieve que cae por toda la pantalla y se va acumulando sobre el menú.
   La nieve no se mueve con «reducir movimiento» ni con el ahorro de datos. */

function inSeason() {
  var d = new Date(), m = d.getMonth() + 1;
  return m === 12 || (m === 1 && d.getDate() <= 6) || /[?&]navidad=1/.test(location.search);
}

function mulberry(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    var t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

var HAT = '<svg viewBox="0 0 46 40" xmlns="http://www.w3.org/2000/svg" focusable="false">' +
  '<path d="M6 32C5 17 14 5 28 5C35 5 41 9 42 16C38 13 33 13 29 15C32 21 34 27 36 32Z" fill="#d62839" stroke="#a81d2b" stroke-width="1.1" stroke-linejoin="round"/>' +
  '<path d="M12 30C12 20 17 12 24 9" stroke="#ef5a68" stroke-width="2" fill="none" stroke-linecap="round" opacity=".7"/>' +
  '<circle cx="42.5" cy="17.5" r="4.6" fill="#fff" stroke="#d3e0f5"/>' +
  '<rect x="2.5" y="29.5" width="37.5" height="8.5" rx="4.25" fill="#fff" stroke="#d3e0f5"/></svg>';

function addHat() {
  var logo = document.querySelector('.hdr .logo');
  if (!logo) return;
  var hat = document.createElement('span');
  hat.className = 'xm-hat';
  hat.setAttribute('aria-hidden', 'true');
  hat.innerHTML = HAT;
  logo.appendChild(hat);
}

function addSigns() {
  var cta = document.querySelector('#portfolio .cta');
  if (!cta) return;
  var box = document.createElement('div');
  box.className = 'xm-signs';
  box.setAttribute('role', 'img');
  box.setAttribute('aria-label', 'Hyvää joulua, Feliz Navidad, Merry Christmas. Helsinki, Spain, North Pole.');
  box.innerHTML =
    '<div class="xm-s"><img src="/img/navidad/poste-felicitaciones.webp" width="1000" height="706" alt="" decoding="async"></div>' +
    '<div class="xm-s xm-s2"><img src="/img/navidad/poste-lugares.webp" width="1000" height="651" alt="" decoding="async"></div>';
  cta.insertAdjacentElement('afterend', box);
}

/* ---------- nieve ---------- */
function addSnow() {
  var D = document, H = D.documentElement, hdr = D.querySelector('.hdr');
  var con = navigator.connection || {};
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || con.saveData) return;

  // Un lienzo de copos a ~30 fps y resolución limitada, y otro pequeño para el montón de nieve del menú que solo
  // se repinta cuando cambia: así se aguanta bien en un móvil.
  var cv = D.createElement('canvas');
  cv.className = 'xm-snow';
  cv.setAttribute('aria-hidden', 'true');
  D.body.appendChild(cv);
  var cx = cv.getContext('2d');
  var W = 0, Hh = 0, dpr = Math.min(1.5, devicePixelRatio || 1), fl = [], raf = 0, lastDraw = 0;
  var SIZES = [2.5, 3, 3.5, 4.5, 5.5], sprites = {}; // copos pequeños: no tapan el contenido

  function isDark() { return H.getAttribute('data-theme') === 'dark'; }

  // Copos de seis brazos, dibujados una vez por tamaño y tema (blancos con brillo azul en oscuro; azules con borde blanco en claro)
  function sprite(r, dark) {
    var k = r + (dark ? 'd' : 'l');
    if (sprites[k]) return sprites[k];
    var s = Math.ceil((r + 4) * 2), c = D.createElement('canvas');
    c.width = s * dpr; c.height = s * dpr;
    var g = c.getContext('2d');
    g.scale(dpr, dpr); g.translate(s / 2, s / 2); g.lineCap = 'round';
    var lw = Math.max(1, r * .2);
    function arms(w, col) {
      g.strokeStyle = col; g.lineWidth = w; g.beginPath();
      for (var i = 0; i < 6; i++) {
        g.save(); g.rotate(i * Math.PI / 3); g.moveTo(0, 0); g.lineTo(r, 0);
        if (r >= 4.5) { g.moveTo(r * .55, 0); g.lineTo(r * .85, r * .3); g.moveTo(r * .55, 0); g.lineTo(r * .85, -r * .3); }
        g.restore();
      }
      g.stroke();
    }
    if (dark) { g.shadowColor = 'rgba(120,170,255,.9)'; g.shadowBlur = r * .9; arms(lw, '#fff'); }
    else { arms(lw + 2.2, 'rgba(255,255,255,.95)'); g.shadowColor = 'rgba(40,80,180,.35)'; g.shadowBlur = 2; arms(lw, '#4f7fe0'); }
    return (sprites[k] = { c: c, s: s });
  }

  function mk(any) {
    var z = Math.random(), si = Math.min(SIZES.length - 1, Math.floor(z * z * SIZES.length)); // los grandes son raros
    return { x: Math.random() * W, y: any ? Math.random() * Hh : -14, py: -14, r: SIZES[si], v: 9 + z * 15, a: .5 + z * .4,
      ph: Math.random() * 6.28, sw: 6 + z * 14, w: .3 + Math.random() * .5, rot: Math.random() * 6.28, rs: (Math.random() - .5) * .6 };
  }

  // Montón de nieve sobre el menú: lienzo propio, pequeño
  var pv = D.createElement('canvas');
  pv.className = 'xm-pile';
  pv.setAttribute('aria-hidden', 'true');
  D.body.appendChild(pv);
  var pcx = pv.getContext('2d'), pdpr = Math.min(2, devicePixelRatio || 1);
  var hm = [], CELL = 4, MAXH = 20, PAD = 6, hx0 = 0, hx1 = 0, hy = 0, pw = 0, dirty = true, lastPile = 0, lastDk = null;

  function measureHdr() {
    if (!hdr) return;
    var r = hdr.getBoundingClientRect();
    hx0 = r.left; hx1 = r.right; hy = r.top;
    pw = Math.max(0, Math.round(hx1 - hx0 - 20));
    pv.width = pw * pdpr; pv.height = (MAXH + PAD * 2) * pdpr;
    pv.style.cssText = 'left:' + (hx0 + 10) + 'px;top:' + (hy - MAXH - PAD) + 'px;width:' + pw + 'px;height:' + (MAXH + PAD * 2) + 'px';
    pcx.setTransform(pdpr, 0, 0, pdpr, 0, 0);
    dirty = true;
  }
  function initHm() {
    var n = Math.ceil((W || innerWidth) / CELL) + 2, r = mulberry(5), i;
    hm = [];
    for (i = 0; i < n; i++) hm.push(3 + 2 * Math.sin(i / 9) + r() * 1.2);
  }
  function deposit(x, amt) {
    var sg = 20, j0 = Math.max(0, Math.floor((x - sg * 3) / CELL)), j1 = Math.min(hm.length - 1, Math.ceil((x + sg * 3) / CELL)), j;
    for (j = j0; j <= j1; j++) hm[j] += amt * Math.exp(-Math.pow((j * CELL - x) / sg, 2)) * (1 - hm[j] / MAXH);
    dirty = true;
  }
  function settle() { // la nieve se reparte entre vecinos para que no queden picos
    var j, n = hm.length, c = hm.slice();
    for (j = 1; j < n - 1; j++) hm[j] = c[j] * .8 + (c[j - 1] + c[j + 1]) * .1;
  }
  function drawPile(dk) {
    var a = hx0 + 10, b = hx1 - 10, base = MAXH + PAD, x, y, i, env;
    pcx.clearRect(0, 0, pw, MAXH + PAD * 2);
    pcx.save(); pcx.beginPath(); pcx.moveTo(0, base + 2);
    for (x = a; x <= b; x += CELL) {
      i = Math.round(x / CELL);
      env = Math.pow(Math.sin(Math.PI * (x - a) / (b - a)), .4);
      y = base + 1.5 - (hm[i] || 0) * env;
      pcx.lineTo(x - a, y);
    }
    pcx.lineTo(b - a, base + 2); pcx.closePath();
    var g = pcx.createLinearGradient(0, base - MAXH, 0, base + 2);
    g.addColorStop(0, dk ? '#fff' : '#f7faff'); g.addColorStop(.5, dk ? '#fff' : '#cfe0f8'); g.addColorStop(1, dk ? '#e6efff' : '#8fb2ea');
    pcx.shadowColor = dk ? 'rgba(110,160,255,.7)' : 'rgba(40,80,170,.5)'; pcx.shadowBlur = 4; pcx.shadowOffsetY = dk ? 0 : 2;
    pcx.fillStyle = g; pcx.fill();
    pcx.shadowColor = 'transparent'; pcx.lineWidth = 1.3; pcx.strokeStyle = dk ? 'rgba(170,200,255,.9)' : '#5f88d8'; pcx.stroke();
    pcx.restore();
  }

  function size(force) {
    var w = innerWidth, h = innerHeight;
    // En iOS la barra de Safari cambia el alto al hacer scroll: no se reconstruye por eso
    if (!force && w === W && h <= Hh && h > Hh - 160) return;
    var wch = w !== W;
    W = w; Hh = Math.max(h, wch ? 0 : Hh);
    cv.width = Math.round(W * dpr); cv.height = Math.round(Hh * dpr); cv.style.height = Hh + 'px';
    cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var n = Math.round(W * Hh / (W < 700 ? 26000 : 23000));
    while (fl.length < n) fl.push(mk(true));
    fl.length = n;
    measureHdr();
    if (wch || !hm.length) initHm();
  }

  function frame(t) {
    raf = 0;
    if (D.hidden) return;
    raf = requestAnimationFrame(frame);
    if (t - lastDraw < 30) return; // ~30 fotogramas por segundo
    var dt = Math.min(.06, (t - lastDraw) / 1000 || .033), dk = isDark(), i, f, x, sp;
    lastDraw = t;
    if (dk !== lastDk) { lastDk = dk; dirty = true; }
    cx.clearRect(0, 0, W, Hh);
    for (i = 0; i < fl.length; i++) {
      f = fl[i]; f.py = f.y; f.y += f.v * dt; f.ph += f.w * dt; f.rot += f.rs * dt;
      x = f.x + Math.sin(f.ph) * f.sw;
      if (hdr && f.py < hy && f.y >= hy && x > hx0 + 12 && x < hx1 - 12 && Math.random() < .3) { deposit(x, 18 + f.r * 2.5); fl[i] = mk(false); continue; }
      if (f.y > Hh + 12) { fl[i] = mk(false); continue; }
      sp = sprite(f.r, dk);
      cx.globalAlpha = f.a;
      cx.setTransform(dpr * Math.cos(f.rot), dpr * Math.sin(f.rot), -dpr * Math.sin(f.rot), dpr * Math.cos(f.rot), x * dpr, f.y * dpr);
      cx.drawImage(sp.c, -sp.s / 2, -sp.s / 2, sp.s, sp.s);
    }
    cx.globalAlpha = 1; cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (hdr && dirty && t - lastPile > 120) { lastPile = t; settle(); settle(); drawPile(dk); dirty = false; }
  }
  function go() { if (!raf && !D.hidden) raf = requestAnimationFrame(frame); }

  size(true);
  addEventListener('resize', function () { size(false); });
  if (window.ResizeObserver && hdr) new ResizeObserver(measureHdr).observe(hdr);
  addEventListener('load', measureHdr);
  D.addEventListener('visibilitychange', go);
  go();
}

export function initChristmas() {
  if (!inSeason()) return;
  document.documentElement.classList.add('xmas');
  addHat();
  addSigns();
  addSnow();
}
