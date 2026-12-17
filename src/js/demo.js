/* Vídeos de demo de un proyecto.
   - El de «¿Qué veo ahora?» (data-d): la grabación de escritorio en pantallas anchas y la de móvil en el teléfono.
     Nada se descarga hasta que se pulsa reproducir (preload="none"); solo la imagen de portada.
   - El de Dashboard (data-auto): empieza en silencio (los navegadores no dejan autoplay con sonido), con música de fondo que se activa en los controles, en bucle. Arranca solo cuando se ve en pantalla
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
  if (!a || !('IntersectionObserver' in window)) return;
  if (window.matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  var mine = false, manual = false;
  a.addEventListener('pause', function () { if (!mine) manual = true; mine = false; });
  a.addEventListener('play', function () { manual = false; });
  new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting) {
        if (!manual && a.paused) {
          a.preload = 'auto';
          var p = a.play();
          if (p && p.catch) p.catch(function () {});
        }
      } else if (!a.paused) {
        mine = true;
        a.pause();
      }
    });
  }, { threshold: 0.5 }).observe(a);
}
