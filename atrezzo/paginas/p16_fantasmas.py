from common import dirnote

VOCES = [
    ("ANE GARATE", "Lazo de Josune · 7 años"),
    ("MIKEL LARREA", "Lazo de Andoni · 9 años"),
    ("EKAITZ Y HAIZEA", "Lazo de Edurne · 4 años"),
    ("IRATI URIBE", "Lazo de Gaizka · 11 años"),
    ("IKER OLABARRIA", "Lazo de Nekane · 12 años"),
    ("OTRA VOZ", "un patrón que Sugaar improvisa"),
]

FRASES = [
    "Aita, ¿has traído mi zapato rojo? El otro lo tengo yo.",
    "Cántame la de los gigantes. La de Gargantúa. No, esa no, la otra.",
    "Aquí siempre es por la mañana. ¿Por qué ya no venís a la ventana?",
    "Tú no eres mi ama. Pero hueles como ella. A hierro.",
    "El dragón está mirando. Callad. Callad todos.",
    "La rueda roja. No, la azul. Somos muchos y no nos ponemos de acuerdo.",
    "Ane dice que hay una puerta vieja. Que se lo contó su amona.",
    "Estamos muy cansados. Pero no queremos dejar de soñar.",
]

def html():
    out = ""
    out += '''<div class="cut regla" style="left:12mm;top:12mm">
<small>MOVIMIENTO DEL DIRECTOR · VELO ROTO</small>
<div class="tit">MENSAJE FANTASMA</div>
<p>Sugaar se cuela por el implante (tras un fallo, o cuando un PJ con 3 o más de Zama se queda solo). El PJ oye a su hijo pedirle ayuda, llorar o reprocharle algo. <b>No hay tirada.</b> El jugador elige:</p>
<ul>
<li><b>Obedecer a la voz.</b> Su personaje hace lo que la voz pide (se detiene, cambia de camino, se delata) y lo interpreta.</li>
<li><b>Resistir.</b> Marca 1 de Zama, o 2 si la voz cuenta algo que solo su Lazo podría saber.</li>
</ul>
</div>'''
    out += '''<div class="cut regla mari" style="left:110mm;top:12mm">
<small>HABLAR CON MARI · CUESTA 1 DE ZAMA</small>
<div class="tit">MANIPULAR / CONECTAR</div>
<p>Mari solo llega por un Velo roto, una radio analógica o un monitor CRT. Quien escucha marca siempre 1 de Zama.</p>
<ul>
<li><b>10+.</b> Responde a una pregunta con claridad, aunque sea a su manera.</li>
<li><b>7–9.</b> Responde, pero mezcla recuerdos, se equivoca o pide algo a cambio.</li>
<li><b>6 o menos.</b> Sugaar detecta el canal: avanza el reloj de la Cacería y el PJ recibe un Mensaje Fantasma.</li>
</ul>
</div>'''
    for i, (nom, sub) in enumerate(VOCES):
        x, y = (12 + (i % 2) * 98, 90 + (i // 2) * 28)
        out += f'''<div class="cut voz" style="left:{x}mm;top:{y}mm">
<small>INYECCIÓN · ESCRIBE LO QUE DICE LA VOZ</small>
<b>{"OTRA VOZ" if nom=="OTRA VOZ" else "LA VOZ DE "+nom}</b>
<span>{sub}</span>
<i></i>
<em>obedecer · o resistir (1 Zama / 2 si solo el Lazo lo sabría)</em>
</div>'''
    for i, fr in enumerate(FRASES):
        x, y = (12 + (i % 4) * 48, 184 + (i // 4) * 35)
        out += f'''<div class="cut fra" style="left:{x}mm;top:{y}mm">
<small>MARI · FRASE {i+1} / 8</small>
<p>«{fr}»</p>
</div>'''
    return f'''
<section class="page fantas">
<style>
.fantas .regla{{width:88mm;height:68mm;background:#0E1319;color:#dfe7ea;padding:3mm 4mm;box-sizing:border-box;border-radius:1.6mm}}
.fantas .regla small{{display:block;font:600 5.6pt "Chakra Petch";letter-spacing:.16em;color:#00D4F0}}
.fantas .regla .tit{{display:block;font:18pt/.9 "Bebas Neue";letter-spacing:.04em;color:#fff;margin:.6mm 0 1.4mm}}
.fantas .regla p{{margin:0 0 1.6mm;font:8pt/1.28 "Barlow Semi Condensed"}}
.fantas .regla ul{{margin:0;padding-left:3.6mm;font:8pt/1.28 "Barlow Semi Condensed"}}
.fantas .regla li{{margin:0 0 .8mm}}
.fantas .regla.mari{{background:#062028}}
.fantas .regla.mari small{{color:#9fe8f5}}
.fantas .regla.mari .tit{{color:#00D4F0}}
.fantas .voz{{width:92mm;height:24mm;background:#fff;border:.45mm solid var(--night);border-left:3.2mm solid var(--magenta);padding:1.4mm 3mm 1.4mm 3.4mm;box-sizing:border-box}}
.fantas .voz small{{display:block;font:600 5.2pt "Chakra Petch";letter-spacing:.16em;color:var(--magosc)}}
.fantas .voz b{{display:block;font:13pt/.9 "Bebas Neue";letter-spacing:.04em}}
.fantas .voz span{{display:block;font:7pt/1 "Barlow Semi Condensed";color:var(--suave)}}
.fantas .voz i{{display:block;border-bottom:.3mm solid #b9c1c4;height:5.2mm;font-style:normal}}
.fantas .voz em{{display:block;margin-top:.6mm;font:600 5.4pt "Chakra Petch";letter-spacing:.08em;color:var(--suave);font-style:normal}}
.fantas .fra{{width:45mm;height:32mm;background:linear-gradient(180deg,#062028,#0E1319);color:#dfe7ea;padding:2mm 2.6mm;box-sizing:border-box;border-radius:1.2mm}}
.fantas .fra small{{display:block;font:600 5.2pt "Chakra Petch";letter-spacing:.14em;color:#00D4F0}}
.fantas .fra p{{margin:1.2mm 0 0;font:italic 8.2pt/1.22 "Source Serif 4";color:#fff}}
.fantas .hd{{position:absolute;left:12mm;font:600 6.4pt "Chakra Petch";letter-spacing:.2em;color:var(--suave)}}
</style>
<div class="hd" style="top:81.6mm">VOCES PARA INYECTAR · UNA POR LAZO, MÁS UN COMODÍN</div>
<div class="hd" style="top:172.5mm">FRASES DE MARI · ENTREGA UNA CUANDO HABLE (O LÉELA TÚ)</div>
{out}
<div class="lbl" style="left:12mm;top:256mm;width:186mm;line-height:1.5">Las dos reglas quedan a la vista cuando el Velo se rompe. Escribe en la tarjeta de la voz lo que oye el PJ (algo que solo su Lazo sabría encarece la resistencia). Las frases de Mari son las del capítulo de IAs; no inventes contradicciones.</div>
{dirnote(16, "Mensajes Fantasma y frases de Mari", "Cuando el Velo se rompe · inyecta una voz como movimiento; una frase al hablar con Mari")}
</section>'''
