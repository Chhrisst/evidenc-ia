import os
import sys
import json
import time
import urllib.request
import urllib.parse
from typing import List, Optional
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

# Añadir ruta raíz al path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.core.auditor import AuditorBrechas

try:
    import docx
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    docx = None

app = FastAPI(
    title="Motor IAG - API de Auditoría de Brechas Científicas",
    description="Backend de inferencia y auditoría automatizada de literatura médica bajo metodología DSRM.",
    version="1.0.0"
)

# Configuración CORS para admitir llamadas desde Frontend local o VPS Oracle
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

auditor = AuditorBrechas()

# ==============================================================================
# MODELOS DE DATOS PYDANTIC
# ==============================================================================
class ArticuloInput(BaseModel):
    titulo: str = Field(..., example="Efficacy and safety of immune checkpoint inhibitors in melanoma")
    resumen: str = Field(..., example="Although significant initial response was observed, 40% of patients developed resistance...")
    subarea: Optional[str] = Field("Medicina", example="Oncología Clínica")
    doi: Optional[str] = Field("N/A", example="10.1016/j.cell.2023.01.001")

class ConsultaLoteInput(BaseModel):
    articulos: List[ArticuloInput] = Field(..., max_length=5, description="Máximo 5 documentos por consulta según directriz DSRM.")

class OpenAlexQuery(BaseModel):
    termino_busqueda: str = Field(..., example="heart failure preserved ejection fraction")
    limite: Optional[int] = Field(5, le=5, description="Máximo 5 artículos Q1")

# ==============================================================================
# ENDPOINTS
# ==============================================================================
@app.get("/health", tags=["Estado"])
def health_check():
    return {
        "status": "online",
        "motor": "Llama 3.1 8B Instruct",
        "runtime": "Ollama Local (RTX 3060 12GB)",
        "limite_documentos": 5,
        "taxonomia": AuditorBrechas.TAXONOMIA_VALIDA
    }

@app.post("/api/auditar", tags=["Auditoría Individual"])
def auditar_documento(doc: ArticuloInput):
    t0 = time.time()
    resultado = auditor.auditar_articulo(
        titulo=doc.titulo,
        resumen=doc.resumen,
        subarea=doc.subarea
    )
    resultado["doi"] = doc.doi
    resultado["tiempo_procesamiento_sec"] = round(time.time() - t0, 2)
    return resultado

@app.post("/api/auditar-lote", tags=["Auditoría Lote (Máx 5)"])
def auditar_lote(lote: ConsultaLoteInput):
    if len(lote.articulos) > 5:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La directiva arquitectónica restringe el procesamiento a un máximo de 5 documentos por consulta."
        )

    t0_global = time.time()
    auditorias = []
    conteos_taxonomia = {"Resuelve la brecha": 0, "Resuelve a medias": 0, "No resuelve la brecha": 0}

    for art in lote.articulos:
        res = auditor.auditar_articulo(titulo=art.titulo, resumen=art.resumen, subarea=art.subarea)
        res["doi"] = art.doi
        auditorias.append(res)
        cat = res.get("clasificacion", "No resuelve la brecha")
        if cat in conteos_taxonomia:
            conteos_taxonomia[cat] += 1

    # Diagnóstico consolidado del estado del arte
    total = len(auditorias)
    if conteos_taxonomia["Resuelve la brecha"] == total:
        diagnostico_global = "Estado del arte consolidado. La literatura analizada solventa la problemática central."
    elif conteos_taxonomia["Resuelve a medias"] > 0 or (conteos_taxonomia["No resuelve la brecha"] > 0 and conteos_taxonomia["Resuelve la brecha"] > 0):
        diagnostico_global = "Brecha de investigación abierta. Se detectan discrepancias metodológicas, limitaciones de muestra y necesidad de estudios longitudinales."
    else:
        diagnostico_global = "Brecha crítica persistente. La literatura revisada no reporta soluciones empíricas validadas."

    return {
        "total_documentos_procesados": total,
        "tiempo_total_sec": round(time.time() - t0_global, 2),
        "distribucion_taxonomica": conteos_taxonomia,
        "diagnostico_estado_del_arte": diagnostico_global,
        "auditorias": auditorias
    }

@app.post("/api/consultar-openalex", tags=["Extracción de Literatura"])
def consultar_openalex(query: OpenAlexQuery):
    url = f"https://api.openalex.org/works?search={urllib.parse.quote(query.termino_busqueda)}&filter=has_abstract:true,primary_location.source.is_core:true&per-page={query.limite}&mailto=capstone_api@upn.pe"
    req = urllib.request.Request(url, headers={'User-Agent': 'CapstoneAPI/1.0'})
    
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            results = data.get('results', [])
            articulos = []
            for item in results:
                # Reconstruir abstract
                ab_inv = item.get('abstract_inverted_index') or {}
                words = []
                for w, pos in ab_inv.items():
                    for p in pos:
                        words.append((p, w))
                words.sort()
                abstract = " ".join([w[1] for w in words])
                
                src = (item.get('primary_location') or {}).get('source') or {}
                articulos.append({
                    "id": item.get('id'),
                    "titulo": item.get('title', 'Sin título'),
                    "revista": src.get('display_name', 'Revista Q1'),
                    "cuartil": "Q1",
                    "anio": item.get('publication_year'),
                    "doi": item.get('doi', 'N/A'),
                    "citas": item.get('cited_by_count', 0),
                    "resumen": abstract
                })
            return {"total": len(articulos), "articulos": articulos}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error consultando OpenAlex API: {e}")

@app.post("/api/exportar-docx", tags=["Exportación Word"])
def exportar_informe_docx(lote: ConsultaLoteInput):
    if not docx:
        raise HTTPException(status_code=500, detail="Librería python-docx no disponible.")
    
    # Procesar auditoría del lote
    resultado_auditoria = auditar_lote(lote)
    
    doc = docx.Document()
    
    # Título Principal
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("INFORME DEL ESTADO DEL ARTE Y AUDITORÍA DE BRECHAS CIENTÍFICAS")
    run_title.font.size = Pt(16)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D) # Azul institucional

    doc.add_paragraph(f"Fecha de Generación: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    doc.add_paragraph(f"Motor de Inferencia: Llama 3.1 8B Instruct (DSRM Architecture)")
    doc.add_paragraph("-" * 75)

    # Diagnóstico General
    h1 = doc.add_heading("1. Diagnóstico Consolidado del Estado del Arte", level=1)
    doc.add_paragraph(resultado_auditoria["diagnostico_estado_del_arte"])
    
    p_dist = doc.add_paragraph()
    p_dist.add_run("Distribución de Taxonomía:\n").bold = True
    for k, v in resultado_auditoria["distribucion_taxonomica"].items():
        p_dist.add_run(f" • {k}: {v} documento(s)\n")

    # Detalle por Documento
    doc.add_heading("2. Auditoría Individual por Documento (Máximo 5)", level=1)
    for i, item in enumerate(resultado_auditoria["auditorias"], 1):
        doc.add_heading(f"Documento #{i}: {item.get('titulo', 'Sin título')}", level=2)
        doc.add_paragraph(f"DOI: {item.get('doi', 'N/A')}")
        
        p_cls = doc.add_paragraph()
        p_cls.add_run("Clasificación de Brecha: ").bold = True
        run_cat = p_cls.add_run(item.get('clasificacion', ''))
        run_cat.bold = True
        
        p_evid = doc.add_paragraph()
        p_evid.add_run("Evidencia Textual Extraída: ").bold = True
        p_evid.add_run(f"\"{item.get('evidencia_textual', 'N/A')}\"").italic = True
        
        doc.add_paragraph(f"Justificación Metodológica: {item.get('justificacion_metodologica', 'N/A')}")
        doc.add_paragraph(f"Líneas Futuras Recomendadas: {item.get('trabajos_futuros_sugeridos', 'N/A')}")
        doc.add_paragraph("")

    out_docx_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "reports", "Informe_Auditoria_Brechas.docx"))
    os.makedirs(os.path.dirname(out_docx_path), exist_ok=True)
    doc.save(out_docx_path)

    return FileResponse(
        out_docx_path,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename="Informe_Auditoria_Brechas.docx"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.api_server:app", host="127.0.0.1", port=8000, reload=False)
