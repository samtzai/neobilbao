#!/usr/bin/env python3
"""Genera las texturas y las imágenes reducidas del atrezzo (reproducible, semilla fija).

Qué imágenes se reducen se define en serie.py (RETRATOS, ESCENAS, PROPIAS).
"""
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
from pathlib import Path
from serie import RETRATOS, ESCENAS, PROPIAS, SEMILLA

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"; SRC = HERE / "src"; REPO = HERE.parent
IMG.mkdir(exist_ok=True)
rng = np.random.default_rng(SEMILLA)


def lowfreq(w, h, scale, octaves=4):
    out = np.zeros((h, w)); amp = 1.0
    for o in range(octaves):
        s = max(2, int(scale / (2 ** o)))
        small = rng.random((h // s + 2, w // s + 2))
        im = Image.fromarray((small * 255).astype(np.uint8)).resize((w + 2 * s, h + 2 * s), Image.BICUBIC)
        out += amp * (np.asarray(im, float)[:h, :w] / 255 - .5); amp *= .5
    return out


def save(arr, name, q=80):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(IMG / name, quality=q, optimize=True)


def papel(name, W, H, base, stain=10, grain=4, k=(1, 1, 1), vign=20, manchas=0, tinte=(0, 0, 0)):
    lf = lowfreq(W, H, 260); n = rng.normal(0, 1, (H, W))
    yy, xx = np.mgrid[0:H, 0:W]
    edge = np.minimum.reduce([xx, yy, W - xx, H - yy]) / 70.0
    v = np.clip(1 - edge, 0, 1) ** 2
    img = np.zeros((H, W, 3))
    for c in range(3):
        img[..., c] = base[c] + lf * stain * k[c] - v * vign * k[c] + n * grain
    for _ in range(manchas):  # gotas de sirimiri ácido: aureolas verdosas
        cx, cy, r = rng.integers(40, W - 40), rng.integers(40, H - 40), rng.integers(8, 46)
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
        ring = np.exp(-((d - r) ** 2) / (2 * 2.2 ** 2)) * .5 + (d < r) * .05
        for c in range(3):
            img[..., c] -= ring * tinte[c]
    return img


W, H = 1240, 1754  # A4 a 150 ppp
# 1. Papel térmico: blanco frío, con el leve desvaído gris de los tickets
t = papel("termico.jpg", 600, 1400, (250, 250, 246), stain=6, grain=3, vign=0)
yy = np.mgrid[0:1400, 0:600][0]
t -= (np.sin(yy / 3.0) > .995)[..., None] * 3
save(t, "termico.jpg")
# 2. Papel de oficina frío con gotas de sirimiri (dossiers, actas)
save(papel("dossier.jpg", W, H, (243, 244, 240), stain=12, grain=4, k=(1, 1, 1.25), vign=24, manchas=26, tinte=(18, 10, 22)), "dossier.jpg")
# 3. Papel de cianotipo inverso (planos técnicos en tinta azul sobre fondo claro)
save(papel("whiteprint.jpg", 1754, 1240, (226, 238, 242), stain=14, grain=4, k=(1.3, 1, .8), vign=30), "whiteprint.jpg")
# 4. Papel de cartel con chorretones verticales de lluvia ácida
p = papel("cartel.jpg", W, H, (246, 246, 243), stain=10, grain=4, vign=18, manchas=40, tinte=(14, 8, 20))
streak = lowfreq(W, 1, 6, 3)[0]
drip = np.clip(lowfreq(W, H, 400, 2) + .25, 0, 1)
p -= (np.clip(streak * 4, 0, 1)[None, :] * drip * 26)[..., None] * np.array([1, .8, 1.1])
save(p, "cartel.jpg")
# 5. Papel de taller (2102): óxido, hollín y huellas
g = papel("mugre.jpg", W, H, (236, 231, 220), stain=26, grain=6, k=(1, 1.2, 1.6), vign=50, manchas=14, tinte=(10, 26, 40))
save(g, "mugre.jpg")

# Imágenes de los capítulos (reducidas para que el PDF pese poco)
for nombre, ancho in RETRATOS:
    im = Image.open(REPO / "images" / nombre).convert("RGB"); im.thumbnail((ancho, ancho * 4 // 3))
    im.save(IMG / nombre, quality=82, optimize=True)
for nombre, ancho in ESCENAS:
    im = Image.open(REPO / "images" / nombre).convert("RGB"); im.thumbnail((ancho, ancho))
    im.save(IMG / nombre, quality=78, optimize=True)
for nombre, ancho in PROPIAS:  # ilustraciones de apoyo generadas sin texto (src/)
    im = Image.open(SRC / nombre).convert("RGB"); im.thumbnail((ancho, ancho))
    im.save(IMG / nombre, quality=82, optimize=True)
# Versión «foto de carné» en escala de grises con grano, para pases y tarjetas
for nombre, _ in RETRATOS:
    im = Image.open(IMG / nombre).convert("L")
    im = ImageOps.autocontrast(im, cutoff=1); im = ImageEnhance.Contrast(im).enhance(1.15)
    a = np.asarray(im, float) + rng.normal(0, 7, (im.size[1], im.size[0]))
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(IMG / ("gris_" + nombre), quality=80, optimize=True)
print("ok")
