# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET

xlsx_path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS_temp_sizes.xlsx'
with zipfile.ZipFile(xlsx_path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml')

root = ET.fromstring(s1)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
for r in [28, 29, 35, 42, 50, 55, 60]:
    row = root.find(f".//s:row[@r='{r}']", ns)
    if row is not None:
        print(f"Row {r:2d}: ht={row.get('ht')} customHeight={row.get('customHeight')}")
