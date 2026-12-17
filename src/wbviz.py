# Piezas visuales de la ventana «Lo que he aprendido, por áreas»: una por área, sustituyen a los párrafos largos.
# Los textos que se traducen salen de wbdata.py (claves wv_*); el código de ejemplo va igual en los dos idiomas.
from common import T

ICO = 'img/icons/%s.svg'


def _flow_ai():
    steps = ''.join('<div class="wv-fs"><span class="wv-n">%d</span><b>%s</b><p>%s</p></div>'
                    % (i, T('wv_f%d_t' % i), T('wv_f%d_d' % i)) for i in range(1, 5))
    return '<div class="wv-flow">%s</div>' % steps


def _term(lines):
    body = '<br>'.join(lines)
    return '<div class="wv-term" aria-hidden="true">%s<u></u></div>' % body


def _p(s):
    return '<span class="p">$</span> ' + s


def _env():
    return _term([_p('cd my-project &amp;&amp; code .'), _p('ls -la'), _p('git status'), '<span class="g">✔</span> ready'])


def _git():
    svg = ('<svg viewBox="0 0 760 170" role="img" aria-label="main, feature/login">'
           '<line x1="40" y1="55" x2="720" y2="55" stroke="var(--acc)" stroke-width="4" stroke-linecap="round"/>'
           '<path d="M190 55 C230 55 230 125 280 125 L490 125 C540 125 540 55 590 55" fill="none" stroke="var(--acc2)" stroke-width="4" stroke-linecap="round"/>'
           '<g class="a"><circle cx="70" cy="55" r="9"/><circle cx="190" cy="55" r="9"/><circle cx="590" cy="55" r="9"/><circle cx="700" cy="55" r="9"/></g>'
           '<g class="b"><circle cx="300" cy="125" r="9"/><circle cx="400" cy="125" r="9"/><circle cx="480" cy="125" r="9"/></g>'
           '<text x="62" y="30">first commit</text><text x="170" y="30">branch</text><text x="565" y="30">merge</text><text x="672" y="30">push</text>'
           '<text x="40" y="82" class="m">main</text><text x="280" y="152">feature/login</text></svg>')
    return '<div class="wv-git">%s</div>%s' % (svg, _term([_p('git commit -m "avance"')]))


def _kw(s):
    return '<span class="k">%s</span>' % s


def _code():
    def pane(i, fname, lines, result_label, result):
        code = ''.join('<b>%s</b>' % l for l in lines)
        return ('<div class="wv-cp%s" data-s="%d"><div class="wv-ed"><header><i></i><i></i><i></i><span>%s</span></header><pre>%s</pre></div>'
                '<div class="wv-res"><h5>%s</h5>%s</div></div>' % (' on' if i == 0 else '', i, fname, code, T(result_label), result))

    s, n, f, st = 's', 'n', 'f', 'k'

    def c(cls, x):
        return '<span class="%s">%s</span>' % (cls, x)

    p0 = pane(0, 'access.txt', [
        c(st, 'START'), '  ' + c(st, 'READ') + ' age', '  ' + c(st, 'IF') + ' age &gt;= ' + c(n, '18'),
        '    ' + c(st, 'PRINT') + ' ' + c(s, '"Access granted"'), '  ' + c(st, 'ELSE'),
        '    ' + c(st, 'PRINT') + ' ' + c(s, '"Access denied"'), c(st, 'END')], 'wv_r_flow',
        '<div class="wv-fc"><div class="b">%s</div><i></i><div>%s</div><i></i><div class="q">%s</div><i></i>'
        '<div class="br"><div><span>%s</span><p class="o">%s</p></div><div><span>%s</span><p class="o">%s</p></div></div></div>'
        % (T('wv_fc_start'), T('wv_fc_read'), T('wv_fc_q'), T('wv_fc_yes'), T('wv_fc_ok'), T('wv_fc_no'), T('wv_fc_ko')))
    p1 = pane(1, 'access.py', [
        c(st, 'def') + ' ' + c(f, 'check_access') + '(age):', '    ' + c(st, 'if') + ' age &gt;= ' + c(n, '18') + ':',
        '        ' + c(st, 'return') + ' ' + c(s, '"Access granted"'), '    ' + c(st, 'return') + ' ' + c(s, '"Access denied"'), ' ',
        c(st, 'for') + ' age ' + c(st, 'in') + ' (' + c(n, '17') + ', ' + c(n, '18') + ', ' + c(n, '25') + '):',
        '    ' + c(f, 'print') + '(age, ' + c(f, 'check_access') + '(age))'], 'wv_r_out',
        '<div class="wv-out">%s<br>17 Access denied<br>18 <span class="g">Access granted</span><br>25 <span class="g">Access granted</span></div>' % _p('python access.py'))
    p2 = pane(2, 'student.py', [
        c(st, 'class') + ' ' + c(f, 'Student') + ':', '    ' + c(st, 'def') + ' ' + c(f, '__init__') + '(self, name, age):',
        '        self.name = name', '        self.age = age', '    ' + c(st, 'def') + ' ' + c(f, 'can_enter') + '(self):',
        '        ' + c(st, 'return') + ' self.age &gt;= ' + c(n, '18'), ' ', 'ana = ' + c(f, 'Student') + '(' + c(s, '"Ana"') + ', ' + c(n, '21') + ')'], 'wv_r_cls',
        '<div class="wv-uml"><div class="cl"><h6>Student</h6><div>name · age</div><div>can_enter()</div></div><div class="ar">▼ %s</div>'
        '<div class="ob">ana: Student { name: "Ana", age: 21 }<br>ana.can_enter() → <b>True</b></div></div>' % T('wv_cls_new'))
    p3 = pane(3, 'index.html · style.css', [
        '&lt;' + c(st, 'article') + ' ' + c(f, 'class') + '=' + c(s, '"card"') + '&gt;', '  &lt;' + c(st, 'h2') + '&gt;Ana&lt;/' + c(st, 'h2') + '&gt;',
        '  &lt;' + c(st, 'p') + '&gt;Access granted&lt;/' + c(st, 'p') + '&gt;', '&lt;/' + c(st, 'article') + '&gt;', ' ',
        c(f, '.card') + ' { ' + c(st, 'border-radius') + ': ' + c(n, '16px') + ';', '  ' + c(st, 'background') + ': ' + c(s, '#0B1F3A') + '; ' + c(st, 'color') + ': ' + c(s, '#fff') + '; }'], 'wv_r_web',
        '<div class="wv-prev"><div class="card"><i>A</i><div><h2>Ana</h2><p>✓ Access granted</p></div></div><small>%s</small></div>' % T('wv_web_cap'))
    steps = ''.join('<button type="button" class="wv-st%s" data-s="%d" aria-pressed="%s"><small>%s %d</small><b>%s</b></button>'
                    % (' on' if i == 0 else '', i, 'true' if i == 0 else 'false', T('wv_step'), i + 1, lab)
                    for i, lab in enumerate([
                        '<img src="%s" alt="">%s' % (ICO % 'pseudocodigo', T('wv_s0')),
                        '<img src="%s" alt="">Python' % (ICO % 'python'),
                        T('wv_s2'),
                        '<img src="%s" alt="">HTML + <img src="%s" alt="">CSS' % (ICO % 'html5', ICO % 'css3')]))
    return '<div class="wv-code"><div class="wv-steps">%s</div>%s%s%s%s</div>' % (steps, p0, p1, p2, p3)


def _er():
    def tb(name, rows):
        return '<div class="wv-tb"><h4>%s</h4>%s</div>' % (name, ''.join('<div>%s%s</div>' % (r, '<b>%s</b>' % k if k else '') for r, k in rows))
    return ('<div class="wv-er">%s<span class="wv-rel"></span>%s<span class="wv-rel"></span>%s</div>' % (
        tb('students', [('id', 'PK'), ('name', ''), ('email', '')]),
        tb('enrollments', [('id', 'PK'), ('student_id', 'FK'), ('course_id', 'FK'), ('grade', '')]),
        tb('courses', [('id', 'PK'), ('title', '')]))
        + _term(['<span class="p">sql&gt;</span> SELECT s.name, c.title', '&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FROM students s JOIN enrollments e ON e.student_id = s.id',
                 '&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;JOIN courses c ON c.id = e.course_id;']))


def _publish():
    boxes = [('github', 'GitHub', 'wv_p1_d', ''), ('wrangler', 'Wrangler', 'wv_p2_d', ' c'),
             ('cloudflarepages', 'Cloudflare Pages', 'wv_p3_d', ' c'), ('cloudflare', None, 'wv_p4_d', ' c')]
    out = ''
    for ico, name, d, cls in boxes:
        out += '<div class="wv-pb"><img src="%s" alt="" class="%s"><b>%s</b><span>%s</span></div>' % (
            ICO % ico, cls.strip(), name if name else T('wv_p4_t'), T(d))
    return '<div class="wv-pipe">%s</div>%s' % (out, _term([_p('wrangler pages deploy')]))


# Pieza visual de cada area, en el orden de AREAS (IA, Entorno, Versiones, Código, Datos, Publicar)
VIZ = [_flow_ai, _env, _git, _code, _er, _publish]
# Areas que, ademas de la pieza y las herramientas, muestran la lista «lo que he aprendido»
LEARN = {1, 2, 5}
# Duracion en pantalla de cada pestaña (ms); Código necesita más para recorrer sus cuatro pasos
DUR = {3: 10000}

CSS = r'''
/* ===== Ventana de conocimientos: piezas visuales por área ===== */
.wv-flow{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.wv-fs,.wv-st{--mx:50%;--my:0%;transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s,border-color .3s}
.wv-fs{position:relative;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 15px}
.wv-n{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#0B1F3A,#2457E6);color:#fff;font-weight:600;font-size:.9rem;margin-bottom:10px;transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .3s}
.wv-fs b{display:block;font-size:1rem;font-weight:600;line-height:1.3;transition:color .25s}
.wv-fs p{margin:5px 0 0;font-size:.88rem;line-height:1.45;color:var(--muted);transition:color .25s}
.wv-fs:not(:last-child)::after{content:"";position:absolute;top:30px;right:-20px;width:20px;height:2px;background:repeating-linear-gradient(90deg,var(--acc) 0 5px,transparent 5px 9px);animation:wvdash 1s linear infinite}
@keyframes wvdash{to{background-position:9px 0}}
.wv-fs:hover,.wv-st:hover{transform:translateY(-6px);border-color:var(--acc);background-image:radial-gradient(240px circle at var(--mx) var(--my),rgba(56,189,248,.22),transparent 62%);box-shadow:0 22px 34px -20px rgba(36,87,230,.55),inset 0 3px 0 var(--acc)}
.wv-fs:hover .wv-n{transform:scale(1.16) rotate(-8deg);box-shadow:0 0 0 6px rgba(36,87,230,.14),0 8px 18px -6px rgba(36,87,230,.6)}
.wv-fs:hover b{color:var(--acc)}.wv-fs:hover p{color:var(--ink)}
.wv-fs:hover::after{animation-duration:.45s}
/* terminal */
.wv-term{background:#0B1F3A;border-radius:14px;color:#D9E4F7;font:500 .86rem/1.8 ui-monospace,SFMono-Regular,Menlo,monospace;padding:14px 18px;overflow-x:auto;white-space:nowrap;scrollbar-width:none}.wv-term::-webkit-scrollbar{display:none}
.wv-term .p{color:#38BDF8}.wv-term .g{color:#4ADE80}
.wv-term u{display:inline-block;width:8px;height:1.05em;background:#7DD3FC;vertical-align:-2px;text-decoration:none;animation:blink 1.1s steps(1) infinite}
/* git */
.wv-git{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:12px 10px;margin-bottom:12px}
.wv-git svg{width:100%;height:auto;display:block}
.wv-git text{font:600 11px var(--f);fill:var(--muted)}.wv-git .m{fill:var(--acc)}
.wv-git .a circle{fill:var(--card);stroke:var(--acc);stroke-width:4}.wv-git .b circle{fill:var(--card);stroke:var(--acc2);stroke-width:4}
/* Código: mini editor de cuatro pasos */
.wv-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:12px}
.wv-st{position:relative;border:1px solid var(--line);background:#fff;border-radius:14px;padding:10px 12px 12px;text-align:left;font:inherit;color:var(--ink);cursor:pointer;overflow:hidden}
.wv-st small{display:block;color:var(--muted);font-size:.72rem;font-weight:600;letter-spacing:.06em;text-transform:uppercase}
.wv-st b{display:flex;align-items:center;gap:7px;font-size:.95rem;font-weight:600;margin-top:2px;transition:color .25s;white-space:nowrap}
.wv-st b img{width:18px;height:18px;transition:transform .35s cubic-bezier(.2,.8,.2,1)}
.wv-st:hover b img{transform:scale(1.3) rotate(-10deg)}.wv-st:hover b{color:var(--acc)}
.wv-st::after{content:"";position:absolute;left:0;bottom:0;height:3px;width:0;background:linear-gradient(90deg,var(--acc),var(--acc2))}
.wv-st.on{border-color:var(--acc);box-shadow:0 10px 22px -14px rgba(36,87,230,.55)}
.wv-st.on::after{width:100%;animation:wvbar var(--sd,2.5s) linear both}
.wv-code.man .wv-st.on::after,.wv-code.still .wv-st.on::after{animation:none}
@keyframes wvbar{from{width:0}to{width:100%}}
.wv-st:not(.on):hover::after{width:100%;opacity:.45;transition:width .45s ease}
.wv-st:active,.wv-fs:active{transform:translateY(-2px) scale(.99)}
.wv-st:focus-visible{outline:3px solid var(--acc2);outline-offset:2px}
.wv-cp{display:none;grid-template-columns:1.12fr .88fr;border:1px solid var(--line);border-radius:16px;overflow:hidden;height:276px}
.wv-cp.on{display:grid}
.wv-ed{background:#0B1F3A;color:#D9E4F7;font:500 .8rem/1.75 ui-monospace,SFMono-Regular,Menlo,monospace;display:flex;flex-direction:column;min-width:0}
.wv-ed header{display:flex;gap:6px;align-items:center;padding:8px 12px;background:#091A31;border-bottom:1px solid rgba(255,255,255,.08);font:600 .74rem var(--f);color:#9DB0CC}
.wv-ed header i{width:9px;height:9px;border-radius:50%;background:#2A4268}.wv-ed header span{margin-left:6px}
.wv-ed pre{margin:0;padding:10px 0;white-space:pre;overflow:hidden;flex:1;counter-reset:l}
.wv-ed pre b{display:block;font-weight:500;padding-right:14px;counter-increment:l}
.wv-ed pre b::before{content:counter(l);display:inline-block;width:34px;text-align:right;margin-right:14px;color:#4A6288}
.wv-ed .k{color:#7DB4FF}.wv-ed .s{color:#7EE0A8}.wv-ed .f{color:#FFD479}.wv-ed .n{color:#F59AA8}
.wv-res{background:linear-gradient(180deg,#F8FAFD,#EEF3FB);padding:14px 16px;display:flex;flex-direction:column;min-width:0}
.wv-res h5{margin:0 0 10px;font:600 .7rem var(--f);letter-spacing:.09em;text-transform:uppercase;color:var(--acc)}
.wv-fc{display:flex;flex-direction:column;align-items:center;font:600 .78rem var(--f);margin:auto 0}
.wv-fc>div{border:1.5px solid var(--ink);border-radius:10px;padding:5px 14px;background:#fff;color:var(--ink)}
.wv-fc .b{border-radius:99px;background:#0B1F3A;color:#fff}
.wv-fc .q{border-color:var(--acc);color:var(--acc);background:#EEF3FF;border-radius:8px}
.wv-fc>i{width:2px;height:11px;background:var(--ink)}
.wv-fc .br{display:flex;gap:26px;align-items:flex-start;border:0;padding:0;background:none}
.wv-fc .br>div{display:flex;flex-direction:column;align-items:center;gap:2px}
.wv-fc .br>div>span{font:500 .68rem var(--f);color:var(--muted)}
.wv-fc .br .o{margin:0;border:1.5px solid var(--ink);border-radius:10px;padding:4px 10px;background:#fff;color:var(--ink);font:600 .76rem var(--f)}
.wv-out{background:#0B1F3A;border-radius:12px;color:#D9E4F7;font:500 .82rem/1.8 ui-monospace,SFMono-Regular,Menlo,monospace;padding:12px 14px;margin:auto 0}
.wv-out .p{color:#38BDF8}.wv-out .g{color:#4ADE80}
.wv-uml{display:grid;gap:10px;margin:auto 0;font-size:.78rem}
.wv-uml .cl{border:1.5px solid var(--ink);border-radius:10px;background:#fff;overflow:hidden}
.wv-uml .cl h6{margin:0;padding:6px 10px;background:#0B1F3A;color:#fff;font:600 .8rem var(--f)}
.wv-uml .cl div{padding:4px 10px;color:var(--muted);border-top:1px solid #EEF2F8;font:500 .72rem ui-monospace,SFMono-Regular,Menlo,monospace}
.wv-uml .ob{border:1.5px dashed var(--acc);border-radius:10px;background:#EEF3FF;padding:6px 10px;color:var(--ink);font:500 .72rem ui-monospace,SFMono-Regular,Menlo,monospace}
.wv-uml .ob b{color:#16A34A}.wv-uml .ar{text-align:center;color:var(--acc);font-weight:700;line-height:1}
.wv-prev{margin:auto 0;background:#fff;border-radius:12px;padding:12px;box-shadow:0 0 0 1px rgba(11,31,58,.08)}
.wv-prev .card{border-radius:16px;background:#0B1F3A;color:#fff;padding:16px 18px;display:flex;align-items:center;gap:14px}
.wv-prev .card i{flex:none;width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,#2457E6,#38BDF8);display:grid;place-items:center;font:600 1.05rem var(--f);font-style:normal}
.wv-prev .card h2{margin:0;font-size:1.15rem;font-weight:600;color:#fff}.wv-prev .card p{margin:2px 0 0;color:#7EE0A8;font-size:.88rem}
.wv-prev small{display:block;margin-top:8px;color:var(--muted);font-size:.72rem;text-align:center}
/* Datos: esquema de tablas */
.wv-er{display:grid;grid-template-columns:1fr 54px 1.15fr 54px 1fr;align-items:center;margin-bottom:14px}
.wv-tb{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff;font-size:.8rem}
.wv-tb h4{margin:0;padding:8px 10px;background:#0B1F3A;color:#fff;font:600 .82rem var(--f)}
.wv-tb div{display:flex;justify-content:space-between;padding:5px 10px;border-top:1px solid #EEF2F8;color:var(--muted)}
.wv-tb div b{color:var(--acc);font-size:.7rem}
.wv-rel{height:2px;background:var(--acc);position:relative;margin:0 4px}
.wv-rel::before,.wv-rel::after{position:absolute;top:-17px;font:700 .72rem var(--f);color:var(--acc)}
.wv-rel::before{content:"1";left:0}.wv-rel::after{content:"N";right:0}
/* Publicar: del repositorio a internet */
.wv-pipe{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-bottom:12px}
.wv-pb{position:relative;border-radius:14px;background:linear-gradient(160deg,#0B1F3A,#16367F);color:#fff;padding:14px}
.wv-pb img{width:28px;height:28px;margin-bottom:8px;filter:brightness(0) invert(1)}.wv-pb img.c{filter:none}
.wv-pb b{display:block;font-size:.96rem;font-weight:600}.wv-pb>span{display:block;margin-top:3px;font-size:.8rem;line-height:1.4;color:#B7C4DA}
.wv-pb:not(:last-child)::after{content:"";position:absolute;top:50%;right:-22px;width:22px;height:2px;background:repeating-linear-gradient(90deg,#38BDF8 0 5px,transparent 5px 9px);animation:wvdash 1s linear infinite}
/* herramientas: la descripción aparece dentro de la propia tarjeta */
.wvt{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
.wvt.n3,.wvt.n9{grid-template-columns:repeat(auto-fit,minmax(210px,1fr))}
.wvt.n4{grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}
.wvt li{position:relative;display:flex;align-items:center;gap:11px;min-height:78px;padding:11px 13px;border:1px solid var(--line);border-radius:14px;background:#fff;overflow:hidden;transition:border-color .25s,box-shadow .25s}
.wvt.n5{grid-template-columns:repeat(6,1fr)}.wvt.n5 li{grid-column:span 2}.wvt.n5 li:nth-child(n+4){grid-column:span 3}
.wvt.n10{grid-template-columns:repeat(5,1fr)}.wvt.n10 li{flex-direction:column;align-items:flex-start;justify-content:center;gap:8px;min-height:112px}
.wvt li i{flex:none;display:grid;place-items:center;width:28px;height:28px;color:var(--ink)}
.wvt li i img{width:26px;height:26px;object-fit:contain}.wvt li i svg{width:24px;height:24px}
.wvt li b{font-weight:600;font-size:.92rem;line-height:1.25;color:var(--ink)}
.wvt li>span{position:absolute;inset:0;display:flex;align-items:center;padding:8px 14px;background:linear-gradient(135deg,#0B1F3A,#16367F);color:#fff;font-size:.78rem;line-height:1.35;opacity:0;transform:translateY(100%);transition:transform .3s cubic-bezier(.2,.8,.2,1),opacity .2s;pointer-events:none}
.wvt li:hover,.wvt li:focus-visible{border-color:var(--acc);box-shadow:0 10px 22px -14px rgba(36,87,230,.6);outline:0}
.wvt li:hover>span,.wvt li:focus-visible>span{opacity:1;transform:none}
@media(max-width:1180px){.wvt.n10{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}}
@media(max-width:899px){.wv-cp{height:auto}.wv-ed pre{padding-bottom:14px}}
@media(max-width:700px){
.wv-st b{flex-wrap:wrap;font-size:.88rem;gap:5px}.wv-ed{font-size:.7rem}.wv-ed pre b::before{width:26px;margin-right:10px}
.wvt,.wvt.n3,.wvt.n4,.wvt.n9,.wvt.n10{grid-template-columns:1fr 1fr}.wvt li,.wvt.n10 li{min-height:84px}.wvt.n10 li{min-height:96px}
.wvt.n5{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}.wvt.n5 li,.wvt.n5 li:nth-child(n+4){grid-column:auto}
.wv-flow,.wv-pipe{grid-template-columns:1fr 1fr;gap:12px}.wv-fs::after,.wv-pb::after{display:none!important}
.wv-steps{grid-template-columns:1fr 1fr}.wv-cp.on{grid-template-columns:minmax(0,1fr)}
.wv-er{grid-template-columns:1fr;gap:6px}.wv-rel{display:none}
.wv-term{font-size:.78rem}}
@media(hover:none){.wvt,.wvt.n3,.wvt.n4,.wvt.n5,.wvt.n9,.wvt.n10{grid-template-columns:minmax(0,1fr)}.wvt li,.wvt.n10 li{flex-direction:row;align-items:flex-start;justify-content:flex-start;flex-wrap:wrap;min-height:0}.wvt.n5 li,.wvt.n5 li:nth-child(n+4){grid-column:auto}.wvt li b{align-self:center}.wvt li>span{position:static;display:block;width:100%;padding:0;background:none;color:var(--muted);opacity:1;transform:none;font-size:.86rem}}
@media(max-width:480px){.wv-flow,.wv-pipe{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.wv-fs,.wv-st,.wv-n,.wv-st b img{transition:none}.wv-fs:hover,.wv-st:hover{transform:none}.wv-fs::after,.wv-pb::after,.wv-term u{animation:none}.wv-st.on::after{animation:none}}
'''

# Retoques del tema oscuro que la conversión automática no cubre
DARK = """html[data-theme=dark] .wv-term,html[data-theme=dark] .wv-ed,html[data-theme=dark] .wv-out{background:#050B18;box-shadow:inset 0 0 0 1px rgba(125,211,252,.24)}
html[data-theme=dark] .wvt li img{background:#EEF3FB}
html[data-theme=dark] .wv-fc .q,html[data-theme=dark] .wv-uml .ob{background:#17294A}
html[data-theme=dark] .wv-fc>div,html[data-theme=dark] .wv-uml .cl{border-color:#5A78B8}
html[data-theme=dark] .wv-fc>i{background:#5A78B8}"""
