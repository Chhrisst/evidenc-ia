# -*- coding: utf-8 -*-
"""
Script para inyectar y completar la sección IV.10 Plan de Gestión de Interesados:
- IV.10. Plan de Gestión de Interesados
  - IV.10.1. Registro de interesados (Tabla formal de 8 columnas completa con tesistas, investigadores y profesionales)
  - IV.10.2. Alcance e impacto del proyecto sobre los interesados (Tabla de 2 columnas completa)
- Limpieza de notas residuales de la plantilla (ej. 'Utilizar formato para un trabajo más ordenado')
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
    
    # 1. Localizar los párrafos clave
    idx_p_interesados = None
    idx_p_reg = None
    idx_p_impacto = None
    idx_p_presupuesto = None
    
    for idx, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if "Plan de Gestión de Interesados" in txt or "Plan de Gestion de Interesados" in txt:
            idx_p_interesados = idx
        elif txt == "Registro de interesados":
            idx_p_reg = idx
        elif "Alcance e impacto del proyecto sobre los interesados" in txt:
            idx_p_impacto = idx
        elif "Presupuesto del proyecto" in txt:
            idx_p_presupuesto = idx
            break
            
    print(f"Párrafos identificados: Interesados={idx_p_interesados}, Registro={idx_p_reg}, Impacto={idx_p_impacto}, Presupuesto={idx_p_presupuesto}")
    
    # Formatear título principal IV.10. Plan de Gestión de Interesados
    p_main = doc.paragraphs[idx_p_interesados]
    p_main.clear()
    format_p(p_main, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_main, "IV.10.  Plan de Gestión de Interesados", bold=True, color=RED_COLOR)
    
    # Párrafo introductorio general
    # Insertar antes de idx_p_reg
    p_reg = doc.paragraphs[idx_p_reg]
    p_intro = p_reg.insert_paragraph_before()
    format_p(p_intro, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_intro, "El Plan de Gestión de Interesados (Stakeholders) identifica a las personas, grupos u organizaciones que interactúan con el artefacto tecnológico o cuyos intereses se ven impactados por los resultados del proyecto. Su gestión sistemática garantiza una retroalimentación continua (Human-in-the-Loop) y facilita la adopción efectiva del sistema en el ámbito académico y científico.", bold=False)
    
    # Formatear subtítulo IV.10.1. Registro de interesados
    p_reg.clear()
    format_p(p_reg, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(10), space_after=Pt(4), line_spacing=1.5)
    add_styled_run(p_reg, "IV.10.1.  Registro de interesados", bold=True, color=RED_COLOR)
    
    # Reemplazar el placeholder de registro (párrafo siguiente)
    # Localizar el párrafo con 'En esta sección se incluyen...'
    for p in doc.paragraphs:
        if "En esta sección se incluyen los datos recopilados" in p.text or "En esta seccion se incluyen los datos recopilados" in p.text:
            p.clear()
            format_p(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
            add_styled_run(p, "A continuación, se documenta la caracterización de los interesados clave del proyecto, evaluando su nivel de interés, grado de influencia y postura estratégica frente al artefacto:", bold=False)
            break
            
    # Llenar Table 8 (Registro de interesados: 8 columnas)
    t_reg = doc.tables[8]
    # Si la tabla tiene menos filas de las necesarias (necesitamos encabezado + 5 interesados = 6 filas)
    while len(t_reg.rows) < 6:
        t_reg.add_row()
        
    reg_widths = [Inches(1.1), Inches(1.0), Inches(0.9), Inches(1.4), Inches(0.6), Inches(0.5), Inches(0.5), Inches(0.5)] # Total 6.5 in
    
    reg_data = [
        # Encabezado
        [("Nombre", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Puesto / Org. / Empresa", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Rol en el proyecto", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Requisitos / Expectativas", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Fase de mayor interés", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Partidario / Neutral / Reticente", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Grado de influencia", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Grado de interés", True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1: Asesor
        [("Dr. Ing. Denis Christian Ovalle Paulino", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Docente Asesor Metodológico / UPN", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Asesor y Validador del Proyecto", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Rigor en metodología DSRM, citas trazables con DOI y cero alucinaciones.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Todas las fases", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Partidario", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 2: Christian Beteta
        [("Christian Oneill Beteta Jimenez", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Tesista e Investigador / UPN", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Líder de Desarrollo y Machine Learning", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Despliegue funcional de RAG, convergencia QLoRA en RTX 3060 y F1 ≥ 0.82.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Todas las fases", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Partidario", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 3: Ugo Atoche
        [("Ugo Yuan Atoche Paredes", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Tesista e Investigador / UPN", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Desarrollador de Datos y Pruebas", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Extracción limpia de corpus PDF, indexación ChromaDB y reactividad en UI web.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Todas las fases", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Partidario", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 4: Estudiantes, Investigadores y Profesionales
        [("Estudiantes Tesistas, Investigadores y Profesionales Académicos", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Usuarios Finales / Comunidad Científica", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Beneficiarios y Evaluadores Externos", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Interfaz web intuitiva, carga simple de hasta 5 PDFs, detección certera de brechas y reporte Word (.docx) descargable.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Fases 3 y 4", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Partidario", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Medio", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 5: Jurado
        [("Comité de Grados y Jurado Calificador", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Evaluadores Académicos / Facultad de Ingeniería UPN", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Jurado Calificador de Tesis", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Rigor científico, evidencia empírica reproducible y cumplimiento de rúbricas institucionales.", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Fase 4", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Neutral", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alto", False, WD_ALIGN_PARAGRAPH.CENTER)]
    ]
    
    for r_idx, row in enumerate(reg_data):
        for c_idx, val in enumerate(row):
            cell = t_reg.cell(r_idx, c_idx)
            cell.width = reg_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            
            p = cell.paragraphs[0]
            p.clear()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            
            text, bold, align = val
            p.alignment = align
            size = Pt(8.5) if r_idx == 0 else Pt(8)
            color = RED_COLOR if r_idx == 0 else None
            add_styled_run(p, text, bold=bold, color=color, size=size)
            if r_idx == 0:
                set_cell_background(cell, "E0E0E0")
                
    # -------------------------------------------------------------
    # Formatear IV.10.2. Alcance e impacto del proyecto sobre los interesados
    # -------------------------------------------------------------
    p_imp = None
    for p in doc.paragraphs:
        if "Alcance e impacto del proyecto sobre los interesados" in p.text:
            p_imp = p
            break
            
    p_imp.clear()
    format_p(p_imp, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(12), space_after=Pt(4), line_spacing=1.5)
    add_styled_run(p_imp, "IV.10.2.  Alcance e impacto del proyecto sobre los interesados", bold=True, color=RED_COLOR)
    
    # Párrafo descriptivo de impacto
    # Insertar antes de la tabla 9
    t_imp = doc.tables[9]
    p_imp_desc = p_imp._element.addnext(parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:jc w:val="both"/><w:spacing w:before="0" w:after="120" w:line="360" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="22"/></w:rPr><w:t>A continuación, se detalla el impacto directo y las transformaciones operativas que genera la implementación del artefacto tecnológico para cada grupo de interesados:</w:t></w:r></w:p>'))
    
    # Llenar Table 9 (Alcance e Impacto: 2 columnas x 5 filas)
    while len(t_imp.rows) < 5:
        t_imp.add_row()
        
    imp_widths = [Inches(2.2), Inches(4.3)] # Total 6.5 in
    
    imp_data = [
        # Encabezado
        [("Nombre / Grupo / Interesado", True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Descripción del impacto que significa el proyecto", True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1: Docentes
        [("Docentes Asesores y Revisores de Tesis", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Optimiza en más del 80% el tiempo de revisión metodológica de estados del arte, proveyendo un mecanismo automatizado y objetivo para auditar si las brechas planteadas por los tesistas cuentan con respaldo empírico en la literatura indexada.", False, WD_ALIGN_PARAGRAPH.JUSTIFY)],
        # Fila 2: Estudiantes, Investigadores y Profesionales
        [("Estudiantes Tesistas, Investigadores y Profesionales Académicos", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Reduce drásticamente de 40-80 horas a menos de 15 minutos el tiempo dedicado a la búsqueda y contraste de limitaciones en papers científicos, asegurando la formulación de vacíos de conocimiento válidos y evitando el rechazo de planes de investigación.", False, WD_ALIGN_PARAGRAPH.JUSTIFY)],
        # Fila 3: Jurado
        [("Comité de Grados y Títulos / Jurado Calificador", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Dispone de un informe estructurado bajo directrices TRIPOD-LLM con trazabilidad verificable mediante identificadores DOI y cuartiles Scimago, elevando el estándar de calidad y originalidad de las tesis aprobadas.", False, WD_ALIGN_PARAGRAPH.JUSTIFY)],
        # Fila 4: Universidad
        [("Institución Universitaria (UPN) y Centros de Investigación", False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Demuestra la viabilidad de implementar artefactos de Inteligencia Artificial Generativa local con costo operativo de cero ($0), garantizando la soberanía de los datos académicos inéditos y sentando un precedente de innovación tecnológica en ingeniería de sistemas.", False, WD_ALIGN_PARAGRAPH.JUSTIFY)]
    ]
    
    for r_idx, row in enumerate(imp_data):
        for c_idx, val in enumerate(row):
            cell = t_imp.cell(r_idx, c_idx)
            cell.width = imp_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            
            p = cell.paragraphs[0]
            p.clear()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            
            text, bold, align = val
            p.alignment = align
            size = Pt(9.5) if r_idx == 0 else Pt(9)
            color = RED_COLOR if r_idx == 0 else None
            add_styled_run(p, text, bold=bold, color=color, size=size)
            if r_idx == 0:
                set_cell_background(cell, "E0E0E0")
                
    # -------------------------------------------------------------
    # Limpieza de textos residuales de la plantilla
    # -------------------------------------------------------------
    for p in doc.paragraphs:
        if "Utilizar formato para un trabajo más ordenado" in p.text or "Utilizar formato para un trabajo mas ordenado" in p.text:
            p_elm = p._element
            p_elm.getparent().remove(p_elm)
            print("Eliminado texto residual: 'Utilizar formato para un trabajo más ordenado'")
            break

    doc.save(DOC_PATH)
    print("Sección IV.10 (Interesados) actualizada e inyectada con éxito en:", DOC_PATH)

if __name__ == "__main__":
    main()
