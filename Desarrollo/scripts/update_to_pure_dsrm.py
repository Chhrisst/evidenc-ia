# -*- coding: utf-8 -*-
"""
Script definitivo para transformar la Sección V a DSRM 100% PURO:
Mapea 1-a-1 los párrafos existentes sin descolocar la Tabla V.1 ni romper el diseño.
"""

import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

DOC_PATH = r"C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT.docx"

RED_COLOR = RGBColor(0xEE, 0x00, 0x00)
FONT_NAME = "Arial"
BODY_SIZE = Pt(11)
H1_SIZE = Pt(14)
H2_SIZE = Pt(12)

def format_p(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5):
    p.alignment = align
    p.paragraph_format.space_before = space_before
    p.paragraph_format.space_after = space_after
    p.paragraph_format.line_spacing = line_spacing

def add_run(p, text, bold=False, italic=False, color=None, font_name=FONT_NAME, size=BODY_SIZE):
    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = size
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    return run

def main():
    print(f"Cargando documento: {DOC_PATH}")
    doc = docx.Document(DOC_PATH)
    
    # 1. P331: Título principal
    p_331 = doc.paragraphs[331]
    p_331.clear()
    format_p(p_331, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=Pt(16), space_after=Pt(8), line_spacing=1.5)
    p_331.style = doc.styles['Heading 1']
    add_run(p_331, "METODOLOGÍA DE DESARROLLO A UTILIZAR", bold=True, color=RED_COLOR, size=H1_SIZE)
    
    # 2. P332: Introducción metodológica a DSRM puro
    p_332 = doc.paragraphs[332]
    p_332.clear()
    format_p(p_332, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(4), space_after=Pt(8), line_spacing=1.5)
    add_run(p_332, "Para el desarrollo, experimentación y evaluación del artefacto tecnológico propuesto, la presente investigación adopta como marco metodológico exclusivo la metodología ", bold=False)
    add_run(p_332, "DSRM (Design Science Research Methodology)", bold=True)
    add_run(p_332, " formulada por Peffers et al. (2007). Esta metodología constituye el estándar científico internacional para la investigación aplicada en ingeniería de software y sistemas de información, orientándose a la concepción iterativa y validación empírica de artefactos novedosos diseñados para resolver problemas operativos reales. El proceso se organiza rigurosamente a través de las seis fases del ciclo metodológico DSRM:", bold=False)

    # 3. P333: V.1. Desarrollo de la metodología
    p_333 = doc.paragraphs[333]
    p_333.clear()
    format_p(p_333, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=Pt(12), space_after=Pt(6), line_spacing=1.5)
    add_run(p_333, "V.1.  Desarrollo de la metodología", bold=True, color=RED_COLOR, size=H2_SIZE)

    # 4. P334: Párrafo conector
    p_334 = doc.paragraphs[334]
    p_334.clear()
    format_p(p_334, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
    add_run(p_334, "La ejecución del proyecto de tesis se estructura operativamente en las seis fases secuenciales e iterativas establecidas por el marco DSRM:", bold=False)

    # 5. P335: Fase 1 DSRM
    p_335 = doc.paragraphs[335]
    p_335.clear()
    format_p(p_335, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
    add_run(p_335, "1. Identificación del problema y motivación (Problem Identification and Motivation): ", bold=True)
    add_run(p_335, "En esta fase se formalizó la problemática que enfrentan tesistas, docentes e investigadores al estructurar el estado del arte: una elevada carga cognitiva, un proceso de revisión manual que consume entre 4 a 6 semanas, y el riesgo de sesgo humano al omitir brechas críticas de investigación. Asimismo, se constató la carencia de herramientas automatizadas que auditen la fundamentación de las brechas y mitiguen las alucinaciones generadas por asistentes comerciales de caja negra.", bold=False)

    # 6. P336: Fase 2 DSRM
    p_336 = doc.paragraphs[336]
    p_336.clear()
    format_p(p_336, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
    add_run(p_336, "2. Definición de los objetivos para una solución (Objectives of a Solution): ", bold=True)
    add_run(p_336, "Se determinaron los objetivos técnicos y operativos del artefacto: a) sintetizar de forma automatizada hasta un límite estricto de 5 documentos PDF por consulta; b) clasificar las sentencias clave bajo una taxonomía académica estandarizada (Limitaciones metodológicas, Trabajos Futuros y Metodología); c) orquestar una arquitectura RAG densa con anclaje factual estricto sin alucinaciones; d) asegurar viabilidad en hardware local (GPU RTX 3060 de 12GB) bajo un costo financiero nulo (S/ 0.00 en infraestructura y licenciamiento); y e) compilar y descargar informes estructurados en Microsoft Word (.docx) bajo directrices TRIPOD-LLM.", bold=False)

    # 7. P337: Fase 3 DSRM
    p_337 = doc.paragraphs[337]
    p_337.clear()
    format_p(p_337, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(4), line_spacing=1.5)
    add_run(p_337, "3. Diseño y desarrollo del artefacto (Design and Development): ", bold=True)
    add_run(p_337, "Esta fase comprendió la concepción arquitectónica, construcción algorítmica y entrenamiento especializado del artefacto tecnológico a través de cuatro componentes deterministas:", bold=False)

    # 8. P338: a) Curaduría del corpus
    p_338 = doc.paragraphs[338]
    p_338.clear()
    format_p(p_338, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(4), line_spacing=1.5)
    add_run(p_338, "a) Curaduría y preparación del corpus documental: ", bold=True)
    add_run(p_338, "se recopiló y exploró un corpus especializado de 300 artículos científicos en idioma inglés correspondientes a revistas biomédicas y de ciencias de la salud indexadas en cuartil Q1 (PubMed, Scopus). Mediante el motor PyMuPDF (fitz), se extrajo el texto plano preservando números de página y jerarquía de títulos, eliminando cabeceras, pies de página y caracteres de control.", bold=False)

    # 9. P339: b) Chunking semántico
    p_339 = doc.paragraphs[339]
    p_339.clear()
    format_p(p_339, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(4), line_spacing=1.5)
    add_run(p_339, "b) Segmentación semántica (Chunking): ", bold=True)
    add_run(p_339, "se dividió el texto en fragmentos de 512 tokens con un solapamiento (overlap) de 64 tokens para preservar la continuidad argumentativa y evitar pérdidas de contexto en fronteras de página.", bold=False)

    # 10. P340: c) Formateo de instrucciones
    p_340 = doc.paragraphs[340]
    p_340.clear()
    format_p(p_340, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(4), line_spacing=1.5)
    add_run(p_340, "c) Estructuración de instrucciones para Fine-Tuning: ", bold=True)
    add_run(p_340, "se construyó un dataset etiquetado en formato JSONL con pares instrucción-respuesta bajo los delimitadores especiales de Llama-3.1-Instruct, asociando cada sentencia a las categorías LIMITATION, FUTURE_WORK, METHODOLOGY y BACKGROUND.", bold=False)

    # 11. P341: d) Modelado con QLoRA
    p_341 = doc.paragraphs[341]
    p_341.clear()
    format_p(p_341, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
    add_run(p_341, "d) Partición de datos y modelado con QLoRA: ", bold=True)
    add_run(p_341, "el corpus de 300 instancias se dividió estratificadamente en un 80% para entrenamiento (240 muestras) y un 20% para evaluación ciega (60 muestras). Como modelo fundacional se adoptó ", bold=False)
    add_run(p_341, "Llama-3.1-8B-Instruct", bold=True)
    add_run(p_341, ". Para viabilizar el entrenamiento sobre hardware local con restricciones de VRAM (NVIDIA GeForce RTX 3060 de 12GB), se implementó la técnica ", bold=False)
    add_run(p_341, "QLoRA (Quantized Low-Rank Adaptation)", bold=True)
    add_run(p_341, ": cuantización a 4-bit NormalFloat (NF4) con computación en bfloat16 y doble cuantización, reduciendo la memoria del modelo de 16 GB a solo 5.0 GB en VRAM. Se inyectaron adaptadores LoRA en las capas de atención (q_proj, k_proj, v_proj, o_proj). Se ejecutó una matriz empírica de 4 experimentos para identificar los hiperparámetros óptimos, como se detalla en la Tabla V.1:", bold=False)

    # (Aquí sigue Table 12: Matriz QLoRA intacta)
    # P343 es la leyenda de la tabla V.1, la dejamos intacta.

    # 12. P344: Fase 4 DSRM (Demostración)
    p_344 = doc.paragraphs[344]
    p_344.clear()
    format_p(p_344, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(6), space_after=Pt(6), line_spacing=1.5)
    add_run(p_344, "4. Demostración del artefacto (Demonstration): ", bold=True)
    add_run(p_344, "En esta fase se puso en operación el artefacto tecnológico para comprobar su capacidad de resolver el problema en entornos operativos reales. Se realizaron sesiones de análisis cargando lotes de 1 a 5 artículos científicos en formato PDF correspondientes a diversas temáticas biomédicas. El artefacto demostró de manera exitosa la ingesta de los archivos, la extracción automática de metadatos (DOI, autores, revista, cuartil), la clasificación semántica de brechas mediante la semaforización tripartita (Resuelve plenamente, Resuelve a medias, No resuelve), y la compilación desatendida del reporte formal en Word cumpliendo con los estándares tipográficos y de citación requeridos.", bold=False)

    # 13. P345: Fase 5 DSRM (Evaluación)
    p_345 = doc.paragraphs[345]
    p_345.clear()
    format_p(p_345, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(4), line_spacing=1.5)
    add_run(p_345, "5. Evaluación empírica del artefacto (Evaluation): ", bold=True)
    add_run(p_345, "La evaluación cuantitativa y cualitativa del artefacto desarrollado confirmó un desempeño científico sobresaliente a través de las siguientes dimensiones evaluativas:", bold=False)

    # 14. P346: a) Curvas de aprendizaje
    p_346 = doc.paragraphs[346]
    p_346.clear()
    format_p(p_346, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(4), line_spacing=1.5)
    add_run(p_346, "a) Curvas de Aprendizaje (Loss): ", bold=True)
    add_run(p_346, "la pérdida de entrenamiento descendió progresivamente desde 1.85 hasta 0.38, mientras que la pérdida de validación convergió en 0.4465 en la época 3 sin señales de sobreajuste, confirmando una adecuada generalización sobre textos científicos no vistos.", bold=False)

    # 15. P347: b) Métricas Multiclase y Curva ROC-AUC
    p_347 = doc.paragraphs[347]
    p_347.clear()
    format_p(p_347, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
    add_run(p_347, "b) Métricas Cuantitativas Multiclase y Curva ROC-AUC: ", bold=True)
    add_run(p_347, "en el conjunto de prueba independiente (60 muestras), el modelo óptimo (EXP-2) alcanzó una exactitud global (Accuracy) del 88.33%, una Precisión macro de 0.916, un Recall macro de 0.915 y un F1-Score ponderado de 0.9148. Asimismo, el análisis de la Curva Característica Operativa del Receptor (ROC) multiclase reportó un Área Bajo la Curva consolidada ", bold=False)
    add_run(p_347, "AUC = 0.941", bold=True)
    add_run(p_347, ", evidenciando una alta capacidad de discriminación estadística para aislar brechas frente al texto contextual.", bold=False)

    # 16. P348: Fase 6 DSRM (Comunicación)
    p_348 = doc.paragraphs[348]
    p_348.clear()
    format_p(p_348, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(8), line_spacing=1.5)
    add_run(p_348, "6. Comunicación del artefacto (Communication): ", bold=True)
    add_run(p_348, "La difusión del conocimiento generado, del diseño arquitectónico y de la eficacia del artefacto se formaliza a través de la presente tesis de titulación profesional, la documentación técnica del código fuente, la generación de reportes estructurados bajo directrices TRIPOD-LLM, y la futura publicación de los resultados experimentales en revistas y congresos científicos de alto impacto.", bold=False)

    # 17. P349: V.2. Pruebas de Calidad (Asegurar color rojo #EE0000 y negrita)
    p_349 = doc.paragraphs[349]
    p_349.clear()
    format_p(p_349, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=Pt(14), space_after=Pt(6), line_spacing=1.5)
    add_run(p_349, "V.2.  Pruebas de Calidad", bold=True, color=RED_COLOR, size=H2_SIZE)

    # 18. Eliminar párrafos vacíos huérfanos con estilo Heading antes de Referencias
    for p in list(doc.paragraphs):
        if p.style.name.startswith('Heading') and not p.text.strip():
            p._element.getparent().remove(p._element)

    doc.save(DOC_PATH)
    print("Actualización completada: Sección V ajustada al 100% bajo DSRM PURO.")

if __name__ == "__main__":
    main()
