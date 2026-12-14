/* Vídeo de demo de un proyecto: la grabación de escritorio en pantallas anchas y la de móvil en el teléfono.
   Nada se descarga hasta que se pulsa reproducir (preload="none"); solo la imagen de portada. */
export function initDemo() {
  var v = document.querySelector('video[data-d]');
  if (!v) return;
  var phone = window.matchMedia('(max-width:700px)');
  function set() {
    var m = phone.matches;
    v.poster = v.getAttribute(m ? 'data-mp' : 'data-dp');
    v.src = v.getAttribute(m ? 'data-m' : 'data-d');
  }
  set();
  phone.addEventListener('change', function () {
    if (v.paused) set();
  });
}
