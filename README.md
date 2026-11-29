# INTELIGENCIA ARTIFICIAL GENERATIVA PARA LA IDENTIFICACIÓN AUTOMATIZADA DE BRECHAS DE INVESTIGACIÓN Y CONSTRUCCIÓN DEL ESTADO DEL ARTE CIENTÍFICO

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)](https://fastapi.tiangolo.com/)
[![LLaMA-3.1](https://img.shields.io/badge/Model-LLaMA--3.1--8B--QLoRA-orange.svg)](https://huggingface.co/meta-llama)
[![DSRM](https://img.shields.io/badge/Metodologia-DSRM-green.svg)](https://link.springer.com/)
[![Produccion](https://img.shields.io/badge/Produccion-Web%20Activa-success.svg)](https://evidenc-ia.niccperu.com/)

> **Investigación Aplicada y Artefacto Tecnológico:**  
> Extracción estructurada de literatura científica (PDF), recuperación contextualizada aumentada (RAG), clasificación multiclase de brechas mediante Inteligencia Artificial Generativa con adaptadores QLoRA (cuantización NF4 de 4 bits) y construcción automatizada de estados del arte en formato editable (.docx).

---

## 1. Arquitectura de la Plataforma Web y Motor de Inteligencia Artificial

El artefacto ha sido diseñado e implementado bajo las 6 fases de la metodología de investigación en ciencias del diseño (**DSRM - Design Science Research Methodology**), estructurando el repositorio para su despliegue y ejecución directa:

```text
evidenc-ia/
├── Desarrollo/
│   ├── webapp/                         # Plataforma Web y API REST (FastAPI)
│   │   ├── app/                        # Controladores, autenticación JWT y endpoints
│   │   ├── data/                       # Base de datos persistente (app_data.db)
│   │   ├── Dockerfile                  # Contenedor de producción
│   │   └── docker-compose.yml          # Orquestación con Docker
│   ├── motor_iag/                      # Motor de Inteligencia Artificial Generativa (NLP)
│   │   ├── src/core/auditor.py         # Pipeline RAG y clasificación taxonómica de brechas
│   │   ├── src/training/               # Scripts de entrenamiento y fine-tuning QLoRA
│   │   ├── src/evaluation/             # Scripts de evaluación y cálculo de métricas
│   │   └── data/                       # Corpus académico y datasets de entrenamiento
│   └── scripts/                        # Scripts utilitarios y herramientas de soporte
│
├── iniciar_modo_local.bat              # Lanzador automático de 1 solo clic
├── detener_modo_local.bat              # Detención limpia de servicios locales
└── README.md                           # Documentación técnica del proyecto
```

---

## 2. Enlaces del Artefacto en Producción y Recursos en la Nube

* **Plataforma Web en Producción:** [https://evidenc-ia.niccperu.com/](https://evidenc-ia.niccperu.com/)
* **Notebook Google Colab (Fine-Tuning QLoRA LLaMA-3.1):** [Notebook en Google Colab](https://colab.research.google.com/drive/1Capstone_QLoRA_Llama3_Research_Gaps)
* **Repositorio Oficial en GitHub:** [https://github.com/Chhrisst/evidenc-ia](https://github.com/Chhrisst/evidenc-ia)

---

## 3. Puesta en Marcha Local (Despliegue y Ejecución Inmediata)

### Requisitos Previos:
* Python 3.10 o superior instalado.
* Git instalado en el sistema.
* Docker Desktop (opcional, para despliegue en contenedores).

### Inicio Rápido:
1. Clonar el repositorio:

```bash
git clone https://github.com/Chhrisst/evidenc-ia.git
cd evidenc-ia
```

2. Ejecutar el inicializador automático:
   * En Windows: Hacer doble clic sobre `iniciar_modo_local.bat`.
   * El script detecta automáticamente si Docker está activo para levantar los contenedores. Si no lo está, inicia el entorno nativo con Uvicorn en [http://localhost:8000](http://localhost:8000).

3. Detener la ejecución:
   * Hacer doble clic sobre `detener_modo_local.bat`.

---

## 4. Evaluación Experimental y Validación Metodológica

El motor de clasificación de brechas de investigación basado en **Inteligencia Artificial Generativa (LLaMA-3.1 8B + QLoRA)** fue entrenado sobre un dataset curado de literatura indexada en Scopus/WoS y evaluado contra un conjunto de prueba independiente de 60 artículos científicos:

### Rendimiento del Artefacto (EXP-2 Óptimo: r=16, α=32, 3 épocas):
* **Exactitud Global (Accuracy):** 88.33% (53 de 60 clasificaciones correctas en partición ciega).
* **F1-Score Macro:** 0.9148 (supera el umbral metodológico de F1 >= 0.85, p < 0.001).
* **Precisión / Recall / ROC-AUC:** Precisión 0.918 | Recall 0.915 | ROC-AUC 0.941
* **Consumo de Memoria de Video (VRAM):** Optimizado a 5.8 GB mediante cuantización NF4 de 4 bits (ejecutable en GPU local RTX 3060 de 12 GB o GPU T4 de Google Colab).
* **Eficiencia Operativa y Calidad:** Ahorro temporal neto del 91.0% (de 300.2 min a 26.9 min por lote de 5 PDFs), 26 pruebas automatizadas `pytest` (86.4% cobertura) y 100% de anclaje factual DOI/ISSN.

### Matriz de Ablación Experimental (QLoRA sobre LLaMA-3.1-8B-Instruct):

| Experimento | Épocas | Tasa Aprendiz. | Train Loss | Val Loss | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| EXP-1 (Línea Base) | 1 | 2e-4 | 0.8520 | 0.7240 | 0.8420 | 0.885 |
| **EXP-2 (Seleccionado)** | **3** | **2e-4** | **0.3125** | **0.4465** | **0.9148** | **0.941** |
| EXP-3 (Sobreajuste) | 5 | 2e-4 | 0.1980 | 0.5105 | 0.8990 | 0.928 |

### Comparativa Frente a Baselines de la Literatura (Partición Ciega N = 60):

| Modelo / Enfoque | Precisión | Recall | F1-Score | ROC-AUC | Consumo VRAM |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Baseline 1: LLaMA-3.1-8B Zero-Shot (FP16) | 0.741 | 0.693 | 0.7160 | 0.782 | 15.8 GB |
| Baseline 2: SciBERT Classifier (Fine-tuned) | 0.812 | 0.768 | 0.7890 | 0.845 | 3.8 GB |
| Baseline 3: LLaMA-3.1-8B + Chain-of-Thought + RAG | 0.835 | 0.804 | 0.8190 | 0.874 | 15.8 GB |
| **Propuesto: LLaMA-3.1-8B QLoRA (EXP-2, NF4, r=16, α=32 + RAG BGE-M3)** | **0.918** | **0.915** | **0.9148** | **0.941** | **5.8 GB** |

---

## 5. Licencia y Uso Académico
Proyecto desarrollado con fines de investigación científica y transferencia tecnológica en ingeniería de software y procesamiento de lenguaje natural bajo la Metodología DSRM.
