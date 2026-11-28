# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

def load_font(size, bold=False, italic=False):
    candidates = []
    if bold and italic:
        candidates = ["arialbi.ttf", "segoeuiz.ttf", "calibriz.ttf"]
    elif bold:
        candidates = ["arialbd.ttf", "segoeuib.ttf", "calibrib.ttf"]
    elif italic:
        candidates = ["ariali.ttf", "segoeuii.ttf", "calibrii.ttf"]
    else:
        candidates = ["arial.ttf", "segoeui.ttf", "calibri.ttf"]
    for c in candidates:
        fp = os.path.join(r"C:\Windows\Fonts", c)
        if os.path.exists(fp):
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()

def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    current = ""
    for w in words:
        test = (current + " " + w).strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = w
    if current:
        lines.append(current)
    return lines

def draw_centered_multiline(draw, cx, y, lines, font, fill, line_spacing=5):
    curr_y = y
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        lw = bbox[2] - bbox[0]
        lh = bbox[3] - bbox[1]
        draw.text((cx - lw / 2, curr_y), line, font=font, fill=fill)
        curr_y += lh + line_spacing
    return curr_y

def draw_down_arrow(draw, cx, y1, y2, color):
    draw.line([(cx, y1), (cx, y2 - 6)], fill=color, width=3)
    draw.polygon([(cx - 6, y2 - 8), (cx + 6, y2 - 8), (cx, y2)], fill=color)

def draw_right_chevron(draw, cx, cy, color):
    size = 11
    draw.line([(cx - 5, cy - size), (cx + 6, cy), (cx - 5, cy + size)], fill=color, width=4, joint="curve")

def draw_vector_icon(draw, cx, cy, kind, color, bg_tint):
    # Círculo/Badge de fondo para el ícono vectorial
    r = 22
    draw.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=10, fill=bg_tint, outline=color, width=2)
    
    if kind == "search":
        # Lupa
        draw.ellipse([cx - 10, cy - 10, cx + 4, cy + 4], outline=color, width=3)
        draw.line([(cx + 3, cy + 3), (cx + 11, cy + 11)], fill=color, width=3)
    elif kind == "pdf":
        # Hoja de documento con esquina doblada
        draw.polygon([(cx - 9, cy - 12), (cx + 4, cy - 12), (cx + 9, cy - 7), (cx + 9, cy + 12), (cx - 9, cy + 12)], outline=color, width=2)
        draw.line([(cx - 5, cy - 2), (cx + 5, cy - 2)], fill=color, width=2)
        draw.line([(cx - 5, cy + 4), (cx + 5, cy + 4)], fill=color, width=2)
    elif kind == "globe":
        # Globo / Red
        draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], outline=color, width=2)
        draw.ellipse([cx - 5, cy - 11, cx + 5, cy + 11], outline=color, width=2)
        draw.line([(cx - 11, cy), (cx + 11, cy)], fill=color, width=2)
    elif kind == "check_doc":
        # Checkmark en círculo
        draw.line([(cx - 7, cy), (cx - 2, cy + 6), (cx + 8, cy - 6)], fill=color, width=3, joint="curve")
    elif kind == "web":
        # Monitor / Ventana web
        draw.rounded_rectangle([cx - 12, cy - 9, cx + 12, cy + 7], radius=3, outline=color, width=2)
        draw.line([(cx - 5, cy + 11), (cx + 5, cy + 11)], fill=color, width=2)
        draw.line([(cx, cy + 7), (cx, cy + 11)], fill=color, width=2)
    elif kind == "docx":
        # Documento Word 'W'
        draw.rounded_rectangle([cx - 10, cy - 11, cx + 10, cy + 11], radius=2, outline=color, width=2)
        f_w = load_font(14, bold=True)
        wb = draw.textbbox((0, 0), "W", font=f_w)
        draw.text((cx - (wb[2]-wb[0])//2, cy - (wb[3]-wb[1])//2 - 1), "W", font=f_w, fill=color)
    elif kind == "chip":
        # Microchip IA
        draw.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], outline=color, width=2)
        for offset in [-4, 0, 4]:
            draw.line([(cx + offset, cy - 12), (cx + offset, cy - 8)], fill=color, width=2)
            draw.line([(cx + offset, cy + 8), (cx + offset, cy + 12)], fill=color, width=2)
            draw.line([(cx - 12, cy + offset), (cx - 8, cy + offset)], fill=color, width=2)
            draw.line([(cx + 8, cy + offset), (cx + 12, cy + offset)], fill=color, width=2)
    elif kind == "alert":
        # Triángulo de alerta
        draw.polygon([(cx, cy - 11), (cx - 12, cy + 10), (cx + 12, cy + 10)], outline=color, width=2)
        draw.line([(cx, cy - 4), (cx, cy + 3)], fill=color, width=2)
        draw.ellipse([cx - 1.5, cy + 5.5, cx + 1.5, cy + 8.5], fill=color)
    elif kind == "shield":
        # Escudo validado
        draw.polygon([(cx, cy - 12), (cx + 10, cy - 8), (cx + 10, cy + 2), (cx, cy + 12), (cx - 10, cy + 2), (cx - 10, cy - 8)], outline=color, width=2)
        draw.line([(cx - 4, cy), (cx - 1, cy + 4), (cx + 5, cy - 4)], fill=color, width=2)
    elif kind == "metrics":
        # Gráfico de barras
        draw.line([(cx - 10, cy + 9), (cx + 10, cy + 9)], fill=color, width=2)
        draw.rectangle([cx - 8, cy + 1, cx - 4, cy + 9], fill=color)
        draw.rectangle([cx - 2, cy - 4, cx + 2, cy + 9], fill=color)
        draw.rectangle([cx + 4, cy - 9, cx + 8, cy + 9], fill=color)


# ==============================================================================
# 1. GENERADOR: DIAGRAMA MODERNO OSCURO MEJORADO (6 STAGES SIMÉTRICOS)
# ==============================================================================
def generate_modern_dark_diagram(out_path):
    W, H = 2400, 1080
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)

    f_badge = load_font(15, bold=True)
    f_main_title = load_font(28, bold=True)
    f_stage_num = load_font(15, bold=True)
    f_stage_title = load_font(17, bold=True)
    f_box_title = load_font(16, bold=True)
    f_box_sub = load_font(13, bold=False)
    f_box_sub_b = load_font(13, bold=True)
    f_pill = load_font(15, bold=True)
    f_caption = load_font(17, bold=True)

    # Cabecera Superior
    badge_txt = "METODOLOGÍA DESIGN SCIENCE RESEARCH (DSRM)"
    bb = draw.textbbox((0, 0), badge_txt, font=f_badge)
    bw = bb[2] - bb[0] + 36
    draw.rounded_rectangle([W//2 - bw//2, 26, W//2 + bw//2, 58], radius=16, fill=(224, 242, 254), outline=(186, 230, 253), width=2)
    draw.text((W//2 - (bb[2]-bb[0])//2, 33), badge_txt, font=f_badge, fill=(3, 105, 161))

    title_txt = "DIAGRAMA DE SOLUCIÓN: ARQUITECTURA HÍBRIDA E IDENTIFICACIÓN DE BRECHAS CON IA"
    tb = draw.textbbox((0, 0), title_txt, font=f_main_title)
    draw.text((W//2 - (tb[2]-tb[0])//2, 70), title_txt, font=f_main_title, fill=(15, 23, 42))

    margin_x = 45
    gap_x = 30
    total_w = W - 2 * margin_x
    card_w = (total_w - 5 * gap_x) // 6
    card_top = 132
    card_bottom = 978

    stages_data = [
        {
            "num": "STAGE 1",
            "title": "IDENTIFICACIÓN DEL\nPROBLEMA",
            "highlight": False,
            "blocks": [
                {"type": "box", "icon": "search", "title": "Problemas en identificación de brecha de investigación", "sub": "Revisión manual extensa y riesgo de alucinación en IA comercial", "sub_color": (148, 163, 184), "border": (251, 191, 36), "tint": (45, 38, 20)},
                {"type": "arrow"},
                {"type": "box", "icon": "pdf", "title": "Corpus Documental (PDF)", "sub": "Carga simultánea (Mín. 5 artículos)", "sub_color": (251, 113, 133), "border": (244, 63, 94), "tint": (55, 20, 32)}
            ]
        },
        {
            "num": "STAGE 2",
            "title": "DEFINICIÓN DE\nOBJETIVOS",
            "highlight": False,
            "blocks": [
                {"type": "box", "icon": "globe", "title": "Repositorio de Documentos", "sub": "Scopus / Web of Science / Crossref\nExtracción de Cuartil (Q1 - Q4)", "sub_color": (56, 189, 248), "border": (14, 165, 233), "tint": (15, 42, 68)},
                {"type": "arrow"},
                {"type": "box", "icon": "check_doc", "title": "Analiza Documento Enviado", "sub": "Extracción automática de DOI, ISSN, revista e indexación", "sub_color": (148, 163, 184), "border": (71, 85, 105), "tint": (30, 41, 59)}
            ]
        },
        {
            "num": "STAGE 3",
            "title": "DISEÑO Y\nDESARROLLO",
            "highlight": True,
            "blocks": [
                {"type": "box", "icon": "web", "title": "Entorno Web (Frontend)", "sub": "Contenedor Docker en VPS Oracle Cloud\nGestión de sesiones y PostgreSQL", "sub_color": (56, 189, 248), "border": (14, 165, 233), "tint": (15, 42, 68)},
                {"type": "arrow"},
                {"type": "box", "icon": "docx", "title": "Motor de Exportación", "sub": "Generación automatizada en Word (.docx)", "sub_color": (226, 232, 240), "border": (56, 189, 248), "tint": (15, 42, 68)},
                {"type": "arrow"},
                {"type": "box", "icon": "chip", "title": "Modelo IA (RAG)", "sub": "BGE-large-en + FAISS\nLLM Generativo Local (Llama 3.1)", "sub_color": (192, 132, 252), "border": (168, 85, 247), "tint": (46, 22, 68)}
            ]
        },
        {
            "num": "STAGE 4",
            "title": "DEMOSTRACIÓN",
            "highlight": False,
            "blocks": [
                {"type": "box", "icon": "web", "title": "Interfaz de Usuario Web", "sub": "Registro de tema de investigación y ejecución de consultas", "sub_color": (148, 163, 184), "border": (14, 165, 233), "tint": (15, 42, 68)},
                {"type": "arrow"},
                {"type": "pill", "text": "DEMOSTRACIÓN"},
                {"type": "arrow"},
                {"type": "box", "icon": "docx", "title": "Reporte Estado del Arte Preliminar", "sub": "Síntesis estructurada con anclaje factual al corpus PDF", "sub_color": (56, 189, 248), "border": (71, 85, 105), "tint": (30, 41, 59)}
            ]
        },
        {
            "num": "STAGE 5",
            "title": "EVALUACIÓN",
            "highlight": False,
            "blocks": [
                {"type": "pill", "text": "Evaluación por Expertos"},
                {"type": "box", "title": "Evaluación Reporte Preliminar", "sub": "Contrastación de coherencia y citas", "sub_color": (148, 163, 184), "border": (71, 85, 105)},
                {"type": "box", "title": "Métricas del Modelo IA", "sub": "Precision@K, Recall@K y F1-Score", "sub_color": (56, 189, 248), "border": (14, 165, 233)},
                {"type": "box", "title": "Selección de Expertos", "sub": "Investigadores / Ingenieros Docentes", "sub_color": (148, 163, 184), "border": (71, 85, 105)},
                {"type": "box", "title": "Cuestionario & Rúbrica", "sub": "Relevancia, Precisión y Utilidad (TAM)", "sub_color": (56, 189, 248), "border": (14, 165, 233)}
            ]
        },
        {
            "num": "STAGE 6",
            "title": "COMUNICACIÓN",
            "highlight": False,
            "blocks": [
                {"type": "box", "icon": "alert", "title": "Reporte de Alucinación", "sub": "Auditoría algorítmica de fidelidad documental y trazabilidad DOI", "sub_color": (251, 191, 36), "border": (245, 158, 11), "tint": (48, 34, 14)},
                {"type": "arrow"},
                {"type": "box", "icon": "shield", "title": "Reporte Estado del Arte", "sub": "Documento Word (.docx) final validado bajo estándar TRIPOD-LLM", "sub_color": (52, 211, 153), "border": (16, 185, 129), "tint": (14, 48, 38)}
            ]
        }
    ]

    for idx, st in enumerate(stages_data):
        x1 = margin_x + idx * (card_w + gap_x)
        x2 = x1 + card_w
        cx = (x1 + x2) // 2

        draw.rounded_rectangle([x1 + 4, card_top + 6, x2 + 4, card_bottom + 6], radius=18, fill=(203, 213, 225))

        outline_col = (56, 189, 248) if st["highlight"] else (45, 55, 72)
        outline_w = 3 if st["highlight"] else 2
        draw.rounded_rectangle([x1, card_top, x2, card_bottom], radius=18, fill=(20, 28, 44), outline=outline_col, width=outline_w)

        nb = draw.textbbox((0, 0), st["num"], font=f_stage_num)
        draw.text((cx - (nb[2]-nb[0])//2, card_top + 22), st["num"], font=f_stage_num, fill=(56, 189, 248))

        t_lines = st["title"].split("\n")
        if len(t_lines) == 1:
            draw_centered_multiline(draw, cx, card_top + 54, t_lines, f_stage_title, (255, 255, 255))
        else:
            draw_centered_multiline(draw, cx, card_top + 45, t_lines, f_stage_title, (255, 255, 255), line_spacing=4)

        line_y = card_top + 102
        draw.line([(x1 + 22, line_y), (x2 - 22, line_y)], fill=(14, 165, 233), width=3)

        inner_top = line_y + 20
        inner_bottom = card_bottom - 20
        avail_h = inner_bottom - inner_top

        blocks = st["blocks"]
        b_heights = []
        for b in blocks:
            if b["type"] == "arrow":
                b_heights.append(34)
            elif b["type"] == "pill":
                b_heights.append(52)
            elif b["type"] == "box":
                num_boxes = sum(1 for x in blocks if x["type"] == "box")
                if num_boxes >= 4:
                    b_heights.append(122)
                elif num_boxes == 3:
                    b_heights.append(190)
                else:
                    b_heights.append(260)

        total_bh = sum(b_heights)
        rem_space = max(0, avail_h - total_bh)
        gap_b = rem_space // (len(blocks) + 1)

        curr_y = inner_top + gap_b
        pad_in = 18
        box_w = card_w - 2 * pad_in

        for b, bh in zip(blocks, b_heights):
            bx1 = x1 + pad_in
            bx2 = x2 - pad_in

            if b["type"] == "arrow":
                draw_down_arrow(draw, cx, curr_y + 2, curr_y + bh - 2, (100, 116, 139))

            elif b["type"] == "pill":
                draw.rounded_rectangle([bx1, curr_y, bx2, curr_y + bh], radius=12, fill=(14, 132, 202), outline=(56, 189, 248), width=2)
                pb = draw.textbbox((0, 0), b["text"], font=f_pill)
                draw.text((cx - (pb[2]-pb[0])//2, curr_y + (bh - (pb[3]-pb[1]))//2 - 2), b["text"], font=f_pill, fill=(255, 255, 255))

            elif b["type"] == "box":
                b_col = b.get("border", (71, 85, 105))
                draw.rounded_rectangle([bx1, curr_y, bx2, curr_y + bh], radius=12, fill=(15, 23, 42), outline=b_col, width=2)

                t_wrapped = wrap_text(draw, b["title"], f_box_title, box_w - 26)
                s_lines = []
                for sp in b["sub"].split("\n"):
                    s_lines.extend(wrap_text(draw, sp, f_box_sub_b, box_w - 24))

                has_icon = "icon" in b
                icon_space = 58 if has_icon else 0
                total_content_h = icon_space + len(t_wrapped) * 22 + len(s_lines) * 18 + 8
                start_y = curr_y + max(14, (bh - total_content_h) // 2)

                if has_icon:
                    draw_vector_icon(draw, cx, start_y + 22, b["icon"], b_col, b.get("tint", (30, 41, 59)))
                    start_y += 56

                next_y = draw_centered_multiline(draw, cx, start_y, t_wrapped, f_box_title, (255, 255, 255), line_spacing=4)
                draw_centered_multiline(draw, cx, next_y + 6, s_lines, f_box_sub_b, b["sub_color"], line_spacing=3)

            curr_y += bh + gap_b

        if idx < 5:
            conn_x = x2 + gap_x // 2
            conn_y = (card_top + card_bottom) // 2
            draw_right_chevron(draw, conn_x, conn_y, (14, 165, 233))

    cap_txt = "Figura 1. Diagrama de solución propuesto bajo la metodología DSRM (6 fases), integrando APIs bibliométricas, plataforma web en Docker y motor RAG local."
    cb = draw.textbbox((0, 0), cap_txt, font=f_caption)
    draw.text((W//2 - (cb[2]-cb[0])//2, 1018), cap_txt, font=f_caption, fill=(30, 41, 59))

    img.save(out_path, "PNG", dpi=(300, 300))
    print("Saved Modern Dark Diagram:", out_path)


# ==============================================================================
# 2. GENERADOR: ESTILO FORMAL ACADÉMICO (COMO FIGURA 11 / PAPER BLANCO Y AZUL)
# ==============================================================================
def generate_academic_clean_diagram(out_path):
    W, H = 2400, 1080
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)

    f_banner_title = load_font(28, bold=True)
    f_banner_sub = load_font(17, italic=False)
    f_stage_num = load_font(14, bold=True)
    f_stage_title = load_font(16, bold=True)
    f_box_title = load_font(16, bold=True)
    f_box_sub = load_font(13, bold=False)
    f_box_sub_b = load_font(13, bold=True)
    f_pill = load_font(15, bold=True)
    f_footer_title = load_font(17, bold=True)
    f_footer_sub = load_font(15, bold=False)

    draw.rectangle([0, 0, W, 110], fill=(18, 38, 64))
    bt = "DIAGRAMA DE SOLUCIÓN: METODOLOGÍA DSRM PARA IDENTIFICACIÓN DE BRECHAS CON IA"
    bt_b = draw.textbbox((0, 0), bt, font=f_banner_title)
    draw.text((W//2 - (bt_b[2]-bt_b[0])//2, 24), bt, font=f_banner_title, fill=(255, 255, 255))

    bs = "Flujo metodológico en 6 etapas: Ingesta Bibliométrica (Scopus/WoS)  --->  Arquitectura Híbrida (Docker VPS + RAG Local)  --->  Validación de Expertos"
    bs_b = draw.textbbox((0, 0), bs, font=f_banner_sub)
    draw.text((W//2 - (bs_b[2]-bs_b[0])//2, 68), bs, font=f_banner_sub, fill=(203, 213, 225))

    margin_x = 45
    gap_x = 32
    total_w = W - 2 * margin_x
    card_w = (total_w - 5 * gap_x) // 6
    card_top = 145
    card_bottom = 915

    header_colors = [
        (44, 62, 80),    # Stage 1
        (31, 97, 141),   # Stage 2
        (11, 83, 148),   # Stage 3
        (20, 110, 160),  # Stage 4
        (17, 122, 101),  # Stage 5
        (30, 132, 73),   # Stage 6
    ]

    stages_data = [
        {
            "num": "STAGE 1",
            "title": "IDENTIFICACIÓN DEL\nPROBLEMA",
            "blocks": [
                {"type": "box", "icon": "search", "title": "Problemas en identificación de brecha de investigación", "sub": "Búsqueda manual ineficiente y alucinación de citas en IA genérica", "accent": (44, 62, 80)},
                {"type": "arrow"},
                {"type": "box", "icon": "pdf", "title": "Documentos (PDF)", "sub": "Carga simultánea de corpus científico (Mínimo 5 artículos)", "accent": (192, 57, 43), "highlight_bg": (253, 242, 242)}
            ]
        },
        {
            "num": "STAGE 2",
            "title": "DEFINICIÓN DE\nOBJETIVOS",
            "blocks": [
                {"type": "box", "icon": "globe", "title": "Repositorio de Documentos", "sub": "APIs Scopus / Web of Science\nExtracción de Cuartil (Q1 - Q4)", "accent": (31, 97, 141), "highlight_bg": (240, 248, 255)},
                {"type": "arrow"},
                {"type": "box", "icon": "check_doc", "title": "Analiza Documento Enviado", "sub": "Validación automática de DOI, ISSN, revista y metadatos", "accent": (44, 62, 80)}
            ]
        },
        {
            "num": "STAGE 3",
            "title": "DISEÑO Y\nDESARROLLO",
            "blocks": [
                {"type": "box", "icon": "web", "title": "Entorno Web (Frontend)", "sub": "Contenedor Docker en VPS Oracle Cloud", "accent": (11, 83, 148), "highlight_bg": (240, 248, 255)},
                {"type": "arrow"},
                {"type": "box", "icon": "docx", "title": "Motor de Exportación", "sub": "Estructuración automatizada en Word (.docx)", "accent": (44, 62, 80)},
                {"type": "arrow"},
                {"type": "box", "icon": "chip", "title": "Modelo IA (RAG)", "sub": "BGE-large-en | FAISS\nLLM Generativo Local (Llama 3.1)", "accent": (108, 52, 131), "highlight_bg": (248, 240, 255)}
            ]
        },
        {
            "num": "STAGE 4",
            "title": "DEMOSTRACIÓN",
            "blocks": [
                {"type": "box", "icon": "web", "title": "Interfaz de Usuario Web", "sub": "Registro de tema y ejecución de consultas en línea", "accent": (20, 110, 160)},
                {"type": "arrow"},
                {"type": "pill", "text": "DEMOSTRACIÓN", "color": (20, 110, 160)},
                {"type": "arrow"},
                {"type": "box", "icon": "docx", "title": "Reporte Estado del Arte Preliminar", "sub": "Síntesis generada con anclaje factual al corpus", "accent": (44, 62, 80), "highlight_bg": (240, 248, 255)}
            ]
        },
        {
            "num": "STAGE 5",
            "title": "EVALUACIÓN",
            "blocks": [
                {"type": "pill", "text": "Evaluación por Expertos", "color": (17, 122, 101)},
                {"type": "box", "title": "Evaluación Reporte Preliminar", "sub": "Verificación de consistencia metodológica", "accent": (44, 62, 80)},
                {"type": "box", "title": "Métricas del Modelo IA", "sub": "Precision@K, Recall@K y F1-Score", "accent": (17, 122, 101), "highlight_bg": (238, 250, 246)},
                {"type": "box", "title": "Selección de Expertos", "sub": "Investigadores / Ingenieros Docentes", "accent": (44, 62, 80)},
                {"type": "box", "title": "Cuestionario & Rúbrica", "sub": "Relevancia, Precisión y Utilidad (TAM)", "accent": (17, 122, 101), "highlight_bg": (238, 250, 246)}
            ]
        },
        {
            "num": "STAGE 6",
            "title": "COMUNICACIÓN",
            "blocks": [
                {"type": "box", "icon": "alert", "title": "Reporte de Alucinación", "sub": "Auditoría de IA, verificación de citas y trazabilidad DOI", "accent": (211, 84, 0), "highlight_bg": (254, 249, 231)},
                {"type": "arrow"},
                {"type": "box", "icon": "shield", "title": "Reporte Estado del Arte", "sub": "Documento Word (.docx) validado bajo estándar TRIPOD-LLM", "accent": (30, 132, 73), "highlight_bg": (234, 250, 241)}
            ]
        }
    ]

    for idx, st in enumerate(stages_data):
        x1 = margin_x + idx * (card_w + gap_x)
        x2 = x1 + card_w
        cx = (x1 + x2) // 2
        h_col = header_colors[idx]

        draw.rounded_rectangle([x1 + 3, card_top + 4, x2 + 3, card_bottom + 4], radius=16, fill=(226, 232, 240))
        draw.rounded_rectangle([x1, card_top, x2, card_bottom], radius=16, fill=(255, 255, 255), outline=(203, 213, 225), width=2)

        head_h = 92
        draw.rounded_rectangle([x1, card_top, x2, card_top + head_h], radius=16, fill=h_col)
        draw.rectangle([x1, card_top + head_h - 16, x2, card_top + head_h], fill=h_col)

        nb = draw.textbbox((0, 0), st["num"], font=f_stage_num)
        draw.text((cx - (nb[2]-nb[0])//2, card_top + 14), st["num"], font=f_stage_num, fill=(214, 234, 248))

        t_lines = st["title"].split("\n")
        if len(t_lines) == 1:
            draw_centered_multiline(draw, cx, card_top + 44, t_lines, f_stage_title, (255, 255, 255))
        else:
            draw_centered_multiline(draw, cx, card_top + 36, t_lines, f_stage_title, (255, 255, 255), line_spacing=3)

        inner_top = card_top + head_h + 18
        inner_bottom = card_bottom - 18
        avail_h = inner_bottom - inner_top
        blocks = st["blocks"]

        b_heights = []
        for b in blocks:
            if b["type"] == "arrow":
                b_heights.append(30)
            elif b["type"] == "pill":
                b_heights.append(48)
            elif b["type"] == "box":
                num_boxes = sum(1 for x in blocks if x["type"] == "box")
                if num_boxes >= 4:
                    b_heights.append(120)
                elif num_boxes == 3:
                    b_heights.append(165)
                else:
                    b_heights.append(235)

        total_bh = sum(b_heights)
        rem_space = max(0, avail_h - total_bh)
        gap_b = rem_space // (len(blocks) + 1)

        curr_y = inner_top + gap_b
        pad_in = 16
        box_w = card_w - 2 * pad_in

        for b, bh in zip(blocks, b_heights):
            bx1 = x1 + pad_in
            bx2 = x2 - pad_in

            if b["type"] == "arrow":
                draw_down_arrow(draw, cx, curr_y + 2, curr_y + bh - 2, (100, 116, 139))

            elif b["type"] == "pill":
                p_col = b["color"]
                draw.rounded_rectangle([bx1, curr_y, bx2, curr_y + bh], radius=10, fill=p_col)
                pb = draw.textbbox((0, 0), b["text"], font=f_pill)
                draw.text((cx - (pb[2]-pb[0])//2, curr_y + (bh - (pb[3]-pb[1]))//2 - 2), b["text"], font=f_pill, fill=(255, 255, 255))

            elif b["type"] == "box":
                bg_col = b.get("highlight_bg", (248, 250, 252))
                acc_col = b.get("accent", (71, 85, 105))
                draw.rounded_rectangle([bx1, curr_y, bx2, curr_y + bh], radius=10, fill=bg_col, outline=acc_col, width=2)

                t_wrapped = wrap_text(draw, b["title"], f_box_title, box_w - 24)
                s_lines = []
                for sp in b["sub"].split("\n"):
                    s_lines.extend(wrap_text(draw, sp, f_box_sub, box_w - 24))

                has_icon = "icon" in b
                icon_space = 52 if has_icon else 0
                total_txt_h = icon_space + len(t_wrapped) * 21 + len(s_lines) * 18 + 8
                start_ty = curr_y + max(10, (bh - total_txt_h) // 2)

                if has_icon:
                    draw_vector_icon(draw, cx, start_ty + 20, b["icon"], acc_col, (255, 255, 255))
                    start_ty += 50

                next_y = draw_centered_multiline(draw, cx, start_ty, t_wrapped, f_box_title, (15, 23, 42), line_spacing=4)
                draw_centered_multiline(draw, cx, next_y + 6, s_lines, f_box_sub_b if "highlight_bg" in b else f_box_sub, acc_col if "highlight_bg" in b else (51, 65, 85), line_spacing=3)

            curr_y += bh + gap_b

        if idx < 5:
            ax1 = x2 + 4
            ax2 = x2 + gap_x - 4
            ay = (card_top + card_bottom) // 2
            draw.line([(ax1, ay), (ax2 - 6, ay)], fill=(100, 116, 139), width=4)
            draw.polygon([(ax2 - 10, ay - 7), (ax2 - 10, ay + 7), (ax2, ay)], fill=(100, 116, 139))

    foot_top = 945
    foot_bottom = 1045
    draw.rounded_rectangle([margin_x, foot_top, W - margin_x, foot_bottom], radius=12, fill=(241, 245, 249), outline=(186, 210, 235), width=2)

    ft1 = "INFRAESTRUCTURA HÍBRIDA DESACOPLADA Y GARANTÍA DE ANCLAJE FACTUAL (RAG)"
    ft1_b = draw.textbbox((0, 0), ft1, font=f_footer_title)
    draw.text((W//2 - (ft1_b[2]-ft1_b[0])//2, foot_top + 16), ft1, font=f_footer_title, fill=(15, 23, 42))

    ft2 = "Frontend Web & PostgreSQL: Contenedor Docker en Oracle Cloud VPS (HTTPS)   |   Túnel SSH Cifrado   |   Backend IA Local: Ollama (Llama 3.1) + BGE-large-en + FAISS"
    ft2_b = draw.textbbox((0, 0), ft2, font=f_footer_sub)
    draw.text((W//2 - (ft2_b[2]-ft2_b[0])//2, foot_top + 52), ft2, font=f_footer_sub, fill=(51, 65, 85))

    img.save(out_path, "PNG", dpi=(300, 300))
    print("Saved Academic Clean Diagram:", out_path)

if __name__ == "__main__":
    generate_modern_dark_diagram(r"C:\Users\Christ\Documents\CAPSTONE\Diagrama_Solucion_Oscuro_Mejorado.png")
    generate_academic_clean_diagram(r"C:\Users\Christ\Documents\CAPSTONE\Diagrama_Solucion_Academico_Limpio.png")
