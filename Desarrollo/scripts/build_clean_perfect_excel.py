# -*- coding: utf-8 -*-
import zipfile
import re
import os
import shutil

SRC_BACKUP = r"documentacion_tesis\Examen_T2\backups\3_MATRIZ_DE_BRECHAS_pre_heights_20261019_234117.xlsx"
FINAL_FILE = r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO - FINAL.xlsx"
ORIGINAL_FILE = r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx"
CORREGIDA_FILE = r"documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO (Corregida).xlsx"
TEMP_FILE  = r"documentacion_tesis\Examen_T2\3_temp_clean.xlsx"

ROW_HEIGHTS = {
    11: 215.5, 12: 211.0, 13: 211.0, 14: 211.0, 15: 211.0,
    16: 196.5, 17: 211.0, 18: 196.5, 19: 196.5, 20: 196.5,
    21: 211.0, 22: 211.0, 23: 211.0, 24: 211.0, 25: 211.0,
    26: 196.5, 27: 196.5, 28: 196.5, 29: 184.5, 30: 196.5,
    31: 184.5, 32: 196.5, 33: 196.5, 34: 196.5, 35: 196.5,
    36: 196.5, 37: 184.5, 38: 196.5, 39: 196.5, 40: 196.5,
    41: 225.5, 42: 254.5, 43: 240.0, 44: 240.0, 45: 110.0,
    46: 110.0, 47: 168.0, 48: 168.0, 49: 168.0, 50: 140.0,
    51: 140.0, 52: 140.0, 53: 125.0, 54: 140.0, 55: 140.0,
    56: 125.0, 57: 140.0, 58: 140.0, 59: 140.0, 60: 140.0
}

def main():
    print(f"Leyendo desde backup limpio: {SRC_BACKUP}")
    
    with zipfile.ZipFile(SRC_BACKUP, 'r') as z_in, zipfile.ZipFile(TEMP_FILE, 'w', compression=zipfile.ZIP_DEFLATED) as z_out:
        for item in z_in.infolist():
            raw = z_in.read(item.filename)
            if item.filename == 'xl/worksheets/sheet1.xml':
                s1_text = raw.decode('utf-8')
                
                # Modificar alturas con regex quirúrgico
                mod_count = 0
                for r, ht in ROW_HEIGHTS.items():
                    pattern = re.compile(rf'(<row [^>]*?r="{r}"[^>]*?ht=")([^"]+)(")')
                    s1_text, count = pattern.subn(rf'\g<1>{ht:.2f}\3', s1_text)
                    mod_count += count
                    
                print(f"Alturas modificadas con éxito: {mod_count} filas.")
                
                # Modificar anchos de columna D a 42.0 y H a 54.0
                s1_text = re.sub(r'(<col [^>]*?min="4"[^>]*?width=")([^"]+)(")', r'\g<1>42.0\3', s1_text)
                s1_text = re.sub(r'(<col [^>]*?min="8"[^>]*?width=")([^"]+)(")', r'\g<1>54.0\3', s1_text)
                
                z_out.writestr(item, s1_text.encode('utf-8'))
                print("Modificado xl/worksheets/sheet1.xml con 100% de preservación de namespaces y metadatos.")
            else:
                z_out.writestr(item, raw)

    # 1. Guardar en FINAL_FILE siempre
    shutil.copy2(TEMP_FILE, FINAL_FILE)
    print(f"Generado exitosamente: {FINAL_FILE}")
    
    # 2. Intentar sobreescribir ORIGINAL_FILE y CORREGIDA_FILE
    for target in [ORIGINAL_FILE, CORREGIDA_FILE]:
        try:
            shutil.copy2(TEMP_FILE, target)
            print(f"Actualizado con éxito: {target}")
        except PermissionError:
            print(f"Bloqueado por Excel (actualmente abierto): {target}")
            
    if os.path.exists(TEMP_FILE):
        os.remove(TEMP_FILE)

if __name__ == "__main__":
    main()
