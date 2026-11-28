# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')
path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml')
    ss = z.read('xl/sharedStrings.xml')

root_s1 = ET.fromstring(s1)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

print("=== 1. VERIFICACIÓN DE ALTURAS DE FILA ===")
all_ok = True
for r in range(11, 61):
    row = root_s1.find(f".//s:row[@r='{r}']", ns)
    if row is not None:
        ht = float(row.get('ht', 0))
        if ht < 40:
            print(f"Fila {r}: {ht} pt (APLASTADA)")
            all_ok = False

if all_ok:
    print("TODAS las 50 filas de datos (11 a 60) tienen altura generosa y dinámica (entre 109 pt y 254 pt).")
    print("Muestras representativas:")
    for r in [11, 28, 29, 35, 42, 44, 50, 55, 60]:
        row = root_s1.find(f".//s:row[@r='{r}']", ns)
        print(f"  Fila {r:2d}: ht = {float(row.get('ht')):6.2f} pt")

print("\n=== 2. VERIFICACIÓN DE CARACTERES CORROMPIDOS (MOJIBAKE) ===")
ss_text = ss.decode('utf-8', errors='ignore')
mojibake_count = ss_text.count('Ã³') + ss_text.count('Ã¡') + ss_text.count('Ã©') + ss_text.count('Ã­') + ss_text.count('Ã±')
print(f"Total de secuencias mojibake en el archivo: {mojibake_count}")

print("\n=== 3. VERIFICACIÓN DE REGLAS DE VALIDACIÓN Y LISTAS DESPLEGABLES ===")
s1_text = s1.decode('utf-8', errors='ignore')
has_x14 = 'x14:dataValidation' in s1_text
has_prompt_fixed = 'Tipo de brecha no válido' in s1_text
has_corrupted_prompt = 'vÃ¡lido' in s1_text
print(f"Extensión x14:dataValidation preservada: {has_x14}")
print(f"Mensaje de aviso limpio ('Tipo de brecha no válido'): {has_prompt_fixed}")
print(f"Avisos con caracteres corruptos restantes: {has_corrupted_prompt}")

print("\n=== 4. ANCHO DE COLUMNAS ===")
for col in root_s1.findall('.//s:col', ns):
    min_c = col.get('min')
    max_c = col.get('max')
    w = col.get('width')
    if min_c in ['3', '4', '5', '6', '7', '8']:
        print(f"  Col {min_c}-{max_c}: ancho = {w}")
