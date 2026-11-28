# -*- coding: utf-8 -*-
import zipfile
import re

path = r'documentacion_tesis\Examen_T2\backups\3_MATRIZ_DE_BRECHAS_pre_heights_20261019_234117.xlsx'
with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')

for r in [28, 29, 30, 45, 50, 55]:
    m = re.search(rf'<row [^>]*?r="{r}"[^>]*?>', s1)
    if m:
        print(f"Row {r:2d}: {m.group(0)}")
