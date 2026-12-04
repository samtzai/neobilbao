from common import dirnote, reloj

RELOJES = [
    ("LA CACERÍA", "Sorgin · Ibaizabal-Burdin", ["", "", "", "", "", ""], "6", "SEGMENTOS",
     "Sorgin e Ibaizabal-Burdin estrechan el cerco. Avanza también con 6− al hablar con Mari. Al llenarse: incursión de Tártalos y Basajaun sobre el escondite de la cuadrilla.", "#B84A1E"),
    ("LA PURGA", "Sugaar · patrón de Mari", ["", "", "", ""], "4", "SEGMENTOS",
     "Sugaar se prepara para borrar el patrón de Mari. Si Mari revela demasiado, Sugaar lo localiza. Al llenarse: Mari calla durante una sesión entera.", "#00D4F0"),
    ("LA HUELGA", "Los Despiertos de los Zócalos", ["", "", "", "", "", ""], "6", "SEGMENTOS",
     "Los Despiertos se organizan. Avanza cuando los PJs comparten la verdad. Al llenarse: los altos hornos se apagan.", "#C49E35"),
]

NOMBRES = ["Josune", "Andoni", "Edurne", "Gaizka", "Nekane"]

def html():
    pos = [(12, 14), (110, 14), (12, 140)]
    out = ""
    for (tit, sub, segs, c, s2, txt, acc), (x, y) in zip(RELOJES, pos):
        out += f'''<div class="cut rel" style="left:{x}mm;top:{y}mm">
<div class="hd" style="border-color:{acc}"><small>{sub}</small><b>{tit}</b></div>
<div class="ck">{reloj(segs, 78, fs=15, wrapn=15, centro=c, sub=s2)}</div>
<p>{txt}</p><div class="pie"><span>MARCAR A LÁPIZ</span><span style="color:{acc}">■</span></div></div>'''
    for k, n in enumerate(NOMBRES):
        out += f'''<div class="cut aleg" style="left:110mm;top:{146+k*23}mm"><div class="sm">+1</div><div><b>ALEGRE +1 SINTÉTICA</b><span>Dopamina del Velo · para <i>Infundir Esperanza</i> · cada tirada marca 1 de Zama</span></div><em>{n}</em></div>'''
    return f'''
<section class="page relojes">
<style>
.relojes .rel{{width:88mm;height:118mm;background:#fff;border:.5mm solid var(--night);border-radius:2mm}}
.relojes .hd{{background:var(--night);color:#fff;padding:2.4mm 3.6mm 2mm;border-bottom:1.4mm solid;border-radius:1.4mm 1.4mm 0 0}}
.relojes .hd small{{display:block;font:600 5.8pt "Chakra Petch";letter-spacing:.2em;color:#9aa6ad;text-transform:uppercase}}
.relojes .hd b{{font:15pt/1 "Bebas Neue";letter-spacing:.04em}}
.relojes .ck{{display:flex;justify-content:center;margin:3mm 0 1.4mm}}
.relojes p{{margin:0 4.4mm;font:8.4pt/1.28 "Barlow Semi Condensed";color:#222}}
.relojes .pie{{position:absolute;left:4mm;right:4mm;bottom:2.4mm;display:flex;justify-content:space-between;font:600 5.6pt "Chakra Petch";letter-spacing:.18em;color:var(--suave)}}
.relojes .ah{{position:absolute;left:110mm;top:140mm;font:600 6.2pt "Chakra Petch";letter-spacing:.2em;color:var(--suave)}}
.relojes .aleg{{width:88mm;height:20mm;background:linear-gradient(90deg,#fff2f7,#e9fbfe);border:.45mm solid var(--magosc);border-radius:10mm;display:flex;align-items:center;gap:2.6mm;padding:0 4mm 0 2mm;box-sizing:border-box}}
.relojes .aleg .sm{{flex:0 0 14mm;height:14mm;border-radius:50%;background:var(--magenta);color:#fff;font:13pt/14mm "Bebas Neue";text-align:center}}
.relojes .aleg b{{display:block;font:12pt/1 "Bebas Neue";letter-spacing:.06em;color:var(--magosc)}}
.relojes .aleg span{{display:block;font:7pt/1.15 "Barlow Semi Condensed";color:#222}}
.relojes .aleg em{{position:absolute;right:6mm;top:1.6mm;font:500 5.6pt "Chakra Petch";letter-spacing:.14em;color:var(--suave);font-style:normal;text-transform:uppercase}}
</style>
{out}
<div class="ah">MIENTRAS EL VELO FUNCIONA · UNA POR PJ</div>
<div class="lbl" style="left:12mm;top:264mm;width:186mm;line-height:1.5">Relojes a la vista de la mesa; en cartulina o plastificados, con rotulador borrable. Las fichas de Alegre se entregan al empezar y se retiran (o se tachan en la ficha) cuando el Velo se rompe en la Sesión 1.</div>
{dirnote(14, "Relojes de campaña y Alegre sintética", "Relojes desde la Sesión 1 · Alegre al empezar la Sesión 1, se retira cuando el Velo se rompe")}
</section>'''
