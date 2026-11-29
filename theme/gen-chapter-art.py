#!/usr/bin/env python3
"""Genera el mapa capítulo -> imagen para las aperturas ilustradas del tema NeoBilbao.

Uso (desde la raíz de un repo):  python3 theme/gen-chapter-art.py > theme-art.sty
Lee main.tex, recorre los \\input{chapters/..} en orden y toma la primera \\neofigure
de cada capítulo. Los \\part usan la imagen del último capítulo ilustrado de su parte.
Los capítulos sin figura usan \\NBartdefault (definido en el .sty del libro).
"""
import re, sys
main = open("main.tex", encoding="utf-8").read()
tokens = re.findall(r"\\(part)\{|\\input\{chapters/([^}]+)\}", main)
chap = 0; part = 0
out = ["% Generado por theme/gen-chapter-art.py -- no editar a mano",
       "\\makeatletter"]
part_last = {}
for kind, name in tokens:
    if kind == "part":
        part += 1; continue
    if name.startswith("00_"):
        continue
    chap += 1
    try:
        src = open(f"chapters/{name}.tex", encoding="utf-8").read()
    except FileNotFoundError:
        continue
    m = re.search(r"\\neofigure\{([^}]+)\}", src)
    if m:
        out.append(f"\\@namedef{{NBartc@{chap}}}{{{m.group(1)}}}")
        if part:
            part_last[part] = m.group(1)
for p, f in part_last.items():
    out.append(f"\\@namedef{{NBartp@{p}}}{{{f}}}")
out.append("\\makeatother")
print("\n".join(out))
