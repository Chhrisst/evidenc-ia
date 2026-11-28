# -*- coding: utf-8 -*-
import os
import sys
import json

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

def formatear_corpus_para_qlora():
    data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data"))
    in_file = os.path.join(data_dir, "dataset_300_ingenieria_q1.json")
    if not os.path.exists(in_file):
        in_file = os.path.join(data_dir, "dataset_300_medicina_q1.json")

    out_file_main = os.path.join(data_dir, "dataset_qlora_formatted.json")
    out_file_ing = os.path.join(data_dir, "dataset_qlora_ingenieria_formatted.json")

    with open(in_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    SYSTEM_PROMPT = (
        "Eres un evaluador académico experto y auditor metodológico de literatura científica en Ingeniería de Sistemas, "
        "Computación e Inteligencia Artificial (Scopus / Web of Science Q1/Q2). Tu tarea es auditar el resumen y secciones "
        "críticas de una investigación y emitir un diagnóstico estructurado en formato JSON clasificando el nivel de resolución "
        "('Resuelve la brecha', 'Resuelve a medias', 'No resuelve la brecha'), tipificando la brecha científica y extrayendo "
        "la evidencia textual exacta de respaldo."
    )

    dataset_instrucciones = []
    for item in data:
        subarea = item.get("subarea_ingenieria") or item.get("subarea_medica", "Ingeniería de Sistemas e IA")
        gt = item.get("etiqueta_ground_truth", "Resuelve a medias")
        tipo_b = item.get("tipo_brecha", "Brecha metodológica")

        user_text = (
            f"AUDITA LA SIGUIENTE INVESTIGACIÓN CIENTÍFICA DE INGENIERÍA:\n"
            f"Subárea de Ingeniería: {subarea}\n"
            f"Título: {item['titulo']}\n"
            f"Revista: {item.get('revista', 'Scopus Q1')} ({item.get('anio', 2025)})\n"
            f"Resumen y Contenido Extraído:\n{item['resumen_estado_del_arte']}"
        )

        conf = 0.93 if gt == "Resuelve la brecha" else (0.89 if gt == "Resuelve a medias" else 0.91)
        output_json = {
            "clasificacion": gt,
            "tipo_brecha": tipo_b,
            "subarea_ingenieria": subarea,
            "doi": item["doi"],
            "confianza": conf,
            "brecha_identificada": item.get("brecha_identificada", f"Limitación detectada en {subarea}."),
            "evidencia_textual": item.get("evidencia_textual", item["resumen_estado_del_arte"][-200:]),
            "justificacion_metodologica": item.get("justificacion_metodologica", f"Evaluación metodológica DSRM para {subarea}."),
            "trabajos_futuros_sugeridos": item.get("trabajos_futuros_sugeridos", "Ampliar validación experimental cruzada.")
        }

        assistant_str = json.dumps(output_json, ensure_ascii=False)
        entry = {
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text},
                {"role": "assistant", "content": assistant_str}
            ],
            "text": (
                f"<|begin_of_text|><|start_header_id|>system<|end_header_id|>\n\n{SYSTEM_PROMPT}<|eot_id|>"
                f"<|start_header_id|>user<|end_header_id|>\n\n{user_text}<|eot_id|>"
                f"<|start_header_id|>assistant<|end_header_id|>\n\n{assistant_str}<|eot_id|>"
            )
        }
        dataset_instrucciones.append(entry)

    for out_p in (out_file_main, out_file_ing):
        with open(out_p, "w", encoding="utf-8") as f:
            json.dump(dataset_instrucciones, f, ensure_ascii=False, indent=2)

    print("==========================================================================")
    print(f" [ETAPA 2 COMPLETADA] CORPUS INSTRUCTIVO QLoRA (ChatML Llama 3.1): {len(dataset_instrucciones)} PARES")
    print(f" -> Archivo Principal: {out_file_main}")
    print(f" -> Archivo Ingeniería: {out_file_ing}")
    print("==========================================================================")

if __name__ == "__main__":
    formatear_corpus_para_qlora()
