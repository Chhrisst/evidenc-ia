# -*- coding: utf-8 -*-
"""
Generador del Diagrama de Solución Arquitectónico basado exactamente en el
estilo visual de referencia: Contenedores Macro (FASE 01 y FASE 02), tarjetas con
etiquetas numeradas circulares (01 a 07), gráficos vectoriales en cada fase,
pills de métricas, terminal de código y tarjetas de decisión tripartita con colores clínicos.
"""

import os
import shutil
import math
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

def draw_card_connector(draw, x1, y, x2, color=(59, 130, 246)):
    """Flecha de conexión con punto de anclaje circular en el origen."""
    draw.ellipse([x1 - 4, y - 4, x1 + 4, y + 4], fill=color)
    draw.line([(x1 + 4, y), (x2, y)], fill=color, width=3)
    draw.polygon([(x2, y), (x2 - 12, y - 7), (x2 - 12, y + 7)], fill=color)

def draw_card_header(draw, x, y, num_str, title_str, f_badge, f_title, badge_color):
    """Encabezado de tarjeta con círculo numérico de color y título alineado."""
    r = 15
    cx_badge = x + 30
    cy_badge = y + 25
    draw.ellipse([cx_badge - r, cy_badge - r, cx_badge + r, cy_badge + r], fill=badge_color)
    draw_centered_text(draw, cx_badge, cy_badge, num_str, f_badge, (255, 255, 255))
    
    # Título de la tarjeta a la derecha del badge
    bbox = draw.textbbox((0, 0), title_str, font=f_title)
    h = bbox[3] - bbox[1]
    draw.text((cx_badge + r + 12, cy_badge - h / 2 - 2), title_str, font=f_title, fill=badge_color)

def generar_diagrama_estilo_referencia():
    W, H = 2700, 1680
    img = Image.new("RGB", (W, H), (248, 250, 252))  # Fondo gris perla suave
    draw = ImageDraw.Draw(img)

    # TIPOGRAFÍAS
    f_banner = load_font(28, bold=True)
    f_macro_title = load_font(21, bold=True)
    f_badge = load_font(18, bold=True)
    f_card_title = load_font(20, bold=True)
    f_card_sub = load_font(16, bold=True)
    f_body = load_font(16, bold=False)
    f_body_b = load_font(16, bold=True)
    f_tag = load_font(15, bold=True)
    f_code = load_font(17, bold=True)
    f_caption = load_font(18, bold=False)

    # 1. BANNER SUPERIOR OSCURO (ESTILO EXACTO A LA REFERENCIA)
    banner_w = 1750
    banner_h = 68
    banner_x = (W - banner_w) // 2
    banner_y = 35
    draw.rounded_rectangle([banner_x, banner_y, banner_x + banner_w, banner_y + banner_h], radius=34, fill=(15, 23, 42), outline=(30, 41, 59), width=2)
    draw_centered_text(draw, W // 2, banner_y + banner_h // 2, "ARQUITECTURA DEL SISTEMA AUTOMATIZADO • FLUJO METODOLÓGICO DSRM & IAG", f_banner, (255, 255, 255))

    # ==============================================================================
    # FASE 01: CONTENEDOR MACRO (MODELADO Y VALIDACIÓN COMPUTACIONAL)
    # ==============================================================================
    m1_x = 55
    m1_y = 145
    m1_w = W - 110
    m1_h = 740
    
    # Contenedor con borde azul suave y fondo blanco
    draw.rounded_rectangle([m1_x, m1_y, m1_x + m1_w, m1_y + m1_h], radius=24, fill=(255, 255, 255), outline=(191, 219, 254), width=3)
    
    # Pestaña / Pill superior de FASE 01 (Azul brillante)
    pill1_w = 880
    pill1_h = 48
    pill1_x = m1_x + 35
    pill1_y = m1_y - 24
    draw.rounded_rectangle([pill1_x, pill1_y, pill1_x + pill1_w, pill1_y + pill1_h], radius=24, fill=(29, 78, 216), outline=(30, 64, 175), width=2)
    draw_centered_text(draw, pill1_x + pill1_w // 2, pill1_y + pill1_h // 2, "FASE 01 | MODELADO, INGESTA Y RECUPERACIÓN RAG (DSRM)", f_macro_title, (255, 255, 255))

    # Medidas de las 4 tarjetas interiores de FASE 01
    card_y = m1_y + 50
    card_h = m1_h - 75
    
    # --- TARJETA 01: CORPUS CIENTÍFICO (ENTRADA) ---
    c1_x = m1_x + 30
    c1_w = 520
    draw.rounded_rectangle([c1_x, card_y, c1_x + c1_w, card_y + card_h], radius=18, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    draw_card_header(draw, c1_x, card_y, "01", "Corpus Científico (Entrada)", f_badge, f_card_title, (37, 99, 235))
    
    # Gráfico Vectorial Central: Pila de PDFs con metadatos y lupa
    gx1 = c1_x + c1_w // 2
    gy1 = card_y + 240
    # Documento trasero
    draw.rounded_rectangle([gx1 - 95, gy1 - 130, gx1 + 55, gy1 + 70], radius=10, fill=(241, 245, 249), outline=(148, 163, 184), width=2)
    # Documento delantero
    draw.rounded_rectangle([gx1 - 65, gy1 - 100, gx1 + 85, gy1 + 100], radius=10, fill=(255, 255, 255), outline=(30, 41, 59), width=2)
    # Esquina doblada
    draw.polygon([(gx1 + 50, gy1 - 100), (gx1 + 85, gy1 - 65), (gx1 + 50, gy1 - 65)], fill=(226, 232, 240), outline=(30, 41, 59))
    # Badge PDF rojo suave
    draw.rounded_rectangle([gx1 - 50, gy1 - 85, gx1 - 5, gy1 - 55], radius=6, fill=(239, 68, 68))
    draw_centered_text(draw, gx1 - 27, gy1 - 70, "PDF", f_tag, (255, 255, 255))
    # Líneas de texto simuladas
    for ly in range(gy1 - 40, gy1 + 80, 22):
        draw.line([(gx1 - 45, ly), (gx1 + 65, ly)], fill=(203, 213, 225), width=3)
    
    # Lupa de búsqueda bibliométrica sobrepuesta
    lx, ly = gx1 + 45, gy1 + 55
    draw.ellipse([lx - 32, ly - 32, lx + 32, ly + 32], fill=(255, 255, 255), outline=(37, 99, 235), width=4)
    draw.ellipse([lx - 22, ly - 22, lx + 22, ly + 22], fill=(219, 234, 254), outline=(147, 197, 253), width=1)
    draw.line([(lx + 22, ly + 22), (lx + 46, ly + 46)], fill=(37, 99, 235), width=6)
    
    # Textos de descripción inferior
    draw_centered_text(draw, gx1, card_y + 490, "3 Fuentes | 5 PDFs Máximo por Consulta", f_body_b, (15, 23, 42))
    draw_centered_text(draw, gx1, card_y + 520, "Corpus de Evaluación: N = 300 (Q1)", f_body, (71, 85, 105))
    
    # 3 Badges / Pills inferiores
    pw = 135
    ph = 36
    px_base = c1_x + 35
    py_badge = card_y + 575
    pills = [("OpenAlex", (238, 242, 255), (99, 102, 241)), ("PyMuPDF", (254, 242, 242), (239, 68, 68)), ("Scopus Q1", (240, 253, 244), (22, 163, 74))]
    for i, (ptext, pbg, pborder) in enumerate(pills):
        px = px_base + i * 155
        draw.rounded_rectangle([px, py_badge, px + pw, py_badge + ph], radius=18, fill=pbg, outline=pborder, width=2)
        draw_centered_text(draw, px + pw // 2, py_badge + ph // 2, ptext, f_tag, pborder)

    # Flecha 01 -> 02
    draw_card_connector(draw, c1_x + c1_w + 5, card_y + card_h // 2, c1_x + c1_w + 55, (37, 99, 235))

    # --- TARJETA 02: PREPROCESAMIENTO NLP ---
    c2_x = c1_x + c1_w + 60
    c2_w = 560
    draw.rounded_rectangle([c2_x, card_y, c2_x + c2_w, card_y + card_h], radius=18, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    draw_card_header(draw, c2_x, card_y, "02", "Preprocesamiento NLP", f_badge, f_card_title, (13, 148, 136))
    
    draw_centered_text(draw, c2_x + c2_w // 2, card_y + 70, "Filtrado de Ruido + Segmentación Semántica", f_card_sub, (13, 148, 136))
    
    # Gráfico Vectorial Central: Scatter Plot / Curva de regresión (idéntico a la referencia)
    gx2 = c2_x + c2_w // 2
    gy2 = card_y + 280
    ax_w, ax_h = 360, 260
    ax_x1, ax_y1 = gx2 - ax_w // 2 + 20, gy2 - ax_h // 2
    ax_x2, ax_y2 = ax_x1 + ax_w, ax_y1 + ax_h
    
    # Ejes X e Y
    draw.line([(ax_x1, ax_y2), (ax_x2, ax_y2)], fill=(30, 41, 59), width=3)
    draw.line([(ax_x1, ax_y2), (ax_x1, ax_y1)], fill=(30, 41, 59), width=3)
    # Flechas de ejes
    draw.polygon([(ax_x2 + 10, ax_y2), (ax_x2, ax_y2 - 6), (ax_x2, ax_y2 + 6)], fill=(30, 41, 59))
    draw.polygon([(ax_x1, ax_y1 - 10), (ax_x1 - 6, ax_y1), (ax_x1 + 6, ax_y1)], fill=(30, 41, 59))
    draw_centered_text(draw, ax_x2 + 25, ax_y2, "X", f_body_b, (30, 41, 59))
    draw_centered_text(draw, ax_x1, ax_y1 - 25, "Y", f_body_b, (30, 41, 59))
    
    # Banda de confianza sombreada (polígono turquesa translúcido)
    band_pts = [
        (ax_x1 + 20, ax_y2 - 25), (ax_x2 - 20, ax_y1 + 15),
        (ax_x2 - 20, ax_y1 + 55), (ax_x1 + 20, ax_y2 - 65)
    ]
    draw.polygon(band_pts, fill=(204, 251, 241))
    
    # Línea de regresión central
    draw.line([(ax_x1 + 10, ax_y2 - 45), (ax_x2 - 10, ax_y1 + 35)], fill=(13, 148, 136), width=4)
    
    # Puntos de dispersión
    scatter_pts = [
        (ax_x1 + 45, ax_y2 - 60), (ax_x1 + 75, ax_y2 - 95), (ax_x1 + 110, ax_y2 - 85),
        (ax_x1 + 140, ax_y2 - 130), (ax_x1 + 175, ax_y2 - 120), (ax_x1 + 200, ax_y2 - 165),
        (ax_x1 + 235, ax_y2 - 150), (ax_x1 + 270, ax_y2 - 195), (ax_x1 + 300, ax_y2 - 180),
        (ax_x1 + 330, ax_y2 - 225)
    ]
    for px, py in scatter_pts:
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(15, 23, 42))
        
    # Tarjetas inferiores de extracción focalizada
    bx1 = c2_x + 35
    bx2 = c2_x + c2_w // 2 + 10
    bw = c2_w // 2 - 45
    bh = 80
    by = card_y + 535
    
    draw.rounded_rectangle([bx1, by, bx1 + bw, by + bh], radius=12, fill=(240, 253, 250), outline=(94, 234, 212), width=2)
    draw_centered_text(draw, bx1 + bw // 2, by + 26, "Extracción de Limitaciones", f_tag, (13, 148, 136))
    draw_centered_text(draw, bx1 + bw // 2, by + 54, "Discusión de debilidades", f_body, (71, 85, 105))

    draw.rounded_rectangle([bx2, by, bx2 + bw, by + bh], radius=12, fill=(240, 253, 250), outline=(94, 234, 212), width=2)
    draw_centered_text(draw, bx2 + bw // 2, by + 26, "Extracción Trabajos Futuros", f_tag, (13, 148, 136))
    draw_centered_text(draw, bx2 + bw // 2, by + 54, "Recomendaciones abiertas", f_body, (71, 85, 105))

    # Flecha 02 -> 03
    draw_card_connector(draw, c2_x + c2_w + 5, card_y + card_h // 2, c2_x + c2_w + 55, (13, 148, 136))

    # --- TARJETA 03: ENTRENAMIENTO Y ARQUITECTURA RAG ---
    c3_x = c2_x + c2_w + 60
    c3_w = 660
    draw.rounded_rectangle([c3_x, card_y, c3_x + c3_w, card_y + card_h], radius=18, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    draw_card_header(draw, c3_x, card_y, "03", "Indexación & Arquitectura RAG", f_badge, f_card_title, (79, 70, 229))
    
    # 2 Cajas superiores: 80% Train y 20% Test (Idénticas a la referencia)
    pw3 = 280
    ph3 = 54
    p3_y = card_y + 65
    
    # 80% Train
    draw.rounded_rectangle([c3_x + 35, p3_y, c3_x + 35 + pw3, p3_y + ph3], radius=12, fill=(240, 253, 244), outline=(34, 197, 94), width=2)
    draw_centered_text(draw, c3_x + 35 + pw3 // 2, p3_y + ph3 // 2, "80% Train (n = 240)", f_card_sub, (22, 163, 74))
    
    # 20% Test
    draw.rounded_rectangle([c3_x + 35 + pw3 + 30, p3_y, c3_x + 35 + 2 * pw3 + 30, p3_y + ph3], radius=12, fill=(255, 251, 235), outline=(245, 158, 11), width=2)
    draw_centered_text(draw, c3_x + 35 + pw3 + 30 + pw3 // 2, p3_y + ph3 // 2, "20% Test (n = 60)", f_card_sub, (217, 119, 6))

    # Flecha hacia componentes
    draw.line([(c3_x + 35 + pw3 // 2, p3_y + ph3), (c3_x + 35 + pw3 // 2, p3_y + ph3 + 30)], fill=(34, 197, 94), width=3)
    draw.polygon([(c3_x + 35 + pw3 // 2, p3_y + ph3 + 30), (c3_x + 35 + pw3 // 2 - 6, p3_y + ph3 + 20), (c3_x + 35 + pw3 // 2 + 6, p3_y + ph3 + 20)], fill=(34, 197, 94))

    # Cajas de modelos/componentes en dos filas (como RF Óptimo, XGBoost, etc.)
    box_w3 = 280
    box_h3 = 52
    
    # Fila 1: bge-m3 (Óptimo) con estrellita dorada/verde dibujada vectorialmente, y ChromaDB
    y_row_comp1 = p3_y + ph3 + 45
    draw.rounded_rectangle([c3_x + 35, y_row_comp1, c3_x + 35 + box_w3, y_row_comp1 + box_h3], radius=12, fill=(240, 253, 244), outline=(34, 197, 94), width=2)
    
    # Dibujar estrella vectorial de 5 puntas
    def draw_vector_star(draw, cx, cy, r=10, fill=(22, 163, 74)):
        pts = []
        for i in range(10):
            angle = i * math.pi / 5 - math.pi / 2
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rad * math.cos(angle), cy + rad * math.sin(angle)))
        draw.polygon(pts, fill=fill)
        
    draw_vector_star(draw, c3_x + 65, y_row_comp1 + box_h3 // 2, r=10, fill=(22, 163, 74))
    draw_centered_text(draw, c3_x + 35 + box_w3 // 2 + 15, y_row_comp1 + box_h3 // 2, "bge-m3 (Óptimo)", f_card_sub, (22, 163, 74))

    draw.rounded_rectangle([c3_x + 35 + box_w3 + 30, y_row_comp1, c3_x + 35 + 2 * box_w3 + 30, y_row_comp1 + box_h3], radius=12, fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw_centered_text(draw, c3_x + 35 + box_w3 + 30 + box_w3 // 2, y_row_comp1 + box_h3 // 2, "ChromaDB (Vector)", f_card_sub, (15, 23, 42))

    # Fila 2: Chunks 512 y Overlap 50
    y_row_comp2 = y_row_comp1 + box_h3 + 20
    draw.rounded_rectangle([c3_x + 35, y_row_comp2, c3_x + 35 + box_w3, y_row_comp2 + box_h3], radius=12, fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw_centered_text(draw, c3_x + 35 + box_w3 // 2, y_row_comp2 + box_h3 // 2, "Chunks 512 Tokens", f_card_sub, (15, 23, 42))

    draw.rounded_rectangle([c3_x + 35 + box_w3 + 30, y_row_comp2, c3_x + 35 + 2 * box_w3 + 30, y_row_comp2 + box_h3], radius=12, fill=(255, 255, 255), outline=(15, 23, 42), width=2)
    draw_centered_text(draw, c3_x + 35 + box_w3 + 30 + box_w3 // 2, y_row_comp2 + box_h3 // 2, "Overlap 50 Tokens", f_card_sub, (15, 23, 42))

    # Flechas bidireccionales verticales
    arr_y1 = y_row_comp2 + box_h3 + 12
    arr_y2 = arr_y1 + 45
    for cx_arr in [c3_x + 35 + box_w3 // 2, c3_x + 35 + box_w3 + 30 + box_w3 // 2]:
        draw.line([(cx_arr, arr_y1), (cx_arr, arr_y2)], fill=(99, 102, 241), width=3)
        draw.polygon([(cx_arr, arr_y1), (cx_arr - 6, arr_y1 + 8), (cx_arr + 6, arr_y1 + 8)], fill=(99, 102, 241))
        draw.polygon([(cx_arr, arr_y2), (cx_arr - 6, arr_y2 - 8), (cx_arr + 6, arr_y2 - 8)], fill=(99, 102, 241))

    # Caja inferior: Recuperación Densa Top-K
    box_bot_w = c3_w - 70
    box_bot_h = 75
    box_bot_y = arr_y2 + 15
    draw.rounded_rectangle([c3_x + 35, box_bot_y, c3_x + 35 + box_bot_w, box_bot_y + box_bot_h], radius=14, fill=(238, 242, 255), outline=(129, 140, 248), width=2)
    draw_centered_text(draw, c3_x + 35 + box_bot_w // 2, box_bot_y + 26, "Recuperación Densa de Fragmentos (Top-K = 5)", f_card_sub, (67, 56, 202))
    draw_centered_text(draw, c3_x + 35 + box_bot_w // 2, box_bot_y + 52, "Inyección de Contexto en Prompt de Auditoría", f_body, (71, 85, 105))

    # Flecha 03 -> 04
    draw_card_connector(draw, c3_x + c3_w + 5, card_y + card_h // 2, c3_x + c3_w + 55, (124, 58, 237))

    # --- TARJETA 04: MÉTRICAS (TEST) ---
    c4_x = c3_x + c3_w + 60
    c4_w = m1_x + m1_w - 30 - c4_x
    draw.rounded_rectangle([c4_x, card_y, c4_x + c4_w, card_y + card_h], radius=18, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    draw_card_header(draw, c4_x, card_y, "04", "Métricas (Test)", f_badge, f_card_title, (124, 58, 237))
    
    # Filas de métricas con pastillas púrpuras idénticas al diseño de referencia
    metrics = [
        ("Precision@5", "89.2%"),
        ("Recall@5", "86.5%"),
        ("MRR", "0.85"),
        ("F1-Score", "0.88"),
        ("Alucinación", "< 5%")
    ]
    
    my_start = card_y + 115
    my_gap = 90
    pill_m_w = 145
    pill_m_h = 48
    
    for i, (label, val) in enumerate(metrics):
        cur_y = my_start + i * my_gap
        # Texto etiqueta a la izquierda
        draw.text((c4_x + 35, cur_y + pill_m_h // 2 - 12), label, font=f_card_sub, fill=(15, 23, 42))
        # Pastilla púrpura a la derecha
        pill_x = c4_x + c4_w - 35 - pill_m_w
        draw.rounded_rectangle([pill_x, cur_y, pill_x + pill_m_w, cur_y + pill_m_h], radius=12, fill=(124, 58, 237))
        draw_centered_text(draw, pill_x + pill_m_w // 2, cur_y + pill_m_h // 2, val, f_card_sub, (255, 255, 255))

    # ==============================================================================
    # TRANSICIÓN ENTRE FASES (LÍNEA DISCONTINUA Y PASTILLA VERDE)
    # ==============================================================================
    # Sale de la base de la Tarjeta 03 hacia abajo
    trans_x = c3_x + c3_w // 2
    trans_y1 = m1_y + m1_h
    trans_y_mid = trans_y1 + 45
    
    # Línea discontinua horizontal y vertical
    draw.line([(trans_x, trans_y1), (trans_x, trans_y_mid)], fill=(16, 185, 129), width=3)
    
    # Pastilla de transición verde
    tpill_w = 460
    tpill_h = 48
    tpill_x = (W - tpill_w) // 2
    draw.rounded_rectangle([tpill_x, trans_y_mid - 24, tpill_x + tpill_w, trans_y_mid + 24], radius=24, fill=(16, 185, 129))
    draw_centered_text(draw, W // 2, trans_y_mid, "Vector Store ChromaDB & Dataset Validado", f_card_sub, (255, 255, 255))
    
    # Conexión hacia la Fase 02
    draw.line([(W // 2, trans_y_mid + 24), (W // 2, trans_y_mid + 60)], fill=(16, 185, 129), width=3)
    draw.polygon([(W // 2, trans_y_mid + 60), (W // 2 - 7, trans_y_mid + 48), (W // 2 + 7, trans_y_mid + 48)], fill=(16, 185, 129))

    # ==============================================================================
    # FASE 02: CONTENEDOR MACRO (INFERENCIA GENERATIVA Y TRIAJE DE BRECHAS)
    # ==============================================================================
    m2_x = 55
    m2_y = trans_y_mid + 65
    m2_w = W - 110
    m2_h = 630
    
    # Contenedor con borde verde suave
    draw.rounded_rectangle([m2_x, m2_y, m2_x + m2_w, m2_y + m2_h], radius=24, fill=(255, 255, 255), outline=(187, 247, 208), width=3)
    
    # Pestaña / Pill superior de FASE 02 (Verde esmeralda)
    pill2_w = 980
    pill2_h = 48
    pill2_x = m2_x + 35
    pill2_y = m2_y - 24
    draw.rounded_rectangle([pill2_x, pill2_y, pill2_x + pill2_w, pill2_y + pill2_h], radius=24, fill=(5, 150, 105), outline=(4, 120, 87), width=2)
    draw_centered_text(draw, pill2_x + pill2_w // 2, pill2_y + pill2_h // 2, "FASE 02 | INFERENCIA GENERATIVA LOCAL, AUDITORÍA Y ARTEFACTO WEB", f_macro_title, (255, 255, 255))

    card2_y = m2_y + 45
    card2_h = m2_h - 70

    # --- TARJETA 05: MODELO LOCAL QLoRA (TERMINAL NEGRO) ---
    c5_x = m2_x + 30
    c5_w = 520
    draw.rounded_rectangle([c5_x, card2_y, c5_x + c5_w, card2_y + card2_h], radius=18, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    draw_card_header(draw, c5_x, card2_y, "05", "Modelo Base & PEFT", f_badge, f_card_title, (5, 150, 105))
    
    # Terminal de código oscuro (Idéntico a la tarjeta de Firmware C++ en la referencia)
    term_w = 400
    term_h = 160
    term_x = c5_x + (c5_w - term_w) // 2
    term_y = card2_y + 110
    draw.rounded_rectangle([term_x, term_y, term_x + term_w, term_y + term_h], radius=16, fill=(15, 23, 42))
    
    # Barra de botones del terminal
    draw.ellipse([term_x + 18, term_y + 16, term_x + 28, term_y + 26], fill=(239, 68, 68))
    draw.ellipse([term_x + 34, term_y + 16, term_x + 44, term_y + 26], fill=(245, 158, 11))
    draw.ellipse([term_x + 50, term_y + 16, term_x + 60, term_y + 26], fill=(34, 197, 94))
    
    # Texto de código dentro del terminal
    draw_centered_text(draw, term_x + term_w // 2, term_y + 70, "</> Meta-Llama-3.1-8B", f_code, (147, 197, 253))
    draw_centered_text(draw, term_x + term_w // 2, term_y + 110, "adapter_qlora.bin (PEFT)", f_code, (255, 255, 255))
    
    # Descripción inferior
    draw_centered_text(draw, c5_x + c5_w // 2, card2_y + 330, "Cuantización 4-bit (NF4) / BitsAndBytes", f_body_b, (15, 23, 42))
    draw_centered_text(draw, c5_x + c5_w // 2, card2_y + 365, "Hardware: GPU NVIDIA RTX 3060 (12 GB)", f_body, (71, 85, 105))
    draw_centered_text(draw, c5_x + c5_w // 2, card2_y + 395, "Huella VRAM: 5.8 GB | Paged AdamW 8-bit", f_body, (71, 85, 105))

    # Pastilla verde inferior
    pw5 = 280
    ph5 = 38
    px5 = c5_x + (c5_w - pw5) // 2
    py5 = card2_y + 460
    draw.rounded_rectangle([px5, py5, px5 + pw5, py5 + ph5], radius=19, fill=(240, 253, 244), outline=(34, 197, 94), width=2)
    draw_centered_text(draw, px5 + pw5 // 2, py5 + ph5 // 2, "Adaptador LoRA: r=16, alpha=32", f_tag, (22, 163, 74))

    # Flecha 05 -> 06
    draw_card_connector(draw, c5_x + c5_w + 5, card2_y + card2_h // 2, c5_x + c5_w + 55, (5, 150, 105))

    # --- TARJETA 06: INFERENCIA LOCAL (DISPLAY / SERVIDOR) ---
    c6_x = c5_x + c5_w + 60
    c6_w = 560
    draw.rounded_rectangle([c6_x, card2_y, c6_x + c6_w, card2_y + card2_h], radius=18, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    draw_card_header(draw, c6_x, card2_y, "06", "Inferencia & Extracción JSON", f_badge, f_card_title, (2, 132, 199))
    
    # Gráfico Vectorial Central: Consola OLED / Servidor con onda de pulso y JSON
    disp_w = 380
    disp_h = 160
    disp_x = c6_x + (c6_w - disp_w) // 2
    disp_y = card2_y + 110
    
    # Carcasa del display
    draw.rounded_rectangle([disp_x, disp_y, disp_x + disp_w, disp_y + disp_h], radius=18, fill=(30, 41, 59), outline=(71, 85, 105), width=3)
    # Pantalla OLED azul oscuro
    draw.rounded_rectangle([disp_x + 10, disp_y + 10, disp_x + disp_w - 10, disp_y + disp_h - 10], radius=12, fill=(8, 47, 73))
    
    # Simulación de onda de inferencia / latencia
    wave_pts = [
        (disp_x + 25, disp_y + 80), (disp_x + 90, disp_y + 80),
        (disp_x + 115, disp_y + 40), (disp_x + 140, disp_y + 120),
        (disp_x + 165, disp_y + 30), (disp_x + 190, disp_y + 105),
        (disp_x + 215, disp_y + 80), (disp_x + 355, disp_y + 80)
    ]
    draw.line(wave_pts, fill=(56, 189, 248), width=3)
    
    # Brackets JSON en la esquina de la pantalla
    draw_centered_text(draw, disp_x + 60, disp_y + 40, "{ JSON }", f_tag, (125, 211, 252))
    draw_centered_text(draw, disp_x + disp_w - 70, disp_y + 40, "T = 0.1", f_tag, (56, 189, 248))
    
    # Descripción inferior
    draw_centered_text(draw, c6_x + c6_w // 2, card2_y + 330, "Servidor de Inferencia: Ollama Engine", f_body_b, (15, 23, 42))
    draw_centered_text(draw, c6_x + c6_w // 2, card2_y + 365, "Latencia Media: 1.4s / Documento", f_body, (71, 85, 105))
    draw_centered_text(draw, c6_x + c6_w // 2, card2_y + 395, "Esquema JSON Estricto y Citas Textuales", f_body, (71, 85, 105))

    # Pastilla azul inferior
    pw6 = 300
    ph6 = 38
    px6 = c6_x + (c6_w - pw6) // 2
    py6 = card2_y + 460
    draw.rounded_rectangle([px6, py6, px6 + pw6, py6 + ph6], radius=19, fill=(240, 249, 255), outline=(2, 132, 199), width=2)
    draw_centered_text(draw, px6 + pw6 // 2, py6 + ph6 // 2, "Temperatura Fija: Reproducibilidad", f_tag, (2, 132, 199))

    # Flecha 06 -> 07
    draw_card_connector(draw, c6_x + c6_w + 5, card2_y + card2_h // 2, c6_x + c6_w + 55, (22, 163, 74))

    # --- TARJETA 07: TAXONOMÍA DE BRECHAS Y TRIAJE (3 TARJETAS CLÍNICAS) ---
    c7_x = c6_x + c6_w + 60
    c7_w = m2_x + m2_w - 30 - c7_x
    draw.rounded_rectangle([c7_x, card2_y, c7_x + c7_w, card2_y + card2_h], radius=18, fill=(255, 255, 255), outline=(226, 232, 240), width=2)
    draw_card_header(draw, c7_x, card2_y, "07", "Auditoría de Brechas y Validación de Expertos", f_badge, f_card_title, (22, 163, 74))
    
    # 3 Tarjetas de decisión (Verde, Amarilla, Roja) idénticas a la referencia
    tcard_w = (c7_w - 80) // 3
    tcard_h = 320
    tcard_y = card2_y + 80
    
    # 1. VERDE: RESUELVE LA BRECHA
    tx1 = c7_x + 25
    draw.rounded_rectangle([tx1, tcard_y, tx1 + tcard_w, tcard_y + tcard_h], radius=16, fill=(240, 253, 244), outline=(134, 239, 172), width=3)
    # Escudo con Checkmark
    cx_s1 = tx1 + tcard_w // 2
    cy_s1 = tcard_y + 65
    draw.ellipse([cx_s1 - 38, cy_s1 - 38, cx_s1 + 38, cy_s1 + 38], fill=(34, 197, 94))
    draw.line([(cx_s1 - 15, cy_s1), (cx_s1 - 4, cy_s1 + 12)], fill=(255, 255, 255), width=5)
    draw.line([(cx_s1 - 4, cy_s1 + 12), (cx_s1 + 17, cy_s1 - 12)], fill=(255, 255, 255), width=5)
    
    draw_centered_text(draw, cx_s1, tcard_y + 155, "Resuelve la Brecha", f_card_sub, (22, 163, 74))
    draw_centered_text(draw, cx_s1, tcard_y + 205, "Evidencia concluyente", f_body_b, (15, 23, 42))
    draw_centered_text(draw, cx_s1, tcard_y + 240, "Brecha cerrada y validada", f_body, (71, 85, 105))
    draw_centered_text(draw, cx_s1, tcard_y + 275, "Consistencia bibliométrica", f_body, (71, 85, 105))

    # 2. AMARILLO/ÁMBAR: RESUELVE A MEDIAS
    tx2 = tx1 + tcard_w + 15
    draw.rounded_rectangle([tx2, tcard_y, tx2 + tcard_w, tcard_y + tcard_h], radius=16, fill=(255, 251, 235), outline=(252, 211, 77), width=3)
    # Triángulo de advertencia
    cx_s2 = tx2 + tcard_w // 2
    cy_s2 = tcard_y + 65
    draw.polygon([(cx_s2, cy_s2 - 38), (cx_s2 - 40, cy_s2 + 32), (cx_s2 + 40, cy_s2 + 32)], fill=(245, 158, 11))
    draw_centered_text(draw, cx_s2, cy_s2 + 5, "!", load_font(34, bold=True), (255, 255, 255))
    
    draw_centered_text(draw, cx_s2, tcard_y + 155, "Resuelve a Medias", f_card_sub, (217, 119, 6))
    draw_centered_text(draw, cx_s2, tcard_y + 205, "Avance preliminar", f_body_b, (15, 23, 42))
    draw_centered_text(draw, cx_s2, tcard_y + 240, "Limitaciones declaradas", f_body, (71, 85, 105))
    draw_centered_text(draw, cx_s2, tcard_y + 275, "Brecha abierta parcial", f_body, (71, 85, 105))

    # 3. ROJO: NO RESUELVE LA BRECHA
    tx3 = tx2 + tcard_w + 15
    draw.rounded_rectangle([tx3, tcard_y, tx3 + tcard_w, tcard_y + tcard_h], radius=16, fill=(254, 242, 242), outline=(252, 165, 165), width=3)
    # Círculo con Cruz / Onda de riesgo
    cx_s3 = tx3 + tcard_w // 2
    cy_s3 = tcard_y + 65
    draw.ellipse([cx_s3 - 38, cy_s3 - 38, cx_s3 + 38, cy_s3 + 38], fill=(239, 68, 68))
    draw.line([(cx_s3 - 14, cy_s3 - 14), (cx_s3 + 14, cy_s3 + 14)], fill=(255, 255, 255), width=5)
    draw.line([(cx_s3 + 14, cy_s3 - 14), (cx_s3 - 14, cy_s3 + 14)], fill=(255, 255, 255), width=5)
    
    draw_centered_text(draw, cx_s3, tcard_y + 155, "No Resuelve la Brecha", f_card_sub, (220, 38, 38))
    draw_centered_text(draw, cx_s3, tcard_y + 205, "Brecha abierta persistente", f_body_b, (15, 23, 42))
    draw_centered_text(draw, cx_s3, tcard_y + 240, "Sin avance empírico", f_body, (71, 85, 105))
    draw_centered_text(draw, cx_s3, tcard_y + 275, "Oportunidad de tesis", f_body, (71, 85, 105))

    # Barra Inferior de Validación y Artefacto
    val_y = tcard_y + tcard_h + 30
    val_w = c7_w - 50
    val_h = 75
    draw.rounded_rectangle([c7_x + 25, val_y, c7_x + 25 + val_w, val_y + val_h], radius=14, fill=(248, 250, 252), outline=(203, 213, 225), width=2)
    draw_centered_text(draw, c7_x + 25 + val_w // 2, val_y + 24, "Validación por Juicio de Expertos Médicos: Coeficiente V de Aiken ≥ 0.80 (p < 0.05)", f_body_b, (15, 23, 42))
    draw_centered_text(draw, c7_x + 25 + val_w // 2, val_y + 52, "Artefacto Entregable: Plataforma Web (Next.js / Docker) + Exportación Informe Word (.docx)", f_body, (71, 85, 105))

    # Pie de figura académico
    draw_centered_text(draw, W // 2, H - 30, "Figura 1. Diagrama de arquitectura del sistema automatizado de identificación de brechas de investigación (Metodología DSRM & TinyML/IAG).", f_caption, (71, 85, 105))

    out_png = os.path.join(r"C:\Users\Christ\Documents\CAPSTONE", "Diagrama_Solucion_Estilo_Referencia.png")
    pipeline_png = os.path.join(r"C:\Users\Christ\Documents\CAPSTONE", "Diagrama_Solucion_Pipeline_Academico.png")
    artifact_png = os.path.join(r"C:\Users\Christ\.gemini\antigravity\brain\2dbb3e38-110d-4e61-b4b5-4ca1b1f89757", "Diagrama_Solucion_Pipeline_Academico.png")
    
    img.save(out_png, "PNG", dpi=(300, 300))
    shutil.copy(out_png, pipeline_png)
    shutil.copy(out_png, artifact_png)
    print(f"[OK] Diagrama estilo referencia generado: {out_png}")

if __name__ == "__main__":
    generar_diagrama_estilo_referencia()
