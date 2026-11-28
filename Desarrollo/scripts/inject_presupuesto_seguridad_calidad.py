# -*- coding: utf-8 -*-
"""
Script para inyectar y actualizar con total rigor académico y técnico:
1. IV.11. Presupuesto del proyecto (precios exactos del usuario, Oracle Cloud a S/ 0.00 Always Free)
2. IV.12. Plan de seguridad (Base de Datos, Aplicación e Infraestructura bajo OWASP Top 10 y OWASP LLM)
3. IV.13. Plan de Calidad de software (tabla existente Table 10 completada con estándares ISO/IEC 25010, 25059, pytest, selenium, métricas de IA)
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

def set_cell_margins(cell, top=70, bottom=70, left=80, right=80):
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
    
    # -------------------------------------------------------------------------
    # 1. Localizar los párrafos de Presupuesto, Seguridad y Calidad
    # -------------------------------------------------------------------------
    idx_presupuesto = None
    idx_seguridad = None
    idx_calidad = None
    
    for idx, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if "Presupuesto del proyecto" in txt and idx_presupuesto is None:
            idx_presupuesto = idx
        elif "Plan de seguridad" in txt and idx_seguridad is None:
            idx_seguridad = idx
        elif "Plan de Calidad de software" in txt:
            idx_calidad = idx
            break
            
    print(f"Párrafos base: Presupuesto=P{idx_presupuesto}, Seguridad=P{idx_seguridad}, Calidad=P{idx_calidad}")
    
    # Eliminar párrafos vacíos y placeholders entre idx_presupuesto y idx_calidad
    # dejando solo los párrafos clave
    paragraphs_to_remove = [doc.paragraphs[i] for i in range(idx_presupuesto + 1, idx_calidad)]
    for p in paragraphs_to_remove:
        p_elm = p._element
        p_elm.getparent().remove(p_elm)
        
    p_anchor_pre = doc.paragraphs[idx_presupuesto]
    p_calidad = None
    for p in doc.paragraphs:
        if "Plan de Calidad de software" in p.text:
            p_calidad = p
            break
            
    def ins_p_before_calidad(space_before=Pt(0), space_after=Pt(6)):
        new_p = p_calidad.insert_paragraph_before()
        format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=space_before, space_after=space_after, line_spacing=1.5)
        return new_p

    # -------------------------------------------------------------------------
    # 2. IV.11. Presupuesto del proyecto (con precios exactos de los tesistas)
    # -------------------------------------------------------------------------
    p_anchor_pre.clear()
    format_p(p_anchor_pre, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_anchor_pre, "IV.11.  Presupuesto del proyecto", bold=True, color=RED_COLOR)
    
    p_pre_desc = ins_p_before_calidad(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_pre_desc, "El presupuesto global del proyecto detalla los recursos de hardware, conectividad y servicios necesarios para el desarrollo y despliegue del sistema. En concordancia con la restricción económica institucional de costo cero en licenciamiento, la arquitectura aprovecha componentes de cómputo propio y el nivel gratuito de servicios en la nube (Oracle Cloud Always Free Tier), transparentando el valor comercial de los recursos amortizados frente al gasto financiero real requerido:", bold=False)

    # Tabla de Presupuesto (5 columnas x 6 filas)
    tbl_pre = doc.add_table(rows=6, cols=5)
    tbl_pre.style = 'Table Grid'
    tbl_pre.alignment = WD_TABLE_ALIGNMENT.CENTER
    pre_widths = [Inches(1.8), Inches(1.0), Inches(1.0), Inches(1.1), Inches(1.6)] # Total 6.5 in

    pre_data = [
        # Encabezado
        [("Tipo / Recurso", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Costo Unitario", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Costo Total", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Gasto Real", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Observación y Justificación", True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1: GPU
        [("Tarjeta de Video GPU NVIDIA RTX 3060 12GB VRAM", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("S/ 1,450.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 1,450.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 0.00*", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("Hardware propio amortizado para inferencia y Fine-Tuning local (QLoRA).", False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila 2: RAM
        [("Memoria RAM 16GB DDR4", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("S/ 180.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 180.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 0.00*", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("Hardware propio para ejecución del backend y caching de vectores.", False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila 3: Oracle Cloud
        [("Oracle Cloud VPS", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("S/ 0.00 (Mensual)", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 0.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 0.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("Despliegue web bajo el programa Oracle Cloud Always Free Tier (Costo Cero).", False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila 4: Dominio
        [("Dominio web (.pe, .com)", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("S/ 45.00 (Anual)", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 45.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 45.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("Registro anual de dominio para acceso público seguro vía protocolo HTTPS.", False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila 5: Total
        [("Total General del Proyecto", True, WD_ALIGN_PARAGRAPH.LEFT),
         ("—", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("S/ 1,675.00", True, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/ 45.00", True, WD_ALIGN_PARAGRAPH.RIGHT),
         ("(*) Recursos aportados por el equipo. Gasto efectivo total a desembolsar: S/ 45.00.", True, WD_ALIGN_PARAGRAPH.LEFT)]
    ]

    for r_idx, row in enumerate(pre_data):
        for c_idx, val in enumerate(row):
            cell = tbl_pre.cell(r_idx, c_idx)
            cell.width = pre_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=70, bottom=70, left=70, right=70)
            
            p = cell.paragraphs[0]
            p.clear()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            
            text, bold, align = val
            p.alignment = align
            size = Pt(8.5) if r_idx > 0 else Pt(9)
            color = RED_COLOR if r_idx == 0 else None
            add_styled_run(p, text, bold=bold, color=color, size=size)
            if r_idx == 0:
                set_cell_background(cell, "E0E0E0")

    p_calidad._element.addprevious(tbl_pre._element)

    # -------------------------------------------------------------------------
    # 3. IV.12. Plan de seguridad (Base de Datos, Aplicación e Infraestructura)
    # -------------------------------------------------------------------------
    p_sec_main = ins_p_before_calidad(space_before=Pt(14), space_after=Pt(6))
    add_styled_run(p_sec_main, "IV.12.  Plan de seguridad", bold=True, color=RED_COLOR)

    p_sec_intro = ins_p_before_calidad(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_sec_intro, "El Plan de Seguridad del Sistema define las directrices y salvaguardas técnicas implementadas para preservar la confidencialidad, integridad y disponibilidad del artefacto. En concordancia con los requerimientos metodológicos del curso, la seguridad se articula formalmente en tres niveles de defensa técnica: Base de Datos, Aplicación e Infraestructura:", bold=False)

    # Nivel A: Base de Datos
    p_sec_bd = ins_p_before_calidad(space_before=Pt(8), space_after=Pt(4))
    add_styled_run(p_sec_bd, "A. Plan de Seguridad para la Base de Datos (Database Security)", bold=True, color=RED_COLOR)
    
    bd_bullets = [
        ("• Almacenamiento seguro de credenciales con hashing bcrypt: ",
         "Las contraseñas de los usuarios en la base de datos relacional (SQLite / PostgreSQL vía SQLAlchemy ORM) son protegidas mediante hashing irreversible con el algoritmo adaptativo bcrypt con sal (salt) aleatoria individual, garantizando protección absoluta frente a ataques por tablas arcoíris o filtraciones."),
        ("• Prevención contra inyección SQL (SQLi): ",
         "Todas las operaciones CRUD sobre las tablas users y analisis_history se ejecutan exclusivamente a través del ORM de SQLAlchemy con consultas parametrizadas, impidiendo cualquier ejecución arbitraria de sentencias SQL maliciosas."),
        ("• Aislamiento y privacidad de datos en ChromaDB: ",
         "La base de datos vectorial ChromaDB opera localmente sin exponer puertos de red externos hacia internet. Los fragmentos y embeddings de los artículos PDF se indexan bajo colecciones aisladas por sesión de análisis (doc_id), garantizando la confidencialidad de manuscritos no publicados."),
        ("• Respaldo y recuperación de datos: ",
         "Se aplican políticas de respaldo periódico automatizado sobre el archivo app_data.db y los checkpoints de los adaptadores LoRA para prevenir la pérdida de datos ante fallos físicos.")
    ]
    for lead, txt in bd_bullets:
        p_b = ins_p_before_calidad(space_before=Pt(2), space_after=Pt(4))
        add_styled_run(p_b, lead, bold=True, color=RED_COLOR)
        add_styled_run(p_b, txt, bold=False, color=None)

    # Nivel B: Aplicación
    p_sec_app = ins_p_before_calidad(space_before=Pt(8), space_after=Pt(4))
    add_styled_run(p_sec_app, "B. Plan de Seguridad para la Aplicación (Application Security)", bold=True, color=RED_COLOR)

    app_bullets = [
        ("• Control de acceso basado en roles (RBAC) y autenticación: ",
         "La API REST implementa autenticación segura mediante tokens de sesión, validando los privilegios de los usuarios (roles free y admin) antes de autorizar endpoints sensibles de análisis."),
        ("• Validación y sanitización estricta con Pydantic V2: ",
         "Cada petición entrante al backend en FastAPI es validada rigurosamente mediante esquemas tipados que descartan cadenas sobreextendidas, cargas malformadas y caracteres de escape peligrosos."),
        ("• Sanitización y validación estructural de archivos PDF: ",
         "El módulo de ingesta verifica que cada archivo no supere los 25 MB y que el lote no exceda de 5 documentos. PyMuPDF valida que la capa de texto sea nativa y legible, rechazando archivos corruptos o ejecutables camuflados."),
        ("• Mitigación contra Prompt Injection (OWASP LLM Top 10): ",
         "El prompt de inferencia delimita de forma estricta el contexto RAG y las instrucciones del sistema, impidiendo que el texto de un PDF intente secuestrar el comportamiento del modelo o ejecutar comandos no autorizados.")
    ]
    for lead, txt in app_bullets:
        p_b = ins_p_before_calidad(space_before=Pt(2), space_after=Pt(4))
        add_styled_run(p_b, lead, bold=True, color=RED_COLOR)
        add_styled_run(p_b, txt, bold=False, color=None)

    # Nivel C: Infraestructura
    p_sec_inf = ins_p_before_calidad(space_before=Pt(8), space_after=Pt(4))
    add_styled_run(p_sec_inf, "C. Plan de Seguridad para la Infraestructura (Infrastructure Security)", bold=True, color=RED_COLOR)

    inf_bullets = [
        ("• Gestión de secretos y variables de entorno: ",
         "Las contraseñas de administración, rutas de bases de datos y configuraciones críticas se almacenan en variables de entorno protegidas (.env) excluidas del control de versiones."),
        ("• Despliegue contenerizado en Docker sin privilegios de raíz: ",
         "Los microservicios web y de backend se ejecutan en contenedores Docker como usuarios no administrativos (non-root), mitigando vectores de ataque sobre el sistema operativo anfitrión."),
        ("• Cifrado en tránsito (HTTPS / TLS 1.3): ",
         "El tráfico web entre los clientes y el servidor en Oracle Cloud VPS está protegido mediante proxy inverso con certificados SSL/TLS automáticos, cifrando toda la información transmitida."),
        ("• Gobernanza de recursos y protección contra saturación (DoS): ",
         "Se configuran límites de concurrencia y un tope estricto de consumo de memoria de video (~6.8 GB VRAM en la GPU local) para evitar la degradación del servicio por agotamiento de recursos.")
    ]
    for lead, txt in inf_bullets:
        p_b = ins_p_before_calidad(space_before=Pt(2), space_after=Pt(4))
        add_styled_run(p_b, lead, bold=True, color=RED_COLOR)
        add_styled_run(p_b, txt, bold=False, color=None)

    # -------------------------------------------------------------------------
    # 4. IV.13. Plan de Calidad de software (Actualización completa de Table 10)
    # -------------------------------------------------------------------------
    p_calidad.clear()
    format_p(p_calidad, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_calidad, "IV.13.  Plan de Calidad de software", bold=True, color=RED_COLOR)

    # Localizar Table 10 (la última tabla en el documento)
    t_cal = doc.tables[-1]
    print(f"Actualizando tabla de calidad: {len(t_cal.rows)} filas x {len(t_cal.columns)} columnas")

    # Mapeo de contenidos fila por fila para la tabla de calidad (2 columnas)
    calidad_row_updates = {
        # Fila 1: Objetivo
        1: ("Garantizar que el software cumpla con los requisitos funcionales, no funcionales (rendimiento, seguridad, usabilidad) y de confiabilidad científica (anclaje factual sin alucinaciones), aplicando buenas prácticas de ingeniería de calidad bajo estándares internacionales.",
            "Garantizar que el software cumpla con los requisitos funcionales, no funcionales (rendimiento, seguridad, usabilidad) y de confiabilidad científica (anclaje factual sin alucinaciones), aplicando buenas prácticas de ingeniería de calidad bajo estándares internacionales."),
        # Fila 4: Estándar 1
        4: ("ISO/IEC 25010", "Evaluación de calidad del producto software: adecuación funcional, eficiencia de desempeño, usabilidad y fiabilidad."),
        # Fila 5: Estándar 2 (nueva)
        5: ("ISO/IEC 25059", "Estándar de calidad para sistemas con Inteligencia Artificial: robustez del modelo, transparencia y explicabilidad."),
        # Fila 7: Procesos de Calidad
        7: ("✓ Pruebas de software: Unitarias, de integración, de aceptación de usuario y de rendimiento concurrente.",
            "✓ Auditoría continua de Inteligencia Artificial: Control de convergencia de entrenamiento QLoRA y validación de anclaje de citas DOI."),
        # Fila 10: Rol 1
        10: ("Líder de Calidad y Machine Learning (Christian Beteta)", "Supervisa el cumplimiento del plan de pruebas, audita el F1-Score del modelo y verifica la ausencia de alucinaciones en los reportes generados."),
        # Fila 11: Rol 2 (nueva)
        11: ("Responsable de Calidad de Software y Datos (Ugo Atoche)", "Diseña y ejecuta las pruebas de integración backend/frontend, valida la integridad de los PDFs cargados y monitorea los tiempos de respuesta."),
        # Fila 14: Herramienta 1 (Corrección: Pytest para unitarias)
        14: ("Pytest", "Pruebas Unitarias y de Integración: Validación automatizada de endpoints en FastAPI, parsing de PyMuPDF y esquemas Pydantic V2."),
        # Fila 15: Herramienta 2 (Selenium para E2E)
        15: ("Selenium / Cypress", "Pruebas de Interfaz y Aceptación (E2E): Automatización de flujos de usuario en la plataforma web (carga de PDFs y descarga de Word)."),
        # Fila 16: Herramienta 3 (Scikit-learn para IA)
        16: ("Scikit-learn / Locust", "Evaluación de Métricas de IA (F1-Score, Precisión, Recall) y pruebas de rendimiento/latencia de la API REST."),
        # Fila 19: Métrica 1
        19: ("F1-Score del Clasificador Tripartita", "≥ 0.82 (Macro y Ponderado) en conjunto de prueba validado"),
        # Fila 20: Métrica 2
        20: ("Tasa de Fidelidad Factual (Anti-Alucinación)", "≥ 95% de citas textuales y DOI exactos verificados"),
        # Fila 21: Métrica 3
        21: ("Latencia de Inferencia en GPU Local", "< 3.5 segundos por segmento de análisis procesado"),
        # Fila 24: Riesgo 1
        24: ("Baja cobertura de pruebas de software", "Ejecución automatizada de suite de pruebas con pytest-cov (cobertura ≥ 80%)."),
        # Fila 25: Riesgo 2
        25: ("Alucinación semántica o citas apócrifas del LLM", "Restricción factual mediante pipeline RAG (BAAI/bge-m3) y validación Human-in-the-Loop."),
        # Fila 26: Riesgo 3
        26: ("Desbordamiento de VRAM durante inferencia", "Cuantización estricta a 4 bits (NF4) y límite operativo de hasta 5 PDFs por consulta.")
    }

    for r_idx, (col0_txt, col1_txt) in calidad_row_updates.items():
        if r_idx < len(t_cal.rows):
            cell0 = t_cal.cell(r_idx, 0)
            cell1 = t_cal.cell(r_idx, 1)
            
            cell0.width = Inches(2.3)
            cell1.width = Inches(4.2)
            
            p0 = cell0.paragraphs[0]
            p0.clear()
            p0.paragraph_format.space_before = Pt(0)
            p0.paragraph_format.space_after = Pt(0)
            p0.paragraph_format.line_spacing = 1.15
            add_styled_run(p0, col0_txt, bold=False, size=Pt(9))
            
            p1 = cell1.paragraphs[0]
            p1.clear()
            p1.paragraph_format.space_before = Pt(0)
            p1.paragraph_format.space_after = Pt(0)
            p1.paragraph_format.line_spacing = 1.15
            add_styled_run(p1, col1_txt, bold=False, size=Pt(9))
            
            set_cell_margins(cell0, top=60, bottom=60, left=70, right=70)
            set_cell_margins(cell1, top=60, bottom=60, left=70, right=70)

    # Limpiar párrafos vacíos redundantes posteriores a la tabla de calidad
    # Localizar párrafo de 'METODOLOGÍA DE DESARROLLO A UTILIZAR'
    for p in doc.paragraphs:
        if "METODOLOGÍA DE DESARROLLO A UTILIZAR" in p.text or "METODOLOGIA DE DESARROLLO A UTILIZAR" in p.text:
            format_p(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)
            break

    doc.save(DOC_PATH)
    print("Documento actualizado con éxito con IV.11 Presupuesto, IV.12 Seguridad y IV.13 Calidad en:", DOC_PATH)

if __name__ == "__main__":
    main()
