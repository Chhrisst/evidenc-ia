# -*- coding: utf-8 -*-
import zipfile
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

for name in [
    r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx",
    r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO - FINAL.xlsx"
]:
    print(f"\n==================== VERIFICANDO: {name} ====================")
    with zipfile.ZipFile(name, 'r') as z:
        s1 = z.read('xl/worksheets/sheet1.xml').decode('utf-8')
        ss = z.read('xl/sharedStrings.xml').decode('utf-8')
        st = z.read('xl/styles.xml').decode('utf-8')

    has_ns_corrupt = 'ns2' in s1 or 'ns3' in s1 or 'ns2' in st or 'ns3' in st
    has_ignorable = 'mc:Ignorable="x14ac x16r2 xr"' in s1
    mojibake_count = ss.count('Ã³') + ss.count('Ã¡') + ss.count('Ã©') + ss.count('Ã­')
    
    # Check heights for rows 28, 29, 42, 50
    m28 = re.search(r'<row [^>]*?r="28"[^>]*?ht="([^"]+)"', s1)
    m29 = re.search(r'<row [^>]*?r="29"[^>]*?ht="([^"]+)"', s1)
    m42 = re.search(r'<row [^>]*?r="42"[^>]*?ht="([^"]+)"', s1)
    m50 = re.search(r'<row [^>]*?r="50"[^>]*?ht="([^"]+)"', s1)

    print(f"Namespaces limpios (sin ns2/ns3 generados): {not has_ns_corrupt}")
    print(f"mc:Ignorable intacto original: {has_ignorable}")
    print(f"Mojibake count: {mojibake_count}")
    print(f"Fila 28 ht: {m28.group(1) if m28 else 'N/A'} pt")
    print(f"Fila 29 ht: {m29.group(1) if m29 else 'N/A'} pt (Antes 14.25)")
    print(f"Fila 42 ht: {m42.group(1) if m42 else 'N/A'} pt (Antes 14.25)")
    print(f"Fila 50 ht: {m50.group(1) if m50 else 'N/A'} pt (Antes 15.75)")
