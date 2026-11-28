# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
import re

path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')
    ss = z.read('xl/sharedStrings.xml').decode('utf-8')

root_ss = ET.fromstring(ss)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

strings = []
for si in root_ss.findall('s:si', ns):
    t = si.find('s:t', ns)
    if t is not None:
        strings.append(t.text if t.text else '')
    else:
        txt = ''.join([r.find('s:t', ns).text for r in si.findall('s:r', ns) if r.find('s:t', ns) is not None and r.find('s:t', ns).text])
        strings.append(txt)

print("Checking and formatting DOIs:")
for r in range(11, 61):
    m_i = re.search(rf'<c r="I{r}"[^>]*?(?:t="s")?[^>]*?>.*?<v>(\d+)</v>.*?</c>', s1)
    if m_i:
        s_idx = int(m_i.group(1))
        val = strings[s_idx].strip()
        # Clean URL
        if val.startswith('http://'):
            url = 'https://' + val[7:]
        elif val.startswith('https://'):
            url = val
        elif val.startswith('doi.org/'):
            url = 'https://' + val
        else:
            url = 'https://doi.org/' + val
        print(f"Row {r:2d}: {url}")
    else:
        print(f"Row {r:2d}: NO CELL FOUND")
