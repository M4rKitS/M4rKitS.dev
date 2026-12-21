# -*- coding: utf-8 -*-
"""Sección «Medido, no prometido» de la página de inicio: notas reales de Lighthouse (móvil/escritorio, inicio/servicios),
lo que pesa la carga, cómo llega cada cambio a la web y las garantías de seguridad. Los textos salen de STR (claves mz_*),
las cifras de MED (medidas con Lighthouse sobre la web publicada; actualizar cuando cambie el peso de las páginas) y el
comportamiento vive en js/measure.js. Todas las clases llevan el prefijo mz-."""
import json
import re
from common import T

# Mediciones reales (Lighthouse 13.9.0 sobre la web publicada). kib = peso transferido; res = KiB por tipo de recurso.
MED = json.loads('{"home-mobile":{"p":99,"a":100,"b":100,"s":100,"fcp":1.23,"lcp":2.16,"tbt":24,"cls":0.0,"kib":408,"req":51,"tp":4,"res":{"img":161,"font":105,"js":86,"css":33,"page":22}},"home-desktop":{"p":100,"a":100,"b":100,"s":100,"fcp":0.31,"lcp":0.59,"tbt":0,"cls":0.0,"kib":535,"req":67,"tp":4,"res":{"img":285,"font":105,"js":85,"css":35,"page":25}},"services-mobile":{"p":100,"a":100,"b":100,"s":100,"fcp":1.39,"lcp":1.39,"tbt":0,"cls":0,"kib":685,"req":48,"tp":4,"res":{"img":432,"font":105,"js":91,"css":35,"page":21}},"services-desktop":{"p":99,"a":100,"b":100,"s":100,"fcp":0.41,"lcp":0.85,"tbt":0,"cls":0.0,"kib":822,"req":59,"tp":4,"res":{"img":568,"font":105,"js":91,"css":35,"page":22}}}')

STR = {
    'mz_title': ('Measured, not <em>promised</em>', 'Medido, no <em>prometido</em>'),
    'mz_lead': ('These are the real Lighthouse scores, Google\u2019s own tool, for this site as it is live. Below, how every change reaches it safely.',
                'Estas son las notas reales de Lighthouse, la herramienta de Google, sobre esta web ya publicada. Debajo, c\u00f3mo llega cada cambio hasta ella con seguridad.'),
    'mz_mobile': ('Mobile', 'M\u00f3vil'), 'mz_desktop': ('Desktop', 'Escritorio'), 'mz_home': ('Home', 'Inicio'), 'mz_services': ('Services', 'Servicios'),
    'mz_k_p': ('Performance', 'Rendimiento'), 'mz_k_a': ('Accessibility', 'Accesibilidad'), 'mz_k_b': ('Best practices', 'Buenas pr\u00e1cticas'), 'mz_k_s': ('SEO', 'SEO'),
    'mz_h_feel': ('What a visitor feels', 'Lo que nota quien entra'),
    'mz_m_fcp': ('First content appears', 'Se ve el primer contenido'), 'mz_m_lcp': ('Main content appears', 'Se ve lo principal'),
    'mz_m_tbt': ('Reacts to a tap', 'Responde a un toque'), 'mz_m_cls': ('Nothing jumps around', 'Nada se mueve solo'),
    'mz_of': ('of', 'de'),
    'mz_note': ('The bar shows how much of Google\u2019s \u201cgood\u201d limit is used: shorter is better. One pass can move a point or two.',
                'La barra muestra cu\u00e1nto del l\u00edmite que Google da por \u00abbueno\u00bb se usa: cuanto m\u00e1s corta, mejor. Una pasada puede variar un punto o dos.'),
    'mz_h_weight': ('What it weighs on load', 'Lo que pesa al cargar'),
    'mz_r_img': ('Images', 'Im\u00e1genes'), 'mz_r_font': ('Fonts', 'Fuentes'), 'mz_r_js': ('JavaScript', 'JavaScript'), 'mz_r_css': ('Styles', 'Estilos'), 'mz_r_page': ('Page', 'P\u00e1gina'),
    'mz_t_total': ('in total', 'en total'), 'mz_t_req': ('requests', 'peticiones'),
    'mz_t_tp': ('from third parties (Cloudflare statistics only)', 'de terceros (solo estad\u00edsticas de Cloudflare)'),
    'mz_h_flow': ('How every change reaches the site', 'C\u00f3mo llega cada cambio a la web'),
    'mz_n1_t': ('I write the change', 'Escribo el cambio'), 'mz_n1_d': ('Design and code in the same hands', 'Dise\u00f1o y c\u00f3digo en las mismas manos'),
    'mz_n2_t': ('I check it', 'Lo compruebo'), 'mz_n2_d': ('It looks right on phone and desktop, and I make sure no key slips in', 'Se ve bien en m\u00f3vil y escritorio, y reviso que no se cuele ninguna clave'),
    'mz_n3_t': ('It is recorded', 'Queda registrado'), 'mz_n3_d': ('Every change keeps its history and can be rolled back', 'Cada cambio guarda su historial y se puede deshacer'),
    'mz_n4_t': ('It goes live by itself', 'Se publica solo'), 'mz_n4_d': ('On a global network, with no servers to edit by hand', 'En una red global, sin servidores que tocar a mano'),
    'mz_n5_t': ('m4rkits.dev', 'm4rkits.dev'), 'mz_n5_d': ('Live and measured, as you see above', 'En l\u00ednea y medida, como ves arriba'),
    'mz_g1': ('No database or server of my own to attack', 'Sin base de datos ni servidor propio que atacar'),
    'mz_g2': ('No advertising or tracking cookies', 'Sin cookies de publicidad ni de seguimiento'),
    'mz_g3': ('No private keys in the code', 'Ninguna clave privada en el c\u00f3digo'),
    'mz_g4': ('Every change can be undone', 'Cada cambio se puede deshacer'),
    'mz_cta': ('Do not take my word for it: run the same test yourself. It is free and takes half a minute.',
               'No te f\u00edes de mi palabra: p\u00e1sale la misma prueba t\u00fa. Es gratis y tarda medio minuto.'),
    'mz_btn': ('Run the test again', 'Repetir la prueba'),
}

CK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ICONS = [
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 4.5-3.2 7.7-8 9-4.8-1.3-8-4.5-8-9V6z"/><path d="M8.5 12.2l2.4 2.4 4.6-4.8"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="6" r="2.2"/><circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="9" r="2.2"/><path d="M6 8.2v7.6M18 11.2c0 4-6 2-11 5.4"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 18a4 4 0 010-8 5.5 5.5 0 0110.6 1A3.5 3.5 0 0117 18z"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>',
]
PAGESPEED = 'https://pagespeed.web.dev/analysis?url=https%3A%2F%2Fm4rkits.dev%2F'


def section():
    rings = ''.join(
        '<div class="mz-rg"><div class="mz-ring"><svg viewBox="0 0 118 118" aria-hidden="true"><circle class="mz-t" cx="59" cy="59" r="52"/>'
        '<circle class="mz-v" data-k="%s" cx="59" cy="59" r="52"/></svg><b data-n="%s">%d</b></div><span>%s</span></div>' % (
            k, k, MED['home-mobile'][k], T('mz_k_' + k)) for k in 'pabs')
    nodes = ''.join('<div class="mz-nd%s" data-k="%d"><div class="mz-ic">%s</div><div class="mz-nt"><b>%s</b><small>%s</small></div></div>' % (
        ' mz-fin' if k == 4 else '', k, ICONS[k], T('mz_n%d_t' % (k + 1)), T('mz_n%d_d' % (k + 1))) for k in range(5))
    guar = ''.join('<li><span class="mz-gc">%s</span>%s</li>' % (CK, T('mz_g%d' % (j + 1))) for j in range(4))

    def seg(gid, attr, items):
        return '<div class="mz-seg" id="%s" role="group">%s</div>' % (gid, ''.join(
            '<button type="button" data-%s="%s" aria-pressed="%s">%s</button>' % (attr, v, 'true' if j == 0 else 'false', T(k))
            for j, (v, k) in enumerate(items)))
    return ('<div class="mz" data-m=\'%s\'>'
            '<div class="mz-h"><div class="mz-ttl"><h2 class="h2">%s</h2><p>%s</p></div><div class="mz-ctl">%s%s</div></div>'
            '<div class="mz-rings">%s</div>'
            '<div class="mz-row2"><div class="mz-pnl"><h3>%s</h3><div class="mz-mt"></div><p class="mz-note">%s</p></div>'
            '<div class="mz-pnl"><h3>%s</h3><div class="mz-wb"></div><div class="mz-lg"></div><div class="mz-tot"></div></div></div>'
            '<div class="mz-pnl mz-pp"><h3>%s</h3><div class="mz-flow"><i class="mz-fill"></i>%s</div><ul class="mz-guar">%s</ul></div>'
            '<div class="mz-cta"><p>%s</p><a class="og" href="%s" target="_blank" rel="noopener noreferrer"><span>%s</span></a></div></div>') % (
        json.dumps(MED, separators=(',', ':')),
        T('mz_title'), T('mz_lead'),
        seg('mz-sd', 'd', [('mobile', 'mz_mobile'), ('desktop', 'mz_desktop')]), seg('mz-sp', 'p', [('home', 'mz_home'), ('services', 'mz_services')]),
        rings, T('mz_h_feel'), T('mz_note'), T('mz_h_weight'), T('mz_h_flow'), nodes, guar, T('mz_cta'), PAGESPEED, T('mz_btn'))


CSS = r'''
.mz{margin:0 14px;border-radius:32px;padding:44px 40px 38px;position:relative;overflow:hidden;color:#fff;
 background:radial-gradient(620px 340px at 100% 0,rgba(56,189,248,.22),transparent 70%),radial-gradient(520px 320px at 0 110%,rgba(36,87,230,.45),transparent 70%),linear-gradient(160deg,#0B1F3A 0%,#10285A 55%,#16367F 100%)}
.mz::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:46px 46px;-webkit-mask-image:linear-gradient(#000,transparent 80%);mask-image:linear-gradient(#000,transparent 80%);pointer-events:none}
.mz>*{position:relative}
.mz-h{display:flex;justify-content:space-between;align-items:flex-end;gap:24px}
.mz-ttl h2{color:#fff;font-size:2.5rem;line-height:1.1;letter-spacing:-.01em;text-align:left;margin:0}
.mz-ttl em{background:linear-gradient(90deg,#fff,#8DD4FF);-webkit-background-clip:text;background-clip:text}
.mz-ttl p{margin:10px 0 0;color:#B8C7E4;max-width:540px}
.mz-ctl{display:flex;flex-direction:column;gap:8px;align-items:flex-end;flex:none}
.mz-seg{display:inline-flex;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);border-radius:99px;padding:3px}
.mz-seg button{font:600 .86rem Barlow;color:#C8D6F0;background:none;border:0;border-radius:99px;padding:6px 15px;cursor:pointer;transition:background .25s,color .25s}
.mz-seg button[aria-pressed=true]{background:#fff;color:#0B1F3A}
.mz-seg button:focus-visible{outline:2px solid #38BDF8;outline-offset:1px}
.mz-rings{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:32px}
.mz-rg{display:flex;flex-direction:column;align-items:center;gap:10px;padding:20px 10px 16px;border-radius:22px;background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.1);transition:transform .35s,background .35s,border-color .35s}
.mz-rg:hover{transform:translateY(-5px);background:rgba(255,255,255,.09);border-color:rgba(123,224,140,.45)}
.mz-ring{position:relative;width:118px;height:118px}
.mz-ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.mz-ring circle{fill:none;stroke-width:8;stroke-linecap:round}
.mz-ring .mz-t{stroke:rgba(255,255,255,.12)}
.mz-ring .mz-v{stroke:#7BE08C;stroke-dasharray:326.7;stroke-dashoffset:326.7;transition:stroke-dashoffset 1.4s cubic-bezier(.2,.8,.2,1);filter:drop-shadow(0 0 6px rgba(123,224,140,.5))}
.mz-ring b{position:absolute;inset:0;display:grid;place-items:center;font:700 2.1rem Barlow;color:#fff;letter-spacing:-.02em}
.mz-rg>span{font:600 .95rem Barlow;color:#DCE6F8;text-align:center}
.mz-row2{display:grid;grid-template-columns:1.15fr 1fr;gap:16px;margin-top:16px}
.mz-pnl{border-radius:22px;background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.1);padding:22px 24px}
.mz-pnl h3{font:600 .8rem Barlow;letter-spacing:.09em;text-transform:uppercase;color:#8DD4FF;margin:0 0 14px}
.mz-mt{display:grid;gap:13px}
.mz-m{display:grid;grid-template-columns:minmax(120px,1fr) 1.2fr 104px;align-items:center;gap:12px;font-size:.92rem}
.mz-m i{font-style:normal;color:#C8D6F0}
.mz-m .mz-bar{height:9px;border-radius:99px;background:rgba(255,255,255,.1);overflow:hidden}
.mz-m .mz-bar u{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,#38BDF8,#7BE08C);transition:width 1.2s cubic-bezier(.2,.8,.2,1)}
.mz-m b{font:700 1rem Barlow;text-align:right;white-space:nowrap}
.mz-m b small{font:500 .74rem Barlow;color:#9FB2D3;margin-left:3px}
.mz-note{font-size:.8rem;color:#9FB2D3;margin:12px 0 0}
.mz-wb{display:flex;height:16px;border-radius:99px;overflow:hidden;gap:3px}
.mz-wb u{display:block;height:100%;border-radius:4px;flex:0 0 0;transition:flex-basis .9s cubic-bezier(.2,.8,.2,1)}
.mz-lg{display:grid;grid-template-columns:1fr 1fr;gap:7px 16px;margin-top:14px;font-size:.88rem}
.mz-lg span{display:flex;align-items:center;gap:8px;color:#C8D6F0}
.mz-lg span i{width:10px;height:10px;border-radius:3px;flex:none}
.mz-lg span b{margin-left:auto;color:#fff;font-weight:600}
.mz-tot{display:flex;flex-wrap:wrap;gap:8px 26px;margin-top:16px;padding-top:14px;border-top:1px solid rgba(255,255,255,.12)}
.mz-tot div{font-size:.8rem;color:#9FB2D3}
.mz-tot strong{display:block;font:700 1.5rem Barlow;color:#fff;line-height:1.1;white-space:nowrap}
.mz-pp{margin-top:16px}
.mz-flow{position:relative;display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:6px}
.mz-flow::before{content:"";position:absolute;left:10%;right:10%;top:29px;height:2px;background:rgba(255,255,255,.14)}
.mz-fill{position:absolute;left:10%;top:29px;height:2px;width:0;background:linear-gradient(90deg,#38BDF8,#7BE08C);transition:width .7s}
.mz-nd{position:relative;text-align:center;padding:0 4px}
.mz-ic{width:58px;height:58px;border-radius:50%;margin:0 auto 10px;display:grid;place-items:center;background:#16306A;border:2px solid rgba(255,255,255,.18);transition:all .4s}
.mz-ic svg{width:26px;height:26px;stroke:#BFD2F5;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;transition:stroke .4s}
.mz-nt b{display:block;font:600 .98rem Barlow}
.mz-nt small{display:block;color:#9FB2D3;font-size:.8rem;line-height:1.35;margin-top:2px}
.mz-nd.mz-on .mz-ic{background:#2457E6;border-color:#9CC3FF;transform:scale(1.1);box-shadow:0 0 0 7px rgba(56,189,248,.16)}
.mz-nd.mz-on .mz-ic svg{stroke:#fff}
.mz-nd.mz-dn .mz-ic{border-color:#7BE08C}
.mz-nd.mz-dn .mz-ic svg{stroke:#7BE08C}
.mz-nd.mz-fin.mz-on .mz-ic{background:#1E7B3A;border-color:#7BE08C;box-shadow:0 0 0 7px rgba(123,224,140,.18)}
.mz-guar{list-style:none;margin:24px 0 0;padding:20px 0 0;border-top:1px solid rgba(255,255,255,.12);display:grid;grid-template-columns:repeat(4,1fr);gap:12px 18px}
.mz-guar li{display:flex;gap:10px;align-items:flex-start;font-size:.9rem;line-height:1.35;color:#DCE6F8}
.mz-gc{flex:none;width:22px;height:22px;border-radius:50%;background:rgba(123,224,140,.16);display:grid;place-items:center}
.mz-gc svg{width:13px;height:13px;stroke:#7BE08C;fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.mz-cta{display:flex;justify-content:space-between;align-items:center;gap:18px;margin-top:22px;flex-wrap:wrap}
.mz-cta p{color:#B8C7E4;font-size:.95rem;max-width:560px;margin:0}
.mz .og{color:#fff;border-color:rgba(255,255,255,.5);--c1:#fff;--c2:#DCE8FF}
.mz .og:hover{color:rgb(11,31,58);border-color:#fff;box-shadow:0 18px 34px -14px rgba(56,189,248,.7)}
@media(max-width:900px){.mz{padding:34px 24px 30px}.mz-h{flex-direction:column;align-items:flex-start}.mz-ctl{flex-direction:row;flex-wrap:wrap;align-items:flex-start}
 .mz-rings{grid-template-columns:repeat(2,1fr)}.mz-row2{grid-template-columns:1fr}.mz-guar{grid-template-columns:1fr 1fr}.mz-ttl h2{font-size:2.1rem}}
@media(max-width:760px){.mz-flow{grid-template-columns:1fr;gap:18px;padding-left:4px}.mz-flow::before{left:33px;right:auto;top:30px;bottom:30px;width:2px;height:auto}
 .mz-fill{display:none}.mz-nd{display:flex;gap:16px;text-align:left;align-items:center;padding:0}.mz-ic{margin:0;flex:none}}
@media(max-width:520px){.mz{margin:0;border-radius:26px;padding:28px 16px 26px}.mz-rings{gap:10px}.mz-rg{padding:16px 6px 12px}.mz-ring{width:96px;height:96px}.mz-ring b{font-size:1.7rem}
 .mz-m{grid-template-columns:1fr 92px;gap:6px 10px}.mz-m .mz-bar{grid-column:1/-1;order:3}.mz-guar{grid-template-columns:1fr}.mz-lg{grid-template-columns:1fr}.mz-pnl{padding:18px 16px}.mz-ttl h2{font-size:1.9rem}}
@media(prefers-reduced-motion:reduce){.mz-ring .mz-v,.mz-m .mz-bar u,.mz-wb u,.mz-ic,.mz-fill{transition:none}.mz-rg:hover{transform:none}}
'''
# Colores fijos: el modo oscuro automático no debe tocarlos (el panel es oscuro en los dos modos).
CSS = re.sub(r'#([0-9a-fA-F]{6})\b', lambda m: 'rgb(%d,%d,%d)' % tuple(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4)), CSS)
CSS = CSS.replace('#fff', 'rgb(255,255,255)').replace('#000', 'rgb(0,0,0)')
DARK = 'html[data-theme=dark] .mz-ttl em{background-image:linear-gradient(90deg,#fff,#8DD4FF);-webkit-background-clip:text;background-clip:text}'
