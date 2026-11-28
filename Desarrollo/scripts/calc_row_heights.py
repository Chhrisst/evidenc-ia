# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
import math

xlsx_path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(xlsx_path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml')
    ss = z.read('xl/sharedStrings.xml')

root_s1 = ET.fromstring(s1)
root_ss = ET.fromstring(ss)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

# Get shared strings
strings = []
for si in root_ss.findall('s:si', ns):
    t = si.find('s:t', ns)
    if t is not None:
        strings.append(t.text if t.text else '')
    else:
        txt = ''.join([r.find('s:t', ns).text for r in si.findall('s:r', ns) if r.find('s:t', ns) is not None and r.find('s:t', ns).text])
        strings.append(txt)

# Column widths
# Col 3 (C): 41.4, Col 4 (D): 39.0, Col 5 (E): 37.0, Col 6 (F): 37.0, Col 7 (G): 41.1, Col 8 (H): 48.9, Col 12 (L): 58.7
col_widths = {
    'C': 41.4,
    'D': 39.0,
    'E': 37.0,
    'F': 37.0,
    'G': 41.1,
    'H': 48.9,
    'L': 58.7
}

for row in root_s1.findall('.//s:row', ns):
    r_idx = int(row.get('r'))
    if 11 <= r_idx <= 60:
        max_lines = 1
        for c in row.findall('s:c', ns):
            coord = c.get('r')
            col_letter = ''.join([ch for ch in coord if ch.isalpha()])
            if col_letter in col_widths:
                w = col_widths[col_letter]
                v = c.find('s:v', ns)
                if v is not None and c.get('t') == 's':
                    s_idx = int(v.text)
                    txt = strings[s_idx]
                    # calculate wrapped lines
                    paragraphs = txt.split('\n')
                    total_p_lines = 0
                    for p in paragraphs:
                        # rough characters per line based on width
                        cpl = max(10, int(w * 0.95))
                        lines = math.ceil(len(p) / cpl) if len(p) > 0 else 1
                        total_p_lines += lines
                    if total_p_lines > max_lines:
                        max_lines = total_p_lines
                        
        calc_ht = max(max_lines * 14.5 + 8, 35.0)
        curr_ht = row.get('ht')
        print(f"Row {r_idx:2d}: curr_ht={curr_ht} -> max_lines={max_lines:2d} -> suggested_ht={calc_ht:.1f}")
