# -*- coding: utf-8 -*-
"""
Script para sincronizar y sobreescribir '1 TRABAJO CAPSTONE PROJECT.docx'
con '1 TRABAJO CAPSTONE PROJECT_actualizado.docx' una vez que Word esté cerrado.
"""
import os
import shutil
import time

SRC = r"C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT_actualizado.docx"
DST = r"C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT.docx"

def sync():
    if not os.path.exists(SRC):
        print("No se encontró el archivo fuente actualizado:", SRC)
        return False
        
    try:
        shutil.copy2(SRC, DST)
        print("Sincronización exitosa: '1 TRABAJO CAPSTONE PROJECT.docx' ha sido actualizado.")
        # Opcional: remover archivo temporal si se desea
        # os.remove(SRC)
        return True
    except PermissionError:
        print("El archivo '1 TRABAJO CAPSTONE PROJECT.docx' sigue bloqueado por Microsoft Word.")
        print("Por favor, cierre Microsoft Word y vuelva a ejecutar este script.")
        return False

if __name__ == "__main__":
    sync()
