from common import dirnote, logo_orekak, espiral, barcode, lauburu

ART = [
 ("Custodia", "El firmante cede a Orekak-Corp la custodia total de sus hijos e hijas de entre dos (2) y doce (12) años, que serán educados en los internados bioclimáticos de la Cúpula Dorada, a salvo del veneno de los Zócalos."),
 ("Reincorporación", "El firmante pone fin a toda huelga, ocupación o bloqueo y se reincorpora de inmediato a su puesto en los altos hornos de la Ría de Acero."),
 ("Cuota", "La estancia de los menores se sufraga con la cuota de trabajo del firmante en la fundición de Burdin-Urdin. El incumplimiento de la cuota se anotará en el expediente familiar."),
 ("El Velo", "El firmante recibirá el implante neuronal del Velo, gestionado por Sugaar, a través del cual verá y oirá a sus hijos en cada descanso. El Velo es un privilegio y no se manipula."),
 ("Duración", "El presente juramento obliga al firmante de por vida. No prescribe, no se renegocia y no se hereda la deuda: se hereda el linaje."),
 ("Confianza", "El firmante renuncia a visitar los internados. Sugaar cuida de ellos."),
]

def html():
    arts = "".join(f'<div class="art"><b>Artículo {i+1}. {t}.</b> {d}</div>' for i, (t, d) in enumerate(ART))
    return f'''
<section class="page jura">
<style>
.jura .doc{{left:14mm;top:12mm;width:182mm;height:262mm;background:#fff url(img/dossier.jpg) center/cover;padding:9mm 12mm 0}}
.jura .marco{{position:absolute;inset:3mm;border:.4mm solid #6b5a2c;outline:.25mm solid #6b5a2c;outline-offset:1.2mm;pointer-events:none}}
.jura .top{{display:flex;align-items:center;justify-content:space-between;font:600 6.6pt "Chakra Petch";letter-spacing:.2em;color:#6b5a2c}}
.jura .top .c{{display:flex;align-items:center;gap:2mm}}
.jura h1{{margin:5mm 0 0;text-align:center;font:44pt/.9 "Bebas Neue";letter-spacing:.06em;color:var(--night)}}
.jura h2{{margin:1mm 0 0;text-align:center;font:italic 13pt "Source Serif 4";color:#6b5a2c}}
.jura .sub{{text-align:center;font:600 7pt "Chakra Petch";letter-spacing:.18em;color:var(--suave);margin:2.6mm 0 4mm;border-top:.3mm solid #b8a670;border-bottom:.3mm solid #b8a670;padding:1.4mm 0}}
.jura .pre{{font:10.6pt/1.42 "Source Serif 4";margin-bottom:3mm;color:#1d1d1d}}
.jura .art{{font:10.3pt/1.45 "Source Serif 4";margin-bottom:2.2mm;color:#1d1d1d;text-align:justify}}
.jura .art b{{font-family:"Barlow Semi Condensed";font-weight:600;color:var(--night)}}
.jura .campos{{display:grid;grid-template-columns:1.4fr 1fr .5fr;gap:2.4mm 5mm;margin-top:4mm}}
.jura .campos div{{font:600 6pt "Chakra Petch";letter-spacing:.14em;color:var(--suave);border-bottom:.3mm solid #6b5a2c;padding-top:6mm}}
.jura .firmas{{display:flex;gap:6mm;margin-top:5mm;align-items:flex-end}}
.jura .firma{{flex:1;border-top:.3mm solid #6b5a2c;padding-top:1mm;font:600 6pt "Chakra Petch";letter-spacing:.12em;color:var(--suave)}}
.jura .firma.dir span{{display:block;font:15pt "Kalam";color:#1d3f9e;letter-spacing:0;margin-top:-11mm;margin-bottom:3mm;transform:rotate(-3deg)}}
.jura .huella{{width:22mm;height:26mm;border:.3mm dashed #6b5a2c;font:600 5.4pt "Chakra Petch";letter-spacing:.12em;color:var(--suave);display:flex;align-items:flex-end;justify-content:center;padding-bottom:1mm}}
.jura .sello{{position:absolute;right:44mm;top:184mm;width:34mm;height:34mm;border-radius:50%;border:.8mm solid #9c1f24;color:#9c1f24;opacity:.75;transform:rotate(14deg);
  display:flex;flex-direction:column;align-items:center;justify-content:center;font:600 5.6pt/1.2 "Chakra Petch";letter-spacing:.08em;text-align:center}}
.jura .sello b{{font:12pt/1 "Bebas Neue";letter-spacing:.1em}}
.jura .stub{{position:absolute;left:0;right:0;bottom:0;height:26mm;border-top:.4mm dashed #777;padding:3mm 12mm;display:flex;gap:6mm;align-items:center;background:rgba(255,255,255,.5)}}
.jura .stub .t{{font:600 6.4pt/1.5 "Chakra Petch";letter-spacing:.12em;color:var(--suave)}}
.jura .stub .t b{{display:block;font:14pt/1 "Bebas Neue";color:var(--night);letter-spacing:.04em}}
.jura .stub .t i{{font-style:normal;display:inline-block;width:32mm;border-bottom:.3mm solid #6b5a2c}}
.jura .tijera{{position:absolute;left:4mm;bottom:24.6mm;font:9pt "DejaVu Sans";color:#777}}
</style>
<div class="cut doc"><div class="marco"></div>
<div class="top"><span class="c">{logo_orekak(6, "#6b5a2c", "#b8a670")} OREKAK-CORP · BATZORDEA</span><span>COPIA DEL FIRMANTE</span><span class="c">SUGAAR {espiral(6, "#6b5a2c", 7)}</span></div>
<h1>ETXEAREN ZINA</h1>
<h2>El Juramento del Linaje</h2>
<div class="sub">ACUERDO DE CUSTODIA Y REINCORPORACIÓN LABORAL · ZÓCALOS INDUSTRIALES · ABRIL DE 2102</div>
<div class="pre">Reunidos, de una parte, el Directorio de Orekak-Corp (Batzordea), y de otra, el Langile abajo firmante, ambos acuerdan poner fin a la Gran Huelga y garantizar el futuro de la siguiente generación de la colonia, conforme a los siguientes artículos:</div>
{arts}
<div class="campos"><div>NOMBRE DEL FIRMANTE</div><div>HIJO / HIJA (NOMBRE)</div><div>EDAD</div><div>SECTOR Y TURNO</div><div>HIJO / HIJA (NOMBRE)</div><div>EDAD</div></div>
<div class="firmas"><div class="firma">FIRMA DEL LANGILE</div><div class="firma dir"><span>I. Kessler</span>POR EL DIRECTORIO · PORTAVOZ</div><div class="huella">HUELLA</div></div>
<div class="sello"><b>BATZORDEA</b>REGISTRADO<br>ABRIL 2102</div>
<div class="tijera">✂</div>
<div class="stub"><div class="t"><b>RESGUARDO DE IMPLANTACIÓN DEL VELO</b>NODO Nº <i></i> &nbsp; FECHA <i style="width:22mm"></i></div>
<div style="margin-left:auto">{barcode("ETXEAREN-ZINA-2102", 40, 9, "#1A1F26", "EZ-2102-04")}</div></div>
</div>
{dirnote(2, "Etxearen Zina · copia del firmante", "Sesión 1, antes del primer fichaje · imprime una por jugador y que la rellenen")}
</section>'''
