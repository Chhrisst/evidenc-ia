# -*- coding: utf-8 -*-
"""
Script para corregir el dimensionamiento de celdas en:
'documentacion_tesis\\Examen_T2\\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx'

1. Recalcula y amplía la altura (ht) de todas las filas con artículos científicos (filas 11 a 60).
   Desbloquea las filas 29-44 (aplastadas en 14.25pt) y 50-60 (aplastadas en 15.75pt)
   para que muestren el 100% de su contenido multilínea.
2. Optimiza el ancho de columnas clave (D, E, F, H) para dar mayor legibilidad a textos largos.
3. Asegura alineación vertical superior (vertical='top') para facilitar la lectura fluida.
4. Preserva intactas las listas desplegables (x14:dataValidation), fórmulas y estilos.
"""

import zipfile
import xml.etree.ElementTree as ET
import math
import shutil

FILE_PATH = r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx"
TEMP_PATH = r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS_temp_sizes.xlsx"

def main():
    print(f"Cargando archivo: {FILE_PATH}")
    
    with zipfile.ZipFile(FILE_PATH, 'r') as z_in:
        s1_bytes = z_in.read('xl/worksheets/sheet1.xml')
        ss_bytes = z_in.read('xl/sharedStrings.xml')
        st_bytes = z_in.read('xl/styles.xml')
        
    root_s1 = ET.fromstring(s1_bytes)
    root_ss = ET.fromstring(ss_bytes)
    root_st = ET.fromstring(st_bytes)
    
    ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    ET.register_namespace('', 'http://schemas.openxmlformats.org/spreadsheetml/2006/main')
    ET.register_namespace('r', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships')
    ET.register_namespace('mc', 'http://schemas.openxmlformats.org/markup-compatibility/2006')
    ET.register_namespace('x14', 'http://schemas.microsoft.com/office/spreadsheetml/2009/9/main')
    ET.register_namespace('xm', 'http://schemas.microsoft.com/office/excel/2006/main')
    ET.register_namespace('xr', 'http://schemas.microsoft.com/office/spreadsheetml/2014/revision')
    
    # 1. Extraer cadenas compartidas
    strings = []
    for si in root_ss.findall('s:si', ns):
        t = si.find('s:t', ns)
        if t is not None:
            strings.append(t.text if t.text else '')
        else:
            txt = ''.join([r.find('s:t', ns).text for r in si.findall('s:r', ns) if r.find('s:t', ns) is not None and r.find('s:t', ns).text])
            strings.append(txt)
            
    # 2. Ajustar ancho de columnas en sheet1
    # Col C: 42, Col D: 42, Col E: 40, Col F: 40, Col G: 42, Col H: 54
    col_width_updates = {
        '3': '42.0',   # C
        '4': '42.0',   # D
        '5': '40.0',   # E
        '6': '40.0',   # F
        '7': '42.0',   # G
        '8': '54.0',   # H
    }
    
    # Manejar elementos <col>
    for col in root_s1.findall('.//s:col', ns):
        c_min = col.get('min')
        c_max = col.get('max')
        if c_min == c_max and c_min in col_width_updates:
            col.set('width', col_width_updates[c_min])
            col.set('customWidth', '1')
        elif c_min == '5' and c_max == '6':
            # Separar o actualizar si abarca 5 a 6
            col.set('width', '40.0')
            col.set('customWidth', '1')

    col_widths_char = {
        'C': 42.0,
        'D': 42.0,
        'E': 40.0,
        'F': 40.0,
        'G': 42.0,
        'H': 54.0,
        'I': 45.0,
        'K': 20.0,
        'L': 58.0
    }

    # 3. Recalcular y corregir la altura de filas de datos (11 a 60)
    updated_rows = 0
    for row in root_s1.findall('.//s:row', ns):
        r_idx = int(row.get('r'))
        if 11 <= r_idx <= 60:
            max_lines = 1
            for c in row.findall('s:c', ns):
                coord = c.get('r')
                col_letter = ''.join([ch for ch in coord if ch.isalpha()])
                if col_letter in col_widths_char:
                    w = col_widths_char[col_letter]
                    v = c.find('s:v', ns)
                    if v is not None and c.get('t') == 's':
                        s_idx = int(v.text)
                        txt = strings[s_idx]
                        paragraphs = txt.split('\n')
                        total_p_lines = 0
                        for p in paragraphs:
                            cpl = max(10, int(w * 0.95))
                            lines = math.ceil(len(p) / cpl) if len(p) > 0 else 1
                            total_p_lines += lines
                        if total_p_lines > max_lines:
                            max_lines = total_p_lines
                            
            # Altura ideal: número de líneas * 15.5 pt + padding
            ideal_ht = max(max_lines * 15.5 + 14.0, 45.0)
            
            # Mantener altura si la existente era mayor y generosa (ej. filas 11-28)
            curr_ht = float(row.get('ht', 0.0))
            if curr_ht < 40.0:  # Estaba aplastada (14.25 o 15.75)
                final_ht = ideal_ht
            else:
                final_ht = max(curr_ht, ideal_ht)
                
            row.set('ht', f"{final_ht:.2f}")
            row.set('customHeight', '1')
            updated_rows += 1

    print(f"Se actualizaron {updated_rows} filas de datos (11 a 60) con alturas dinámicas y legibles.")

    # 4. Ajustar estilos en styles.xml: agregar vertical="top" en xf donde falta
    for idx, xf in enumerate(root_st.findall('.//s:cellXfs/s:xf', ns)):
        al = xf.find('s:alignment', ns)
        if al is not None:
            # Asegurar que wrapText esté activo
            al.set('wrapText', '1')
            # Si no tiene alineación vertical o no es top, configurarla a top
            if not al.get('vertical') or al.get('vertical') == 'bottom':
                al.set('vertical', 'top')

    # Serializar XMLs modificados
    new_s1_bytes = ET.tostring(root_s1, encoding='utf-8', xml_declaration=True)
    new_st_bytes = ET.tostring(root_st, encoding='utf-8', xml_declaration=True)

    # 5. Escribir zip limpio
    with zipfile.ZipFile(FILE_PATH, 'r') as z_in, zipfile.ZipFile(TEMP_PATH, 'w', compression=zipfile.ZIP_DEFLATED) as z_out:
        for item in z_in.infolist():
            if item.filename == 'xl/worksheets/sheet1.xml':
                z_out.writestr(item, new_s1_bytes)
            elif item.filename == 'xl/styles.xml':
                z_out.writestr(item, new_st_bytes)
            else:
                z_out.writestr(item, z_in.read(item.filename))

    shutil.move(TEMP_PATH, FILE_PATH)
    print("Archivo Excel actualizado exitosamente con dimensiones legibles y completas.")

if __name__ == "__main__":
    main()
