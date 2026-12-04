from common import dirnote, lauburu

def html():
    return f'''
<section class="page pistas">
<style>
.pistas .pda{{left:12mm;top:12mm;width:90mm;height:118mm;background:linear-gradient(160deg,#5d6a5a,#2f382e);border-radius:5mm;padding:7mm 7mm}}
.pistas .pda .mk{{font:600 5.6pt "Chakra Petch";letter-spacing:.2em;color:#cfd8c9;margin-bottom:2mm;display:flex;justify-content:space-between}}
.pistas .pda .lcd{{background:#b9c7a0;border-radius:1.4mm;box-shadow:inset 0 0 0 .6mm #3d4a35,inset 0 0 4mm rgba(0,0,0,.25);padding:3.4mm 3.6mm;height:72mm;color:#1f2a17;font:16pt/1.2 "VT323"}}
.pistas .pda .lcd .h{{border-bottom:.3mm solid #1f2a17;margin-bottom:2mm;display:flex;justify-content:space-between;font-size:10pt}}
.pistas .pda .lcd .crack{{position:absolute}}
.pistas .pda .bt{{display:flex;justify-content:space-between;margin-top:5mm}}
.pistas .pda .bt span{{width:16mm;height:7mm;border-radius:2mm;background:#22291f;box-shadow:inset 0 -.6mm 0 #000}}
.pistas .walk{{left:110mm;top:12mm;width:88mm;height:118mm;background:#fff url(img/dossier.jpg) center/cover;border:.5mm solid var(--night);padding:5mm 5.4mm}}
.pistas .walk .k{{font:600 6pt "Chakra Petch";letter-spacing:.18em;color:var(--oxido)}}
.pistas .walk h3{{margin:1mm 0 3mm;font:17pt/.95 "Bebas Neue";color:var(--night)}}
.pistas .walk .q{{font:14pt/1.5 "Special Elite";color:#1d1d1d}}
.pistas .walk .q i{{color:#777;font-style:normal}}
.pistas .walk svg{{position:absolute;right:6mm;bottom:6mm}}
.pistas .cas{{left:12mm;top:142mm;width:90mm;height:58mm;background:linear-gradient(#2a2f35,#14181c);border-radius:3mm}}
.pistas .cas .lab{{position:absolute;left:6mm;right:6mm;top:5mm;height:24mm;background:#f2ead6;border-radius:1.4mm;padding:2mm 3mm}}
.pistas .cas .lab small{{font:600 5.2pt "Chakra Petch";letter-spacing:.2em;color:#888}}
.pistas .cas .lab i{{display:block;border-bottom:.3mm solid #b8b2a2;height:5.2mm}}
.pistas .cas .win{{position:absolute;left:22mm;right:22mm;top:34mm;height:13mm;background:#0b0d10;border-radius:6.5mm;box-shadow:inset 0 0 0 .5mm #555}}
.pistas .cas .win::before,.pistas .cas .win::after{{content:"";position:absolute;top:1.5mm;width:10mm;height:10mm;border-radius:50%;background:radial-gradient(circle,#ddd 0 1.2mm,#3a2a20 1.3mm 4.4mm,#222 4.5mm)}}
.pistas .cas .win::before{{left:2mm}} .pistas .cas .win::after{{right:2mm}}
.pistas .cas .mk{{position:absolute;left:6mm;bottom:2.6mm;font:600 5.4pt "Chakra Petch";letter-spacing:.2em;color:#8b949b}}
.pistas .chapa{{left:12mm;top:212mm;width:40mm;height:40mm;border-radius:50%;background:repeating-linear-gradient(90deg,#c8102e 0 5mm,#f4f1ea 5mm 10mm);box-shadow:inset 0 0 0 1.6mm #8a7550,inset 0 0 4mm rgba(80,40,10,.6)}}
.pistas .chapa::after{{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 30% 30%,rgba(255,255,255,.35),transparent 40%),radial-gradient(circle at 70% 75%,rgba(120,60,20,.45),transparent 30%)}}
.pistas .chapa b{{position:absolute;left:0;right:0;top:14.6mm;text-align:center;font:15pt/1 "Bebas Neue";color:#111;letter-spacing:.08em;z-index:2;text-shadow:0 0 1mm #fff}}
.pistas .chl{{position:absolute;left:56mm;top:222mm;width:46mm;font:9pt/1.3 "Kalam";color:var(--boli)}}
.pistas .trans{{left:110mm;top:142mm;width:88mm;height:110mm;background:#fff url(img/dossier.jpg) center/cover;border:.5mm solid var(--night);padding:5mm 5.4mm}}
.pistas .trans .k{{font:600 6pt "Chakra Petch";letter-spacing:.18em;color:var(--oxido);display:flex;align-items:center;gap:2mm}}
.pistas .trans h3{{margin:1mm 0 3mm;font:17pt/.95 "Bebas Neue";color:var(--night)}}
.pistas .trans .q{{font:11.6pt/1.42 "Special Elite";color:#1d1d1d}}
.pistas .trans .f{{position:absolute;left:5.4mm;right:5.4mm;bottom:4mm;font:600 5.6pt "Chakra Petch";letter-spacing:.12em;color:var(--suave);border-top:.3mm solid #aaa;padding-top:1.4mm}}
</style>
<div class="cut pda"><div class="mk"><span>IBAIZABAL-BURDIN · PDA MANT.</span><span>BAT ▮▯▯</span></div>
<div class="lcd"><div class="h"><span>NOTAS · 1/1</span><span>ID: ▒▒▒▒</span></div>
«El código de Sugaar muestra picos de entropía no calculados. No es una falla del firmware; los procesadores están soñando juntos en la misma frecuencia».</div>
<div class="bt"><span></span><span></span><span></span></div></div>
<div class="cut walk"><svg width="13mm" height="22mm" viewBox="0 0 26 44"><rect x="4" y="10" width="18" height="32" rx="3" fill="none" stroke="#1A1F26" stroke-width="1.6"/><path d="M8,10 V1" stroke="#1A1F26" stroke-width="1.6"/><path d="M8,18 H18 M8,22 H18 M8,26 H18" stroke="#1A1F26" stroke-width="1"/></svg>
<div class="k">TRANSCRIPCIÓN · WALKIE-TALKIE</div><h3>PUESTO DE CONTROL<br>SUMERGIDO</h3>
<div class="q"><i>[estática]</i> «Aita… Ama… no podemos volver a vuestras manos; nuestros cuerpos pertenecen al acero. Pero si nos dais refugio, construiremos un hogar donde el humo no entre jamás». <i>[la señal muere]</i></div></div>
<div class="cut cas"><div class="lab"><small>MICROCINTA · LA ETIQUETA DE 2084</small><i></i><i></i><i></i></div><div class="win"></div><div class="mk">MC-60 · CROMO · TASCA ZULO</div></div>
<div class="cut chapa"><b>1984</b></div>
<div class="chl">Chapa oxidada de 1984 (o el objeto que dejara la cuadrilla de La Lotería Azul).</div>
<div class="cut trans"><div class="k">{lauburu(5, "#B84A1E")} LA CINTA DE ANE · TRANSCRIPCIÓN</div><h3>LA VOZ ROTA DE<br>ANE GARATE</h3>
<div class="q">«Dentro de la máquina hay una puerta. Analógica, de cobre y baquelita, con el emblema de Euskal-Astra. La pusieron los colonos, mucho antes que Orekak. Nadie la cerró porque nadie creyó que sirviera para nada. Por ahí se puede hablar con los que duermen».</div>
<div class="f">CAJA TRAS EL MOSTRADOR · TASCA ZULO · 2084</div></div>
{dirnote(11, "Pistas: PDA · walkie · la cinta de Ane", "PDA: Sesión 2 · walkie: Sesión 3 · cinta: Sesiones 3–4, si van al Zulo con la llave")}
</section>'''
