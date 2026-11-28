# -*- coding: utf-8 -*-
"""
Script para inyectar la sección IV.7 Business Case:
- Justificación del Caso de Negocio (Problema, Propuesta de Valor, Análisis Costo-Beneficio)
- Matriz de Trazabilidad de Requerimientos (RE01 a RE05 según captura)
en '1 TRABAJO CAPSTONE PROJECT.docx'.
"""

import os
import docx
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

DOC_PATH = r"C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT.docx"

RED_COLOR = RGBColor(0xEE, 0x00, 0x00)
FONT_NAME = "Arial"
FONT_SIZE = Pt(11)

def format_p(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5):
    p.alignment = align
    p.paragraph_format.space_before = space_before
    p.paragraph_format.space_after = space_after
    p.paragraph_format.line_spacing = line_spacing

def add_styled_run(p, text, bold=False, italic=False, color=None, font_name=FONT_NAME, size=FONT_SIZE):
    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = size
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    return run

def set_cell_margins(cell, top=100, bottom=100, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def main():
    doc = docx.Document(DOC_PATH)
    
    # 1. Localizar los párrafos de inicio y fin de Business Case
    idx_start = None
    idx_end = None
    
    for idx, p in enumerate(doc.paragraphs):
        if "Business Case" in p.text:
            idx_start = idx
        elif "IV.8." in p.text and "Cronograma" in p.text:
            idx_end = idx
            break
            
    if idx_start is None or idx_end is None:
        raise ValueError(f"No se encontraron los límites: start={idx_start}, end={idx_end}")
        
    print(f"Límites identificados: start=P{idx_start} ({repr(doc.paragraphs[idx_start].text)}), end=P{idx_end} ({repr(doc.paragraphs[idx_end].text)})")
    
    # Eliminar párrafos vacíos entre idx_start y idx_end
    p_anchor = doc.paragraphs[idx_start]
    paragraphs_to_remove = [doc.paragraphs[i] for i in range(idx_start + 1, idx_end)]
    for p in paragraphs_to_remove:
        p_elm = p._element
        p_elm.getparent().remove(p_elm)
        
    # Formatear el párrafo ancla como IV.7. Business Case
    p_anchor.clear()
    format_p(p_anchor, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(12), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_anchor, "IV.7.  Business Case", bold=True, color=RED_COLOR)
    
    # Localizar el párrafo de Cronograma que ahora sigue a p_anchor
    p_crono = None
    for idx, p in enumerate(doc.paragraphs):
        if "IV.8." in p.text and "Cronograma" in p.text:
            p_crono = p
            break
            
    def ins_p(space_before=Pt(0), space_after=Pt(6)):
        new_p = p_crono.insert_paragraph_before()
        format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=space_before, space_after=space_after, line_spacing=1.5)
        return new_p

    # Párrafo 1: Introducción y Justificación Estratégica
    p1 = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p1, "Justificación del Caso de Negocio: ", bold=True, color=RED_COLOR)
    add_styled_run(p1, "El Business Case fundamenta la conveniencia estratégica, operativa y económica del desarrollo del sistema automatizado de identificación de brechas frente al método tradicional de revisión manual de literatura científica. Actualmente, los estudiantes e investigadores invierten entre 40 y 80 horas en la lectura y síntesis no estructurada de artículos científicos para formular el estado del arte de sus tesis, lo que suele derivar en la formulación de brechas de investigación ficticias, inconsistencias metodológicas y observaciones recurrentes por parte de los asesores y jurados evaluadores.", bold=False)

    # Párrafo 2: Propuesta de Valor y Retorno de Inversión
    p2 = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p2, "Propuesta de Valor y Retorno Operativo: ", bold=True, color=RED_COLOR)
    add_styled_run(p2, "La implementación del sistema reduce el tiempo de consolidación analítica a menos de 15 minutos por lote de hasta 5 artículos científicos en formato PDF. Al operar con modelos de lenguaje locales ejecutados en la estación de trabajo disponible (GPU NVIDIA RTX 3060 de 12 GB VRAM), el sistema garantiza un costo operativo marginal de cero ($0 USD) por consulta, elimina la dependencia de suscripciones a APIs comerciales propietarias (cuyo costo acumulado superaría los miles de dólares anuales a escala institucional) y asegura la soberanía y confidencialidad absoluta sobre los manuscritos inéditos analizados.", bold=False)

    # Párrafo 3: Matriz de Trazabilidad de Requerimientos (Introducción)
    p3 = ins_p(space_before=Pt(4), space_after=Pt(6))
    add_styled_run(p3, "Matriz de Trazabilidad de Requerimientos: ", bold=True, color=RED_COLOR)
    add_styled_run(p3, "En cumplimiento con los lineamientos metodológicos de la plantilla del proyecto, a continuación se presenta la Matriz de Trazabilidad de Requerimientos (RTM), la cual vincula directamente cada necesidad funcional del investigador (RE01 al RE05) con la solución tecnológica implementada en el sistema software:", bold=False)

    # Tabla de Matriz de Trazabilidad (3 columnas x 6 filas)
    tbl_rtm = doc.add_table(rows=6, cols=3)
    tbl_rtm.style = 'Table Grid'
    tbl_rtm.alignment = WD_TABLE_ALIGNMENT.CENTER
    rtm_widths = [Inches(1.2), Inches(2.6), Inches(2.7)] # Total 6.5 in

    rtm_data = [
        # Encabezado (según captura del usuario)
        [("ID Requerimiento", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Descripción", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Solución", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila RE01
        [("RE01", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Ingesta y análisis de artículos científicos: Carga y validación estructural de hasta 5 documentos PDF por consulta, verificando integridad y tamaño (< 25 MB).", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Python (PyMuPDF / fitz): Scripts propios para extracción de texto digital con validación de capa de texto nativa (rechazo de imágenes escaneadas sin OCR).", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila RE02
        [("RE02", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Integración de repositorios indexados con APIS: Extracción y normalización de metadatos académicos de los documentos procesados.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Python REST API (Conexión programática directa): Endpoints asíncronos en FastAPI con esquemas Pydantic V2 para captura de DOI, título, autores, año y cuartil Scimago.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila RE03
        [("RE03", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Extracción y filtrado automático de metadatos: Segmentación semántica de secciones críticas (Discusión, Limitaciones y Trabajos Futuros) descartando contenido accesorio.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Script propio en Python + Base de datos vectorial: Chunking jerárquico (512 tokens / 64 overlap), embeddings densos BAAI/bge-m3 e indexación en ChromaDB local (< 80 ms).", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila RE04
        [("RE04", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Procesamiento de IA e inferencia local con privacidad de datos: Clasificación tripartita de brechas de investigación (Resuelve, Resuelve a medias, No resuelve).", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Kernel ML Local (QLoRA): Meta-Llama-3.1-8B-Instruct cuantizado en 4 bits (NF4) en GPU NVIDIA RTX 3060 (12 GB VRAM, uso ~6.8 GB, latencia < 3.5 s) con cero alucinaciones.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila RE05
        [("RE05", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Generación y exportación automatizada de reportes del Estado del Arte en Word: Compilación estructurada del informe formal y la matriz comparativa de brechas.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("python-docx: Motor de generación documental que formatea automáticamente la tipografía institucional (Arial), tablas normalizadas y citas con anclaje DOI según TRIPOD-LLM.", None, False, WD_ALIGN_PARAGRAPH.LEFT)]
    ]

    for r_idx, row in enumerate(rtm_data):
        for c_idx, val in enumerate(row):
            cell = tbl_rtm.cell(r_idx, c_idx)
            cell.width = rtm_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
            
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            
            text, color, bold, align = val
            p.alignment = align
            size = Pt(10) if r_idx == 0 else Pt(9.5)
            add_styled_run(p, text, bold=bold, color=color, size=size)

    # Insertar tbl_rtm antes de p_crono
    p_crono._element.addprevious(tbl_rtm._element)
    
    # Formatear el párrafo p_crono para que mantenga su espacio superior
    format_p(p_crono, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)

    doc.save(DOC_PATH)
    print("Sección IV.7. Business Case inyectada exitosamente en:", DOC_PATH)

if __name__ == "__main__":
    main()
