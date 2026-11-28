# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET

xlsx_path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'
with zipfile.ZipFile(xlsx_path, 'r') as z:
    st = z.read('xl/styles.xml')

root = ET.fromstring(st)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

print("=== CELL XFS ===")
for idx, xf in enumerate(root.findall('.//s:cellXfs/s:xf', ns)):
    al = xf.find('s:alignment', ns)
    if al is not None:
        print(f"xf {idx}: wrapText={al.get('wrapText')} vertical={al.get('vertical')} horizontal={al.get('horizontal')}")
