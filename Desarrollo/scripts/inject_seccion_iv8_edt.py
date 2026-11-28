# -*- coding: utf-8 -*-
"""
Script para inyectar la sección IV.8:
- Cronograma (tabla formal según captura)
- EDT (Estructura de Desglose del Trabajo con jerarquía y diccionario WBS)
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

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def main():
    doc = docx.Document(DOC_PATH)
    
    # 1. Localizar sección Cronograma del proyecto y EDT del proyecto
    idx_title = None
    for idx, p in enumerate(doc.paragraphs):
        if "Cronograma del proyecto y EDT del proyecto" in p.text:
            idx_title = idx
            break
            
    if idx_title is None:
        raise ValueError("No se encontró la sección 'Cronograma del proyecto y EDT del proyecto'")
        
    print(f"Sección encontrada en P{idx_title}: {doc.paragraphs[idx_title].text}")
    
    # Formatear título principal P_title
    p_title = doc.paragraphs[idx_title]
    p_title.clear()
    format_p(p_title, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(12), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_title, "IV.8.  Cronograma del proyecto y EDT del proyecto", bold=True, color=RED_COLOR)
    
    # Formatear subtítulo Cronograma:
    p_crono = doc.paragraphs[idx_title + 1]
    p_crono.clear()
    format_p(p_crono, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(6), space_after=Pt(4), line_spacing=1.5)
    add_styled_run(p_crono, "Cronograma:", bold=True, color=RED_COLOR)
    
    # 2. Crear tabla de Cronograma (5 filas x 4 columnas)
    tbl_crono = doc.add_table(rows=5, cols=4)
    tbl_crono.style = 'Table Grid'
    tbl_crono.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Anchos de columna: Col 0 = 3.5 in, Col 1 = 1.0 in, Col 2 = 1.0 in, Col 3 = 1.0 in (Total = 6.5 in)
    col_widths = [Inches(3.5), Inches(1.0), Inches(1.0), Inches(1.0)]
    
    crono_data = [
        # Encabezado
        [("Fases", RED_COLOR, True, WD_ALIGN_PARAGRAPH.LEFT),
         ("MES1", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("MES2", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("MES3", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1
        [(("FASE 1: ", RED_COLOR, True), ("Recopilación de datos", None, False)),
         ("x", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("x", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("", None, False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 2
        [(("FASE 2: ", RED_COLOR, True), ("Procesamiento de vectorización de datos", None, False)),
         ("", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("x", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("", None, False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 3
        [(("FASE 3: ", RED_COLOR, True), ("Automatización de reporte del arte", None, False)),
         ("", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("x", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 4
        [(("FASE 4: ", RED_COLOR, True), ("Pruebas y despliegue del proyecto", None, False)),
         ("", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("x", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)]
    ]
    
    for r_idx, row in enumerate(crono_data):
        for c_idx, val in enumerate(row):
            cell = tbl_crono.cell(r_idx, c_idx)
            cell.width = col_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
            
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            
            if r_idx == 0:
                text, color, bold, align = val
                p.alignment = align
                add_styled_run(p, text, bold=bold, color=color, size=Pt(10.5))
            else:
                if c_idx == 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    lead_info, text_info = val
                    lead_txt, lead_col, lead_bld = lead_info
                    txt, col, bld = text_info
                    add_styled_run(p, lead_txt, bold=lead_bld, color=lead_col, size=Pt(10))
                    add_styled_run(p, txt, bold=bld, color=col, size=Pt(10))
                else:
                    text, color, bold, align = val
                    p.alignment = align
                    add_styled_run(p, text, bold=bold, color=color, size=Pt(10.5))
                    
    # Insertar tbl_crono directamente después de p_crono
    p_crono._element.addnext(tbl_crono._element)
    
    # 3. Localizar 'EDT:' y 'Plan de Gestión de Riesgos'
    idx_edt = None
    idx_riesgos = None
    for idx, p in enumerate(doc.paragraphs):
        if p.text.strip() == "EDT:":
            idx_edt = idx
        elif "Plan de Gestión de Riesgos" in p.text or "Plan de Gestion de Riesgos" in p.text:
            idx_riesgos = idx
            break
            
    print(f"P_EDT en P{idx_edt}, P_Riesgos en P{idx_riesgos}")
    
    # Limpiar párrafos vacíos entre p_crono y p_edt
    # En la estructura XML, eliminamos párrafos vacíos entre el título y EDT
    p_edt = doc.paragraphs[idx_edt]
    p_edt.clear()
    format_p(p_edt, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_edt, "EDT:", bold=True, color=RED_COLOR)
    
    p_riesgos = doc.paragraphs[idx_riesgos]
    
    # Contenido de la EDT a insertar antes de p_riesgos
    edt_paragraphs = [
        {
            "type": "body",
            "lead": "Estructura de Desglose del Trabajo (WBS - Work Breakdown Structure): ",
            "text": "La EDT descompone jerárquicamente el alcance global del proyecto en componentes menores de trabajo y entregables verificables, garantizando la cobertura integral de las cuatro fases del cronograma bajo los lineamientos metodológicos del Project Management Institute (PMI) y el ciclo de vida DSRM (Design Science Research Methodology). A continuación, se detalla la estructura jerárquica de paquetes de trabajo:"
        },
        # FASE 1
        {
            "type": "heading_fase",
            "lead": "1.0 FASE 1: Recopilación y Preparación de Datos (MES 1 - MES 2)",
            "text": ""
        },
        {
            "type": "bullet_l1",
            "lead": "• 1.1 Definición de criterios de inclusión y taxonomía de brechas:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 1.1.1 Criterios de elegibilidad documental: ",
            "text": "Establecimiento de filtros de inclusión (revistas indexadas Q1/Q2 Scimago/Scopus, ventana temporal 2020-2026, idioma inglés/español y límite de 5 artículos por consulta)."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 1.1.2 Formalización de taxonomía tripartita: ",
            "text": "Estandarización de las categorías de clasificación: Resuelve plenamente, Resuelve a medias y No resuelve (Brecha abierta crítica)."
        },
        {
            "type": "bullet_l1",
            "lead": "• 1.2 Construcción y curaduría del corpus documental:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 1.2.1 Extracción bibliográfica sistemática: ",
            "text": "Búsqueda y descarga de artículos científicos relevantes en repositorios indexados (IEEE Xplore, ScienceDirect, SpringerLink)."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 1.2.2 Consolidación de matriz de 50 brechas: ",
            "text": "Estructuración de la base de datos de entrenamiento y evaluación preliminar con metadatos normalizados (DOI, cuartil, autores, limitaciones y trabajos futuros)."
        },
        {
            "type": "bullet_l1",
            "lead": "• 1.3 Validación de expertos y etiquetado ground truth (Human-in-the-Loop):",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 1.3.1 Rúbrica de evaluación de expertos: ",
            "text": "Diseño del instrumento metodológico para la verificación ciega de brechas científicas."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 1.3.2 Validación inter-anotador: ",
            "text": "Ronda de revisión por pares académicos y cálculo del coeficiente de concordancia Kappa de Cohen (meta: κ ≥ 0.75)."
        },
        
        # FASE 2
        {
            "type": "heading_fase",
            "lead": "2.0 FASE 2: Procesamiento y Vectorización de Datos (MES 2)",
            "text": ""
        },
        {
            "type": "bullet_l1",
            "lead": "• 2.1 Ingesta y preprocesamiento de documentos PDF:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 2.1.1 Extracción de texto digital: ",
            "text": "Implementación del pipeline de parsing mediante PyMuPDF (fitz) con validación de capa de texto nativa (rechazo de imágenes escaneadas sin OCR)."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 2.1.2 Filtrado y segmentación estructural: ",
            "text": "Algoritmo de limpieza para descartar secciones accesorias (referencias extensas, agradecimientos) y focalizar la extracción en Discusión, Limitaciones y Trabajos Futuros."
        },
        {
            "type": "bullet_l1",
            "lead": "• 2.2 Chunking jerárquico y cálculo de representaciones densas (Embeddings):",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 2.2.1 Particionamiento contextual: ",
            "text": "Segmentación en bloques de 512 tokens con solapamiento (overlap) de 64 tokens para preservar la continuidad semántica inter-párrafo."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 2.2.2 Vectorización semántica multilingüe: ",
            "text": "Integración del modelo BAAI/bge-m3 para la generación de vectores densos de 1024 dimensiones."
        },
        {
            "type": "bullet_l1",
            "lead": "• 2.3 Arquitectura y configuración de la base de datos vectorial local:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 2.3.1 Despliegue de ChromaDB local: ",
            "text": "Indexación vectorial con índice HNSW y función de distancia coseno para recuperación ultrarrápida (< 80 ms por consulta)."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 2.3.2 Optimización de recuperación top-k: ",
            "text": "Ajuste de hiperparámetros de retrieval y re-ranking de evidencias documentales según relevancia semántica."
        },
        
        # FASE 3
        {
            "type": "heading_fase",
            "lead": "3.0 FASE 3: Automatización del Reporte del Estado del Arte (MES 3)",
            "text": ""
        },
        {
            "type": "bullet_l1",
            "lead": "• 3.1 Fine-Tuning y optimización del LLM local con QLoRA:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 3.1.1 Cuantización en 4 bits (NF4): ",
            "text": "Configuración de Meta-Llama-3.1-8B-Instruct bajo bitsandbytes con precisión mixta bfloat16 para ejecución eficiente en GPU NVIDIA RTX 3060 (12 GB VRAM)."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 3.1.2 Entrenamiento supervisado de adaptadores LoRA: ",
            "text": "Ajuste de matrices q_proj, k_proj, v_proj y o_proj (r=16, α=32, dropout=0.05) especializado en extracción y síntesis de brechas de investigación."
        },
        {
            "type": "bullet_l1",
            "lead": "• 3.2 Orquestación RAG y motor de clasificación tripartita:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 3.2.1 Inyección de prompts contextuales anclados: ",
            "text": "Diseño de plantillas de inferencia con citas textuales explícitas para eliminar el riesgo de alucinación semántica."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 3.2.2 Clasificación tripartita automatizada: ",
            "text": "Etiquetado sistemático de brechas (Resuelve, Resuelve a medias, No resuelve) con justificación argumentativa y trazabilidad DOI."
        },
        {
            "type": "bullet_l1",
            "lead": "• 3.3 Motor de compilación documental en formato Word (.docx):",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 3.3.1 Microservicio de generación python-docx: ",
            "text": "Formateo automatizado de tablas de estado del arte, tipografía institucional normalizada e interlineado académico."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 3.3.2 Exportación directa: ",
            "text": "Compilación del reporte consolidado del estado del arte bajo el estándar TRIPOD-LLM listo para su entrega."
        },
        
        # FASE 4
        {
            "type": "heading_fase",
            "lead": "4.0 FASE 4: Pruebas, Evaluación y Despliegue del Sistema (MES 3)",
            "text": ""
        },
        {
            "type": "bullet_l1",
            "lead": "• 4.1 Pruebas funcionales e integración del software:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 4.1.1 Pruebas unitarias y de integración end-to-end: ",
            "text": "Validación de endpoints REST asíncronos en FastAPI y reactividad de componentes en la interfaz web."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 4.1.2 Validación de restricciones de negocio: ",
            "text": "Verificación del límite de hasta 5 PDFs, validación de cuotas de memoria y gestión de sesiones."
        },
        {
            "type": "bullet_l1",
            "lead": "• 4.2 Evaluación experimental del modelo y métricas de desempeño:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 4.2.1 Cálculo de métricas de clasificación: ",
            "text": "Evaluación del F1-Score (macro y ponderado ≥ 0.82), precisión, recall y matriz de confusión sobre el conjunto de prueba."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 4.2.2 Benchmarking de recursos computacionales: ",
            "text": "Medición de latencia de inferencia (< 3.5 s) y consumo de memoria VRAM (≤ 6.8 GB en RTX 3060)."
        },
        {
            "type": "bullet_l1",
            "lead": "• 4.3 Despliegue del sistema y documentación técnica:",
            "text": ""
        },
        {
            "type": "bullet_l2",
            "lead": "   - 4.3.1 Contenerización y empaquetamiento Docker: ",
            "text": "Configuración de imágenes reproducibles para despliegue ágil en entorno local y servidor cloud."
        },
        {
            "type": "bullet_l2",
            "lead": "   - 4.3.2 Manuales técnicos y documentación final: ",
            "text": "Elaboración del manual de instalación, guía metodológica para investigadores y reporte final de Capstone Project."
        }
    ]
    
    # Insertar párrafos de la EDT antes de p_riesgos
    for item in edt_paragraphs:
        new_p = p_riesgos.insert_paragraph_before()
        if item["type"] == "body":
            format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
            if item.get("lead"):
                add_styled_run(new_p, item["lead"], bold=True, color=RED_COLOR)
            add_styled_run(new_p, item["text"], bold=False, color=None)
        elif item["type"] == "heading_fase":
            format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(10), space_after=Pt(4), line_spacing=1.5)
            add_styled_run(new_p, item["lead"], bold=True, color=RED_COLOR)
        elif item["type"] == "bullet_l1":
            format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(4), space_after=Pt(2), line_spacing=1.5)
            add_styled_run(new_p, item["lead"], bold=True, color=RED_COLOR)
        elif item["type"] == "bullet_l2":
            format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(2), space_after=Pt(4), line_spacing=1.5)
            add_styled_run(new_p, item["lead"], bold=True, color=None) # Negrita negra para subpaquetes
            add_styled_run(new_p, item["text"], bold=False, color=None)
            
    # Párrafo introductorio a la tabla de diccionario WBS
    p_dict_intro = p_riesgos.insert_paragraph_before()
    format_p(p_dict_intro, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(10), space_after=Pt(4), line_spacing=1.5)
    add_styled_run(p_dict_intro, "Diccionario de la EDT (WBS Dictionary / Matriz de Entregables): ", bold=True, color=RED_COLOR)
    add_styled_run(p_dict_intro, "La siguiente matriz sintetiza los entregables clave de cada paquete de trabajo, sus criterios de aceptación técnica y la asignación de responsabilidades:", bold=False, color=None)
    
    # Crear Tabla de Diccionario de EDT (5 columnas x 5 filas)
    tbl_dict = doc.add_table(rows=5, cols=5)
    tbl_dict.style = 'Table Grid'
    tbl_dict.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    dict_col_widths = [Inches(0.9), Inches(1.5), Inches(1.5), Inches(1.7), Inches(0.9)]
    
    dict_data = [
        # Encabezado
        [("Cód. EDT", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Paquete de Trabajo", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Entregable Principal", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Criterio de Aceptación Técnica", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Responsable", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1
        [("1.0", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Recopilación y Preparación de Datos", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Matriz consolidada de 50 brechas y rúbrica de evaluación.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Validación por juicio de expertos con concordancia Kappa κ ≥ 0.75.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Tesista 1 / Asesor", None, False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 2
        [("2.0", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Procesamiento y Vectorización de Datos", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Pipeline PyMuPDF + base vectorial ChromaDB con BAAI/bge-m3.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Recuperación top-k de pasajes de discusión/limitaciones en < 80 ms.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Tesista 2", None, False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 3
        [("3.0", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Automatización de Reporte del Arte", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Kernel QLoRA Llama-3.1-8B (NF4) y compilador python-docx.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Generación del reporte Word formateado con anclaje DOI y 0 alucinaciones.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Tesista 1", None, False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 4
        [("4.0", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Pruebas, Evaluación y Despliegue", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Suite de pruebas, contenedor Docker y reporte experimental.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("F1-Score ponderado ≥ 0.82 y latencia total de inferencia < 3.5 s.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Tesistas 1 y 2", None, False, WD_ALIGN_PARAGRAPH.CENTER)]
    ]
    
    for r_idx, row in enumerate(dict_data):
        for c_idx, val in enumerate(row):
            cell = tbl_dict.cell(r_idx, c_idx)
            cell.width = dict_col_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
            
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            
            text, color, bold, align = val
            p.alignment = align
            size = Pt(9.5) if r_idx > 0 else Pt(10)
            add_styled_run(p, text, bold=bold, color=color, size=size)
            
    # Insertar tbl_dict antes de p_riesgos
    # Para insertar una tabla antes de un párrafo en python-docx:
    # Usamos p_riesgos._element.addprevious(tbl_dict._element)
    p_riesgos._element.addprevious(tbl_dict._element)
    
    # Limpiar párrafos vacíos redundantes justo antes de Plan de Gestión de Riesgos
    # (se revisará en post-proceso)
    
    # Guardar documento
    doc.save(DOC_PATH)
    print("Documento actualizado con éxito con la sección IV.8: Cronograma y EDT completa.")

if __name__ == "__main__":
    main()
