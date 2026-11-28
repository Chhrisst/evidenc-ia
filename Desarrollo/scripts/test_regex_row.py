# -*- coding: utf-8 -*-
import zipfile
import re

path = r'documentacion_tesis\Examen_T2\backups\3_MATRIZ_DE_BRECHAS_pre_heights_20261019_234117.xlsx'
with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')

for r in [11, 28, 29, 50]:
    pattern = re.compile(rf'(<row [^>]*?r="{r}"[^>]*?ht=")([^"]+)(")')
    m = pattern.search(s1)
    if m:
        print(f"Row {r:2d} MATCHED: curr={m.group(2)} -> replace={m.group(1)}200.00{m.group(3)}")
    else:
        print(f"Row {r:2d} NOT MATCHED")
