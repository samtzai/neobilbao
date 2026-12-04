"""Piezas comunes (SVG y HTML reutilizables) del atrezzo de NeoBilbao."""
import hashlib, math, random

SERIE = "NeoBilbao"  # se sobrescribe en cada repositorio (ver serie.py)
try:
    from serie import SERIE  # noqa: F401
except ImportError:
    pass


def dirnote(num, nombre, cuando):
    """Pie de página para el Director, siempre FUERA de las líneas de corte."""
    return (f'<div class="dirnote"><span><b>ATREZZO {num:02d}</b> · {nombre}</span>'
            f'<span>{cuando}</span><span>{SERIE}</span></div>')


def _rng(seed):
    return random.Random(int(hashlib.md5(str(seed).encode()).hexdigest()[:12], 16))


def barcode(data, w_mm=40, h_mm=10, color="#111", label=True, font="IBM Plex Mono"):
    """Código de barras falso pero verosímil (estilo Code 128), determinista según el texto."""
    r = _rng(data)
    mods = [2, 1, 1, 2, 3, 2]  # inicio
    for ch in data:
        for _ in range(3):
            mods += [r.choice([1, 1, 2, 3]), r.choice([1, 1, 2, 4])]
    mods += [2, 3, 3, 1, 1, 1, 2]  # parada
    total = sum(mods) + 20
    x, bars = 10, []
    for i, m in enumerate(mods):
        if i % 2 == 0:
            bars.append(f'<rect x="{x}" y="0" width="{m}" height="100" fill="{color}"/>')
        x += m
    hh = 100
    txt = ""
    if label:
        hh = 122
        txt = (f'<text x="{total/2}" y="119" text-anchor="middle" font-family="{font}" '
               f'font-size="17" letter-spacing="3" fill="{color}">{data}</text>')
    return (f'<svg class="barcode" width="{w_mm}mm" height="{h_mm}mm" viewBox="0 0 {total} {hh}" '
            f'preserveAspectRatio="none">{"".join(bars)}{txt}</svg>')


def qr(data, size_mm=18, color="#111", bg="#fff", n=25):
    """Matriz tipo QR (no escaneable a propósito): buscadores, líneas de tiempo y datos deterministas."""
    r = _rng(data)
    m = [[None] * n for _ in range(n)]

    def finder(ox, oy):
        for y in range(-1, 8):
            for x in range(-1, 8):
                X, Y = ox + x, oy + y
                if 0 <= X < n and 0 <= Y < n:
                    ring = max(abs(x - 3), abs(y - 3))
                    m[Y][X] = ring in (0, 1, 3) if ring <= 3 else False
    finder(0, 0); finder(n - 7, 0); finder(0, n - 7)
    for i in range(8, n - 8):
        m[6][i] = m[i][6] = (i % 2 == 0)
    for y in range(n - 9, n - 4):
        for x in range(n - 9, n - 4):
            ring = max(abs(x - (n - 7)), abs(y - (n - 7)))
            m[y][x] = ring != 1
    cells = []
    for y in range(n):
        for x in range(n):
            v = m[y][x]
            if v is None:
                v = r.random() < 0.48
            if v:
                cells.append(f'M{x},{y}h1v1h-1z')
    return (f'<svg class="qr" width="{size_mm}mm" height="{size_mm}mm" viewBox="-1.5 -1.5 {n+3} {n+3}" shape-rendering="crispEdges">'
            f'<rect x="-1.5" y="-1.5" width="{n+3}" height="{n+3}" fill="{bg}"/>'
            f'<path d="{"".join(cells)}" fill="{color}"/></svg>')


def arc(cx, cy, r1, r2, a0, a1):
    p = lambda r, a: (cx + r * math.sin(a), cy - r * math.cos(a))
    x0, y0 = p(r2, a0); x1, y1 = p(r2, a1); x2, y2 = p(r1, a1); x3, y3 = p(r1, a0)
    large = 1 if (a1 - a0) > math.pi else 0
    return (f"M{x0:.2f},{y0:.2f} A{r2},{r2} 0 {large},1 {x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} "
            f"A{r1},{r1} 0 {large},0 {x3:.2f},{y3:.2f} Z")


def wrap(t, n):
    out, line = [], ""
    for w in t.split():
        if len(line) + len(w) + 1 > n and line:
            out.append(line); line = w
        else:
            line = (line + " " + w).strip()
    return out + [line]


def reloj(segs, size_mm=92, ink="#0E1319", fills=None, centro="", sub="", font="Bebas Neue", wrapn=11, fs=19):
    """Reloj de progreso: segmentos en blanco (se marcan a lápiz) con número y rótulo."""
    n = len(segs)
    fills = fills or ["#fff"] * n
    g = ""
    gap = math.radians(2.2 if n <= 4 else 1.8)
    for i, lab in enumerate(segs):
        a0, a1 = 2 * math.pi * i / n + gap, 2 * math.pi * (i + 1) / n - gap
        g += f'<path d="{arc(120,120,46,112,a0,a1)}" fill="{fills[i]}" stroke="{ink}" stroke-width="2.4"/>'
        am = (a0 + a1) / 2
        cx, cy = 120 + 80 * math.sin(am), 120 - 80 * math.cos(am)
        lines = wrap(lab.upper(), wrapn) if lab else []
        y0 = cy - 4 - (len(lines) - 1) * fs * 0.5
        g += (f'<text x="{cx:.1f}" y="{y0-12:.1f}" text-anchor="middle" font-family="{font}" font-size="26" '
              f'fill="{ink}" opacity=".9">{i+1}</text>')
        for k, l in enumerate(lines):
            g += (f'<text x="{cx:.1f}" y="{y0 + 10 + k*fs*0.92:.1f}" text-anchor="middle" font-family="Barlow Semi Condensed" '
                  f'font-weight="600" font-size="{fs*0.62:.1f}" fill="{ink}">{l}</text>')
    g += f'<circle cx="120" cy="120" r="44" fill="{ink}"/>'
    if centro:
        g += (f'<text x="120" y="{126 if not sub else 120}" text-anchor="middle" font-family="{font}" font-size="30" '
              f'fill="#fff" letter-spacing="1">{centro}</text>')
    if sub:
        g += (f'<text x="120" y="142" text-anchor="middle" font-family="Share Tech Mono" font-size="{12 if len(sub) <= 9 else 9.6}" '
              f'fill="#9fe8f5">{sub}</text>')
    return f'<svg width="{size_mm}mm" height="{size_mm}mm" viewBox="0 0 240 240">{g}</svg>'


def zigzag(w=100, h=100, teeth=26, depth=1.6, top=True, bottom=True):
    """clip-path con borde de ticket arrancado (en porcentajes)."""
    pts = []
    if top:
        for i in range(teeth + 1):
            pts.append((i * 100 / teeth, 0 if i % 2 == 0 else depth))
    else:
        pts += [(0, 0), (100, 0)]
    if bottom:
        for i in range(teeth, -1, -1):
            pts.append((i * 100 / teeth, 100 if i % 2 == 0 else 100 - depth))
    else:
        pts += [(100, 100), (0, 100)]
    return "polygon(" + ",".join(f"{x:.2f}% {y:.2f}%" for x, y in pts) + ")"


# ---------------------------------------------------------------- emblemas

def logo_orekak(size_mm=12, color="#0E1319", accent="#00D4F0"):
    """Emblema de Orekak-Corp: anillo con ranura y hexágono interior."""
    hexa = " ".join(f"{50+20*math.cos(math.radians(60*k+30)):.1f},{50+20*math.sin(math.radians(60*k+30)):.1f}" for k in range(6))
    return (f'<svg width="{size_mm}mm" height="{size_mm}mm" viewBox="0 0 100 100">'
            f'<path d="{arc(50,50,32,46,math.radians(100),math.radians(440))}" fill="{color}"/>'
            f'<rect x="60" y="45" width="40" height="10" fill="{accent}"/>'
            f'<polygon points="{hexa}" fill="{accent}"/></svg>')


def logo_azul(size_mm=14, color="#0A84FF", ink="#fff"):
    """Emblema del Programa Azul: estrella sobre escalera ascendente, en un disco."""
    star = []
    for k in range(10):
        r = 15 if k % 2 == 0 else 6.5
        a = -math.pi / 2 + k * math.pi / 5
        star.append(f"{50+r*math.cos(a):.1f},{36+r*math.sin(a):.1f}")
    steps = "M22,80 h12 v-8 h12 v-8 h12 v-8 h12 v-8 h8 v40 h-56 z"
    return (f'<svg width="{size_mm}mm" height="{size_mm}mm" viewBox="0 0 100 100">'
            f'<circle cx="50" cy="50" r="48" fill="{color}"/>'
            f'<circle cx="50" cy="50" r="42" fill="none" stroke="{ink}" stroke-width="1.6" stroke-dasharray="3 2.4"/>'
            f'<path d="{steps}" fill="{ink}" opacity=".95"/><polygon points="{" ".join(star)}" fill="{ink}"/></svg>')


def izar(size_mm=10, color="#0E1319"):
    """Izar (estrella) de ocho puntas: marca interna del Proyecto IZAR."""
    pts = []
    for k in range(16):
        r = 46 if k % 2 == 0 else 19
        a = -math.pi / 2 + k * math.pi / 8
        pts.append(f"{50+r*math.cos(a):.1f},{50+r*math.sin(a):.1f}")
    return (f'<svg width="{size_mm}mm" height="{size_mm}mm" viewBox="0 0 100 100"><polygon points="{" ".join(pts)}" fill="{color}"/>'
            f'<circle cx="50" cy="50" r="9" fill="#fff"/></svg>')


def lauburu(size_mm=14, color="#0E1319", ring=True):
    """Emblema de la flota Euskal-Astra: lauburu dentro de un anillo estrellado."""
    a = 17
    arms = ""
    for k in range(4):
        arms += (f'<path transform="rotate({90*k} 50 50)" d="M50,50 L{50-a},{50-1.15*a} '
                 f'A{a},{a} 0 1,1 {50+a},{50-1.15*a} Q{50+0.15*a},{50-0.5*a} 50,50 Z" fill="{color}"/>')
    rg = ""
    if ring:
        for k in range(8):
            ang = k * math.pi / 4
            rg += f'<circle cx="{50+45*math.cos(ang):.1f}" cy="{50+45*math.sin(ang):.1f}" r="2.6" fill="{color}"/>'
        rg += f'<circle cx="50" cy="50" r="40" fill="none" stroke="{color}" stroke-width="2.2"/>'
    return f'<svg width="{size_mm}mm" height="{size_mm}mm" viewBox="0 0 100 100">{rg}{arms}</svg>'


def espiral(size_mm=12, color="#0E1319", sw=6):
    """Sugaar: serpiente enroscada (espiral con cabeza)."""
    pts = []
    for i in range(0, 260):
        t = i / 30.0
        r = 3 + 4.6 * t
        if r > 40:
            break
        pts.append((50 + r * math.cos(t), 50 + r * math.sin(t)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    hx, hy = pts[-1]
    return (f'<svg width="{size_mm}mm" height="{size_mm}mm" viewBox="0 0 100 100"><path d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round"/><circle cx="{hx:.1f}" cy="{hy:.1f}" r="{sw*1.2}" fill="{color}"/></svg>')


def wobble(points, amp=0.6, seed=0):
    r = random.Random(seed)
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 6))
        for i in range(n):
            t = i / n
            out.append((x0 + (x1 - x0) * t + r.uniform(-amp, amp), y0 + (y1 - y0) * t + r.uniform(-amp, amp)))
    out.append(points[-1])
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in out)


def ruido_hex(seed, n, ancho=16):
    """Líneas de volcado hexadecimal deterministas."""
    r = _rng(seed)
    return ["".join(r.choice("0123456789ABCDEF") for _ in range(ancho)) for _ in range(n)]
