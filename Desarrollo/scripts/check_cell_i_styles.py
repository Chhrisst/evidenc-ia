# -*- coding: utf-8 -*-
import zipfile
import re

path = r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')

for r in [11, 20, 35, 45, 49, 50, 55, 60]:
    m = re.search(rf'<c r="I{r}"[^>]*?>', s1)
    print(f"Cell I{r:2d}: {m.group(0) if m else 'None'}")
