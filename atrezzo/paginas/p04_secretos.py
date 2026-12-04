from common import dirnote, espiral

# Fuente: chapters/08_arquetipos.tex (pregenerados)
PJ = [
 ("josune", "Josune Garate", "La Fundidora", "TU GANCHO",
  "Tu madre, Miren, murió el invierno pasado. Te dejó una llave vieja de la Tasca Zulo «por si un día dejas de creerles».",
  "Ane, 7 años. «Firmé porque Ane se pasaba las noches tosiendo hierro. La última noche me pidió que le dejara la luz encendida».",
  "Un zapato rojo, el izquierdo. El derecho se lo llevó Ane.", "jaqueo sensorial: golpeas el metal con los nudillos."),
 ("andoni", "Andoni Larrea", "El Técnico de Mantenimiento", "TU SECRETO",
  "Instalaste los repetidores del Velo en tu propio barracón a cambio de una prima.",
  "Mikel, 9 años. «Firmé el día que me preguntó si en la Cúpula se veían las estrellas. Aquí abajo no ha visto ninguna».",
  "Un clip doblado con forma de linterna que Mikel te hizo para el turno de noche.", "zumbido tinnitus: hablas con las máquinas en voz baja."),
 ("edurne", "Edurne Ibarra", "La Delegada Sindical", "TU SECRETO",
  "Negociaste los términos del pacto en una sala de la Cúpula, frente a Itziar Kessler. Te dieron la mano.",
  "Ekaitz y Haizea, 4 años. «Firmé la primera, delante de todos, para que los demás firmaran. Los niños se estaban muriendo de hambre en la Huelga».",
  "Un dibujo de dos gigantes cogidos de la mano.", "dolor fantasma: te frotas la nuca cuando mientes."),
 ("gaizka", "Gaizka Uribe", "El Rebotado", "TU SECRETO",
  "Calibrabas los servidores de ADUR-OS. Una vez viste la palabra «Cosecha» en un registro y no preguntaste.",
  "Irati, 11 años. Se la llevaron cuando caíste de la Cúpula; firmaste después solo para verla en el Velo.",
  "Tu antigua tarjeta de acceso a la Cúpula, ya desactivada.", "laguna amnésica: ya no recuerdas la cara de Irati, solo su voz."),
 ("nekane", "Nekane Olabarria", "La Médica", "TU SECRETO",
  "Fuiste Sorgin. Viste tanques de «sueño terapéutico» y te dijeron que eran para niños enfermos.",
  "Iker, 12 años. «Firmé porque yo misma acompañé a los primeros niños al ascensor. ¿Cómo iba a decirles a sus madres que no era seguro?»",
  "Tu pase sanitario de la División Sorgin, con la foto rayada.", "jaqueo sensorial: tarareas nanas cuando la estática te nubla la vista."),
]

def html():
    cards = ""
    for i, (k, n, sub, kind, sec, lazo, obj, cic) in enumerate(PJ):
        x = 13 + (i % 2) * 96; y = 12 + (i // 2) * 91
        cards += f'''<div class="cut sc" style="left:{x}mm;top:{y}mm">
<div class="hd"><span>{kind}</span><span>SOLO LO SABE TU PERSONAJE</span></div>
<div class="bd"><div class="ret" style="background-image:url(img/retrato_{k}.jpg)"></div>
<div class="nm">{n}</div><div class="sb">{sub} · Zócalos, 2102</div></div>
<div class="tx">{sec}</div>
<div class="lz"><b>TU LAZO</b> {lazo}</div>
<div class="ob"><b>OBJETO</b> {obj}</div>
<div class="gr">Cicatriz del Velo: {cic}</div>
<div class="ft">TÚ DECIDES CUÁNDO REVELARLO</div></div>'''
    llave = f'''<div class="cut llave" style="left:{13+96}mm;top:{12+2*91}mm">
<svg width="88mm" height="84mm" viewBox="0 0 88 84">
 <circle cx="20" cy="26" r="11" fill="none" stroke="#6d5a3a" stroke-width="3.4"/><circle cx="20" cy="26" r="4.2" fill="none" stroke="#6d5a3a" stroke-width="1.6"/>
 <rect x="30" y="23.6" width="44" height="4.8" rx="1.2" fill="#8a7550" stroke="#4d3f27" stroke-width=".5"/>
 <path d="M62,28.4 v7 h3 v-4 h3 v6 h3 v-9" fill="#8a7550" stroke="#4d3f27" stroke-width=".5"/>
 <path d="M8.6,22 A11,11 0 0,1 18,15.2" stroke="#c9b48a" stroke-width="1" fill="none"/>
 <path d="M20,37 C22,44 30,46 34,50" stroke="#555" stroke-width=".7" fill="none"/>
 <g transform="translate(30,48) rotate(-6)"><rect width="46" height="26" rx="2.4" fill="#efe6cf" stroke="#9b8a63" stroke-width=".5"/>
 <circle cx="5" cy="13" r="2" fill="#fff" stroke="#9b8a63" stroke-width=".4"/>
 <text x="26" y="10" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="7.2" fill="#2d2a7a">ZULO</text>
 <text x="26" y="16.4" text-anchor="middle" font-family="Kalam" font-size="4" fill="#2d2a7a">trastienda · detrás</text>
 <text x="26" y="21" text-anchor="middle" font-family="Kalam" font-size="4" fill="#2d2a7a">del mostrador</text></g>
</svg>
<div class="n">«Por si un día dejas de creerles.» — Ama</div>
<div class="nota">LLAVE DE LA TASCA ZULO · JOSUNE GARATE</div></div>'''
    return f'''
<section class="page secretos">
<style>
.secretos .sc{{width:88mm;height:84mm;background:#fff url(img/dossier.jpg) center/cover;border:.5mm solid var(--night);overflow:hidden}}
.secretos .hd{{background:var(--night);color:var(--oro);font:600 7.4pt "Chakra Petch";letter-spacing:.14em;padding:1.4mm 3mm;display:flex;justify-content:space-between}}
.secretos .hd span:last-child{{color:#9aa6ad;letter-spacing:.08em}}
.secretos .bd{{position:relative;height:19mm;padding:2.2mm 3mm 0 22mm;border-bottom:.3mm solid #b9c1c4}}
.secretos .ret{{position:absolute;left:3mm;top:1.6mm;width:16mm;height:16mm;border-radius:50%;background:center 16%/cover;border:.6mm solid var(--oro);box-shadow:0 0 0 .4mm var(--night)}}
.secretos .nm{{font:17pt/1 "Bebas Neue";letter-spacing:.02em;color:var(--night)}}
.secretos .sb{{font:600 7.4pt "Chakra Petch";color:var(--oxido);margin-top:.6mm;letter-spacing:.04em}}
.secretos .tx{{font:10.2pt/1.26 "Source Serif 4";padding:2mm 3.2mm 0;color:#14181c;min-height:19mm}}
.secretos .lz,.secretos .ob{{margin:1.2mm 3.2mm 0;font:7.8pt/1.2 "Barlow Semi Condensed";color:var(--suave);border-left:.9mm solid var(--burdin);padding-left:1.8mm}}
.secretos .ob{{border-color:var(--oro)}}
.secretos .lz b,.secretos .ob b{{font:600 6.6pt "Chakra Petch";color:var(--burdin);letter-spacing:.1em;margin-right:.8mm}}
.secretos .ob b{{color:#8a6d1f}}
.secretos .gr{{position:absolute;left:3.2mm;right:3.2mm;bottom:5.6mm;font:8.4pt/1.1 "Kalam";color:var(--boli)}}
.secretos .ft{{position:absolute;left:0;right:0;bottom:0;background:var(--oxido);color:#fff;font:600 6.2pt "Chakra Petch";letter-spacing:.14em;text-align:center;padding:.8mm}}
.secretos .llave{{width:88mm;height:84mm;background:#f6f3ea}}
.secretos .llave svg{{position:absolute;left:0;top:0}}
.secretos .llave .n{{position:absolute;left:6mm;right:6mm;top:8mm;text-align:right;font:10.5pt "Kalam";color:#2d2a7a;transform:rotate(-2deg)}}
.secretos .llave .nota{{position:absolute;left:0;right:0;bottom:2mm;text-align:center;font:600 5.6pt "Chakra Petch";letter-spacing:.14em;color:#a5a196}}
</style>
{cards}{llave}
{dirnote(4, "Tarjetas de secreto + llave del Zulo", "Antes de la Sesión 1 · en privado · la llave, a Josune")}
</section>'''
