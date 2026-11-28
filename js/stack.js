/* Tarjetas de proyectos solapadas. Cada barra es un botón que abre o cierra su tarjeta, sin tocar las demás.
   El HTML llega con todas abiertas, así se leen enteras aunque no cargue JavaScript; aquí se deja abierta solo la primera. */
export function initStack() {
  var list = document.querySelector('.pj-stack');
  if (!list) return;
  var items = Array.prototype.slice.call(list.querySelectorAll('.pj-li'));
  if (!items.length) return;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');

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
    if (!open) return;
    // si la barra de la tarjeta que se abre queda por encima de la pantalla, se acerca a la vista
    setTimeout(function () {
      var top = li.getBoundingClientRect().top;
      if (top < 90) {
        window.scrollBy({ top: top - 110, behavior: still.matches ? 'auto' : 'smooth' });
      }
    }, 320);
  }

  items.forEach(function (li, i) {
    set(li, i === 0);
    li.querySelector('.pj-bar').addEventListener('click', function () {
      toggle(li);
    });
  });
}
