import math
from common import dirnote, lauburu

W, H = 277, 184
INK = "#123a6b"

def t(x, y, s, size=4.2, fam="Chakra Petch", w="600", anchor="start", fill=INK, ls=".4"):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" letter-spacing="{ls}" text-anchor="{anchor}" fill="{fill}">{s}</text>'

def html():
    g = '<defs><pattern id="gr" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M5,0H0V5" fill="none" stroke="#a9c3d6" stroke-width=".15"/></pattern>'
    g += f'<pattern id="mu" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="1.6" stroke="{INK}" stroke-width=".35"/></pattern></defs>'
    g += f'<rect width="{W}" height="{H}" fill="url(#gr)"/>'
    # cámara primaria
    g += f'<rect x="12" y="28" width="168" height="148" fill="url(#mu)" stroke="{INK}" stroke-width=".9"/><rect x="16" y="32" width="160" height="140" fill="#f4f8fa" stroke="{INK}" stroke-width=".6"/>'
    g += t(22, 40, "CÁMARA PRIMARIA · NIVEL −S", 4.8)
    for row in range(5):
        y = 50 + row * 22
        g += f'<rect x="24" y="{y}" width="98" height="13" fill="#fff" stroke="{INK}" stroke-width=".5"/>'
        for k in range(12):
            g += f'<circle cx="{28.5+k*8}" cy="{y+6.5}" r="3.1" fill="#e9f3f8" stroke="{INK}" stroke-width=".35"/>'
    g += t(73, 166, "ESTANTERÍAS DE PROCESAMIENTO · TANQUES", 3.6, anchor="middle")
    g += f'<rect x="132" y="72" width="18" height="62" fill="#fff" stroke="{INK}" stroke-width=".6"/>'
    for k in range(6):
        g += f'<path d="M134,{78+k*9} h14" stroke="{INK}" stroke-width=".35"/>'
    g += t(141, 140, "RACKS", 3.4, anchor="middle") + t(141, 144.4, "ADUR-OS", 3.4, anchor="middle")
    g += f'<rect x="132" y="150" width="22" height="12" fill="#fff" stroke="{INK}" stroke-width=".6"/>' + t(143, 157.4, "MANDO", 3, anchor="middle") + t(143, 167, "terminal Sorgin", 2.6, w="500", anchor="middle")
    g += f'<rect x="146" y="38" width="20" height="20" fill="#fff" stroke="{INK}" stroke-width=".7"/><path d="M146,38 L166,58 M166,38 L146,58" stroke="{INK}" stroke-width=".3"/>'
    g += t(156, 63.6, "ASCENSOR", 3, anchor="middle") + t(156, 67.6, "CENTRAL ↑", 3, anchor="middle")
    # placa y puerto en el muro este
    g += f'<rect x="172" y="96" width="10" height="16" fill="#fff" stroke="{INK}" stroke-width=".8"/>'
    g += f'<circle cx="177" cy="104" r="3.6" fill="none" stroke="{INK}" stroke-width=".5"/>'
    g += f'<path d="M182,108 H188 V164 H200" stroke="{INK}" stroke-width="1.2" stroke-dasharray="3 1.2" fill="none"/>'
    g += t(202, 163, "DERIVACIÓN TÉRMICA", 3.4) + t(202, 167.6, "colonial · fuera de servicio", 2.8, w="500")
    g += f'<path d="M182,100 C188,90 190,84 192,80" stroke="#9c1f24" stroke-width=".6" fill="none"/>'
    g += f'<rect x="192" y="44" width="80" height="38" fill="#fff" stroke="#9c1f24" stroke-width=".6"/>'
    g += t(196, 51, "PUERTO ANALÓGICO DEL AUZOLAN", 3.6, fill="#9c1f24")
    g += t(196, 59, "Anomalía de diseño /", 4.8, "Special Elite", "400", fill="#1d1d1d", ls="0")
    g += t(196, 65.6, "No sellado por riesgo", 4.8, "Special Elite", "400", fill="#1d1d1d", ls="0")
    g += t(196, 72.2, "de sobrecarga.", 4.8, "Special Elite", "400", fill="#1d1d1d", ls="0")
    g += t(196, 78.6, "tras la placa con el emblema de Euskal-Astra", 2.7, w="500", fill="#9c1f24")
    g += f'<rect x="192" y="100" width="80" height="44" fill="#fff" stroke="{INK}" stroke-width=".5"/>' + t(196, 106, "DETALLE · PLACA (EJE C-7)", 3)
    g += f'<rect x="200" y="111" width="24" height="26" rx="1.4" fill="#f3e7d3" stroke="#8a5a2b" stroke-width=".7"/>'
    g += f'<rect x="238" y="113" width="26" height="22" rx="1.4" fill="#3a2a20" stroke="#8a5a2b" stroke-width=".6"/>'
    for k in range(3):
        g += f'<circle cx="{244+k*7}" cy="124" r="1.9" fill="#c8874a" stroke="#5a3a20" stroke-width=".3"/>'
    g += t(251, 141, "cobre · baquelita", 2.6, w="500", anchor="middle") + t(212, 141, "placa colonial", 2.6, w="500", anchor="middle")
    g += f'<path d="M224,124 H238" stroke="{INK}" stroke-width=".4" stroke-dasharray="1 .8"/>'
    return f'''
<section class="page land esq">
<style>
.esq .hoja{{left:10mm;top:9mm;width:277mm;height:184mm;background:#fff url(img/whiteprint.jpg) center/cover;overflow:hidden}}
.esq svg{{position:absolute;left:0;top:0}}
.esq .lb{{position:absolute;left:{216+10}mm;top:{112+9}mm}}
.esq .cart{{position:absolute;left:12mm;top:5mm;width:168mm;border:.5mm solid {INK};background:rgba(255,255,255,.92);color:{INK};font:600 5.8pt/1.35 "Chakra Petch";letter-spacing:.08em;display:flex}}
.esq .cart div{{padding:1.4mm 2.4mm;border-left:.25mm solid {INK}}}
.esq .cart div:first-child{{border:0}}
.esq .cart b{{display:block;font:14pt/.95 "Bebas Neue";letter-spacing:.04em}}
.esq .pl{{position:absolute;left:200mm;top:111mm;width:24mm;height:26mm;display:flex;align-items:center;justify-content:center}}
</style>
<div class="cut hoja">
<svg width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{g}</svg>
<div class="pl">{lauburu(16, "#8a5a2b", False)}</div>
<div class="cart"><div>✚ DIVISIÓN SORGIN<br><b>PLANO DE MANTENIMIENTO</b></div><div>CÁMARA PRIMARIA<br>REV. COLONIAL + ADUR-OS</div><div>USO INTERNO<br>TERMINAL DE MANDO</div></div>
</div>
{dirnote(13, "Esquema Sorgin del Puerto del Auzolan (apaisado)", "Sesión 4, Escena 3 · solo si lo buscan en el terminal de mando · no explica para qué sirve")}
</section>'''
