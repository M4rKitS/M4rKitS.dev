/* Modo claro y oscuro, recordado en localStorage (clave prop_theme). */
import { tx } from './i18n.js?v=e3975f52';
export function initTheme() {
  var root = document.documentElement;
  function cur() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }
  function label() {
    var d = cur() === 'dark';
    document.querySelectorAll('.th').forEach(function (b) {
      var t = tx(d ? 'th_light' : 'th_dark');
      b.setAttribute('aria-pressed', d ? 'true' : 'false');
      if (t) {
        b.setAttribute('aria-label', t);
        b.setAttribute('title', t);
      }
      var s = b.querySelector('.th-t');
      if (s) {
        var u = tx(d ? 'th_l_light' : 'th_l_dark');
        if (u) {
          s.textContent = u;
        }
      }
    });
    var m = document.querySelector('meta[name=theme-color]');
    if (m) {
      m.setAttribute('content', d ? '#0A1226' : '#DAE1EB');
    }
  }
  function set(t, anim) {
    if (anim) {
      root.classList.add('th-anim');
      setTimeout(function () {
        root.classList.remove('th-anim');
      }, 600);
    }
    if (t === 'dark') {
      root.setAttribute('data-theme', 'dark');
    } else {
      root.removeAttribute('data-theme');
    }
    try {
      localStorage.setItem('prop_theme', t);
    } catch (e) {}
    label();
  }
  document.querySelectorAll('.th').forEach(function (b) {
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var next = cur() === 'dark' ? 'light' : 'dark';
      var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (!document.startViewTransition || reduce) {
        set(next, true);
        return;
      }
      // el cambio se revela como un círculo que crece desde el botón
      var r = b.getBoundingClientRect();
      root.style.setProperty('--vx', (e.clientX || r.left + r.width / 2) + 'px');
      root.style.setProperty('--vy', (e.clientY || r.top + r.height / 2) + 'px');
      root.classList.add('vt-theme');
      var tr = document.startViewTransition(function () {
        set(next, true);
      });
      tr.finished.then(
        function () { root.classList.remove('vt-theme'); },
        function () { root.classList.remove('vt-theme'); }
      );
    });
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.lang button')) {
      setTimeout(label, 80);
    }
  });
  label();
}
