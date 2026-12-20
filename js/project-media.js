/* Proyectos abiertos que se reproducen solos, dentro del marco del navegador.
   - Con vídeo (data-vid): la demo, en silencio y en bucle. No se descarga hasta que la tarjeta está abierta y a la vista.
   - Sin vídeo (data-slides): una pasada de capturas reales, con fundido.
   Se pausa sola al cerrar la tarjeta, al salir de pantalla o al cambiar de pestaña, y hay un botón para pausarla.
   Con «reducir movimiento» queda pausada hasta que se pulsa play; con ahorro de datos o conexión lenta no se reproduce. */
export function initProjectMedia() {
  var marcos = document.querySelectorAll('.wk-mock[data-vid], .wk-mock[data-slides]');
  if (!marcos.length || !('IntersectionObserver' in window)) return;
  var con = navigator.connection || {};
  if (con.saveData || /(^|-)2g$/.test(con.effectiveType || '')) return;
  var es = document.documentElement.lang === 'es';
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TXT = { pause: es ? 'Pausar la demostración' : 'Pause the demo', play: es ? 'Reproducir la demostración' : 'Play the demo' };
  var ICONS = '<svg class="pa" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg><svg class="pl" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';

  Array.prototype.forEach.call(marcos, function (mock) {
    var li = mock.closest('.pj-li'), caja = mock.closest('.pj-vw'), img = mock.querySelector('img');
    if (!li || !caja || !img) return;
    var pv = document.createElement('span');
    pv.className = 'pv';
    img.replaceWith(pv);
    pv.appendChild(img);
    var barra = document.createElement('i');
    barra.className = 'pv-p';
    pv.appendChild(barra);
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'pv-b';
    btn.innerHTML = ICONS;
    caja.appendChild(btn);

    var video = null, extras = [], cargado = false, sonando = false, manual = still, abierta = li.classList.contains('is-open'), visible = false, timer = 0, n = 0;
    if (mock.dataset.vid) {
      video = document.createElement('video');
      video.muted = true; video.loop = true; video.playsInline = true; video.preload = 'none';
      video.setAttribute('aria-hidden', 'true'); video.tabIndex = -1;
      pv.appendChild(video);
      video.addEventListener('timeupdate', function () {
        if (video.duration) barra.style.width = (video.currentTime / video.duration * 100) + '%';
      });
      video.addEventListener('playing', function () { video.classList.add('on'); });
    } else {
      mock.dataset.slides.split(',').forEach(function (src) {
        var s = document.createElement('img');
        s.className = 'pv-s'; s.alt = ''; s.decoding = 'async'; s.dataset.src = src;
        pv.appendChild(s);
        extras.push(s);
      });
    }

    function etiqueta() {
      btn.setAttribute('aria-label', manual ? TXT.play : TXT.pause);
      caja.classList.toggle('paused', manual);
    }
    function cargar() {
      if (cargado) return;
      cargado = true;
      if (video) video.src = mock.dataset.vid;
      else extras.forEach(function (s) { s.src = s.dataset.src; });
    }
    function pasar(i) {
      extras.forEach(function (s, j) { s.classList.toggle('on', j === i - 1); });
      barra.style.transition = 'none'; barra.style.width = '0';
      void barra.offsetWidth;
      barra.style.transition = 'width 3.4s linear'; barra.style.width = '100%';
    }
    function arrancar() {
      if (sonando) return;
      sonando = true; cargar();
      if (video) { var p = video.play(); if (p && p.catch) p.catch(function () {}); }
      else { pasar(n); timer = setInterval(function () { n = (n + 1) % (extras.length + 1); pasar(n); }, 3400); }
    }
    function parar() {
      if (!sonando) return;
      sonando = false;
      if (video) video.pause(); else clearInterval(timer);
    }
    function ajustar() {
      if (abierta && visible && !manual && !document.hidden) arrancar(); else parar();
    }

    btn.addEventListener('click', function () { manual = !manual; etiqueta(); ajustar(); });
    new IntersectionObserver(function (es_) { visible = es_[0].isIntersecting; ajustar(); }, { threshold: 0.35 }).observe(pv);
    new MutationObserver(function () { abierta = li.classList.contains('is-open'); ajustar(); }).observe(li, { attributes: true, attributeFilter: ['class'] });
    document.addEventListener('visibilitychange', ajustar);
    etiqueta();
  });
}
