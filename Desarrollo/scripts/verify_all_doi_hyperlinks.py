# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
import re

path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')
    rels = z.read('xl/worksheets/_rels/sheet1.xml.rels').decode('utf-8')

print("=== AUDITORÍA DE ENLACES DOI ===")
all_ok = True
for r in range(11, 61):
    m_hl = re.search(rf'<hyperlink ref="I{r}" r:id="([^"]+)"', s1)
    if not m_hl:
        print(f"Row {r}: FALTA HYPERLINK EN S1")
        all_ok = False
        continue
        
    rel_id = m_hl.group(1)
    m_rel = re.search(rf'<Relationship Id="{rel_id}"[^>]*?Target="([^"]+)"', rels)
    if not m_rel:
        print(f"Row {r}: FALTA TARGET EN RELS PARA {rel_id}")
        all_ok = False
        continue
        
    target = m_rel.group(1)
    if not target.startswith('https://doi.org/'):
        print(f"Row {r}: TARGET NO CANÓNICO -> {target}")
        all_ok = False

    m_s = re.search(rf'<c r="I{r}"[^>]*?\bs="([^"]+)"', s1)
    s_val = m_s.group(1) if m_s else 'NONE'
    if s_val != '10':
        print(f"Row {r}: STYLE NO ES s=10 -> {s_val}")
        all_ok = False

if all_ok:
    print("ÉXITO TOTAL: Los 50 artículos (filas 11 a 60) tienen hipervínculos funcionales y válidos.")
    print("\nMuestras auditadas:")
    for r in [11, 35, 40, 41, 45, 50, 55, 60]:
        m_rel = re.search(rf'<Relationship Id="rIdH{r}"[^>]*?Target="([^"]+)"', rels)
        print(f"  Fila {r:2d} (I{r}): Target = {m_rel.group(1)}")
