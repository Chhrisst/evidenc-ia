# -*- coding: utf-8 -*-
import zipfile
import re

path = r'documentacion_tesis\Examen_T2\backups\3_MATRIZ_DE_BRECHAS_pre_heights_20261019_234117.xlsx'
with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')

for r in [11, 28, 29, 50]:
    idx = s1.find(f'r="{r}"')
    if idx != -1:
        start = s1.rfind('<row', 0, idx)
        end = s1.find('>', idx)
        print(f"Row {r:2d}: {repr(s1[start:end+1])}")
