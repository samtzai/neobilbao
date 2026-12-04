import random
from common import dirnote, logo_orekak

W, H = 277, 184
INK = "#1A1F26"

def t(x, y, s, size=4.2, fam="Chakra Petch", w="600", anchor="start", fill=INK, ls=".3"):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" letter-spacing="{ls}" text-anchor="{anchor}" fill="{fill}">{s}</text>'

def pin(n, x, y, c="#B84A1E"):
    return (f'<g transform="translate({x},{y})"><circle r="3.6" fill="{c}" stroke="#fff" stroke-width=".6"/>'
            f'<text y="1.7" text-anchor="middle" font-family="Bebas Neue" font-size="5.2" fill="#fff">{n}</text></g>')

def html():
    r = random.Random(2102)
    g = '<defs><pattern id="ht" width="2" height="2" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="2" stroke="#6b7378" stroke-width=".45"/></pattern>'
    g += '<linearGradient id="ria" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb347"/><stop offset="1" stop-color="#c2410c"/></linearGradient>'
    g += '<linearGradient id="cup" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset="1" stop-color="#f1d98a"/></linearGradient><linearGradient id="humo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f1ea" stop-opacity="0"/><stop offset=".55" stop-color="#e7ddcf"/><stop offset="1" stop-color="#e9b48a"/></linearGradient></defs>'
    # yermo y roca
    g += f'<rect width="{W}" height="{H}" fill="#f4f1ea"/>'
    rock = "M0,34 L46,34 L58,62 L52,96 L68,128 L74,152 L144,152 L150,128 L164,96 L160,62 L172,34 L210,34 L210,184 L0,184Z"
    g += f'<path d="{rock}" fill="#d9d3c7" stroke="{INK}" stroke-width=".7"/>'
    g += f'<path d="{rock}" fill="url(#ht)" opacity=".35"/>'
    g += '<path d="M46,34 L58,62 L52,96 L68,128 L74,152 L144,152 L150,128 L164,96 L160,62 L172,34Z" fill="url(#humo)"/>'
    for _ in range(40):
        x, y = r.uniform(2, 206), r.uniform(4, 30)
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.2,.6):.1f}" fill="#b5651d" opacity=".5"/>'
    g += t(8, 12, "YERMO DE UR-BARE", 4.2, fill="#8a5a2b") + t(8, 17, "tormentas de arena ferrosa", 3.2, "Barlow Semi Condensed", "400", fill="#8a5a2b")
    # Cúpula
    g += '<path d="M62,34 A47,30 0 0,1 156,34Z" fill="url(#cup)" stroke="#C49E35" stroke-width="1"/>'
    for k in range(1, 7):
        g += f'<path d="M{62+k*13.4:.1f},34 Q{109:.1f},{4+k*0.5:.1f} {109},{4.5}" fill="none" stroke="#C49E35" stroke-width=".25"/>'
    g += '<path d="M66,24 A44,20 0 0,1 152,24" fill="none" stroke="#C49E35" stroke-width=".25"/><path d="M74,14 A36,12 0 0,1 144,14" fill="none" stroke="#C49E35" stroke-width=".25"/>'
    g += t(109, 26, "CÚPULA DORADA", 6, "Bebas Neue", "400", "middle", "#6b4f12", "1")
    g += f'<rect x="58" y="34" width="102" height="8" fill="#efe3bd" stroke="{INK}" stroke-width=".5"/>' + t(109, 39.6, "ANILLO INFERIOR · BITARTEKOAK", 3.2, anchor="middle")
    # La Margen (repisa izquierda)
    g += f'<path d="M58,62 L22,62 L22,92 L52,96" fill="#e9e6df" stroke="{INK}" stroke-width=".5"/>'
    for k in range(6):
        h = r.uniform(12, 24)
        g += f'<rect x="{24+k*5}" y="{90-h:.1f}" width="4.2" height="{h:.1f}" fill="#fff" stroke="{INK}" stroke-width=".35"/>'
    g += t(22, 58.6, "LA MARGEN · DISTRITO 7", 3.6)
    # Aguja
    g += f'<rect x="150" y="42" width="7" height="110" fill="#fff" stroke="{INK}" stroke-width=".7"/>'
    for k in range(10):
        g += f'<line x1="150" x2="157" y1="{48+k*10.4:.1f}" y2="{53+k*10.4:.1f}" stroke="{INK}" stroke-width=".3"/>'
    g += f'<path d="M157,58 h9 M161,58 v-6 M157,88 h8" stroke="{INK}" stroke-width=".6" fill="none"/>'
    g += t(159, 50, "LA AGUJA", 4.4, "Bebas Neue", "400")
    # Puente Transbordador
    g += f'<path d="M56,104 H160" stroke="{INK}" stroke-width="1.6"/><path d="M56,104 L64,98 M160,104 L152,98" stroke="{INK}" stroke-width=".5"/>'
    g += f'<path d="M108,104 V114" stroke="{INK}" stroke-width=".35"/><rect x="102" y="114" width="12" height="5" fill="#fff" stroke="{INK}" stroke-width=".5"/>'
    g += t(66, 101, "PUENTE TRANSBORDADOR", 3.4)
    # Altos hornos (pared izq) y barracones (dcha)
    for k in range(3):
        x = 62 + k * 8
        g += f'<path d="M{x},{150} L{x+1.6},{126} L{x+5},{126} L{x+6.6},{150}Z" fill="#cfc7bb" stroke="{INK}" stroke-width=".45"/><path d="M{x+3.3},{126} v-4" stroke="#B84A1E" stroke-width="1"/>'
    g += t(60, 122, "ALTOS HORNOS", 3.4)
    g += f'<rect x="88" y="136" width="34" height="14" fill="#fff" stroke="{INK}" stroke-width=".6"/>' + t(105, 142.4, "SECTOR 4", 3.6, anchor="middle") + t(105, 147, "nave central de vaciado", 2.6, "Barlow Semi Condensed", "400", "middle")
    for k in range(4):
        g += f'<rect x="{128+k*5}" y="141" width="4" height="9" fill="#fff" stroke="{INK}" stroke-width=".35"/>'
    g += t(126, 138, "BARRACONES", 3.2)
    # Ría
    g += '<path d="M74,152 H144 L141,158 H77Z" fill="url(#ria)" stroke="#7c2d12" stroke-width=".5"/>'
    g += t(109, 156.6, "RÍA DE ACERO", 3, anchor="middle", fill="#fff")
    # colectores y subsector 0
    g += f'<path d="M30,166 H190" stroke="#4B5358" stroke-width="3.4" fill="none"/><path d="M30,166 H190" stroke="#d9d3c7" stroke-width="2" fill="none"/>'
    g += f'<path d="M84,158 V166 M132,158 V166" stroke="#4B5358" stroke-width="1.6"/>'
    g += t(34, 163, "CANALES DE REFRIGERACIÓN Y COLECTORES", 3)
    g += f'<rect x="20" y="160" width="10" height="12" fill="#fff" stroke="{INK}" stroke-width=".5"/>' + t(25, 176, "SUBSECTOR 0", 2.8, anchor="middle")
    g += f'<rect x="0" y="176" width="210" height="8" fill="#2a2f35"/>' + t(105, 181.4, "NIVELES INFERIORES · ACCESO RESTRINGIDO", 3.4, anchor="middle", fill="#e3e6e8", ls="1")
    # pins
    g += pin(1, 105, 132) + pin(2, 137, 129) + pin(3, 112, 112) + pin(4, 30, 78) + pin(5, 153.5, 66) + pin(6, 13, 162) + pin(7, 109, 46, "#C49E35") + pin(8, 186, 164, "#4B5358")
    # escala vertical
    g += f'<path d="M204,40 V152" stroke="{INK}" stroke-width=".4"/>' + "".join(f'<path d="M202.6,{40+k*14} h2.8" stroke="{INK}" stroke-width=".4"/>' for k in range(9))
    g += t(201, 43, "0", 2.6, "Share Tech Mono", "400", "end") + t(201, 151, "−1,2 km", 2.6, "Share Tech Mono", "400", "end")
    leyenda = [
        ("1", "Sector 4 · nave central", "Colada continua. Basajaun en la pasarela."),
        ("2", "Barracones", "Repetidores del Velo en cada barracón."),
        ("3", "Puente Transbordador", "La barquilla cruza cuadrillas y mineral."),
        ("4", "La Margen · Tasca Zulo", "El viejo Distrito 7, todavía en pie."),
        ("5", "La Aguja", "Ascensores y astilleros verticales hasta el anillo inferior."),
        ("6", "Subsector 0", "Mantenimiento de baja prioridad, bajo las tuberías."),
        ("7", "Cúpula Dorada", "Esclusas blindadas. Orden de disparar."),
        ("8", "Canales y colectores", "Agua ácida hacia las fosas. Ojo con lo que canta."),
    ]
    ley = "".join(f'<div class="it"><span class="n{" o" if n=="7" else (" g" if n=="8" else "")}">{n}</span><div><b>{a}</b>{d}</div></div>' for n, a, d in leyenda)
    return f'''
<section class="page land mapa">
<style>
.mapa .hoja{{left:10mm;top:9mm;width:277mm;height:184mm;background:#f4f1ea;overflow:hidden}}
.mapa svg{{position:absolute;left:0;top:0}}
.mapa .lat{{position:absolute;left:214mm;top:0;width:63mm;height:184mm;background:#fff;border-left:.6mm solid {INK};padding:5mm 4mm}}
.mapa .lat .k{{font:600 6pt "Chakra Petch";letter-spacing:.16em;color:var(--oxido);display:flex;align-items:center;gap:1.4mm}}
.mapa .lat h2{{margin:1.4mm 0 3.4mm;font:19pt/.92 "Bebas Neue";color:var(--night)}}
.mapa .it{{display:flex;gap:1.8mm;margin-bottom:2.4mm;font:7.6pt/1.2 "Barlow Semi Condensed"}}
.mapa .it b{{display:block;font:600 7.6pt "Chakra Petch"}}
.mapa .it .n{{flex:none;width:4.6mm;height:4.6mm;border-radius:50%;background:var(--oxido);color:#fff;font:9pt/4.9mm "Bebas Neue";text-align:center}}
.mapa .it .n.o{{background:var(--oro)}} .mapa .it .n.g{{background:var(--suave)}}
.mapa .lat .nota{{margin-top:4mm;font:9.6pt/1.25 "Kalam";color:var(--boli);transform:rotate(-1.5deg)}}
.mapa .lat .pie{{position:absolute;left:4mm;right:4mm;bottom:4mm;font:600 5.4pt "Chakra Petch";letter-spacing:.12em;color:var(--suave);border-top:.3mm solid #ccc;padding-top:1.4mm}}
</style>
<div class="cut hoja">
<svg width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{g}</svg>
<div class="lat"><div class="k">IBAIZABAL-BURDIN · SECCIÓN</div><h2>NEOBILBAO<br>CORTE DE LA FALLA</h2>{ley}<div class="nota">Aquí abajo el sol no llega nunca. En el fondo de la fosa, cerca de 50 °C. Cada barquilla del Puente lleva una cuadrilla entera.</div>
<div class="pie">ESQUEMA DE OBRERO · SIN ESCALA HORIZONTAL</div></div>
</div>
{dirnote(9, "Corte vertical de NeoBilbao (apaisado)", "Sobre la mesa desde la Sesión 1 · sin spoilers: lo que sabe un Langile")}
</section>'''
