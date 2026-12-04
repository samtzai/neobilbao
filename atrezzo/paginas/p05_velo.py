from common import dirnote, espiral
from paginas.velo_comun import NINOS, POS, CSS

def html():
    out = ""
    for (k, n, e, p), (x, y) in zip(NINOS, POS):
        out += f'''<div class="cut vc" style="left:{x}mm;top:{y}mm"><div class="img" style="background-image:url(img/velo_{k}.jpg)"></div><div class="scan"></div>
<div class="hud"><span>VELO · MENSAJE DEL DESCANSO</span><span class="rec">● 00:10</span></div>
<div class="nm">{n}<small>{e}</small></div>
<div class="pie"><div class="m"><span>INTERNADO BIOCLIMÁTICO</span><span>NUTRICIÓN 100 %</span><span>ÁNIMO: FELIZ</span></div>
<div class="l">LO QUE TE DICE HOY (ESCRÍBELO TÚ)</div><i></i><i></i></div></div>'''
    x, y = POS[5]
    out += f'''<div class="cut vc estado" style="left:{x}mm;top:{y}mm"><div class="in">{espiral(16, "#00D4F0", 7)}
<b>VELO · ESTADO DEL IMPLANTE</b>
<div class="r"><span>ENLACE ADUR-OS</span><span>ESTABLE</span></div>
<div class="r"><span>DOPAMINA SINTÉTICA</span><span>ACTIVA</span></div>
<div class="r"><span>ALEGRE</span><span>+1 SINTÉTICA</span></div>
<div class="r"><span>PRÓXIMO MENSAJE</span><span>EN EL DESCANSO</span></div>
<p>Infundir Esperanza con la Alegre sintética marca 1 de Zama.</p>
<div class="s">SUGAAR CUIDA DE VOSOTROS</div></div></div>'''
    return f'''
<section class="page velo">
<style>{CSS}
.velo .estado{{background:radial-gradient(circle at 50% 30%,#0b3242,#06121a 70%)}}
.velo .estado .in{{position:absolute;inset:0;padding:5mm 5mm;display:flex;flex-direction:column;align-items:center}}
.velo .estado b{{font:600 8pt "Chakra Petch";letter-spacing:.16em;margin:2mm 0 3mm;color:#fff}}
.velo .estado .r{{width:100%;display:flex;justify-content:space-between;font:11pt/1.5 "VT323";border-bottom:.2mm solid rgba(0,212,240,.3)}}
.velo .estado .r span:last-child{{color:#7CFFC4}}
.velo .estado p{{font:8pt/1.25 "Barlow Semi Condensed";color:#9fe8f5;margin:2.6mm 0 0;text-align:center}}
.velo .estado .s{{position:absolute;bottom:3mm;font:600 5.8pt "Chakra Petch";letter-spacing:.24em;color:#C49E35}}
</style>
{out}
{dirnote(5, "Transmisiones del Velo", "Sesión 1, Escena 1 (el fichaje) · cada jugador la de su hijo o hija")}
</section>'''
