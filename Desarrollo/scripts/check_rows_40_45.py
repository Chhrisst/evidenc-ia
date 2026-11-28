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

for r in range(40, 46):
    m_c = re.search(rf'<c r="C{r}"[^>]*?(?:t="s")?[^>]*?>.*?<v>(\d+)</v>.*?</c>', s1)
    m_i = re.search(rf'<c r="I{r}"[^>]*?(?:t="s")?[^>]*?>.*?<v>(\d+)</v>.*?</c>', s1)
    t = strings[int(m_c.group(1))] if m_c else 'NONE'
    d = strings[int(m_i.group(1))] if m_i else 'NONE'
    print(f"Row {r}: Title={repr(t[:40])} | DOI_val={repr(d)}")
