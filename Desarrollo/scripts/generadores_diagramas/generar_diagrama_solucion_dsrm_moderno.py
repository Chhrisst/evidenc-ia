# -*- coding: utf-8 -*-
"""
Generador del Diagrama de Arquitectura de la Solución (DSRM)
Reproduce con máxima fidelidad la estructura original del usuario:
- Columna izquierda de Entradas (Documentos PDF y APIs de Repositorios)
- Macro-contenedor central "Arquitectura de la Solución (DSRM)" con:
    * Entorno Web (Frontend) con borde discontinuo azul: Interfaz Web y Motor de Exportación
    * Conector central API REST con comunicación bidireccional
    * Motor de Procesamiento IA (Backend) con borde discontinuo azul: Centro de Docs (DATASET/ChromaDB), Metodología DSRM (matriz de 6 fases) y Modelo IA (RAG & QLoRA)
- Columna derecha de Salidas (Reporte Estado del Arte, Reporte de Alucinación y Métricas)
Alineado simétricamente con bordes limpios, gráficos vectoriales y tipografía de 300 DPI.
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

def draw_clean_arrow_h(draw, x1, y, x2, color=(15, 23, 42)):
    """Flecha horizontal limpia."""
    draw.line([(x1, y), (x2, y)], fill=color, width=4)
    if x2 > x1:
        draw.polygon([(x2, y), (x2 - 16, y - 9), (x2 - 16, y + 9)], fill=color)
    else:
        draw.polygon([(x2, y), (x2 + 16, y - 9), (x2 + 16, y + 9)], fill=color)

def draw_clean_arrow_v_bidirectional(draw, x, y1, y2, color=(2, 132, 199)):
    """Flecha vertical bidireccional limpia."""
    draw.line([(x, y1), (x, y2)], fill=color, width=4)
    draw.polygon([(x, y1), (x - 9, y1 + 16), (x + 9, y1 + 16)], fill=color)
    draw.polygon([(x, y2), (x - 9, y2 - 16), (x + 9, y2 - 16)], fill=color)

def draw_dashed_rectangle(draw, x1, y1, x2, y2, color, width=2, dash_len=10, gap_len=6):
    """Dibuja un rectángulo con línea discontinua (dashed) idéntico a la plantilla original."""
    # Línea superior
    x = x1
    while x < x2:
        draw.line([(x, y1), (min(x + dash_len, x2), y1)], fill=color, width=width)
        x += dash_len + gap_len
    # Línea inferior
    x = x1
    while x < x2:
        draw.line([(x, y2), (min(x + dash_len, x2), y2)], fill=color, width=width)
        x += dash_len + gap_len
    # Línea izquierda
    y = y1
    while y < y2:
        draw.line([(x1, y), (x1, min(y + dash_len, y2))], fill=color, width=width)
        y += dash_len + gap_len
    # Línea derecha
    y = y1
    while y < y2:
        draw.line([(x2, y), (x2, min(y + dash_len, y2))], fill=color, width=width)
        y += dash_len + gap_len

# ==============================================================================
# ICONOS VECTORIALES ESTILIZADOS
# ==============================================================================

def draw_icon_pdf(draw, cx, cy, col=(15, 23, 42)):
    """Documento PDF con badge negro."""
    draw.rounded_rectangle([cx - 24, cy - 32, cx + 24, cy + 32], radius=6, fill=(255, 255, 255), outline=col, width=3)
    draw.polygon([(cx + 10, cy - 32), (cx + 24, cy - 18), (cx + 10, cy - 18)], fill=(226, 232, 240), outline=col)
    draw.rounded_rectangle([cx - 20, cy - 12, cx + 20, cy + 12], radius=4, fill=(15, 23, 42))
    f_pdf = load_font(14, bold=True)
    draw_centered_text(draw, cx, cy, "PDF", f_pdf, (255, 255, 255))

def draw_icon_globe_api(draw, cx, cy, col=(15, 23, 42)):
    """Globo terráqueo con paralelos y meridianos (APIs de Repositorios)."""
    r = 28
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=col, width=3)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=col, width=2)
    draw.arc([cx - r, cy - 14, cx + r, cy + 14], start=0, end=180, fill=col, width=2)
    draw.arc([cx - r, cy - 14, cx + r, cy + 14], start=180, end=360, fill=col, width=2)
    draw.ellipse([cx - 12, cy - r, cx + 12, cy + r], fill=None, outline=col, width=2)

def draw_icon_web_ui(draw, cx, cy, col=(15, 23, 42)):
    """Insignia de código < > para Interfaz de Usuario Web."""
    draw.rounded_rectangle([cx - 30, cy - 22, cx + 30, cy + 22], radius=8, fill=(15, 23, 42))
    f_tag = load_font(20, bold=True)
    draw_centered_text(draw, cx, cy, "</>", f_tag, (255, 255, 255))

def draw_icon_word_export(draw, cx, cy, col=(15, 23, 42)):
    """Insignia W de documento Word."""
    draw.rounded_rectangle([cx - 24, cy - 32, cx + 24, cy + 32], radius=6, fill=(255, 255, 255), outline=col, width=3)
    draw.polygon([(cx + 10, cy - 32), (cx + 24, cy - 18), (cx + 10, cy - 18)], fill=(226, 232, 240), outline=col)
    draw.rounded_rectangle([cx - 20, cy - 14, cx + 20, cy + 14], radius=4, fill=(15, 23, 42))
    f_w = load_font(18, bold=True)
    draw_centered_text(draw, cx, cy, "W", f_w, (255, 255, 255))

def draw_icon_database(draw, cx, cy, col=(15, 23, 42)):
    """Base de datos cilíndrica de 3 capas."""
    w, h_layer = 26, 12
    for i, dy in enumerate([-16, 0, 16]):
        draw.ellipse([cx - w, cy + dy - h_layer // 2, cx + w, cy + dy + h_layer // 2], fill=(241, 245, 249), outline=col, width=3)
        if i < 2:
            draw.line([(cx - w, cy + dy), (cx - w, cy + dy + 16)], fill=col, width=3)
            draw.line([(cx + w, cy + dy), (cx + w, cy + dy + 16)], fill=col, width=3)

def draw_icon_ai_chip(draw, cx, cy, col=(15, 23, 42)):
    """Microchip IA / GPU con pines perimetrales."""
    draw.rounded_rectangle([cx - 22, cy - 22, cx + 22, cy + 22], radius=6, fill=(241, 245, 249), outline=col, width=3)
    draw.rounded_rectangle([cx - 12, cy - 12, cx + 12, cy + 12], radius=3, fill=col)
    for p in [-14, 0, 14]:
        draw.line([(cx + p, cy - 22), (cx + p, cy - 30)], fill=col, width=3)
        draw.line([(cx + p, cy + 22), (cx + p, cy + 30)], fill=col, width=3)
        draw.line([(cx - 22, cy + p), (cx - 30, cy + p)], fill=col, width=3)
        draw.line([(cx + 22, cy + p), (cx + 30, cy + p)], fill=col, width=3)

def draw_icon_doc_lines(draw, cx, cy, col=(15, 23, 42)):
    """Documento de Reporte del Estado del Arte con líneas de texto."""
    draw.rounded_rectangle([cx - 22, cy - 30, cx + 22, cy + 30], radius=6, fill=(255, 255, 255), outline=col, width=3)
    draw.polygon([(cx + 8, cy - 30), (cx + 22, cy - 16), (cx + 8, cy - 16)], fill=(226, 232, 240), outline=col)
    for dy in [-16, -6, 4, 14, 22]:
        draw.line([(cx - 14, cy + dy), (cx + 14, cy + dy)], fill=col, width=2)

def draw_icon_shield_audit(draw, cx, cy, col=(15, 23, 42)):
    """Escudo de seguridad y auditoría de alucinaciones."""
    pts = [
        (cx, cy - 28), (cx + 24, cy - 18), (cx + 24, cy + 6),
        (cx, cy + 28), (cx - 24, cy + 6), (cx - 24, cy - 18)
    ]
    draw.polygon(pts, fill=(255, 255, 255), outline=col)
    draw.line([(cx - 9, cy), (cx - 2, cy + 8)], fill=col, width=4)
    draw.line([(cx - 2, cy + 8), (cx + 11, cy - 8)], fill=col, width=4)

def draw_icon_metrics_chart(draw, cx, cy, col=(15, 23, 42)):
    """Gráfico de barras de métricas cuantitativas."""
    draw.line([(cx - 24, cy + 22), (cx + 24, cy + 22)], fill=col, width=3)
    draw.line([(cx - 24, cy + 22), (cx - 24, cy - 22)], fill=col, width=3)
    bars = [(-14, 16), (-2, 32), (10, 42)]
    for dx, bh in bars:
        draw.rectangle([cx + dx - 4, cy + 22 - bh, cx + dx + 4, cy + 20], fill=col)

# ==============================================================================
# GENERADOR PRINCIPAL DEL DIAGRAMA
# ==============================================================================

def generar_diagrama_solucion_dsrm_moderno():
    # Canvas amplio y simétrico en ultra alta definición (300 DPI)
    W, H = 2800, 1500
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # TIPOGRAFÍAS DE ALTA LEGIBILIDAD
    f_main_title = load_font(27, bold=True)
    f_comp_title = load_font(21, bold=True, italic=True)
    f_card_title = load_font(21, bold=True)
    f_body = load_font(18, bold=False)
    f_body_b = load_font(18, bold=True)
    f_sub_body = load_font(16, bold=False)
    f_dsrm_num = load_font(16, bold=True)
    f_dsrm_txt = load_font(15, bold=False)
    f_pill = load_font(18, bold=True)

    c_blue_primary = (14, 116, 144)      # Azul petróleo formal
    c_blue_border = (2, 132, 199)        # Azul tecnológico para marcos DSRM
    c_dark = (15, 23, 42)                # Texto principal oscuro
    c_muted = (71, 85, 105)              # Texto secundario gris

    # Coordenadas maestras del contenedor central
    center_x = 640
    center_w = 1520
    center_y = 110
    center_h = 1280
    cy_mid = center_y + center_h // 2  # 750 (Centro vertical simétrico)

    # ==============================================================================
    # 1. COLUMNA IZQUIERDA: ENTRADA (SIMÉTRICAMENTE CENTRADA RESPECTO AL EJE Y)
    # ==============================================================================
    col1_x = 70
    col1_w = 460
    
    # Alturas y posiciones simétricas
    card_in_h = 250
    gap_in = 60
    c11_y = cy_mid - card_in_h - gap_in // 2  # 750 - 250 - 30 = 470
    c12_y = cy_mid + gap_in // 2              # 750 + 30 = 780

    # Tarjeta 1.1: Documentos (PDF)
    draw.rectangle([col1_x, c11_y, col1_x + col1_w, c11_y + card_in_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_pdf(draw, col1_x + col1_w // 2, c11_y + 65, c_dark)
    draw_centered_text(draw, col1_x + col1_w // 2, c11_y + 135, "Documentos (PDF)", f_card_title, c_dark)
    draw_centered_text(draw, col1_x + col1_w // 2, c11_y + 180, "Carga simultánea", f_body, c_muted)
    draw_centered_text(draw, col1_x + col1_w // 2, c11_y + 212, "(Hasta 5 artículos por consulta)", f_body_b, c_dark)

    # Tarjeta 1.2: APIs de Repositorios
    draw.rectangle([col1_x, c12_y, col1_x + col1_w, c12_y + card_in_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_globe_api(draw, col1_x + col1_w // 2, c12_y + 65, c_dark)
    draw_centered_text(draw, col1_x + col1_w // 2, c12_y + 135, "APIs de Repositorios", f_card_title, c_dark)
    draw_centered_text(draw, col1_x + col1_w // 2, c12_y + 180, "OpenAlex / Scopus Q1", f_body_b, c_dark)
    draw_centered_text(draw, col1_x + col1_w // 2, c12_y + 212, "Extracción de Metadatos y Cuartil", f_body, c_muted)

    # Flecha izquierda -> Contenedor central (exactamente en el centro vertical)
    draw_clean_arrow_h(draw, col1_x + col1_w + 10, cy_mid, center_x - 10, c_dark)

    # ==============================================================================
    # 2. MACRO-CONTENEDOR CENTRAL: ARQUITECTURA DE LA SOLUCIÓN (DSRM)
    # ==============================================================================

    # Marco exterior azul continuo
    draw.rectangle([center_x, center_y, center_x + center_w, center_y + center_h], fill=(255, 255, 255), outline=c_blue_border, width=3)
    
    # Título superior del marco exterior con cortes laterales limpios
    title_main = "Arquitectura de la Solución (DSRM)"
    bbox_tm = draw.textbbox((0, 0), title_main, font=f_main_title)
    tw_tm = bbox_tm[2] - bbox_tm[0]
    draw.rectangle([center_x + (center_w - tw_tm) // 2 - 25, center_y - 14, center_x + (center_w + tw_tm) // 2 + 25, center_y + 14], fill=(255, 255, 255))
    draw_centered_text(draw, center_x + center_w // 2, center_y, title_main, f_main_title, c_blue_border)

    # --------------------------------------------------------------------------
    # SUB-CONTENEDOR SUPERIOR: ENTORNO WEB (FRONTEND) CON BORDE DISCONTINUO
    # --------------------------------------------------------------------------
    fe_x = center_x + 50
    fe_y = center_y + 40
    fe_w = center_w - 100
    fe_h = 360
    draw_dashed_rectangle(draw, fe_x, fe_y, fe_x + fe_w, fe_y + fe_h, c_blue_border, width=2, dash_len=10, gap_len=6)
    
    # Pestaña del sub-contenedor Frontend (blanqueado dinámico con icono de navegador)
    txt_fe = "Entorno Web (Frontend)"
    bbox_fe = draw.textbbox((0, 0), txt_fe, font=f_comp_title)
    w_fe_txt = bbox_fe[2] - bbox_fe[0]
    tab_fe_w = 48 + w_fe_txt + 30
    draw.rectangle([fe_x + 30, fe_y - 18, fe_x + 30 + tab_fe_w, fe_y + 18], fill=(255, 255, 255))
    
    # Mini icono vectorial de ventana web / navegador
    ix_fe = fe_x + 54
    iy_fe = fe_y
    draw.rounded_rectangle([ix_fe - 14, iy_fe - 10, ix_fe + 14, iy_fe + 10], radius=3, fill=(241, 245, 249), outline=c_blue_border, width=2)
    draw.line([(ix_fe - 14, iy_fe - 3), (ix_fe + 14, iy_fe - 3)], fill=c_blue_border, width=1)
    draw.ellipse([ix_fe - 10, iy_fe - 7, ix_fe - 7, iy_fe - 4], fill=c_blue_border)
    draw.ellipse([ix_fe - 5, iy_fe - 7, ix_fe - 2, iy_fe - 4], fill=c_blue_border)
    draw.ellipse([ix_fe, iy_fe - 7, ix_fe + 3, iy_fe - 4], fill=c_blue_border)
    
    draw.text((ix_fe + 24, fe_y - 15), txt_fe, font=f_comp_title, fill=c_blue_border)

    # Tarjeta FE 1: Interfaz de Usuario Web
    c_fe1_w = 620
    c_fe1_h = 265
    c_fe1_x = fe_x + 55
    c_fe1_y = fe_y + 50
    draw.rectangle([c_fe1_x, c_fe1_y, c_fe1_x + c_fe1_w, c_fe1_y + c_fe1_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_web_ui(draw, c_fe1_x + c_fe1_w // 2, c_fe1_y + 65, c_dark)
    draw_centered_text(draw, c_fe1_x + c_fe1_w // 2, c_fe1_y + 135, "Interfaz de Usuario Web", f_card_title, c_dark)
    draw_centered_text(draw, c_fe1_x + c_fe1_w // 2, c_fe1_y + 180, "Registro de tema de investigación", f_body, c_muted)
    draw_centered_text(draw, c_fe1_x + c_fe1_w // 2, c_fe1_y + 215, "Consulta de metadatos y visualización de grafo", f_body, c_muted)

    # Tarjeta FE 2: Motor de Exportación
    c_fe2_w = 620
    c_fe2_h = 265
    c_fe2_x = fe_x + fe_w - 55 - c_fe2_w
    c_fe2_y = fe_y + 50
    draw.rectangle([c_fe2_x, c_fe2_y, c_fe2_x + c_fe2_w, c_fe2_y + c_fe2_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_word_export(draw, c_fe2_x + c_fe2_w // 2, c_fe2_y + 65, c_dark)
    draw_centered_text(draw, c_fe2_x + c_fe2_w // 2, c_fe2_y + 135, "Motor de Exportación", f_card_title, c_dark)
    draw_centered_text(draw, c_fe2_x + c_fe2_w // 2, c_fe2_y + 180, "Generación de Reporte Word", f_body, c_muted)
    draw_centered_text(draw, c_fe2_x + c_fe2_w // 2, c_fe2_y + 215, "(Estado del Arte estructurado con DOIs)", f_body, c_muted)

    # --------------------------------------------------------------------------
    # COMUNICACIÓN CENTRAL: API REST (BIDIRECCIONAL)
    # --------------------------------------------------------------------------
    mid_y_start = fe_y + fe_h + 15
    mid_y_end = mid_y_start + 120
    mid_cx = center_x + center_w // 2

    # Flecha bidireccional vertical
    draw_clean_arrow_v_bidirectional(draw, mid_cx, mid_y_start + 5, mid_y_end - 5, c_blue_border)
    
    # Pastilla central de API REST
    api_txt = "API REST (Comunicación Interna / FastAPI)"
    bbox_api = draw.textbbox((0, 0), api_txt, font=f_pill)
    w_api = bbox_api[2] - bbox_api[0] + 40
    h_api = 44
    draw.rounded_rectangle([mid_cx - w_api // 2, (mid_y_start + mid_y_end) // 2 - h_api // 2, mid_cx + w_api // 2, (mid_y_start + mid_y_end) // 2 + h_api // 2], radius=10, fill=(255, 255, 255), outline=c_blue_border, width=2)
    draw_centered_text(draw, mid_cx, (mid_y_start + mid_y_end) // 2, api_txt, f_pill, c_blue_border)

    # --------------------------------------------------------------------------
    # SUB-CONTENEDOR INFERIOR: MOTOR DE PROCESAMIENTO IA (BACKEND) CON BORDE DISCONTINUO
    # --------------------------------------------------------------------------
    be_x = center_x + 50
    be_y = mid_y_end + 15
    be_w = center_w - 100
    be_h = 705
    draw_dashed_rectangle(draw, be_x, be_y, be_x + be_w, be_y + be_h, c_blue_border, width=2, dash_len=10, gap_len=6)
    
    # Pestaña del sub-contenedor Backend (blanqueado dinámico con icono de servidor)
    txt_be = "Motor de Procesamiento IA (Backend)"
    bbox_be = draw.textbbox((0, 0), txt_be, font=f_comp_title)
    w_be_txt = bbox_be[2] - bbox_be[0]
    tab_be_w = 48 + w_be_txt + 30
    draw.rectangle([be_x + 30, be_y - 18, be_x + 30 + tab_be_w, be_y + 18], fill=(255, 255, 255))
    
    # Mini icono vectorial de servidor / rack
    ix_be = be_x + 54
    iy_be = be_y
    draw.rounded_rectangle([ix_be - 13, iy_be - 11, ix_be + 13, iy_be - 1], radius=2, fill=(241, 245, 249), outline=c_blue_border, width=2)
    draw.ellipse([ix_be + 6, iy_be - 7, ix_be + 8, iy_be - 5], fill=c_blue_border)
    draw.rounded_rectangle([ix_be - 13, iy_be + 1, ix_be + 13, iy_be + 11], radius=2, fill=(241, 245, 249), outline=c_blue_border, width=2)
    draw.ellipse([ix_be + 6, iy_be + 5, ix_be + 8, iy_be + 7], fill=c_blue_border)
    
    draw.text((ix_be + 24, be_y - 15), txt_be, font=f_comp_title, fill=c_blue_border)

    # Anchos de las 3 tarjetas inferiores
    card_be_h = 580
    card_be_y = be_y + 60
    card_be_w = 420
    
    # Tarjeta BE 1: Centro de Docs. (DATASET)
    c_be1_x = be_x + 40
    draw.rectangle([c_be1_x, card_be_y, c_be1_x + card_be_w, card_be_y + card_be_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_database(draw, c_be1_x + card_be_w // 2, card_be_y + 90, c_dark)
    draw_centered_text(draw, c_be1_x + card_be_w // 2, card_be_y + 190, "Centro de Docs.", f_card_title, c_dark)
    draw_centered_text(draw, c_be1_x + card_be_w // 2, card_be_y + 225, "(DATASET)", f_card_title, c_dark)
    draw_centered_text(draw, c_be1_x + card_be_w // 2, card_be_y + 285, "Base Vectorial ChromaDB", f_body_b, c_dark)
    draw_centered_text(draw, c_be1_x + card_be_w // 2, card_be_y + 325, "Embeddings: BAAI/bge-m3", f_body, c_muted)
    draw_centered_text(draw, c_be1_x + card_be_w // 2, card_be_y + 365, "Indexación Semántica Local", f_body, c_muted)
    draw_centered_text(draw, c_be1_x + card_be_w // 2, card_be_y + 405, "División 80/20 (n = 300 Q1)", f_body, c_muted)
    draw_centered_text(draw, c_be1_x + card_be_w // 2, card_be_y + 455, "Recuperación Densa Top-K", f_body_b, c_blue_border)

    # Tarjeta BE 2: Metodología DSRM (Cuadrícula formal de 6 fases idéntica al original)
    c_be2_x = be_x + (be_w - 460) // 2
    c_be2_w = 460
    draw.rectangle([c_be2_x, card_be_y, c_be2_x + c_be2_w, card_be_y + card_be_h], fill=(255, 255, 255), outline=c_blue_border, width=2)
    
    # Encabezado DSRM
    draw_centered_text(draw, c_be2_x + c_be2_w // 2, card_be_y + 45, "Metodología DSRM", f_card_title, c_blue_border)
    draw.line([(c_be2_x + 30, card_be_y + 75), (c_be2_x + c_be2_w - 30, card_be_y + 75)], fill=c_blue_border, width=1)

    # Cuadrícula 2x3 de fases DSRM con descriptores académicos armónicos
    dsrm_sub_w = 190
    dsrm_sub_h = 135
    col_l_x = c_be2_x + 25
    col_r_x = c_be2_x + c_be2_w - 25 - dsrm_sub_w
    
    phases = [
        # Fila 1
        (col_l_x, card_be_y + 100, "1. Identificación", "del problema"),
        (col_r_x, card_be_y + 100, "2. Definición", "de objetivos"),
        # Fila 2
        (col_l_x, card_be_y + 255, "3. Diseño y", "Desarrollo"),
        (col_r_x, card_be_y + 255, "4. Demostración", "(Prototipo)"),
        # Fila 3
        (col_l_x, card_be_y + 410, "5. Evaluación", "(Juicio / TAM)"),
        (col_r_x, card_be_y + 410, "6. Comunicación", "(Tesis / Reporte)")
    ]
    
    for px, py, l1, l2 in phases:
        draw.rectangle([px, py, px + dsrm_sub_w, py + dsrm_sub_h], fill=(248, 250, 252), outline=c_blue_border, width=2)
        draw_centered_text(draw, px + dsrm_sub_w // 2, py + dsrm_sub_h // 2 - 14, l1, f_dsrm_num, c_dark)
        draw_centered_text(draw, px + dsrm_sub_w // 2, py + dsrm_sub_h // 2 + 14, l2, f_dsrm_txt, c_muted)

    # Tarjeta BE 3: Modelo IA (RAG & QLoRA)
    c_be3_x = be_x + be_w - 40 - card_be_w
    draw.rectangle([c_be3_x, card_be_y, c_be3_x + card_be_w, card_be_y + card_be_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_ai_chip(draw, c_be3_x + card_be_w // 2, card_be_y + 90, c_dark)
    draw_centered_text(draw, c_be3_x + card_be_w // 2, card_be_y + 190, "Modelo IA", f_card_title, c_dark)
    draw_centered_text(draw, c_be3_x + card_be_w // 2, card_be_y + 225, "(RAG & QLoRA)", f_card_title, c_dark)
    draw_centered_text(draw, c_be3_x + card_be_w // 2, card_be_y + 285, "Meta-Llama-3.1-8B-Instruct", f_body_b, c_dark)
    draw_centered_text(draw, c_be3_x + card_be_w // 2, card_be_y + 325, "Cuantización 4-bit (bitsandbytes)", f_body, c_muted)
    draw_centered_text(draw, c_be3_x + card_be_w // 2, card_be_y + 365, "Adaptador PEFT / LoRA (r=16)", f_body, c_muted)
    draw_centered_text(draw, c_be3_x + card_be_w // 2, card_be_y + 405, "Aceleración GPU RTX 3060", f_body, c_muted)
    draw_centered_text(draw, c_be3_x + card_be_w // 2, card_be_y + 455, "Salida Estricta en Esquema JSON", f_body_b, c_blue_border)

    # Flecha Contenedor central -> Columna derecha (exactamente en el centro vertical)
    draw_clean_arrow_h(draw, center_x + center_w + 10, cy_mid, center_x + center_w + 100, c_dark)

    # ==============================================================================
    # 3. COLUMNA DERECHA: SALIDAS (SIMÉTRICAMENTE CENTRADA RESPECTO AL EJE Y)
    # ==============================================================================
    col3_x = 2270
    col3_w = 460
    
    card_out_h = 230
    gap_out = 50
    total_out_h = 3 * card_out_h + 2 * gap_out  # 690 + 100 = 790
    c3_start_y = cy_mid - total_out_h // 2      # 750 - 395 = 355
    
    c31_y = c3_start_y
    c32_y = c3_start_y + card_out_h + gap_out
    c33_y = c3_start_y + 2 * (card_out_h + gap_out)
    
    # Tarjeta 3.1: Reporte Estado del Arte
    draw.rectangle([col3_x, c31_y, col3_x + col3_w, c31_y + card_out_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_doc_lines(draw, col3_x + col3_w // 2, c31_y + 55, c_dark)
    draw_centered_text(draw, col3_x + col3_w // 2, c31_y + 130, "Reporte Estado del Arte", f_card_title, c_dark)
    draw_centered_text(draw, col3_x + col3_w // 2, c31_y + 170, "Documento Word (.docx) generado", f_body, c_muted)
    draw_centered_text(draw, col3_x + col3_w // 2, c31_y + 200, "Trazabilidad de Citas y DOIs", f_body_b, c_dark)

    # Tarjeta 3.2: Reporte de Alucinación
    draw.rectangle([col3_x, c32_y, col3_x + col3_w, c32_y + card_out_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_shield_audit(draw, col3_x + col3_w // 2, c32_y + 55, c_dark)
    draw_centered_text(draw, col3_x + col3_w // 2, c32_y + 130, "Reporte de Alucinación", f_card_title, c_dark)
    draw_centered_text(draw, col3_x + col3_w // 2, c32_y + 170, "Auditoría de IA (Tasa HR < 5%)", f_body, c_muted)
    draw_centered_text(draw, col3_x + col3_w // 2, c32_y + 200, "Verificación Factual de Evidencia", f_body_b, c_dark)

    # Tarjeta 3.3: Métricas
    draw.rectangle([col3_x, c33_y, col3_x + col3_w, c33_y + card_out_h], fill=(255, 255, 255), outline=c_dark, width=2)
    draw_icon_metrics_chart(draw, col3_x + col3_w // 2, c33_y + 55, c_dark)
    draw_centered_text(draw, col3_x + col3_w // 2, c33_y + 130, "Métricas y Validación", f_card_title, c_dark)
    draw_centered_text(draw, col3_x + col3_w // 2, c33_y + 170, "F1-Score: 0.88 / Precision: 89.2%", f_body_b, c_dark)
    draw_centered_text(draw, col3_x + col3_w // 2, c33_y + 200, "Juicio de Expertos (V de Aiken ≥ 0.80) / TAM", f_sub_body, c_muted)

    # Guardar imagen en alta resolución
    out_png = os.path.join(r"C:\Users\Christ\Documents\CAPSTONE", "Diagrama_Solucion_DSRM_Fiel.png")
    pipeline_png = os.path.join(r"C:\Users\Christ\Documents\CAPSTONE", "Diagrama_Solucion_Pipeline_Academico.png")
    artifact_png = os.path.join(r"C:\Users\Christ\.gemini\antigravity\brain\2dbb3e38-110d-4e61-b4b5-4ca1b1f89757", "Diagrama_Solucion_Pipeline_Academico.png")
    
    img.save(out_png, "PNG", dpi=(300, 300))
    shutil.copy(out_png, pipeline_png)
    shutil.copy(out_png, artifact_png)
    print(f"[OK] Diagrama fiel refinado DSRM generado: {out_png}")

if __name__ == "__main__":
    generar_diagrama_solucion_dsrm_moderno()
