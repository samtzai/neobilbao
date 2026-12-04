import math
from common import dirnote

LANG = [("IB-04-21877", "GARATE, JOSUNE"), ("IB-04-11305", "LARREA, ANDONI"), ("IB-04-09162", "IBARRA, EDURNE"),
        ("IB-04-30551", "URIBE, GAIZKA"), ("IB-04-27740", "OLABARRIA, NEKANE")]

def aguja():
    g = '<g fill="none" stroke="#7fe9ff" stroke-width=".7">'
    g += '<path d="M60,8 L52,150 M68,8 L76,150 M60,8 H68"/>'
    for k in range(14):
        y = 14 + k * 10; x0 = 60 - (y - 8) * 8 / 142; x1 = 68 + (y - 8) * 8 / 142
        g += f'<path d="M{x0:.1f},{y} L{x1:.1f},{y+10} M{x1:.1f},{y} L{x0:.1f},{y+10}" stroke-width=".3"/>'
    g += '<path d="M76,40 H118 V48 M100,40 V60 L112,60" stroke-width=".5"/><path d="M52,96 H24 V110" stroke-width=".5"/>'
    g += '<path d="M20,152 H110" stroke-width="1"/><path d="M30,4 Q64,-8 98,4" stroke-dasharray="2 1.4"/></g>'
    g += '<g font-family="VT323" font-size="7" fill="#bff6ff">'
    g += '<text x="122" y="36">REPETIDORES</text><text x="122" y="44">DE RASTREO</text><text x="116" y="70">NODO DE LA</text><text x="116" y="78">BARRERA</text><text x="-4" y="122">GRÚAS · VIGAS</text><text x="-4" y="130">DEL DOMO</text>'
    g += '<text x="80" y="158">ZÓCALOS</text><text x="70" y="0" text-anchor="middle">ANILLO INFERIOR</text></g>'
    for (x, y) in [(118, 48), (112, 60)]:
        g += f'<circle cx="{x}" cy="{y}" r="2.6" fill="#FF2D78"/>'
    g += '<rect x="4" y="60" width="40" height="16" fill="#03141c"/><text x="24" y="71" text-anchor="middle" font-family="VT323" font-size="8" fill="#3b6f7d">▓▓ SIN DATOS ▓▓</text>'
    return f'<svg width="88mm" height="104mm" viewBox="-8 -12 190 176">{g}</svg>'

def html():
    filas = "".join(f'<div class="ln">[ ] {n} · {nm} ··· PERFIL ACTIVO</div>' for n, nm in LANG)
    borrado = f'''<div class="cols"><div class="izq"><div class="ln">IBAIZABAL-BURDIN · SUBSECTOR 0</div><div class="ln dim">TERMINAL DE MANTENIMIENTO · PRIORIDAD BAJA</div>
<div class="ln">&gt; LIST PERFILES --SECTOR 4 --VELO=ERROR</div>{filas}
<div class="ln dim">&gt; DELETE PERFIL [ID] ............ ¿CONFIRMAR? S/N _</div>
<div class="ln warn glow">!! RASTREO TÁRTALO ACTIVO EN SECTOR 4</div></div>
<div class="der"><div class="ln">REGISTRO DE ENERGÍA</div><div class="ln dim">últimas 24 h</div>
<div class="bar"><span style="width:62%"></span></div><div class="ln sm">ZÓCALOS → CÚPULA</div>
<div class="bar"><span style="width:94%"></span></div><div class="ln sm">ZÓCALOS → ¿NIVELES INFERIORES?</div>
<div class="ln warn sm">CONSUMO NO CATALOGADO</div><div class="ln warn sm">DESTINO: SIN ETIQUETA</div></div></div>'''
    mari = f'''<div class="cols"><div class="izq"><div class="ln dim" style="margin-top:8mm">... señal ... ¿me oís?</div><div class="ln big glow">CORRED</div>
<div class="ln">subid por la Aguja.</div><div class="ln">el dragón escucha por los repetidores.</div><div class="ln">cortadlos. cortadlos todos.</div>
<div class="ln dim">... la rueda roja ... no, la azul ...</div><div class="ln dim">... somos muchos ...</div>
<div class="ln warn glow">&gt; CANAL INESTABLE ████▓▒░</div></div><div class="der2">{aguja()}</div></div>'''
    def term(x, y, w, h, color, titulo, cuerpo):
        return (f'<div class="cut term" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm"><div class="tt">{titulo}</div>'
                f'<div class="crt {color}" style="height:{h-14}mm"><div class="scr">{cuerpo}</div></div><div class="led"></div></div>')
    return f'''
<section class="page pant">
<style>
.pant .term{{background:linear-gradient(#cfd2ce,#a9ada7);border-radius:4mm;padding:7mm 5.4mm 0;box-shadow:inset 0 0 0 .4mm #8f948d}}
.pant .term .tt{{position:absolute;left:6mm;top:2mm;font:600 6pt "Chakra Petch";letter-spacing:.18em;color:#4b5156}}
.pant .term .led{{position:absolute;right:6mm;bottom:2.2mm;width:2.2mm;height:2.2mm;border-radius:50%;background:#2ee07a;box-shadow:0 0 1.6mm #2ee07a}}
.pant .crt{{border-radius:3.4mm;box-shadow:inset 0 0 7mm rgba(0,0,0,.9),0 0 0 .8mm #23272b}}
.pant .scr{{position:relative;z-index:1;padding:3.6mm 4.4mm;font:13pt/1.14 "VT323";letter-spacing:.02em;height:100%}}
.pant .cols{{display:flex;gap:4mm;height:100%}}
.pant .izq{{flex:1}}
.pant .der{{width:50mm;border-left:.3mm solid rgba(124,255,196,.4);padding-left:3mm}}
.pant .der2{{width:90mm;display:flex;align-items:center;justify-content:center}}
.pant .ln.big{{font-size:34pt;margin:1mm 0 2mm;letter-spacing:.2em}}
.pant .ln.dim{{opacity:.62}}
.pant .ln.sm{{font-size:10.4pt}}
.pant .ln.warn{{color:#FF6b6b}}
.pant .bar{{height:3.2mm;border:.3mm solid currentColor;margin:2.6mm 0 .6mm}}
.pant .bar span{{display:block;height:100%;background:currentColor;opacity:.7}}
</style>
{term(12, 12, 186, 88, "verde", "SUBSECTOR 0 · TERMINAL DE BORRADO", borrado)}
{term(12, 110, 186, 140, "cian", "MONITOR CRT · CONDUCTOS DEL SECTOR 4", mari)}
<div class="lbl" style="left:12mm;top:256mm;width:186mm;line-height:1.5">Arriba: Sesión 2, el terminal de borrado (los jugadores tachan los perfiles que borran; el registro de energía es la primera anomalía). Abajo: Sesión 2, Mari en el monitor CRT con los planos parciales de la Aguja.</div>
{dirnote(10, "Pantallas CRT: terminal de borrado · Mari y la Aguja", "Sesión 2, Fase 2 (borrado) y Fase 3 (la voz en la estática)")}
</section>'''
