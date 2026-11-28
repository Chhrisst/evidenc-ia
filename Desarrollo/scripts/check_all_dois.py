# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
import re

path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')
    ss = z.read('xl/sharedStrings.xml').decode('utf-8')
    rels = z.read('xl/worksheets/_rels/sheet1.xml.rels').decode('utf-8')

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

print("=== CHECKING ALL DOI TARGETS VS CELL VALUES ===")
for r in range(11, 61):
    # Title
    m_c = re.search(rf'<c r="C{r}"[^>]*?(?:t="s")?[^>]*?>.*?<v>(\d+)</v>.*?</c>', s1)
    title = strings[int(m_c.group(1))] if m_c else 'NO_TITLE'
    
    # DOI cell
    m_i = re.search(rf'<c r="I{r}"[^>]*?(?:t="s")?[^>]*?>.*?<v>(\d+)</v>.*?</c>', s1)
    doi_val = strings[int(m_i.group(1))] if m_i else 'NO_DOI'
    
    # Hyperlink ref
    m_hl = re.search(rf'<hyperlink ref="I{r}" r:id="([^"]+)"', s1)
    hl_id = m_hl.group(1) if m_hl else None
    
    target = None
    if hl_id:
        m_rel = re.search(rf'<Relationship Id="{hl_id}"[^>]*?Target="([^"]+)"', rels)
        if m_rel:
            target = m_rel.group(1)
            
    match = "OK" if target and (target.lower().strip() == doi_val.lower().strip() or doi_val.replace('http://', 'https://') in target) else "MISMATCH / MISSING"
    print(f"Row {r:2d}: {match:18s} | Val: {doi_val[:45]} | Target: {str(target)[:45]}")
