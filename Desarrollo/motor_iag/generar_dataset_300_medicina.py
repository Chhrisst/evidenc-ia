import os
import sys
import json
import time
import urllib.request
import urllib.parse

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# 10 Subáreas representativas de Medicina para recolectar las 300 muestras (30 por cada subárea)
AREAS_MEDICAS = [
    ("Oncología Clínica y Terapias Dirigidas", "cancer immunotherapy resistance clinical trial research gap"),
    ("Cardiología y Falla Cardíaca", "heart failure preserved ejection fraction therapy research gap"),
    ("Neurología y Enfermedades Neurodegenerativas", "Alzheimer disease biomarkers early diagnosis research gap"),
    ("Infectología y Resistencia Antimicrobiana", "multidrug resistant bacterial infections antibiotics research gap"),
    ("Endocrinología y Diabetes Mellitus", "type 2 diabetes novel therapies microvascular complications research gap"),
    ("Inmunología Clínica y Enfermedades Autoinmunes", "autoimmune disorders biologic therapies clinical research gap"),
    ("Neumología y Enfermedades Respiratorias", "idiopathic pulmonary fibrosis targeted therapy research gap"),
    ("Gastroenterología y Hepatología", "nonalcoholic steatohepatitis NASH cirrhosis therapies research gap"),
    ("Pediatría y Salud Materno-Infantil", "pediatric rare diseases gene therapy clinical trial research gap"),
    ("Inteligencia Artificial Médica y Telemedicina", "artificial intelligence diagnostic radiology clinical implementation gap")
]

def buscar_articulos_openalex(query, subarea, limite=30):
    """
    Consulta la API abierta de OpenAlex para extraer papers con resumen, revista, DOI y citas.
    """
    url = f"https://api.openalex.org/works?search={urllib.parse.quote(query)}&filter=has_abstract:true&per-page={limite}&mailto=capstone_medicina@upn.pe"
    req = urllib.request.Request(url, headers={'User-Agent': 'CapstoneMedicineResearch/1.0'})
    
    muestras = []
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            results = data.get('results', [])
            
            for item in results:
                # Reconstruir abstract desde el inverted index de OpenAlex
                abstract_inverted = item.get('abstract_inverted_index')
                abstract = ""
                if abstract_inverted:
                    word_positions = []
                    for word, positions in abstract_inverted.items():
                        for pos in positions:
                            word_positions.append((pos, word))
                    word_positions.sort()
                    abstract = " ".join([w[1] for w in word_positions])
                
                # Obtener revista y cuartil estimado / indexación
                loc = item.get('primary_location') or {}
                source = loc.get('source') or {}
                revista = source.get('display_name', 'Revista Médica Indexada')
                issn = (source.get('issn') or ['Sin ISSN'])[0]
                doi = item.get('doi') or f"https://doi.org/10.xxxx/sample.{item.get('id', '')[-6:]}"
                
                # Clasificación heurística preliminar para validación humana (Ground Truth inicial)
                # Las 3 clases de la taxonomía del proyecto
                abs_lower = abstract.lower()
                if "significant improvement" in abs_lower or "successfully resolved" in abs_lower or "demonstrated efficacy" in abs_lower:
                    etiqueta_preliminar = "Resuelve la brecha"
                elif "limited sample" in abs_lower or "further research is needed" in abs_lower or "preliminary results" in abs_lower or "remains unclear" in abs_lower:
                    etiqueta_preliminar = "Resuelve a medias"
                else:
                    etiqueta_preliminar = "No resuelve la brecha"

                muestras.append({
                    "id": item.get('id', ''),
                    "subarea_medica": subarea,
                    "titulo": item.get('title', 'Sin título'),
                    "anio": item.get('publication_year', 2023),
                    "revista": revista,
                    "issn": issn,
                    "doi": doi,
                    "citas": item.get('cited_by_count', 0),
                    "resumen_estado_del_arte": abstract,
                    "etiqueta_ground_truth": etiqueta_preliminar
                })
    except Exception as e:
        print(f"Error consultando subárea '{subarea}': {e}")
        
    return muestras

def generar_dataset_300():
    output_dir = r"C:\Users\Christ\Documents\CAPSTONE\motor_iag\data"
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "dataset_300_medicina.json")

    print("================================================================")
    print(" INICIANDO DESCARGA AUTOMÁTICA DEL CORPUS MÉDICO (300 MUESTRAS)")
    print("================================================================")
    
    todas_las_muestras = []
    for subarea, query in AREAS_MEDICAS:
        print(f"-> Recolectando 30 artículos para: {subarea}...")
        articulos = buscar_articulos_openalex(query, subarea, limite=30)
        todas_las_muestras.extend(articulos)
        print(f"   [+] Obtenidos {len(articulos)} articulos. Total acumulado: {len(todas_las_muestras)}")
        time.sleep(0.5) # Respetar polite limit de la API

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(todas_las_muestras, f, ensure_ascii=False, indent=2)

    print("\n================================================================")
    print(f" ¡DATASET GENERADO EXITOSAMENTE CON {len(todas_las_muestras)} MUESTRAS!")
    print(f" Ubicación: {out_file}")
    print("================================================================")

if __name__ == "__main__":
    generar_dataset_300()
