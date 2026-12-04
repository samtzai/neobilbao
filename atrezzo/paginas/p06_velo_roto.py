from common import dirnote, ruido_hex
from paginas.velo_comun import NINOS, POS, CSS

ERR = ["ERR 0x5E · RENDER_SIM", "FRAME SINTÉTICO", "FUENTE: SUGAAR", "AVATAR NO VERIFICABLE", "BUFFER CORRUPTO"]

def html():
    out = ""
    for i, ((k, n, e, p), (x, y)) in enumerate(zip(NINOS, POS)):
        hx = " ".join(ruido_hex(f"velo-{k}", 3, 8))
        sl = "".join(f'<div class="sl" style="top:{t}mm;height:{h}mm;background-image:url(img/velo_{k}.jpg);background-position:{dx}mm {-t}mm"></div>'
                     for t, h, dx in [(8, 5, 6), (21, 3, -5), (33, 6, 9), (44, 2.4, -7)])
        out += f'''<div class="cut vc roto" style="left:{x}mm;top:{y}mm"><div class="img" style="background-image:url(img/velo_{k}.jpg)"></div>{sl}<div class="scan"></div><div class="nz"></div>
<div class="hud"><span>VELO · SEÑAL</span><span class="rec">✕ PERDIDA</span></div>
<div class="nm">{n[:3]}█▓░ {n[5:9]}▒<small>?? AÑOS</small></div>
<div class="pie code">&gt; {ERR[i]}<br>&gt; sim/{k}.loop · 0412/0412 · REPETIR<br>&gt; {hx}<br>&gt; DOPAMINA: 0 mg · ENLACE: ROTO</div></div>'''
    x, y = POS[5]
    out += f'''<div class="cut vc fin" style="left:{x}mm;top:{y}mm"><div class="in"><b>NO SIGNAL</b><span>VELO · IMPLANTE DAÑADO</span>
<p>Tachad la Alegre sintética de la ficha.<br>Marcad 1 de Zama.</p><div class="ruido"></div></div></div>'''
    return f'''
<section class="page velo">
<style>{CSS}
.velo .roto .img{{filter:grayscale(.75) contrast(1.3) brightness(.8) hue-rotate(160deg)}}
.velo .roto .sl{{position:absolute;left:0;width:100%;background-size:88mm 58mm;filter:invert(.85) hue-rotate(90deg) saturate(3);mix-blend-mode:screen;opacity:.8}}
.velo .roto .nz{{position:absolute;left:0;top:0;width:100%;height:58mm;background:repeating-linear-gradient(0deg,rgba(255,255,255,.14) 0 .2mm,transparent .2mm .6mm),repeating-linear-gradient(90deg,rgba(255,45,120,.18) 0 .3mm,transparent .3mm 2.2mm)}}
.velo .roto .nm{{color:#ff9db8;text-shadow:.5mm 0 0 #00D4F0,-.5mm 0 0 #FF2D78}}
.velo .roto .pie.code{{background:#e6ebed;color:#0b5d3b;font:10pt/1.12 "VT323";padding:2.2mm 3.4mm}}
.velo .fin{{background:#111}}
.velo .fin .in{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.velo .fin .ruido{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.08) 0 .3mm,transparent .3mm .9mm);pointer-events:none}}
.velo .fin b{{font:34pt/1 "VT323";color:#fff;letter-spacing:.1em}}
.velo .fin span{{font:600 7pt "Chakra Petch";letter-spacing:.2em;color:#FF5A7A;margin-top:1mm}}
.velo .fin p{{font:10pt/1.35 "Barlow Semi Condensed";color:#ddd;margin-top:4mm}}
</style>
{out}
{dirnote(6, "El Velo roto", "Sesión 1, Fase 2, tras la deflagración de plasma · cambia cada tarjeta del Velo por su versión rota")}
</section>'''
