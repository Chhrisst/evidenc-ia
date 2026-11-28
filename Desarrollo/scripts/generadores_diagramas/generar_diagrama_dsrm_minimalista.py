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
    draw.line([(cx, y1), (cx, y2 - 8)], fill=color, width=3)
    draw.polygon([(cx - 6, y2 - 9), (cx + 6, y2 - 9), (cx, y2)], fill=color)

def draw_right_arrow(draw, cx, cy, color):
    draw.line([(cx - 10, cy - 12), (cx + 4, cy), (cx - 10, cy + 12)], fill=color, width=4, joint="curve")

def draw_minimalist_vector_icon(draw, cx, cy, kind, color, bg_fill, border_color):
    r = 24  # Radio aumentado para mejor proporción visual
    draw.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=10, fill=bg_fill, outline=border_color, width=2)
    
    if kind == "problem":
        # Silueta humana + idea
        draw.ellipse([cx - 6, cy - 13, cx + 6, cy - 1], outline=color, width=2)
        draw.arc([cx - 12, cy + 1, cx + 12, cy + 15], 180, 360, fill=color, width=2)
        draw.line([(cx - 12, cy + 15), (cx + 12, cy + 15)], fill=color, width=2)
        draw.line([(cx + 7, cy - 13), (cx + 12, cy - 18)], fill=color, width=2)
        draw.line([(cx + 11, cy - 9), (cx + 16, cy - 9)], fill=color, width=2)

    elif kind == "pdf":
        # Hoja PDF con esquina doblada
        draw.polygon([(cx - 10, cy - 13), (cx + 4, cy - 13), (cx + 10, cy - 7), (cx + 10, cy + 13), (cx - 10, cy + 13)], outline=color, width=2)
        draw.line([(cx - 5, cy - 2), (cx + 5, cy - 2)], fill=color, width=2)
        draw.line([(cx - 5, cy + 4), (cx + 5, cy + 4)], fill=color, width=2)
        draw.line([(cx - 5, cy + 9), (cx + 2, cy + 9)], fill=color, width=2)

    elif kind == "database":
        # Cilindro de Base de Datos
        draw.ellipse([cx - 11, cy - 13, cx + 11, cy - 6], outline=color, width=2)
        draw.line([(cx - 11, cy - 9), (cx - 11, cy + 8)], fill=color, width=2)
        draw.line([(cx + 11, cy - 9), (cx + 11, cy + 8)], fill=color, width=2)
        draw.arc([cx - 11, cy - 3, cx + 11, cy + 4], 0, 180, fill=color, width=2)
        draw.arc([cx - 11, cy + 4, cx + 11, cy + 12], 0, 180, fill=color, width=2)

    elif kind == "check_doc":
        # Documento verificado
        draw.rounded_rectangle([cx - 11, cy - 13, cx + 11, cy + 13], radius=4, outline=color, width=2)
        draw.line([(cx - 6, cy + 1), (cx - 2, cy + 5), (cx + 6, cy - 4)], fill=color, width=3, joint="curve")

    elif kind == "docker_web":
        # Pantalla Web / Contenedor
        draw.rounded_rectangle([cx - 13, cy - 11, cx + 13, cy + 7], radius=4, outline=color, width=2)
        draw.line([(cx - 13, cy - 5), (cx + 13, cy - 5)], fill=color, width=2)
        draw.line([(cx - 6, cy + 11), (cx + 6, cy + 11)], fill=color, width=2)
        draw.line([(cx, cy + 7), (cx, cy + 11)], fill=color, width=2)
        draw.ellipse([cx - 9, cy - 9, cx - 7, cy - 7], fill=color)
        draw.ellipse([cx - 5, cy - 9, cx - 3, cy - 7], fill=color)

    elif kind == "docx":
        # Icono Word 'W'
        draw.rounded_rectangle([cx - 11, cy - 13, cx + 11, cy + 13], radius=4, outline=color, width=2)
        f_w = load_font(15, bold=True)
        wb = draw.textbbox((0, 0), "W", font=f_w)
        draw.text((cx - (wb[2]-wb[0])//2, cy - (wb[3]-wb[1])//2 - 1), "W", font=f_w, fill=color)

    elif kind == "chip":
        # Microchip IA / RAG
        draw.rectangle([cx - 9, cy - 9, cx + 9, cy + 9], outline=color, width=2)
        for offset in [-5, 0, 5]:
            draw.line([(cx + offset, cy - 14), (cx + offset, cy - 9)], fill=color, width=2)
            draw.line([(cx + offset, cy + 9), (cx + offset, cy + 14)], fill=color, width=2)
            draw.line([(cx - 14, cy + offset), (cx - 9, cy + offset)], fill=color, width=2)
            draw.line([(cx + 9, cy + offset), (cx + 14, cy + offset)], fill=color, width=2)

    elif kind == "interface":
        # Ventana interactiva con cursor
        draw.rounded_rectangle([cx - 13, cy - 10, cx + 13, cy + 10], radius=4, outline=color, width=2)
        draw.line([(cx - 13, cy - 4), (cx + 13, cy - 4)], fill=color, width=1)
        draw.polygon([(cx - 1, cy + 1), (cx + 6, cy + 7), (cx + 3, cy + 8), (cx + 5, cy + 12), (cx + 2, cy + 13), (cx, cy + 9), (cx - 2, cy + 10)], fill=color)

    elif kind == "doc_preview":
        # Documento previo con líneas
        draw.rounded_rectangle([cx - 10, cy - 13, cx + 10, cy + 13], radius=3, outline=color, width=2)
        draw.line([(cx - 6, cy - 6), (cx + 6, cy - 6)], fill=color, width=2)
        draw.line([(cx - 6, cy), (cx + 6, cy)], fill=color, width=2)
        draw.line([(cx - 6, cy + 6), (cx + 2, cy + 6)], fill=color, width=2)

    elif kind == "experts":
        # Panel de Expertos
        draw.ellipse([cx - 5, cy - 13, cx + 5, cy - 3], outline=color, width=2)
        draw.arc([cx - 10, cy - 1, cx + 10, cy + 13], 180, 360, fill=color, width=2)
        draw.ellipse([cx - 14, cy - 10, cx - 8, cy - 4], outline=color, width=1)
        draw.ellipse([cx + 8, cy - 10, cx + 14, cy - 4], outline=color, width=1)

    elif kind == "metrics":
        # Gráfico de barras de métricas
        draw.line([(cx - 11, cy + 11), (cx + 11, cy + 11)], fill=color, width=2)
        draw.rectangle([cx - 9, cy + 3, cx - 5, cy + 11], fill=color)
        draw.rectangle([cx - 3, cy - 4, cx + 1, cy + 11], fill=color)
        draw.rectangle([cx + 3, cy - 10, cx + 7, cy + 11], fill=color)

    elif kind == "rubric":
        # Rúbrica / Checklist
        draw.rounded_rectangle([cx - 11, cy - 13, cx + 11, cy + 13], radius=3, outline=color, width=2)
        draw.line([(cx - 7, cy - 6), (cx - 5, cy - 6)], fill=color, width=2)
        draw.line([(cx - 2, cy - 6), (cx + 6, cy - 6)], fill=color, width=1)
        draw.line([(cx - 7, cy), (cx - 5, cy)], fill=color, width=2)
        draw.line([(cx - 2, cy), (cx + 6, cy)], fill=color, width=1)
        draw.line([(cx - 7, cy + 6), (cx - 5, cy + 6)], fill=color, width=2)
        draw.line([(cx - 2, cy + 6), (cx + 6, cy + 6)], fill=color, width=1)

    elif kind == "alert_audit":
        # Escudo de auditoría de alucinaciones
        draw.polygon([(cx, cy - 13), (cx + 11, cy - 8), (cx + 11, cy + 2), (cx, cy + 13), (cx - 11, cy + 2), (cx - 11, cy - 8)], outline=color, width=2)
        draw.line([(cx - 5, cy), (cx - 1, cy + 5), (cx + 5, cy - 4)], fill=color, width=2)

    elif kind == "shield_final":
        # Documento certificado final
        draw.rounded_rectangle([cx - 11, cy - 13, cx + 11, cy + 13], radius=4, outline=color, width=2)
        draw.ellipse([cx - 5, cy + 1, cx + 5, cy + 11], outline=color, width=2)
        draw.line([(cx - 6, cy - 6), (cx + 6, cy - 6)], fill=color, width=2)

def generar_diagrama_dsrm(out_path, estilo="monocromatico_azul"):
    W, H = 2800, 1260  # Canvas ampliado para mayor legibilidad y fuentes grandes
    bg_canvas = (255, 255, 255)
    img = Image.new("RGB", (W, H), bg_canvas)
    draw = ImageDraw.Draw(img)

    if estilo == "monocromatico_azul":
        c_header_bar = (15, 34, 64)       # Azul Oxford institucional
        c_header_pill = (235, 243, 252)   # Azul hielo
        c_header_pill_txt = (15, 34, 64)
        c_header_pill_border = (185, 210, 240)
        c_card_bg = (255, 255, 255)
        c_card_border = (205, 218, 232)
        c_card_header = (20, 48, 85)      # Navy elegante
        c_card_header_txt = (255, 255, 255)
        c_phase_badge_bg = (235, 243, 252)
        c_phase_badge_txt = (20, 48, 85)
        c_box_bg = (248, 250, 252)
        c_box_border = (215, 225, 235)
        c_box_title = (15, 23, 42)
        c_box_sub = (71, 85, 105)
        c_icon_color = (20, 48, 85)
        c_icon_bg = (255, 255, 255)
        c_icon_border = (205, 218, 232)
        c_arrow = (100, 116, 139)
        c_chevron = (20, 48, 85)
        c_eval_pill_bg = (20, 48, 85)
        c_eval_pill_txt = (255, 255, 255)
    else: # Escala de Grises Académica
        c_header_bar = (30, 41, 59)
        c_header_pill = (241, 245, 249)
        c_header_pill_txt = (30, 41, 59)
        c_header_pill_border = (203, 213, 225)
        c_card_bg = (255, 255, 255)
        c_card_border = (203, 213, 225)
        c_card_header = (51, 65, 85)
        c_card_header_txt = (255, 255, 255)
        c_phase_badge_bg = (241, 245, 249)
        c_phase_badge_txt = (30, 41, 59)
        c_box_bg = (248, 250, 252)
        c_box_border = (226, 232, 240)
        c_box_title = (15, 23, 42)
        c_box_sub = (71, 85, 105)
        c_icon_color = (51, 65, 85)
        c_icon_bg = (255, 255, 255)
        c_icon_border = (203, 213, 225)
        c_arrow = (100, 116, 139)
        c_chevron = (71, 85, 105)
        c_eval_pill_bg = (51, 65, 85)
        c_eval_pill_txt = (255, 255, 255)

    # TIPOGRAFÍAS NOTABLEMENTE MÁS GRANDES
    f_badge = load_font(16, bold=True)
    f_title = load_font(32, bold=True)
    f_fase_num = load_font(16, bold=True)
    f_fase_name = load_font(18, bold=True)
    f_box_title = load_font(17, bold=True)
    f_box_sub = load_font(14, bold=False)
    f_box_sub_b = load_font(14, bold=True)
    f_pill = load_font(16, bold=True)
    f_caption = load_font(16, bold=False)

    # 1. ENCABEZADO SUPERIOR LIMPIO (SIN "FLUX GRAMMAR" Y SIN "ESTRUCTURA SECUENCIAL...")
    head_bar_h = 110
    draw.rectangle([0, 0, W, head_bar_h], fill=c_header_bar)
    
    badge_txt = "METODOLOGÍA DESIGN SCIENCE RESEARCH (DSRM)"
    bb = draw.textbbox((0, 0), badge_txt, font=f_badge)
    bw = bb[2] - bb[0] + 36
    draw.rounded_rectangle([W//2 - bw//2, 16, W//2 + bw//2, 46], radius=15, fill=c_header_pill, outline=c_header_pill_border, width=1)
    draw.text((W//2 - (bb[2]-bb[0])//2, 21), badge_txt, font=f_badge, fill=c_header_pill_txt)

    title_txt = "DIAGRAMA DE SOLUCIÓN: IDENTIFICACIÓN AUTOMATIZADA DE BRECHAS CIENTÍFICAS CON IA"
    tb = draw.textbbox((0, 0), title_txt, font=f_title)
    draw.text((W//2 - (tb[2]-tb[0])//2, 56), title_txt, font=f_title, fill=(255, 255, 255))

    # 2. DEFINICIÓN DE LAS 6 FASES DSRM
    fases = [
        {
            "num": "FASE 1",
            "name": "IDENTIFICACIÓN DEL\nPROBLEMA",
            "blocks": [
                {
                    "type": "box",
                    "icon": "problem",
                    "title": "Problemas en identificación de brechas",
                    "sub": "Búsqueda manual ineficiente y riesgo de alucinación en IA genérica",
                    "sub_bold": ""
                },
                {"type": "arrow"},
                {
                    "type": "box",
                    "icon": "pdf",
                    "title": "Corpus Científico (PDF)",
                    "sub": "Carga simultánea para análisis comparativo",
                    "sub_bold": "(Hasta 5 artículos por consulta)"
                }
            ]
        },
        {
            "num": "FASE 2",
            "name": "DEFINICIÓN DE\nOBJETIVOS",
            "blocks": [
                {
                    "type": "box",
                    "icon": "database",
                    "title": "Repositorio de Documentos",
                    "sub": "APIs OpenAlex / Scopus / Web of Science\nExtracción de Cuartil",
                    "sub_bold": "Indexación rigurosa (Q1 - Q4)"
                },
                {"type": "arrow"},
                {
                    "type": "box",
                    "icon": "check_doc",
                    "title": "Analiza Documento Enviado",
                    "sub": "Validación automática de DOI, ISSN, revista y metadatos",
                    "sub_bold": ""
                }
            ]
        },
        {
            "num": "FASE 3",
            "name": "DISEÑO Y\nDESARROLLO",
            "blocks": [
                {
                    "type": "box",
                    "icon": "docker_web",
                    "title": "Entorno Web (Frontend)",
                    "sub": "Contenedor Docker desplegado en VPS Oracle Cloud",
                    "sub_bold": ""
                },
                {"type": "arrow"},
                {
                    "type": "box",
                    "icon": "docx",
                    "title": "Motor de Exportación",
                    "sub": "Estructuración automatizada de tablas y síntesis en Word",
                    "sub_bold": "Formato oficial (.docx)"
                },
                {"type": "arrow"},
                {
                    "type": "box",
                    "icon": "chip",
                    "title": "Modelo IA Generativo (RAG)",
                    "sub": "Llama 3.1 8B Instruct (Fine-Tuning QLoRA)\nBase Vectorial Local",
                    "sub_bold": "Inferencia privada en RTX 3060"
                }
            ]
        },
        {
            "num": "FASE 4",
            "name": "DEMOSTRACIÓN",
            "blocks": [
                {
                    "type": "box",
                    "icon": "interface",
                    "title": "Interfaz de Usuario Web",
                    "sub": "Registro de consulta temática y ejecución de auditoría en línea",
                    "sub_bold": ""
                },
                {"type": "arrow"},
                {
                    "type": "box",
                    "icon": "doc_preview",
                    "title": "Reporte Estado del Arte Preliminar",
                    "sub": "Síntesis estructurada con anclaje factual al corpus documental",
                    "sub_bold": ""
                }
            ]
        },
        {
            "num": "FASE 5",
            "name": "EVALUACIÓN",
            "blocks": [
                {
                    "type": "pill",
                    "text": "EVALUACIÓN POR EXPERTOS"
                },
                {
                    "type": "box",
                    "icon": "experts",
                    "title": "Evaluación Reporte Preliminar",
                    "sub": "Verificación de consistencia metodológica y validez de contenido",
                    "sub_bold": "Coeficiente V de Aiken ≥ 0.80"
                },
                {
                    "type": "box",
                    "icon": "metrics",
                    "title": "Métricas del Modelo IA",
                    "sub": "Precision@K, Recall@K, Matriz 3x3",
                    "sub_bold": "F1-Score Ponderado ≥ 0.82"
                },
                {
                    "type": "box",
                    "icon": "rubric",
                    "title": "Rúbrica de Utilidad (TAM)",
                    "sub": "Evaluación de Percepción de Utilidad y Facilidad de Uso",
                    "sub_bold": ""
                }
            ]
        },
        {
            "num": "FASE 6",
            "name": "COMUNICACIÓN",
            "blocks": [
                {
                    "type": "box",
                    "icon": "alert_audit",
                    "title": "Reporte de Alucinación",
                    "sub": "Auditoría algorítmica de fidelidad textual y trazabilidad de DOIs",
                    "sub_bold": "Tasa de Alucinación (HR) < 5%"
                },
                {"type": "arrow"},
                {
                    "type": "box",
                    "icon": "shield_final",
                    "title": "Reporte Estado del Arte Validado",
                    "sub": "Documento Word (.docx) formal exportado para informe de tesis",
                    "sub_bold": "Estándar de calidad científica"
                }
            ]
        }
    ]

    margin_x = 55
    gap_x = 36
    total_w = W - 2 * margin_x
    card_w = (total_w - 5 * gap_x) // 6
    card_top = 145
    card_bottom = 1180

    for idx, f_data in enumerate(fases):
        x1 = margin_x + idx * (card_w + gap_x)
        x2 = x1 + card_w
        cx = (x1 + x2) // 2

        # Sombra sutil de la tarjeta
        draw.rounded_rectangle([x1 + 4, card_top + 5, x2 + 4, card_bottom + 5], radius=16, fill=(235, 240, 245))
        # Fondo de la tarjeta
        draw.rounded_rectangle([x1, card_top, x2, card_bottom], radius=16, fill=c_card_bg, outline=c_card_border, width=2)

        # Encabezado de la Fase
        head_h = 105
        draw.rounded_rectangle([x1, card_top, x2, card_top + head_h], radius=16, fill=c_card_header)
        draw.rectangle([x1, card_top + head_h - 16, x2, card_top + head_h], fill=c_card_header)

        # Badge "FASE X"
        fb_txt = f_data["num"]
        fbb = draw.textbbox((0, 0), fb_txt, font=f_fase_num)
        fb_w = fbb[2] - fbb[0] + 24
        draw.rounded_rectangle([cx - fb_w//2, card_top + 12, cx + fb_w//2, card_top + 38], radius=13, fill=c_phase_badge_bg)
        draw.text((cx - (fbb[2]-fbb[0])//2, card_top + 16), fb_txt, font=f_fase_num, fill=c_phase_badge_txt)

        # Nombre de la Fase
        t_lines = f_data["name"].split("\n")
        if len(t_lines) == 1:
            draw_centered_multiline(draw, cx, card_top + 52, t_lines, f_fase_name, c_card_header_txt)
        else:
            draw_centered_multiline(draw, cx, card_top + 46, t_lines, f_fase_name, c_card_header_txt, line_spacing=3)

        # Área de bloques internos
        inner_top = card_top + head_h + 16
        inner_bottom = card_bottom - 16
        avail_h = inner_bottom - inner_top
        blocks = f_data["blocks"]

        # Calcular alturas de bloques
        b_heights = []
        for b in blocks:
            if b["type"] == "arrow":
                b_heights.append(28)
            elif b["type"] == "pill":
                b_heights.append(48)
            elif b["type"] == "box":
                num_boxes = sum(1 for x in blocks if x["type"] == "box")
                if num_boxes >= 3:
                    b_heights.append(195)
                else:
                    b_heights.append(315)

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
                draw_down_arrow(draw, cx, curr_y + 2, curr_y + bh - 2, c_arrow)

            elif b["type"] == "pill":
                draw.rounded_rectangle([bx1, curr_y, bx2, curr_y + bh], radius=11, fill=c_eval_pill_bg)
                pb = draw.textbbox((0, 0), b["text"], font=f_pill)
                draw.text((cx - (pb[2]-pb[0])//2, curr_y + (bh - (pb[3]-pb[1]))//2 - 2), b["text"], font=f_pill, fill=c_eval_pill_txt)

            elif b["type"] == "box":
                draw.rounded_rectangle([bx1, curr_y, bx2, curr_y + bh], radius=12, fill=c_box_bg, outline=c_box_border, width=1)

                t_wrapped = wrap_text(draw, b["title"], f_box_title, box_w - 20)
                
                s_lines = []
                for sp in b["sub"].split("\n"):
                    s_lines.extend(wrap_text(draw, sp, f_box_sub, box_w - 20))
                
                sb_lines = []
                if b.get("sub_bold"):
                    sb_lines = wrap_text(draw, b["sub_bold"], f_box_sub_b, box_w - 20)

                has_icon = "icon" in b
                icon_h = 56 if has_icon else 0
                text_h = len(t_wrapped) * 23 + len(s_lines) * 19 + len(sb_lines) * 20 + 6
                total_content_h = icon_h + text_h
                
                start_y = curr_y + max(12, (bh - total_content_h) // 2)

                if has_icon:
                    draw_minimalist_vector_icon(draw, cx, start_y + 22, b["icon"], c_icon_color, c_icon_bg, c_icon_border)
                    start_y += 56

                next_y = draw_centered_multiline(draw, cx, start_y, t_wrapped, f_box_title, c_box_title, line_spacing=3)
                next_y = draw_centered_multiline(draw, cx, next_y + 4, s_lines, f_box_sub, c_box_sub, line_spacing=3)
                if sb_lines:
                    draw_centered_multiline(draw, cx, next_y + 4, sb_lines, f_box_sub_b, c_card_header, line_spacing=3)

            curr_y += bh + gap_b

        # Flecha conectora entre fases
        if idx < 5:
            conn_x = x2 + gap_x // 2
            conn_y = (card_top + card_bottom) // 2
            draw_right_arrow(draw, conn_x, conn_y, c_chevron)

    # Pie de Figura Académico
    caption_txt = "Figura 1. Diagrama de solución metodológico basado en Design Science Research (DSRM, 6 fases), detallando la ingesta, arquitectura híbrida y validación de expertos."
    cap_b = draw.textbbox((0, 0), caption_txt, font=f_caption)
    draw.text((W//2 - (cap_b[2]-cap_b[0])//2, 1215), caption_txt, font=f_caption, fill=(71, 85, 105))

    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"[OK] Diagrama guardado exitosamente: {out_path}")

def main():
    capstone_dir = r"C:\Users\Christ\Documents\CAPSTONE"
    artifact_dir = r"C:\Users\Christ\.gemini\antigravity\brain\2dbb3e38-110d-4e61-b4b5-4ca1b1f89757"
    
    # 1. Versión Monocromática Azul Marino Académico
    out_azul = os.path.join(capstone_dir, "Diagrama_Solucion_DSRM_Minimalista_Azul.png")
    generar_diagrama_dsrm(out_azul, estilo="monocromatico_azul")
    shutil.copy(out_azul, os.path.join(artifact_dir, "Diagrama_Solucion_DSRM_Minimalista_Azul.png"))

    # 2. Versión Monocromática Escala de Grises
    out_gray = os.path.join(capstone_dir, "Diagrama_Solucion_DSRM_Monocromatico_Grayscale.png")
    generar_diagrama_dsrm(out_gray, estilo="escala_grises")
    shutil.copy(out_gray, os.path.join(artifact_dir, "Diagrama_Solucion_DSRM_Monocromatico_Grayscale.png"))

if __name__ == "__main__":
    main()
