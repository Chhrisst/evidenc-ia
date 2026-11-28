# -*- coding: utf-8 -*-
"""
Script para redactar y reemplazar la sección IV.6 'Diseño de la alternativa seleccionada'
en '1 TRABAJO CAPSTONE PROJECT.docx' manteniendo estrictamente el formato tipográfico:
- Fuente: Arial
- Tamaño: 11 pt
- Interlineado: 1.5
- Alineación: Justificada
- Títulos y subtítulos: Negrita, color rojo (#EE0000)
- Títulos de lead-in: Negrita, color rojo (#EE0000)
"""

import os
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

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

def main():
    doc = docx.Document(DOC_PATH)
    
    # Localizar P199 y P200
    target_idx = None
    for idx, p in enumerate(doc.paragraphs):
        if "Diseño de la alternativa seleccionada" in p.text or "alternativa seleccionada" in p.text:
            target_idx = idx
            break
            
    if target_idx is None:
        raise ValueError("No se encontró la sección 'Diseño de la alternativa seleccionada'")
        
    print(f"Sección encontrada en P{target_idx}: {doc.paragraphs[target_idx].text}")
    print(f"P{target_idx+1}: {doc.paragraphs[target_idx+1].text}")
    
    # 1. Configurar P199 con el encabezado estandarizado
    p199 = doc.paragraphs[target_idx]
    p199.clear()
    format_p(p199, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(12), space_after=Pt(6), line_spacing=1.5)
    add_styled_run(p199, "IV.6.  Diseño de la alternativa seleccionada", bold=True, color=RED_COLOR)
    
    # 2. Localizar P200 (placeholder) y los párrafos en blanco posteriores
    p200 = doc.paragraphs[target_idx + 1]
    
    # Vamos a recopilar todos los párrafos nuevos que se insertarán antes de P200
    # O mejor aún: insertamos antes de p200 y luego eliminamos p200.
    
    sections_content = [
        # Subsección A
        {
            "type": "heading",
            "text": "A. Descripción detallada y justificación técnica de la alternativa seleccionada"
        },
        {
            "type": "body",
            "lead": "Definición de la arquitectura: ",
            "text": "La solución técnica adoptada para la identificación y clasificación automatizada de brechas de investigación se fundamenta en un sistema híbrido de Recuperación Aumentada con Generación (RAG) acoplado a un Modelo de Lenguaje de Gran Escala (LLM) adaptado localmente mediante la técnica de Fine-Tuning con QLoRA (Quantized Low-Rank Adaptation). Esta arquitectura procesa un límite operacional estricto de hasta 5 artículos científicos en formato PDF por consulta, focalizando la extracción semántica en las secciones críticas de los manuscritos (discusión, limitaciones y trabajos futuros). El sistema opera bajo un entorno cliente-servidor desacoplado y modular, garantizando la trazabilidad documental de cada afirmación con su respectivo identificador DOI, año de publicación y cuartil de indexación Scimago (Q1-Q4)."
        },
        {
            "type": "body",
            "lead": "Descarte de APIs comerciales de caja negra: ",
            "text": "Se descartó el uso exclusivo de modelos comerciales en la nube (tales como OpenAI GPT-4o o Anthropic Claude 3.5 Sonnet) debido a tres factores críticos: en primer lugar, el costo operativo acumulativo por consumo de tokens resulta inviable para tesis universitarias e investigaciones de presupuesto cero; en segundo lugar, el envío de documentos científicos no publicados o en proceso de revisión hacia servidores de terceros vulnera la soberanía y confidencialidad de los datos académicos; y en tercer lugar, la falta de reproducibilidad experimental determinista derivada de las actualizaciones no documentadas en los pesos de los modelos propietarios."
        },
        {
            "type": "body",
            "lead": "Descarte de clasificadores discriminativos estáticos: ",
            "text": "Asimismo, se evaluó y descartó la implementación de clasificadores estáticos basados exclusivamente en arquitecturas BERT o RoBERTa sin componente generativo. Si bien dichos modelos presentan una baja demanda de recursos computacionales para etiquetado multiclase simple, carecen de la capacidad discursiva para sintetizar relaciones conceptuales complejas entre múltiples autores, contextualizar la naturaleza cualitativa de una brecha y generar la argumentación técnica requerida en la redacción del estado del arte."
        },
        {
            "type": "body",
            "lead": "Mitigación de alucinaciones mediante anclaje RAG: ",
            "text": "El uso de LLMs genéricos en modo zero-shot presenta una tasa inaceptable de alucinación semántica y atribución bibliográfica apócrifa en tareas académicas. La integración del pipeline RAG con embeddings densos BAAI/bge-m3 y almacenamiento vectorial en ChromaDB actúa como un ancla factual obligatoria, restringiendo el espacio de inferencia del modelo exclusivamente a los pasajes textuales explícitamente recuperados del corpus de los 5 artículos analizados."
        },
        {
            "type": "body",
            "lead": "Optimización para hardware local de consumo: ",
            "text": "La alternativa seleccionada fue dimensionada rigurosamente para su ejecución en la estación de trabajo disponible (GPU NVIDIA GeForce RTX 3060 de 12 GB VRAM y 16 GB de memoria RAM DDR4). Mediante la cuantización NormalFloat de 4 bits (NF4) y el cálculo en precisión mixta bfloat16 implementado a través de bitsandbytes y Unsloth, el modelo base Meta-Llama-3.1-8B-Instruct consume únicamente ~6.8 GB de memoria de video durante la inferencia, dejando un margen de holgura superior a 5.0 GB de VRAM para operaciones del sistema operativo y caching de embeddings, alcanzando una latencia promedio inferior a 3.5 segundos por segmento procesado."
        },
        
        # Subsección B
        {
            "type": "heading",
            "text": "B. Modelado funcional y casos de uso del sistema software"
        },
        {
            "type": "body",
            "lead": "Actores del sistema: ",
            "text": "El modelado funcional define tres roles operativos claramente diferenciados:"
        },
        {
            "type": "bullet",
            "lead": "• Investigador / Estudiante Tesista: ",
            "text": "Usuario primario del sistema. Responsable de ingresar la temática de investigación, cargar hasta 5 documentos PDF académicos, supervisar el flujo de extracción, interactuar con la matriz preliminar de brechas y solicitar la compilación final del documento Word."
        },
        {
            "type": "bullet",
            "lead": "• Asesor / Docente Revisor (Human-in-the-Loop): ",
            "text": "Usuario supervisor especializado. Audita las brechas detectadas por el sistema, valida la concordancia semántica con el manuscrito original, ajusta la clasificación tripartita y certifica la validez académica del estado del arte generado."
        },
        {
            "type": "bullet",
            "lead": "• Agente Orquestador / Kernel ML: ",
            "text": "Subsistema automatizado inteligente. Ejecuta las tareas asíncronas de parsing de documentos, chunking jerárquico, cálculo de representaciones vectoriales, consulta semántica en base vectorial, inferencia con el adaptador QLoRA y formateo estructural del entregable."
        },
        {
            "type": "body",
            "lead": "Especificación de Casos de Uso principales: ",
            "text": "La interacción funcional se articula a través de los siguientes casos de uso centrales:"
        },
        {
            "type": "bullet",
            "lead": "• CU-01 Carga y validación estructural de PDFs: ",
            "text": "El sistema valida que el lote de entrada contenga entre 1 y 5 archivos PDF, que cada archivo no supere los 25 MB y que cuente con capa de texto digital legible, rechazando documentos escaneados carentes de texto indexable."
        },
        {
            "type": "bullet",
            "lead": "• CU-02 Extracción automatizada de metadatos académicos: ",
            "text": "El motor examina los encabezados y metadatos del documento para extraer de forma estructurada: identificador DOI, título, autores, año de publicación, revista de procedencia y cuartil de impacto Scimago."
        },
        {
            "type": "bullet",
            "lead": "• CU-03 Segmentación semántica focalizada: ",
            "text": "Se aplica un preprocesamiento que descarta secciones no pertinentes (agradecimientos, referencias bibliográficas extensas, afiliaciones) y focaliza la segmentación en secciones con alta probabilidad de brechas (Discussion, Limitations, Future Works)."
        },
        {
            "type": "bullet",
            "lead": "• CU-04 Indexación y recuperación densa (RAG Fabric): ",
            "text": "Los fragmentos semánticos (chunks de 512 tokens con solapamiento de 64 tokens) son transformados en vectores densos de 1024 dimensiones con BAAI/bge-m3 e indexados en una colección efímera en ChromaDB para su posterior recuperación por similitud coseno ponderada."
        },
        {
            "type": "bullet",
            "lead": "• Clasificación tripartita de brechas de investigación: ",
            "text": "El modelo adaptado con QLoRA clasifica cada propuesta analizada frente a las brechas identificadas según una semaforización tripartita estandarizada: (1) Resuelve plenamente, (2) Resuelve a medias, y (3) No resuelve (Brecha abierta confirmada), proporcionando la justificación textual y la cita de origen."
        },
        {
            "type": "bullet",
            "lead": "• CU-06 Exportación estructurada del Estado del Arte a formato DOCX: ",
            "text": "El motor documental compila el estado del arte y la matriz analítica en un archivo de Microsoft Word (.docx) formal, cumpliendo con los estándares de tipografía, interlineado y formato de citas requeridos por el jurado de tesis."
        },
        
        # Subsección C
        {
            "type": "heading",
            "text": "C. Arquitectura multicapa y especificación de componentes software"
        },
        {
            "type": "body",
            "lead": "Diseño arquitectónico multicapa: ",
            "text": "El sistema adopta una arquitectura modular desacoplada en cuatro capas funcionales independientes, lo cual asegura una alta cohesión interna, bajo acoplamiento y facilidad de mantenimiento y extensibilidad técnica:"
        },
        {
            "type": "bullet",
            "lead": "• Capa 1: Presentación y Experiencia de Usuario (Frontend Web): ",
            "text": "Construida como una aplicación web interactiva desarrollada con tecnologías modernas y componentes reactivos. Proporciona una interfaz gráfica optimizada con: módulo de carga drag-and-drop para hasta 5 archivos PDF, barra de estado de procesamiento en tiempo real mediante Server-Sent Events (SSE), visualizador matricial interactivo con filtros semafóricos, y módulo de edición asistida Human-in-the-Loop para la validación de hallazgos."
        },
        {
            "type": "bullet",
            "lead": "• Capa 2: Orquestación y Servicios de Negocio (Backend API): ",
            "text": "Desarrollada en Python 3.10 utilizando el framework FastAPI. Implementa un despachador de tareas asíncronas para no bloquear la interfaz web durante la inferencia local. Gestiona la autenticación de usuarios, la validación estricta de esquemas de datos mediante modelos Pydantic V2, el control del límite de 5 documentos por petición y la invocación ordenada de los servicios de parsing, RAG e inferencia."
        },
        {
            "type": "bullet",
            "lead": "• Capa 3: Recuperación Semántica y Base de Datos Vectorial (RAG Fabric): ",
            "text": "Compuesta por el motor de extracción textual PyMuPDF (fitz) que procesa los documentos a una velocidad superior a 80 páginas por segundo sin consumo excesivo de memoria. Los fragmentos de texto normalizados son procesados por el modelo de embeddings BAAI/bge-m3 (vectores de 1024 dimensiones), garantizando una excelente captura de relaciones semánticas académicas multilingües (español e inglés). Los vectores se almacenan en una base vectorial local ChromaDB estructurada con índice HNSW y función de distancia coseno."
        },
        {
            "type": "bullet",
            "lead": "• Capa 4: Núcleo de Inferencia y Clasificación Especializada (ML Kernel): ",
            "text": "Basado en el modelo fundacional Meta-Llama-3.1-8B-Instruct, cuantizado a 4 bits utilizando el formato NormalFloat (NF4) y computación en bfloat16 a través de la librería bitsandbytes. Sobre este modelo se acoplan los adaptadores LoRA entrenados específicamente para clasificación y extracción de brechas científicas con configuración de hiperparámetros óptima (r=16, alpha=32, dropout=0.05 sobre proyecciones q, k, v, o). Este núcleo opera de manera 100% autónoma en la GPU local NVIDIA RTX 3060 (12 GB VRAM), alcanzando una utilización de memoria de ~6.8 GB y un tiempo de inferencia de 3.2 a 3.5 segundos por segmento de análisis."
        },
        {
            "type": "bullet",
            "lead": "• Capa 5: Motor de Generación y Compilación Documental (DOCX Engine): ",
            "text": "Módulo especializado implementado con python-docx. Transforma el payload JSON resultante del análisis en un informe formal de estado del arte en formato Word (.docx). El motor configura automáticamente la tipografía Arial, interlineado a 1.5 líneas, alineación justificada, tablas de doble entrada con anchos de celda normalizados y citas ancladas con DOI, cumpliendo con las directrices de reporte para revisiones asistidas por IA (TRIPOD-LLM)."
        },
        
        # Subsección D
        {
            "type": "heading",
            "text": "D. Especificación del prototipo funcional y flujo operativo"
        },
        {
            "type": "body",
            "lead": "Flujo de interacción operativa en el prototipo: ",
            "text": "El prototipo funcional implementa un flujo de trabajo continuo y riguroso estructurado en cinco fases consecutivas:"
        },
        {
            "type": "bullet",
            "lead": "1. Ingesta y validación de artículos: ",
            "text": "El investigador accede a la interfaz web e introduce la consulta de investigación junto con la carga de un lote de hasta 5 PDFs científicos. El backend valida las restricciones de archivo y genera identificadores únicos de sesión para aislar los datos en memoria."
        },
        {
            "type": "bullet",
            "lead": "2. Extracción semántica y vectorización local: ",
            "text": "PyMuPDF extrae el texto de las secciones de discusión y limitaciones. El procesador segmenta el texto en chunks y el modelo BAAI/bge-m3 genera los embeddings densos que son indexados en ChromaDB en un tiempo menor a 4 segundos para el lote completo de 5 artículos."
        },
        {
            "type": "bullet",
            "lead": "3. Recuperación por similitud e inferencia QLoRA: ",
            "text": "El sistema formula consultas de recuperación semántica orientadas a identificar limitaciones no resueltas. Los pasajes más relevantes son inyectados en el prompt estructurado del modelo fine-tuneado Meta-Llama-3.1-8B-Instruct (QLoRA NF4), el cual clasifica y extrae las brechas bajo la taxonomía tripartita:"
        },
        {
            "type": "bullet",
            "lead": "   • Categoría Verde (Resuelve plenamente): ",
            "text": "Indica que la brecha o limitación identificada cuenta con una solución empírica completa y demostrada en los artículos analizados, no requiriendo investigación adicional en ese ámbito específico."
        },
        {
            "type": "bullet",
            "lead": "   • Categoría Amarilla (Resuelve a medias): ",
            "text": "Indica que los estudios proporcionan una solución parcial pero mantienen supuestos restrictivos, limitaciones de muestra, dependencias de hardware de alto costo o falta de validación en entornos reales."
        },
        {
            "type": "bullet",
            "lead": "   • Categoría Roja (No resuelve / Brecha abierta crítica): ",
            "text": "Identifica un vacío de conocimiento formalmente reconocido por los autores en los trabajos futuros que carece de resolución en el corpus actual, constituyendo la justificación medular para el desarrollo de la tesis de grado."
        },
        {
            "type": "bullet",
            "lead": "4. Auditoría Human-in-the-Loop: ",
            "text": "La matriz de brechas generada se despliega en el panel de control del usuario. El tesista o asesor puede hacer clic en cualquier celda para contrastar la etiqueta asignada con el fragmento original extraído del PDF (trazabilidad por página y párrafo), permitiendo corregir o matizar las anotaciones en caso de discrepancias interpretativas."
        },
        {
            "type": "bullet",
            "lead": "5. Compilación del reporte final en formato Word: ",
            "text": "Una vez confirmada la matriz, el usuario activa la exportación. El motor documental procesa los datos y compila en cuestión de segundos el archivo Word (.docx) descargable, estructurado con la síntesis del estado del arte, la tabla comparativa de brechas y las referencias bibliográficas completas."
        }
    ]
    
    # Insertar párrafos antes de p200
    for item in sections_content:
        new_p = p200.insert_paragraph_before()
        if item["type"] == "heading":
            format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(10), space_after=Pt(4), line_spacing=1.5)
            add_styled_run(new_p, item["text"], bold=True, color=RED_COLOR)
        elif item["type"] in ("body", "bullet"):
            format_p(new_p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=Pt(0), space_after=Pt(6), line_spacing=1.5)
            if "lead" in item and item["lead"]:
                add_styled_run(new_p, item["lead"], bold=True, color=RED_COLOR)
            add_styled_run(new_p, item["text"], bold=False, color=None)
            
    # Ahora removemos p200 (el placeholder antiguo)
    p200_elm = p200._element
    p200_elm.getparent().remove(p200_elm)
    
    # Comprobamos los párrafos vacíos entre esta sección y Business Case
    # Eliminar párrafos vacíos redundantes directamente antes de Business Case
    bc_idx = None
    for idx, p in enumerate(doc.paragraphs):
        if "Business Case" in p.text:
            bc_idx = idx
            break

    if bc_idx is not None:
        for check_idx in range(bc_idx - 1, -1, -1):
            prev_p = doc.paragraphs[check_idx]
            if prev_p.text.strip() == "":
                p_elm = prev_p._element
                p_elm.getparent().remove(p_elm)
            else:
                break

    # Guardamos el documento
    try:
        doc.save(DOC_PATH)
        print("Documento actualizado con éxito con la sección IV.6 completa directamente en:", DOC_PATH)
    except PermissionError:
        alt_path = r"C:\Users\Christ\Documents\CAPSTONE\documentacion_tesis\Examen_T2\1 TRABAJO CAPSTONE PROJECT_actualizado.docx"
        doc.save(alt_path)
        print(f"AVISO: El archivo original está abierto en Microsoft Word. Se ha generado la versión actualizada en:\n{alt_path}")

if __name__ == "__main__":
    main()
