# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET

path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(path, 'r') as z:
    st = z.read('xl/styles.xml')

root = ET.fromstring(st)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

fonts = root.findall('.//s:fonts/s:font', ns)
xfs = root.findall('.//s:cellXfs/s:xf', ns)

for s_idx in [4, 9, 10, 18, 24]:
    xf = xfs[s_idx]
    f_idx = int(xf.get('fontId'))
    f = fonts[f_idx]
    color = f.find('s:color', ns)
    u = f.find('s:u', ns)
    c_theme = color.get('theme') if color is not None else None
    c_rgb = color.get('rgb') if color is not None else None
    print(f"Style s={s_idx}: fontId={f_idx} color_theme={c_theme} color_rgb={c_rgb} underline={u is not None}")
