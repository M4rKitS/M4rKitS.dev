/* Tarjetas de proyectos solapadas. Cada barra es un botón que abre o cierra su tarjeta, sin tocar las demás.
   El HTML llega con todas abiertas, así se leen enteras aunque no cargue JavaScript; aquí se deja abierta solo la primera.
   Abrir o cerrar una tarjeta cambia el alto de la página, así que al terminar se avisa a ScrollTrigger para que recalcule
   dónde aparece cada bloque de más abajo (si no, se quedan invisibles hasta bajar cientos de píxeles de más). */
export function initStack() {
  var list = document.querySelector('.pj-stack');
  if (!list) return;
  var items = Array.prototype.slice.call(list.querySelectorAll('.pj-li'));
  if (!items.length) return;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');

  function refresh() {
    if (window.ScrollTrigger) window.ScrollTrigger.refresh();
  }

  function set(li, open) {
    li.classList.toggle('is-open', open);
    var pane = li.querySelector('.pj-pane');
    li.querySelector('.pj-bar').setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) pane.removeAttribute('inert');
    else pane.setAttribute('inert', '');
  }

  function toggle(li) {
    var open = !li.classList.contains('is-open');
    set(li, open);
    if (still.matches) refresh();
    if (!open) return;
    // si la barra de la tarjeta que se abre queda por encima de la pantalla, se acerca a la vista
    setTimeout(function () {
      var top = li.getBoundingClientRect().top;
      if (top < 90) {
        window.scrollBy({ top: top - 110, behavior: still.matches ? 'auto' : 'smooth' });
      }
    }, 320);
  }

  // estado inicial sin animación: la página tiene su alto definitivo desde el principio
  list.classList.add('pj-init');
  items.forEach(function (li, i) {
    set(li, i === 0);
    li.querySelector('.pj-bar').addEventListener('click', function () {
      toggle(li);
    });
    // la tira de capturas de una tarjeta cerrada también la abre
    var peek = li.querySelector('.pj-peek');
    if (peek) {
      peek.addEventListener('click', function () {
        if (!li.classList.contains('is-open')) toggle(li);
      });
    }
    var pane = li.querySelector('.pj-pane');
    pane.addEventListener('transitionend', function (e) {
      if (e.target === e.currentTarget && e.propertyName === 'grid-template-rows') refresh();
    });
  });
  void list.offsetHeight;
  requestAnimationFrame(function () {
    list.classList.remove('pj-init');
    refresh();
  });
}
