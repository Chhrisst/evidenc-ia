# -*- coding: utf-8 -*-
import zipfile
import re

path = r'documentacion_tesis\Examen_T2\backups\3_MATRIZ_DE_BRECHAS_pre_heights_20261019_234117.xlsx'
with zipfile.ZipFile(path, 'r') as z:
    s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')

m = re.search(r'mc:Ignorable="[^"]+"', s1)
print("mc:Ignorable in backup sheet1.xml:", repr(m.group(0)) if m else "None")
