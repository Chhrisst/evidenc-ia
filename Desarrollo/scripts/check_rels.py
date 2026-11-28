# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET

path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(path, 'r') as z:
    rels_data = z.read('xl/worksheets/_rels/sheet1.xml.rels')

root = ET.fromstring(rels_data)
ns = {'r': 'http://schemas.openxmlformats.org/package/2006/relationships'}

print("Total relationships:", len(root.findall('r:Relationship', ns)))
non_hl = []
for rel in root.findall('r:Relationship', ns):
    rel_type = rel.get('Type')
    if 'hyperlink' not in rel_type:
        non_hl.append((rel.get('Id'), rel.get('Type'), rel.get('Target')))
        
print("Non-hyperlink relationships (drawings, etc.):", non_hl)
