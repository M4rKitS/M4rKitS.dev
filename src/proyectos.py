# -*- coding: utf-8 -*-
"""Proyectos del portfolio: qué tecnologías usa cada uno, mostradas por capas (ES y EN)."""

# Con qué está hecho cada proyecto, por capas (sustituye a las etiquetas sueltas)
LAYERS = {
    'qva': {'es': [('Motor', 'Python, pandas, numpy, nltk, re, TF-IDF y tkinter'), ('Web', 'HTML, CSS y JavaScript'),
                   ('Despliegue', 'GitHub Actions, Cloudflare Pages y API de TMDb')],
            'en': [('Engine', 'Python, pandas, numpy, nltk, re, TF-IDF and tkinter'), ('Web', 'HTML, CSS and JavaScript'),
                   ('Deployment', 'GitHub Actions, Cloudflare Pages and the TMDb API')]},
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


CSS = r"""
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
@media(max-width:560px){.pj-act{align-self:stretch;align-items:stretch;gap:10px}.pj-act .wk-cta{justify-content:space-between}.pj-lks{display:grid;grid-template-columns:1fr;gap:10px}.pj-lk{justify-content:center;height:46px}}
@media(hover:hover){.wk.pj:hover{transform:translateY(-6px);border-color:#C5D2EC;box-shadow:0 46px 70px -44px rgba(27,70,200,.55)}
.wk.pj:hover::before{opacity:1}
.wk.pj:hover .wk-mock{transform:perspective(1200px) rotateY(-2deg) rotateX(1deg) translateY(-4px) scale(1.02)}
.wk.pj:hover .wk-cta{color:#fff;border-color:var(--c1);box-shadow:0 18px 30px -14px rgba(27,70,200,.8)}
.wk.pj:hover .wk-cta::before{transform:translateX(0)}
.wk.pj:hover .wk-cta i{background:#fff;color:#1B46C8;transform:rotate(45deg)}}
@media(prefers-reduced-motion:reduce){.wk.pj:hover{transform:none}}
html[data-theme=dark] .wk-ly,html[data-theme=dark] .wk-ly .r{border-color:rgba(255,255,255,.12)}
html[data-theme=dark] .wk-ly .r>span{color:var(--muted)}
"""
