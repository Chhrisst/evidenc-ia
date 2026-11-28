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

# Check all I cells in sheet1
for r in range(11, 61):
    m_cell = re.search(rf'<c r="I{r}"[^>]*?(?:t="s")?[^>]*?>.*?<v>(\d+)</v>.*?</c>', s1)
    s_idx = int(m_cell.group(1)) if m_cell else None
    val = strings[s_idx] if s_idx is not None and s_idx < len(strings) else 'NONE'
    
    # check if in hyperlinks
    m_hl = re.search(rf'<hyperlink ref="I{r}" r:id="([^"]+)"', s1)
    hl_id = m_hl.group(1) if m_hl else 'NO_HYPERLINK'
    
    # check rels
    if hl_id != 'NO_HYPERLINK':
        m_rel = re.search(rf'<Relationship Id="{hl_id}"[^>]*?Target="([^"]+)"', rels)
        target = m_rel.group(1) if m_rel else 'NO_TARGET'
    else:
        target = 'NO_TARGET'
        
    print(f"Row {r:2d} (I{r}): val={repr(val[:40])} | hl_id={hl_id} | target={target}")
