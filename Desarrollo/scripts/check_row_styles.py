# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET

xlsx_path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(xlsx_path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml')
    st = z.read('xl/styles.xml')

root_s1 = ET.fromstring(s1)
root_st = ET.fromstring(st)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

# map xf_idx -> wrapText
wrap_map = {}
for idx, xf in enumerate(root_st.findall('.//s:cellXfs/s:xf', ns)):
    al = xf.find('s:alignment', ns)
    wrap = al.get('wrapText') if al is not None else None
    vert = al.get('vertical') if al is not None else None
    wrap_map[idx] = (wrap, vert)

print("Checking styles of rows 29 to 44 and 50 to 60:")
for r in [29, 35, 42, 50, 55, 60]:
    row = root_s1.find(f".//s:row[@r='{r}']", ns)
    if row is not None:
        for c in row.findall('s:c', ns):
            s_idx = int(c.get('s')) if c.get('s') else 0
            w, v = wrap_map.get(s_idx, (None, None))
            coord = c.get('r')
            if coord.startswith('C') or coord.startswith('D') or coord.startswith('H'):
                print(f"  {coord}: s={s_idx} wrapText={w} vertical={v}")
