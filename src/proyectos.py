# -*- coding: utf-8 -*-
"""Proyectos propios del portfolio: tarjeta en la portada y página de detalle de cada proyecto (ES y EN).
Todas las cifras salen del resumen del proyecto que dio Marcos; no se añade ninguna que no esté ahí."""
from common import ES, EN, ic, GH

QVA = '1-aire-que-veo-ahora.html'   # se sustituye por /proyectos/que-veo-ahora/ o /en/projects/que-veo-ahora/
QVA_WEB = 'https://queveoahora.pages.dev'          # versión en castellano (Netflix España)
QVA_WEB_EN = 'https://queveoahora.pages.dev/en/'   # versión en inglés (Netflix USA)
QVA_REPO = 'https://github.com/M4rKitS/recomendador-netflix'
# Con qué está hecho cada proyecto, por capas (sustituye a las etiquetas sueltas)
LAYERS = {
    'qva': {'es': [('Motor', 'Sistema de recomendación híbrido con Python, pandas, numpy, NLTK y TF-IDF'),
                   ('Web', 'HTML, CSS y JavaScript sin frameworks, bilingüe con i18n'),
                   ('Despliegue', 'GitHub Actions y Cloudflare Pages')],
            'en': [('Engine', 'Hybrid recommender system with Python, pandas, numpy, NLTK and TF-IDF'),
                   ('Web', 'HTML, CSS and JavaScript with no frameworks, bilingual with i18n'),
                   ('Deployment', 'GitHub Actions and Cloudflare Pages')]},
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
    'pj_title': 'Mis <em>proyectos</em>',
    'qva_t': '¿Qué veo ahora?',
    'qva_d': 'Dime una película o serie que te encantó y te digo qué ver esta noche en Netflix, y por qué.',
    'qva_d2': 'Un motor híbrido que junta el parecido por contenido y la opinión del público, en dos versiones: en castellano con el catálogo de Netflix España y en inglés con el de Netflix USA.',
    'qva_cta': 'Ver proyecto', 'qva_web': 'Netflix España', 'qva_web_en': 'Netflix USA', 'qva_code': 'GitHub',
    'mt_qva': '¿Qué veo ahora? · Recomendador de Netflix con Python | M4rKitS.dev',
    'md_qva': 'Proyecto de Python Avanzado: un recomendador híbrido que busca en el catálogo real de Netflix España o de Netflix USA los títulos más parecidos al que te gustó, deja que la opinión del público decida el orden y te explica por qué.',
})
EN.update({
    'pj_title': 'My <em>projects</em>',
    'qva_t': '¿Qué veo ahora?',
    'qva_d': "Tell me a film or series you loved and I'll tell you what to watch tonight on Netflix, and why.",
    'qva_d2': 'A hybrid engine that combines content similarity with audience opinion, in two versions: Spanish with the Netflix Spain catalogue and English with the Netflix USA one.',
    'qva_cta': 'See project', 'qva_web': 'Netflix Spain', 'qva_web_en': 'Netflix USA', 'qva_code': 'GitHub',
    'mt_qva': '¿Qué veo ahora? · Netflix recommender in Python | M4rKitS.dev',
    'md_qva': 'Advanced Python project: a hybrid recommender that searches the real Netflix Spain or Netflix USA catalogue for the titles closest to the one you liked, lets audience opinion set the order and tells you why.',
})


def _ext(href, label, cls, icon='ur', flag=None):
    pic = '<img src="img/flags/%s.svg" alt="" width="20" height="15">' % flag if flag else ic(icon, 16)
    return '<a class="%s" href="%s" target="_blank" rel="noopener noreferrer">%s<span>%s</span></a>' % (cls, href, pic, label)


def card_html(lang):
    """Tarjeta del proyecto en la portada: misma pieza visual que las de /desarrollo-web/, con enlace a su página
    y botones a las dos webs (primero la del idioma de la página) y al repositorio. La tarjeta entera lleva a la página de detalle."""
    es_web = _ext(QVA_WEB, '%(qva_web)s', 'pj-lk', flag='es')
    en_web = _ext(QVA_WEB_EN, '%(qva_web_en)s', 'pj-lk', flag='us')
    webs = en_web + es_web if lang == 'en' else es_web + en_web
    return (
        '<ul class="wl pjl"><li><article class="wk pj">'
        '<a class="pj-cover" href="' + QVA + '" tabindex="-1" aria-hidden="true"></a>'
        '<span class="wk-wm" aria-hidden="true">01</span>'
        '<div class="wk-body">'
        '<h3 class="wk-m"><a class="wk-t" href="' + QVA + '">%(qva_t)s</a><span class="wk-d">%(qva_d)s</span>'
        '<span class="wk-d pj-d2">%(qva_d2)s</span></h3>'
        + layers_html('qva', lang) +
        '<div class="pj-act"><a class="wk-cta" href="' + QVA + '"><span>%(qva_cta)s</span><i>' + ic('ur', 18) + '</i></a>'
        + '<span class="pj-lks">' + webs + _ext(QVA_REPO, '%(qva_code)s', 'pj-lk', 'gh') + '</span></div></div>'
        '<span class="wk-vis" aria-hidden="true"><span class="wk-mock"><span class="mock-bar"><i></i><i></i><i></i><span>queveoahora.pages.dev</span></span>'
        '<img src="img/qva2-portada-1000.webp" alt="" width="1000" height="625" loading="lazy"></span></span>'
        '</article></li></ul>') % {k: ES[k] for k in ('qva_t', 'qva_d', 'qva_d2', 'qva_cta', 'qva_web', 'qva_web_en', 'qva_code')}


# ---------------------------------------------------------------- página de detalle
TXT = {
    'es': dict(
        crumb=('Portfolio', 'Proyectos'),
        h1='¿Qué veo <em>ahora</em>?',
        sub='Recomendador de Netflix con Python',
        lead='Dime una película o serie que te encantó y te digo qué ver esta noche en Netflix, y por qué. En castellano con el catálogo de Netflix España y en inglés con el de Netflix USA.',
        ctx='Proyecto de portfolio del módulo de Python Avanzado del Máster Full Stack de Conquer Blocks.',
        open='Abrir la web', other='Versión en inglés', code='Ver el código en GitHub',
        hero_alt='Portada de ¿Qué veo ahora?: una pared de carteles, el selector de idioma con banderas, el buscador y sugerencias para empezar',
        facts=[('~9.000', 'títulos en Netflix España'), ('~7.600', 'títulos en Netflix USA'), ('36', 'pruebas unitarias'), ('Día 1', 'se actualiza solo')],
        p_h='El <em>problema</em>',
        p_body=['Abres Netflix, pasas 20 minutos haciendo scroll y no te decides. Esta web acaba con eso: escribes un título que te gustó y busca los más parecidos en el catálogo real y actual de Netflix, unos 9.000 títulos en la versión en castellano (Netflix España) y unos 7.600 en la inglesa (Netflix USA).',
                'Cada recomendación llega con:'],
        p_list=['un <b>porcentaje de afinidad</b>, con una escala que explica qué significa;',
                'los <b>motivos concretos</b>: mismo director, actores en común, temas o géneros compartidos;',
                'la <b>nota ★</b> del título y el aviso <b>👥 «Recomendada por el público»</b> cuando la comunidad también la recomienda;',
                'una <b>ficha</b> con sinopsis y reparto.'],
        p_end='Es un recomendador híbrido escrito desde cero: primero compara los títulos entre sí por su contenido y después deja que la opinión del público reordene la lista, sin tocar el porcentaje de afinidad.',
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
        t_items=[('Datos reales y actuales', '<code>descargar_catalogo.py</code> descarga los catálogos de Netflix España y de Netflix USA de la API de TMDb, con la disponibilidad por país de JustWatch. Hace las peticiones en paralelo con <code>urllib</code> y <code>concurrent.futures</code>, con reintentos. Los datasets de Kaggle se quedaron en 2021.'),
                 ('Limpieza', 'Con <code>pandas</code> y <code>re</code>, cada título se convierte en grupos de etiquetas: géneros, temas, dirección, reparto, país, clasificación por edades, tipo y palabras clave de la sinopsis. Con <code>nltk</code> se quitan las palabras vacías y se reducen las palabras a su raíz.'),
                 ('Motor TF-IDF con pesos por grupo', 'Con <code>numpy</code>. TF-IDF hace que compartir algo raro, como un director, cuente más que algo común, como «Drama». Además, cada grupo de etiquetas tiene su propio peso:'),
                 ('Afinidad', 'Es la media geométrica de dos medidas: el coseno del vector completo y la similitud aspecto por aspecto. Con ella, la mejor recomendación pasó de rondar el 15 % a rondar el 36 %, sin empeorar las listas.'),
                 ('La opinión del público', 'Con la lista ya calculada, dos señales la reordenan. Las recomendaciones de la comunidad de TMDb («a quien le gustó X también le gustó Y») suben un título hasta un 20 %, más cuanto más arriba aparece en esa lista. La nota corregida por votos, con la fórmula bayesiana del top 250 de IMDb, <code>(v·R + m·C) / (v + m)</code>, hace de pequeño desempate. El porcentaje de afinidad no cambia: el público solo decide el orden.'
                  '</p><p>Un ejemplo real: con Breaking Bad, la primera es Better Call Saul (50 %, recomendada por el público). Con Wednesday, Stranger Things sale primera aunque Sabrina tenga más afinidad.'),
                 ('Rapidez', 'Un índice invertido compara un título con todo el catálogo en un milisegundo, más o menos.'),
                 ('Extras', 'Una app de escritorio con <code>tkinter</code> y 36 pruebas unitarias con <code>unittest</code>, que no necesitan red ni claves.')],
        weights=[('Géneros', 3), ('Temas', 2), ('Dirección', 2), ('Reparto', 2), ('Sinopsis', 1.5), ('País', 1), ('Edad', 0.75), ('Tipo', 0.5)],
        f_h='El <em>frontend</em>',
        f_body=['Web estática en HTML, CSS y JavaScript puros, sin frameworks, adaptada al móvil y accesible: se usa con teclado y respeta <code>prefers-reduced-motion</code>.',
                'Cloudflare Pages no ejecuta Python, así que <code>exportar_web.py</code> precalcula todas las recomendaciones en JSON en unos 15 segundos, y la web solo lee el bloque que necesita.',
                'Las dos versiones comparten el mismo motor en Python y el mismo HTML, CSS y JavaScript. El idioma sale del atributo <code>lang</code> de la página, que decide qué datos carga y qué textos muestra.'],
        f_list=['<b>Portada</b> con una pared de carteles en 3D y una luz ambiente que toma el color del cartel elegido.',
                '<b>Selector de idioma</b> con banderas 🇪🇸 ES / 🇺🇸 EN en la barra superior; en el móvil solo se ven las banderas.',
                '<b>Buscador</b> con una sugerencia («Por ejemplo, Stranger Things») que desaparece al pulsar, en vez de un título ya escrito.',
                '<b>Recomendaciones explicadas</b>, con la nota ★ de cada título y filtro de películas o series.',
                '<b>«Cómo decide»</b>, que ilumina en qué grupos coinciden e incluye un medidor animado de la afinidad.',
                '<b>«Esta noche»</b>, con una barra de tiempo libre que te dice cuántas películas te da tiempo a ver.',
                '<b>Enlaces para compartir</b> del tipo <code>?t=Breaking Bad</code>.',
                '<b>Icono propio</b> al añadir la web a la pantalla de inicio del iPhone, con <code>apple-touch-icon</code> y <code>manifest</code>, y maquetación revisada en el móvil.'],
        rec_alt='Recomendaciones para Breaking Bad: la más parecida, con su afinidad, su nota, el aviso «Recomendada por el público» y sus motivos',
        mob_alt=('Portada en el móvil', 'Resultados en el móvil: Better Call Saul, recomendada por el público'),
        a_h='La <em>automatización</em>',
        a_lead='Un flujo de GitHub Actions se ejecuta el día 1 de cada mes y con cada cambio en la web o en el motor:',
        a_steps=['Pasa las pruebas.', 'Descarga los dos catálogos.', 'Valida cada uno con <code>comprobar_catalogo.py</code>: si está incompleto, no publica.',
                 'Precalcula las recomendaciones.', 'Publica en Cloudflare Pages con Wrangler.', 'Anota la fecha con un commit.'],
        a_end='Las claves se guardan como secretos de GitHub.',
        r_h='Dos <em>retos</em>',
        r_items=[('Combinar contenido y opinión del público sin que la popularidad tape el parecido',
                  'Si el público entrara en el porcentaje, lo más popular subiría aunque se pareciera poco. Por eso la afinidad sale solo del contenido y el público únicamente cambia el orden: un título sube hasta un 20 % y la nota corregida por votos solo desempata.'),
                 ('Proteger una publicación automática frente a datos incompletos de una API externa',
                  'Una vez, TMDb devolvió el catálogo a medias y faltaban unos 800 títulos. Desde entonces, <code>comprobar_catalogo.py</code> revisa cada catálogo antes de publicar: si tiene menos de 5.000 títulos o un 5 % menos que el último publicado, no se publica y la web se queda como estaba.')],
        s_h='Con qué está <em>hecho</em>',
        credit='Datos e imágenes de TMDb; disponibilidad de JustWatch. Proyecto educativo, sin relación con Netflix.',
        back='Volver al portfolio',
    ),
    'en': dict(
        crumb=('Portfolio', 'Projects'),
        h1='¿Qué veo <em>ahora</em>?',
        sub='A Netflix recommender in Python',
        lead="Tell me a film or series you loved and I'll tell you what to watch tonight on Netflix, and why. In English with the Netflix USA catalogue and in Spanish with the Netflix Spain one.",
        ctx='Portfolio project for the Advanced Python module of the Full Stack Master at Conquer Blocks.',
        open='Open the site', other='Spanish version', code='See the code on GitHub',
        hero_alt='Home page of ¿Qué veo ahora?: a wall of posters, the language switcher with flags, the search box and suggestions to start with',
        facts=[('~7,600', 'Netflix USA titles'), ('~9,000', 'Netflix Spain titles'), ('36', 'unit tests'), ('Day 1', 'monthly auto-update')],
        p_h='The <em>problem</em>',
        p_body=["You open Netflix, scroll for 20 minutes and still can't decide. This site puts an end to that: you type a title you liked and it searches the real, current Netflix catalogue for the closest ones, about 7,600 titles in the English version (Netflix USA) and about 9,000 in the Spanish one (Netflix Spain).",
                'Every recommendation comes with:'],
        p_list=['an <b>affinity percentage</b>, with a scale that explains what it means;',
                'the <b>specific reasons</b>: same director, shared actors, shared themes or genres;',
                'the title\'s <b>★ rating</b> and a <b>👥 «Recommended by the audience»</b> badge when the community recommends it too;',
                'a <b>detail card</b> with synopsis and cast.'],
        p_end='It is a hybrid recommender written from scratch: first it compares titles with each other by their content, then it lets audience opinion reorder the list without touching the affinity percentage.',
        m_h='How it <em>decides</em>',
        m_lead='Put simply, the engine does what you would do if you knew the whole catalogue by heart.',
        steps=[('It takes each title apart', 'It turns every film or series into tags: genres, themes, who directed it, who is in it, where it comes from, the age rating, whether it is a film or a series and the keywords of its synopsis.'),
               ('It values what is rare', 'Sharing a director says far more than sharing «Drama», which thousands of titles have. Uncommon matches weigh more.'),
               ('It compares in two ways', 'It measures how alike two titles are overall and also aspect by aspect. Affinity combines both, so only what matches in the specifics and in general scores high.'),
               ('The audience sets the order', 'Then audience opinion decides the order: what the community recommends to people who liked your title moves up, and the rating helps break ties. The percentage stays the same, and for each title it tells you why it recommends it.')],
        scale_h='How to read affinity',
        scale=[('40% or more', 'Same family', ''), ('25–40%', 'Very similar', ''), ('Under 25%', 'Same style', '')],
        scale_note='«Same family» covers sequels and spin-offs.',
        decide_alt='The «Cómo decide» section: the weight of each tag group and why Better Call Saul is the top recommendation for Breaking Bad',
        t_h='The technical detail',
        t_items=[('Real, current data', '<code>descargar_catalogo.py</code> downloads the Netflix Spain and Netflix USA catalogues from the TMDb API, with country availability from JustWatch. It runs the requests in parallel with <code>urllib</code> and <code>concurrent.futures</code>, with retries. The Kaggle datasets stopped in 2021.'),
                 ('Cleaning', 'With <code>pandas</code> and <code>re</code>, each title becomes groups of tags: genres, themes, direction, cast, country, age rating, type and synopsis keywords. <code>nltk</code> removes stop words and reduces words to their stem.'),
                 ('TF-IDF engine with weights per group', 'With <code>numpy</code>. TF-IDF makes sharing something rare, like a director, count more than something common, like «Drama». On top of that, each group of tags has its own weight:'),
                 ('Affinity', 'It is the geometric mean of two measures: the cosine of the full vector and the aspect-by-aspect similarity. With it, the top recommendation went from around 15% to around 36%, without making the lists worse.'),
                 ('Audience opinion', 'Once the list is computed, two signals reorder it. Recommendations from the TMDb community («people who liked X also liked Y») lift a title by up to 20%, more the higher it appears on that list. The vote-adjusted rating, with the Bayesian formula from the IMDb top 250, <code>(v·R + m·C) / (v + m)</code>, acts as a small tie-breaker. The affinity percentage stays the same: the audience only decides the order.'
                  '</p><p>A real example: with Breaking Bad, the top pick is Better Call Saul (50%, recommended by the audience). With Wednesday, Stranger Things comes first even though Sabrina has higher affinity.'),
                 ('Speed', 'An inverted index compares one title with the whole catalogue in about a millisecond.'),
                 ('Extras', 'A desktop app with <code>tkinter</code> and 36 unit tests with <code>unittest</code>, which need no network and no keys.')],
        weights=[('Genres', 3), ('Themes', 2), ('Direction', 2), ('Cast', 2), ('Synopsis', 1.5), ('Country', 1), ('Age rating', 0.75), ('Type', 0.5)],
        f_h='The <em>frontend</em>',
        f_body=['A static site in plain HTML, CSS and JavaScript, with no frameworks, mobile-friendly and accessible: it works with the keyboard and respects <code>prefers-reduced-motion</code>.',
                "Cloudflare Pages doesn't run Python, so <code>exportar_web.py</code> precomputes every recommendation as JSON in about 15 seconds, and the site only reads the block it needs.",
                'Both versions share the same Python engine and the same HTML, CSS and JavaScript. The language comes from the page\'s <code>lang</code> attribute, which decides which data it loads and which texts it shows.'],
        f_list=['<b>Home page</b> with a 3D wall of posters and ambient light that takes the colour of the chosen poster.',
                '<b>Language switcher</b> with 🇪🇸 ES / 🇺🇸 EN flags in the top bar; on mobile only the flags show.',
                '<b>Search box</b> with a hint («For example, Stranger Things») that disappears when you tap, instead of a title already typed in.',
                '<b>Explained recommendations</b>, with each title\'s ★ rating and a films or series filter.',
                '<b>«Cómo decide»</b> (how it decides), which lights up the groups that match and includes an animated affinity meter.',
                '<b>«Esta noche»</b> (tonight), with a free-time bar that tells you how many films you have time to watch.',
                '<b>Share links</b> such as <code>?t=Breaking Bad</code>.',
                '<b>Its own icon</b> when you add the site to the iPhone home screen, with <code>apple-touch-icon</code> and <code>manifest</code>, and a reviewed mobile layout.'],
        rec_alt='Recommendations for Breaking Bad: the closest match, with its affinity, its rating, the «Recomendada por el público» badge and its reasons',
        mob_alt=('Home page on a phone', 'Results on a phone: Better Call Saul, recommended by the audience'),
        a_h='The <em>automation</em>',
        a_lead='A GitHub Actions workflow runs on the 1st of every month and with every change to the site or the engine:',
        a_steps=['Runs the tests.', 'Downloads both catalogues.', 'Checks each one with <code>comprobar_catalogo.py</code>: if it is incomplete, it does not publish.',
                 'Precomputes the recommendations.', 'Publishes to Cloudflare Pages with Wrangler.', 'Records the date with a commit.'],
        a_end='The keys are stored as GitHub secrets.',
        r_h='Two <em>challenges</em>',
        r_items=[('Combining content and audience opinion without letting popularity hide similarity',
                  'If the audience counted towards the percentage, the most popular titles would rise even when they were barely alike. So affinity comes only from the content and the audience only changes the order: a title moves up by at most 20% and the vote-adjusted rating only breaks ties.'),
                 ('Protecting an automatic release from incomplete data from an external API',
                  'Once, TMDb returned half the catalogue and about 800 titles were missing. Since then, <code>comprobar_catalogo.py</code> checks each catalogue before publishing: if it has fewer than 5,000 titles or 5% fewer than the last one published, it is not released and the site stays as it was.')],
        s_h='What it is <em>built with</em>',
        credit='Data and images from TMDb; availability from JustWatch. Educational project, not affiliated with Netflix.',
        back='Back to the portfolio',
    ),
}


def _fig(src, w, h, alt, cls='', bar=True, eager=False):
    b = '<span class="mock-bar" aria-hidden="true"><i></i><i></i><i></i><span>queveoahora.pages.dev</span></span>' if bar else ''
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return '<figure class="pj-shot %s">%s<img src="%s" alt="%s" width="%d" height="%d" %s decoding="async"></figure>' % (cls, b, src, alt, w, h, load)


def detail_main(lang, home, home_projects):
    t = TXT[lang]
    tags = layers_html('qva', lang, 'wk-ly pj-ly')
    facts = ''.join('<li><b>%s</b><span>%s</span></li>' % f for f in t['facts'])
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
    ol = '<ol class="pj-ol">' + ''.join('<li>%s</li>' % x for x in t['a_steps']) + '</ol>'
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
        '<ul class="pj-facts pj-w2">%s</ul></header>'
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
        _fig('img/qva2-portada-1440.webp', 1440, 900, t['hero_alt'], 'pj-hero-img', eager=True), facts,
        t['p_h'], t['p_body'][0], t['p_body'][1], ul(t['p_list']), t['p_end'],
        t['m_h'], t['m_lead'], steps, t['scale_h'], scale, t['scale_note'],
        _fig('img/qva2-como-decide-1440.webp', 1440, 900, t['decide_alt']),
        t['t_h'], titems,
        t['f_h'], fbody, ul(t['f_list']),
        _fig('img/qva2-recomendaciones-1440.webp', 1440, 900, t['rec_alt']),
        _fig('img/qva2-movil-600.webp', 600, 1298, t['mob_alt'][0], 'pj-phone', False),
        _fig('img/qva2-movil-resultado-600.webp', 600, 1298, t['mob_alt'][1], 'pj-phone', False),
        t['a_h'], t['a_lead'], ol, t['a_end'],
        t['r_h'], retos,
        t['s_h'], tags, btns, t['credit'], home_projects, t['back'])


CSS = r"""
/* proyectos propios: sección de la portada (misma tarjeta que en desarrollo web) */
.pjl{margin-top:44px}
.wk.pj{cursor:default}
.pj-cover{position:absolute;inset:0;z-index:1;border-radius:inherit}
.pj .wk-body,.pj .wk-vis{pointer-events:none}
.pj .wk-body a{pointer-events:auto;position:relative;z-index:2}
.pj .wk-m{margin:0;font:inherit}
.pj a.wk-t{text-decoration:none}
.pj a.wk-t:focus-visible{outline:2px solid var(--acc);outline-offset:4px;border-radius:6px}
/* con qué está hecho: filas por capas en lugar de etiquetas */
.wk-ly{display:grid;width:100%;max-width:31em;border-top:1px solid #DCE3EE}
.wk-ly .r{display:grid;grid-template-columns:6.6em minmax(0,1fr);gap:14px;padding:9px 0;border-bottom:1px solid #DCE3EE;font-size:.95rem;line-height:1.45;text-align:left}
.wk-ly b{font-weight:600;color:var(--ink)}
.wk-ly .r>span{color:#566579}
.pj-ly{max-width:none;margin-bottom:6px}
.pj-ly .r{grid-template-columns:8em minmax(0,1fr);padding:14px 0;font-size:1.04rem}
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
.pj-facts{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:22px;margin-bottom:0}
@media(min-width:800px){.pj-facts{grid-template-columns:repeat(4,minmax(0,1fr))}}
.pj-facts li{display:grid;align-content:center;gap:4px;padding:16px 18px;border-radius:18px;background:var(--card);border:1px solid var(--line)}
.pj-facts span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media(max-width:560px){.pj-facts{grid-template-columns:1fr;gap:8px}.pj-facts li{grid-template-columns:5.4em 1fr;align-items:baseline;gap:12px;padding:12px 16px}}
.pj-facts b{font-size:1.6rem;font-weight:600;line-height:1.1;color:var(--acc);font-variant-numeric:tabular-nums}
.pj-facts span{font-size:.92rem;line-height:1.4;color:var(--muted)}
.pj-s{padding-top:clamp(48px,7vw,76px)}
.pj-s h2{margin:0 0 16px;font-size:clamp(1.9rem,4vw,2.6rem);line-height:1.1;font-weight:600;color:var(--ink)}
.pj-s p{margin:0 0 14px;font-size:1.06rem;line-height:1.7;color:var(--muted)}
.pj-s b{font-weight:600;color:var(--ink)}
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
.pj-rt h3{margin:0 0 8px;font-size:1.1rem;line-height:1.35;font-weight:600;color:var(--ink)}
.pj-rt p{margin:0;font-size:.98rem;line-height:1.6}
.pj-d2{margin-top:8px !important;font-size:1rem !important;color:#566579 !important}
html[data-theme=dark] .pj-d2{color:var(--muted) !important}
.pj-credit{margin-top:28px !important;padding-top:16px;border-top:1px solid var(--line);font-size:.9rem !important;color:var(--muted)}
.pj-back{display:inline-block;margin-top:6px;color:var(--acc);font-weight:500;text-decoration:none}
.pj-back:hover{text-decoration:underline;text-underline-offset:3px}
html[data-theme=dark] .pj-lk{color:var(--ink);background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.2)}
html[data-theme=dark] .pj-lk:hover{color:#7DD3FC;border-color:#7DD3FC;background:rgba(255,255,255,.08)}
html[data-theme=dark] .pj-n{background:var(--acc)}
html[data-theme=dark] .pj-phone{border-color:#1E2A44;background:#1E2A44}
"""
