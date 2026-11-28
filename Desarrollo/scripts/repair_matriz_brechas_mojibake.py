# -*- coding: utf-8 -*-
"""
Script para reparar exhaustivamente el mojibake (caracteres corruptos UTF-8 / latin-1)
en 'documentacion_tesis\\Examen_T2\\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'
preservando la integridad binaria de validaciones de datos (x14:dataValidation),
listas desplegables, formatos, estilos y fórmulas.
"""

import os
import re
import sys
import shutil
import zipfile

sys.stdout.reconfigure(encoding='utf-8')

FILE_PATH = r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx"
TEMP_PATH = r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS_temp_fixed.xlsx"

REPLACEMENTS = [
    # Secuencias multi-carácter complejas y diacríticos
    ('Ã¡', 'á'),
    ('Ã©', 'é'),
    ('Ã\xad', 'í'),
    ('Ã­', 'í'),
    ('Ã³', 'ó'),
    ('Ãº', 'ú'),
    ('Ã±', 'ñ'),
    ('Ã\x81', 'Á'),
    ('Ã\x89', 'É'),
    ('Ã\x8d', 'Í'),
    ('Ã\x93', 'Ó'),
    ('Ã\x9a', 'Ú'),
    ('Ã\x91', 'Ñ'),
    ('Ã¼', 'ü'),
    ('Ãœ', 'Ü'),
    # Comillas y puntuación tipográfica
    ('â€œ', '“'),
    ('â€\x9d', '”'),
    ('â€\x98', '‘'),
    ('â€\x99', '’'),
    ('â€“', '–'),
    ('â€”', '—'),
    ('â€¦', '…'),
    ('Â°', '°'),
    ('Â«', '«'),
    ('Â»', '»'),
    ('Â¿', '¿'),
    ('Â¡', '¡'),
    ('Â', ''),  # Non-breaking space or orphan Â
]

def clean_mojibake(text):
    if not text:
        return text
    res = text
    for bad, good in REPLACEMENTS:
        res = res.replace(bad, good)
    return res

def main():
    print(f"Abriendo archivo Excel: {FILE_PATH}")
    
    with zipfile.ZipFile(FILE_PATH, 'r') as z_in, zipfile.ZipFile(TEMP_PATH, 'w', compression=zipfile.ZIP_DEFLATED) as z_out:
        for item in z_in.infolist():
            raw_bytes = z_in.read(item.filename)
            if item.filename.endswith('.xml') or item.filename.endswith('.rels'):
                text = raw_bytes.decode('utf-8')
                fixed_text = clean_mojibake(text)
                
                # Report changes
                if fixed_text != text:
                    diff_count = sum(text.count(bad) for bad, _ in REPLACEMENTS if bad)
                    print(f"  -> Modificado {item.filename}: {diff_count} secuencias corregidas.")
                z_out.writestr(item, fixed_text.encode('utf-8'))
            else:
                z_out.writestr(item, raw_bytes)
                
    # Reemplazar archivo original con el archivo reparado
    shutil.move(TEMP_PATH, FILE_PATH)
    print("Reparación completada y archivo actualizado con éxito.")

if __name__ == "__main__":
    main()
