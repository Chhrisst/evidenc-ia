# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET

xlsx_path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'
with zipfile.ZipFile(xlsx_path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml')

root = ET.fromstring(s1)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

print("=== COLUMNS ===")
for col in root.findall('.//s:col', ns):
    print(f"Col {col.get('min')}-{col.get('max')}: width={col.get('width')} customWidth={col.get('customWidth')}")

print("\n=== ROWS ===")
for row in root.findall('.//s:row', ns):
    r_idx = int(row.get('r'))
    if 1 <= r_idx <= 65:
        print(f"Row {r_idx:2d}: ht={row.get('ht')} customHeight={row.get('customHeight')}")
