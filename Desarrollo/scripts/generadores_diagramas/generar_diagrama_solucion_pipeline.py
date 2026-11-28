# -*- coding: utf-8 -*-
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

def load_font(size, bold=False, italic=False):
    candidates = []
    if bold and italic:
        candidates = ["segoeuiz.ttf", "arialbi.ttf", "calibriz.ttf"]
    elif bold:
        candidates = ["segoeuib.ttf", "arialbd.ttf", "calibrib.ttf"]
    elif italic:
        candidates = ["segoeuii.ttf", "ariali.ttf", "calibrii.ttf"]
    else:
        candidates = ["segoeui.ttf", "arial.ttf", "calibri.ttf"]
    for c in candidates:
        fp = os.path.join(r"C:\Windows\Fonts", c)
        if os.path.exists(fp):
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_centered_text(draw, cx, cy, text, font, fill):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text((cx - w / 2, cy - h / 2 - 2), text, font=font, fill=fill)

def draw_clean_arrow(draw, x1, y, x2, color=(15, 23, 42)):
    """Dibuja una flecha horizontal limpia, robusta y elegante con punta definida."""
    draw.line([(x1, y), (x2, y)], fill=color, width=4)
    if x2 > x1:
        draw.polygon([(x2, y), (x2 - 16, y - 9), (x2 - 16, y + 9)], fill=color)
    else:
        draw.polygon([(x2, y), (x2 + 16, y - 9), (x2 + 16, y + 9)], fill=color)

def draw_vertical_arrow(draw, x, y1, y2, color=(15, 23, 42)):
    """Dibuja una flecha vertical limpia descendente."""
    draw.line([(x, y1), (x, y2)], fill=color, width=4)
    draw.polygon([(x, y2), (x - 9, y2 - 16), (x + 9, y2 - 16)], fill=color)

# ==============================================================================
# FUNCIONES DE DIBUJO DE ICONOS VECTORIALES ACADÉMICOS (MONOCROMÁTICOS)
# ==============================================================================

def draw_icon_papers(draw, cx, cy, col=(15, 23, 42)):
    """Pila de documentos científicos / PDFs."""
    draw.rectangle([cx - 13, cy - 15, cx + 5, cy + 9], fill=(241, 245, 249), outline=col, width=2)
    draw.rectangle([cx - 6, cy - 9, cx + 13, cy + 15], fill=(255, 255, 255), outline=col, width=2)
    draw.polygon([(cx + 7, cy - 9), (cx + 13, cy - 3), (cx + 7, cy - 3)], fill=(226, 232, 240))
    for dy in [-4, 1, 6, 11]:
        draw.line([(cx - 2, cy + dy), (cx + 9, cy + dy)], fill=col, width=2)

def draw_icon_nlp(draw, cx, cy, col=(15, 23, 42)):
    """Documento procesado por filtro de tokenización / NLP."""
    draw.rectangle([cx - 15, cy - 13, cx - 2, cy + 13], fill=(255, 255, 255), outline=col, width=2)
    for dy in [-7, -2, 3, 8]:
        draw.line([(cx - 11, cy + dy), (cx - 6, cy + dy)], fill=col, width=1)
    draw.polygon([(cx + 1, cy - 13), (cx + 15, cy - 13), (cx + 10, cy + 1), (cx + 10, cy + 11), (cx + 6, cy + 14), (cx + 6, cy + 1)], fill=(226, 232, 240), outline=col, width=2)

def draw_icon_vector_db(draw, cx, cy, col=(15, 23, 42)):
    """Base de datos vectorial cilíndrica de 3 capas."""
    w, h_layer = 14, 7
    for i, dy in enumerate([-9, 0, 9]):
        draw.ellipse([cx - w, cy + dy - h_layer // 2, cx + w, cy + dy + h_layer // 2], fill=(241, 245, 249), outline=col, width=2)
        if i < 2:
            draw.line([(cx - w, cy + dy), (cx - w, cy + dy + 9)], fill=col, width=2)
            draw.line([(cx + w, cy + dy), (cx + w, cy + dy + 9)], fill=col, width=2)

def draw_icon_dataset_split(draw, cx, cy, col=(15, 23, 42)):
    """Gráfico de división de dataset 80/20."""
    r = 14
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=col, width=2)
    draw.pieslice([cx - r, cy - r, cx + r, cy + r], start=0, end=288, fill=(203, 213, 225), outline=col, width=2)
    draw.pieslice([cx - r, cy - r, cx + r, cy + r], start=288, end=360, fill=(255, 255, 255), outline=col, width=2)

def draw_icon_brain_ai(draw, cx, cy, col=(15, 23, 42)):
    """Núcleo cerebral de Inteligencia Artificial."""
    draw.rectangle([cx - 11, cy - 11, cx + 11, cy + 11], fill=(226, 232, 240), outline=col, width=2)
    draw.ellipse([cx - 5, cy - 5, cx - 1, cy - 1], fill=col)
    draw.ellipse([cx + 1, cy - 5, cx + 5, cy - 1], fill=col)
    draw.ellipse([cx - 2, cy + 2, cx + 2, cy + 6], fill=col)
    draw.line([(cx - 3, cy - 3), (cx, cy + 4)], fill=col, width=1)
    draw.line([(cx + 3, cy - 3), (cx, cy + 4)], fill=col, width=1)
    for p in [-6, 0, 6]:
        draw.line([(cx + p, cy - 11), (cx + p, cy - 15)], fill=col, width=2)
        draw.line([(cx + p, cy + 11), (cx + p, cy + 15)], fill=col, width=2)
        draw.line([(cx - 11, cy + p), (cx - 15, cy + p)], fill=col, width=2)
        draw.line([(cx + 11, cy + p), (cx + 15, cy + p)], fill=col, width=2)

def draw_icon_gpu_chip(draw, cx, cy, col=(15, 23, 42)):
    """Microchip GPU de aceleración por hardware."""
    draw.rectangle([cx - 11, cy - 11, cx + 11, cy + 11], fill=(226, 232, 240), outline=col, width=2)
    draw.rectangle([cx - 6, cy - 6, cx + 6, cy + 6], fill=col)
    for p in [-7, 0, 7]:
        draw.line([(cx + p, cy - 11), (cx + p, cy - 15)], fill=col, width=2)
        draw.line([(cx + p, cy + 11), (cx + p, cy + 15)], fill=col, width=2)
        draw.line([(cx - 11, cy + p), (cx - 15, cy + p)], fill=col, width=2)
        draw.line([(cx + 11, cy + p), (cx + 15, cy + p)], fill=col, width=2)

def draw_icon_terminal_json(draw, cx, cy, col=(15, 23, 42)):
    """Terminal de comandos y esquema JSON."""
    draw.rectangle([cx - 15, cy - 11, cx + 15, cy + 11], fill=(255, 255, 255), outline=col, width=2)
    draw.line([(cx - 15, cy - 5), (cx + 15, cy - 5)], fill=col, width=1)
    draw.line([(cx - 11, cy - 1), (cx - 8, cy + 2)], fill=col, width=2)
    draw.line([(cx - 8, cy + 2), (cx - 11, cy + 5)], fill=col, width=2)
    draw.line([(cx - 5, cy + 5), (cx - 1, cy + 5)], fill=col, width=2)
    draw.line([(cx + 4, cy - 1), (cx + 2, cy + 2)], fill=col, width=1)
    draw.line([(cx + 2, cy + 2), (cx + 4, cy + 5)], fill=col, width=1)
    draw.line([(cx + 10, cy - 1), (cx + 12, cy + 2)], fill=col, width=1)
    draw.line([(cx + 12, cy + 2), (cx + 10, cy + 5)], fill=col, width=1)

def draw_icon_decision_tree(draw, cx, cy, col=(15, 23, 42)):
    """Árbol o balanza de taxonomía de decisión."""
    draw.circle((cx, cy - 8), 4, fill=col)
    draw.circle((cx - 9, cy + 8), 3, fill=col)
    draw.circle((cx, cy + 8), 3, fill=col)
    draw.circle((cx + 9, cy + 8), 3, fill=col)
    draw.line([(cx, cy - 8), (cx - 9, cy + 8)], fill=col, width=2)
    draw.line([(cx, cy - 8), (cx, cy + 8)], fill=col, width=2)
    draw.line([(cx, cy - 8), (cx + 9, cy + 8)], fill=col, width=2)

def draw_badge_class1(draw, cx, cy, size=38, col=(15, 23, 42)):
    """Insignia Clase 1: Resuelve la brecha."""
    r = size // 2
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(241, 245, 249), outline=col, width=3)
    draw.line([(cx - 8, cy), (cx - 2, cy + 7)], fill=col, width=4)
    draw.line([(cx - 2, cy + 7), (cx + 9, cy - 7)], fill=col, width=4)

def draw_badge_class2(draw, cx, cy, size=38, col=(15, 23, 42)):
    """Insignia Clase 2: Resuelve a medias."""
    r = size // 2
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=col, width=3)
    draw.pieslice([cx - r, cy - r, cx + r, cy + r], start=90, end=270, fill=(203, 213, 225), outline=col, width=3)
    draw.line([(cx - 7, cy), (cx + 7, cy)], fill=col, width=3)

def draw_badge_class3(draw, cx, cy, size=38, col=(15, 23, 42)):
    """Insignia Clase 3: No resuelve la brecha."""
    r = size // 2
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(241, 245, 249), outline=col, width=3)
    draw.line([(cx - 7, cy - 7), (cx + 7, cy + 7)], fill=col, width=4)
    draw.line([(cx + 7, cy - 7), (cx - 7, cy + 7)], fill=col, width=4)

def draw_icon_medical_expert(draw, cx, cy, col=(15, 23, 42)):
    """Estetoscopio y cruz médica de juicio de expertos."""
    draw.arc([cx - 12, cy - 8, cx + 3, cy + 10], start=0, end=180, fill=col, width=3)
    draw.line([(cx - 12, cy - 8), (cx - 12, cy - 13)], fill=col, width=2)
    draw.line([(cx + 3, cy - 8), (cx + 3, cy - 13)], fill=col, width=2)
    draw.ellipse([cx - 5, cy + 7, cx + 1, cy + 13], fill=(203, 213, 225), outline=col, width=2)
    draw.rectangle([cx + 6, cy - 11, cx + 13, cy + 3], fill=col)
    draw.rectangle([cx + 2, cy - 7, cx + 17, cy - 1], fill=col)

def draw_icon_web_doc(draw, cx, cy, col=(15, 23, 42)):
    """Navegador web y documento Word con flecha de descarga."""
    draw.rectangle([cx - 15, cy - 13, cx + 4, cy + 6], fill=(255, 255, 255), outline=col, width=2)
    draw.line([(cx - 15, cy - 8), (cx + 4, cy - 8)], fill=col, width=1)
    for dx in [-12, -9, -6]:
        draw.ellipse([cx + dx, cy - 11, cx + dx + 2, cy - 9], fill=col)
    draw.rectangle([cx - 1, cy - 2, cx + 14, cy + 15], fill=(241, 245, 249), outline=col, width=2)
    draw.line([(cx + 6.5, cy + 2), (cx + 6.5, cy + 10)], fill=col, width=2)
    draw.polygon([(cx + 6.5, cy + 12), (cx + 3, cy + 8.5), (cx + 10, cy + 8.5)], fill=col)

# ==============================================================================
# FUNCIÓN DE DIBUJO DE TABLAS CON TAMAÑO COMPACTO Y FUENTES GRANDES
# ==============================================================================

def draw_table_box(draw, x, y, w, h, title, items, font_title, font_item, icon_drawer=None, head_h=58, bg_head=(226, 232, 240), bg_body=(255, 255, 255), border_col=(15, 23, 42)):
    draw.rectangle([x, y, x + w, y + h], fill=bg_body, outline=border_col, width=2)
    draw.rectangle([x, y, x + w, y + head_h], fill=bg_head, outline=border_col, width=2)
    
    # Dibujar título e icono alineados armónicamente
    if icon_drawer:
        bbox = draw.textbbox((0, 0), title, font=font_title)
        tw = bbox[2] - bbox[0]
        icon_w = 34
        gap = 12
        total_w = icon_w + gap + tw
        start_x = x + (w - total_w) // 2
        icon_cx = start_x + icon_w // 2
        title_cx = start_x + icon_w + gap + tw // 2
        icon_drawer(draw, icon_cx, y + head_h // 2, border_col)
        draw_centered_text(draw, title_cx, y + head_h // 2, title, font_title, border_col)
    else:
        draw_centered_text(draw, x + w // 2, y + head_h // 2, title, font_title, border_col)
    
    n = len(items)
    if n > 0:
        row_h = (h - head_h) / n
        for i, item in enumerate(items):
            ry = y + head_h + i * row_h
            if i > 0:
                draw.line([(x, ry), (x + w, ry)], fill=border_col, width=1)
            draw_centered_text(draw, x + w // 2, ry + row_h // 2, item, font_item, (15, 23, 42))

def generar_diagrama_solucion_pipeline():
    # Dimensiones ajustadas: lienzo más compacto (2900 x 1400) para eliminar vacíos excesivos
    W, H = 2900, 1400
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # TIPOGRAFÍAS DE MAYOR TAMAÑO (PUNCHY Y DE ALTA VISIBILIDAD)
    f_main_title = load_font(40, bold=True)
    f_container_title = load_font(27, bold=True)
    f_box_header = load_font(24, bold=True)
    f_box_item = load_font(22, bold=False)
    f_box_item_b = load_font(22, bold=True)
    f_sub_item = load_font(20, bold=False)
    f_arrow_tag = load_font(20, bold=True)
    f_caption = load_font(21, bold=False)

    # 1. BANNER SUPERIOR FORMAL Y COMPACTO
    banner_h = 105
    draw.rectangle([60, 30, W - 60, 30 + banner_h], fill=(241, 245, 249), outline=(15, 23, 42), width=3)
    title_line1 = "SISTEMA BASADO EN INTELIGENCIA ARTIFICIAL GENERATIVA PARA LA IDENTIFICACIÓN"
    title_line2 = "AUTOMATIZADA DE BRECHAS DE INVESTIGACIÓN Y CONSTRUCCIÓN DEL ESTADO DEL ARTE"
    draw_centered_text(draw, W // 2, 30 + 33, title_line1, f_main_title, (15, 23, 42))
    draw_centered_text(draw, W // 2, 30 + 74, title_line2, f_main_title, (15, 23, 42))

    # ==============================================================================
    # FILA SUPERIOR: INGESTA, PREPROCESAMIENTO Y VECTORIZACIÓN (TAMAÑO MÁS COMPACTO)
    # ==============================================================================
    y_row1 = 170
    h_row1 = 370  # Reducido de 440 a 370 para que el texto llene las cajas

    # BLOQUE 1: ENTRADA DE DATOS / CORPUS CIENTÍFICO
    x_b1 = 60
    w_b1 = 480
    b1_items = [
        "Artículos Científicos (Hasta 5 PDFs)",
        "Consulta API Abierta (OpenAlex / Scopus Q1)",
        "Extracción de Metadatos (DOI, Título, Año)",
        "Filtro de Calidad por Cuartiles (Q1 - Q4)",
        "Focalización en Discusión y Conclusiones"
    ]
    draw_table_box(draw, x_b1, y_row1, w_b1, h_row1, "CORPUS CIENTÍFICO (ENTRADA)", b1_items, f_box_header, f_box_item, icon_drawer=draw_icon_papers)

    # Flecha 1 -> 2
    gap1 = 90
    x_arrow1_start = x_b1 + w_b1
    x_arrow1_end = x_arrow1_start + gap1
    draw_clean_arrow(draw, x_arrow1_start, y_row1 + h_row1 // 2, x_arrow1_end)

    # BLOQUE 2: PREPROCESAMIENTO E INGESTA NLP
    x_b2 = x_arrow1_end
    w_b2 = 560
    b2_items = [
        "Extracción de Texto con PyMuPDF (fitz)",
        "Limpieza y Normalización de Caracteres",
        "Segmentación Focalizada en Brechas:",
        "• Extracción de Limitaciones del Estudio",
        "• Extracción de Trabajos Futuros",
        "• Detección de Brechas de Investigación"
    ]
    draw_table_box(draw, x_b2, y_row1, w_b2, h_row1, "INGESTA Y PREPROCESAMIENTO NLP", b2_items, f_box_header, f_box_item, icon_drawer=draw_icon_nlp)

    # Flecha 2 -> 3
    gap2 = 90
    x_arrow2_start = x_b2 + w_b2
    x_arrow2_end = x_arrow2_start + gap2
    draw_clean_arrow(draw, x_arrow2_start, y_row1 + h_row1 // 2, x_arrow2_end)

    # BLOQUE 3: VECTORIZACIÓN Y RECUPERACIÓN (RAG)
    x_b3 = x_arrow2_end
    w_b3 = 580
    b3_items = [
        "División en Chunks Semánticos (512 tokens)",
        "Overlap de Contexto (50 tokens)",
        "Modelo de Embeddings: BAAI/bge-m3",
        "Indexación Vectorial en ChromaDB Local",
        "Recuperación Densa de Fragmentos de Brechas",
        "Inyección de Contexto en Prompt de Auditoría"
    ]
    draw_table_box(draw, x_b3, y_row1, w_b3, h_row1, "ARQUITECTURA RAG (VECTOR STORE)", b3_items, f_box_header, f_box_item, icon_drawer=draw_icon_vector_db)

    # Flecha 3 -> 4
    gap3 = 90
    x_arrow3_start = x_b3 + w_b3
    x_arrow3_end = x_arrow3_start + gap3
    draw_clean_arrow(draw, x_arrow3_start, y_row1 + h_row1 // 2, x_arrow3_end)

    # BLOQUE 4: CORPUS EXPERIMENTAL Y DIVISIÓN DATASET
    x_b4 = x_arrow3_end
    w_b4 = W - 60 - x_b4  # 890 px
    draw.rectangle([x_b4, y_row1, x_b4 + w_b4, y_row1 + h_row1], fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw.rectangle([x_b4, y_row1, x_b4 + w_b4, y_row1 + 58], fill=(226, 232, 240), outline=(15, 23, 42), width=2)
    
    bbox_b4 = draw.textbbox((0, 0), "CORPUS EXPERIMENTAL Q1 (300 PAPERS)", font=f_box_header)
    tw_b4 = bbox_b4[2] - bbox_b4[0]
    total_w_b4 = 34 + 14 + tw_b4
    start_x_b4 = x_b4 + (w_b4 - total_w_b4) // 2
    draw_icon_dataset_split(draw, start_x_b4 + 17, y_row1 + 29, (15, 23, 42))
    draw_centered_text(draw, start_x_b4 + 34 + 14 + tw_b4 // 2, y_row1 + 29, "CORPUS EXPERIMENTAL Q1 (300 PAPERS)", f_box_header, (15, 23, 42))

    # Sub-cajas 80/20 compactas y ajustadas
    draw.rounded_rectangle([x_b4 + 20, y_row1 + 72, x_b4 + w_b4 - 20, y_row1 + 205], radius=10, fill=(248, 250, 252), outline=(15, 23, 42), width=2)
    draw_icon_dataset_split(draw, x_b4 + 60, y_row1 + 138, (15, 23, 42))
    draw_centered_text(draw, x_b4 + w_b4 // 2 + 15, y_row1 + 115, "80% - ENTRENAMIENTO QLoRA", f_box_item_b, (15, 23, 42))
    draw_centered_text(draw, x_b4 + w_b4 // 2 + 15, y_row1 + 160, "240 Investigaciones (10 Subáreas)", f_box_item, (71, 85, 105))

    draw.rounded_rectangle([x_b4 + 20, y_row1 + 222, x_b4 + w_b4 - 20, y_row1 + 355], radius=10, fill=(248, 250, 252), outline=(15, 23, 42), width=2)
    draw_icon_papers(draw, x_b4 + 60, y_row1 + 288, (15, 23, 42))
    draw_centered_text(draw, x_b4 + w_b4 // 2 + 15, y_row1 + 265, "20% - TEST Y EVALUACIÓN", f_box_item_b, (15, 23, 42))
    draw_centered_text(draw, x_b4 + w_b4 // 2 + 15, y_row1 + 310, "60 Investigaciones de Validación", f_box_item, (71, 85, 105))

    # ==============================================================================
    # CONECTOR ENTRE FILAS: FLECHA VERTICAL DIRECTA B4 -> B5
    # ==============================================================================
    y_row2 = 615
    h_row2 = 640  # Reducido de 760 a 640 para mayor densidad y tamaño de texto
    w_b5 = 1280
    x_b5 = W - 60 - w_b5  # 1560

    x_v_arrow = x_b4 + w_b4 // 2  # Centro de B4
    y_v_start = y_row1 + h_row1   # 540
    y_v_end = y_row2              # 615
    draw_vertical_arrow(draw, x_v_arrow, y_v_start, y_v_end)

    # ==============================================================================
    # FILA INFERIOR: MOTOR DE AUDITORÍA, EVALUACIÓN Y ARTEFACTO FINAL
    # ==============================================================================

    # BLOQUE 5 (Gran Contenedor): MOTOR LOCAL DE INFERENCIA
    draw.rectangle([x_b5, y_row2, x_b5 + w_b5, y_row2 + h_row2], fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw.rectangle([x_b5, y_row2, x_b5 + w_b5, y_row2 + 54], fill=(226, 232, 240), outline=(15, 23, 42), width=2)
    
    bbox_b5 = draw.textbbox((0, 0), "MOTOR LOCAL DE INFERENCIA Y AUDITORÍA DE BRECHAS", font=f_container_title)
    tw_b5 = bbox_b5[2] - bbox_b5[0]
    total_w_b5 = 34 + 14 + tw_b5
    start_x_b5 = x_b5 + (w_b5 - total_w_b5) // 2
    draw_icon_brain_ai(draw, start_x_b5 + 17, y_row2 + 27, (15, 23, 42))
    draw_centered_text(draw, start_x_b5 + 34 + 14 + tw_b5 // 2, y_row2 + 27, "MOTOR LOCAL DE INFERENCIA Y AUDITORÍA DE BRECHAS", f_container_title, (15, 23, 42))

    # Sub-bloque 5.1: Modelo Base & Fine-Tuning
    x_sub1 = x_b5 + 20
    y_sub1 = y_row2 + 70
    w_sub1 = 605
    h_sub1 = 280
    sub1_items = [
        "LLM Base: Meta-Llama-3.1-8B-Instruct",
        "Cuantización 4-bit (bitsandbytes NF4)",
        "Adaptador PEFT / QLoRA (r=16, alpha=32)",
        "Parámetros Entrenables: ~14.2M (0.18%)",
        "Hardware: GPU NVIDIA RTX 3060 (12 GB VRAM)",
        "Optimizador: Paged AdamW 8-bit"
    ]
    draw_table_box(draw, x_sub1, y_sub1, w_sub1, h_sub1, "ARQUITECTURA DEL MODELO LOCAL", sub1_items, f_box_header, f_sub_item, icon_drawer=draw_icon_gpu_chip, head_h=50)

    # Sub-bloque 5.2: Inferencia y Prompting
    x_sub2 = x_b5 + 655
    y_sub2 = y_row2 + 70
    w_sub2 = 605
    h_sub2 = 280
    sub2_items = [
        "Runtime Local: Ollama Inference Server",
        "System Prompt Estructurado (DSRM)",
        "Temperatura Fija (T = 0.1) Reproducible",
        "Salida Forzada en Esquema JSON Estricto",
        "Extracción de Evidencia Textual de la Brecha",
        "Generación de Trabajos Futuros Sugeridos"
    ]
    draw_table_box(draw, x_sub2, y_sub2, w_sub2, h_sub2, "INFERENCIA Y EXTRACCIÓN JSON", sub2_items, f_box_header, f_sub_item, icon_drawer=draw_icon_terminal_json, head_h=50)

    # Flecha interna hacia Taxonomía
    y_arrow_mid = y_sub1 + h_sub1 + 18
    draw.line([(x_b5 + w_b5 // 2, y_sub1 + h_sub1), (x_b5 + w_b5 // 2, y_arrow_mid)], fill=(15, 23, 42), width=3)
    draw.polygon([(x_b5 + w_b5 // 2, y_arrow_mid), (x_b5 + w_b5 // 2 - 8, y_arrow_mid - 14), (x_b5 + w_b5 // 2 + 8, y_arrow_mid - 14)], fill=(15, 23, 42))

    # Sub-bloque 5.3: Taxonomía Tripartita de Decisión
    x_sub3 = x_b5 + 20
    y_sub3 = y_arrow_mid
    w_sub3 = w_b5 - 40
    h_sub3 = 250
    draw.rectangle([x_sub3, y_sub3, x_sub3 + w_sub3, y_sub3 + h_sub3], fill=(248, 250, 252), outline=(15, 23, 42), width=2)
    draw.rectangle([x_sub3, y_sub3, x_sub3 + w_sub3, y_sub3 + 46], fill=(203, 213, 225), outline=(15, 23, 42), width=2)
    
    bbox_sub3 = draw.textbbox((0, 0), "TAXONOMÍA DE DECISIÓN DE BRECHAS DE INVESTIGACIÓN", font=f_box_header)
    tw_sub3 = bbox_sub3[2] - bbox_sub3[0]
    total_w_sub3 = 34 + 14 + tw_sub3
    start_x_sub3 = x_sub3 + (w_sub3 - total_w_sub3) // 2
    draw_icon_decision_tree(draw, start_x_sub3 + 17, y_sub3 + 23, (15, 23, 42))
    draw_centered_text(draw, start_x_sub3 + 34 + 14 + tw_sub3 // 2, y_sub3 + 23, "TAXONOMÍA DE DECISIÓN DE BRECHAS DE INVESTIGACIÓN", f_box_header, (15, 23, 42))

    col_w = (w_sub3 - 40) // 3
    col_h = 188
    col_y = y_sub3 + 54

    # Clase 1
    cx1 = x_sub3 + 10 + col_w // 2
    draw.rectangle([x_sub3 + 10, col_y, x_sub3 + 10 + col_w, col_y + col_h], fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw_badge_class1(draw, cx1, col_y + 30, size=38, col=(15, 23, 42))
    draw_centered_text(draw, cx1, col_y + 66, "[ CLASE 1 ]", f_arrow_tag, (15, 23, 42))
    draw_centered_text(draw, cx1, col_y + 100, "Resuelve la brecha", f_box_item_b, (15, 23, 42))
    draw_centered_text(draw, cx1, col_y + 138, "Evidencia empírica", f_sub_item, (71, 85, 105))
    draw_centered_text(draw, cx1, col_y + 166, "concluyente y validada", f_sub_item, (71, 85, 105))

    # Clase 2
    cx2 = x_sub3 + 20 + col_w + col_w // 2
    draw.rectangle([x_sub3 + 20 + col_w, col_y, x_sub3 + 20 + 2 * col_w, col_y + col_h], fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw_badge_class2(draw, cx2, col_y + 30, size=38, col=(15, 23, 42))
    draw_centered_text(draw, cx2, col_y + 66, "[ CLASE 2 ]", f_arrow_tag, (15, 23, 42))
    draw_centered_text(draw, cx2, col_y + 100, "Resuelve a medias", f_box_item_b, (15, 23, 42))
    draw_centered_text(draw, cx2, col_y + 138, "Avance preliminar con", f_sub_item, (71, 85, 105))
    draw_centered_text(draw, cx2, col_y + 166, "limitaciones declaradas", f_sub_item, (71, 85, 105))

    # Clase 3
    cx3 = x_sub3 + 30 + 2 * col_w + col_w // 2
    draw.rectangle([x_sub3 + 30 + 2 * col_w, col_y, x_sub3 + 30 + 3 * col_w, col_y + col_h], fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw_badge_class3(draw, cx3, col_y + 30, size=38, col=(15, 23, 42))
    draw_centered_text(draw, cx3, col_y + 66, "[ CLASE 3 ]", f_arrow_tag, (15, 23, 42))
    draw_centered_text(draw, cx3, col_y + 100, "No resuelve la brecha", f_box_item_b, (15, 23, 42))
    draw_centered_text(draw, cx3, col_y + 138, "Brecha abierta persistente", f_sub_item, (71, 85, 105))
    draw_centered_text(draw, cx3, col_y + 166, "o sin avance empírico", f_sub_item, (71, 85, 105))

    # Flecha 5 -> 6 (Hacia la izquierda)
    gap5 = 110
    x_arrow5_start = x_b5
    x_arrow5_end = x_arrow5_start - gap5
    draw_clean_arrow(draw, x_arrow5_start, y_row2 + h_row2 // 2, x_arrow5_end)

    # BLOQUE 6 (Centro Inferior): EVALUACIÓN CIENTÍFICA Y VALIDACIÓN DSRM (COMPACTO)
    w_b6 = 720
    x_b6 = x_arrow5_end - w_b6  # 730
    b6_items = [
        "Matriz de Confusión 3x3 (Ground Truth vs Pred)",
        "Precision@K y Recall@K de Recuperación",
        "F1-Score Ponderado (Meta Tesis: F1 ≥ 0.82)",
        "Auditoría de Alucinaciones (Tasa HR < 5%)",
        "Trazabilidad y Verificación Factual de Citas",
        "Validación por Juicio de Expertos (Médicos)",
        "Coeficiente V de Aiken (Aceptación V ≥ 0.80, p < 0.05)",
        "Rúbrica de Aceptación Tecnológica (TAM)"
    ]
    draw_table_box(draw, x_b6, y_row2, w_b6, h_row2, "EVALUACIÓN Y VALIDACIÓN CIENTÍFICA", b6_items, f_box_header, f_box_item, icon_drawer=draw_icon_medical_expert)

    # Flecha 6 -> 7 (Hacia la izquierda final)
    gap6 = 110
    x_arrow6_start = x_b6
    x_arrow6_end = x_arrow6_start - gap6
    draw_clean_arrow(draw, x_arrow6_start, y_row2 + h_row2 // 2, x_arrow6_end)

    # BLOQUE 7 (Izquierda Inferior): ARTEFACTO ENTREGABLE / PLATAFORMA WEB (COMPACTO)
    x_b7 = 60
    w_b7 = x_arrow6_end - x_b7  # 560
    b7_items = [
        "Plataforma Web Frontend (Next.js / Interfaz Web)",
        "Despliegue en Docker sobre VPS Oracle Cloud",
        "Túnel Seguro de Inferencia hacia GPU Local",
        "Visualización Dinámica del Grafo de Brechas",
        "Motor de Generación y Descarga Word (.docx)",
        "Informe Consolidado del Estado del Arte",
        "Estructura Validada para Informe de Tesis",
        "Trazabilidad Completa de Referencias y DOIs"
    ]
    draw_table_box(draw, x_b7, y_row2, w_b7, h_row2, "ARTEFACTO FINAL (PRODUCCIÓN)", b7_items, f_box_header, f_box_item, icon_drawer=draw_icon_web_doc)

    # Pie de Figura Académico
    caption_txt = "Figura 1. Diagrama de solución metodológico y arquitectónico del sistema automatizado de identificación de brechas de investigación con IA y validación de expertos."
    draw_centered_text(draw, W // 2, H - 32, caption_txt, f_caption, (71, 85, 105))

    out_png = os.path.join(r"C:\Users\Christ\Documents\CAPSTONE", "Diagrama_Solucion_Pipeline_Academico.png")
    artifact_png = os.path.join(r"C:\Users\Christ\.gemini\antigravity\brain\2dbb3e38-110d-4e61-b4b5-4ca1b1f89757", "Diagrama_Solucion_Pipeline_Academico.png")
    
    img.save(out_png, "PNG", dpi=(300, 300))
    shutil.copy(out_png, artifact_png)
    print(f"[OK] Diagrama compacto con fuentes aumentadas generado: {out_png}")

if __name__ == "__main__":
    generar_diagrama_solucion_pipeline()
