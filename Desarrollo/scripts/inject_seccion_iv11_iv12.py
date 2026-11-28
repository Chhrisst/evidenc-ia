# -*- coding: utf-8 -*-
"""
Script para inyectar y desarrollar:
- IV.11. Presupuesto del proyecto (con tabla formal de recursos valorizados y costo efectivo)
- IV.12. Plan de seguridad (Base de Datos, Aplicación e Infraestructura)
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
ALT_PATH = r"C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT_actualizado.docx"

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

def set_cell_margins(cell, top=80, bottom=80, left=90, right=90):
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
    
    # 1. Localizar los párrafos de inicio y fin
    idx_p_presupuesto = None
    idx_p_calidad = None
    
    for idx, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if "Presupuesto del proyecto" in txt and idx_p_presupuesto is None:
            idx_p_presupuesto = idx
        elif "Plan de Calidad de software" in txt:
            idx_p_calidad = idx
            break
            
    print(f"Límites identificados: Presupuesto=P{idx_p_presupuesto}, Calidad=P{idx_p_calidad}")
    
    # Eliminar todos los párrafos intermedios vacíos y placeholders entre idx_p_presupuesto y idx_p_calidad
    paragraphs_to_remove = [doc.paragraphs[i] for i in range(idx_p_presupuesto + 1, idx_p_calidad)]
    for p in paragraphs_to_remove:
        p_elm = p._element
        p_elm.getparent().remove(p_elm)
        
    p_anchor = doc.paragraphs[idx_p_presupuesto]
    p_calidad = None
    for p in doc.paragraphs:
        if "Plan de Calidad de software" in p.text:
            p_calidad = p
            break
            
    # Formatear título principal IV.11. Presupuesto del proyecto
    p_anchor.clear()
    format_p(p_anchor, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_anchor, "IV.11.  Presupuesto del proyecto", bold=True, color=RED_COLOR)
    
    def ins_p(space_before=Pt(0), space_after=Pt(6)):
        new_p = p_calidad.insert_paragraph_before()
        format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=space_before, space_after=space_after, line_spacing=1.5)
        return new_p

    # Párrafo introductorio de Presupuesto
    p_pre_desc = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_pre_desc, "El presupuesto global del proyecto consolida la totalidad de recursos de hardware, software, servicios de telecomunicaciones y reservas financieras requeridas para el diseño, desarrollo, entrenamiento y evaluación del sistema. Con el propósito de cumplir con la restricción económica institucional de presupuesto limitado, la arquitectura se estructuró sobre tecnologías de código abierto (Open Source) y equipamiento de cómputo propio ya amortizado, transparentando tanto los costos comerciales valorizados como el gasto monetario real desembolsado:", bold=False)

    # Tabla de Presupuesto del Proyecto (5 columnas x 6 filas)
    tbl_presupuesto = doc.add_table(rows=6, cols=5)
    tbl_presupuesto.style = 'Table Grid'
    tbl_presupuesto.alignment = WD_TABLE_ALIGNMENT.CENTER
    pre_widths = [Inches(1.5), Inches(2.3), Inches(0.8), Inches(1.0), Inches(0.9)] # Total 6.5 in

    pre_data = [
        # Encabezado
        [("Categoría / Recurso", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Descripción y Justificación Técnica", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Tipo", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Costo Valorizado (S/.)", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Costo Real (S/.)", True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1: Hardware
        [("Hardware de Cómputo e Inferencia", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Estación de trabajo local: GPU NVIDIA GeForce RTX 3060 (12 GB VRAM), procesador multinúcleo, 16 GB RAM DDR4 y SSD NVMe 1 TB para inferencia y Fine-Tuning QLoRA.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Bienes", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("3,800.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("0.00*", False, WD_ALIGN_PARAGRAPH.RIGHT)],
        # Fila 2: Software
        [("Software y Plataformas Base", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Frameworks y librerías de código abierto: Python 3.10, FastAPI, PyTorch, PyMuPDF, ChromaDB, Hugging Face Transformers, BitsAndBytes y python-docx.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Software", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("0.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("0.00", False, WD_ALIGN_PARAGRAPH.RIGHT)],
        # Fila 3: Conectividad
        [("Conectividad y Redes", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Servicio de acceso a Internet de alta velocidad (reserva de 3 meses) para descarga de datasets de artículos científicos y sincronización de repositorios.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Servicios", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("300.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("0.00*", False, WD_ALIGN_PARAGRAPH.RIGHT)],
        # Fila 4: Contingencia
        [("Fondo de Reserva de Contingencia", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Reserva financiera asignada en el Plan de Riesgos (IV.9.2): Sistema UPS de protección eléctrica, almacenamiento cloud redundante y crédito de respaldo GPU cloud.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Riesgos", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("450.00", False, WD_ALIGN_PARAGRAPH.RIGHT),
         ("450.00", False, WD_ALIGN_PARAGRAPH.RIGHT)],
        # Fila 5: Total
        [("Total General del Proyecto", True, WD_ALIGN_PARAGRAPH.LEFT),
         ("Consolidado general de inversión. (*) Cubierto mediante aportes propios ya existentes y amortizados por los tesistas.", True, WD_ALIGN_PARAGRAPH.LEFT),
         ("Total", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("S/. 4,550.00", True, WD_ALIGN_PARAGRAPH.RIGHT),
         ("S/. 450.00", True, WD_ALIGN_PARAGRAPH.RIGHT)]
    ]

    for r_idx, row in enumerate(pre_data):
        for c_idx, val in enumerate(row):
            cell = tbl_presupuesto.cell(r_idx, c_idx)
            cell.width = pre_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            
            p = cell.paragraphs[0]
            p.clear()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            
            text, bold, align = val
            p.alignment = align
            size = Pt(9) if r_idx == 0 else Pt(8.5)
            color = RED_COLOR if r_idx == 0 else None
            add_styled_run(p, text, bold=bold, color=color, size=size)
            if r_idx == 0:
                set_cell_background(cell, "E0E0E0")

    p_calidad._element.addprevious(tbl_presupuesto._element)

    # -------------------------------------------------------------
    # IV.12. Plan de seguridad
    # -------------------------------------------------------------
    p_sec_main = ins_p(space_before=Pt(14), space_after=Pt(6))
    add_styled_run(p_sec_main, "IV.12.  Plan de seguridad", bold=True, color=RED_COLOR)

    p_sec_intro = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_sec_intro, "El Plan de Seguridad del Sistema define las políticas, controles criptográficos y mecanismos de protección implementados para garantizar la confidencialidad, integridad y disponibilidad de la información procesada. En concordancia con los lineamientos del curso, la seguridad se articula formalmente en tres niveles de defensa técnica: Base de Datos, Aplicación e Infraestructura:", bold=False)

    # Nivel 1: Base de Datos
    p_sec_bd = ins_p(space_before=Pt(8), space_after=Pt(4))
    add_styled_run(p_sec_bd, "A. Plan de Seguridad para la Base de Datos (Database Security)", bold=True, color=RED_COLOR)
    
    p_sec_bd_txt = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_sec_bd_txt, "La solución implementa una arquitectura híbrida de doble base de datos (relacional y vectorial), aplicando los siguientes controles estrictos de seguridad:", bold=False)

    bd_bullets = [
        ("• Almacenamiento seguro de credenciales con hashing irreversible: ",
         "Las contraseñas de los usuarios no se almacenan en texto plano en la base de datos relacional (SQLite / PostgreSQL vía SQLAlchemy ORM). Se implementa el algoritmo de cifrado adaptativo bcrypt con sal (salt) criptográfica individual por usuario y truncamiento estricto a 72 bytes, garantizando inmunidad ante ataques por tablas arcoíris (rainbow tables) o fuerza bruta."),
        ("• Prevención contra inyecciones SQL (SQLi): ",
         "Todas las consultas a las tablas users y analisis_history se gestionan exclusivamente a través del mapeo objeto-relacional (ORM) de SQLAlchemy con sentencias precompiladas y parámetros enlazados, impidiendo cualquier ejecución arbitraria de código SQL malicioso."),
        ("• Aislamiento y privacidad de datos en la base vectorial ChromaDB: ",
         "Los pasajes de texto y embeddings densos (1024 dimensiones con BAAI/bge-m3) de los artículos científicos analizados se indexan de manera local y efímera, segmentados por identificadores de sesión únicos (doc_id). El motor vectorial ChromaDB no expone puertos externos hacia internet, garantizando que los manuscritos inéditos cargados por los tesistas jamás sean accesibles por terceros."),
        ("• Políticas de respaldo y recuperación periódica: ",
         "Se programan copias de seguridad automáticas cifradas del archivo app_data.db y de las colecciones vectoriales para garantizar una rápida restauración en caso de corrupción lógica de datos.")
    ]
    for lead, txt in bd_bullets:
        p_b = ins_p(space_before=Pt(2), space_after=Pt(4))
        add_styled_run(p_b, lead, bold=True, color=RED_COLOR)
        add_styled_run(p_b, txt, bold=False, color=None)

    # Nivel 2: Aplicación
    p_sec_app = ins_p(space_before=Pt(8), space_after=Pt(4))
    add_styled_run(p_sec_app, "B. Plan de Seguridad para la Aplicación (Application Security)", bold=True, color=RED_COLOR)

    p_sec_app_txt = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_sec_app_txt, "La capa de software (backend FastAPI y frontend reactivo) incorpora principios de diseño seguro basados en las directrices OWASP Top 10 y OWASP LLM:", bold=False)

    app_bullets = [
        ("• Control de acceso basado en roles (RBAC) y gestión de sesiones: ",
         "Se implementa un esquema de autenticación que valida los roles de usuario (free, admin). Los endpoints sensibles de la API REST están protegidos mediante dependencias de seguridad y middleware de verificación de sesión."),
        ("• Validación rigurosa de esquemas con Pydantic V2: ",
         "Cada payload recibido por la API pasa por un proceso de sanitización y tipado estricto que rechaza automáticamente datos con formato anómalo, cadenas sobreextendidas o caracteres de escape maliciosos."),
        ("• Sanitización y validación estructural de archivos PDF: ",
         "El módulo de ingesta verifica que los documentos no superen el límite de 25 MB por archivo ni el cupo de 5 documentos por consulta. PyMuPDF valida que el archivo cuente con una estructura PDF válida y capa de texto nativa, rechazando ejecutables camuflados o scripts embebidos en macros de documentos."),
        ("• Protección contra inyecciones indirectas en el LLM (Prompt Injection): ",
         "Para mitigar manipulaciones adversarias donde un PDF intente alterar las instrucciones del sistema, el prompt de inferencia delimita estrictamente el rol del modelo y el bloque de evidencias RAG, prohibiendo al modelo ejecutar comandos externos o ignorar la taxonomía tripartita.")
    ]
    for lead, txt in app_bullets:
        p_b = ins_p(space_before=Pt(2), space_after=Pt(4))
        add_styled_run(p_b, lead, bold=True, color=RED_COLOR)
        add_styled_run(p_b, txt, bold=False, color=None)

    # Nivel 3: Infraestructura
    p_sec_inf = ins_p(space_before=Pt(8), space_after=Pt(4))
    add_styled_run(p_sec_inf, "C. Plan de Seguridad para la Infraestructura (Infrastructure Security)", bold=True, color=RED_COLOR)

    p_sec_inf_txt = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_sec_inf_txt, "La infraestructura física y los entornos de ejecución están protegidos bajo estándares de despliegue seguro:", bold=False)

    inf_bullets = [
        ("• Gestión aislada de secretos mediante variables de entorno: ",
         "Las cadenas de conexión, rutas de modelos y configuraciones sensibles se gestionan exclusivamente a través de variables de entorno (.env) excluidas de los repositorios públicos de código."),
        ("• Despliegue contenerizado en Docker sin privilegios de raíz: ",
         "Los servicios del sistema se ejecutan en contenedores Docker configurados como usuarios sin privilegios administrativos (non-root), mitigando el riesgo de escalamiento de privilegios hacia el sistema operativo anfitrión."),
        ("• Cifrado en tránsito (HTTPS / TLS 1.3): ",
         "Para el despliegue web, todo el tráfico entre el navegador del usuario y la API REST se canaliza a través de un proxy inverso configurado con cifrado SSL/TLS, garantizando la confidencialidad de los datos durante la transmisión."),
        ("• Gobernanza de recursos y protección contra Denegación de Servicio (DoS): ",
         "Se aplican cuotas de memoria máxima (tope de 6.8 GB VRAM en la GPU NVIDIA RTX 3060) y límites de procesamiento concurrente, evitando caídas del sistema por saturación de cómputo local.")
    ]
    for lead, txt in inf_bullets:
        p_b = ins_p(space_before=Pt(2), space_after=Pt(4))
        add_styled_run(p_b, lead, bold=True, color=RED_COLOR)
        add_styled_run(p_b, txt, bold=False, color=None)

    # Ajustar espaciado antes de Plan de Calidad
    format_p(p_calidad, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)

    # Guardar en documento o en archivo alternativo si está bloqueado
    try:
        doc.save(DOC_PATH)
        print("Secciones IV.11 y IV.12 inyectadas exitosamente en:", DOC_PATH)
    except PermissionError:
        doc.save(ALT_PATH)
        print("El documento principal está bloqueado por Word. Se guardó en:", ALT_PATH)

if __name__ == "__main__":
    main()
