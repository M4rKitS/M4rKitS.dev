# -*- coding: utf-8 -*-
"""Genera la web real (inglés en la raíz, principal, y español en /es/) a partir de los mismos bloques de las propuestas.
Uso: python3 site.py <carpeta_de_salida>"""
import sys, os, re, json, hashlib, shutil, html as _h

import common
import d1
import legal
import motion
import navidad
import proyectos
from common import ES, EN

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # raíz del repositorio: de aquí salen img/, fonts/ y vendor/
SRC = ROOT
SITE = 'https://m4rkits.dev'

# (español, inglés). El inglés es el idioma principal y vive en la raíz; el español, en /es/.
URLS = {
    'home': ('/es/', '/'),
    'web': ('/es/servicios/', '/services/'),
    'aviso': ('/es/aviso-legal/', '/legal-notice/'),
    'priv': ('/es/privacidad/', '/privacy/'),
    'cook': ('/es/cookies/', '/cookies/'),
    'gracias': ('/es/gracias/', '/thanks/'),
    'qva': ('/es/proyectos/que-veo-ahora/', '/projects/que-veo-ahora/'),
    'ycm': ('/es/proyectos/yacomi/', '/projects/yacomi/'),
    'dsh': ('/es/proyectos/dashboard/', '/projects/dashboard/'),
}
TOKENS = [('web', '1-aire-web-development.html'), ('aviso', '1-aire-aviso-legal.html'), ('priv', '1-aire-privacidad.html'),
          ('cook', '1-aire-cookies.html'), ('gracias', '1-aire-gracias.html'), ('qva', '1-aire-que-veo-ahora.html'), ('ycm', '1-aire-yacomi.html'), ('dsh', '1-aire-dashboard.html'), ('home', '1-aire.html')]

# Textos que las propuestas llevan solo en castellano dentro del marcado (se traducen en las paginas en ingles)
EN_LITERALS = [
    ('aria-label="Principal"', 'aria-label="Main"'), ('aria-label="Idioma"', 'aria-label="Language"'),
    ('aria-label="Abrir menú"', 'aria-label="Open menu"'), ('aria-label="Activar modo oscuro"', 'aria-label="Switch to dark mode"'),
    ('title="Activar modo oscuro"', 'title="Switch to dark mode"'), ('<span class="th-t">Modo oscuro</span>', '<span class="th-t">Dark mode</span>'),
    ('aria-label="Legal"', 'aria-label="Legal"'), ('aria-label="Español"', 'aria-label="Español"'),
    ('alt="Retrato de Marcos Rodríguez sonriendo"', 'alt="Portrait of Marcos Rodríguez smiling"'),
    ('alt="Catedral de Helsinki"', 'alt="Helsinki Cathedral"'),
    ('alt="Marcos Rodríguez sentado ante su portátil en su escritorio"', 'alt="Marcos Rodríguez sitting at his laptop on his desk"'),
    ('aria-label="Tecnologías"', 'aria-label="Technologies"'),
    ('alt="Marcos Rodríguez trabajando concentrado ante su portátil"', 'alt="Marcos Rodríguez working, focused at his laptop"'),
    ('alt="Retrato de Marcos Rodríguez con los brazos cruzados"', 'alt="Portrait of Marcos Rodríguez with his arms crossed"'),
    ('$ cd mi-proyecto &amp;&amp; code .', '$ cd my-project &amp;&amp; code .'), ('$ cd mi-proyecto && code .', '$ cd my-project && code .'),
    ('def hola(): print(&quot;Hola&quot;)', 'def hello(): print(&quot;Hello&quot;)'), ('def hola(): print("Hola")', 'def hello(): print("Hello")'),
    ('SELECT nombre FROM alumnos;', 'SELECT name FROM students;'),
    ('&gt; resume esta documentación', '&gt; summarize this documentation'), ('> resume esta documentación', '> summarize this documentation'),
]
OG_ALT = {'home': ('Marcos Rodríguez, desarrollador de software Full Stack', 'Marcos Rodríguez, Full Stack software developer'),
          'web': ('M4rKitS.dev, webs y apps para tu negocio', 'M4rKitS.dev, websites and web apps for your business'),
          'qva': ('¿Qué veo ahora?, recomendador de películas y series con Python', 'What should I watch?, a film and series recommender in Python'),
          'ycm': ('YaComí, diario de comidas: web app full stack', 'YaComí, a full-stack food diary web app'),
          'dsh': ('Dashboard, panel de control personal para un negocio freelance', 'Dashboard, a personal control panel for a freelance business')}

JSONLD = {
    'home': lambda lang: {
        '@context': 'https://schema.org', '@type': 'ProfilePage', 'url': SITE + URLS['home'][lang == 'en'], 'inLanguage': lang,
        'mainEntity': {
            '@type': 'Person', 'name': 'Marcos Rodríguez', 'alternateName': 'M4rKitS',
            'jobTitle': 'Full Stack Developer' if lang == 'en' else 'Desarrollador de software Full Stack',
            'url': SITE + '/', 'email': 'contact@m4rkits.dev',
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Vantaa', 'addressCountry': 'FI'},
            'knowsLanguage': ['en', 'es'],
            'knowsAbout': ['Python', 'SQL', 'Git', 'GitHub', 'Linux', 'Web development', 'AI agents and automation', 'n8n'],
            'sameAs': ['https://github.com/M4rKitS', 'https://www.linkedin.com/in/mrodriguezhdz', 'https://www.instagram.com/m4rkits.dev/']}},
    'web': lambda lang: {
        '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'M4rKitS.dev',
        'url': SITE + URLS['web'][lang == 'en'], 'inLanguage': lang, 'email': 'contact@m4rkits.dev',
        'description': 'Websites and web apps for small businesses.' if lang == 'en' else 'Webs y apps web para pequeños negocios.',
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Vantaa', 'addressCountry': 'FI'},
        'availableLanguage': ['en', 'es'], 'serviceType': ['Web design and development', 'Web app development'],
        'founder': {'@type': 'Person', 'name': 'Marcos Rodríguez'},
        'sameAs': ['https://github.com/M4rKitS', 'https://www.linkedin.com/in/mrodriguezhdz', 'https://www.instagram.com/m4rkits.dev/']},
    'qva': lambda lang: {
        '@context': 'https://schema.org', '@type': 'SoftwareSourceCode', 'name': 'What should I watch?' if lang == 'en' else '¿Qué veo ahora?', 'alternateName': '¿Qué veo ahora?' if lang == 'en' else 'What should I watch?',
        'description': 'Hybrid film and series recommender written in Python, covering the streaming services of the US and Spain.' if lang == 'en' else 'Recomendador híbrido de películas y series escrito en Python, con las plataformas de streaming de España y EE. UU.',
        'url': SITE + URLS['qva'][lang == 'en'], 'inLanguage': lang, 'codeRepository': proyectos.QVA_REPO,
        'programmingLanguage': ['Python', 'JavaScript'], 'targetProduct': {'@type': 'WebApplication', 'name': 'What should I watch?' if lang == 'en' else '¿Qué veo ahora?', 'url': proyectos.QVA_WEB_EN if lang == 'en' else proyectos.QVA_WEB, 'inLanguage': ['es', 'en'], 'applicationCategory': 'EntertainmentApplication', 'operatingSystem': 'Web'},
        'author': {'@type': 'Person', 'name': 'Marcos Rodríguez', 'url': SITE + '/'}},
    'ycm': lambda lang: {
        '@context': 'https://schema.org', '@type': 'SoftwareSourceCode', 'name': 'YaComí',
        'description': 'Full-stack food diary web app with a barcode scanner, Gemini AI and weight progress.' if lang == 'en' else 'Web app full stack de diario de comidas con escáner de códigos de barras, IA de Gemini y progreso de peso.',
        'url': SITE + URLS['ycm'][lang == 'en'], 'inLanguage': lang, 'codeRepository': proyectos.YCM_REPO,
        'programmingLanguage': ['TypeScript', 'SQL'],
        'targetProduct': {'@type': 'WebApplication', 'name': 'YaComí', 'url': proyectos.ycm_demo(lang), 'inLanguage': ['en', 'es'], 'applicationCategory': 'HealthApplication', 'operatingSystem': 'Web'},
        'author': {'@type': 'Person', 'name': 'Marcos Rodríguez', 'url': SITE + '/'}},
    'dsh': lambda lang: {
        '@context': 'https://schema.org', '@type': 'SoftwareSourceCode', 'name': 'Dashboard',
        'description': 'Local control panel for a freelance web development business: clients, prospecting, projects, calendar, reminders and the Instagram content plan.' if lang == 'en' else 'Panel de control local para un negocio freelance de desarrollo web: clientes, prospección, proyectos, calendario, recordatorios y plan de contenido de Instagram.',
        'url': SITE + URLS['dsh'][lang == 'en'], 'inLanguage': lang, 'codeRepository': proyectos.DSH_REPO,
        'programmingLanguage': ['TypeScript', 'CSS'], 'runtimePlatform': 'macOS',
        'author': {'@type': 'Person', 'name': 'Marcos Rodríguez', 'url': SITE + '/'}}
}

def absolutize(h):
    h = re.sub(r'(?<![\w/.\-])(img|fonts|vendor)/', r'/\1/', h)
    return h


def url_tokens(h, lang):
    i = 1 if lang == 'en' else 0
    for k, tok in TOKENS:
        h = h.replace(tok, URLS[k][i])
    return h


JS_V = ''
JS_DEPS = {}


def build_js(outdir):
    """Copia src/js a la salida. La versión (hash del contenido) va en la URL de cada módulo,
    así el navegador puede guardarlos para siempre y se renuevan solos cuando cambian."""
    global JS_V
    jsdir = HERE + '/js'
    files = sorted(f for f in os.listdir(jsdir) if f.endswith('.js'))
    h = hashlib.sha1()
    for f in files:
        h.update(open(jsdir + '/' + f, 'rb').read())
    JS_V = h.hexdigest()[:8]
    JS_DEPS.clear()
    for f in files:
        # módulos que necesita cada archivo (también los de segundo nivel), para precargarlos todos a la vez
        seen, todo = [], [f]
        while todo:
            cur = todo.pop(0)
            for m in re.findall(r"from '\./([\w\-]+\.js)'", open(jsdir + '/' + cur, encoding='utf-8').read()):
                if m not in seen:
                    seen.append(m); todo.append(m)
        JS_DEPS[f] = seen
    os.makedirs(outdir + '/js')
    for f in files:
        code = open(jsdir + '/' + f, encoding='utf-8').read()
        code = re.sub(r"(from '\./[\w\-]+\.js)'", r"\1?v=%s'" % JS_V, code)
        open(outdir + '/js/' + f, 'w', encoding='utf-8').write(code)


def build_css():
    fonts = open(HERE + '/fonts.css', encoding='utf-8').read().replace('url(', 'url(/fonts/')
    css = fonts + common.COMMON_CSS + d1.full_css() + proyectos.CSS + navidad.CSS
    css = re.sub(r'(?<![\w/.\-])(img)/', r'/\1/', css)
    return css


def head(lang, key, meta, noindex=False):
    d = ES  # el diccionario activo (ya intercambiado para EN)
    t = _h.escape(d[meta['t']], quote=True)
    ds = _h.escape(d[meta['d']], quote=True)
    es_u, en_u = SITE + URLS[key][0], SITE + URLS[key][1]
    self_u = en_u if lang == 'en' else es_u
    img = meta['img']
    alt = _h.escape(OG_ALT[key][1] if (lang == 'en' and key in OG_ALT) else meta['alt'], quote=True)
    loc, loc_alt = ('en_GB', 'es_ES') if lang == 'en' else ('es_ES', 'en_GB')
    hl = ''
    if not noindex:
        hl = ('<link rel="alternate" hreflang="es" href="%s">\n<link rel="alternate" hreflang="en" href="%s">\n'
              '<link rel="alternate" hreflang="x-default" href="%s">\n') % (es_u, en_u, en_u)
    ld = ''
    if key in JSONLD:
        ld = '<script type="application/ld+json">' + json.dumps(JSONLD[key](lang), ensure_ascii=False, separators=(',', ':')) + '</script>\n'
    return ('<title>%s</title>\n<meta name="description" content="%s">\n'
            '<meta name="robots" content="%s">\n<link rel="canonical" href="%s">\n%s'
            '<meta property="og:type" content="website">\n<meta property="og:site_name" content="M4rKitS.dev">\n'
            '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n'
            '<meta property="og:image" content="%s">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            '<meta property="og:image:alt" content="%s">\n<meta property="og:locale" content="%s">\n<meta property="og:locale:alternate" content="%s">\n'
            '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="%s">\n'
            '<meta name="twitter:description" content="%s">\n<meta name="twitter:image" content="%s">\n%s') % (
        t, ds, 'noindex, follow' if noindex else 'index, follow', self_u, hl, t, ds, self_u, img, alt, loc, loc_alt, t, ds, img, ld)


def render(lang, key, cap, css_name, noindex=False):
    meta = cap['meta']
    i = 1 if lang == 'en' else 0
    hd = head(lang, key, meta, noindex)
    alt_url = URLS[key][1 - i]
    dict_now = dict(ES)
    # Diccionario del idioma y rutas que dependen del idioma: datos en JSON, no código
    data = {'lang': lang, 'cfg': {'priv': URLS['priv'][i].lstrip('/'), 'thanks': URLS['gracias'][i]}, 't': dict_now}
    i18n = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    entry = cap['extra_js']
    preload = ''.join('<link rel="modulepreload" href="/js/%s?v=%s">\n' % (m, JS_V) for m in JS_DEPS[entry + '.js'])
    scripts = ('<script type="application/json" id="i18n">%s</script>\n'
               '<script type="module" src="/js/%s.js?v=%s"></script>') % (i18n, entry, JS_V)
    body = common.optimize_imgs(cap['body'])
    body = re.sub(r'(data-t="(\w+)"[^>]*>)([^<]*)(<)', lambda m: m.group(1) + (ES[m.group(2)] if (m.group(2) in ES and '<' not in ES[m.group(2)]) else m.group(3)) + m.group(4), body)
    es_href, en_href = URLS[key][0], URLS[key][1]
    body = body.replace('data-l="es"', 'data-l="es" data-href="%s"' % es_href).replace('data-l="en"', 'data-l="en" data-href="%s"' % en_href)
    body = body.replace('<span>m4rkits.dev/web-development</span>', '<span>m4rkits.dev%s</span>' % URLS['web'][i].rstrip('/'))
    if lang == 'en':
        for a, b in EN_LITERALS:
            body = body.replace(a, b)
    motion_head = ''
    if key in ('home', 'web'):
        motion_head = '<style>' + motion.MOTION_CSS + '</style>\n'
    out = ('<!DOCTYPE html>\n<html lang="%s">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n%s'
           '<link rel="icon" href="/img/favicon.ico" sizes="any">\n<link rel="icon" type="image/png" sizes="48x48" href="/img/favicon-48.png">\n'
           '<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">\n<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">\n'
           '<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">\n<meta name="theme-color" content="#DAE1EB">\n'
           "<script>document.documentElement.classList.add('js');try{if(localStorage.getItem('prop_theme')==='dark'){document.documentElement.setAttribute('data-theme','dark')}}catch(e){}</script>\n"
           '<link rel="preload" href="/fonts/barlow-normal-latin-400.woff2" as="font" type="font/woff2" crossorigin>\n'
           '<link rel="preload" href="/fonts/barlow-normal-latin-600.woff2" as="font" type="font/woff2" crossorigin>\n'
           '<link rel="stylesheet" href="/css/%s">\n%s%s</head>\n<body>\n%s\n%s\n</body>\n</html>\n') % (
        lang, hd, css_name, preload, motion_head, body, scripts)
    out = out.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">', 1)
    out = url_tokens(out, lang)
    out = absolutize(out)
    return out


def static_files(outdir, css_name, pages):
    # 1) copiar solo los recursos que usan las paginas
    used = set()
    texts = [open(p, encoding='utf-8').read() for _, _, p in pages] + [open(outdir + '/css/' + css_name, encoding='utf-8').read()]
    texts += [open(outdir + '/js/' + f, encoding='utf-8').read() for f in os.listdir(outdir + '/js')]
    for t in texts:
        for m in re.finditer(r'/(img|fonts|vendor)/[A-Za-z0-9_./\-]+\.(?:png|jpg|jpeg|webp|svg|ico|avif|woff2|js|mp4)', t):
            used.add(m.group(0))
    used.add('/img/og-portfolio.png'); used.add('/img/og-portfolio-en.png')
    for f in os.listdir(SRC + '/img'):
        if f.startswith('cert-') and f.endswith('.webp'):
            used.add('/img/' + f)  # se piden por JavaScript al abrir un certificado
    missing = []
    for u in sorted(used):
        src = SRC + u
        if not os.path.exists(src):
            missing.append(u); continue
        dst = outdir + u
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(src, dst)
    shutil.copy(SRC + '/img/favicon.ico', outdir + '/favicon.ico')
    # 2) sitemap con alternativas de idioma
    idx = [k for k in ('home', 'web', 'ycm', 'qva', 'dsh', 'aviso', 'priv', 'cook')]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for k in idx:
        es_u, en_u = SITE + URLS[k][0], SITE + URLS[k][1]
        for loc in (en_u, es_u):
            pr = '1.0' if k == 'home' and loc == en_u else ('0.9' if k == 'home' else ('0.8' if k == 'web' else ('0.7' if k in ('qva', 'ycm', 'dsh') else '0.3')))
            xml.append('  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority>'
                       '<xhtml:link rel="alternate" hreflang="es" href="%s"/><xhtml:link rel="alternate" hreflang="en" href="%s"/>'
                       '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/></url>' % (loc, LASTMOD.get(k, LASTMOD_DEFAULT), pr, es_u, en_u, en_u))
    xml.append('</urlset>')
    open(outdir + '/sitemap.xml', 'w', encoding='utf-8').write('\n'.join(xml) + '\n')
    open(outdir + '/robots.txt', 'w', encoding='utf-8').write('User-agent: *\nAllow: /\nDisallow: /cdn-cgi/\n\nSitemap: https://m4rkits.dev/sitemap.xml\n')
    open(outdir + '/llms.txt', 'w', encoding='utf-8').write(LLMS)
    open(outdir + '/_headers', 'w', encoding='utf-8').write(HEADERS)
    open(outdir + '/_redirects', 'w', encoding='utf-8').write(REDIRECTS)
    return missing


LLMS = """# M4rKitS.dev

> Marcos Rodríguez (M4rKitS) is a Full Stack Developer based in Vantaa, Finland. He builds websites and web apps for small businesses, in English and Spanish, and is studying the Full Stack master at Conquer Blocks.

The site is in English (main) and Spanish (under /es/):

- [Portfolio](https://m4rkits.dev/): his training (master modules, certificates), projects and where he is heading.
- [Services](https://m4rkits.dev/services/): websites and web apps for small businesses, project examples, plans and a contact form.
- [YaComí](https://m4rkits.dev/projects/yacomi/): a full-stack food diary web app (React, TypeScript, Supabase, Cloudflare Workers and Gemini AI) with a barcode scanner for Finnish supermarkets, rebuilt from an iOS app he made earlier ([demo, no sign-up](https://yacomi.m4rkits.dev/invitado?lang=en), [code](https://github.com/M4rKitS/yacomi)).
- [What should I watch? (¿Qué veo ahora?)](https://m4rkits.dev/projects/que-veo-ahora/): a hybrid film and series recommender in Python (content similarity plus audience opinion) covering the streaming services of the US (111,603 titles) and Spain (44,914), with filtering by the services you have ([English site](https://queveoahora.pages.dev/en/), [Spanish site](https://queveoahora.pages.dev), [code](https://github.com/M4rKitS/recomendador-netflix)).
- [Dashboard](https://m4rkits.dev/projects/dashboard/): a personal control panel for his freelance business (clients, prospecting, projects, calendar, reminders and the Instagram content plan), built with React, TypeScript, Hono on Cloudflare Workers, D1 and Drizzle. It runs only on his Mac, so there is no live demo ([code](https://github.com/M4rKitS/Dashboard)).
- [Portfolio in Spanish](https://m4rkits.dev/es/) and [services in Spanish](https://m4rkits.dev/es/servicios/).

## Links

- [GitHub](https://github.com/M4rKitS)
- [LinkedIn](https://www.linkedin.com/in/mrodriguezhdz)
- Email: contact@m4rkits.dev
- Languages: English and Spanish

## Legal

- [Legal notice](https://m4rkits.dev/legal-notice/), [Privacy policy](https://m4rkits.dev/privacy/), [Cookie policy](https://m4rkits.dev/cookies/)
"""

HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
  Content-Security-Policy: frame-ancestors 'self'

/css/*
  Cache-Control: public, max-age=31536000, immutable

/js/*
  Cache-Control: public, max-age=31536000, immutable

/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/img/*
  Cache-Control: public, max-age=2592000

/vendor/*
  Cache-Control: public, max-age=2592000
"""

# Fecha de la última modificación de cada página (formato AAAA-MM-DD). Se actualiza al cambiar el contenido de esa página.
LASTMOD_DEFAULT = '2026-11-05'
LASTMOD = {'home': '2026-12-16', 'web': '2026-12-16', 'qva': '2026-12-14', 'ycm': '2026-12-14', 'dsh': '2026-12-16', 'aviso': '2026-12-14', 'priv': '2026-12-14', 'cook': '2026-12-14'}

# Direcciones antiguas (español en la raíz, inglés en /en/) hacia las nuevas. Las reglas concretas van antes que las generales.
REDIRECTS = """https://m4rkits.pages.dev/* https://m4rkits.dev/:splat 301
/index.html / 301
/en /  301
/en/ / 301
/en/web-development /services/ 301
/en/web-development/ /services/ 301
/en/legal-notice/ /legal-notice/ 301
/en/privacy/ /privacy/ 301
/en/cookies/ /cookies/ 301
/en/thanks/ /thanks/ 301
/en/projects/* /projects/:splat 301
/en/* /:splat 301
/desarrollo-web /es/servicios/ 301
/desarrollo-web/ /es/servicios/ 301
/aviso-legal /es/aviso-legal/ 301
/aviso-legal/ /es/aviso-legal/ 301
/privacidad /es/privacidad/ 301
/privacidad/ /es/privacidad/ 301
/gracias /es/gracias/ 301
/gracias/ /es/gracias/ 301
/gracias.html /es/gracias/ 301
/proyectos/* /es/proyectos/:splat 301
/web-development /services/ 301
/web-development/ /services/ 301
/web-development/index.html /services/ 301
/tbh /services/ 301
/tbh/ /services/ 301
/tbh.html /services/ 301
"""


def main(outdir):
    if os.path.exists(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir)
    build_js(outdir)
    css = build_css()
    css_name = 'site.%s.css' % hashlib.sha1(css.encode('utf-8')).hexdigest()[:8]
    os.makedirs(outdir + '/css')
    open(outdir + '/css/' + css_name, 'w', encoding='utf-8').write(css)
    for dct in (ES, common.EN):
        for k in ('m_kicker', 'k_kicker', 'p_kicker', 'w_eyebrow'):
            dct.pop(k, None)
    es_orig = dict(ES)
    pages = []
    for lang in ('es', 'en'):
        ES.clear(); ES.update(es_orig)
        d1.ONLY_LANG = lang
        if lang == 'en':
            ES.update(common.EN)
        builders = [('home', d1.build_home), ('web', d1.build_web), ('aviso', lambda: d1.build_legal('aviso')),
                    ('priv', lambda: d1.build_legal('priv')), ('cook', lambda: d1.build_legal('cook')), ('gracias', d1.build_gracias), ('qva', d1.build_proyecto), ('ycm', lambda: d1.build_proyecto('ycm')), ('dsh', lambda: d1.build_proyecto('dsh'))]
        for key, fn in builders:
            cap = fn()
            if lang == 'en' and key in ('aviso', 'priv', 'cook'):
                pass
            noindex = key == 'gracias'
            out = render(lang, key, cap, css_name, noindex)
            p = URLS[key][1 if lang == 'en' else 0]
            path = outdir + p + 'index.html'
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, 'w', encoding='utf-8').write(out)
            pages.append((lang, key, path))
    # páginas 404 reales: inglés en la raíz y español en /es/ (Cloudflare Pages usa la más cercana a la ruta)
    for lang, path in (('en', '/404.html'), ('es', '/es/404.html')):
        ES.clear(); ES.update(es_orig); d1.ONLY_LANG = lang
        if lang == 'en':
            ES.update(common.EN)
        h404 = render(lang, 'gracias', d1.build_notfound(), css_name, True)
        h404 = re.sub(r'<link rel="canonical"[^>]*>\n', '', h404)
        h404 = re.sub(r'<meta property="og:url"[^>]*>\n', '', h404)
        h404 = h404.replace('data-href="%s"' % URLS['gracias'][0], 'data-href="%s"' % URLS['home'][0]).replace('data-href="%s"' % URLS['gracias'][1], 'data-href="%s"' % URLS['home'][1])
        os.makedirs(os.path.dirname(outdir + path), exist_ok=True)
        open(outdir + path, 'w', encoding='utf-8').write(h404)
        pages.append((lang, '404', outdir + path))
    ES.clear(); ES.update(es_orig)
    miss = static_files(outdir, css_name, pages)
    if miss:
        print('FALTAN', miss)
    return css_name, pages


if __name__ == '__main__':
    css_name, pages = main(sys.argv[1])
    print('ok', css_name, len(pages), 'paginas')
