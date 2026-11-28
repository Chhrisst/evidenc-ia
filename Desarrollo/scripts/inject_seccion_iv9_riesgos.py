# -*- coding: utf-8 -*-
"""
Script para inyectar la sección IV.9:
- IV.9. Plan de Gestión de Riesgos
  - IV.9.1. Roles y Responsabilidades (con tabla formal)
  - IV.9.2. Presupuesto para la Gestión de Riesgos (con tabla de contingencia)
  - IV.9.3. Matriz de Riesgos (con tabla completa de evaluación y mitigación)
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
    
    # 1. Localizar los párrafos de inicio y fin de la sección de riesgos
    idx_start = None
    idx_end = None
    
    for idx, p in enumerate(doc.paragraphs):
        if "Plan de Gestión de Riesgos" in p.text or "Plan de Gestion de Riesgos" in p.text:
            idx_start = idx
        elif "Plan de Gestión de Interesados" in p.text or "Plan de Gestion de Interesados" in p.text:
            idx_end = idx
            break
            
    if idx_start is None or idx_end is None:
        raise ValueError(f"No se encontraron los límites: start={idx_start}, end={idx_end}")
        
    print(f"Límites identificados: start=P{idx_start} ({doc.paragraphs[idx_start].text}), end=P{idx_end} ({doc.paragraphs[idx_end].text})")
    
    # Vamos a eliminar los párrafos antiguos entre idx_start y idx_end
    # Y dejar solo un párrafo ancla para insertar nuestro contenido
    p_anchor = doc.paragraphs[idx_start]
    
    # Recolectar párrafos intermedios a eliminar
    # [idx_start + 1 ... idx_end - 1]
    paragraphs_to_remove = [doc.paragraphs[i] for i in range(idx_start + 1, idx_end)]
    for p in paragraphs_to_remove:
        p_elm = p._element
        p_elm.getparent().remove(p_elm)
        
    # Ahora p_anchor es P284. Lo formateamos como IV.9. Plan de Gestión de Riesgos
    p_anchor.clear()
    format_p(p_anchor, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(12), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p_anchor, "IV.9.  Plan de Gestión de Riesgos", bold=True, color=RED_COLOR)
    
    # Localizar el párrafo de Interesados que ahora sigue a p_anchor
    p_interesados = None
    for idx, p in enumerate(doc.paragraphs):
        if "Plan de Gestión de Interesados" in p.text or "Plan de Gestion de Interesados" in p.text:
            p_interesados = p
            break
            
    # Función auxiliar para insertar párrafos antes de p_interesados
    def ins_p(space_before=Pt(0), space_after=Pt(6)):
        new_p = p_interesados.insert_paragraph_before()
        format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=space_before, space_after=space_after, line_spacing=1.5)
        return new_p

    # Párrafo introductorio de Gestión de Riesgos
    p_intro = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_intro, "El Plan de Gestión de Riesgos establece el marco metodológico para identificar, analizar, monitorear y mitigar las incertidumbres técnicas, operativas y metodológicas que podrían incidir negativamente en los objetivos de alcance, tiempo y calidad del proyecto. Su formulación se fundamenta en los lineamientos del estándar PMBOK del Project Management Institute (PMI) y los principios de la metodología DSRM (Design Science Research Methodology), garantizando la continuidad operativa y la rigurosidad científica de la solución.", bold=False)

    # -------------------------------------------------------------
    # IV.9.1. Roles y Responsabilidades
    # -------------------------------------------------------------
    p_h1 = ins_p(space_before=Pt(10), space_after=Pt(4))
    add_styled_run(p_h1, "IV.9.1. Roles y Responsabilidades", bold=True, color=RED_COLOR)

    p_desc1 = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_desc1, "Se definen los integrantes del equipo encargados de liderar, ejecutar y apoyar la gestión de riesgos a lo largo del ciclo de vida del proyecto, estableciendo con precisión las funciones y responsabilidades asignadas:", bold=False)

    # Tabla de Roles y Responsabilidades (3 columnas x 4 filas)
    tbl_roles = doc.add_table(rows=4, cols=3)
    tbl_roles.style = 'Table Grid'
    tbl_roles.alignment = WD_TABLE_ALIGNMENT.CENTER
    roles_widths = [Inches(1.8), Inches(1.8), Inches(2.9)] # Total: 6.5 in

    roles_data = [
        # Encabezado
        [("INTEGRANTE", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("ROL", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("DESCRIPCION", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1
        [("Ugo Yuan Atoche Paredes", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Apoyador del Proyecto / Ejecutor de Riesgos", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Apoya y da soporte en la identificación, ejecución y seguimiento operativo de las acciones de mitigación de riesgos técnicos, de datos y de infraestructura local.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila 2
        [("Christian Oneill Beteta Jimenez", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Líder de Gestión de Riesgos", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Responsable de planificar, coordinar, priorizar y supervisar el análisis cualitativo y cuantitativo de riesgos, aprobando las estrategias de mitigación y los planes de contingencia.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # Fila 3
        [("Dr. Ing. Denis Christian Ovalle Paulino", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Asesor del Proyecto / Supervisor Metodológico", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Supervisa la coherencia metodológica de las respuestas a riesgos y valida la viabilidad académica e institucional de los entregables y contingencias.", None, False, WD_ALIGN_PARAGRAPH.LEFT)]
    ]

    for r_idx, row in enumerate(roles_data):
        for c_idx, val in enumerate(row):
            cell = tbl_roles.cell(r_idx, c_idx)
            cell.width = roles_widths[c_idx]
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

    # Insertar tbl_roles antes de p_interesados
    p_interesados._element.addprevious(tbl_roles._element)

    # -------------------------------------------------------------
    # IV.9.2. Presupuesto
    # -------------------------------------------------------------
    p_h2 = ins_p(space_before=Pt(12), space_after=Pt(4))
    add_styled_run(p_h2, "IV.9.2. Presupuesto para la Gestión de Riesgos", bold=True, color=RED_COLOR)

    p_desc2 = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_desc2, "Para salvaguardar la ejecución ininterrumpida del proyecto sin quebrantar la restricción económica de costo cero en herramientas base, se establece una reserva financiera de contingencia. Este presupuesto se encuentra destinado exclusivamente a mitigar riesgos de hardware, suministro eléctrico y disponibilidad de almacenamiento redundante:", bold=False)

    # Tabla de Presupuesto (4 columnas x 5 filas)
    tbl_presupuesto = doc.add_table(rows=5, cols=4)
    tbl_presupuesto.style = 'Table Grid'
    tbl_presupuesto.alignment = WD_TABLE_ALIGNMENT.CENTER
    presupuesto_widths = [Inches(1.8), Inches(2.5), Inches(1.2), Inches(1.0)]

    presupuesto_data = [
        # Encabezado
        [("Ítem / Recurso de Contingencia", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Descripción y Justificación Técnica", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Tipo de Reserva", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Monto (S/.)", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)],
        # Fila 1
        [("Sistema de Respaldo Eléctrico (UPS)", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Protección ante cortes intempestivos de energía durante las fases de inferencia local y guardado de checkpoints del modelo.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Técnica", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("250.00", None, False, WD_ALIGN_PARAGRAPH.RIGHT)],
        # Fila 2
        [("Almacenamiento Cloud Redundante", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Respaldo externo cifrado para el corpus de 50 artículos, base vectorial ChromaDB y adaptadores LoRA entrenados.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Datos", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("80.00", None, False, WD_ALIGN_PARAGRAPH.RIGHT)],
        # Fila 3
        [("Crédito de Respaldo GPU Cloud", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Reserva de computación en la nube (RunPod / Modal) para inferencias urgentes en caso de falla crítica en la GPU física local.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Operativa", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("120.00", None, False, WD_ALIGN_PARAGRAPH.RIGHT)],
        # Fila 4 (Total)
        [("Total Presupuesto de Contingencia", None, True, WD_ALIGN_PARAGRAPH.LEFT),
         ("Fondo total de contingencia asignado a la mitigación proactiva de riesgos del proyecto.", None, True, WD_ALIGN_PARAGRAPH.LEFT),
         ("Fondo Global", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("S/. 450.00", None, True, WD_ALIGN_PARAGRAPH.RIGHT)]
    ]

    for r_idx, row in enumerate(presupuesto_data):
        for c_idx, val in enumerate(row):
            cell = tbl_presupuesto.cell(r_idx, c_idx)
            cell.width = presupuesto_widths[c_idx]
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

    # Insertar tbl_presupuesto antes de p_interesados
    p_interesados._element.addprevious(tbl_presupuesto._element)

    # -------------------------------------------------------------
    # IV.9.3. Matriz de riesgos
    # -------------------------------------------------------------
    p_h3 = ins_p(space_before=Pt(12), space_after=Pt(4))
    add_styled_run(p_h3, "IV.9.3. Matriz de Riesgos", bold=True, color=RED_COLOR)

    p_desc3 = ins_p(space_before=Pt(0), space_after=Pt(6))
    add_styled_run(p_desc3, "La Matriz de Riesgos sintetiza los eventos adversos identificados, evaluando su probabilidad de ocurrencia (P: Baja, Media, Alta) y su nivel de impacto (I: Bajo, Medio, Alto) sobre los objetivos del proyecto. Para cada riesgo se define la estrategia preventiva de mitigación y la acción reactiva de contingencia:", bold=False)

    # Tabla Matriz de Riesgos (8 columnas x 6 filas)
    tbl_matriz = doc.add_table(rows=6, cols=8)
    tbl_matriz.style = 'Table Grid'
    tbl_matriz.alignment = WD_TABLE_ALIGNMENT.CENTER
    matriz_widths = [Inches(0.4), Inches(1.3), Inches(0.8), Inches(0.5), Inches(0.5), Inches(0.6), Inches(1.2), Inches(1.2)] # Total 6.5 in

    matriz_data = [
        # Encabezado
        [("ID", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Riesgo Identificado", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Categoría", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Prob.", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Imp.", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Severidad", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Estrategia de Mitigación (Preventiva)", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Plan de Contingencia (Reactivo)", RED_COLOR, True, WD_ALIGN_PARAGRAPH.CENTER)],
        # R01
        [("R01", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Desbordamiento de memoria VRAM (OOM) en la GPU RTX 3060 durante inferencia.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Técnico", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alta", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alta", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Cuantización a 4 bits (NF4) y control del lote de procesamiento a un máximo de 5 PDFs.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Descarga temporal de pesos a RAM/CPU y activación de memoria virtual swap del sistema.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # R02
        [("R02", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alucinación semántica y generación de brechas o citas apócrifas por el LLM.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Calidad", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alta", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alta", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Anclaje factual mediante RAG (embeddings BAAI/bge-m3) y prompts restringidos con evidencia explícita.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Supervisión obligatoria Human-in-the-Loop mediante panel web para corrección de etiquetas previas al Word.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # R03
        [("R03", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Ingesta de PDFs con texto corrupto, capas vectoriales rotas o escaneos sin OCR.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Datos", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alta", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Filtro de prevalidación con PyMuPDF que comprueba la presencia de caracteres legibles en el PDF.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Notificación inmediata en interfaz web solicitando al tesista reemplazar el archivo por una versión digital nativa.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # R04
        [("R04", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Falla de hardware en la estación de trabajo local que detenga el desarrollo.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Técnico", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Baja", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Alta", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Mantenimiento preventivo, control de temperaturas de la GPU y backups diarios en repositorios remotos.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Uso de crédito de reserva para instanciar el contenedor Docker en un servidor GPU cloud.", None, False, WD_ALIGN_PARAGRAPH.LEFT)],
        # R05
        [("R05", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Retraso en la validación por juicio de expertos (Human-in-the-Loop).", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Temporal", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, False, WD_ALIGN_PARAGRAPH.CENTER),
         ("Media", None, True, WD_ALIGN_PARAGRAPH.CENTER),
         ("Diseño de una rúbrica ágil de validación y reuniones de seguimiento programadas con el docente asesor.", None, False, WD_ALIGN_PARAGRAPH.LEFT),
         ("Revisión paralela distribuida entre los tesistas y consolidación por consenso semanal.", None, False, WD_ALIGN_PARAGRAPH.LEFT)]
    ]

    for r_idx, row in enumerate(matriz_data):
        for c_idx, val in enumerate(row):
            cell = tbl_matriz.cell(r_idx, c_idx)
            cell.width = matriz_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=80, bottom=80, left=90, right=90)
            
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            
            text, color, bold, align = val
            p.alignment = align
            size = Pt(9) if r_idx == 0 else Pt(8.5)
            add_styled_run(p, text, bold=bold, color=color, size=size)

    # Insertar tbl_matriz antes de p_interesados
    p_interesados._element.addprevious(tbl_matriz._element)
    
    # Formatear el párrafo p_interesados para que quede impecable como título siguiente
    format_p(p_interesados, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)

    doc.save(DOC_PATH)
    print("Plan de Gestión de Riesgos inyectado con éxito en:", DOC_PATH)

if __name__ == "__main__":
    main()