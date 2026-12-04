from common import dirnote, logo_orekak, espiral, barcode, zigzag

def tk(x, y, w, h, body, cls=""):
    return (f'<div class="cut noclip" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm">'
            f'<div class="ticket {cls}" style="clip-path:{zigzag(teeth=int(w/2.6))}">{body}</div></div>')

def html():
    fichaje = f'''<div class="c big">ARCO BIOMÉTRICO 12</div><div class="c">Ibaizabal-Burdin · Sector 4<br>Zócalos Industriales</div><hr>
<div class="row"><span>LANGILE</span><span>IB-04-·····</span></div><div class="row"><span>ENTRADA</span><span>05:58:41</span></div>
<div class="row"><span>TURNO</span><span>16 h</span></div><hr>
<div class="row"><span>VELO</span><span>ENLACE OK</span></div><div class="row"><span>DOPAMINA</span><span>ADMINISTRADA</span></div>
<div class="row"><span>MENSAJE FAMILIAR</span><span>ENTREGADO</span></div><hr>
<div class="c">{espiral(8)}</div><div class="c sm">Sugaar cuida de vosotros.<br>Que tengas un buen turno.</div>'''
    nomina = f'''<div class="c">{logo_orekak(8)}</div><div class="c big">NÓMINA DE TURNO</div><div class="c">Ibaizabal-Burdin · Ría de Acero</div><hr>
<div class="row"><span>PUESTO</span><span>COLADA CONTINUA</span></div><div class="row"><span>NAVE</span><span>CENTRAL · S4</span></div><hr>
<div class="row"><span>COLADA DEL TURNO</span><span>2,4 t</span></div><div class="row"><span>CUOTA ASIGNADA</span><span>2,6 t</span></div><hr>
<div class="row"><span>JORNAL BRUTO</span><span>  41,00</span></div>
<div class="row"><span>ESTANCIA INTERNADO</span><span>- 22,00</span></div>
<div class="row"><span>CRÉDITOS RESPIRACIÓN</span><span>- 14,50</span></div>
<div class="row"><span>MANTENIMIENTO VELO</span><span>-  3,00</span></div>
<div class="row"><span>RACIÓN COMEDOR</span><span>-  1,50</span></div><hr>
<div class="row b"><span>NETO CR</span><span>0,00</span></div><hr>
<div class="sm">Etxearen Zina, art. 3: la estancia de los menores se sufraga con la cuota de trabajo del firmante.</div>
<div class="c" style="margin-top:1.6mm">{barcode("NOMINA-S4-2102", 40, 8)}</div>'''
    aire = f'''<div class="c big">CRÉDITOS DE RESPIRACIÓN</div><div class="c">Orekak-Corp · Aire</div><hr>
<div class="row"><span>RESPIRADOR</span><span>FILTRO F-12</span></div><div class="row"><span>CUPO DIARIO</span><span>16 h + 8 h</span></div><hr>
<div class="row"><span>CONSUMO</span><span>14,50</span></div><div class="row"><span>DEUDA ANTERIOR</span><span>318,20</span></div><hr>
<div class="row b"><span>DEUDA CR</span><span>332,70</span></div>
<div class="inv">RESPIRAR ES UN SERVICIO</div>
<div class="sm">El impago reduce el caudal del filtro. Cuota de aire garantizada mientras se cumpla la cuota de trabajo.</div>'''
    aviso = f'''<div class="c big">AVISO DE CUOTA</div><div class="c">Basajaun · capataz de nave</div><hr>
<div class="row"><span>NAVE</span><span>CENTRAL · S4</span></div><div class="row"><span>RITMO DE VERTIDO</span><span>-8 %</span></div><hr>
<div class="inv">CUOTA NO ALCANZADA</div>
<div class="c">Se anotará en el<br>EXPEDIENTE FAMILIAR.</div><hr>
<div class="c sm">Aumente el ritmo del crisol.<br>Sus hijos cuentan con usted.</div>'''
    comedor = f'''<div class="c big">COMEDOR · SECTOR 4</div><hr>
<div class="row"><span>1 RACIÓN PROTEICA</span><span>1,00</span></div><div class="row"><span>1 AGUA FILTRADA</span><span>0,50</span></div><hr>
<div class="row b"><span>TOTAL CR</span><span>1,50</span></div>
<div class="c sm">Descontado de la nómina.<br>Siguiente turno: 22:00</div>'''
    puente = f'''<div class="c big">PUENTE TRANSBORDADOR</div><div class="c">Paso de turno · barquilla 3</div><hr>
<div class="row"><span>ORIGEN</span><span>BARRACONES</span></div><div class="row"><span>DESTINO</span><span>SECTOR 4</span></div><hr>
<div class="c">{barcode("PT-B3-0558", 40, 7, "#222", False)}</div>'''
    velo = f'''<div class="c big">REVISIÓN DEL VELO</div><div class="c">Mantenimiento de implantes · S4</div><hr>
<div class="row"><span>NODO</span><span>N-04-····</span></div><div class="row"><span>ESTADO</span><span>VERDE</span></div>
<div class="row"><span>LATENCIA</span><span>0,4 ms</span></div><hr>
<div class="inv">NO MANIPULAR EL IMPLANTE</div>
<div class="c sm">Cualquier daño se descuenta de la nómina<br>y se anota en el expediente familiar.</div>'''
    return f'''
<section class="page tickets">
<style>
.tickets .noclip{{overflow:visible!important}}
.tickets .ticket{{position:absolute;inset:0;font-size:8.2pt;line-height:1.32}}
.tickets .ticket .big{{font:600 10.6pt "Chakra Petch";letter-spacing:.06em;margin:.6mm 0}}
.tickets .ticket .b{{font-weight:bold;font-size:9.6pt}}
.tickets .ticket .sm{{font-size:6.8pt;line-height:1.3;color:#444}}
.tickets .parte{{left:12mm;top:206mm;width:186mm;height:54mm;background:#fbfbf7;border:.4mm solid #333;padding:3mm 4mm;font:8.4pt/1.3 "IBM Plex Mono";color:#222}}
.tickets .parte .h{{display:flex;justify-content:space-between;font-weight:bold;border-bottom:.3mm solid #333;padding-bottom:1.4mm}}
.tickets .parte .g{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2.4mm 4mm;margin-top:2.4mm}}
.tickets .parte .g b{{display:block;font:600 5.8pt "Chakra Petch";letter-spacing:.14em;color:#666}}
.tickets .parte .g i{{display:block;border-bottom:.3mm solid #999;height:4.6mm}}
.tickets .parte .err{{background:#222;color:#fff;padding:0 1.4mm}}
.tickets .parte .f{{margin-top:3mm;font-size:7.6pt;color:#444;border-top:.3mm dashed #777;padding-top:1.6mm}}
.tickets .ticket .inv{{background:#222;color:#fff;text-align:center;padding:.8mm;font-size:7.8pt;margin:1mm 0}}
</style>
<div class="lbl" style="left:12mm;top:4mm">TICKETS TÉRMICOS · ZÓCALOS INDUSTRIALES · 2102</div>
{tk(12, 13, 58, 72, fichaje)}
{tk(12, 93, 58, 46, comedor)}
{tk(12, 147, 58, 50, puente)}
{tk(76, 13, 58, 112, nomina)}
{tk(76, 133, 58, 64, velo)}
{tk(140, 13, 58, 78, aire)}
{tk(140, 99, 58, 70, aviso)}
<div class="cut parte"><div class="h"><span>IBAIZABAL-BURDIN · PARTE DE INCIDENCIA AUTOMÁTICO</span><span>Nº S4-2102-0091</span></div>
<div class="g"><div><b>NAVE</b>Central de vaciado · Sector 4</div><div><b>ELEMENTO</b>Conducto principal de refrigeración</div><div><b>CAUSA</b>Sobrecarga · falta de mantenimiento</div>
<div><b>EFECTO</b>Deflagración de plasma + descarga electromagnética</div><div><b>IMPLANTES AFECTADOS</b><i></i></div><div><b>ESTADO DEL VELO</b><span class="err">ERROR · SIN SEÑAL</span></div></div>
<div class="f">Producción: el turno continúa. Los operarios con luz de error en el implante deben presentarse al capataz (Basajaun) de inmediato.</div></div>
<div class="lbl" style="left:12mm;top:268mm;width:186mm;line-height:1.5;letter-spacing:.06em;font-weight:500">Tickets: Sesión 1, rutina en los hornos (fichaje al cruzar el arco, nómina al acabar, aviso si fallan la cuota). Parte de incidencia: justo después de la deflagración de plasma.</div>
{dirnote(8, "Tickets térmicos de 2102", "Sesión 1 · tickets en la rutina de los hornos · parte tras la deflagración")}
</section>'''
