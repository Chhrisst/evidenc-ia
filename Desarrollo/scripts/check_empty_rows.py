# -*- coding: utf-8 -*-
import openpyxl

wb = openpyxl.load_workbook(r'documentacion_tesis\Examen_T2\3 MATRIZ DE BRECHAS - 2026 - SEMILLERO.xlsx', data_only=True)
ws = wb['Matriz de B-P']

print("Checking rows > 60:")
has_data = False
for r in range(61, ws.max_row + 1):
    vals = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
    non_empty = [v for v in vals if v is not None and str(v).strip() != '' and str(v).strip() != 'None']
    if non_empty:
        print(f"Row {r} has data:", non_empty[:3])
        has_data = True

if not has_data:
    print("Rows 61 to end are completely empty.")
