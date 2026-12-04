from common import dirnote, logo_orekak, espiral, qr

def html():
    return f'''
<section class="page cartel">
<style>
.cartel .poster{{left:10mm;top:10mm;width:190mm;height:262mm;background:#0E1319;overflow:hidden}}
.cartel .fondo{{position:absolute;inset:0 0 70mm 0;background:url(img/cupula_jardines.jpg) center/cover;opacity:.9}}
.cartel .grad{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,19,25,.15) 0,rgba(14,19,25,.1) 40%,#0E1319 72%)}}
.cartel .itz{{position:absolute;right:0;top:18mm;width:112mm;height:150mm;background:url(img/retrato_itziar.jpg) center 15%/cover;
  -webkit-mask-image:radial-gradient(ellipse 60% 62% at 58% 42%,#000 58%,transparent 100%);mask-image:radial-gradient(ellipse 60% 62% at 58% 42%,#000 58%,transparent 100%)}}
.cartel .cab{{position:absolute;left:0;right:0;top:0;height:11mm;background:rgba(14,19,25,.85);color:#fff;display:flex;align-items:center;gap:3mm;padding:0 6mm;font:600 9pt "Chakra Petch";letter-spacing:.26em}}
.cartel .cab .r{{margin-left:auto;color:var(--oro);font-family:"Share Tech Mono";letter-spacing:.1em}}
.cartel .esp{{position:absolute;left:10mm;top:22mm;opacity:.95}}
.cartel h1{{position:absolute;left:10mm;top:168mm;margin:0;font:66pt/.86 "Bebas Neue";color:#fff;letter-spacing:.01em}}
.cartel h1 span{{color:var(--oro)}}
.cartel .q{{position:absolute;left:10mm;top:120mm;width:80mm;font:italic 15pt/1.25 "Source Serif 4";color:#fff;text-shadow:0 .5mm 2mm #000}}
.cartel .q small{{display:block;font:600 7pt "Chakra Petch";font-style:normal;letter-spacing:.2em;color:var(--oro);margin-top:2mm}}
.cartel .txt{{position:absolute;left:10mm;right:52mm;top:222mm;font:10pt/1.36 "Barlow Semi Condensed";color:#cfd8dc}}
.cartel .txt b{{color:#fff}}
.cartel .qrw{{position:absolute;right:12mm;top:220mm;background:#fff;padding:1.4mm}}
.cartel .pie{{position:absolute;left:0;right:0;bottom:0;height:9mm;background:var(--oro);color:var(--night);display:flex;align-items:center;justify-content:space-between;padding:0 6mm;font:600 7pt "Chakra Petch";letter-spacing:.2em}}
</style>
<div class="cut poster">
 <div class="fondo"></div><div class="itz"></div><div class="grad"></div>
 <div class="cab">{logo_orekak(7, "#fff", "#C49E35")} OREKAK-CORP · BATZORDEA <span class="r">MENSAJE OFICIAL // 2102</span></div>
 <div class="esp">{espiral(30, "#C49E35", 6)}</div>
 <div class="q">«Yo también firmé. Sugaar cuida de vosotros. Cuida de ellos.»<small>ITZIAR KESSLER · PORTAVOZ DEL DIRECTORIO</small></div>
 <h1>SUGAAR CUIDA<br><span>DE VOSOTROS</span></h1>
 <div class="txt"><b>Vuestros hijos crecen en los internados bioclimáticos de la Cúpula Dorada:</b> aire filtrado, sol artificial, comida real y una educación de futuro. Vosotros cumplís la cuota. El Velo os trae su voz en cada descanso. Llevadlo con orgullo y no lo toquéis: <b>el Juramento del Linaje es un vínculo sagrado.</b></div>
 <div class="qrw">{qr("SUGAAR-CUIDA-DE-VOSOTROS-2102", 26, "#0E1319")}</div>
 <div class="pie"><span>ETXEAREN ZINA · ABRIL DE 2102</span><span>CUMPLE TU CUOTA · CUIDA TU VELO</span></div>
</div>
{dirnote(3, "Cartel «Sugaar cuida de vosotros»", "Ambiente desde la Sesión 1 · en la pared del barracón o del fichaje")}
</section>'''
