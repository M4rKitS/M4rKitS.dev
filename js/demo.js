/* Vídeos de demo de un proyecto.
   - El de «¿Qué veo ahora?» (data-d): la grabación de escritorio en pantallas anchas y la de móvil en el teléfono.
     Nada se descarga hasta que se pulsa reproducir (preload="none"); solo la imagen de portada.
   - El de Dashboard (data-auto): intenta arrancar con sonido; si el navegador no deja, empieza en silencio y el primer toque en la página lo activa, con la música a la mitad de volumen y un botón propio de silenciar (sin control de volumen), en bucle. Arranca solo cuando se ve en pantalla
     y se para al salir de ella; si lo paras tú, no lo vuelve a arrancar. Con «reducir movimiento» no arranca solo. */
export function initDemo() {
  var v = document.querySelector('video[data-d]');
  if (v) {
    var phone = window.matchMedia('(max-width:700px)');
    var set = function () {
      var m = phone.matches;
      v.poster = v.getAttribute(m ? 'data-mp' : 'data-dp');
      v.src = v.getAttribute(m ? 'data-m' : 'data-d');
    };
    set();
    phone.addEventListener('change', function () {
      if (v.paused) set();
    });
  }
  var a = document.querySelector('video[data-auto]');
  if (!a) return;
  var isEs = document.documentElement.lang === 'es';
  var b = document.createElement('button');
  b.type = 'button';
  b.className = 'pj-mute';
  b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/><g class="on"><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.5 5.5a9 9 0 0 1 0 13"/></g><g class="off"><path d="m16 9 5 6"/><path d="m21 9-5 6"/></g></svg>';
  a.parentNode.appendChild(b);
  var paint = function () {
    b.setAttribute('aria-pressed', a.muted ? 'true' : 'false');
    b.setAttribute('aria-label', isEs ? (a.muted ? 'Activar el sonido' : 'Silenciar el vídeo') : (a.muted ? 'Turn the sound on' : 'Mute the video'));
  };
  var chose = false;
  a.volume = 0.5;
  a.addEventListener('volumechange', paint);
  paint();
  b.addEventListener('click', function () {
    chose = true;
    a.muted = !a.muted;
    if (!a.muted) a.volume = 0.5;
  });
  /* Los navegadores no dejan arrancar con sonido sin que la persona haya tocado la página: si lo rechazan, empieza en silencio
     y el primer toque, clic o tecla en cualquier parte activa el sonido (salvo que ya haya elegido ella con el botón). */
  var armed = false;
  var arm = function () {
    if (armed) return;
    armed = true;
    var evs = ['pointerdown', 'keydown', 'touchend'];
    var on = function (ev) {
      if (b.contains(ev.target)) return;
      evs.forEach(function (n) { document.removeEventListener(n, on, true); });
      if (!chose && a.muted) { a.muted = false; a.volume = 0.5; }
    };
    evs.forEach(function (n) { document.addEventListener(n, on, true); });
  };
  var start = function () {
    a.preload = 'auto';
    if (!chose) { a.muted = false; a.volume = 0.5; }
    var p = a.play();
    if (p && p.catch) p.catch(function () {
      if (!chose) a.muted = true;
      var q = a.play();
      if (q && q.catch) q.catch(function () {});
      arm();
    });
  };
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  var mine = false, manual = false;
  a.addEventListener('pause', function () { if (!mine) manual = true; mine = false; });
  a.addEventListener('play', function () { manual = false; });
  new IntersectionObserver(function (list) {
    list.forEach(function (e) {
      if (e.isIntersecting) {
        if (!manual && a.paused) start();
      } else if (!a.paused) {
        mine = true;
        a.pause();
      }
    });
  }, { threshold: 0.5 }).observe(a);
}
