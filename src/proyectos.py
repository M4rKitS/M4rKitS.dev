# -*- coding: utf-8 -*-
"""Proyectos propios del portfolio: tarjeta en la portada y página de detalle de cada proyecto (ES y EN).
Todas las cifras salen del resumen del proyecto que dio Marcos; no se añade ninguna que no esté ahí."""
from common import ES, EN, ic, GH
from stack_icons import PATHS as _ICON

QVA = '1-aire-que-veo-ahora.html'   # se sustituye por /proyectos/que-veo-ahora/ o /en/projects/que-veo-ahora/
QVA_WEB = 'https://queveoahora.pages.dev'          # versión en castellano (Netflix España)
QVA_WEB_EN = 'https://queveoahora.pages.dev/en/'   # versión en inglés (Netflix USA)
QVA_REPO = 'https://github.com/M4rKitS/recomendador-netflix'
TBH_WEB = 'https://www.tbhstrategy.com'
YCM = '1-aire-yacomi.html'   # se sustituye por /proyectos/yacomi/ o /en/projects/yacomi/
YCM_DEMO = 'https://yacomi.m4rkits.dev/invitado'   # ?lang=en o ?lang=es elige el idioma


def ycm_demo(lang):
    return YCM_DEMO + '?lang=' + ('en' if lang == 'en' else 'es')


def yimg(name, lang):
    """Captura de YaComí en el idioma de la página."""
    return 'img/yacomi-%s%s' % ('en-' if lang == 'en' else '', name)
YCM_APP = 'https://yacomi.m4rkits.dev'
YCM_REPO = 'https://github.com/M4rKitS/yacomi'
DSH = '1-aire-dashboard.html'   # se sustituye por /proyectos/dashboard/ o /projects/dashboard/
DSH_REPO = 'https://github.com/M4rKitS/Dashboard'   # sin demo ni versión en línea: solo funciona en el Mac de Marcos
# Con qué está hecho cada proyecto, por capas (sustituye a las etiquetas sueltas)
LAYERS = {
    'qva': {'es': [('Motor', 'Sistema de recomendación híbrido con Python, pandas, numpy, NLTK y TF-IDF'),
                   ('Web', 'HTML, CSS y JavaScript sin frameworks, bilingüe con i18n'),
                   ('Despliegue', 'GitHub Actions y Cloudflare Pages')],
            'en': [('Engine', 'Hybrid recommender system with Python, pandas, numpy, NLTK and TF-IDF'),
                   ('Web', 'HTML, CSS and JavaScript with no frameworks, bilingual with i18n'),
                   ('Deployment', 'GitHub Actions and Cloudflare Pages')]},
    'ycm': {'es': [('Frontend', 'React 19, TypeScript y Vite, mobile-first e instalable como app (PWA)'),
                   ('Backend', 'Supabase (PostgreSQL) y Cloudflare Workers, con IA de Gemini'),
                   ('Diseño', 'UX/UI y marca propia: logo, iconos y paleta')],
            'en': [('Frontend', 'React 19, TypeScript and Vite, mobile-first and installable as an app (PWA)'),
                   ('Backend', 'Supabase (PostgreSQL) and Cloudflare Workers, with Gemini AI'),
                   ('Design', 'UX/UI and its own brand: logo, icons and palette')]},
    'dsh': {'es': [('Interfaz', 'React 19, TypeScript y Vite, con CSS propio e instalable como app (PWA)'),
                   ('API', 'Hono sobre Cloudflare Workers, en local'),
                   ('Datos', 'D1 (SQLite) con Drizzle ORM y migraciones')],
            'en': [('Interface', 'React 19, TypeScript and Vite, with its own CSS and installable as an app (PWA)'),
                   ('API', 'Hono on Cloudflare Workers, running locally'),
                   ('Data', 'D1 (SQLite) with Drizzle ORM and migrations')]},
    'dsh_full': {'es': [('Interfaz', 'React 19, react-router y TypeScript, una vista por archivo'),
                        ('Estilos', 'CSS propio con variables, sin librería de interfaz'),
                        ('Compilación', 'Vite, con un solo comando para la web y la API'),
                        ('API', 'Hono sobre Cloudflare Workers (workerd), en local'),
                        ('Datos', 'Cloudflare D1 (SQLite) con Drizzle ORM y migraciones SQL versionadas'),
                        ('Instalable', 'PWA, para tenerlo en el Dock como una app'),
                        ('Servicio', 'LaunchAgent de macOS: arranca solo al iniciar sesión')],
                  'en': [('Interface', 'React 19, react-router and TypeScript, one view per file'),
                         ('Styling', 'Plain CSS with variables, no UI library'),
                         ('Build', 'Vite, with one command for the web app and the API'),
                         ('API', 'Hono on Cloudflare Workers (workerd), running locally'),
                         ('Data', 'Cloudflare D1 (SQLite) with Drizzle ORM and versioned SQL migrations'),
                         ('Installable', 'PWA, to keep it in the Dock like an app'),
                         ('Service', 'A macOS LaunchAgent: it starts by itself when I log in')]},
    'own': {'es': [('Web', 'HTML, CSS y JavaScript en módulos'), ('Generador', 'Python, sin dependencias'), ('Publicación', 'Cloudflare Pages')],
            'en': [('Web', 'HTML, CSS and JavaScript modules'), ('Generator', 'Python, no dependencies'), ('Hosting', 'Cloudflare Pages')]},
    'tbh': {'es': [('Diseño', 'Identidad en verde salvia y formulario de contacto'), ('SEO', 'Blog para posicionar en Google y Google Analytics'),
                   ('Dominio', 'Migración sin perder el correo ni la analítica')],
            'en': [('Design', 'Sage-green identity and contact form'), ('SEO', 'Blog to rank on Google and Google Analytics'),
                   ('Domain', 'Migration that kept email and analytics intact')]},
}


def layers_html(key, lang, cls='wk-ly'):
    """Filas «capa · tecnologías». Solo spans, porque algunas tarjetas son botones."""
    rows = ''.join('<span class="r"><b>%s</b><span>%s</span></span>' % r for r in LAYERS[key][lang or 'es'])
    return '<span class="%s">%s</span>' % (cls, rows)

# Textos de la portada (tarjeta y sección). Van al diccionario de cada idioma.
ES.update({
    'tbh_t': 'TBH Strategy', 'tbh_tag': 'Web de consultoría de redes sociales', 'tbh_cta': 'Ver la web',
    'tbh_d': 'La web de una consultora de redes sociales en Irlanda, pensada para que los negocios locales le escriban.',
    'who_l': 'Proyecto', 'who_client': 'Para un cliente', 'who_own': 'Propio',
    'pj_title': 'Mis <em>proyectos</em>',
    'ycm_t': 'YaComí', 'ycm_tag': 'Diario de comidas · web app full stack', 'qva_tag': 'Recomendador de películas y series',
    'ycm_d': 'Tu diario de comidas, sin complicaciones. Escanea el código, describe el plato o hazle una foto, y sigue con tu día.',
    'ycm_d2': 'Una web app full stack que rehace desde cero una app de iOS que hice antes: funciona en cualquier móvil u ordenador, todo sincronizado, y mantenerla no cuesta nada.',
    'ycm_cta': 'Ver proyecto', 'ycm_demo': 'Probar demo', 'ycm_code': 'Ver código',
    'qva_t': '¿Qué veo ahora?',
    'qva_d': 'Dime una película o serie que te encantó y te digo qué ver ahora en tus plataformas, y por qué.',
    'qva_d2': 'Un recomendador híbrido propio, con datos reales de más de 150.000 títulos en 10 plataformas de España y 12 de EE. UU.',
    'qva_cta': 'Ver proyecto', 'qva_web': 'España', 'qva_web_en': 'EE. UU.', 'qva_code': 'GitHub',
    'mt_qva': '¿Qué veo ahora? · Recomendador de películas y series con Python | M4rKitS.dev',
    'md_qva': 'Recomendador híbrido en Python que busca en todas las plataformas de streaming de España o de EE. UU. los títulos más parecidos al que te gustó, te dice dónde verlos y por qué.',
    'dsh_t': 'Dashboard', 'dsh_tag': 'Panel de control personal · app local',
    'dsh_d': 'Mi negocio freelance en una sola pantalla: clientes, prospección, proyectos, calendario, recordatorios y el plan de Instagram.',
    'dsh_d2': 'Un proyecto personal que uso a diario. Funciona solo en mi Mac, así que los datos de mis clientes no salen de mi ordenador.',
    'dsh_cta': 'Ver proyecto', 'dsh_code': 'Ver código',
    'mt_dsh': 'Dashboard · Panel de control personal con React y Cloudflare Workers | M4rKitS.dev',
    'md_dsh': 'Panel de control local para llevar un negocio freelance: clientes, prospección, proyectos, calendario, recordatorios y el plan de Instagram. React, TypeScript, Hono, D1 y Drizzle. Funciona solo en mi Mac.',
})
EN.update({
    'tbh_t': 'TBH Strategy', 'tbh_tag': 'Social media consultancy website', 'tbh_cta': 'Visit website',
    'tbh_d': 'The website of a social media consultant in Ireland, built so local businesses get in touch.',
    'who_l': 'Project', 'who_client': 'Client work', 'who_own': 'My own',
    'pj_title': 'My <em>projects</em>',
    'ycm_t': 'YaComí', 'ycm_tag': 'Food diary · full-stack web app', 'qva_tag': 'A film and series recommender',
    'ycm_d': 'Your food diary, without the friction. Scan the barcode, describe the dish or snap a photo, and get on with your day.',
    'ycm_d2': 'A full-stack web app that rebuilds an iOS app I made earlier from scratch: it works on any phone or computer, fully synced, and costs nothing to run.',
    'ycm_cta': 'See project', 'ycm_demo': 'Try the demo', 'ycm_code': 'See the code',
    'qva_t': 'What should I watch?',
    'qva_d': "Tell me a movie or show you loved and I'll tell you what to watch next on your streaming services, and why.",
    'qva_d2': 'A hybrid recommender built from scratch, with real data on more than 150,000 titles from 12 services in the US and 10 in Spain.',
    'qva_cta': 'See project', 'qva_web': 'Spain', 'qva_web_en': 'USA', 'qva_code': 'GitHub',
    'mt_qva': 'What should I watch? · Film and series recommender in Python | M4rKitS.dev',
    'md_qva': 'Hybrid Python recommender that searches every streaming service in the US or Spain for the titles closest to the one you liked, and tells you where to watch them and why.',
    'dsh_t': 'Dashboard', 'dsh_tag': 'Personal control panel · local app',
    'dsh_d': 'My freelance business on a single screen: clients, prospecting, projects, calendar, reminders and the Instagram plan.',
    'dsh_d2': 'A personal project I use every day. It runs only on my Mac, so my clients\' data never leaves my computer.',
    'dsh_cta': 'See project', 'dsh_code': 'See the code',
    'mt_dsh': 'Dashboard · Personal control panel built with React and Cloudflare Workers | M4rKitS.dev',
    'md_dsh': 'A local control panel for running a freelance business: clients, prospecting, projects, calendar, reminders and the Instagram plan. React, TypeScript, Hono, D1 and Drizzle. It runs only on my Mac.',
})


def _ext(href, label, cls, icon='ur', flag=None):
    pic = '<img src="img/flags/%s.svg" alt="" width="20" height="15">' % flag if flag else ic(icon, 16)
    return '<a class="%s" href="%s" target="_blank" rel="noopener noreferrer">%s<span>%s</span></a>' % (cls, href, pic, label)


def _card(n, href, key, lang, img, links, url=None, thumbs=(), who=None, external=False, dims=(1000, 625), media=''):
    """Una tarjeta del montón. La barra (con el título del proyecto) es un botón que abre la tarjeta;
    el contenido se despliega debajo. Sin JavaScript (html sin la clase js) todas se ven abiertas."""
    mock_bar = ('<span class="mock-bar"><i></i><i></i><i></i><span>%s</span></span>' % url) if url else ''
    pid = 'pj-p-' + key
    ext = ' target="_blank" rel="noopener noreferrer"' if external else ''
    rows = layers_html(key, lang)
    if who:   # primera fila: para quién es el proyecto
        rows = rows.replace('">', '"><span class="r"><b>%%(%s)s</b><span>%%(%s)s</span></span>' % who, 1)
    d2 = ('<span class="wk-d pj-d2">%%(%s_d2)s</span>' % key) if (key + '_d2') in ES else ''
    opened = n == 1   # la primera llega abierta; las demás, plegadas desde el HTML (sin saltos al cargar)
    # vista previa que se ve con la tarjeta cerrada: una tira de capturas pequeñas
    peek = ''.join('<img src="%s" alt="" width="%d" height="%d" loading="lazy" decoding="async">' % t for t in thumbs)
    return (
        '<li class="pj-li%s"><article class="wk pj">'
        '<button class="pj-bar" type="button" aria-expanded="%s" aria-controls="%s"><span class="pj-dots" aria-hidden="true"><i></i><i></i><i></i></span>'
        '<span class="pj-bt"><b>%%(%s_t)s</b><span>%%(%s_tag)s</span></span><span class="pj-chev" aria-hidden="true">%s</span></button>'
        '<div class="pj-peekw"><div class="pj-in"><div class="pj-peek" aria-hidden="true">%s</div></div></div>'
        '<div class="pj-pane" id="%s"><div class="pj-in"><div class="pj-grid">'
        '<div class="wk-body">'
        '<h3 class="wk-m"><a class="wk-t" href="%s"%s>%%(%s_t)s</a><span class="wk-d">%%(%s_d)s</span>'
        '%s</h3>%s'
        '<div class="pj-act"><a class="wk-cta" href="%s"%s><span>%%(%s_cta)s</span><i>%s</i></a>'
        '<span class="pj-lks">%s</span></div></div>'
        '<div class="pj-vw"><a class="wk-vis" href="%s"%s tabindex="-1" aria-hidden="true"><span class="wk-mock%s"%s>%s'
        '<img src="%s" alt="" width="%d" height="%d" loading="lazy"></span></a></div>'
        '</div></div></div></article></li>') % (' is-open' if opened else '', 'true' if opened else 'false', pid, key, key, CHEV, peek, pid, href, ext, key, key, d2, rows, href, ext, key,
                                                ic('ur', 18), links, href, ext, '' if url else ' pj-nobar', media, mock_bar, img, dims[0], dims[1])


# miniaturas de la vista previa (alto real 300 px, se muestran a 150; en el móvil, a 110)
THUMBS = {
    'ycm': [('img/mini-yacomi-1.webp', 533, 300), ('img/mini-yacomi-2.webp', 480, 300), ('img/mini-yacomi-3.webp', 240, 300),
            ('img/mini-yacomi-4.webp', 240, 300), ('img/mini-yacomi-5.webp', 480, 300)],
    'ycm_en': [('img/mini-yacomi-en-1.webp', 533, 300), ('img/mini-yacomi-en-2.webp', 480, 300), ('img/mini-yacomi-en-3.webp', 240, 300),
               ('img/mini-yacomi-en-4.webp', 240, 300), ('img/mini-yacomi-en-5.webp', 480, 300)],
    'tbh': [('img/mini-tbh-1.webp', 480, 300), ('img/mini-tbh-2.webp', 240, 300), ('img/mini-tbh-3.webp', 480, 300),
            ('img/mini-tbh-4.webp', 480, 300), ('img/mini-tbh-5.webp', 480, 300)],
    'dsh': [('img/mini-dashboard-hd-%d.webp' % i, 480, 300) for i in range(1, 6)],
    'qva': [('img/mini-qva4-1.webp', 480, 300), ('img/mini-qva4-2.webp', 240, 300), ('img/mini-qva4-3.webp', 480, 300),
            ('img/mini-qva4-4.webp', 240, 300), ('img/mini-qva4-5.webp', 480, 300)],
    'qva_en': [('img/mini-qva4-en-1.webp', 480, 300), ('img/mini-qva4-en-2.webp', 240, 300), ('img/mini-qva4-en-3.webp', 480, 300),
               ('img/mini-qva4-en-4.webp', 240, 300), ('img/mini-qva4-en-5.webp', 480, 300)],
}
CHEV = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>'


def media_attr(key, lang):
    """Qué se reproduce solo en el marco de un proyecto abierto (lo lee project-media.js): el vídeo de la demo,
    o, si no hay vídeo, una pasada de capturas reales. Los vídeos no se descargan hasta que la tarjeta se ve."""
    if key == 'qva':
        return ' data-vid="/img/demo-qva-%s.mp4"' % lang
    if key == 'dsh':
        return ' data-vid="/img/demo-dashboard-lofi.mp4"'
    if key == 'ycm':
        return ' data-slides="/%s,/%s"' % (yimg('escritorio-hoy-1440.webp', lang), yimg('escritorio-progreso-1440.webp', lang))
    return ''


def card_html(lang, page='home'):
    """Montón de tarjetas solapadas: la barra de cada una asoma con el título del proyecto y, al pulsarla,
    esa tarjeta se abre o se cierra. La usan el portfolio y la página de servicios: un proyecto nuevo se
    añade aquí una vez y sale en las dos. En servicios va primero el trabajo para clientes."""
    es_web = _ext(QVA_WEB, '%(qva_web)s', 'pj-lk', flag='es')
    en_web = _ext(QVA_WEB_EN, '%(qva_web_en)s', 'pj-lk', flag='us')
    webs = en_web + es_web if lang == 'en' else es_web + en_web
    cards = {
        'ycm': dict(href=YCM, key='ycm', img=yimg('portada-1000.webp', lang), thumbs=THUMBS['ycm_en' if lang == 'en' else 'ycm'],
                    links=_ext(ycm_demo(lang), '%(ycm_demo)s', 'pj-lk', 'link') + _ext(YCM_REPO, '%(ycm_code)s', 'pj-lk', 'gh')),
        'qva': dict(href=QVA, key='qva', img=qimg('portada-1000.webp', lang), thumbs=THUMBS['qva_en' if lang == 'en' else 'qva'],
                    links=webs + _ext(QVA_REPO, '%(qva_code)s', 'pj-lk', 'gh'),
                    url='queveoahora.pages.dev/en/' if lang == 'en' else 'queveoahora.pages.dev'),
        'dsh': dict(href=DSH, key='dsh', img='img/dashboard-portada-1000.webp', dims=(1000, 625), thumbs=THUMBS['dsh'], url='localhost',
                    links=_ext(DSH_REPO, '%(dsh_code)s', 'pj-lk', 'gh')),
        'tbh': dict(href=TBH_WEB, key='tbh', img='img/tbh2-portada-1000.webp', thumbs=THUMBS['tbh'], url='tbhstrategy.com', external=True,
                    links=''),
    }
    order = ('tbh', 'ycm', 'qva', 'dsh') if page == 'services' else ('ycm', 'qva', 'dsh')
    html = '<ul class="wl pjl pj-stack">'
    for i, k in enumerate(order):
        c = dict(cards[k])
        if page == 'services':
            c['who'] = ('who_l', 'who_client' if k == 'tbh' else 'who_own')
        html += _card(i + 1, lang=lang, media=media_attr(k, lang), **c)
    html += '</ul>'
    keys = [k for k in ES if k.startswith(('qva_', 'ycm_', 'tbh_', 'dsh_', 'who_'))]
    return html % {k: ES[k] for k in keys}


# ---------------------------------------------------------------- página de detalle
TXT = {
    'es': dict(
        crumb=('Portfolio', 'Proyectos'),
        h1='¿Qué veo <em>ahora</em>?',
        sub='Recomendador de películas y series con Python',
        lead='Dime una película o serie que te encantó y te digo qué ver ahora en tus plataformas, y por qué. En castellano con las plataformas de España y en inglés con las de EE. UU.',
        ctx='Proyecto de portfolio del módulo de Python Avanzado del Máster Full Stack de Conquer Blocks.',
        open='Abrir la web', other='Versión en inglés', code='Ver el código en GitHub',
        hero_alt='Portada de ¿Qué veo ahora?: una pared de carteles, el selector de idioma con banderas, el buscador y sugerencias para empezar',
        p_h='El <em>problema</em>',
        p_body=['Todos hemos pasado veinte minutos saltando de una plataforma a otra sin decidirnos por nada. Esta app parte de algo que ya sabes, una película o serie que te gustó, y busca en los catálogos reales y actuales las que más se le parecen: 44.914 títulos en 10 plataformas de España y 111.603 en 12 de EE. UU., más de 150.000 en total', 'Marcas las plataformas que tienes y solo te recomienda lo que puedes ver. Cada recomendación llega con:'],
        p_list=['la <b>más parecida</b> en grande y diez más;', 'un <b>porcentaje de afinidad</b>, con una escala que explica qué significa;', 'los <b>motivos concretos</b>: mismo director, actores en común, temas o géneros compartidos;', 'si <b>👥 el público también la recomienda</b>, y su <b>nota ★</b>;', '<b>en qué plataformas está</b>;', 'una <b>ficha</b> con sinopsis y reparto.'],
        p_end='Es un recomendador híbrido escrito desde cero, con un TF-IDF hecho a mano y sin scikit-learn ni IA externa: primero mide cuánto se parecen los títulos por su contenido, después usa la opinión del público para ordenarlos, y explica cada decisión.',
        m_h='Cómo <em>decide</em>',
        m_lead='Sin tecnicismos, el motor hace lo que harías tú si te supieras el catálogo entero de memoria.',
        steps=[('Desmonta cada título', 'Convierte cada película o serie en etiquetas: géneros, temas, quién la dirige, quién sale, de dónde es, para qué edad, si es película o serie y las palabras clave de su sinopsis.'),
               ('Da más valor a lo raro', 'Compartir director dice mucho más que compartir «Drama», que lo tienen miles de títulos. Las coincidencias poco comunes pesan más.'),
               ('Compara de dos maneras', 'Mira cuánto se parecen dos títulos en conjunto y también aspecto por aspecto. La afinidad junta las dos, así solo puntúa alto lo que se parece en lo concreto y en lo general.'),
               ('El público ordena', 'Después, la opinión del público decide el orden: sube lo que la comunidad recomienda a quien le gustó tu título, y la nota ayuda a desempatar. El porcentaje no cambia, y con cada título te dice por qué te lo recomienda.')],
        scale_h='Cómo leer la afinidad',
        scale=[('40 % o más', 'De la misma familia', ''), ('25–40 %', 'Muy parecida', ''), ('Menos del 25 %', 'Del mismo estilo', '')],
        scale_note='«De la misma familia» agrupa secuelas y spin-offs.',
        decide_alt='Sección «Cómo decide»: el peso de cada grupo de etiquetas y por qué Better Call Saul es la primera recomendación para Breaking Bad',
        t_h='El detalle técnico',
        t_items=[('Datos reales y actuales', '<code>descargar_catalogo.py</code> construye el catálogo con la API de TMDb, que sabe qué hay en cada plataforma y país gracias a JustWatch: con la suscripción, gratis con anuncios, en alquiler o a la venta. Todo lo de un título llega en una sola petición, con varias en paralelo y reintentos.'), ('Limpieza', 'Con <code>pandas</code> y <code>re</code>, cada título se convierte en grupos de etiquetas: géneros, temas, dirección, reparto, país, clasificación por edades, tipo y palabras clave de la sinopsis. Con <code>nltk</code> se quitan las palabras vacías y se reducen las palabras a su raíz, y el idioma de cada sinopsis se detecta solo.'), ('Motor TF-IDF con pesos por grupo', 'Implementado a mano con <code>numpy</code>, sin scikit-learn. TF-IDF hace que compartir algo raro, como un director, cuente más que algo común, como «Drama». Además, cada grupo de etiquetas tiene su propio peso:'), ('Afinidad', 'Es la media geométrica de dos medidas: el coseno del vector completo y la similitud aspecto por aspecto. Con ella, la mejor recomendación pasó de rondar el 15 % a rondar el 36 %, sin empeorar las listas.'), ('La opinión del público', 'Dos señales reordenan la lista. Las recomendaciones de la comunidad de TMDb («a quien le gustó X también le gustó Y») suben un título hasta un 20 %, más cuanto más arriba aparece. La nota corregida por votos, con la fórmula del top 250 de IMDb <code>(v·R + m·C) / (v + m)</code>, hace de pequeño desempate. El porcentaje de afinidad no cambia: el público solo cambia el orden.</p><p>Un ejemplo real: con Breaking Bad, la primera es Better Call Saul, que además recomienda el público.'), ('Rapidez', 'Un índice invertido compara un título con todo el catálogo en un milisegundo, más o menos.'), ('Extras', 'Una app de escritorio con <code>tkinter</code> y 42 pruebas con <code>unittest</code>, que no necesitan red ni clave.')],
        weights=[('Géneros', 3), ('Temas', 2), ('Dirección', 2), ('Reparto', 2), ('Sinopsis', 1.5), ('País', 1), ('Edad y formato', 1.25)],
        f_h='El <em>frontend</em>',
        f_body=['Web estática en HTML, CSS y JavaScript puros, sin frameworks, adaptada al móvil y accesible: se usa con teclado, tiene textos alternativos y contraste suficiente, y respeta <code>prefers-reduced-motion</code>.', 'Cloudflare Pages no ejecuta Python, así que <code>exportar_web.py</code> precalcula todas las recomendaciones en JSON. La web solo descarga el bloque que necesita, unos 110 KB.', 'El catálogo va partido en dos: primero llegan los 10.000 títulos más conocidos y el resto, en segundo plano.', 'Las dos versiones comparten el mismo motor en Python y el mismo código; el atributo <code>lang</code> de la página decide qué catálogo y qué textos carga.'],
        f_list=['<b>Tus plataformas</b>: marcas las que usas, se recuerdan para la próxima vez, y tanto las recomendaciones como «Esta noche» se quedan con lo que puedes ver.', '<b>Buscador tolerante</b>: no importan mayúsculas, acentos, guiones ni espacios («spiderman» encuentra «Spider-Man»), y entiende el título original o el inglés («Money Heist» encuentra «La casa de papel»).', '<b>Recomendaciones explicadas</b>, con nota, plataformas y filtro de películas o series.', '<b>«Cómo decide»</b>, que ilumina en qué grupos coinciden e incluye un medidor animado de la afinidad.', '<b>«Esta noche»</b>, con una barra de tiempo libre que te dice cuántas películas de tus plataformas te da tiempo a ver.', '<b>Portada</b> con una pared de carteles en 3D y una luz ambiente que toma el color del cartel elegido.', '<b>Selector de idioma</b> con banderas 🇪🇸 ES / 🇺🇸 EN y <b>enlaces para compartir</b> del tipo <code>?t=Breaking Bad</code>.'],
        rec_alt='Recomendaciones para Breaking Bad: la más parecida, con su afinidad, su nota, el aviso «Recomendada por el público» y sus motivos',
        mob_alt=('Portada en el móvil', 'Resultados en el móvil: Better Call Saul, recomendada por el público'),
        a_h='La <em>automatización</em>',
        a_lead='Un flujo de GitHub Actions se ejecuta el día 1 de cada mes, con cada cambio en la web o en el motor y a mano cuando hace falta:',
        a_steps=['Pasa las pruebas.', 'Descarga los catálogos de España y de EE. UU., los dos a la vez.', 'Revisa cada uno con <code>comprobar_catalogo.py</code> y no publica nada si está incompleto.', 'Precalcula todas las recomendaciones, también en paralelo.', 'Publica en Cloudflare Pages con Wrangler.', 'Anota la fecha con un commit.'],
        a_end='Las claves se guardan como secretos de GitHub.',
        r_h='Tres <em>retos</em>',
        r_items=[('Combinar contenido y opinión del público sin que la popularidad tape el parecido', 'Si el público entrara en el porcentaje, lo más popular subiría aunque se pareciera poco. Por eso la afinidad sale solo del contenido y el público únicamente cambia el orden.'), ('Proteger una publicación automática frente a datos incompletos de una API externa', 'TMDb a veces devuelve el catálogo a medias. Si tiene menos de 5.000 títulos o un 5 % menos que el último publicado, no se publica nada y la web se queda como estaba.'), ('Filtrar por plataformas sin perder recomendaciones', 'Sin servidor, la web no puede recalcular cuando marcas tus plataformas. Por eso cada lista guarda las mejores de todo el catálogo y además las mejores de cada plataforma: las mejores entre las que marques siempre están entre las mejores de la suya, y la web solo tiene que filtrar.')],
        s_h='Con qué está <em>hecho</em>',
        credit='Datos e imágenes de TMDb; disponibilidad de JustWatch. Este producto usa la API de TMDb, pero no está avalado ni certificado por TMDb. Proyecto educativo, no afiliado a ninguna plataforma de streaming ni avalado por ellas.',
        back='Volver al portfolio',
    ),
    'en': dict(
        crumb=('Portfolio', 'Projects'),
        h1='What should I <em>watch</em>?',
        sub='A film and series recommender in Python',
        lead="Tell me a movie or show you loved and I'll tell you what to watch next on your streaming services, and why. In English with the US services and in Spanish with the Spanish ones.",
        ctx='Portfolio project for the Advanced Python module of the Full Stack Master at Conquer Blocks.',
        open='Open the site', other='Spanish version', code='See the code on GitHub',
        hero_alt='Home page of What should I watch?: a wall of posters, the language switcher with flags, the search box and suggestions to start with',
        p_h='The <em>problem</em>',
        p_body=['We have all spent twenty minutes jumping from one streaming service to another without picking anything. This app starts from something you already know, a film or series you liked, and searches the real, current catalogues for the closest ones: 111,603 titles across 12 services in the US and 44,914 across 10 in Spain, more than 150,000 in all.', 'You tick the services you have and it only recommends what you can watch. Every recommendation comes with:'],
        p_list=['the <b>closest match</b> shown large, plus ten more;', 'an <b>affinity percentage</b>, with a scale that explains what it means;', 'the <b>specific reasons</b>: same director, shared actors, shared themes or genres;', 'whether the <b>👥 audience also recommends it</b>, and its <b>★ rating</b>;', '<b>which services it is on</b>;', 'a <b>detail card</b> with synopsis and cast.'],
        p_end='It is a hybrid recommender written from scratch, with a hand-built TF-IDF and no scikit-learn or external AI: first it measures how alike titles are by their content, then it uses audience opinion to order them, and it explains every decision.',
        m_h='How it <em>decides</em>',
        m_lead='Put simply, the engine does what you would do if you knew the whole catalogue by heart.',
        steps=[('It takes each title apart', 'It turns every film or series into tags: genres, themes, who directed it, who is in it, where it comes from, the age rating, whether it is a film or a series and the keywords of its synopsis.'),
               ('It values what is rare', 'Sharing a director says far more than sharing «Drama», which thousands of titles have. Uncommon matches weigh more.'),
               ('It compares in two ways', 'It measures how alike two titles are overall and also aspect by aspect. Affinity combines both, so only what matches in the specifics and in general scores high.'),
               ('The audience sets the order', 'Then audience opinion decides the order: what the community recommends to people who liked your title moves up, and the rating helps break ties. The percentage stays the same, and for each title it tells you why it recommends it.')],
        scale_h='How to read affinity',
        scale=[('40% or more', 'Same family', ''), ('25–40%', 'Very similar', ''), ('Under 25%', 'Same style', '')],
        scale_note='«Same family» covers sequels and spin-offs.',
        decide_alt='The «How it decides» section: the weight of each tag group and why Better Call Saul is the top recommendation for Breaking Bad',
        t_h='The technical detail',
        t_items=[('Real, current data', '<code>descargar_catalogo.py</code> builds the catalogue from the TMDb API, which knows what is on each service and country thanks to JustWatch: by subscription, free with ads, to rent or to buy. Everything about a title comes in a single request, with several running in parallel and retries.'), ('Cleaning', 'With <code>pandas</code> and <code>re</code>, each title becomes groups of tags: genres, themes, direction, cast, country, age rating, type and synopsis keywords. <code>nltk</code> removes stop words and reduces words to their stem, and the language of each synopsis is detected automatically.'), ('TF-IDF engine with weights per group', 'Written by hand with <code>numpy</code>, without scikit-learn. TF-IDF makes sharing something rare, like a director, count more than something common, like «Drama». On top of that, each group of tags has its own weight:'), ('Affinity', 'It is the geometric mean of two measures: the cosine of the full vector and the aspect-by-aspect similarity. With it, the top recommendation went from around 15% to around 36%, without making the lists worse.'), ('Audience opinion', 'Two signals reorder the list. Recommendations from the TMDb community («people who liked X also liked Y») lift a title by up to 20%, more the higher it appears. The vote-adjusted rating, with the IMDb top 250 formula <code>(v·R + m·C) / (v + m)</code>, works as a small tie-breaker. The affinity percentage stays the same: the audience only changes the order.</p><p>A real example: with Breaking Bad, the top pick is Better Call Saul, which the audience also recommends.'), ('Speed', 'An inverted index compares one title with the whole catalogue in about a millisecond.'), ('Extras', 'A desktop app with <code>tkinter</code> and 42 tests with <code>unittest</code> that need no network and no key.')],
        weights=[('Genres', 3), ('Themes', 2), ('Direction', 2), ('Cast', 2), ('Synopsis', 1.5), ('Country', 1), ('Rating and format', 1.25)],
        f_h='The <em>frontend</em>',
        f_body=['A static site in plain HTML, CSS and JavaScript, with no frameworks, mobile-friendly and accessible: it works with the keyboard, has alternative texts and enough contrast, and respects <code>prefers-reduced-motion</code>.', "Cloudflare Pages doesn't run Python, so <code>exportar_web.py</code> precomputes every recommendation as JSON. The site only downloads the block it needs, about 110 KB.", 'The catalogue is split in two: the 10,000 best-known titles load first and the rest arrive in the background.', "Both versions share the same Python engine and code; the page's <code>lang</code> attribute decides which catalogue and texts it loads."],
        f_list=['<b>Your services</b>: tick the ones you use, remembered for next time, and both the recommendations and «Tonight» stick to what you can watch.', '<b>Forgiving search</b>: capitals, accents, hyphens and spaces do not matter («spiderman» finds «Spider-Man»), and it understands original and English titles («Money Heist» finds «La casa de papel»).', '<b>Explained recommendations</b>, with rating, services and a films or series filter.', '<b>«How it decides»</b>, which lights up the groups that match and includes an animated affinity meter.', '<b>«Tonight»</b>, with a free-time bar that tells you how many films from your services you have time to watch.', '<b>Home page</b> with a 3D wall of posters and ambient light that takes the colour of the chosen poster.', '<b>Language switcher</b> with 🇪🇸 ES / 🇺🇸 EN flags, and <b>share links</b> such as <code>?t=Breaking Bad</code>.'],
        rec_alt='Recommendations for Breaking Bad: the closest match, with its affinity, its rating, the «Recomendada por el público» badge and its reasons',
        mob_alt=('Home page on a phone', 'Results on a phone: Better Call Saul, recommended by the audience'),
        a_h='The <em>automation</em>',
        a_lead='A GitHub Actions workflow runs on the 1st of every month, with every change to the site or the engine, and by hand when needed:',
        a_steps=['Runs the tests.', 'Downloads the Spanish and US catalogues, both at once.', 'Checks each one with <code>comprobar_catalogo.py</code> and publishes nothing if it is incomplete.', 'Precomputes every recommendation, also in parallel.', 'Publishes to Cloudflare Pages with Wrangler.', 'Records the date with a commit.'],
        a_end='The keys are stored as GitHub secrets.',
        r_h='Three <em>challenges</em>',
        r_items=[('Combining content and audience opinion without letting popularity hide similarity', 'If the audience counted towards the percentage, the most popular titles would rise even when they were barely alike. So affinity comes only from the content and the audience only changes the order.'), ('Protecting an automatic release from incomplete data from an external API', 'TMDb sometimes returns a catalogue halfway. If it has fewer than 5,000 titles or 5% fewer than the last one published, nothing is released and the site stays as it was.'), ('Filtering by service without losing recommendations', 'With no server, the site cannot recalculate when you tick your services. So each list keeps the best of the whole catalogue plus the best of every service: the best among the ones you tick are always among the best of their own, and the site only has to filter.')],
        s_h='What it is <em>built with</em>',
        credit='Data and images from TMDb; availability from JustWatch. This product uses the TMDb API but is not endorsed or certified by TMDb. Educational project, not affiliated with or endorsed by any streaming service.',
        back='Back to the portfolio',
    ),
}


def qimg(name, lang):
    """Captura de «¿Qué veo ahora?» en el idioma de la página (la web inglesa usa la versión /en/ de la app)."""
    return 'img/qva4-%s%s' % ('en-' if lang == 'en' else '', name)


def _fig(src, w, h, alt, cls='', bar=True, eager=False, url='queveoahora.pages.dev'):
    b = ('<span class="mock-bar" aria-hidden="true"><i></i><i></i><i></i><span>%s</span></span>' % url) if bar else ''
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return '<figure class="pj-shot %s">%s<img src="%s" alt="%s" width="%d" height="%d" %s decoding="async"></figure>' % (cls, b, src, alt, w, h, load)


# vídeo de demo de «¿Qué veo ahora?»: sin sonido y sin precarga, para que no pese hasta que se pulsa
DEMO = {
    'es': ('Míralo <em>en marcha</em>', 'Una demo sin sonido: busca «spiderman», recorre las recomendaciones, «Cómo decide» y «Esta noche».',
           'Vídeo de demo de ¿Qué veo ahora?'),
    'en': ('See it <em>in action</em>', 'A silent demo: it searches «spiderman», goes through the recommendations, «How it decides» and «Tonight».',
           'Demo video of What should I watch?'),
}


def demo_html(lang):
    """Vídeo grande y apaisado en el ordenador; en el móvil, la grabación vertical (src/js/demo.js elige)."""
    h, p, label = DEMO[lang]
    f = 'img/demo-qva-%s' % lang
    attrs = 'class="pj-vid" controls muted playsinline preload="none" aria-label="%s"' % label
    return ('<section class="pj-s pj-demo"><div class="pj-w1"><h2>%s</h2><p>%s</p></div><div class="pj-w2">'
            '<video %s data-d="%s.mp4" data-dp="%s-poster.webp" data-m="%s-movil.mp4" data-mp="%s-movil-poster.webp"></video>'
            '<noscript><video %s poster="%s-poster.webp" src="%s.mp4"></video></noscript></div></section>') % (h, p, attrs, f, f, f, f, attrs, f, f)


def detail_main(lang, home, home_projects):
    t = TXT[lang]
    url = 'queveoahora.pages.dev/en/' if lang == 'en' else 'queveoahora.pages.dev'
    tags = layers_html('qva', lang, 'wk-ly pj-ly')
    steps = ''.join('<li><span class="pj-n">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, h, p) for i, (h, p) in enumerate(t['steps']))
    scale = ''.join('<li class="s%d"><b>%s</b><span>%s</span>%s</li>' % (i, a, b, ('<small>%s</small>' % c) if c else '') for i, (a, b, c) in enumerate(t['scale']))
    wmax = 3.0
    weights = ''.join('<li><span>%s</span><i style="--w:%.3f"></i><b>%s</b></li>' % (n, v / wmax, ('%g' % v).replace('.', ',') if lang == 'es' else '%g' % v)
                      for n, v in t['weights'])
    titems = ''
    for i, (h, p) in enumerate(t['t_items']):
        extra = '<ul class="pj-w">%s</ul>' % weights if i == 2 else ''
        titems += '<div class="pj-ti"><h3>%s</h3><p>%s</p>%s</div>' % (h, p, extra)
    ul = lambda items: '<ul class="pj-ul">' + ''.join('<li>%s</li>' % x for x in items) + '</ul>'
    ol = '<ol class="pj-ol">' + ''.join('<li><span>%s</span></li>' % x for x in t['a_steps']) + '</ol>'
    own, other = (QVA_WEB_EN, QVA_WEB) if lang == 'en' else (QVA_WEB, QVA_WEB_EN)
    og = '<a class="og" href="%s" target="_blank" rel="noopener noreferrer"><span>%s</span>%s</a>'
    btns = ('<div class="pj-btns"><a class="gb" href="%s" target="_blank" rel="noopener noreferrer"><span>%s</span><i>%s</i></a>%s%s</div>') % (
        own, t['open'], ic('ur', 18), og % (other, t['other'], ic('link', 18)), og % (QVA_REPO, t['code'], ic('gh', 18)))
    fbody = ''.join('<p>%s</p>' % x for x in t['f_body'])
    retos = ''.join('<li><h3>%s</h3><p>%s</p></li>' % r for r in t['r_items'])
    return (
        '<article class="pj-pg">'
        '<header class="pj-hero"><div class="pj-w1">'
        '<nav class="pj-bc" aria-label="Breadcrumb"><a href="%s">%s</a><span aria-hidden="true">/</span><a href="%s">%s</a></nav>'
        '<h1>%s</h1><p class="pj-sub">%s</p><p class="pj-lead">%s</p><p class="pj-ctx">%s</p>%s</div>'
        '<div class="pj-w2">%s</div>'
        '</header>'
        '%s'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p><p>%s</p>%s<p>%s</p></section>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p><ol class="pj-steps">%s</ol>'
        '<h3 class="pj-h3">%s</h3><ul class="pj-scale">%s</ul><p class="pj-note">%s</p></section>'
        '<div class="pj-w2">%s</div>'
        '<section class="pj-s pj-w1"><div class="pj-tech"><h2>%s</h2>%s</div></section>'
        '<section class="pj-s pj-w1"><h2>%s</h2>%s%s</section>'
        '<div class="pj-w2 pj-gal">%s<div class="pj-phones">%s%s</div></div>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p>%s<p>%s</p></section>'
        '<section class="pj-s pj-w1"><h2>%s</h2><ul class="pj-rt">%s</ul></section>'
        '<section class="pj-s pj-w1"><h2>%s</h2>%s%s'
        '<p class="pj-credit">%s</p><a class="pj-back" href="%s">%s</a></section>'
        '</article>') % (
        home, t['crumb'][0], home_projects, t['crumb'][1], t['h1'], t['sub'], t['lead'], t['ctx'], btns,
        _fig(qimg('portada-1440.webp', lang), 1440, 900, t['hero_alt'], 'pj-hero-img', eager=True, url=url),
        demo_html(lang),
        t['p_h'], t['p_body'][0], t['p_body'][1], ul(t['p_list']), t['p_end'],
        t['m_h'], t['m_lead'], steps, t['scale_h'], scale, t['scale_note'],
        _fig(qimg('como-decide-1440.webp', lang), 1440, 900, t['decide_alt'], url=url),
        t['t_h'], titems,
        t['f_h'], fbody, ul(t['f_list']),
        _fig(qimg('recomendaciones-1440.webp', lang), 1440, 900, t['rec_alt'], url=url),
        _fig(qimg('movil-600.webp', lang), 600, 1298, t['mob_alt'][0], 'pj-phone', False),
        _fig(qimg('movil-resultado-600.webp', lang), 600, 1298, t['mob_alt'][1], 'pj-phone', False),
        t['a_h'], t['a_lead'], ol, t['a_end'],
        t['r_h'], retos,
        t['s_h'], tags, btns, t['credit'], home_projects, t['back'])



# ---------------------------------------------------------------- YaComí
LAYERS['ycm_full'] = {
    'es': [('Frontend', 'React 19, TypeScript en modo estricto, Vite 8 y CSS escrito a mano, sin librería de componentes'),
           ('Datos', 'Supabase (PostgreSQL) con inicio de sesión con Google y seguridad por filas'),
           ('Servidor', 'Cloudflare Workers con archivos estáticos, en un subdominio propio'),
           ('Escáner', 'barcode-detector con ZXing compilado a WebAssembly, servido por la propia app'),
           ('Integraciones', 'Google Gemini, Open Food Facts, S-kaupat y Hevy'),
           ('Herramientas', 'oxlint, Wrangler y Git/GitHub con commits convencionales en castellano')],
    'en': [('Frontend', 'React 19, strict TypeScript, Vite 8 and hand-written CSS, with no component library'),
           ('Data', 'Supabase (PostgreSQL) with Google sign-in and row-level security'),
           ('Server', 'Cloudflare Workers with static assets, on its own subdomain'),
           ('Scanner', 'barcode-detector with ZXing compiled to WebAssembly, served by the app itself'),
           ('Integrations', 'Google Gemini, Open Food Facts, S-kaupat and Hevy'),
           ('Tooling', 'oxlint, Wrangler and Git/GitHub with conventional commits in Spanish')]}

ES.update({
    'mt_ycm': 'YaComí · Diario de comidas, web app full stack | M4rKitS.dev',
    'md_ycm': 'Web app full stack de diario de comidas: escáner de códigos de barras, IA de Gemini para describir platos y progreso de peso. React, TypeScript, Supabase y Cloudflare Workers, con demo pública sin registro.',
})
EN.update({
    'mt_ycm': 'YaComí · Food diary, full-stack web app | M4rKitS.dev',
    'md_ycm': 'Full-stack food diary web app: barcode scanner, Gemini AI to describe meals and weight progress. React, TypeScript, Supabase and Cloudflare Workers, with a public demo and no sign-up.',
})

TXT_YCM = {
    'es': dict(
        crumb=('Portfolio', 'Proyectos'),
        h1='YaComí',
        sub='Diario de comidas · web app full stack',
        lead='Tu diario de comidas, sin complicaciones. Calorías, proteína y macros en unos toques: escanea el código, describe el plato o hazle una foto, y sigue con tu día.',
        ctx='Proyecto personal hecho por mí de principio a fin: producto, UX/UI, marca, frontend, backend, base de datos, despliegue y documentación. La app está en inglés y español, y la demo abre en modo invitado, sin registro y con un mes de datos de ejemplo.',
        open='Probar demo', code='Ver código',
        hero_alt='Tres pantallas de YaComí en el móvil: Progreso, Hoy y el escáner de códigos de barras',
        p_h='El <em>problema</em>',
        p_body=['Antes llevaba mis comidas con una app nativa de iOS que hice yo en SwiftUI y SwiftData. Solo funcionaba en mi iPhone, sin sincronización y sin versión para ordenador.',
                'Decidí rehacerla desde cero como web app y revisar el producto entero: replanteé las secciones y añadí funciones nuevas en lugar de copiar la de iOS.',
                'Antes de dejar la app antigua rescaté todos sus datos. Exporté la base SwiftData del iPhone a JSON y CSV y la migré a la nube: 79 alimentos, 1.064 comidas y el historial de peso y de medidas.',
                'El resultado:'],
        p_list=['funciona en <b>cualquier móvil u ordenador</b>, todo sincronizado;',
                'se añade a la <b>pantalla de inicio</b> como una app, con manifest e iconos propios;',
                '<b>mantenerla cuesta 0 €</b>: solo usa planes gratuitos (la API gratuita de Gemini, el plan gratis de Supabase y Cloudflare Workers).'],
        u_h='Seis formas de <em>apuntar</em>',
        u_lead='Cinco secciones (Hoy, Diario, Despensa, Progreso y Perfil) y un botón central «+» para añadir; en el ordenador, menú lateral completo. Al pulsar «+» eliges cómo:',
        steps=[('Despensa', 'Eliges entre tus alimentos guardados.'),
               ('Platos y recetas', 'Un plato o receta guardado, con sus totales calculados al momento.'),
               ('Repetir', 'Vuelves a apuntar algo que comiste hace poco.'),
               ('A mano', 'Lo apuntas tú directamente.'),
               ('Con IA', 'Se lo describes, por ejemplo «un plato de lentejas con chorizo y un poco de pan». Gemini lo separa en alimentos con gramos y macros, y ajustas cada uno antes de guardar.'),
               ('Escaneando', 'Lees el código de barras del envase con la cámara.')],
        hoy_alt='Pantalla Hoy en el ordenador: calorías del día, macros y comidas, con el menú lateral',
        e_h='Un escáner <em>fiable</em>',
        e_lead='Está pensado para los supermercados finlandeses, así que busca en dos sitios a la vez y desconfía de lo que lee:',
        e_list=['busca cada código <b>en paralelo</b> en Open Food Facts (base mundial) y en S-kaupat (supermercados S-Group de Finlandia), con tiempo límite;',
                'comprueba el <b>dígito de control</b> EAN/UPC y prueba variantes del código;',
                'exige <b>dos lecturas idénticas</b> antes de fiarse de un código;',
                'usa la cámara a 1920×1080 con zoom y enfoque continuo para leer códigos pequeños;',
                'descarta las fichas de S-kaupat de relleno o con todo a cero, por ejemplo cuando los kJ no cuadran con las kcal.'],
        e_end='Si ninguna base tiene el producto, haces una foto de la tabla nutricional o subes una captura de otra app (por ejemplo, de K-Ruoka, la app de Kesko/K-Citymarket, que no tiene datos abiertos) y la IA rellena los valores. El producto se guarda con su código, así que la próxima vez aparece al instante.',
        mob_alt=('Hoja «Añadir» en el móvil: momento del día y las seis formas de apuntar', 'Escáner en el móvil: producto encontrado en Open Food Facts, listo para revisar'),
        t_h='Decisiones técnicas',
        t_items=[('Ninguna clave en el navegador', 'Las claves de Gemini y Hevy son secretos de un Cloudflare Worker, que hace de proxy autenticado: cada llamada comprueba antes la sesión de Supabase. El Worker sirve la app y una pequeña API: <code>/api/ia</code>, <code>/api/etiqueta</code>, <code>/api/producto/:ean</code> y <code>/api/hevy/*</code>.'),
                 ('Cada uno ve solo lo suyo', 'Supabase (Postgres) con inicio de sesión con Google, seguridad por filas (RLS) en todas las tablas, registros nuevos cerrados, una vista SQL de resumen diario y migraciones SQL versionadas.'),
                 ('Capa de datos intercambiable', 'Una misma interfaz despacha a Supabase (usuario real) o a <code>localStorage</code> (invitado). Así el modo invitado reutiliza todas las pantallas sin tocarlas.'),
                 ('El historial no se reescribe', 'Cada comida guarda una copia de sus valores por 100 g, así que editar un alimento no cambia lo que ya apuntaste, salvo que lo pidas.'),
                 ('IA gratuita y robusta', 'Gemini devuelve JSON estructurado. Si un modelo responde 503 o está saturado, el Worker prueba otros de reserva.'),
                 ('Despliegues sin pantallas rotas', 'Si tras publicar una versión nueva el navegador pide un archivo antiguo, la app se recarga sola una vez (<code>vite:preloadError</code>, con protección contra bucles).')],
        f_h='Lo que <em>hace</em>',
        f_list=['<b>En inglés y español</b>: sigue el idioma del navegador y se cambia con las banderas de la pantalla Hoy; cambian también las fechas, los números, las respuestas de la IA y los datos de ejemplo.',
                '<b>Progreso</b>: tendencia de peso suavizada en lugar del ruido de cada día, ritmo semanal calculado según la báscula y según lo que comes (balance frente a mantenimiento), peso objetivo con fecha estimada y gráficas de peso y de calorías de la semana.',
                '<b>Objetivos</b> de calorías (mínimo y máximo), proteína, carbohidratos y grasas, y un diario con los totales de cada día coloreados según el objetivo.',
                '<b>Integración con Hevy</b>, la app de entrenamiento: tus entrenos aparecen junto a la alimentación, solo lectura.',
                '<b>Racha diaria</b>, medidas corporales y botón de deshacer.'],
        prog_alt='Pantalla Progreso en el ordenador: tendencia, ritmo semanal según la báscula y según lo que comes, objetivo y gráficas de peso y calorías',
        d_h='Diseño y <em>marca</em>',
        d_body=['Marca propia, hecha por mí: logo, símbolo, iconos de app (también maskable), favicon e imagen para redes. El diseño salió de comparar varias maquetas: estilo claro sobre crema, con petróleo y mandarina.',
                'La interfaz está pensada para el pulgar: hojas que se deslizan desde abajo, menú con iconos y el botón «+» en el centro.'],
        pal=[('Petróleo', '#073D37'), ('Mandarina', '#FF6500'), ('Crema', '#FFF6E8')],
        g_h='Modo <em>invitado</em>',
        g_lead='El modo invitado sirve para que cualquiera pueda probarla. El enlace <code>/invitado</code> entra sin registro y sin cuenta:',
        g_steps=['Arranca con un mes de datos de ejemplo inventados: 20 alimentos, 30 días de comidas, pesos, platos y medidas.',
                 'Todo se guarda solo en el navegador de esa persona (<code>localStorage</code>) y nunca toca el servidor ni los datos reales.',
                 'Tiene «Empezar de cero» y «Poner datos de ejemplo», con confirmación y botón «Deshacer».',
                 'Desactiva la IA, el lector de etiquetas, S-kaupat y Hevy, para no gastar la cuota.',
                 'Si alguien sin permiso entra con Google, le explica que puede entrar como invitado.'],
        r_h='Dos <em>retos</em>',
        r_items=[('Safari volvía a pedir permiso de cámara',
                  'En el iPhone, Safari pedía otra vez el permiso de la cámara cada vez que cambiabas de sección. La causa era un fallo de WebKit (bug 215884) que reinicia el permiso con los cambios de hash. Pasé la navegación a <code>history.pushState</code> y el permiso se mantiene.'),
                 ('Migrar 1.064 comidas sin que cambiaran de día',
                  'La app de iOS guardaba las fechas en UTC, así que las comidas cercanas a la medianoche podían caer en el día equivocado. Al migrar las corregí para que cuadraran con la medianoche local de Finlandia (UTC+2/+3) y, de paso, limpié los duplicados.')],
        s_h='Con qué está <em>hecho</em>',
        credit='Datos de productos de Open Food Facts y S-kaupat. Las capturas usan datos de ejemplo del modo invitado.',
        back='Volver al portfolio',
    ),
    'en': dict(
        crumb=('Portfolio', 'Projects'),
        h1='YaComí',
        sub='Food diary · full-stack web app',
        lead='Your food diary, without the friction. Calories, protein and macros in a few taps: scan the barcode, describe the dish or snap a photo, and get on with your day.',
        ctx='«YaComí» means «I already ate». A personal project I built end to end: product, UX/UI, brand, frontend, backend, database, deployment and documentation. The app is available in English and Spanish, and the demo opens in guest mode, with no sign-up and a month of sample data.',
        open='Try the demo', code='See the code',
        hero_alt='Three YaComí screens on a phone: Progress, Today and the barcode scanner',
        p_h='The <em>problem</em>',
        p_body=['I used to log my meals with a native iOS app I built myself in SwiftUI and SwiftData. It only worked on my iPhone, with no sync and no desktop version.',
                'I decided to rebuild it from scratch as a web app and rethink the whole product: I redesigned the sections and added new features instead of copying the iOS app.',
                'Before leaving the old app behind I rescued all its data. I exported the SwiftData database from the iPhone to JSON and CSV and migrated it to the cloud: 79 foods, 1,064 meals and the weight and body measurement history.',
                'The result:'],
        p_list=['it works on <b>any phone or computer</b>, fully synced;',
                'it can be added to the <b>home screen</b> as an app, with its own manifest and icons;',
                '<b>it costs €0 to run</b>: it only uses free plans (the free Gemini API, the Supabase free plan and Cloudflare Workers).'],
        u_h='Six ways to <em>log</em>',
        u_lead='Five sections (Today, Diary, Pantry, Progress and Profile) and a central «+» button to add; on a computer, a full side menu. Tap «+» and choose how:',
        steps=[('Pantry', 'Pick from your saved foods.'),
               ('Dishes and recipes', 'A saved dish or recipe, with its totals worked out on the spot.'),
               ('Repeat', 'Log again something you ate recently.'),
               ('By hand', 'Enter it yourself.'),
               ('With AI', 'Describe it, for example «a plate of lentils with chorizo and a bit of bread». Gemini splits it into foods with grams and macros, and you adjust each one before saving.'),
               ('Scanning', 'Read the barcode on the pack with the camera.')],
        hoy_alt='The Today screen on a computer: calories for the day, macros and meals, with the side menu',
        e_h='A <em>reliable</em> scanner',
        e_lead='It is designed for Finnish supermarkets, so it searches two places at once and does not trust what it reads at first:',
        e_list=['it looks up every code <b>in parallel</b> in Open Food Facts (worldwide database) and S-kaupat (S-Group supermarkets in Finland), with a time limit;',
                'it checks the EAN/UPC <b>check digit</b> and tries variants of the code;',
                'it requires <b>two identical reads</b> before trusting a code;',
                'it uses the camera at 1920×1080 with zoom and continuous focus to read small codes;',
                'it discards S-kaupat entries that are placeholders or all zeros, for example when the kJ do not match the kcal.'],
        e_end='If no database has the product, you take a photo of the nutrition table or upload a screenshot from another app (for example K-Ruoka, the Kesko/K-Citymarket app, which has no open data) and the AI fills in the values. The product is saved with its code, so next time it shows up instantly.',
        mob_alt=('The «Add» sheet on a phone: time of day and the six ways to log', 'The scanner on a phone: a product found in Open Food Facts, ready to review'),
        t_h='Technical decisions',
        t_items=[('No keys in the browser', 'The Gemini and Hevy keys are secrets of a Cloudflare Worker that acts as an authenticated proxy: every call checks the Supabase session first. The Worker serves the app and a small API: <code>/api/ia</code>, <code>/api/etiqueta</code>, <code>/api/producto/:ean</code> and <code>/api/hevy/*</code>.'),
                 ('Everyone sees only their own data', 'Supabase (Postgres) with Google sign-in, row-level security (RLS) on every table, new sign-ups closed, a SQL view for the daily summary and versioned SQL migrations.'),
                 ('Swappable data layer', 'One interface dispatches to Supabase (real user) or to <code>localStorage</code> (guest). That way guest mode reuses every screen without touching them.'),
                 ('History is never rewritten', 'Each meal keeps a copy of its values per 100 g, so editing a food does not change what you already logged, unless you ask it to.'),
                 ('Free, robust AI', 'Gemini returns structured JSON. If a model answers 503 or is overloaded, the Worker tries fallback models.'),
                 ('Deploys without broken screens', 'If, after a new version goes live, the browser asks for an old file, the app reloads itself once (<code>vite:preloadError</code>, with loop protection).')],
        f_h='What it <em>does</em>',
        f_list=['<b>English and Spanish</b>: it follows the browser language and switches with the flags on the Today screen; dates, numbers, the AI\'s answers and the sample data change too.',
                '<b>Progress</b>: a smoothed weight trend instead of the day-to-day noise, a weekly pace calculated from the scale and from what you eat (balance against maintenance), a target weight with an estimated date and weekly weight and calorie charts.',
                '<b>Goals</b> for calories (minimum and maximum), protein, carbs and fat, and a diary with each day\'s totals coloured against the goal.',
                '<b>Hevy integration</b>, the workout app: your workouts appear next to your food, read only.',
                '<b>Daily streak</b>, body measurements and an undo button.'],
        prog_alt='The Progress screen on a computer: trend, weekly pace from the scale and from what you eat, target and weight and calorie charts',
        d_h='Design and <em>brand</em>',
        d_body=['Its own brand, made by me: logo, symbol, app icons (maskable too), favicon and social image. The design came from comparing several mock-ups: a light style on cream, with petrol and tangerine.',
                'The interface is built for the thumb: sheets that slide up from the bottom, an icon menu and the «+» button in the middle.'],
        pal=[('Petrol', '#073D37'), ('Tangerine', '#FF6500'), ('Cream', '#FFF6E8')],
        g_h='Guest <em>mode</em>',
        g_lead='Guest mode lets anyone try it. The <code>/invitado</code> link gets in with no sign-up and no account:',
        g_steps=['It starts with a month of made-up sample data: 20 foods, 30 days of meals, weights, dishes and measurements.',
                 'Everything is stored only in that person\'s browser (<code>localStorage</code>) and never touches the server or the real data.',
                 'It has «Start from scratch» and «Load example data», with confirmation and an «Undo» button.',
                 'It turns off the AI, the label reader, S-kaupat and Hevy, so the quota is not used up.',
                 'If someone without access signs in with Google, it explains they can come in as a guest.'],
        r_h='Two <em>challenges</em>',
        r_items=[('Safari kept asking for camera permission',
                  'On the iPhone, Safari asked for camera permission again every time you changed section. The cause was a WebKit bug (215884) that resets the permission on hash changes. I moved navigation to <code>history.pushState</code> and the permission now sticks.'),
                 ('Migrating 1,064 meals without them changing day',
                  'The iOS app stored dates in UTC, so meals close to midnight could land on the wrong day. During the migration I corrected them to match local midnight in Finland (UTC+2/+3) and cleaned up duplicates along the way.')],
        s_h='What it is <em>built with</em>',
        credit='Product data from Open Food Facts and S-kaupat. The screenshots use sample data from guest mode.',
        back='Back to the portfolio',
    ),
}


def detail_ycm(lang, home, home_projects):
    t = TXT_YCM[lang]
    steps = ''.join('<li><span class="pj-n">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, h, p) for i, (h, p) in enumerate(t['steps']))
    ul = lambda items: '<ul class="pj-ul">' + ''.join('<li>%s</li>' % x for x in items) + '</ul>'
    ol = '<ol class="pj-ol">' + ''.join('<li><span>%s</span></li>' % x for x in t['g_steps']) + '</ol>'
    titems = ''.join('<div class="pj-ti"><h3>%s</h3><p>%s</p></div>' % x for x in t['t_items'])
    retos = ''.join('<li><h3>%s</h3><p>%s</p></li>' % r for r in t['r_items'])
    pal = '<ul class="pj-pal">' + ''.join('<li><i style="background:%s"></i><b>%s</b><span>%s</span></li>' % (c, n, c) for n, c in t['pal']) + '</ul>'
    og = '<a class="og" href="%s" target="_blank" rel="noopener noreferrer"><span>%s</span>%s</a>'
    btns = ('<div class="pj-btns"><a class="gb" href="%s" target="_blank" rel="noopener noreferrer"><span>%s</span><i>%s</i></a>%s</div>') % (
        ycm_demo(lang), t['open'], ic('ur', 18), og % (YCM_REPO, t['code'], ic('gh', 18)))
    url = 'yacomi.m4rkits.dev'
    return (
        '<article class="pj-pg pj-ycm">'
        '<header class="pj-hero"><div class="pj-w1">'
        '<nav class="pj-bc" aria-label="Breadcrumb"><a href="%s">%s</a><span aria-hidden="true">/</span><a href="%s">%s</a></nav>'
        '<h1>%s</h1><p class="pj-sub">%s</p><p class="pj-lead">%s</p><p class="pj-ctx">%s</p>%s</div>'
        '<div class="pj-w2">%s</div>'
        '</header>'
        '<section class="pj-s pj-w1"><h2>%s</h2>%s%s</section>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p><ol class="pj-steps">%s</ol></section>'
        '<div class="pj-w2 pj-gal">%s</div>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p>%s<p>%s</p></section>'
        '<div class="pj-w2 pj-gal"><div class="pj-phones">%s%s</div></div>'
        '<section class="pj-s pj-w1"><div class="pj-tech"><h2>%s</h2>%s</div></section>'
        '<section class="pj-s pj-w1"><h2>%s</h2>%s</section>'
        '<div class="pj-w2 pj-gal">%s</div>'
        '<section class="pj-s pj-w1"><h2>%s</h2>%s%s</section>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p>%s</section>'
        '<section class="pj-s pj-w1"><h2>%s</h2><ul class="pj-rt">%s</ul></section>'
        '<section class="pj-s pj-w1"><h2>%s</h2>%s%s'
        '<p class="pj-credit">%s</p><a class="pj-back" href="%s">%s</a></section>'
        '</article>') % (
        home, t['crumb'][0], home_projects, t['crumb'][1], t['h1'], t['sub'], t['lead'], t['ctx'], btns,
        _fig(yimg('portada-1440.webp', lang), 1440, 810, t['hero_alt'], 'pj-hero-img pj-cream', bar=False, eager=True),
        t['p_h'], ''.join('<p>%s</p>' % x for x in t['p_body']), ul(t['p_list']),
        t['u_h'], t['u_lead'], steps,
        _fig(yimg('escritorio-hoy-1440.webp', lang), 1440, 900, t['hoy_alt'], url=url),
        t['e_h'], t['e_lead'], ul(t['e_list']), t['e_end'],
        _fig(yimg('movil-anadir-600.webp', lang), 600, 1298, t['mob_alt'][0], 'pj-phone', False),
        _fig(yimg('movil-escaner-600.webp', lang), 600, 1298, t['mob_alt'][1], 'pj-phone', False),
        t['t_h'], titems,
        t['f_h'], ul(t['f_list']),
        _fig(yimg('escritorio-progreso-1440.webp', lang), 1440, 900, t['prog_alt'], url=url),
        t['d_h'], ''.join('<p>%s</p>' % x for x in t['d_body']), pal,
        t['g_h'], t['g_lead'], ol,
        t['r_h'], retos,
        t['s_h'], layers_html('ycm_full', lang, 'wk-ly pj-ly'), btns, t['credit'], home_projects, t['back'])


# ---------------------------------------------------------------- Dashboard (panel de control personal)
TXT_DSH = {
    'es': dict(
        crumb=('Portfolio', 'Proyectos'),
        h1='Dashboard',
        sub='Panel de control personal · app local',
        lead='Mi negocio freelance de desarrollo web en una sola pantalla: clientes, prospección, proyectos, calendario, recordatorios y el plan de contenido de Instagram.',
        ctx='Un proyecto personal que uso a diario, hecho de principio a fin por mí. Funciona solo en mi Mac: no hay versión en línea ni demo en vivo, y los datos de mis clientes no salen de mi ordenador. La interfaz está en castellano.',
        code='Ver el código en GitHub',
        hero_alt='Pantalla Resumen de Dashboard: cifras del negocio, tareas de la semana y próximos recordatorios, con datos de ejemplo',
        v_h='Un <em>recorrido</em> de un minuto',
        v_label='Recorrido en vídeo por Dashboard, con música de fondo',
        p_h='Por qué lo <em>hice</em>',
        p_body=['Cuando trabajas por tu cuenta, la información acaba repartida entre hojas de cálculo, notas, un calendario y tu cabeza. Quería tenerlo todo en un solo sitio, sin servicios de pago ni cuentas de terceros.',
                'Lo hice a medida de cómo trabajo yo. Me responde a cinco preguntas:'],
        p_list=['en qué punto está cada cliente o prospecto y cuál es el siguiente paso;',
                'qué negocios no tienen web y a quién escribo hoy;',
                'qué proyectos tengo entre manos;',
                'qué fechas no puedo perder;',
                'qué toca publicar hoy en Instagram.'],
        s_h='Qué <em>incluye</em>',
        s_lead='Siete secciones en el menú lateral. Todo se puede añadir, editar y borrar desde la propia pantalla.',
        s_items=[('Resumen', 'Las cifras del negocio, las tareas de la semana y los próximos recordatorios.'),
                 ('Seguimiento', 'Un tablero por etapas (prospecto, contactado, propuesta, cliente, en desarrollo y entregado) con tarjetas que se arrastran de una a otra.'),
                 ('Prospección', 'Negocios sin web a los que ofrecer una demo: los que apunto yo y una lista de instaladores importada, con filtros y seguimiento de cada empresa.'),
                 ('Proyectos', 'Clientes y proyectos propios, con su estado, tecnologías, repositorio y comentarios con fecha.'),
                 ('Calendario y recordatorios', 'Una agenda mensual donde salen solos los próximos pasos con fecha de cada tarjeta. Los recordatorios admiten repetición y avisan con una notificación del Mac.'),
                 ('Instagram', 'Qué publicar cada día, la ficha de cada publicación con vista previa, el texto con botón de copiar y las pegatinas de las historias.')],
        seg_alt='Seguimiento: tablero con las etapas Prospecto, Contactado, Propuesta, Cliente y En desarrollo, con tarjetas de negocios de ejemplo',
        pro_alt='Prospección: negocios de ejemplo con su tipo, su estado y el siguiente paso, con buscador y filtro por tipo de negocio',
        i_h='El plan de Instagram, <em>sin salir del panel</em>',
        i_lead='El plan de contenido vive en un archivo JSON que se actualiza cada semana; el panel lo lee y lo presenta:',
        i_list=['<b>Hoy</b>: lo que toca hacer ese día, con casillas para ir marcando;',
                '<b>Calendario</b> semanal y mensual con los Reels, carruseles e historias de cada día;',
                '<b>La ficha de cada publicación</b>, con vista previa de las diapositivas, el texto con botón de copiar y las pegatinas de las historias;',
                '<b>Decisiones</b> pendientes que respondo desde el propio panel.'],
        i_end='No publica nada, no se conecta a Instagram y no pide contraseñas: las historias las subo a mano.',
        fic_alt='Ficha de una publicación: tareas, paso a paso, pegatinas de las historias y vista previa de las diapositivas',
        ical_alt='Instagram, calendario mensual con los Reels, carruseles e historias de cada día',
        t_h='Decisiones técnicas',
        t_items=[('Un solo Worker para la web y la API', 'Con <code>@cloudflare/vite-plugin</code>, el Worker de Hono y la app de React funcionan juntos, tanto en desarrollo como al compilar: un proceso y un puerto.'),
                 ('La API solo acepta peticiones locales', 'Un middleware comprueba <code>Host</code> y <code>Origin</code>: solo <code>localhost</code>, <code>127.0.0.1</code> y <code>::1</code>. Así, otra web abierta en el navegador no puede leer mis datos.'),
                 ('Leer archivos desde Node, no desde el Worker', 'El runtime de Workers no lee archivos. Para mostrar el plan de Instagram hay un plugin de Vite en Node, de solo lectura, con lista blanca de extensiones, comprobación de <code>realpath</code> para no salir de la carpeta permitida, soporte de <code>Range</code> para reproducir vídeo y la misma comprobación de Host y Origin.'),
                 ('El contenido y lo que marco yo, por separado', 'El plan vive en un JSON; lo que marco (casillas, respuestas, resultados) va a la base de datos con el <code>id</code> estable de cada elemento. El JSON puede cambiar sin perder nada de lo marcado.'),
                 ('Interfaz optimista que se deshace', 'Al marcar una casilla el cambio se ve al instante; si el guardado falla, se deshace y se avisa.'),
                 ('Vocabulario compartido y validación en el servidor', 'Etapas, categorías y estados viven en un solo archivo que usan a la vez la API (para validar) y la web (para pintar). Cada <code>POST</code> y <code>PATCH</code> pasa por validadores que limpian el texto, comprueban fechas y rechazan valores fuera del vocabulario.'),
                 ('Copias de seguridad automáticas', 'Se hace una copia cada vez que arranca el servicio (se guardan las últimas 30) y otra a mano con <code>npm run copia</code>.'),
                 ('Un servicio que arranca solo', 'Un LaunchAgent de macOS inicia el panel al iniciar sesión y lo levanta si se cae. Un pequeño script revisa los recordatorios cada 30 segundos y muestra una notificación del Mac genérica, sin nombres de clientes.')],
        g_h='Todo se queda <em>en local</em>',
        g_lead='Es un panel de uso personal:',
        g_list=['para un solo usuario en una sola máquina: sin servidor público, sin cuentas y sin sincronización entre dispositivos;',
                'solo información del negocio: sin datos bancarios, gastos personales ni credenciales;',
                'ni las claves ni los datos reales están en el repositorio;',
                'las capturas y el vídeo de esta página usan datos de ejemplo inventados. Si clonas el repositorio, <code>npm run demo</code> lo arranca con esos mismos datos.'],
        s2_h='Con qué está <em>hecho</em>',
        credit='Todas las capturas y el vídeo usan datos de ejemplo inventados: negocios, personas y fechas que no existen.',
        back='Volver al portfolio',
    ),
    'en': dict(
        crumb=('Portfolio', 'Projects'),
        h1='Dashboard',
        sub='Personal control panel · local app',
        lead='My freelance web development business on one screen: clients, prospecting, projects, calendar, reminders and the Instagram content plan.',
        ctx='A personal project I use every day, built end to end by me. It runs only on my Mac: there is no online version or live demo, and my clients\' data never leaves my computer. The interface is in Spanish.',
        code='See the code on GitHub',
        hero_alt='The Overview screen of Dashboard: business figures, this week\'s tasks and upcoming reminders, with sample data',
        v_h='A <em>one-minute</em> tour',
        v_label='Video tour of Dashboard, with background music',
        p_h='Why I <em>built</em> it',
        p_body=['When you work for yourself, information ends up spread across spreadsheets, notes, a calendar and your head. I wanted everything in one place, with no paid services or third-party accounts.',
                'I built it around the way I work. It answers five questions:'],
        p_list=['where each client or prospect stands and what the next step is;',
                'which businesses have no website and who I write to today;',
                'which projects I have on the go;',
                'which dates I cannot miss;',
                'what to post on Instagram today.'],
        s_h='What\'s <em>inside</em>',
        s_lead='Seven sections in the side menu. Everything can be added, edited and deleted from the screen itself.',
        s_items=[('Overview', 'Business figures, this week\'s tasks and upcoming reminders.'),
                 ('Pipeline', 'A board by stage (prospect, contacted, proposal, client, in development and delivered) with cards you drag from one to the next.'),
                 ('Prospecting', 'Businesses with no website to offer a demo to: the ones I note down myself and an imported list of installers, with filters and follow-up for each company.'),
                 ('Projects', 'Clients and personal projects, with their status, tech stack, repository and dated comments.'),
                 ('Calendar and reminders', 'A monthly agenda where each card\'s dated next steps show up by themselves. Reminders can repeat and alert me with a Mac notification.'),
                 ('Instagram', 'What to post each day, a page for each post with a preview, the caption with a copy button and the stickers for the stories.')],
        seg_alt='Pipeline: a board with the stages Prospect, Contacted, Proposal, Client and In development, with sample business cards',
        pro_alt='Prospecting: sample businesses with their type, status and next step, with a search box and a business-type filter',
        i_h='The Instagram plan, <em>without leaving the panel</em>',
        i_lead='The content plan lives in a JSON file that is updated every week; the panel reads it and presents it:',
        i_list=['<b>Today</b>: what to do that day, with checkboxes to tick off;',
                'a weekly and monthly <b>calendar</b> with each day\'s Reels, carousels and stories;',
                '<b>a page for each post</b>, with a preview of the slides, the caption with a copy button and the stickers for the stories;',
                'pending <b>decisions</b> that I answer from the panel itself.'],
        i_end='It publishes nothing, never connects to Instagram and never asks for passwords: I upload the stories by hand.',
        fic_alt='A post\'s page: tasks, step by step, story stickers and a preview of the slides',
        ical_alt='Instagram, monthly calendar with each day\'s Reels, carousels and stories',
        t_h='Technical decisions',
        t_items=[('One Worker for the web app and the API', 'With <code>@cloudflare/vite-plugin</code>, the Hono Worker and the React app run together, both in development and in the build: one process, one port.'),
                 ('The API only accepts local requests', 'A middleware checks <code>Host</code> and <code>Origin</code>: only <code>localhost</code>, <code>127.0.0.1</code> and <code>::1</code>. That way, another website open in the browser cannot read my data.'),
                 ('Reading files from Node, not from the Worker', 'The Workers runtime cannot read files. To show the Instagram plan there is a Vite plugin running in Node, read-only, with an extension allow-list, a <code>realpath</code> check so nothing outside the allowed folder can be read, <code>Range</code> support to play video and the same Host and Origin check.'),
                 ('Content and my own marks, stored separately', 'The plan lives in a JSON file; what I mark (checkboxes, answers, results) goes into the database keyed by each element\'s stable <code>id</code>. The JSON can change without losing anything I have marked.'),
                 ('Optimistic UI that rolls back', 'Ticking a checkbox shows the change instantly; if saving fails, it is undone and I am told.'),
                 ('Shared vocabulary and server-side validation', 'Stages, categories and statuses live in one file used by the API (to validate) and the web app (to render) at once. Every <code>POST</code> and <code>PATCH</code> goes through validators that trim text, check dates and reject values outside the vocabulary.'),
                 ('Automatic backups', 'A copy is made every time the service starts (the last 30 are kept), and another by hand with <code>npm run copia</code>.'),
                 ('A service that starts by itself', 'A macOS LaunchAgent starts the panel when I log in and brings it back if it crashes. A small script checks the reminders every 30 seconds and shows a generic Mac notification, with no client names.')],
        g_h='Everything <em>stays local</em>',
        g_lead='It is a panel for personal use:',
        g_list=['for a single user on a single machine: no public server, no accounts and no syncing between devices;',
                'business information only: no banking details, personal expenses or credentials;',
                'neither keys nor real data are in the repository;',
                'the screenshots and the video on this page use invented sample data. If you clone the repository, <code>npm run demo</code> starts it with that same data.'],
        s2_h='What it is <em>built with</em>',
        credit='Every screenshot and the video use invented sample data: businesses, people and dates that do not exist.',
        back='Back to the portfolio',
    ),
}


def dsh_video(lang):
    """Vídeo de 16:10 con música lofi de fondo (pista de Zephira Music); con JavaScript arranca solo al verse, en bucle y con el sonido activo a la mitad de volumen; botón propio de silenciar (src/js/demo.js)."""
    t = TXT_DSH[lang]
    return ('<section class="pj-s pj-demo"><div class="pj-w1"><h2>%s</h2></div><div class="pj-w2">'
            '<div class="pj-vw"><video class="pj-vid pj-vid-w" controls muted loop playsinline preload="none" data-auto aria-label="%s" '
            'poster="img/demo-dashboard-hd-poster.webp" src="img/demo-dashboard-lofi.mp4"></video></div></div></section>') % (t['v_h'], t['v_label'])


# Diagrama de arquitectura de Dashboard: capas, tecnologías con su logo y las conexiones entre ellas.
# clave -> (icono de stack_icons, color sobre fondo oscuro, nombre)
_CH = {
    'react': ('react', '#61DAFB', 'React 19'), 'ts': ('typescript', '#4A9BE8', 'TypeScript'),
    'rr': ('reactrouter', '#F0585B', 'react-router'), 'css': ('css', '#A78BFA', 'CSS'),
    'pwa': ('pwa', '#B79CFF', 'PWA'), 'hono': ('hono', '#FF8A3D', 'Hono'),
    'cfw': ('cloudflareworkers', '#F9A03F', 'Cloudflare Workers'), 'node': ('nodedotjs', '#7BC66B', 'Node'),
    'd1': ('cloudflare', '#F9A03F', 'Cloudflare D1'), 'sqlite': ('sqlite', '#4DB8F0', 'SQLite'),
    'drz': ('drizzle', '#C5F74F', 'Drizzle ORM'), 'vite': ('vite', '#B07CFF', 'Vite'),
}
DSH_STACK = {
    'es': {'lead': 'Tres capas y un solo comando para levantarlas.',
           'vite': 'Un solo comando para la web y la API',
           'layers': [
               ('Interfaz', ['react', 'ts', 'rr', 'css', 'pwa'], 'Una vista por archivo, con CSS propio y variables, sin librería de interfaz. Instalable como app.', 'petición a /api · solo desde localhost'),
               ('API', ['hono', 'cfw', 'node'], 'Valida y limpia todo lo que entra. El plan de Instagram lo lee un plugin de Node, de solo lectura.', 'consultas tipadas'),
               ('Datos', ['d1', 'sqlite', 'drz'], 'Migraciones SQL versionadas.', None)],
           'term_h': 'En la terminal', 'cmds': [('npm run demo', 'el panel con datos de ejemplo'), ('npm run copia', 'copia de seguridad a mano')],
           'svc_h': 'Servicio local', 'svc': 'Arranca solo al iniciar sesión y se levanta si se cae.',
           'alt': 'Arquitectura de Dashboard: interfaz en React, API en Hono sobre Cloudflare Workers y datos en D1 con Drizzle, todo compilado con Vite.'},
    'en': {'lead': 'Three layers and one command to bring them up.',
           'vite': 'One command for the web app and the API',
           'layers': [
               ('Interface', ['react', 'ts', 'rr', 'css', 'pwa'], 'One view per file, with plain CSS and variables and no UI library. Installable as an app.', 'request to /api · localhost only'),
               ('API', ['hono', 'cfw', 'node'], 'It validates and cleans everything that comes in. The Instagram plan is read by a read-only Node plugin.', 'typed queries'),
               ('Data', ['d1', 'sqlite', 'drz'], 'Versioned SQL migrations.', None)],
           'term_h': 'In the terminal', 'cmds': [('npm run demo', 'the panel with sample data'), ('npm run copia', 'manual backup')],
           'svc_h': 'Local service', 'svc': 'It starts by itself when I log in and comes back if it crashes.',
           'alt': 'Dashboard architecture: a React interface, a Hono API on Cloudflare Workers and data in D1 with Drizzle, all built with Vite.'},
}


def _chip(k):
    icon, col, name = _CH[k]
    return ('<span class="pj-ch" style="--c:%s"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">'
            '<path fill="currentColor" d="%s"/></svg><b>%s</b></span>') % (col, _ICON[icon], name)


def dsh_stack(lang):
    t = DSH_STACK[lang]
    rows = ''
    for name, chips, note, link in t['layers']:
        rows += '<div class="pj-al"><h3>%s</h3><div class="pj-cs">%s</div><p>%s</p></div>' % (name, ''.join(_chip(c) for c in chips), note)
        if link:
            rows += '<div class="pj-ac" aria-hidden="true"><span>%s</span></div>' % link
    cmds = ''.join('<span class="pj-cmd"><span class="pj-pr">$</span> <b>%s</b> <i># %s</i></span>' % c for c in t['cmds'])
    return ('<div class="pj-w2"><div class="pj-arch" role="img" aria-label="%s">'
            '<div class="pj-rail">%s<p>%s</p></div>'
            '<div class="pj-lay">%s</div>'
            '<div class="pj-foot"><div class="pj-term"><h3>%s</h3><code>%s</code></div>'
            '<div class="pj-svc"><h3>%s</h3><p>%s</p></div></div>'
            '</div></div>') % (t['alt'], _chip('vite'), t['vite'], rows, t['term_h'], cmds, t['svc_h'], t['svc'])

def detail_dsh(lang, home, home_projects):
    t = TXT_DSH[lang]
    ul = lambda items: '<ul class="pj-ul">' + ''.join('<li>%s</li>' % x for x in items) + '</ul>'
    items = ''.join('<li><h3>%s</h3><p>%s</p></li>' % r for r in t['s_items'])
    titems = ''.join('<div class="pj-ti"><h3>%s</h3><p>%s</p></div>' % x for x in t['t_items'])
    btn = ('<div class="pj-btns"><a class="gb" href="%s" target="_blank" rel="noopener noreferrer"><span>%s</span><i>%s</i></a></div>') % (
        DSH_REPO, t['code'], ic('gh', 18))
    url = 'localhost'
    shot = lambda n, w, h, alt, **k: _fig('img/dashboard-%s-hd.webp' % n, w, h, alt, url=url, **k)
    return (
        '<article class="pj-pg pj-dsh">'
        '<header class="pj-hero"><div class="pj-w1">'
        '<nav class="pj-bc" aria-label="Breadcrumb"><a href="%s">%s</a><span aria-hidden="true">/</span><a href="%s">%s</a></nav>'
        '<h1>%s</h1><p class="pj-sub">%s</p><p class="pj-lead">%s</p><p class="pj-ctx">%s</p>%s</div>'
        '<div class="pj-w2">%s</div>'
        '</header>'
        '%s'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p><p>%s</p>%s</section>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p><ul class="pj-rt">%s</ul></section>'
        '<div class="pj-w2 pj-gal">%s%s</div>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p>%s<p>%s</p></section>'
        '<div class="pj-w2 pj-gal">%s%s</div>'
        '<section class="pj-s pj-w1"><div class="pj-tech"><h2>%s</h2>%s</div></section>'
        '<section class="pj-s pj-w1"><h2>%s</h2><p>%s</p>%s</section>'
        '<section class="pj-s pj-stk"><div class="pj-w1"><h2>%s</h2><p>%s</p></div>%s<div class="pj-w1">%s'
        '<p class="pj-credit">%s</p><a class="pj-back" href="%s">%s</a></div></section>'
        '</article>') % (
        home, t['crumb'][0], home_projects, t['crumb'][1], t['h1'], t['sub'], t['lead'], t['ctx'], btn,
        shot('resumen', 2560, 1600, t['hero_alt'], cls='pj-hero-img', eager=True),
        dsh_video(lang),
        t['p_h'], t['p_body'][0], t['p_body'][1], ul(t['p_list']),
        t['s_h'], t['s_lead'], items,
        shot('seguimiento', 2560, 1600, t['seg_alt']), shot('prospeccion', 2560, 1600, t['pro_alt']),
        t['i_h'], t['i_lead'], ul(t['i_list']), t['i_end'],
        shot('instagram-ficha', 2560, 1600, t['fic_alt']), shot('instagram-calendario', 2560, 1600, t['ical_alt']),
        t['t_h'], titems,
        t['g_h'], t['g_lead'], ul(t['g_list']),
        t['s2_h'], DSH_STACK[lang]['lead'], dsh_stack(lang), btn, t['credit'], home_projects, t['back'])


CSS = r"""
/* montón de tarjetas solapadas: cada barra asoma con el título y, al pulsarla, esa tarjeta se abre */
.pj-stack{--bh:60px;--ov:20px;gap:0}
.pj-li{position:relative}
.pj-li+.pj-li{margin-top:calc(var(--ov) * -1)}
.pj-li:nth-child(1){z-index:1}.pj-li:nth-child(2){z-index:2}.pj-li:nth-child(3){z-index:3}.pj-li:nth-child(4){z-index:4}
.wk.pj{display:block;min-height:0;padding-bottom:var(--ov);box-shadow:0 -14px 30px -24px rgba(11,31,58,.45),0 30px 50px -40px rgba(11,31,58,.55)}
.pj-li:last-child .wk.pj{padding-bottom:0}
.pj-bar{position:relative;z-index:3;display:flex;align-items:center;gap:14px;width:100%;height:var(--bh);padding:0 18px 0 22px;border:0;border-bottom:1px solid transparent;background:rgba(255,255,255,.72);font:inherit;color:inherit;text-align:left;cursor:pointer;transition:background .3s,border-color .3s}
.is-open .pj-bar{border-bottom-color:#DCE3EE}
.pj-bar:hover{background:#fff}
.pj-bar:focus-visible{outline:2px solid var(--acc);outline-offset:-4px;border-radius:30px}
.pj-dots{display:flex;gap:7px;flex:none}
.pj-dots i{width:11px;height:11px;border-radius:50%}
.pj-dots i:nth-child(1){background:#FF6159}.pj-dots i:nth-child(2){background:#FFBD2E}.pj-dots i:nth-child(3){background:#28C941}
.pj-bt{flex:1;min-width:0;max-width:520px;margin:0 auto;display:flex;justify-content:center;align-items:baseline;gap:10px;padding:7px 18px;border-radius:99px;background:#EEF2F8;border:1px solid #DFE5EF;white-space:nowrap;overflow:hidden}
.pj-bt b{font-weight:600;font-size:.97rem;color:var(--ink)}
.pj-bt span{min-width:0;overflow:hidden;text-overflow:ellipsis;font-size:.88rem;color:#566579}
.pj-chev{display:grid;place-items:center;flex:none;width:34px;height:34px;border-radius:50%;background:#fff;border:1px solid #DFE5EF;color:var(--ink);transition:transform .45s cubic-bezier(.2,.7,.2,1),background .3s,color .3s}
.pj-bar:hover .pj-chev{background:var(--ink);color:#fff}
.is-open .pj-chev{transform:rotate(180deg)}
.pj-pane{display:grid;grid-template-rows:0fr;transition:grid-template-rows .6s cubic-bezier(.2,.7,.2,1)}
.pj-peekw{display:grid;grid-template-rows:1fr;transition:grid-template-rows .6s cubic-bezier(.2,.7,.2,1)}
.is-open .pj-peekw{grid-template-rows:0fr}
.pj-peek{position:relative;display:flex;gap:14px;padding:18px 22px 22px;overflow:hidden;cursor:pointer;transition:opacity .35s;-webkit-mask-image:linear-gradient(90deg,#000 86%,transparent);mask-image:linear-gradient(90deg,#000 86%,transparent)}
.is-open .pj-peek{opacity:0}
.pj-peek img{flex:none;display:block;width:auto;height:150px;border-radius:12px;box-shadow:0 14px 24px -16px rgba(11,31,58,.55),0 0 0 1px rgba(11,31,58,.08);transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.pj-li:not(.is-open):hover .pj-peek img{transform:translateY(-4px)}
.pj-li:not(.is-open):hover .pj-peek img:nth-child(2){transition-delay:.04s}.pj-li:not(.is-open):hover .pj-peek img:nth-child(3){transition-delay:.08s}.pj-li:not(.is-open):hover .pj-peek img:nth-child(4){transition-delay:.12s}
.is-open .pj-pane{grid-template-rows:1fr}
.pj-in{min-height:0;overflow:hidden}
.pj-grid{display:grid;grid-template-columns:minmax(0,1fr);opacity:0;transform:translateY(-10px);transition:opacity .35s,transform .5s cubic-bezier(.2,.7,.2,1)}
.is-open .pj-grid{opacity:1;transform:none;transition-delay:.12s}
@media(min-width:700px){.pj-grid{grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr);min-height:330px}}
.pj-li:not(.is-open) .wk.pj{background:linear-gradient(140deg,#F8FAFD,#EEF3FB)}
a.wk-vis{text-decoration:none}
.wk.pj::before{top:var(--bh)}
.pj-nobar{background:#FFF6E8}
.pj-nobar img{display:block}
@media(max-width:699px){.pj-peek{gap:10px;padding:14px 16px 18px}.pj-peek img{height:110px;border-radius:10px}.pj-stack{--bh:54px;--ov:18px}.pj-bar{padding:0 12px 0 16px;gap:10px}.pj-bt{padding:6px 12px;justify-content:flex-start}.pj-bt span{display:none}.pj-chev{width:30px;height:30px}}
@media(prefers-reduced-motion:reduce){.pj-pane,.pj-grid,.pj-chev,.pj-peekw,.pj-peek,.pj-peek img{transition:none}}
html:not(.js) .pj-pane{grid-template-rows:1fr}
html:not(.js) .pj-peekw{grid-template-rows:0fr}
html:not(.js) .pj-grid{opacity:1;transform:none}
.pj-init .pj-pane,.pj-init .pj-grid,.pj-init .pj-chev,.pj-init .pj-peekw,.pj-init .pj-peek{transition:none !important}
html[data-theme=dark] .pj-bar{background:rgba(15,26,48,.8)}
html[data-theme=dark] .is-open .pj-bar{border-bottom-color:rgba(255,255,255,.1)}
html[data-theme=dark] .pj-bt{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.12)}
html[data-theme=dark] .pj-bt span{color:var(--muted)}
html[data-theme=dark] .pj-chev{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)}
html[data-theme=dark] .pj-li:not(.is-open) .wk.pj{background:linear-gradient(140deg,#0F1A30,#12244A)}
/* proyectos propios: sección de la portada (misma tarjeta que en desarrollo web) */
.pjl{margin-top:44px}
.pj .wk-m{margin:0;font:inherit}
.pj a.wk-t{text-decoration:none}
.pj a.wk-t:focus-visible{outline:2px solid var(--acc);outline-offset:4px;border-radius:6px}
/* con qué está hecho: filas por capas en lugar de etiquetas */
.wk-ly{display:grid;width:100%;max-width:31em;border-top:1px solid #DCE3EE}
.wk-ly .r{display:grid;grid-template-columns:6.6em minmax(0,1fr);gap:14px;padding:9px 0;border-bottom:1px solid #DCE3EE;font-size:.95rem;line-height:1.45;text-align:left}
.wk-ly b{font-weight:600;color:var(--ink)}
.wk-ly .r>span{color:#566579}
.pj-ly{max-width:none;margin-bottom:6px}
.pj-ly .r{grid-template-columns:8.6em minmax(0,1fr);padding:14px 0;font-size:1.04rem}
@media(max-width:520px){.wk-ly.pj-ly .r{grid-template-columns:minmax(0,1fr);gap:3px;padding:12px 0}}
@media(max-width:420px){.wk-ly .r{grid-template-columns:5.6em minmax(0,1fr);gap:10px}}
html[data-theme=dark] .wk-ly,html[data-theme=dark] .wk-ly .r{border-color:rgba(255,255,255,.12)}
html[data-theme=dark] .wk-ly .r>span{color:var(--muted)}
.pj-act{display:flex;flex-direction:column;align-items:flex-start;gap:16px;margin-top:10px}
.pj-act .wk-cta{margin-top:0;text-decoration:none}
.pj-lks{display:flex;flex-wrap:wrap;gap:10px}
.pj-lk{display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 18px 0 15px;border-radius:99px;border:1.5px solid #C9D3E3;background:rgba(255,255,255,.75);color:var(--ink);font-weight:500;font-size:.95rem;text-decoration:none;transition:border-color .25s,color .25s,background .25s}
.pj-lk:hover{border-color:#2457E6;color:#1B46C8;background:#fff}
.pj-lk svg{width:16px;height:16px;flex:none}
.pj-lk img{width:20px;height:15px;flex:none;border-radius:3px;box-shadow:0 0 0 1px rgba(11,31,58,.12)}
@media(max-width:560px){.pj-act{align-self:stretch;align-items:stretch;gap:10px}.pj-act .wk-cta{justify-content:space-between}.pj-lks{display:grid;grid-template-columns:1fr;gap:10px}.pj-lk{justify-content:center;height:46px}}
@media(hover:hover){.wk.pj:hover{transform:translateY(-6px);border-color:#C5D2EC;box-shadow:0 46px 70px -44px rgba(27,70,200,.55)}
.wk.pj:hover::before{opacity:1}
.wk.pj:hover .wk-mock{transform:perspective(1200px) rotateY(-2deg) rotateX(1deg) translateY(-4px) scale(1.02)}
.wk.pj:hover .wk-cta{color:#fff;border-color:var(--c1);box-shadow:0 18px 30px -14px rgba(27,70,200,.8)}
.wk.pj:hover .wk-cta::before{transform:translateX(0)}
.wk.pj:hover .wk-cta i{background:#fff;color:#1B46C8;transform:rotate(45deg)}}
@media(prefers-reduced-motion:reduce){.wk.pj:hover{transform:none}}
/* página de detalle de un proyecto */
.pj-pg{padding-top:clamp(120px,12vw,164px)}
.pj-w1{max-width:780px;margin-left:auto;margin-right:auto;padding-left:clamp(18px,4vw,28px);padding-right:clamp(18px,4vw,28px)}
.pj-w2{max-width:1080px;margin-left:auto;margin-right:auto;padding-left:clamp(18px,4vw,32px);padding-right:clamp(18px,4vw,32px)}
.pj-bc{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px;font-size:.92rem;color:var(--muted)}
.pj-bc a{color:var(--muted);text-decoration:none}.pj-bc a:hover{color:var(--acc)}
.pj-hero h1{margin:0 0 6px;font-size:clamp(2.6rem,7vw,4.4rem);line-height:1.04;font-weight:600;letter-spacing:-.015em;color:var(--ink)}
.pj-sub{margin:0 0 18px;font-size:clamp(1.15rem,2.4vw,1.4rem);font-weight:500;color:var(--acc)}
.pj-lead{margin:0 0 10px;font-size:clamp(1.12rem,2.2vw,1.3rem);line-height:1.55;color:var(--ink)}
.pj-ctx{margin:0;font-size:1rem;line-height:1.6;color:var(--muted)}
.pj-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.pj-btns .gb i,.pj-btns .og svg{display:grid;place-items:center}
.pj-btns .gb svg,.pj-btns .og svg{width:18px;height:18px}
.pj-hero .pj-w2{margin-top:clamp(34px,5vw,54px)}
.pj-shot{margin:0;overflow:hidden;border-radius:20px;background:#0b0c10;box-shadow:0 40px 70px -40px rgba(11,31,58,.6),0 0 0 1px rgba(11,31,58,.08)}
.pj-shot .mock-bar{display:flex}
.pj-shot img{display:block;width:100%;height:auto}
.pj-s{padding-top:clamp(48px,7vw,76px)}
.pj-s>:last-child{margin-bottom:0}
.pj-s h2,.pj-hero h1{text-wrap:balance}
.pj-s h2{margin:0 0 16px;font-size:clamp(1.9rem,4vw,2.6rem);line-height:1.1;font-weight:600;color:var(--ink)}
.pj-s p{margin:0 0 14px;font-size:1.06rem;line-height:1.7;color:var(--muted)}
.pj-s b{font-weight:600;color:var(--ink)}
.pj-arch{display:grid;grid-template-columns:minmax(0,1fr);gap:clamp(14px,2.4vw,22px);margin-top:clamp(26px,4vw,38px);padding:clamp(20px,3.4vw,34px);border-radius:26px;background:radial-gradient(900px 420px at 100% 0,rgba(79,140,255,.28),transparent 60%),linear-gradient(160deg,#16367F,#0B1F3A 72%);color:#fff;box-shadow:0 30px 60px -34px rgba(11,31,58,.7);overflow:hidden}
.pj-arch h3{margin:0}
.pj-ch{display:inline-flex;align-items:center;gap:10px;padding:10px 14px 10px 12px;border-radius:14px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);color:var(--c,#fff);transition:transform .25s ease,background .25s ease,border-color .25s ease}
.pj-ch b{font-size:.98rem;font-weight:600;color:#fff;white-space:nowrap}
.pj-ch:hover{transform:translateY(-3px);background:rgba(255,255,255,.13);border-color:var(--c,#fff)}
.pj-rail{display:flex;align-items:center;flex-wrap:wrap;gap:12px 18px;padding:14px 18px;border-radius:18px;background:linear-gradient(180deg,rgba(176,124,255,.22),rgba(176,124,255,.05));border:1px dashed rgba(176,124,255,.55)}
.pj-rail p{margin:0;flex:1 1 220px;font-size:.98rem;line-height:1.5;color:#D9E3F8}
.pj-lay{display:flex;flex-direction:column;min-width:0}
.pj-al{padding:18px 20px;border-radius:18px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12)}
.pj-al h3{margin-bottom:12px;font-size:.78rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#7DD3FC}
.pj-cs{display:flex;flex-wrap:wrap;gap:10px}
.pj-al p{margin:14px 0 0;font-size:.98rem;line-height:1.55;color:#C9D6EC;text-wrap:pretty}
.pj-ac{position:relative;height:56px;margin-left:34px;border-left:2px dashed rgba(125,211,252,.5)}
.pj-ac span{position:absolute;left:18px;top:50%;transform:translateY(-50%);font:500 .84rem/1.2 ui-monospace,SFMono-Regular,Menlo,monospace;color:#9DBBFF}
.pj-ac::after{content:"";position:absolute;left:-6px;top:0;width:10px;height:10px;border-radius:50%;background:#7DD3FC;box-shadow:0 0 14px 2px rgba(125,211,252,.8);animation:pj-flow 2.4s linear infinite}
@keyframes pj-flow{0%{transform:translateY(-4px);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateY(50px);opacity:0}}
.pj-foot{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:16px}
.pj-term,.pj-svc{padding:18px 20px;border-radius:18px;border:1px solid rgba(255,255,255,.12)}
.pj-term{background:rgba(2,8,22,.55)}
.pj-svc{background:rgba(255,255,255,.05)}
.pj-term h3,.pj-svc h3{margin-bottom:10px;font-size:.78rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#7DD3FC}
.pj-arch .pj-term code{display:block;padding:0;border-radius:0;background:none;font:500 .92rem/1.9 ui-monospace,SFMono-Regular,Menlo,monospace;color:#C9D6EC;overflow-x:auto}
.pj-cmd{display:block;white-space:nowrap}
.pj-arch .pj-term code b{color:#fff;font-weight:600}.pj-arch .pj-term code i{font-style:normal;color:#7C8DB0}.pj-pr{color:#5EEAD4}
.pj-svc p{margin:0;font-size:.98rem;line-height:1.55;color:#C9D6EC}
.pj-stk .pj-credit{margin-top:22px}
@media(max-width:800px){.pj-foot{grid-template-columns:minmax(0,1fr)}}
@media(max-width:700px){.pj-cmd{white-space:normal}.pj-arch .pj-term code i{display:block;padding-left:1.4em;line-height:1.5;margin-bottom:6px}}
@media(max-width:480px){.pj-ac span{font-size:.78rem}.pj-ch b{font-size:.92rem}.pj-ch{padding:9px 12px 9px 10px}}
@media(prefers-reduced-motion:reduce){.pj-ac::after{animation:none;opacity:1;top:calc(50% - 5px)}.pj-ch{transition:none}}
.pj-s code,.pj-tech code{font:500 .9em/1 ui-monospace,SFMono-Regular,Menlo,monospace;padding:2px 6px;border-radius:6px;background:rgba(36,87,230,.08);color:var(--ink)}
.pj-ul{list-style:disc;margin:0 0 16px;padding-left:1.2em;display:grid;gap:8px;color:var(--muted);font-size:1.06rem;line-height:1.6}
.pj-ul li::marker{color:var(--acc)}
.pj-steps{list-style:none;margin:22px 0 0;padding:0;display:grid;gap:14px}
@media(min-width:700px){.pj-steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
.pj-steps li{padding:20px 22px;border-radius:20px;background:var(--card);border:1px solid var(--line)}
.pj-n{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--ink);color:#fff;font-weight:600}
.pj-steps h3{margin:14px 0 6px;font-size:1.12rem;font-weight:600;color:var(--ink)}
.pj-steps p{margin:0;font-size:.98rem;line-height:1.6}
.pj-h3{margin:34px 0 12px;font-size:1.2rem;font-weight:600;color:var(--ink)}
.pj-scale{list-style:none;margin:0;padding:0;display:grid;gap:10px}
@media(min-width:700px){.pj-scale{grid-template-columns:repeat(3,minmax(0,1fr))}}
.pj-scale li{display:grid;align-content:center;gap:2px;padding:16px 18px;border-radius:16px;border:1px solid var(--line);background:var(--card)}
.pj-note{margin:12px 0 34px !important;font-size:.95rem !important}
.pj-scale b{font-size:1.25rem;font-weight:600;color:var(--acc)}
.pj-scale span{font-weight:600;color:var(--ink)}
.pj-tech{padding:clamp(22px,4vw,36px);border-radius:26px;background:linear-gradient(160deg,#16367F,#0B1F3A 70%);color:#fff}
.pj-tech h2{color:#fff}
.pj-ti{padding:16px 0;border-top:1px solid rgba(255,255,255,.12)}
.pj-ti:first-of-type{border-top:0;padding-top:4px}
.pj-ti h3{margin:0 0 6px;font-size:1.08rem;font-weight:600;color:#7DD3FC}
.pj-tech p{margin:0;font-size:1rem;line-height:1.65;color:#C9D6EC}
.pj-tech code{background:rgba(255,255,255,.1);color:#fff}
.pj-w{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px}
.pj-w li{display:grid;grid-template-columns:minmax(96px,120px) 1fr 36px;align-items:center;gap:12px;font-size:.95rem;color:#C9D6EC}
.pj-w i{display:block;height:8px;border-radius:99px;background:linear-gradient(90deg,#38BDF8,#2457E6);width:calc(var(--w) * 100%)}
.pj-w b{color:#fff;font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.pj-gal{display:grid;gap:22px;margin-top:clamp(34px,5vw,48px)}
.pj-phones{display:flex;justify-content:center;gap:clamp(14px,4vw,40px)}
.pj-phone{width:min(46%,300px);border-radius:30px;border:6px solid #0B1F3A;background:#0B1F3A}
.pj-phone img{border-radius:24px}
.pj-ol{margin:0 0 16px;padding:0;list-style:none;counter-reset:pj;display:grid;gap:10px}
.pj-ol li{counter-increment:pj;display:grid;grid-template-columns:34px 1fr;align-items:center;gap:14px;padding:12px 16px;border-radius:16px;background:var(--card);border:1px solid var(--line);color:var(--ink);font-size:1.02rem;line-height:1.5}
.pj-ol li::before{content:counter(pj);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:linear-gradient(140deg,#2457E6,#38BDF8);color:#fff;font-weight:600}
.pj-rt{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:14px}
@media(min-width:700px){.pj-rt{grid-template-columns:repeat(2,minmax(0,1fr))}}
.pj-rt li{position:relative;padding:22px 22px 20px;border-radius:20px;background:var(--card);border:1px solid var(--line);overflow:hidden}
.pj-rt li::before{content:"";position:absolute;left:0;top:0;right:0;height:3px;background:linear-gradient(90deg,#2457E6,#38BDF8)}
.pj-rt li{transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s,border-color .3s}
.pj-rt li::before{transition:height .35s cubic-bezier(.2,.7,.2,1)}
.pj-rt li::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;background:radial-gradient(120% 90% at 0 0,rgba(36,87,230,.1),transparent 62%);transition:opacity .45s}
.pj-rt li>*{position:relative;z-index:1}
.pj-rt h3{transition:color .3s}
@media(hover:hover){.pj-rt li:hover{transform:translateY(-5px);border-color:rgba(36,87,230,.38);box-shadow:0 24px 36px -24px rgba(11,31,58,.5)}.pj-rt li:hover::before{height:5px}.pj-rt li:hover::after{opacity:1}.pj-rt li:hover h3{color:#2457E6}
html[data-theme=dark] .pj-rt li:hover{border-color:rgba(106,150,255,.5);box-shadow:0 24px 36px -24px rgba(0,0,0,.75)}html[data-theme=dark] .pj-rt li:hover h3{color:#9DBBFF}}
@media(prefers-reduced-motion:reduce){.pj-rt li,.pj-rt li::before,.pj-rt li::after,.pj-rt h3{transition:none}.pj-rt li:hover{transform:none}}
.pj-rt h3{margin:0 0 8px;font-size:1.1rem;line-height:1.35;font-weight:600;color:var(--ink)}
.pj-rt p{margin:0;font-size:.98rem;line-height:1.6}
@media(min-width:700px){.pj-rt li:last-child:nth-child(odd){grid-column:1/-1}}
.pj-d2{margin-top:8px !important;color:#566579 !important}
html[data-theme=dark] .pj-d2{color:var(--muted) !important}
.pj-cream{background:#FFF6E8}
.pj-pal{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.pj-pal li{display:grid;gap:2px;padding:12px;border-radius:18px;background:var(--card);border:1px solid var(--line)}
.pj-pal i{display:block;height:64px;border-radius:12px;margin-bottom:8px;box-shadow:inset 0 0 0 1px rgba(11,31,58,.1)}
.pj-pal b{font-weight:600;color:var(--ink)}
.pj-pal span{font:500 .85rem/1.3 ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--muted)}
.pj-demo{text-align:center}
.pj-vid{display:block;width:100%;height:auto;aspect-ratio:16/10;margin:22px auto 0;border-radius:20px;background:#0b0c10;box-shadow:0 40px 70px -40px rgba(11,31,58,.6),0 0 0 1px rgba(11,31,58,.08)}
@media(max-width:700px){.pj-vid{width:min(88%,330px);aspect-ratio:600/1298;border:6px solid #0B1F3A;border-radius:34px}}
html:not(.js) video[data-d]{display:none}
.pj-dsh .pj-w1{max-width:960px}
.pj-dsh .pj-hero h1{margin-left:-.05em}
.pj-dsh .pj-demo{text-align:left}.pj-dsh .pj-demo h2{margin-bottom:26px}
.pj-s p,.pj-s li,.pj-ctx,.pj-lead{text-wrap:balance}
.pj-vid-w{width:100%;aspect-ratio:16/10;border:0;border-radius:20px}.pj-vw{position:relative}
.pj-vid-w::-webkit-media-controls-volume-slider,.pj-vid-w::-webkit-media-controls-mute-button,.pj-vid-w::-webkit-media-controls-volume-control-container{display:none}
.pj-mute{position:absolute;top:12px;right:12px;z-index:2;width:42px;height:42px;border:0;border-radius:50%;display:grid;place-items:center;background:rgba(11,31,58,.72);color:#fff;cursor:pointer;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);transition:background .2s,transform .2s}
.pj-mute:hover{background:rgba(11,31,58,.92);transform:scale(1.06)}
.pj-mute:focus-visible{outline:2px solid #fff;outline-offset:2px}
.pj-mute svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.pj-mute .off{display:none}.pj-mute[aria-pressed=true] .on{display:none}.pj-mute[aria-pressed=true] .off{display:block}
@media(max-width:700px){.pj-vid-w{width:100%;aspect-ratio:16/10;border:0;border-radius:16px}}
.pj-credit{margin-top:28px !important;padding-top:16px;border-top:1px solid var(--line);font-size:.9rem !important;color:var(--muted)}
.pj-back{display:inline-block;margin-top:6px;color:var(--acc);font-weight:500;text-decoration:none}
.pj-back:hover{text-decoration:underline;text-underline-offset:3px}
html[data-theme=dark] .pj-lk{color:var(--ink);background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.2)}
html[data-theme=dark] .pj-lk:hover{color:#7DD3FC;border-color:#7DD3FC;background:rgba(255,255,255,.08)}
html[data-theme=dark] .pj-n{background:var(--acc)}
html[data-theme=dark] .pj-phone{border-color:#1E2A44;background:#1E2A44}
/* proyecto abierto que se reproduce solo (project-media.js): vídeo o pasada de capturas dentro del marco */
.pj-vw{position:relative;display:grid;min-width:0}
@media(max-width:699px){.pj-vw{order:-1}}
.pv{position:relative;display:block;width:100%;overflow:hidden}
.pv img{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;object-position:top}
.pv video,.pv .pv-s{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;object-position:top;opacity:0;transition:opacity .7s ease;background:rgb(255,255,255)}
.pv video.on,.pv .pv-s.on{opacity:1}
.pv-p{position:absolute;left:0;bottom:0;z-index:3;height:3px;width:0;background:linear-gradient(90deg,rgb(36,87,230),rgb(56,189,248))}
.pv-b{position:absolute;right:calc(clamp(18px,3vw,36px) + 14px);bottom:calc(clamp(18px,3vw,36px) + 14px);z-index:4;display:grid;place-items:center;width:36px;height:36px;padding:0;border-radius:50%;border:1px solid rgba(255,255,255,.55);background:rgba(11,31,58,.72);color:rgb(255,255,255);cursor:pointer;opacity:0;transform:translateY(6px);transition:opacity .3s,transform .3s,background .25s;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.pj-vw:hover .pv-b,.pv-b:focus-visible{opacity:1;transform:none}
.pv-b:hover{background:rgb(36,87,230)}
.pv-b:focus-visible{outline:2px solid rgb(56,189,248);outline-offset:2px}
.pv-b svg{width:15px;height:15px;fill:currentColor}
.pv-b .pl{display:none}.pj-vw.paused .pv-b .pl{display:block}.pj-vw.paused .pv-b .pa{display:none}
@media(max-width:699px){.pv-b{right:calc(22px + 12px);bottom:12px}}
@media(hover:none){.pv-b{opacity:1;transform:none}}
"""
