# -*- coding: utf-8 -*-
"""Decoración de Navidad (CSS). La lógica vive en js/christmas.js y solo actúa del 1 de diciembre al 6 de enero.
Todo cuelga de la clase `xmas` que ese script pone en <html>, así que fuera de temporada esta hoja no cambia nada
(salvo el peso de unas pocas reglas). Las imágenes de los postes están en img/navidad/."""

CSS = r"""
.xm-snow{position:fixed;left:0;top:0;width:100%;pointer-events:none;z-index:70;will-change:transform;transform:translateZ(0)}
.xm-pile{position:fixed;pointer-events:none;z-index:71}
html.xmas .hdr .logo{position:relative}
.xm-hat{position:absolute;left:15%;bottom:63%;width:17.5%;pointer-events:none;transform:rotate(-7deg);transform-origin:50% 100%;filter:drop-shadow(0 2px 2px rgba(20,30,70,.3))}
.xm-hat svg{display:block;width:100%;height:auto;overflow:visible}
html.xmas .hero::after{background:radial-gradient(30% 45% at 8% 35%,rgba(186,212,255,.62),transparent 70%),radial-gradient(32% 45% at 96% 18%,rgba(214,238,255,.8),transparent 70%),radial-gradient(28% 40% at 80% 60%,rgba(198,220,252,.55),transparent 70%),radial-gradient(50% 30% at 50% 100%,rgba(255,255,255,.9),transparent 75%)}
html[data-theme=dark].xmas .hero::after{background:radial-gradient(30% 45% at 8% 35%,rgba(60,96,190,.3),transparent 70%),radial-gradient(32% 45% at 96% 18%,rgba(56,150,220,.24),transparent 70%),radial-gradient(28% 40% at 80% 60%,rgba(60,96,190,.2),transparent 70%)}
.xm-signs{display:flex;justify-content:center;align-items:flex-end;gap:0;width:min(940px,94vw);margin:18px auto 0}
.xm-s{flex:1 1 0;min-width:0}
.xm-s img{display:block;width:100%;height:auto}
@media(max-width:699px){.xm-signs{width:min(400px,100%)}.xm-s2{display:none}}
.xm-s2 img{width:93%;margin:0 auto}
"""
