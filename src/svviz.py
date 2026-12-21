# -*- coding: utf-8 -*-
"""Página de servicios: cabecera con trabajo real, «Lo que construyo» (paneles que se abren) y «Cómo trabajamos»
(carril de 4 pasos con una demo interactiva por paso). Los textos salen de STR (claves sv_*) y el comportamiento
vive en js/services.js. Todas las clases llevan el prefijo sv-."""
from common import T, ES
from proyectos import YCM, QVA, DSH, TBH_WEB, yimg, qimg

STR = {
    'sv_lead': ('I design, build and publish your website or web app. You talk to me from start to finish, with no middlemen.',
                'Yo diseño, programo y publico tu web o tu app. Hablas conmigo de principio a fin, sin intermediarios.'),
    'sv_w1_t': ('Design, code and launch in the same hands', 'Diseño, código y publicación en las mismas manos'),
    'sv_w1_d': ('No middlemen or handovers: what you tell me is what gets built.', 'Sin intermediarios ni traspasos: lo que hablas conmigo es lo que se construye.'),
    'sv_w2_t': ('Websites and real apps too', 'Webs y también apps de verdad'),
    'sv_w2_d': ('With user accounts, a database and phone install, which a simple website cannot do.',
                'Con usuarios, base de datos e instalables en el móvil: algo que una web sencilla no hace.'),
    'sv_w3_t': ('What you see is built and working', 'Lo que ves está hecho y funciona'),
    'sv_w3_d': ('Client websites and my own apps you can open and try right now.', 'Webs de clientes y apps propias que puedes abrir y probar ahora mismo.'),
    'sv_w4_t': ('You decide at every step', 'Tú decides en cada paso'),
    'sv_w4_d': ('A set quote before we start and changes before it is final.', 'Cifra cerrada antes de empezar y cambios antes de darlo por cerrado.'),
    'sv_cap_cl': ('Client website', 'Web de cliente'), 'sv_cap_tool': ('Custom tool', 'Herramienta a medida'),
    'sv_cap_app': ('My own app', 'App propia'), 'sv_cap_apps': ('My own apps', 'Apps propias'),
    'sv_kick': ('What I build', 'Lo que construyo'), 'sv_see': ('See the project', 'Ver el proyecto'),
    'sv3_t': ('Tailor-made', 'A medida'),
    'sv_hw_lead': ('Four steps, and you are in the loop in every one. Try them.', 'Cuatro pasos, y estás al tanto de cada uno. Pruébalos.'),
    'sv_step': ('Step', 'Paso'), 'sv_of': ('of', 'de'),
    'sv_try1': ('Pick an option and start the conversation.', 'Pulsa una opción y empieza la conversación.'),
    'sv_try2': ('Tick what you want included and accept.', 'Marca lo que quieres incluir y acepta.'),
    'sv_try3': ('Ask for a change and see it instantly.', 'Pide un cambio y míralo al instante.'),
    'sv_try4': ('Press Publish and watch what happens.', 'Pulsa Publicar y mira qué pasa.'),
    'sv_c0': ('Hi, tell me: what do you need?', 'Hola, cuéntame: ¿qué necesitas?'),
    'sv_q1': ('A new website', 'Una web nueva'), 'sv_q2': ('An app', 'Una app'), 'sv_q3': ('Redo my website', 'Rehacer mi web'),
    'sv_r1': ('Great. What should it achieve: enquiries, bookings or sales?', 'Perfecto. ¿Qué quieres que consiga: contactos, reservas o ventas?'),
    'sv_r2': ('Nice. Who will use it and what must it do every day?', 'Genial. ¿Quién la va a usar y qué tiene que hacer cada día?'),
    'sv_r3': ('Okay. I review the one you have and tell you what to keep and what to change.', 'Vale. Reviso la que tienes y te digo qué conservar y qué cambiar.'),
    'sv_qinc': ('What is included', 'Qué incluye'),
    'sv_qi1': ('Design', 'Diseño'), 'sv_qi2': ('Development', 'Programación'), 'sv_qi3': ('Copy', 'Textos'),
    'sv_qi4': ('Publishing and domain', 'Publicación y dominio'), 'sv_qi5': ('Maintenance (optional)', 'Mantenimiento (opcional)'),
    'sv_qfix': ('Fixed figure before we start', 'Cifra cerrada antes de empezar'), 'sv_qacc': ('Accept', 'Aceptar'),
    'sv_qstamp': ('Figure agreed', 'Cifra cerrada'),
    'sv_bh1': ('Your business, in plain sight', 'Tu negocio, a la vista'), 'sv_bh2': ('Made to measure', 'Hecho a tu medida'),
    'sv_bh3': ('Customers who find you', 'Clientes que te encuentran'), 'sv_bcta': ('Get in touch', 'Contactar'),
    'sv_bchg': ('Change this', 'Cambia esto'), 'sv_cc': ('Colour', 'Color'), 'sv_ct': ('Title', 'Título'), 'sv_ci': ('Image', 'Imagen'),
    'sv_ver': ('Version', 'Versión'),
    'sv_lg1': ('Checking links and accessibility', 'Comprobando enlaces y accesibilidad'), 'sv_lg2': ('Building the site', 'Generando la web'),
    'sv_lg3': ('Publishing to Cloudflare', 'Publicando en Cloudflare'),
    'sv_pub': ('Publish', 'Publicar'), 'sv_rep': ('Repeat', 'Repetir'), 'sv_url': ('yourbusiness.com', 'tunegocio.com'),
    'sv_prev': ('Previous step', 'Paso anterior'), 'sv_next': ('Next step', 'Paso siguiente'), 'sv_pause': ('Pause or resume', 'Pausar o reanudar'),
    'sv1_t': ('Websites', 'Webs'),
    'sv1_d': ('Business websites with their own identity, built with care under the hood: semantic HTML, metadata and technical SEO from the first line.',
              'Webs de negocio con identidad propia, cuidadas por dentro: HTML semántico, metadatos y SEO técnico desde la primera línea.'),
    'sv1_f1': ('Blog and structure planned to rank', 'Blog y estructura pensados para posicionar'),
    'sv1_f2': ('Contact form and analytics set up', 'Formulario de contacto y analítica configurados'),
    'sv1_f3': ('Domain migration that keeps email and data', 'Migración de dominio sin perder correo ni datos'),
    'sv1_f4': ('Visual identity and copy included', 'Identidad visual y textos incluidos'),
    'sv2_t': ('Web apps', 'Apps web'),
    'sv2_d': ('Full applications in the browser, installable as a PWA: interface, database and API designed and built by me.',
              'Aplicaciones completas en el navegador, instalables como PWA: interfaz, base de datos y API diseñadas y programadas por mí.'),
    'sv2_f1': ('React 19, TypeScript and Vite, installable as a PWA', 'React 19, TypeScript y Vite, instalable como PWA'),
    'sv2_f2': ('Supabase (PostgreSQL) with Google sign-in and row-level security', 'Supabase (PostgreSQL) con login de Google y seguridad por filas'),
    'sv2_f3': ('Own engine in Python: pandas, NLTK and TF-IDF', 'Motor propio en Python: pandas, NLTK y TF-IDF'),
    'sv2_f4': ('External APIs: Open Food Facts and TMDb', 'APIs externas: Open Food Facts y TMDb'),
    'sv3_d': ('Internal tools built around how your business works: clients, projects, calendar and reminders on a single screen.',
              'Herramientas internas hechas a partir de cómo trabaja tu negocio: clientes, proyectos, calendario y recordatorios en una sola pantalla.'),
    'sv3_f1': ('API with Hono on Cloudflare Workers', 'API con Hono sobre Cloudflare Workers'),
    'sv3_f2': ('D1 (SQLite) with Drizzle ORM and versioned migrations', 'D1 (SQLite) con Drizzle ORM y migraciones versionadas'),
    'sv3_f3': ('React 19 and TypeScript interface, installable as a PWA', 'Interfaz en React 19 y TypeScript, instalable como PWA'),
    'sv3_f4': ('Optional maintenance', 'Mantenimiento opcional'),
}

CK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
WHY = [
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="3.6"/><path d="M5 20c.8-4 3.5-6 7-6s6.2 2 7 6"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9h18M7 6.8h.01M10 6.8h.01"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/></svg>',
]


def _bar(url):
    return '<div class="sv-bar"><i></i><i></i><i></i><u>%s</u></div>' % url


def _phone(*layers):
    px = ''.join('<div class="sv-px"><img src="%s" alt="" width="600" height="1298"></div>' % s for s in layers)
    return '<div class="sv-ip"><div class="sv-scr"><div class="sv-di"></div>%s<div class="sv-hi"></div></div></div>' % px


def hero(lang):
    why = ''.join('<li><span class="sv-ic">%s</span><div><b>%s</b><small>%s</small></div></li>' % (WHY[i], T('sv_w%d_t' % (i + 1)), T('sv_w%d_d' % (i + 1)))
                  for i in range(4))
    scene = (
        '<div class="sv-sw"><div class="sv-scene" aria-hidden="true">'
        '<div class="sv-cap sv-c1">%(cl)s · <b>TBH Strategy</b></div>'
        '<div class="sv-dev sv-b1">%(b1)s<img src="img/tbh2-portada-1000.webp" alt="" width="1000" height="625"><span class="sv-shn"></span></div>'
        '<div class="sv-dev sv-b3">%(b3)s<img src="img/dashboard-portada-1000.webp" alt="" width="1000" height="625" loading="lazy"><span class="sv-shn"></span></div>'
        '<div class="sv-cap sv-c3">%(tool)s · <b>Dashboard</b></div>'
        '<div class="sv-cap sv-c2"><span><i>%(app)s · <b>YaComí</b></i><i>%(app)s · <b>¿Qué veo ahora?</b></i></span></div>'
        '<div class="sv-ip sv-hip"><div class="sv-scr"><div class="sv-di"></div>'
        '<div class="sv-px"><img src="%(y)s" alt="" width="600" height="1298"></div><div class="sv-px"><img src="%(q)s" alt="" width="600" height="1298"></div>'
        '<div class="sv-hi"></div></div></div></div></div>') % dict(
        cl=ES['sv_cap_cl'], tool=ES['sv_cap_tool'], app=ES['sv_cap_app'], b1=_bar('tbhstrategy.com'), b3=_bar('Dashboard'),
        y=yimg('movil-escaner-600.webp', lang), q=qimg('movil-600.webp', lang))
    return ('<div class="sv-hh"><div class="sv-htx"><h1 class="h1">%(w_h1)s</h1><p class="sv-lead">%(lead)s</p>'
            '<div class="sv-cta"><a class="gb" href="#proyectos"><span>%(b1)s</span></a><a class="og" href="#contacto"><span>%(b2)s</span></a></div>'
            '<ul class="sv-why">%(why)s</ul></div>%(scene)s</div>') % dict(
        w_h1=T('w_h1'), lead=T('sv_lead'), b1=T('w_btn1'), b2=T('w_btn2'), why=why, scene=scene)


def _panel(i, on, bg, key, bgdims, feats, links, vis, pj):
    ul = ''.join('<li>%s<span>%s</span></li>' % (CK, T('sv%d_f%d' % (key, k))) for k in range(1, feats + 1))
    return ('<div class="sv-pn%(on)s" data-i="%(i)d"><img class="sv-bgi" src="%(bg)s" alt="" width="%(w)d" height="%(h)d" loading="lazy">'
            '<button type="button" class="sv-cl" aria-expanded="%(ae)s"><span aria-hidden="true">+</span><b>%(t)s</b><span aria-hidden="true" style="opacity:0">+</span></button>'
            '<div class="sv-ex"><div class="sv-tx"><small>%(kick)s</small><h3>%(t)s</h3><p>%(d)s</p><ul>%(ul)s</ul><div class="sv-lk">%(links)s</div></div>'
            '<div class="sv-vis"><div class="sv-tl3">%(vis)s<div class="sv-pj">%(pj)s</div></div></div></div></div>') % dict(
        on=' sv-on' if on else '', i=i, bg=bg, w=bgdims[0], h=bgdims[1], ae='true' if on else 'false', t=T('sv%d_t' % key), kick=T('sv_kick'),
        d=T('sv%d_d' % key), ul=ul, links=links, vis=vis, pj=pj)


def _og(href, label, ext=False):
    x = ' target="_blank" rel="noopener noreferrer"' if ext else ''
    return '<a class="og" href="%s"%s><span>%s · %s</span></a>' % (href, x, T('sv_see'), label)


def showcase(lang):
    ph = lambda cls, img, bg: ('<div class="sv-ph sv-%s"><div class="sv-ip"><div class="sv-scr"><div class="sv-di"></div>'
                               '<div class="sv-px2" style="background:%s"><img src="%s" alt="" width="600" height="1298" loading="lazy"></div><div class="sv-hi"></div></div></div></div>') % (cls, bg, img)
    fr = lambda img, url: '<div class="sv-fr">%s<img src="%s" alt="" width="1000" height="625" loading="lazy"></div>' % (_bar(url), img)
    p1 = _panel(0, True, 'img/tbh2-portada-1000.webp', 1, (1000, 625), 4, _og(TBH_WEB, 'TBH Strategy', True),
                fr('img/tbh2-portada-1000.webp', 'tbhstrategy.com'), '%s · <b>TBH Strategy</b>' % ES['sv_cap_cl'])
    p2 = _panel(1, False, yimg('portada-1000.webp', lang), 2, (1000, 563), 4,
                _og(YCM, 'YaComí') + _og(QVA, '¿Qué veo ahora?'),
                ph('p1', yimg('movil-anadir-600.webp', lang), '#8E948B') + ph('p2', qimg('movil-resultado-600.webp', lang), '#0b0d11'),
                '%s · <b>YaComí</b> y <b>¿Qué veo ahora?</b>' % ES['sv_cap_apps'])
    p3 = _panel(2, False, 'img/dashboard-portada-1000.webp', 3, (1000, 625), 4, _og(DSH, 'Dashboard'),
                fr('img/dashboard-portada-1000.webp', 'Dashboard'), '%s · <b>Dashboard</b>' % ES['sv_cap_tool'])
    return '<div class="wrap"><div class="sv-sc">%s%s%s</div></div>' % (p1, p2, p3)


def how():
    steps = [(T('hw%d_t' % k), T('hw%d_d' % k), T('sv_try%d' % k)) for k in range(1, 5)]
    rail = ''.join('<button type="button" class="sv-rs%s" data-k="%d" role="tab" aria-selected="%s"><span class="sv-cr"><svg class="sv-rg" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22"/></svg>'
                   '<span class="sv-n">%d</span></span><b>%s</b></button>' % (' sv-act' if k == 0 else '', k, 'true' if k == 0 else 'false', k + 1, s[0]) for k, s in enumerate(steps))
    info = ''.join('<div class="sv-ii%s" data-k="%d"><small>%s %d %s 4</small><h3>%s</h3><p>%s</p><div class="sv-try">%s</div></div>' % (
        ' sv-on' if k == 0 else '', k, T('sv_step'), k + 1, T('sv_of'), s[0], s[1], s[2]) for k, s in enumerate(steps))
    chips = ''.join('<button type="button" data-q="%d">%s</button>' % (j, T('sv_q%d' % (j + 1))) for j in range(3))
    qi = ''.join('<button type="button" class="sv-qi%s"><span class="sv-bx">%s</span>%s</button>' % (' sv-ck' if j < 4 else '', CK, T('sv_qi%d' % (j + 1))) for j in range(5))
    lg = ''.join('<div class="sv-ln"><span class="sv-sp"></span><span class="sv-ok">%s</span>%s</div>' % (CK, T('sv_lg%d' % (j + 1))) for j in range(3))
    demos = (
        '<div class="sv-dmx sv-on" data-k="0"><div class="sv-ch"></div><div class="sv-chips" data-r="chat">%s</div></div>'
        '<div class="sv-dmx" data-k="1"><div class="sv-qd"><div class="sv-qh"><b>%s</b><span>%s</span></div>%s'
        '<div class="sv-qf"><span>%s</span><button type="button" class="sv-acc">%s</button></div><div class="sv-stamp">%s<span>%s</span></div></div></div>'
        '<div class="sv-dmx" data-k="2"><div class="sv-bw"><div class="sv-bb1"><i></i><i></i><i></i><u>%s</u></div><div class="sv-bbody"><div class="sv-bt"><h4>%s</h4><s></s><s></s><span class="sv-bcta">%s</span></div><div class="sv-bim"></div></div>'
        '<span class="sv-tag">%s</span></div><div class="sv-chips"><button type="button" data-c="0">%s</button><button type="button" data-c="1">%s</button><button type="button" data-c="2">%s</button><span class="sv-ver">%s 1</span></div></div>'
        '<div class="sv-dmx" data-k="3"><div class="sv-lgw"><div class="sv-lg">%s</div><div class="sv-gl"><div class="sv-globe"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18"/></svg></div>'
        '<div class="sv-up"><b>Online</b><span>%s</span></div></div><button type="button" class="sv-pub">%s</button></div></div>') % (
        chips, T('hw2_t'), T('sv_qinc'), qi, T('sv_qfix'), T('sv_qacc'), CK, T('sv_qstamp'), ES['sv_url'], T('sv_bh1'), T('sv_bcta'), T('sv_bchg'),
        T('sv_cc'), T('sv_ct'), T('sv_ci'), T('sv_ver'), lg, T('sv_url'), T('sv_pub'))
    return ('<div class="wrap"><div class="sv-hw" data-a="0"><div class="sv-ttl"><h2 class="h2">%s</h2><p>%s</p></div>'
            '<div class="sv-rail" role="tablist">%s</div>'
            '<div class="sv-stg"><div class="sv-dm">%s</div><div class="sv-inf"><div class="sv-infw" aria-live="polite">%s</div>'
            '<div class="sv-ctl"><button type="button" class="sv-pv" aria-label="%s">‹</button><button type="button" class="sv-pp" aria-label="%s"><i></i><i></i></button><button type="button" class="sv-nx" aria-label="%s">›</button></div></div></div>'
            '<div class="sv-end"><a class="og" href="#contacto"><span>%s</span></a></div></div></div>') % (
        T('hw_title'), T('sv_hw_lead'), rail, demos, info, ES['sv_prev'], ES['sv_pause'], ES['sv_next'], T('w_btn2'))


CSS = r'''
.sv-hh{display:grid;grid-template-columns:1fr 504px;gap:24px;align-items:center;padding:30px 20px 0;min-height:650px;position:relative;
 background:radial-gradient(520px 360px at 85% 42%,rgba(56,189,248,.2),transparent 70%)}
.sv-hh h1{font-size:3.1rem;line-height:1.04;letter-spacing:-.02em;max-width:500px}
.sv-hh .sv-lead{margin:16px 0 22px;color:var(--muted);font-size:1.08rem;max-width:470px}
.sv-hh .sv-cta{display:flex;gap:12px;flex-wrap:wrap}
.sv-why{list-style:none;margin:24px 0 0;padding:0;display:grid;gap:2px;max-width:500px}
.sv-why li{display:flex;gap:14px;align-items:center;padding:8px 12px;margin:0 -12px;border-radius:16px;transition:background .25s,transform .25s}
.sv-why li:hover{background:#F1F5FD;transform:translateX(5px)}
.sv-why .sv-ic{width:40px;height:40px;border-radius:12px;background:linear-gradient(135deg,var(--ink),#1B46C8);display:grid;place-items:center;flex:none;box-shadow:0 10px 18px -12px rgba(11,31,58,.8);transition:transform .3s}
.sv-why li:hover .sv-ic{transform:rotate(-6deg) scale(1.08)}
.sv-why .sv-ic svg{width:20px;height:20px;stroke:#fff;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.sv-why b{display:block;font-size:1rem;line-height:1.25}
.sv-why small{display:block;color:var(--muted);font-size:.86rem;line-height:1.35}
.sv-scene{position:relative;width:504px;height:580px;margin:0 auto}
@keyframes svfl{50%{transform:translateY(-7px)}}
.sv-bar{display:flex;align-items:center;gap:6px;padding:9px 12px;background:#F3F6FB;border-bottom:1px solid var(--line)}
.sv-bar i{width:9px;height:9px;border-radius:50%;background:#C8D1DE}
.sv-bar i:nth-child(1){background:#FF6159}
.sv-bar i:nth-child(2){background:#FFBD2E}
.sv-bar i:nth-child(3){background:#28C940}
.sv-bar u{flex:1;margin-left:8px;height:18px;border-radius:9px;background:#fff;border:1px solid var(--line);font:500 .66rem/16px Barlow;color:var(--muted);text-align:center;text-decoration:none}
.sv-dev{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 34px 60px -30px rgba(11,31,58,.55);transition:transform .5s cubic-bezier(.2,.8,.3,1),box-shadow .5s}
.sv-dev img{display:block;width:100%;height:auto}
.sv-dev:hover{transform:translateY(-8px) scale(1.02);box-shadow:0 44px 70px -28px rgba(27,70,200,.6)}
.sv-dev.sv-b1{left:0;top:36px;width:340px;animation:svfl 8s ease-in-out infinite}
.sv-dev.sv-b3{left:40px;top:318px;width:290px;animation:svfl 9s ease-in-out -3s infinite;z-index:1}
.sv-dev .sv-shn{position:absolute;inset:0;background:linear-gradient(110deg,transparent 40%,rgba(255,255,255,.55) 50%,transparent 60%);transform:translateX(-120%);animation:svshn 6s 1s ease-in-out infinite;pointer-events:none}
@keyframes svshn{0%{transform:translateX(-120%)}35%,100%{transform:translateX(120%)}}
.sv-cap{position:absolute;font:600 .74rem Barlow;color:var(--muted);display:flex;align-items:center;gap:8px;white-space:nowrap}
.sv-cap::before{content:"";width:22px;height:1.5px;background:var(--acc)}
.sv-cap b{color:var(--ink);font-weight:700}
.sv-cap.sv-c1{left:0;top:8px}
.sv-cap.sv-c3{left:40px;top:545px}
.sv-ip{position:relative;width:206px;height:424px;border-radius:48px;background:linear-gradient(145deg,#4A5163,#10151E 38%,#2B3342 70%,#4A5163);padding:6px;box-shadow:inset 0 0 0 1.5px #667187,inset 0 0 0 3.5px #0b0f16,0 44px 70px -30px rgba(11,31,58,.8)}
.sv-ip .sv-scr{position:relative;width:100%;height:100%;border-radius:42px;background:#fff;overflow:hidden}
.sv-ip .sv-di{position:absolute;top:10px;left:50%;transform:translateX(-50%);width:66px;height:20px;border-radius:12px;background:#000;z-index:6}
.sv-ip .sv-hi{position:absolute;bottom:7px;left:50%;transform:translateX(-50%);width:70px;height:4px;border-radius:2px;background:rgba(11,31,58,.75);z-index:6}
.sv-ip .sv-px{position:absolute;inset:0;opacity:0;animation:svpx 9s infinite;background:#8E948B}
.sv-ip .sv-px+.sv-px{background:#0b0d11}
.sv-ip .sv-px+.sv-px{animation-delay:4.5s}
.sv-ip .sv-px img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:top}
@keyframes svpx{0%{opacity:0}6%,44%{opacity:1}50%,100%{opacity:0}}
.sv-hh .sv-ip{position:absolute;right:0;top:40px;animation:svfl 8s ease-in-out -4s infinite;z-index:3}
.sv-cap.sv-c2{right:0;top:8px;flex-direction:row-reverse}
.sv-cap.sv-c2::before{width:22px}
.sv-cap.sv-c2 span{display:block;position:relative;height:1.1em;min-width:150px;text-align:right}
.sv-cap.sv-c2 span i{position:absolute;right:0;top:0;opacity:0;font-style:normal;animation:svpx 9s infinite}
.sv-cap.sv-c2 span i:nth-child(2){animation-delay:4.5s}
.sv-sc{display:flex;gap:12px;height:450px;margin:24px 14px 20px}
.sv-pn{position:relative;flex:1;min-width:0;border-radius:30px;overflow:hidden;cursor:pointer;color:#fff;isolation:isolate;
 background:linear-gradient(150deg,#0B1F3A,#12295E 60%,#1B46C8);transition:flex .8s cubic-bezier(.3,.7,.2,1),box-shadow .5s}
.sv-pn:nth-child(2){background:linear-gradient(150deg,#0B1F3A,#0F3A5C 55%,#1596C9)}
.sv-pn:nth-child(3){background:linear-gradient(150deg,#0B1F3A,#1B2A6B 55%,#6D4BE0)}
.sv-pn.sv-on{flex:5.2;box-shadow:0 36px 60px -34px rgba(11,31,58,.8)}
.sv-pn::before{content:"";position:absolute;inset:0;z-index:-1;background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:40px 40px;-webkit-mask-image:radial-gradient(80% 90% at 70% 20%,#000,transparent);mask-image:radial-gradient(80% 90% at 70% 20%,#000,transparent)}
.sv-pn .sv-bgi{position:absolute;inset:-12px;z-index:-1;background-size:cover;background-position:center top;opacity:.34;filter:blur(1.5px) saturate(.9);transition:opacity .6s,transform .8s}
.sv-pn .sv-bgi::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,31,58,.15),rgba(11,31,58,.8))}
.sv-pn.sv-on .sv-bgi{opacity:0;transform:scale(1.08)}
.sv-pn:hover:not(.sv-on) .sv-bgi{opacity:.55}
.sv-pn .sv-cl{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:26px 0;transition:opacity .4s}
.sv-pn.sv-on .sv-cl{opacity:0;pointer-events:none}
.sv-pn .sv-cl b{writing-mode:vertical-rl;transform:rotate(180deg);font:600 1.5rem Barlow;letter-spacing:.02em}
.sv-pn .sv-cl>span{width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.14);display:grid;place-items:center;font-size:1.3rem;transition:transform .3s,background .3s}
.sv-pn:hover:not(.sv-on) .sv-cl>span{transform:scale(1.12);background:rgba(255,255,255,.28)}
.sv-pn .sv-ex{position:absolute;inset:0;display:grid;grid-template-columns:310px 1fr;gap:10px;padding:34px 30px 34px 34px;opacity:0;pointer-events:none;transition:opacity .35s}
.sv-pn.sv-on .sv-ex{opacity:1;pointer-events:auto;transition:opacity .5s .35s}
.sv-pn .sv-tx small{display:block;font:600 .72rem Barlow;letter-spacing:.1em;text-transform:uppercase;color:#8DD4FF;margin-bottom:8px}
.sv-pn .sv-tx h3{font-size:2rem;line-height:1.1;letter-spacing:-.01em}
.sv-pn .sv-tx p{margin:10px 0 16px;color:#C5D3EC;font-size:.98rem;line-height:1.5}
.sv-pn .sv-tx ul{list-style:none;margin:0 0 20px;padding:0;display:grid;gap:8px}
.sv-pn .sv-tx li{display:flex;gap:10px;align-items:flex-start;font-size:.9rem;line-height:1.35;opacity:0;transform:translateX(-12px)}
.sv-pn.sv-on .sv-tx li{animation:svslin .5s both}
.sv-pn.sv-on .sv-tx li:nth-child(1){animation-delay:.55s}
.sv-pn.sv-on .sv-tx li:nth-child(2){animation-delay:.7s}
.sv-pn.sv-on .sv-tx li:nth-child(3){animation-delay:.85s}
.sv-pn.sv-on .sv-tx li:nth-child(4){animation-delay:1s}
@keyframes svslin{from{opacity:0;transform:translateX(-12px)}to{opacity:1;transform:none}}
.sv-pn .sv-tx li svg{width:18px;height:18px;stroke:#7BE0FF;fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.sv-pn .sv-vis{position:relative;perspective:1000px}
.sv-pn .sv-vis .sv-tl3{position:absolute;inset:0;transform:rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .3s ease-out}
.sv-pn .sv-fr{position:absolute;background:rgb(255,255,255);border-radius:16px;overflow:hidden;box-shadow:0 40px 60px -26px rgba(0,0,0,.65);transform:translateY(24px) scale(.96);opacity:0}
.sv-pn.sv-on .sv-fr{animation:svrise .8s .45s cubic-bezier(.2,.8,.3,1) both}
@keyframes svrise{from{opacity:0;transform:translateY(34px) scale(.95)}to{opacity:1;transform:none}}
.sv-pn .sv-fr img{display:block;width:100%;height:auto}
.sv-pn .sv-fr .sv-bar{background:#EEF2F8}
.sv-pn .sv-pj{position:absolute;right:4px;bottom:-4px;font:600 .74rem Barlow;color:#C5D3EC}
.sv-pn .sv-pj b{color:#fff}
.sv-pn .sv-tl-bar{position:absolute;left:0;bottom:0;height:3px;width:0;background:linear-gradient(90deg,#fff,var(--acc2))}
.sv-pn .sv-tl-bar{display:none}
@keyframes svfillbar{to{width:100%}}
.sv-pn .sv-fr{left:0;width:100%;top:0;bottom:0;margin:auto 0;height:fit-content}
.sv-pn .sv-tx{align-self:center}
.sv-pn .sv-ph{position:absolute;width:165px;height:340px;opacity:0}
.sv-pn.sv-on .sv-ph{animation:svrise .8s .45s cubic-bezier(.2,.8,.3,1) both}
.sv-pn.sv-on .sv-ph.sv-p2{animation-delay:.65s}
.sv-pn .sv-ph .sv-ip{transform:scale(.72);transform-origin:0 0;box-shadow:inset 0 0 0 1.5px #667187,inset 0 0 0 3.5px #0b0f16,0 40px 60px -24px rgba(0,0,0,.7)}
.sv-ph .sv-px2{position:absolute;inset:0;background:#FDF3E4}
.sv-ph .sv-px2 img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:top}
.sv-ph.sv-p1{left:30px;top:44px}
.sv-ph.sv-p2{left:196px;top:6px}
.sv-v3f{left:0;top:30px;width:100%}
.sv-pn .og{height:46px;padding:0 24px;color:#fff;border-color:rgba(255,255,255,.55);--c1:#fff;--c2:#DCE8FF}
.sv-pn .og:hover{color:rgb(11,31,58);border-color:#fff;box-shadow:0 18px 34px -14px rgba(56,189,248,.7)}
.sv-hw{margin:6px 14px 0;border-radius:32px;padding:44px 30px 40px;position:relative;overflow:hidden;color:#fff;
 background:radial-gradient(520px 320px at 85% -10%,rgba(56,189,248,.35),transparent 70%),radial-gradient(480px 300px at 0 110%,rgba(36,87,230,.5),transparent 70%),linear-gradient(135deg,#0B1F3A,#10285A 60%,#16367F)}
.sv-hw::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:46px 46px;-webkit-mask-image:radial-gradient(70% 90% at 50% 20%,#000,transparent);mask-image:radial-gradient(70% 90% at 50% 20%,#000,transparent)}
.sv-hw .sv-ttl{position:relative;text-align:center}
.sv-hw .sv-ttl h2{font-size:2.5rem;letter-spacing:-.01em}
.sv-hw .sv-ttl em{background:linear-gradient(90deg,#fff,#8DD4FF);-webkit-background-clip:text;background-clip:text}
.sv-hw .sv-ttl p{margin:6px 0 0;color:#B8C7E4}
.sv-hw .sv-end{position:relative;display:flex;justify-content:center;margin-top:34px}
.sv-hw .og{color:#fff;border-color:rgba(255,255,255,.5);--c1:#fff;--c2:#DCE8FF}
.sv-hw .og:hover{color:rgb(11,31,58);border-color:#fff;box-shadow:0 18px 34px -14px rgba(56,189,248,.7)}
.sv-hw{padding:44px 30px 38px}
.sv-rail{position:relative;display:grid;grid-template-columns:repeat(4,1fr);margin-top:34px}
.sv-rail::before{content:"";position:absolute;left:12.5%;right:12.5%;top:23px;height:3px;border-radius:2px;background:rgba(255,255,255,.18);z-index:0}
.sv-rail::after{content:"";position:absolute;left:12.5%;top:23px;height:3px;border-radius:2px;background:linear-gradient(90deg,#fff,var(--acc2));box-shadow:0 0 16px rgba(56,189,248,.9);width:0;transition:width .9s cubic-bezier(.3,.7,.2,1);z-index:0}
.sv-hw[data-a="1"] .sv-rail::after{width:25%}
.sv-hw[data-a="2"] .sv-rail::after{width:50%}
.sv-hw[data-a="3"] .sv-rail::after{width:75%}
.sv-rs{position:relative;z-index:1;background:none;border:0;color:#fff;font:inherit;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:10px;padding:0}
.sv-rs .sv-cr{position:relative;width:46px;height:46px;border-radius:50%;background:#16367F;box-shadow:inset 0 0 0 2px rgba(255,255,255,.35);display:grid;place-items:center;font-weight:700;font-size:1.05rem;transition:background .4s,color .4s,box-shadow .4s,transform .4s}
.sv-rs .sv-cr .sv-n{position:relative;z-index:1}
.sv-rs .sv-rg{position:absolute;inset:0;width:100%;height:100%;transform:rotate(-90deg);fill:none;stroke:#8DD4FF;stroke-width:3;stroke-linecap:round;stroke-dasharray:138;stroke-dashoffset:138;opacity:0}
.sv-rs b{font-size:1.1rem;opacity:.7;transition:opacity .3s}
.sv-rs:hover .sv-cr{transform:scale(1.1);box-shadow:inset 0 0 0 2px #8DD4FF}
.sv-rs:hover b,.sv-rs.sv-act b{opacity:1}
.sv-rs.sv-act .sv-cr{background:rgb(255,255,255);color:rgb(11,31,58);box-shadow:0 0 0 7px rgba(56,189,248,.28),0 0 28px rgba(56,189,248,.9);transform:scale(1.1)}
.sv-rs.sv-act .sv-rg{opacity:0}
.sv-hw:not(.sv-hold) .sv-rs.sv-act:not(.sv-paused) .sv-rg{}
.sv-rs.sv-done .sv-cr{background:#1F4FD0;box-shadow:inset 0 0 0 2px #8DD4FF}
@keyframes svringp{to{stroke-dashoffset:0}}
.sv-stg{position:relative;margin-top:22px;display:grid;grid-template-columns:1.2fr 1fr;gap:28px;border:1px solid rgba(255,255,255,.16);border-radius:26px;background:linear-gradient(180deg,rgba(255,255,255,.1),rgba(255,255,255,.04));padding:22px;box-shadow:0 30px 60px -34px rgba(0,0,0,.7),0 0 60px -20px rgba(56,189,248,.35)}
.sv-dm{position:relative;height:344px;border-radius:18px;background:rgba(7,18,38,.6);border:1px solid rgba(255,255,255,.1);overflow:hidden}
.sv-dmx{position:absolute;inset:0;padding:18px;opacity:0;visibility:hidden;transform:translateX(26px);transition:opacity .45s,transform .45s,visibility .45s}
.sv-dmx.sv-on{opacity:1;visibility:visible;transform:none}
.sv-inf{display:flex;flex-direction:column;justify-content:space-between;padding:6px 6px 0 0}
.sv-infw .sv-ii{display:none}
.sv-infw .sv-ii.sv-on{display:block;animation:svhin .5s both}
.sv-ii small{display:block;font:600 .74rem Barlow;letter-spacing:.1em;text-transform:uppercase;color:#8DD4FF;margin-bottom:10px}
.sv-ii h3{font-size:2.3rem;letter-spacing:-.01em;line-height:1.05}
.sv-ii p{margin:12px 0 18px;color:#C5D3EC;font-size:1.05rem;line-height:1.5}
.sv-ii .sv-try{display:inline-flex;align-items:center;gap:9px;color:#fff;font-weight:600;font-size:.95rem;background:rgba(56,189,248,.16);border:1px solid rgba(141,212,255,.4);border-radius:999px;padding:8px 16px}
.sv-ii .sv-try::before{content:"";width:8px;height:8px;border-radius:50%;background:#8DD4FF;animation:svring2 1.6s infinite}
@keyframes svring2{0%{box-shadow:0 0 0 0 rgba(141,212,255,.7)}100%{box-shadow:0 0 0 10px rgba(141,212,255,0)}}
.sv-ctl{display:flex;gap:10px;margin-top:18px}
.sv-ctl button{width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.08);color:#fff;font:400 1.6rem/1 Barlow;cursor:pointer;display:grid;place-items:center;transition:background .25s,transform .25s}
.sv-ctl button:hover{background:rgb(255,255,255);color:rgb(11,31,58);transform:translateY(-2px)}
.sv-ctl .sv-pp i{width:4px;height:14px;background:currentColor;border-radius:2px;margin:0 2px;display:inline-block}
.sv-ctl .sv-pp{display:flex;align-items:center;justify-content:center}
.sv-ctl .sv-pp.sv-off i:first-child{width:0;height:0;background:none;border-left:11px solid currentColor;border-top:7px solid transparent;border-bottom:7px solid transparent;border-radius:0;margin:0}
.sv-ctl .sv-pp.sv-off i:last-child{display:none}
.sv-ch{height:calc(100% - 50px);display:flex;flex-direction:column;justify-content:flex-end;gap:10px;overflow:hidden}
.sv-bbl{max-width:76%;padding:10px 15px;border-radius:17px;font-size:.95rem;line-height:1.35;animation:svhin .35s both}
.sv-bbl.sv-me{align-self:flex-start;background:rgba(255,255,255,.14);border-bottom-left-radius:4px}
.sv-bbl.sv-cl{align-self:flex-end;background:var(--acc);border-bottom-right-radius:4px}
.sv-bbl.sv-ty{display:flex;gap:4px;align-self:flex-start;background:rgba(255,255,255,.14);border-bottom-left-radius:4px}
.sv-bbl.sv-ty u{width:7px;height:7px;border-radius:50%;background:rgb(255,255,255);animation:svbn 1s infinite}
.sv-bbl.sv-ty u:nth-child(2){animation-delay:.15s}
.sv-bbl.sv-ty u:nth-child(3){animation-delay:.3s}
.sv-chips{position:absolute;left:18px;right:18px;bottom:16px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.sv-chips button{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.35);color:#fff;border-radius:999px;font:600 .88rem Barlow;padding:8px 15px;cursor:pointer;transition:background .25s,color .25s,transform .25s}
.sv-chips button:hover{background:rgb(255,255,255);color:rgb(11,31,58);transform:translateY(-2px)}
.sv-chips .sv-ver{margin-left:auto;font:600 .8rem Barlow;color:#8DD4FF;font-style:normal}
.sv-qd{position:relative;height:100%;background:rgb(255,255,255);color:rgb(11,31,58);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:4px}
.sv-qh{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:6px;border-bottom:1px solid #E3EAF6}
.sv-qh b{font-size:1.1rem}
.sv-qh span{font-size:.78rem;color:#5C6B85}
.sv-qi{display:flex;align-items:center;gap:11px;background:none;border:0;font:600 .94rem Barlow;color:rgb(11,31,58);padding:6px 4px;border-radius:9px;cursor:pointer;text-align:left;transition:background .2s}
.sv-qi:hover{background:#EEF3FF}
.sv-qi .sv-bx{width:22px;height:22px;border-radius:7px;border:2px solid #B9C6DE;display:grid;place-items:center;transition:all .25s;flex:none}
.sv-qi .sv-bx svg{width:14px;height:14px;stroke:#fff;fill:none;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round;transform:scale(0);transition:transform .3s cubic-bezier(.3,1.6,.5,1)}
.sv-qi.sv-ck .sv-bx{background:#2457E6;border-color:#2457E6}
.sv-qi.sv-ck .sv-bx svg{transform:scale(1)}
.sv-qf{margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:10px;padding-top:8px;border-top:1px solid #E3EAF6;font-size:.82rem;color:#5C6B85}
.sv-acc{background:linear-gradient(90deg,#0B1F3A,#2457E6);color:#fff;border:0;border-radius:999px;font:700 .86rem Barlow;padding:9px 20px;cursor:pointer;transition:transform .25s,box-shadow .25s}
.sv-acc:hover{transform:translateY(-2px);box-shadow:0 10px 20px -8px rgba(36,87,230,.7)}
.sv-stamp{position:absolute;right:18px;top:48px;display:flex;align-items:center;gap:8px;border:3px solid #1FA45A;color:#1FA45A;border-radius:12px;padding:6px 13px;font:800 .95rem Barlow;text-transform:uppercase;letter-spacing:.05em;transform:rotate(-8deg) scale(2.2);opacity:0;pointer-events:none;background:rgba(255,255,255,.92)}
.sv-stamp svg{width:20px;height:20px;stroke:#1FA45A;fill:none;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round}
.sv-stamp.sv-on{animation:svstm .5s cubic-bezier(.3,1.5,.5,1) both}
@keyframes svstm{to{transform:rotate(-8deg) scale(1);opacity:1}}
.sv-bw{position:relative;height:calc(100% - 50px);background:rgb(255,255,255);border-radius:12px;overflow:hidden;--ac:#2457E6}
.sv-bb1{height:26px;background:#EEF2F8;display:flex;align-items:center;gap:5px;padding:0 10px}
.sv-bb1 i{width:8px;height:8px;border-radius:50%;background:#C9D3E5}
.sv-bb1 u{margin-left:8px;text-decoration:none;font:600 .68rem Barlow;color:#5C6B85;background:rgb(255,255,255);border-radius:6px;padding:2px 14px}
.sv-bbody{display:grid;grid-template-columns:1.2fr 1fr;gap:16px;padding:16px;height:calc(100% - 26px)}
.sv-bt h4{font:700 1.35rem/1.1 Barlow;color:#0B1F3A;margin-bottom:10px;transition:opacity .3s}
.sv-bt s{display:block;height:7px;border-radius:4px;background:#DCE5F5;margin-bottom:7px}
.sv-bt s+s{width:70%}
.sv-bcta{display:inline-block;margin-top:8px;background:var(--ac);color:#fff;font:700 .78rem Barlow;border-radius:999px;padding:8px 18px;transition:background .4s}
.sv-bim{border-radius:14px;background:linear-gradient(135deg,var(--ac),#8DD4FF);transition:background .5s}
.sv-tag{position:absolute;right:12px;top:34px;background:var(--acc2);color:rgb(11,31,58);border-radius:10px 10px 2px 10px;font:700 .68rem Barlow;padding:3px 10px;opacity:0;transform:translateY(6px)}
.sv-tag.sv-on{animation:svtg 1.4s both}
@keyframes svtg{0%{opacity:0;transform:translateY(6px)}15%,70%{opacity:1;transform:none}100%{opacity:0}}
.sv-lgw{height:100%;position:relative;display:flex;flex-direction:column;gap:10px}
.sv-lg{display:grid;gap:8px}
.sv-ln{display:flex;align-items:center;gap:11px;font:500 .95rem 'JetBrains Mono',ui-monospace,Menlo,monospace;color:#C5D3EC;background:rgba(255,255,255,.06);border-radius:10px;padding:10px 13px;opacity:.35;transition:opacity .3s}
.sv-ln .sv-sp{width:15px;height:15px;border-radius:50%;border:2px solid rgba(255,255,255,.3);flex:none}
.sv-ln .sv-ok{display:none;width:15px;height:15px;flex:none}
.sv-ln .sv-ok svg{width:15px;height:15px;stroke:#7BE08C;fill:none;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round}
.sv-ln.sv-run{opacity:1}
.sv-ln.sv-run .sv-sp{border-top-color:#8DD4FF;animation:svspin .7s linear infinite}
.sv-ln.sv-done{opacity:1}
.sv-ln.sv-done .sv-sp{display:none}
.sv-ln.sv-done .sv-ok{display:block}
@keyframes svspin{to{transform:rotate(360deg)}}
.sv-gl{display:flex;align-items:center;gap:16px;margin-top:auto;opacity:0;transform:translateY(10px);transition:all .5s}
.sv-gl.sv-on{opacity:1;transform:none}
.sv-gl .sv-globe{position:relative;width:54px;height:54px;border-radius:50%;background:var(--acc);display:grid;place-items:center;flex:none}
.sv-gl .sv-globe svg{width:28px;height:28px;stroke:#fff;fill:none;stroke-width:1.8}
.sv-gl.sv-on .sv-globe::before,.sv-gl.sv-on .sv-globe::after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid #7BE08C;animation:svring 1.8s infinite}
.sv-gl.sv-on .sv-globe::after{animation-delay:.9s}
.sv-gl .sv-up b{display:block;color:#7BE08C;font-size:1.05rem}
.sv-gl .sv-up span{color:#C5D3EC;font-size:.9rem}
.sv-pub{position:absolute;right:0;bottom:0;background:rgb(255,255,255);color:rgb(11,31,58);border:0;border-radius:999px;font:700 .95rem Barlow;padding:11px 26px;cursor:pointer;transition:transform .25s,box-shadow .25s}
.sv-pub:hover{transform:translateY(-2px);box-shadow:0 12px 24px -10px rgba(56,189,248,.8)}
.sv-pub[disabled]{opacity:.5;cursor:default;transform:none}

@keyframes svhin{from{opacity:0;transform:translateY(8px)}}
@keyframes svbn{50%{transform:translateY(-4px);opacity:.6}}
@keyframes svring{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.6);opacity:0}}
.sv-hero{text-align:left;overflow-x:clip}
.sv-hero .sv-hh .h1{font-size:3.1rem;line-height:1.04;letter-spacing:-.02em;max-width:500px;margin:0;text-align:left}
.sv-hero .sv-hh .sv-lead{text-align:left;text-wrap:pretty}
.sv-hh{max-width:1160px;margin:0 auto}
.sv-htx,.sv-sw{min-width:0}
.sv-cta .gb,.sv-cta .og{flex:none}
.sv-sc{margin:34px 0 0;height:520px}
.sv-pn .sv-tx ul{margin-bottom:16px;gap:7px}
.sv-pn .sv-ex{padding-top:30px;padding-bottom:30px}
.sv-lk{display:flex;gap:10px;flex-wrap:wrap}
.sv-pn .sv-cl b{white-space:nowrap}
.sv-ip .sv-px+.sv-px img{top:24px;height:calc(100% - 24px)}
.sv-pn .sv-cl{background:none;border:0;color:inherit;font:inherit;width:100%;height:100%;cursor:pointer}
.sv-pn .sv-ex{visibility:hidden;transition:opacity .35s,visibility 0s .35s}
.sv-pn.sv-on .sv-ex{visibility:visible;transition:opacity .5s .35s,visibility 0s}
.sv-pn.sv-on .sv-cl{visibility:hidden}
.sv-pn .sv-bgi{position:absolute;inset:-12px;z-index:-1;width:calc(100% + 24px);height:calc(100% + 24px);object-fit:cover;object-position:center top;opacity:.34;filter:blur(1.5px) saturate(.9);transition:opacity .6s,transform .8s;max-width:none}
.sv-pn.sv-on .sv-bgi{opacity:0;transform:scale(1.08)}
.sv-pn:hover:not(.sv-on) .sv-bgi{opacity:.55}
.sv-hw{margin:0}
.sv-hw .h2{color:#fff;font-size:clamp(2rem,4.6vw,2.8rem);line-height:1.08;margin:0}
.sv-hw .h2 em{background:linear-gradient(90deg,#fff,#8DD4FF);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}
.sv-hw button{font-family:inherit}
.sv-ctl button.sv-pp{display:flex}
@media(max-width:980px){
.sv-hh{grid-template-columns:minmax(0,1fr);min-height:0;gap:6px;padding:6px 20px 0}
.sv-hero .sv-hh .h1{font-size:clamp(2.2rem,8.4vw,3.1rem)}
.sv-why{max-width:none}
.sv-scene{left:50%;transform:translateX(-50%) scale(var(--k,1));transform-origin:top center;margin:0;margin-bottom:calc(580px * (var(--k,1) - 1))}
}
@media(max-width:559px){.sv-scene{--k:.96}}
@media(max-width:519px){.sv-scene{--k:.84}}
@media(max-width:459px){.sv-scene{--k:.74}}
@media(max-width:419px){.sv-scene{--k:.68}}
@media(max-width:379px){.sv-scene{--k:.6}}
@media(max-width:860px){
.sv-sc{flex-direction:column;height:auto;gap:10px;margin-top:26px}
.sv-pn{flex:none!important}
.sv-pn .sv-cl{position:relative;inset:auto;flex-direction:row;height:72px;padding:0 22px}
.sv-pn .sv-cl b{writing-mode:horizontal-tb;transform:none;font-size:1.3rem}
.sv-pn .sv-cl>span:first-child{display:none}.sv-pn .sv-cl>span:last-child{opacity:1!important}
.sv-pn.sv-on .sv-cl{display:none}
.sv-pn .sv-ex{position:relative;inset:auto;display:none;grid-template-columns:1fr;gap:20px;padding:28px 20px 22px}
.sv-pn.sv-on .sv-ex{display:grid}
.sv-pn .sv-vis{height:350px}
.sv-pn .sv-vis .sv-tl3{inset:auto;left:50%;top:0;width:390px;height:350px;transform:translateX(-50%) scale(.8)!important;transform-origin:top center}
.sv-hw{padding:30px 12px 26px;border-radius:26px}
.sv-stg{grid-template-columns:1fr;padding:14px;gap:18px}
.sv-dm{height:350px}
.sv-ch{height:calc(100% - 100px)}
.sv-ii h3{font-size:1.9rem}
.sv-rail{margin-top:26px}
.sv-rs b{font-size:.8rem}
.sv-rs .sv-cr{width:38px;height:38px;font-size:.95rem}
.sv-rail::before,.sv-rail::after{top:18px}
}
@media(max-width:400px){.sv-pn .sv-vis .sv-tl3{transform:translateX(-50%) scale(.72)!important}.sv-pn .sv-vis{height:320px}}
@media(prefers-reduced-motion:reduce){
.sv-pn .sv-tx li,.sv-fr,.sv-ph{opacity:1!important;transform:none!important;animation:none!important}
.sv-px{animation:none!important}.sv-px:first-child{opacity:1!important}.sv-px+.sv-px{display:none}
.sv-dev,.sv-hip,.sv-shn{animation:none!important}.sv-shn{display:none}
.sv-c2 span i{animation:none!important}.sv-c2 span i:nth-child(2){display:none}.sv-c2 span i:first-child{opacity:1}
}

'''

DARK = r'''
html[data-theme=dark] .sv-why .sv-ic{background:linear-gradient(135deg,#16367F,#2457E6)}
html[data-theme=dark] .sv-hw .h2 em,html[data-theme=dark] .sv-hw .sv-ttl em{background-image:linear-gradient(90deg,#fff,#8DD4FF);-webkit-background-clip:text;background-clip:text}
'''
