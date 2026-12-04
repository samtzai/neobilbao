#!/usr/bin/env python3
"""Construye atrezzo.html y ../atrezzo.pdf con Chrome sin cabeza.

Uso:  python3 build_atrezzo.py            (todas las páginas)
      python3 build_atrezzo.py p05_mapa   (solo algunas, para pruebas)
"""
import importlib, subprocess, sys, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from serie import ORDEN, TITULO

solo = sys.argv[1:]
paginas = []
for m in ORDEN:
    if solo and m not in solo:
        continue
    paginas.append(importlib.import_module("paginas." + m).html())
doc = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{TITULO}</title>'
       '<link rel="stylesheet" href="atrezzo.css"></head><body>' + "\n".join(paginas) + "</body></html>")
(HERE / "atrezzo.html").write_text(doc, encoding="utf-8")
out = HERE.parent / ("atrezzo.pdf" if not solo else "atrezzo_prueba.pdf")
chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser") or "chromium"
subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                "--allow-file-access-from-files", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                f"--print-to-pdf={out}", (HERE / "atrezzo.html").as_uri()], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(out, out.stat().st_size // 1024, "KB")
