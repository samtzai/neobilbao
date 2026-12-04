from common import dirnote, barcode

FILAS = [
 ("CP-0417", "ARANA, UXUE", "5", "Arana, Koldo", "Barracones S2"),
 ("CP-0418", "GARATE, ANE", "7", "Garate, Josune", "Barracones S4"),
 ("CP-0419", "ETXEBARRIA, JULEN", "10", "Etxebarria, Itxaso", "Barracones S4"),
 ("CP-0420", "LARREA, MIKEL", "9", "Larrea, Andoni", "Barracones S4"),
 ("CP-0421", "IBARRA, EKAITZ", "4", "Ibarra, Edurne", "Barracones S4"),
 ("CP-0422", "IBARRA, HAIZEA", "4", "Ibarra, Edurne", "Barracones S4"),
 ("CP-0423", "GOIKOETXEA, MAIALEN", "3", "Goikoetxea, Peio", "Barracones S1"),
 ("CP-0424", "URIBE, IRATI", "11", "Uribe, Gaizka", "Anillo inferior"),
 ("CP-0425", "LASA, OIHAN", "6", "Lasa, Garazi", "Barracones S3"),
 ("CP-0426", "OLABARRIA, IKER", "12", "Olabarria, Nekane", "Barracones S4"),
]

def html():
    rows = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td><td>{e}</td><td class='d'>INTERNADO</td><td class='r'>NIVEL −S · FRÍO</td><td>ASCENDIDO</td></tr>" for a, b, c, d, e in FILAS)
    return f'''
<section class="page mani">
<style>
.mani .doc{{left:12mm;top:12mm;width:186mm;height:240mm;background:#f7f4ec;padding:8mm 9mm;font:8.4pt/1.3 "IBM Plex Mono";color:#222}}
.mani .doc .wet{{position:absolute;inset:0;background:radial-gradient(ellipse 40% 30% at 82% 14%,rgba(120,100,60,.22),transparent 70%),radial-gradient(ellipse 30% 22% at 12% 78%,rgba(110,95,60,.2),transparent 70%),radial-gradient(ellipse 60% 10% at 50% 98%,rgba(90,80,60,.25),transparent 70%);pointer-events:none}}
.mani .h{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:.6mm solid #5a1430;padding-bottom:2.6mm}}
.mani .h .k{{font:600 6.6pt "Chakra Petch";letter-spacing:.18em;color:#5a1430}}
.mani h1{{margin:1mm 0 0;font:34pt/.9 "Bebas Neue";color:#1A1F26;letter-spacing:.03em}}
.mani .meta{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2.4mm 4mm;margin:4mm 0 5mm;font-size:9pt}}
.mani .meta b{{display:block;font:600 5.6pt "Chakra Petch";letter-spacing:.14em;color:#777}}
.mani table{{width:100%;border-collapse:collapse;font-size:7.6pt}}
.mani th{{text-align:left;font:600 5.6pt "Chakra Petch";letter-spacing:.1em;color:#fff;background:#5a1430;padding:1.2mm 1mm}}
.mani td{{padding:3.2mm .7mm;border-bottom:.25mm solid #cbbfa9;white-space:nowrap}}
.mani td.d{{text-decoration:line-through;color:#888}}
.mani td.r{{color:#5a1430;font-weight:bold}}
.mani .nota{{margin-top:6mm;font-size:9.4pt;line-height:1.4;border-left:1mm solid #5a1430;padding-left:2.4mm}}
.mani .tot{{margin-top:3mm;display:flex;justify-content:space-between;font-weight:bold}}
.mani .sello{{position:absolute;right:14mm;bottom:22mm;border:.9mm solid #5a1430;color:#5a1430;font:16pt/1 "Bebas Neue";letter-spacing:.14em;padding:1.4mm 3mm;transform:rotate(-8deg);opacity:.8;text-align:center}}
.mani .sello small{{display:block;font:600 5.4pt "Chakra Petch";letter-spacing:.14em}}
.mani .bc{{position:absolute;left:9mm;bottom:8mm}}
.mani .borr{{position:absolute;left:96mm;bottom:9mm;font:7pt "IBM Plex Mono";color:#999}}
</style>
<div class="cut doc"><div class="wet"></div>
<div class="h"><div><div class="k">✚ DIVISIÓN SORGIN · CÍRCULO MÉDICO · PUESTO DE CONTROL SUMERGIDO</div><h1>MANIFIESTO DE COSECHA PEDIÁTRICA</h1></div><div class="k" style="text-align:right">ENVÍO Nº 41<br>HOJA 7 DE 212</div></div>
<div class="meta"><div><b>FECHA DE ENVÍO</b>abril de 2102</div><div><b>ORIGEN</b>Zócalos Industriales</div><div><b>MATERIAL</b>pediátrico · 2–12 años</div>
<div><b>AUTORIZA</b>Batzordea · Etxearen Zina</div><div><b>TRANSPORTE</b>ascensores médicos</div><div><b>REF.</b>EZ-2102-04 · ADUR-OS</div></div>
<table><tr><th>Nº</th><th>MENOR</th><th>EDAD</th><th>TUTOR FIRMANTE</th><th>PROCEDENCIA</th><th>DESTINO DECLARADO</th><th>DESTINO REAL</th><th>ESTADO</th></tr>{rows}</table>
<div class="nota">Redirigir todo el envío al complejo gélido bajo los servidores de Sugaar. No figura ningún traslado a los internados de la Cúpula. Las comunicaciones familiares se generan en el Velo.</div>
<div class="tot"><span>10 MENORES EN ESTA HOJA</span><span>COSECHA COMPLETADA</span></div>
<div class="sello">SORGIN<small>CONFORME · NO ARCHIVAR EN RED</small></div>
<div class="bc">{barcode("SORGIN-CP-41-07", 46, 8, "#3a0d1e")}</div><div class="borr">[ disco de datos · copia física ]</div>
</div>
{dirnote(12, "Manifiesto de Cosecha Pediátrica", "Sesión 3, Fase 3, Escena 2 · en el puesto de control sumergido · no antes")}
</section>'''
