# -*- coding: utf-8 -*-
import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

path = r'C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT.docx'
doc = docx.Document(path)

print("=== AUDITORÍA TÉCNICA DEL DOCUMENTO ===")

# 1. Párrafos vacíos con estilo Heading
empty_headings = []
for i, p in enumerate(doc.paragraphs):
    if p.style.name.startswith('Heading') and not p.text.strip():
        empty_headings.append(i)
print(f"Párrafos vacíos con estilo Heading: {empty_headings}")

# 2. Fuentes y estilos utilizados
font_counts = {}
color_counts = {}
size_counts = {}

for p in doc.paragraphs:
    if not p.text.strip():
        continue
    for r in p.runs:
        fn = r.font.name or "DEFAULT"
        font_counts[fn] = font_counts.get(fn, 0) + 1
        
        c = str(r.font.color.rgb) if r.font.color and r.font.color.rgb else "AUTO/NONE"
        color_counts[c] = color_counts.get(c, 0) + 1
        
        sz = r.font.size.pt if r.font.size else "DEFAULT"
        size_counts[sz] = size_counts.get(sz, 0) + 1

print("\nConteo de Fuentes en Runs:", font_counts)
print("Conteo de Colores en Runs:", color_counts)
print("Conteo de Tamaños de Fuente:", size_counts)

# 3. Revisión de títulos rojos (#EE0000)
print("\n=== REVISIÓN DE TÍTULOS EN ROJO ===")
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if not txt:
        continue
    # Check if first run is red
    r0 = p.runs[0] if p.runs else None
    c0 = str(r0.font.color.rgb) if r0 and r0.font.color and r0.font.color.rgb else None
    if c0 == 'EE0000' or p.style.name.startswith('Heading'):
        print(f"P{i:3d} [{p.style.name}] (Color: {c0}): {txt[:60]}")
