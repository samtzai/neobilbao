import math
from common import dirnote

COND = [("ATURDIDO", "−1 a pensar con calma (Pacífico, Culpable)"), ("ATEMORIZADO", "−1 a enfrentarte directamente (Enfadado, Manipular)"),
        ("INTOXICADO", "−1 a las tiradas físicas"), ("TEMBLOROSO", "−1 a cualquier tarea de precisión"),
        ("DESARMADO", "Has perdido tu herramienta o arma principal"), ("AISLADO", "Separado del grupo; no puedes recibir Auzolan")]
ENT = [("ÁCIDO", "Corroe ropa, sellos y metal; quien se detiene marca una Herida o pierde equipo", "#4A7C2A"),
       ("OSCURO", "Niebla o apagón: facilita ocultarse y también las emboscadas", "#1A1F26"),
       ("ESTRUENDO", "El ruido de la maquinaria tapa pasos y gritos, y corta las radios", "#D97706"),
       ("ALTA TEMPERATURA", "El calor agota: cada escena aquí cuesta 1 de Zama", "#B84A1E"),
       ("VIGILADO", "Cámaras, Auditores o sensores del Velo activos", "#FF2D78"),
       ("INESTABLE", "Pasarelas o estructuras a punto de ceder", "#C49E35"),
       ("ELECTRIFICADO", "Cables pelados o fugas de plasma; tocar sin protección es una Herida Brutal", "#0A84FF"),
       ("VIGILADO", "Cámaras, Auditores o sensores del Velo activos", "#FF2D78"),
       ("OSCURO", "Niebla o apagón: facilita ocultarse y también las emboscadas", "#1A1F26")]

def cadena(size=30):
    g = ""
    for k in range(10):
        a = k * 2 * math.pi / 10
        x, y = 50 + 38 * math.cos(a), 50 + 38 * math.sin(a)
        g += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="5.4" transform="rotate({math.degrees(a)+90:.0f} {x:.1f} {y:.1f})" fill="none" stroke="#fff" stroke-width="2.6"/>'
    return f'<svg width="{size}mm" height="{size}mm" viewBox="0 0 100 100" style="position:absolute;left:0;top:0">{g}</svg>'

def html():
    out = ""
    for i in range(5):
        out += f'<div class="cut auz" style="left:{14+i*38}mm;top:16mm">{cadena()}<div class="tx"><b>AUZOLAN</b><span>cable +1 · recurso<br>cubrir</span></div></div>'
    for i in range(12):
        n, d = COND[i % 6]
        out += f'<div class="cut cond" style="left:{14+(i%4)*47}mm;top:{66+(i//4)*26}mm"><b>{n}</b><span>{d}</span></div>'
    for i, (n, d, c) in enumerate(ENT):
        out += f'<div class="cut ent" style="left:{14+(i%3)*61}mm;top:{158+(i//3)*30}mm;border-left-color:{c}"><b>{n}</b><span>{d}</span></div>'
    return f'''
<section class="page fichas">
<style>
.fichas .auz{{width:30mm;height:30mm;border-radius:50%;background:radial-gradient(circle,#1d6f8a,#0E1319 72%);overflow:visible}}
.fichas .auz .tx{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center}}
.fichas .auz b{{font:11pt/1 "Bebas Neue";letter-spacing:.08em;color:#9fe8f5}}
.fichas .auz span{{font:600 4.6pt/1.2 "Chakra Petch";letter-spacing:.04em;margin-top:.6mm}}
.fichas .cond{{width:42mm;height:20mm;background:#fff;border:.5mm solid var(--night);border-top:3.2mm solid var(--night);padding:1.2mm 2mm;box-sizing:border-box}}
.fichas .cond b{{display:block;font:12pt/1 "Bebas Neue";letter-spacing:.06em;color:var(--magosc)}}
.fichas .cond span{{display:block;font:7.2pt/1.12 "Barlow Semi Condensed"}}
.fichas .ent{{width:56mm;height:24mm;background:linear-gradient(rgba(255,255,255,.6),rgba(255,255,255,.6)),url(img/mugre.jpg) center/cover;border:.4mm solid var(--night);border-left:4mm solid;padding:1.6mm 2.4mm;box-sizing:border-box}}
.fichas .ent b{{display:block;font:13pt/1 "Bebas Neue";letter-spacing:.06em}}
.fichas .ent span{{display:block;font:7.6pt/1.15 "Barlow Semi Condensed"}}
.fichas .hd{{position:absolute;left:14mm;font:600 6.6pt "Chakra Petch";letter-spacing:.22em;color:var(--suave)}}
</style>
<div class="hd" style="top:9mm">AUZOLAN · 1 POR JUGADOR Y SESIÓN · CABLE (+1), RECURSO DE BARRIO O CUBRIR</div>
<div class="hd" style="top:58mm">CONDICIONES · DOS DE CADA · SE COLOCAN SOBRE LA FICHA DEL PERSONAJE</div>
<div class="hd" style="top:150mm">ETIQUETAS DE ENTORNO · SE COLOCAN EN EL CENTRO DE LA MESA</div>
{out}
<div class="lbl" style="left:14mm;top:252mm;width:182mm;line-height:1.5">Listas cerradas del manual NeoBilbao: 6 condiciones y 7 etiquetas de entorno (dos copias extra de Vigilado y Oscuro, las más frecuentes en los Zócalos). Mejor en cartulina.</div>
{dirnote(15, "Fichas: Auzolan, condiciones y entorno", "Desde la primera escena · reparte los Auzolan al empezar cada sesión")}
</section>'''
