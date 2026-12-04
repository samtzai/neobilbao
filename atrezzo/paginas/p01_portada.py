from common import dirnote, lauburu

FILAS = [
 ("02", "Etxearen Zina: el juramento (copia del firmante) + talón del implante", "Al inicio, <b>en privado</b>, a cada jugador: lo firma su personaje. El talón del Velo se queda con el juramento o se recorta para el PJ.", "Inicio"),
 ("03", "Cartel «Sugaar cuida de vosotros» (Itziar Kessler)", "Ambiente desde el inicio: pegado en los Zócalos o en el comedor de la fundición. Es la versión oficial.", "Libre"),
 ("04", "5 tarjetas de secreto + llavero del Zulo", "Antes de empezar, <b>en privado</b>, a cada jugador la suya. El llavero: si lo encuentran detrás del mostrador del Zulo, o con quien herede la llave.", "Secretos"),
 ("05", "5 tarjetas del Velo (holograma del Lazo) + ficha de estado", "Al inicio, mientras el Velo funciona. Cada PJ recibe la de su hijo o hija. La ficha de estado va al centro de la mesa.", "Sesión 1"),
 ("06", "5 tarjetas del Velo roto + ficha SIN SEÑAL", "Cuando el Velo se rompe (Sesión 1): recoge las de la pág. 05 y entrega estas. La ficha SIN SEÑAL sustituye al estado.", "Sesión 1"),
 ("07", "Credenciales: 5 pases de Langile, pase de Cúpula, pase Sorgin, códigos de ascensor", "Pases de Langile: al inicio. El de Cúpula (Gaizka, desactivada): con su jugador. El Sorgin y los códigos: si Nekane los usa, o si los encuentran.", "Inicio · 3–4"),
 ("08", "Tickets térmicos + parte de incidencia de la deflagración", "Tickets: ambiente y arranque (arco, comedor, transbordador, nómina, Velo, respiración, cuota). El parte: cuando investiguen la deflagración.", "Ambiente"),
 ("09", "Corte del cañón de Ur-Bare (Cúpula, Zócalos, Subsector 0)", "Sobre la mesa desde la Sesión 1. Sin revelar qué hay bajo los servidores: solo lo que un Langile puede intuir.", "Libre"),
 ("10", "Pantallas: terminal de borrado + CRT de Mari", "El terminal: cuando accedan a un puesto de control. El CRT de Mari («CORRED»): cuando ella irrumpe en una pantalla.", "Sesión 2–3"),
 ("11", "Pistas: PDA, walkie, microcinta, chapa de 1984 y transcripción de Ane", "PDA: Sesión 2. Walkie: Sesión 3, en el puesto sumergido. Cinta, chapa y transcripción: Sesiones 3–4, si van al Zulo con la llave.", "Sesiones 2–4"),
 ("12", "Manifiesto de Cosecha Pediátrica (Sorgin, envío 41)", "Sesión 3, en el puesto de control sumergido: solo si lo encuentran. No antes.", "Sesión 3"),
 ("13", "Plano Sorgin de la cámara primaria (Puerto del Auzolan)", "Sesión 4, en el terminal de mando: solo si lo buscan. El plano no explica para qué sirve el puerto.", "Sesión 4"),
 ("14", "Relojes: Cacería, Purga, Huelga + 5 fichas de Alegre +1 sintética", "Relojes a la vista desde la Sesión 1. Alegre: una por PJ al empezar; se retiran cuando el Velo se rompe.", "Mesa"),
 ("15", "Fichas: Auzolan, condiciones y etiquetas de entorno", "Siempre a mano. Coloca la condición sobre la ficha de quien la sufre.", "Mesa"),
 ("16", "Mensajes Fantasma y frases de Mari", "Las reglas, a la vista cuando el Velo se rompe. Una voz, cuando inyectes un Mensaje Fantasma. Una frase de Mari, al hablar con ella.", "Mesa · 1+"),
]

def html():
    rows = "".join(f'<tr><td class="n">{n}</td><td class="pz">{p}</td><td>{c}</td><td class="pi">{pi}</td></tr>' for n, p, c, pi in FILAS)
    return f'''
<section class="page portada">
<style>
.portada{{background:#fff url(img/dossier.jpg) center/cover;padding:10mm 12mm 0}}
.portada .top{{display:flex;align-items:center;gap:3mm;font:600 9pt "Chakra Petch";letter-spacing:.2em;color:var(--cyanosc)}}
.portada h1{{font:54pt/.86 "Bebas Neue";margin:1.6mm 0 0;color:var(--night);letter-spacing:.01em}}
.portada h1 span{{color:var(--azul)}}
.portada .sub{{font:italic 11pt "Source Serif 4";margin:1.4mm 0 2.8mm;color:var(--suave)}}
.portada .aviso{{background:var(--night);color:#dfe7ea;padding:2.2mm 4mm;font:9pt/1.3 "Barlow Semi Condensed";border-left:3mm solid var(--magenta);margin-bottom:2.6mm}}
.portada .aviso b{{color:var(--cyan);font:600 9pt "Chakra Petch";letter-spacing:.08em}}
.portada table{{width:100%;border-collapse:collapse;font-size:7.6pt;line-height:1.18}}
.portada th{{background:var(--night);color:var(--cyan);font:600 7.4pt "Chakra Petch";letter-spacing:.12em;text-align:left;padding:1.1mm 1.8mm}}
.portada td{{padding:1mm 1.8mm;border-bottom:.25mm solid #c9d0d3;vertical-align:top}}
.portada tr:nth-child(even) td{{background:rgba(229,241,250,.75)}}
.portada td.n{{font:16pt/1 "Bebas Neue";color:var(--azul);width:9mm;text-align:center}}
.portada td.pz{{font-weight:600;width:58mm}}
.portada td.pi{{font:600 6.6pt "Chakra Petch";letter-spacing:.04em;color:var(--magosc);width:20mm;text-align:center}}
.portada .cols{{display:flex;gap:4mm;margin-top:2.6mm}}
.portada .box{{flex:1;border:.4mm solid var(--night);padding:2mm 2.8mm;font-size:8pt;line-height:1.26;background:rgba(255,255,255,.8)}}
.portada .box h3{{font:600 8.6pt "Chakra Petch";letter-spacing:.12em;margin:0 0 1mm;color:var(--azul)}}
.portada .box ul{{margin:0;padding-left:3.6mm}}
.portada .sello{{position:absolute;right:13mm;top:10mm;width:34mm;height:34mm;border-radius:50%;border:.9mm solid var(--magenta);color:var(--magenta);
  font:600 8pt/1.15 "Chakra Petch";text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(10deg);letter-spacing:.08em;opacity:.9}}
</style>
<div class="sello">{lauburu(7,"#FF2D78",False)}CONFIDENCIAL<br>SOLO DIRECTOR<br>· 2102 ·</div>
<div class="top">SISTEMA ZINA · MATERIAL DE MESA · ETXEAREN ZINA</div>
<h1>ATREZZO<br><span>IMPRIMIBLE</span></h1>
<div class="sub">NeoBilbao 2102 · Zócalos de Ur-Bare — 15 páginas de objetos para imprimir, recortar y repartir</div>
<div class="aviso"><b>CERO SPOILERS DENTRO DE LAS LÍNEAS DE CORTE.</b> Todo lo que va dentro del recuadro (✂) es lo que el personaje tiene en la mano. Lo que debe saber solo el Director (número de pieza, cuándo se entrega) está en el pie de cada página, fuera del corte: al recortar, desaparece. No repartas nada antes de la escena indicada.</div>
<table><tr><th>PÁG.</th><th>PIEZA</th><th>CUÁNDO SE ENTREGA</th><th>MOMENTO</th></tr>{rows}</table>
<div class="cols">
<div class="box"><h3>CÓMO IMPRIMIR</h3><ul>
<li>Al <b>100 %</b> («tamaño real», sin «ajustar a página»). Las páginas 09 y 13 son apaisadas.</li>
<li>Papel de 80–90 g para documentos y tickets; <b>cartulina de 200–250 g</b> para 04, 05, 06, 07, 14, 15 y 16.</li>
<li>El Velo (05–06) y las pantallas CRT (10) gastan tinta: imprímelas en «calidad normal», no en «borrador».</li></ul></div>
<div class="box"><h3>QUIÉN SABE QUÉ</h3><ul>
<li>Cada pregenerado guarda un secreto (04): <b>no obligues</b> a revelarlo.</li>
<li>Las imágenes del Velo (05) son lo que el implante muestra, no la verdad. El manifiesto, el plano y la cinta de Ane solo se entregan si los encuentran.</li>
<li>Sin pregenerados, entrega el cartel (03), el mapa (09) y las piezas de escena.</li></ul></div>
</div>
{dirnote(1, "Portada y guía de entrega", "No se entrega · solo para el Director")}
</section>'''
