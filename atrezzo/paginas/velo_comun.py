NINOS = [  # (clave imagen, nombre en el Velo, edad, progenitor)
 ("ane", "ANE GARATE", "7 AÑOS", "Josune Garate"),
 ("mikel", "MIKEL LARREA", "9 AÑOS", "Andoni Larrea"),
 ("gemelos", "EKAITZ Y HAIZEA IBARRA", "4 AÑOS", "Edurne Ibarra"),
 ("irati", "IRATI URIBE", "11 AÑOS", "Gaizka Uribe"),
 ("iker", "IKER OLABARRIA", "12 AÑOS", "Nekane Olabarria"),
]
POS = [(13, 12), (109, 12), (13, 103), (109, 103), (13, 194), (109, 194)]

CSS = """
.velo .vc{width:88mm;height:84mm;background:#06121a;border-radius:2.4mm;overflow:hidden;color:#bff6ff}
.velo .vc .img{position:absolute;left:0;top:0;width:100%;height:58mm;background:center/cover}
.velo .vc .scan{position:absolute;left:0;top:0;width:100%;height:58mm;background:repeating-linear-gradient(0deg,rgba(0,212,240,.10) 0 .35mm,transparent .35mm 1mm),linear-gradient(180deg,rgba(0,212,240,.12),transparent 40%,rgba(6,18,26,.9))}
.velo .vc .hud{position:absolute;left:3mm;right:3mm;top:2.4mm;display:flex;justify-content:space-between;font:600 5.8pt "Chakra Petch";letter-spacing:.16em;color:#bff6ff;text-shadow:0 0 1mm #00D4F0}
.velo .vc .rec{color:#FF5A7A}
.velo .vc .nm{position:absolute;left:3.4mm;top:47mm;font:14pt/1 "Bebas Neue";letter-spacing:.05em;color:#fff;text-shadow:0 0 1.4mm #00D4F0}
.velo .vc .nm small{font:600 6pt "Chakra Petch";letter-spacing:.16em;color:#9fe8f5;margin-left:1.6mm}
.velo .vc .pie{position:absolute;left:0;right:0;top:58mm;bottom:0;background:#eaf8fb;color:#0E1319;padding:2mm 3.4mm}
.velo .vc .pie .m{display:flex;gap:2.4mm;font:600 5.8pt "Chakra Petch";letter-spacing:.1em;color:#0090A8}
.velo .vc .pie .l{font:600 5.6pt "Chakra Petch";letter-spacing:.14em;color:#4B5358;margin-top:2mm}
.velo .vc .pie i{display:block;border-bottom:.3mm solid #9fb3bb;height:4.6mm}
"""
