# -*- coding: utf-8 -*-
"""
Generador del Diagrama DSRM (6 Fases Oficiales)
Aplica fielmente el diseño de ENCABEZADOS Y BORDES de la Imagen 1:
- Bordes rectangulares ortogonales limpios con esquinas a 90 grados (sharp corners, radius=0)
- Encabezados de columna integrados en la línea superior del marco con corte limpio:
  ────── TÍTULO DE LA FASE ──────
- Tarjetas interiores con esquinas rectas ortogonales (estilo plano de ingeniería)
- Tipografía grande al +50% (30-32 pt para títulos y 26 pt para cuerpo)
- Resolución: Ultra Alta Definición (300 DPI, 4600 x 2150 px)
"""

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

def draw_arrow_connector(draw, x1, y, x2, color=(15, 23, 42)):
    """Flecha horizontal limpia de transición entre columnas."""
    draw.line([(x1, y), (x2, y)], fill=color, width=4)
    draw.polygon([(x2, y), (x2 - 16, y - 9), (x2 - 16, y + 9)], fill=color)

# ==============================================================================
# ICONOS VECTORIALES FORMALES
# ==============================================================================

def draw_icon_thinking_person(draw, cx, cy, col=(15, 23, 42)):
    """Silueta de persona pensando con nube de ideas."""
    draw.ellipse([cx - 48, cy - 36, cx - 6, cy + 8], fill=col)
    draw.polygon([(cx - 62, cy + 56), (cx - 62, cy + 24), (cx - 26, cy + 10), (cx + 8, cy + 32), (cx + 8, cy + 56)], fill=col)
    draw.line([(cx - 2, cy + 48), (cx - 6, cy + 10)], fill=col, width=6)
    draw.ellipse([cx - 14, cy + 4, cx - 2, cy + 14], fill=col)
    cb_x, cb_y = cx + 42, cy - 28
    draw.ellipse([cb_x - 32, cb_y - 22, cb_x + 32, cb_y + 22], fill=(255, 255, 255), outline=col, width=3)
    draw.ellipse([cb_x - 22, cb_y - 32, cb_x + 10, cb_y], fill=(255, 255, 255), outline=col, width=3)
    draw.ellipse([cb_x + 4, cb_y - 24, cb_x + 30, cb_y + 8], fill=(255, 255, 255), outline=col, width=3)
    draw.ellipse([cx + 8, cy - 6, cx + 15, cy + 1], fill=col)
    draw.ellipse([cx + 16, cy - 16, cx + 25, cy - 7], fill=col)

def draw_icon_pdf(draw, cx, cy, col=(15, 23, 42)):
    """Documento con solapa y badge PDF."""
    w, h = 42, 56
    draw.rectangle([cx - w, cy - h, cx + w, cy + h], fill=(255, 255, 255), outline=col, width=3)
    draw.polygon([(cx + w - 24, cy - h), (cx + w, cy - h + 24), (cx + w - 24, cy - h + 24)], fill=(226, 232, 240), outline=col)
    draw.rectangle([cx - 32, cy - 18, cx + 32, cy + 18], fill=(15, 23, 42))
    f_pdf = load_font(22, bold=True)
    draw_centered_text(draw, cx, cy, "PDF", f_pdf, (255, 255, 255))

def draw_icon_repo_db(draw, cx, cy, col=(15, 23, 42)):
    """Globo terráqueo con paralelos (APIs / Repositorios)."""
    r = 46
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=col, width=3)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=col, width=3)
    draw.arc([cx - r, cy - 23, cx + r, cy + 23], start=0, end=180, fill=col, width=3)
    draw.arc([cx - r, cy - 23, cx + r, cy + 23], start=180, end=360, fill=col, width=3)
    draw.ellipse([cx - 19, cy - r, cx + 19, cy + r], fill=None, outline=col, width=3)

def draw_icon_doc_analysis(draw, cx, cy, col=(15, 23, 42)):
    """Documento analizado con lupa de metadatos (DOI/ISSN)."""
    w, h = 34, 48
    draw.rectangle([cx - w - 8, cy - h, cx + w - 8, cy + h], fill=(255, 255, 255), outline=col, width=3)
    draw.line([(cx - w + 4, cy - 26), (cx + w - 18, cy - 26)], fill=col, width=3)
    draw.line([(cx - w + 4, cy - 13), (cx + w - 18, cy - 13)], fill=col, width=3)
    draw.line([(cx - w + 4, cy), (cx + w - 26, cy)], fill=col, width=3)
    draw.line([(cx - w + 4, cy + 13), (cx + w - 26, cy + 13)], fill=col, width=3)
    lx, ly, lr = cx + 18, cy + 16, 22
    draw.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(255, 255, 255), outline=col, width=3)
    draw.line([(lx + 16, ly + 16), (lx + 34, ly + 34)], fill=col, width=5)

def draw_icon_web_frontend(draw, cx, cy, col=(15, 23, 42)):
    """Pantalla con código < >."""
    draw.rectangle([cx - 48, cy - 34, cx + 48, cy + 34], fill=(15, 23, 42))
    f_tag = load_font(30, bold=True)
    draw_centered_text(draw, cx, cy, "</>", f_tag, (255, 255, 255))

def draw_icon_word(draw, cx, cy, col=(15, 23, 42)):
    """Icono formal de Microsoft Word con la letra W."""
    w, h = 42, 56
    draw.rectangle([cx - w, cy - h, cx + w, cy + h], fill=(255, 255, 255), outline=col, width=3)
    draw.polygon([(cx + w - 24, cy - h), (cx + w, cy - h + 24), (cx + w - 24, cy - h + 24)], fill=(226, 232, 240), outline=col)
    draw.rectangle([cx - 32, cy - 20, cx + 32, cy + 20], fill=(15, 23, 42))
    f_w = load_font(26, bold=True)
    draw_centered_text(draw, cx, cy, "W", f_w, (255, 255, 255))

def draw_icon_ai_chip(draw, cx, cy, col=(15, 23, 42)):
    """Microchip de IA / Procesamiento con pines perimetrales."""
    draw.rectangle([cx - 32, cy - 32, cx + 32, cy + 32], fill=(241, 245, 249), outline=col, width=3)
    draw.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=col)
    for p in [-18, 0, 18]:
        draw.line([(cx + p, cy - 32), (cx + p, cy - 44)], fill=col, width=4)
        draw.line([(cx + p, cy + 32), (cx + p, cy + 44)], fill=col, width=4)
        draw.line([(cx - 32, cy + p), (cx - 44, cy + p)], fill=col, width=4)
        draw.line([(cx + 32, cy + p), (cx + 44, cy + p)], fill=col, width=4)

def draw_icon_laptop_ui(draw, cx, cy, col=(15, 23, 42)):
    """Laptop con interfaz de usuario en pantalla."""
    draw.rectangle([cx - 44, cy - 34, cx + 44, cy + 16], fill=(255, 255, 255), outline=col, width=3)
    draw.rectangle([cx - 34, cy - 24, cx + 34, cy + 6], fill=(15, 23, 42))
    f_code = load_font(19, bold=True)
    draw_centered_text(draw, cx, cy - 9, "</>", f_code, (255, 255, 255))
    draw.polygon([(cx - 56, cy + 26), (cx + 56, cy + 26), (cx + 46, cy + 16), (cx - 46, cy + 16)], fill=col)

def draw_icon_prelim_report(draw, cx, cy, col=(15, 23, 42)):
    """Documento de síntesis preliminar con líneas de texto."""
    w, h = 34, 48
    draw.rectangle([cx - w, cy - h, cx + w, cy + h], fill=(255, 255, 255), outline=col, width=3)
    draw.polygon([(cx + w - 20, cy - h), (cx + w, cy - h + 20), (cx + w - 20, cy - h + 20)], fill=(226, 232, 240), outline=col)
    for dy in [-20, -7, 6, 19, 30]:
        draw.line([(cx - 20, cy + dy), (cx + 20, cy + dy)], fill=col, width=3)

def draw_icon_expert_shield(draw, cx, cy, col=(15, 23, 42)):
    """Icono de validación por expertos con checkmark central."""
    r = 28
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=None, outline=col, width=3)
    draw.line([(cx - 13, cy), (cx - 4, cy + 10)], fill=col, width=4)
    draw.line([(cx - 4, cy + 10), (cx + 14, cy - 8)], fill=col, width=4)

def draw_icon_metrics_bars(draw, cx, cy, col=(15, 23, 42)):
    """Gráfico de barras de métricas."""
    draw.line([(cx - 34, cy + 30), (cx + 34, cy + 30)], fill=col, width=3)
    draw.line([(cx - 34, cy + 30), (cx - 34, cy - 30)], fill=col, width=3)
    bars = [(-18, 24), (-2, 42), (14, 56)]
    for dx, bh in bars:
        draw.rectangle([cx + dx - 5, cy + 30 - bh, cx + dx + 5, cy + 28], fill=col)

def draw_icon_rubric_scale(draw, cx, cy, col=(15, 23, 42)):
    """Rúbrica de evaluación con checks."""
    draw.rectangle([cx - 32, cy - 42, cx + 32, cy + 42], fill=(255, 255, 255), outline=col, width=3)
    for dy in [-20, 0, 20]:
        draw.line([(cx - 18, cy + dy), (cx - 12, cy + dy + 7)], fill=(14, 116, 144), width=3)
        draw.line([(cx - 12, cy + dy + 7), (cx - 3, cy + dy - 6)], fill=(14, 116, 144), width=3)
        draw.line([(cx + 4, cy + dy), (cx + 21, cy + dy)], fill=col, width=3)

# ==============================================================================
# GENERADOR PRINCIPAL DEL FLUJO DE 6 COLUMNAS CON ESTILO DE ENCABEZADOS Y BORDES DE IMAGEN 1
# ==============================================================================

def generar_diagrama_flujo_dsrm_estilo_imagen1():
    # Canvas amplio en 300 DPI
    W, H = 4600, 2150
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # PALETA DE COLORES (Monocromático formal estilo Imagen 1 con acento sutil)
    c_border = (15, 23, 42)            # Borde exterior negro/carbón
    c_card_border = (15, 23, 42)       # Borde de tarjetas negro/carbón (sharp)
    c_card_bg = (255, 255, 255)        # Fondo blanco
    c_dark = (15, 23, 42)              # Texto principal
    c_muted = (71, 85, 105)            # Texto secundario
    c_amber_border = (217, 119, 6)     # Borde ámbar para PDF
    c_blue_primary = (14, 116, 144)    # Azul acento para métricas

    # TIPOGRAFÍAS (+50% de tamaño)
    f_col_header = load_font(28, bold=True)
    f_card_title = load_font(31, bold=True)
    f_card_title_lg = load_font(33, bold=True)
    f_body = load_font(26, bold=False)
    f_body_b = load_font(26, bold=True)

    # GEOMETRÍA DE LAS 6 COLUMNAS
    num_cols = 6
    margin_x = 90
    gap_x = 60
    col_w = (W - 2 * margin_x - (num_cols - 1) * gap_x) // num_cols  # 686 px
    col_y = 110
    col_h = 1930

    col_titles = [
        "IDENTIFICACIÓN DEL PROBLEMA",
        "DEFINICIÓN DE OBJETIVOS",
        "DISEÑO Y DESARROLLO",
        "DEMOSTRACIÓN",
        "EVALUACIÓN",
        "COMUNICACIÓN"
    ]

    col_xs = [margin_x + i * (col_w + gap_x) for i in range(num_cols)]

    # DIBUJAR LAS 6 COLUMNAS CON EL ESTILO DE BORDE Y ENCABEZADO DE LA IMAGEN 1
    # En la Imagen 1, el marco es un rectángulo de esquinas rectas donde la línea superior
    # se interrumpe limpiamente en el centro para dar lugar al texto del encabezado:
    # ──────── TÍTULO DEL ENCABEZADO ────────
    for i in range(num_cols):
        cx = col_xs[i]
        title = col_titles[i]

        # 1. Dibujar el rectángulo exterior completo con esquinas rectas (radius=0)
        draw.rectangle([cx, col_y, cx + col_w, col_y + col_h], fill=(255, 255, 255), outline=c_border, width=3)

        # 2. Encabezado integrado en la línea superior (corte blanco y texto centrado, idéntico a Imagen 1)
        bbox_th = draw.textbbox((0, 0), title, font=f_col_header)
        tw_th = bbox_th[2] - bbox_th[0]
        pad_th = 20
        # Cortar la línea superior con un rectángulo blanco limpio
        draw.rectangle([cx + (col_w - tw_th) // 2 - pad_th, col_y - 18, cx + (col_w + tw_th) // 2 + pad_th, col_y + 18], fill=(255, 255, 255))
        # Escribir el título centrado exactamente en la línea superior
        draw_centered_text(draw, cx + col_w // 2, col_y, title, f_col_header, c_border)

        # 3. Flechas de conexión horizontales entre columnas (en el centro vertical)
        if i < num_cols - 1:
            arrow_x1 = cx + col_w + 6
            arrow_x2 = arrow_x1 + gap_x - 12
            arrow_y = col_y + col_h // 2
            draw_arrow_connector(draw, arrow_x1, arrow_y, arrow_x2, c_border)

    # PADDING Y DIMENSIONES INTERNAS DE TARJETAS
    card_pad_x = 35
    card_w = col_w - 2 * card_pad_x  # 616 px
    body_y = col_y + 40              # margen superior dentro de la columna

    # ==============================================================================
    # COLUMNA 1: IDENTIFICACIÓN DEL PROBLEMA (2 TARJETAS RECTANGULARES)
    # ==============================================================================
    col1_x = col_xs[0] + card_pad_x
    c1_h = 780
    gap1 = 80
    c1_start_y = body_y + 80

    # Tarjeta 1.1: Problemas en identificación de brecha de investigación (esquinas rectas)
    y11 = c1_start_y
    draw.rectangle([col1_x, y11, col1_x + card_w, y11 + c1_h], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_thinking_person(draw, col1_x + card_w // 2, y11 + 175, c_dark)
    draw_centered_text(draw, col1_x + card_w // 2, y11 + 355, "Problemas en identificación de", f_card_title, c_dark)
    draw_centered_text(draw, col1_x + card_w // 2, y11 + 400, "brecha de investigación", f_card_title, c_dark)
    draw_centered_text(draw, col1_x + card_w // 2, y11 + 535, "Búsqueda manual ineficiente y", f_body, c_muted)
    draw_centered_text(draw, col1_x + card_w // 2, y11 + 580, "alucinación de citas en IA genérica", f_body, c_muted)

    # Tarjeta 1.2: Documentos (PDF) (esquinas rectas con borde ámbar)
    y12 = y11 + c1_h + gap1
    draw.rectangle([col1_x, y12, col1_x + card_w, y12 + c1_h], fill=c_card_bg, outline=c_amber_border, width=3)
    draw_icon_pdf(draw, col1_x + card_w // 2, y12 + 175, c_dark)
    draw_centered_text(draw, col1_x + card_w // 2, y12 + 360, "Documentos (PDF)", f_card_title_lg, c_dark)
    draw_centered_text(draw, col1_x + card_w // 2, y12 + 510, "Carga simultánea de corpus científico", f_body, c_muted)
    draw_centered_text(draw, col1_x + card_w // 2, y12 + 560, "(Hasta 5 artículos por consulta)", f_body_b, c_dark)

    # ==============================================================================
    # COLUMNA 2: DEFINICIÓN DE OBJETIVOS (2 TARJETAS RECTANGULARES)
    # ==============================================================================
    col2_x = col_xs[1] + card_pad_x
    c2_h = 780
    gap2 = 80
    c2_start_y = body_y + 80

    # Tarjeta 2.1: Repositorio de Documentos (esquinas rectas)
    y21 = c2_start_y
    draw.rectangle([col2_x, y21, col2_x + card_w, y21 + c2_h], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_repo_db(draw, col2_x + card_w // 2, y21 + 175, c_dark)
    draw_centered_text(draw, col2_x + card_w // 2, y21 + 360, "Repositorio de Documentos", f_card_title, c_dark)
    draw_centered_text(draw, col2_x + card_w // 2, y21 + 510, "APIs Scopus / Web of Science / OpenAlex", f_body, c_muted)
    draw_centered_text(draw, col2_x + card_w // 2, y21 + 560, "Extracción de Cuartil (Q1 - Q4)", f_body_b, c_dark)

    # Tarjeta 2.2: Analiza Documento Enviado (esquinas rectas)
    y22 = y21 + c2_h + gap2
    draw.rectangle([col2_x, y22, col2_x + card_w, y22 + c2_h], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_doc_analysis(draw, col2_x + card_w // 2, y22 + 175, c_dark)
    draw_centered_text(draw, col2_x + card_w // 2, y22 + 360, "Analiza Documento Enviado", f_card_title, c_dark)
    draw_centered_text(draw, col2_x + card_w // 2, y22 + 510, "Validación automática de DOI, ISSN,", f_body, c_muted)
    draw_centered_text(draw, col2_x + card_w // 2, y22 + 560, "revista y metadatos", f_body, c_muted)

    # ==============================================================================
    # COLUMNA 3: DISEÑO Y DESARROLLO (3 TARJETAS RECTANGULARES)
    # ==============================================================================
    col3_x = col_xs[2] + card_pad_x
    c3_h1 = 580
    c3_h2 = 580
    c3_h3 = 360
    gap3 = 55
    c3_start_y = body_y + 80

    # Tarjeta 3.1: Entorno Web (Frontend) (esquinas rectas)
    y31 = c3_start_y
    draw.rectangle([col3_x, y31, col3_x + card_w, y31 + c3_h1], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_web_frontend(draw, col3_x + card_w // 2, y31 + 140, c_dark)
    draw_centered_text(draw, col3_x + card_w // 2, y31 + 300, "Entorno Web (Frontend)", f_card_title, c_dark)
    draw_centered_text(draw, col3_x + card_w // 2, y31 + 410, "Contenedor Docker en VPS", f_body, c_muted)
    draw_centered_text(draw, col3_x + card_w // 2, y31 + 460, "Oracle Cloud", f_body_b, c_dark)

    # Tarjeta 3.2: Motor de Exportación (esquinas rectas)
    y32 = y31 + c3_h1 + gap3
    draw.rectangle([col3_x, y32, col3_x + card_w, y32 + c3_h2], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_word(draw, col3_x + card_w // 2, y32 + 140, c_dark)
    draw_centered_text(draw, col3_x + card_w // 2, y32 + 300, "Motor de Exportación", f_card_title, c_dark)
    draw_centered_text(draw, col3_x + card_w // 2, y32 + 410, "Estructuración automatizada en Word", f_body, c_muted)
    draw_centered_text(draw, col3_x + card_w // 2, y32 + 460, "(.docx)", f_body_b, c_dark)

    # Tarjeta 3.3: Modelo IA (RAG & QLoRA) (esquinas rectas)
    y33 = y32 + c3_h2 + gap3
    draw.rectangle([col3_x, y33, col3_x + card_w, y33 + c3_h3], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_ai_chip(draw, col3_x + card_w // 2, y33 + 95, c_dark)
    draw_centered_text(draw, col3_x + card_w // 2, y33 + 205, "Modelo IA (RAG & QLoRA)", f_card_title, c_dark)
    draw_centered_text(draw, col3_x + card_w // 2, y33 + 280, "LLM Generativo Local cuantizado (4-bit NF4)", f_body, c_muted)

    # ==============================================================================
    # COLUMNA 4: DEMOSTRACIÓN (2 TARJETAS RECTANGULARES)
    # ==============================================================================
    col4_x = col_xs[3] + card_pad_x
    c4_h = 780
    gap4 = 80
    c4_start_y = body_y + 80

    # Tarjeta 4.1: Interfaz de Usuario Web (esquinas rectas)
    y41 = c4_start_y
    draw.rectangle([col4_x, y41, col4_x + card_w, y41 + c4_h], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_laptop_ui(draw, col4_x + card_w // 2, y41 + 175, c_dark)
    draw_centered_text(draw, col4_x + card_w // 2, y41 + 360, "Interfaz de Usuario Web", f_card_title, c_dark)
    draw_centered_text(draw, col4_x + card_w // 2, y41 + 510, "Registro de tema y ejecución de", f_body, c_muted)
    draw_centered_text(draw, col4_x + card_w // 2, y41 + 560, "consultas en línea", f_body, c_muted)

    # Tarjeta 4.2: Reporte Estado del Arte Preliminar (esquinas rectas)
    y42 = y41 + c4_h + gap4
    draw.rectangle([col4_x, y42, col4_x + card_w, y42 + c4_h], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_prelim_report(draw, col4_x + card_w // 2, y42 + 175, c_dark)
    draw_centered_text(draw, col4_x + card_w // 2, y42 + 355, "Reporte Estado del Arte", f_card_title, c_dark)
    draw_centered_text(draw, col4_x + card_w // 2, y42 + 400, "Preliminar", f_card_title, c_dark)
    draw_centered_text(draw, col4_x + card_w // 2, y42 + 535, "Síntesis generada con anclaje factual", f_body, c_muted)
    draw_centered_text(draw, col4_x + card_w // 2, y42 + 580, "al corpus científico", f_body, c_muted)

    # ==============================================================================
    # COLUMNA 5: EVALUACIÓN (4 TARJETAS RECTANGULARES)
    # ==============================================================================
    col5_x = col_xs[4] + card_pad_x
    c5_start_y = body_y + 80
    gap5 = 45
    c5_h1 = 280
    c5_h2 = 380
    c5_h3 = 430
    c5_h4 = 430

    # Tarjeta 5.1: Evaluación por Expertos (esquinas rectas estilo formal con marco doble o acento)
    y51 = c5_start_y
    draw.rectangle([col5_x, y51, col5_x + card_w, y51 + c5_h1], fill=(248, 250, 252), outline=c_card_border, width=3)
    draw_icon_expert_shield(draw, col5_x + card_w // 2, y51 + 80, c_dark)
    draw_centered_text(draw, col5_x + card_w // 2, y51 + 190, "Evaluación por Expertos", f_card_title, c_dark)

    # Tarjeta 5.2: Evaluación Reporte Preliminar (esquinas rectas)
    y52 = y51 + c5_h1 + gap5
    draw.rectangle([col5_x, y52, col5_x + card_w, y52 + c5_h2], fill=c_card_bg, outline=c_card_border, width=3)
    draw_centered_text(draw, col5_x + card_w // 2, y52 + 130, "Evaluación Reporte Preliminar", f_card_title, c_dark)
    draw_centered_text(draw, col5_x + card_w // 2, y52 + 235, "Verificación de consistencia", f_body, c_muted)
    draw_centered_text(draw, col5_x + card_w // 2, y52 + 285, "metodológica", f_body, c_muted)

    # Tarjeta 5.3: Métricas del Modelo IA (SIN DATOS NUMÉRICOS, SOLO MENCIONES)
    y53 = y52 + c5_h2 + gap5
    draw.rectangle([col5_x, y53, col5_x + card_w, y53 + c5_h3], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_metrics_bars(draw, col5_x + card_w // 2, y53 + 105, c_dark)
    draw_centered_text(draw, col5_x + card_w // 2, y53 + 230, "Métricas del Modelo IA", f_card_title, c_dark)
    draw_centered_text(draw, col5_x + card_w // 2, y53 + 330, "Precision@K, Recall@K y F1-Score", f_body_b, c_blue_primary)

    # Tarjeta 5.4: Rúbrica (TAM) (SIN DATOS NUMÉRICOS, SOLO MENCIONES)
    y54 = y53 + c5_h3 + gap5
    draw.rectangle([col5_x, y54, col5_x + card_w, y54 + c5_h4], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_rubric_scale(draw, col5_x + card_w // 2, y54 + 105, c_dark)
    draw_centered_text(draw, col5_x + card_w // 2, y54 + 230, "Rúbrica", f_card_title, c_dark)
    draw_centered_text(draw, col5_x + card_w // 2, y54 + 330, "Relevancia, Precisión y Utilidad (TAM)", f_body_b, c_dark)

    # ==============================================================================
    # COLUMNA 6: COMUNICACIÓN (2 TARJETAS RECTANGULARES)
    # ==============================================================================
    col6_x = col_xs[5] + card_pad_x
    c6_h = 780
    gap6 = 80
    c6_start_y = body_y + 80

    # Tarjeta 6.1: Reporte de Alucinación (esquinas rectas)
    y61 = c6_start_y
    draw.rectangle([col6_x, y61, col6_x + card_w, y61 + c6_h], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_word(draw, col6_x + card_w // 2, y61 + 175, c_dark)
    draw_centered_text(draw, col6_x + card_w // 2, y61 + 360, "Reporte de Alucinación", f_card_title, c_dark)
    draw_centered_text(draw, col6_x + card_w // 2, y61 + 510, "Auditoría de IA, verificación de citas", f_body, c_muted)
    draw_centered_text(draw, col6_x + card_w // 2, y61 + 560, "y trazabilidad DOI", f_body, c_muted)

    # Tarjeta 6.2: Reporte Estado del Arte (esquinas rectas)
    y62 = y61 + c6_h + gap6
    draw.rectangle([col6_x, y62, col6_x + card_w, y62 + c6_h], fill=c_card_bg, outline=c_card_border, width=3)
    draw_icon_word(draw, col6_x + card_w // 2, y62 + 175, c_dark)
    draw_centered_text(draw, col6_x + card_w // 2, y62 + 360, "Reporte Estado del Arte", f_card_title, c_dark)
    draw_centered_text(draw, col6_x + card_w // 2, y62 + 510, "Documento Word (.docx) validado", f_body, c_muted)
    draw_centered_text(draw, col6_x + card_w // 2, y62 + 560, "bajo estándar TRIPOD-LLM", f_body_b, c_dark)

    # ==============================================================================
    # GUARDAR EN ALTA DEFINICIÓN
    # ==============================================================================
    out_png = os.path.join(r"C:\Users\Christ\Documents\CAPSTONE", "Diagrama_Solucion_DSRM_6Fases.png")
    pipeline_png = os.path.join(r"C:\Users\Christ\Documents\CAPSTONE", "Diagrama_Solucion_Pipeline_Academico.png")
    artifact_png = os.path.join(r"C:\Users\Christ\.gemini\antigravity\brain\2dbb3e38-110d-4e61-b4b5-4ca1b1f89757", "Diagrama_Solucion_Pipeline_Academico.png")

    img.save(out_png, "PNG", dpi=(300, 300))
    shutil.copy(out_png, pipeline_png)
    shutil.copy(out_png, artifact_png)
    print(f"[OK] Diagrama DSRM con estilo de encabezados y bordes de Imagen 1 generado: {out_png}")

if __name__ == "__main__":
    generar_diagrama_flujo_dsrm_estilo_imagen1()
