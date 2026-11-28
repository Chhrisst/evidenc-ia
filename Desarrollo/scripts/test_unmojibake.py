# -*- coding: utf-8 -*-
import zipfile
import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')
xlsx_path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(xlsx_path, 'r') as z:
    ss = z.read('xl/sharedStrings.xml')

root = ET.fromstring(ss)
ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

def fix_mojibake(text):
    if not text:
        return text
    try:
        return text.encode('windows-1252').decode('utf-8')
    except Exception:
        pass
    try:
        return text.encode('iso-8859-1').decode('utf-8')
    except Exception:
        pass
    
    # Manual character fixes
    replacements = [
        ('Ã¡', 'á'), ('Ã©', 'é'), ('Ã\xad', 'í'), ('Ã­', 'í'), ('Ã³', 'ó'), ('Ãº', 'ú'),
        ('Ã±', 'ñ'), ('Ã\x81', 'Á'), ('Ã\x89', 'É'), ('Ã\x8d', 'Í'), ('Ã\x93', 'Ó'),
        ('Ã\x9a', 'Ú'), ('Ã\x91', 'Ñ'), ('Ã¼', 'ü'), ('â€œ', '“'), ('â€\x9d', '”'),
        ('â€\x98', '‘'), ('â€\x99', '’'), ('â€“', '–'), ('â€”', '—'), ('Â°', '°'),
        ('Â', '')
    ]
    res = text
    for k, v in replacements:
        res = res.replace(k, v)
    return res

count = 0
for idx, si in enumerate(root.findall('s:si', ns)):
    for t in si.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t'):
        if t.text and ('Ã' in t.text or 'â€' in t.text or 'Â' in t.text):
            count += 1
            fixed = fix_mojibake(t.text)
            print(f"[{idx}] BEFORE: {repr(t.text[:50])}")
            print(f"     AFTER:  {repr(fixed[:50])}")

print(f"Total affected <t> elements: {count}")
