import requests
import json

class RepositoriosAPI:
    def __init__(self, scopus_api_key=None):
        self.scopus_api_key = scopus_api_key

    def extraer_metadata_basica(self, doi):
        """
        Consulta la API gratuita de Crossref.
        Extrae la Revista, el ISSN y el Título a partir de un DOI.
        """
        url = f"https://api.crossref.org/works/{doi}"
        try:
            # Añadimos un mail en el user-agent (buenas prácticas de Crossref para la capa Polite)
            headers = {'User-Agent': 'CapstoneProjectUPN/1.0 (mailto:tu_correo@upn.pe)'}
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()['message']
                
                # Extraer revista e ISSN
                revista = data.get('container-title', ['Desconocida'])[0]
                issn = data.get('ISSN', ['Sin ISSN'])[0]
                titulo = data.get('title', ['Sin título'])[0]
                
                return {
                    "status": "success",
                    "titulo": titulo,
                    "revista": revista,
                    "issn": issn
                }
            return {"status": "error", "message": "DOI no encontrado"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def extraer_cuartil_scopus(self, issn):
        """
        Consulta la API de Scopus para obtener el Cuartil usando el ISSN de la revista.
        (Requiere API Key de Elsevier Developer)
        """
        if not self.scopus_api_key:
            return {"status": "warning", "message": "Falta la API Key de Scopus. Obtenla gratis en dev.elsevier.com"}
            
        url = f"https://api.elsevier.com/content/serial/title/issn/{issn}"
        headers = {
            "X-ELS-APIKey": self.scopus_api_key,
            "Accept": "application/json"
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                # Aquí navegaremos el JSON de Scopus para sacar el CiteScore o Percentil (SJR)
                # que equivale al Cuartil (Ej: Percentil 75-99 = Q1)
                serial_entry = data.get("serial-metadata-response", {}).get("entry", [{}])[0]
                citescore = serial_entry.get("citeScoreYearInfoList", {}).get("citeScoreCurrentMetric", "No data")
                
                return {"status": "success", "citescore": citescore, "raw_data": data}
            return {"status": "error", "message": f"Error HTTP {response.status_code}"}
        except Exception as e:
            return {"status": "error", "message": str(e)}


# === PRUEBA DEL CÓDIGO ===
if __name__ == "__main__":
    api = RepositoriosAPI()
    
    # Probamos con el DOI real del paper de NumPy en Nature
    doi_prueba = "10.1038/s41586-020-2649-2"
    
    print(f"\n--- 1. CONSULTANDO DOI EN CROSSREF: {doi_prueba} ---")
    resultado = api.extraer_metadata_basica(doi_prueba)
    print(json.dumps(resultado, indent=4, ensure_ascii=False))
    
    print("\n--- 2. CONSULTANDO CUARTIL (Simulación) ---")
    if resultado["status"] == "success" and resultado["issn"] != "Sin ISSN":
        issn_revista = resultado["issn"]
        print(f"Buscando el Cuartil en Scopus para el ISSN: {issn_revista}...")
        resultado_scopus = api.extraer_cuartil_scopus(issn_revista)
        print(json.dumps(resultado_scopus, indent=4, ensure_ascii=False))
