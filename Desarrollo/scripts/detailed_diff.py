# -*- coding: utf-8 -*-
import docx
import difflib
import sys

sys.stdout.reconfigure(encoding='utf-8')

path_cur = r'C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT.docx'
path_bak = r'C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\backups\1_TRABAJO_CAPSTONE_PROJECT_pre_seccion_v_20261019_230636.docx'

doc_cur = docx.Document(path_cur)
doc_bak = docx.Document(path_bak)

# Check paragraph by paragraph
cur_paras = [p.text.strip() for p in doc_cur.paragraphs if p.text.strip()]
bak_paras = [p.text.strip() for p in doc_bak.paragraphs if p.text.strip()]

matcher = difflib.SequenceMatcher(None, bak_paras, cur_paras)
for tag, i1, i2, j1, j2 in matcher.get_opcodes():
    if tag != 'equal':
        print(f"\n=== DIFF [{tag}] Bak[{i1}:{i2}] vs Cur[{j1}:{j2}] ===")
        if tag in ('replace', 'delete'):
            print("--- ANTERIOR (Backup):")
            for k in range(i1, min(i1+5, i2)):
                print(f"  [-] {bak_paras[k][:100]}")
        if tag in ('replace', 'insert'):
            print("+++ ACTUAL (Usuario):")
            for k in range(j1, min(j1+5, j2)):
                print(f"  [+] {cur_paras[k][:100]}")
