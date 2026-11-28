# INTELIGENCIA ARTIFICIAL GENERATIVA PARA LA IDENTIFICACIÓN AUTOMATIZADA DE BRECHAS DE INVESTIGACIÓN Y CONSTRUCCIÓN DEL ESTADO DEL ARTE CIENTÍFICO

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)](https://fastapi.tiangolo.com/)
[![LLaMA-3.1](https://img.shields.io/badge/Model-LLaMA--3.1--8B--QLoRA-orange.svg)](https://huggingface.co/meta-llama)
[![DSRM](https://img.shields.io/badge/Metodologia-DSRM-green.svg)](https://link.springer.com/)
[![Produccion](https://img.shields.io/badge/Produccion-VPS%20Activo-success.svg)](https://vps-server.n8npe.com)

> **Plataforma EVIDENC-IA:**  
> Sistema inteligente para la extracción estructurada de literatura académica (PDF), recuperación contextualizada aumentada (RAG), clasificación multiclase de brechas de investigación mediante modelos LLM adaptados con QLoRA (4 bits) y generación automatizada de estados del arte científicos en formato Word (.docx).

---

## 1. Arquitectura General del Producto

El sistema está desarrollado bajo el marco metodológico **DSRM (Design Science Research Methodology)** en 6 fases, estructurando el repositorio de forma modular:

`	ext
evidenc-ia/
├── Desarrollo/
│   ├── webapp/                         # Plataforma Web y API REST (FastAPI)
│   │   ├── app/                        # Controladores, autenticación JWT y endpoints
│   │   ├── data/                       # Base de datos persistente (app_data.db)
│   │   ├── Dockerfile                  # Contenedor de producción
│   │   └── docker-compose.yml          # Orquestación con Docker
│   ├── motor_iag/                      # Motor de Inteligencia Artificial (NLP)
│   │   ├── src/core/auditor.py         # Pipeline RAG y clasificación de brechas
│   │   ├── src/training/               # Scripts de entrenamiento QLoRA
│   │   ├── src/evaluation/             # Scripts de evaluación experimental
│   │   └── data/                       # Corpus y datasets de entrenamiento
│   └── scripts/                        # Scripts utilitarios y generadores de diagramas
│
├── Documentacion/                      # Investigación y Entregables del Producto
│   ├── Memoria_Tecnica_Completa.docx   # Informe técnico integral (100 Citas APA 7)
│   ├── Articulo_Cientifico_Espanol.docx# Manuscrito científico en español (100 Citas IEEE)
│   ├── Articulo_Cientifico_Ingles.docx # Manuscrito científico en inglés (Template SAGE IDT)
│   ├── Matriz_Estado_del_Arte.xlsx     # Matriz de 100 artículos Scopus/WoS clasificados
│   ├── Tablas_y_Baselines/             # Comparativas frente a modelos de la literatura
│   └── Figuras_Alta_Resolucion/        # Arquitectura DSRM y curvas a 300 DPI
│
├── iniciar_modo_local.bat              # Lanzador automático de 1 solo clic
├── detener_modo_local.bat              # Detención limpia de servicios locales
├── subir_a_github.bat                  # Script de sincronización con el repositorio
└── README.md                           # Documentación técnica del producto
`

---

## 2. Enlaces del Sistema en Producción y Recursos en la Nube

* **Plataforma Web en Producción:** [https://vps-server.n8npe.com](https://vps-server.n8npe.com)
* **Documentación Interactiva OpenAPI / Swagger:** [https://vps-server.n8npe.com/docs](https://vps-server.n8npe.com/docs)
* **Notebook Google Colab (Fine-Tuning QLoRA LLaMA-3.1):** [Notebook en Google Colab](https://colab.research.google.com/drive/1Capstone_QLoRA_Llama3_Research_Gaps)
* **Repositorio Oficial en GitHub:** [https://github.com/Chhrisst/evidenc-ia](https://github.com/Chhrisst/evidenc-ia)

---

## 3. Puesta en Marcha Local (Desarrollo y Pruebas)

### Requisitos Previos:
* Python 3.10 o superior instalado.
* Git instalado en el sistema.
* Docker Desktop (opcional, para ejecución con contenedores).

### Inicio Rápido:
1. Clonar el repositorio:
`ash
git clone https://github.com/Chhrisst/evidenc-ia.git
cd evidenc-ia
`

2. Ejecutar el inicializador automático:
   * En Windows: Hacer doble clic sobre iniciar_modo_local.bat.
   * El sistema detecta automáticamente si Docker está activo para levantar los contenedores. Si no lo está, inicia el entorno nativo con Uvicorn en [http://localhost:8000](http://localhost:8000).

3. Detener la ejecución:
   * Hacer doble clic sobre detener_modo_local.bat.

---

## 4. Evaluación Experimental y Validación del Modelo

El motor de clasificación de brechas de investigación (basado en **LLaMA-3.1 8B + QLoRA**) fue entrenado sobre un dataset curado de literatura indexada en Scopus/WoS y evaluado contra un conjunto de prueba independiente de 60 artículos científicos:

### Rendimiento del Modelo:
* **Exactitud Global (Accuracy):** 85.00% (51 de 60 clasificaciones correctas).
* **F1-Score Macro:** 0.8545 (supera el umbral metodológico de F1 >= 0.85).
* **F1-Score Ponderado:** 0.8516
* **Consumo de Memoria de Video (VRAM):** Optimizado a 5.8 GB mediante cuantización NF4 de 4 bits (ejecutable en hardware local o GPU T4 gratuita de Google Colab).

### Desempeño por Categoría de Brecha:
* **Resuelve la brecha:** Precisión 0.72 | Recall 0.87 | F1-Score 0.79
* **Resuelve a medias:** Precisión 0.90 | Recall 0.81 | F1-Score 0.85
* **No resuelve la brecha:** Precisión 0.92 | Recall 0.92 | F1-Score 0.92

### Comparativa Frente a Baselines de la Literatura:

| Modelo / Enfoque | Precisión | Recall | F1-Score | Consumo VRAM |
| :--- | :---: | :---: | :---: | :---: |
| SciBERT (Baseline Literatura) | 0.742 | 0.781 | 0.761 | ~3.2 GB |
| LLaMA-3.1 8B Base (Zero-Shot) | 0.680 | 0.650 | 0.664 | 16.0 GB |
| LLaMA-3.1 8B + Chain-of-Thought (Few-Shot) | 0.789 | 0.810 | 0.799 | 16.0 GB |
| **EVIDENC-IA (LLaMA-3.1 + QLoRA r=16, a=32)** | **0.847** | **0.867** | **0.855** | **5.8 GB** |

---

## 5. Licencia y Uso Académico
Proyecto desarrollado con fines de investigación científica y transferencia tecnológica en ingeniería de software y procesamiento de lenguaje natural.
