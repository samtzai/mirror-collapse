#!/usr/bin/env python3
"""Genera mapa_costa.tex: esquema (no a escala) de la costa cantábrica entre Avilés y Sopela, en TikZ.
Paleta clara de dossier industrial (Papel, Tinta, Oxido, Petroleo, Regla).
Uso: python3 tools/mapa.py"""
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parent.parent
# (nombre, color, interior?) de oeste a este
nodos = [
    ("Avilés", "Oxido", False),
    ("Gijón · El Musel", "OxidoOsc", False),
    ("Ribadesella", "Gris", False),
    ("Llanes", "Gris", False),
    ("Comillas", "Gris", False),
    ("Cueva de El Castillo", "Petroleo", True),
    ("Santander", "OxidoOsc", False),
    ("Santoña", "Tinta", False),
    ("Castro Urdiales", "Tinta", False),
    ("Gallarta (Corta Bodovalle)", "Oxido", True),
    ("Bilbao · Abra", "OxidoOsc", False),
    ("Sopela (cable)", "Petroleo", False),
]
DX = 0.78
def y_at(i):
    return 1.9 + 0.25 * math.sin(i * 0.9) + 0.08 * math.sin(i * 2.3)

out = []
out.append(r"\newcommand{\mapacosta}{\begin{center}\begin{tikzpicture}[x=1.08cm,y=0.76cm,font=\monofont\fontsize{6.1}{6.8}\selectfont]")
pts = [(i * DX, y_at(i)) for i in range(len(nodos))]
line = " -- ".join("(%.2f,%.2f)" % p for p in pts)
low = " -- ".join("(%.2f,%.2f)" % (x, y - 0.40) for x, y in reversed(pts))
out.append(r"\fill[Petroleo!16!Papel] %s -- %s -- cycle;" % (line, low))
out.append(r"\draw[Petroleo!65!Papel,dashed,line width=.45pt] %s;" % " -- ".join("(%.2f,%.2f)" % (x, y - 0.40) for x, y in pts))
out.append(r"\draw[Petroleo,line width=1.1pt] %s;" % line)
for i, ((nom, col, interior), (x, y)) in enumerate(zip(nodos, pts)):
    if interior:
        out.append(r"\draw[%s!70!Papel,line width=.55pt] (%.2f,%.2f) -- (%.2f,%.2f); \fill[%s] (%.2f,%.2f) circle (.8mm);" % (col, x, y, x, y - 0.85, col, x, y - 0.85))
        out.append(r"\node[anchor=north west,rotate=-36,text=%s,inner sep=1pt] at (%.2f,%.2f){%s};" % (col, x + 0.04, y - 0.90, nom))
    else:
        out.append(r"\fill[%s] (%.2f,%.2f) circle (.85mm);" % (col, x, y))
        out.append(r"\node[anchor=south west,rotate=40,text=%s,inner sep=2pt] at (%.2f,%.2f){%s};" % (col, x - 0.02, y + 0.07, nom))
out.append(r"\node[text=Petroleo,font=\itshape\fontsize{6.0}{6.8}\selectfont,anchor=north west,align=left] at (0.0,0.72){franja anegada por la Subida\\(línea de puntos: antigua costa)};")
out.append(r"\end{tikzpicture}\end{center}}")
(ROOT / "mapa_costa.tex").write_text("\n".join(out), encoding="utf-8")
print("mapa_costa.tex escrito")
