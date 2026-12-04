from common import dirnote, logo_orekak, espiral, barcode, qr

LANGILE = [  # clave, titular, puesto, sector, nº
 ("josune", "GARATE, JOSUNE", "Fundidora · colada continua", "SECTOR 4", "IB-04-21877"),
 ("andoni", "LARREA, ANDONI", "Técnico de mantenimiento", "SECTOR 4", "IB-04-11305"),
 ("edurne", "IBARRA, EDURNE", "Delegada de turno · hornos", "SECTOR 4", "IB-04-09162"),
 ("gaizka", "URIBE, GAIZKA", "Peón de carga (reubicado)", "SECTOR 4", "IB-04-30551"),
 ("nekane", "OLABARRIA, NEKANE", "Auxiliar de enfermería", "SECTOR 4", "IB-04-27740"),
]
POS = [(15, 20), (109.4, 20), (15, 86), (109.4, 86), (15, 152), (109.4, 152), (15, 218), (109.4, 218)]

def ib_logo(s=6, c="#fff"):
    return (f'<svg width="{s}mm" height="{s}mm" viewBox="0 0 20 20"><rect x="1" y="1" width="18" height="18" fill="none" stroke="{c}" stroke-width="2"/>'
            f'<path d="M6,5 V15 M10,5 V15 H14 Q16,15 16,12.5 Q16,10 13,10 H10 M10,10 H13 Q15,10 15,7.5 Q15,5 13,5 H10" fill="none" stroke="{c}" stroke-width="1.8"/></svg>')

def langile(k, nom, puesto, sector, num, x, y):
    return f'''<div class="cut card lg" style="left:{x}mm;top:{y}mm">
<div class="top">{ib_logo(5.2)}<span>IBAIZABAL-BURDIN · LANGILE</span><em>{sector}</em></div>
<div class="ft" style="background-image:url(img/gris_retrato_{k}.jpg)"></div>
<div class="dt"><small>TITULAR</small><b>{nom}</b><small>PUESTO</small><span>{puesto}</span><small>TURNO</small><span>16 h · Ría de Acero</span></div>
<div class="velo"><small>VELO</small><b>✓</b><small>FIRMANTE EZ</small></div>
<div class="num">{num}</div><div class="bc">{barcode(num, 30, 6.2, "#0E1319", False)}</div></div>'''

def html():
    cards = "".join(langile(*l, *POS[i]) for i, l in enumerate(LANGILE))
    x, y = POS[5]
    cards += f'''<div class="cut card cup" style="left:{x}mm;top:{y}mm">
<div class="top">{logo_orekak(5.2, "#0E1319", "#C49E35")}<span>CÚPULA DORADA · ANILLO INFERIOR</span><em>BITARTEKOA</em></div>
<div class="ft" style="background-image:url(img/gris_retrato_gaizka.jpg)"></div>
<div class="dt"><small>TITULAR</small><b>URIBE, GAIZKA</b><small>DEPARTAMENTO</small><span>Mantenimiento de sistemas</span><small>NIVEL</small><span>B-2 · técnico</span></div>
<div class="chipc"></div><div class="num">CD-B2-00417</div><div class="anul">DESACTIVADA</div></div>'''
    x, y = POS[6]
    cards += f'''<div class="cut card sorg" style="left:{x}mm;top:{y}mm">
<div class="top"><span class="cruz">✚</span><span>DIVISIÓN SORGIN · CÍRCULO MÉDICO</span><em>PASE SANITARIO</em></div>
<div class="ft"><div class="ray"></div></div>
<div class="dt"><small>TITULAR</small><b>OLABARRIA, N.</b><small>FUNCIÓN</small><span>Enfermería · acompañamiento</span><small>ACCESO</small><span>Ascensores médicos</span></div>
<div class="qrs">{qr("SORGIN-PASE-NO-27740", 13, "#3a0d1e")}</div><div class="num">SG-M-27740</div></div>'''
    x, y = POS[7]
    cards += f'''<div class="cut card cod" style="left:{x}mm;top:{y}mm">
<div class="top"><span class="cruz">✚</span><span>DIVISIÓN SORGIN · USO INTERNO</span><em>NO COPIAR</em></div>
<div class="tt">ASCENSOR CENTRAL · ACCESO AL NÚCLEO</div>
<div class="cods"><span>4471</span><span>0902</span><span>7Δ13</span><span>SG-Ω</span></div>
<div class="nt">Secuencia completa. Válida un turno.</div><div class="bc">{barcode("SORGIN-ELEV-2102", 40, 6, "#3a0d1e", False)}</div></div>'''
    return f'''
<section class="page cred">
<style>
.cred .card{{overflow:hidden;color:#0E1319}}
.cred .card .top{{position:absolute;left:0;right:0;top:0;height:8mm;display:flex;align-items:center;gap:2mm;padding:0 3.4mm;font:600 6.4pt "Chakra Petch";letter-spacing:.14em}}
.cred .card .top em{{margin-left:auto;font-style:normal;font-size:5.6pt;opacity:.75}}
.cred .card .ft{{position:absolute;left:4mm;top:12mm;width:19mm;height:24mm;background:center 18%/cover;border:.4mm solid rgba(0,0,0,.35)}}
.cred .card .dt{{position:absolute;left:26mm;top:11mm;right:16mm;font:7.4pt/1.12 "Barlow Semi Condensed"}}
.cred .card .dt small{{display:block;font:600 4.8pt "Chakra Petch";letter-spacing:.16em;opacity:.7;margin-top:1mm}}
.cred .card .dt b{{font:600 8.4pt "Chakra Petch";letter-spacing:.04em}}
.cred .card .num{{position:absolute;left:4mm;bottom:4mm;font:8.4pt "Share Tech Mono";letter-spacing:.14em}}
.cred .card .bc{{position:absolute;right:4mm;bottom:3.4mm;background:#fff;padding:.6mm}}
.cred .lg{{background:linear-gradient(135deg,#5b6770,#2c343a);color:#f1f3f4}}
.cred .lg .top{{background:var(--oxido);color:#fff}}
.cred .lg::after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.03) 0 1mm,transparent 1mm 3mm);pointer-events:none}}
.cred .lg .velo{{position:absolute;right:4mm;top:12mm;width:12mm;height:15mm;border:.4mm solid #00D4F0;border-radius:1.4mm;text-align:center;color:#9fe8f5;padding-top:.6mm}}
.cred .lg .velo small{{display:block;font:600 4.2pt "Chakra Petch";letter-spacing:.1em}}
.cred .lg .velo b{{font:12pt/1 "Bebas Neue"}}
.cred .cup{{background:linear-gradient(135deg,#f3e7c4,#c9a95a);}}
.cred .cup .top{{background:rgba(255,255,255,.55)}}
.cred .cup .chipc{{position:absolute;right:5mm;top:13mm;width:10mm;height:8mm;border-radius:1.4mm;background:#d6b45a;border:.3mm solid #7a6326}}
.cred .cup .anul{{position:absolute;left:40mm;top:32mm;border:.8mm solid #b3121b;color:#b3121b;font:15pt/1 "Bebas Neue";letter-spacing:.16em;padding:.6mm 2.4mm;transform:rotate(-12deg);opacity:.85;background:rgba(255,255,255,.25)}}
.cred .cup .ft{{filter:sepia(.4)}}
.cred .sorg,.cred .cod{{background:#f7eef1}}
.cred .sorg .top,.cred .cod .top{{background:#5a1430;color:#fff}}
.cred .cruz{{font:9pt "DejaVu Sans"}}
.cred .sorg .ft{{background:#cfc2c7;overflow:hidden}}
.cred .sorg .ray{{position:absolute;inset:0;background:url(img/gris_retrato_nekane.jpg) center 18%/cover;filter:blur(.25mm) contrast(.7)}}
.cred .sorg .ray::after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(32deg,transparent 0 1.2mm,rgba(255,255,255,.85) 1.2mm 1.55mm),repeating-linear-gradient(-40deg,transparent 0 2mm,rgba(255,255,255,.7) 2mm 2.3mm)}}
.cred .sorg .qrs{{position:absolute;right:4mm;top:12mm}}
.cred .cod .tt{{position:absolute;left:4mm;top:11.5mm;font:600 7pt "Chakra Petch";letter-spacing:.12em;color:#5a1430}}
.cred .cod .cods{{position:absolute;left:4mm;right:4mm;top:17mm;display:flex;gap:2mm}}
.cred .cod .cods span{{flex:1;text-align:center;border:.4mm solid #5a1430;font:17pt/1.25 "VT323";color:#3a0d1e;background:#fff}}
.cred .cod .nt{{position:absolute;left:4mm;top:30mm;font:7.6pt "Barlow Semi Condensed";color:#5a1430}}
.cred .cod .bc{{left:4mm;right:auto}}
</style>
<div class="lbl" style="left:15mm;top:9mm;width:180mm">TARJETAS DE LANGILE · UNA POR PJ — Y TRES OBJETOS ESPECIALES</div>
{cards}
{dirnote(7, "Credenciales", "Langile: Sesión 1 · tarjeta de Gaizka y pase de Nekane: con su secreto · códigos Sorgin: Sesión 5")}
</section>'''
