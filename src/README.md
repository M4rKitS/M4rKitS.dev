# Código fuente de la web

Las páginas HTML de la raíz del repositorio **se generan desde aquí**. Esta carpeta es la fuente; el resultado
(HTML, CSS y JS ya construidos) es lo que se sube a Cloudflare Pages.

## Qué hay

| Archivo | Para qué sirve |
| --- | --- |
| `site.py` | Construye la web completa: páginas en inglés (raíz) y en español (`/es/`), `hreflang`, canónicas, sitemap, `robots.txt`, `_headers` y `_redirects`. |
| `d1.py` | Diseño: CSS y marcado de cada sección. |
| `proyectos.py` | Tarjetas y páginas de los proyectos (YaComí, ¿Qué veo ahora? y Dashboard), con sus textos y los vídeos de demo. |
| `common.py` | Textos en español e inglés (`ES` y `EN`), iconos y utilidades. |
| `legal.py` | Aviso legal, política de privacidad y de cookies, en los dos idiomas. Revisados el 2026-12-20 contra lo que hace la web (ver `UPDATED` al principio del archivo): al cambiar qué guarda o qué carga la web, actualiza aquí el texto y la fecha. |
| `wbdata.py` | Contenido de la ventana de conocimientos (áreas, herramientas y sus textos en los dos idiomas). |
| `svviz.py` | Página de servicios: cabecera con trabajo real, «Lo que construyo» (paneles que se abren) y «Cómo trabajamos» (carril de cuatro pasos con una demo por paso). Textos en `STR` (claves `sv_*`), clases `sv-*`. |
| `mzviz.py` | Sección «Medido, no prometido» del inicio: notas de Lighthouse, peso de la carga, camino de un cambio hasta la web y garantías. Textos en `STR` (claves `mz_*`), clases `mz-*`. Las cifras viven en `MED` y se actualizan midiendo de nuevo la web publicada. |
| `wbviz.py` | Piezas visuales de esa ventana (flujo de trabajo, grafo de Git, editor de código en cuatro pasos, esquema de tablas y recorrido de publicación) y su CSS. |
| `motion.py` | CSS de la capa de movimiento. |
| `navidad.py` | CSS de la decoración de Navidad (gorro, postes y capas de nieve). Todo cuelga de la clase `xmas`; la lógica está en `js/christmas.js`. |
| `fonts.css` | `@font-face` de las tipografías, que se sirven desde la propia web. |
| `js/` | JavaScript, un módulo por función (ver abajo). |

## JavaScript

Cada página carga **un solo archivo de entrada** como módulo ES (`<script type="module">`), y ese archivo importa
solo lo que la página necesita:

- `home.js`: portfolio.
- `web.js`: servicios (formulario, proyectos, planes y `services.js`: paneles que se abren y demos de «Cómo trabajamos»).
- `basic.js`: avisos legales, gracias y 404.

Cada módulo exporta una función `init…()` que solo actúa si encuentra su elemento en la página:
`nav.js` (menú, sección activa y enlaces ancla), `theme.js` (modo claro y oscuro, con revelado circular mediante View Transitions; el CSS de esas transiciones está en `d1.py`), `lang-switch.js`,
`measure.js` (sección «Medido, no prometido»: notas, barras y recorrido), `workbench.js` (ventana de conocimientos: pestañas, cambio automático y los cuatro pasos de la pestaña de Código), `certs.js`, `stack.js` (tarjetas de proyectos), `christmas.js` (decoración de Navidad: del 1 de diciembre al 6 de enero pone la clase `xmas` en `<html>`, el gorro sobre el logotipo, los dos postes de `img/navidad/` en el inicio y la nieve, en dos lienzos pequeños; con `?navidad=1` se ve fuera de fecha y se apaga sola el 7 de enero; ya está importado desde `home.js`, `web.js` y `basic.js`), `project-media.js` (el proyecto abierto se reproduce solo en su marco: vídeo de la demo o pasada de capturas; qué reproduce cada uno lo dice `media_attr()` en `proyectos.py`), `demo.js` (vídeos de demo; el de Dashboard arranca solo al verse, con sonido a media voz y un botón de silenciar), `contact-form.js` (EmailJS y WhatsApp), `cards.js`, `plans.js`,
`shine.js`, `scroll-top.js` y `motion.js` (GSAP, que se carga después de `load`).

`i18n.js` lee del HTML el diccionario del idioma (un bloque JSON con `id="i18n"`) y ofrece `tx(clave)`.
Los textos no están en el JS: viajan como datos en cada página.

Al construir, la versión del JS (un hash de su contenido) se añade a la URL de cada módulo
(`/js/home.js?v=…`), por eso `_headers` puede darles caché de un año: cuando cambian, cambia la URL.

## Construir

Hace falta Python 3 (sin dependencias). Los recursos (`img/`, `fonts/`, `vendor/`) se leen de la raíz del repositorio.

```bash
python3 src/site.py /ruta/de/salida
```

La carpeta de salida se **vacía y se vuelve a crear**, así que no uses la raíz del repositorio como destino.
Para publicar, se copia la salida sobre la raíz y se hace commit.

## Lo que no está aquí

Las fotos originales y los PDF de los certificados no se suben. Las versiones ya optimizadas que usa la web
están en `img/`.
