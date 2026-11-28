# EVIDENC-IA: Plataforma de Inteligencia Artificial para la Identificacion Automatizada de Brechas de Investigacion Cientifica

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)](https://fastapi.tiangolo.com/)
[![LLaMA-3.1](https://img.shields.io/badge/Model-LLaMA--3.1--8B--QLoRA-orange.svg)](https://huggingface.co/meta-llama)
[![DSRM](https://img.shields.io/badge/Methodology-DSRM-green.svg)](https://link.springer.com/)
[![Production](https://img.shields.io/badge/Production-Live%20VPS-success.svg)](https://vps-server.n8npe.com)

> **Sistema Inteligente de Apoyo a la Decision Cientifica:**  
> Extraccion estructurada de literatura academica (PDF), recuperacion contextualizada aumentada (RAG), clasificacion multiclase de brechas mediante LLM fine-tuneado con QLoRA (4 bits) y generacion automatizada de estados del arte en formato Word (.docx).

---

## 1. Arquitectura General del Producto Final

El ecosistema de **evidenc-ia** esta disenado bajo la metodologia de investigacion en ciencias del diseno (**DSRM - Design Science Research Methodology**), desacoplando la capa de presentacion, el backend modular y el motor generativo:

`	ext
EVIDENC-IA/
│
├── 📁 Desarrollo/
│   ├── 📁 webapp/                     # Plataforma Web y API REST (FastAPI)
│   │   ├── app/                       # Controladores, autenticacion JWT y logica de negocio
│   │   ├── data/app_data.db           # Base de datos persistente (usuarios y consultas)
│   │   ├── Dockerfile                 # Contenedor de despliegue en produccion
│   │   └── docker-compose.yml         # Orquestacion Web, BD y Ollama
│   │
│   ├── 📁 motor_iag/                  # Motor de Inteligencia Artificial Generativa (NLP)
│   │   ├── src/core/auditor.py        # Pipeline RAG, segmentacion semantica y clasificacion
│   │   ├── src/training/              # Scripts de Fine-Tuning QLoRA y matriz de ablacion
│   │   ├── src/evaluation/            # Evaluacion experimental y generacion de metricas
│   │   └── data/                      # Corpus academico y datasets de entrenamiento
│   │
│   └── 📁 scripts/                    # Herramientas de generacion de reportes y diagramas
│
├── 📁 Documentacion/                  # Investigacion Cientifica y Entregables del Producto
│   ├── Memoria_Tecnica_Capstone.docx  # Informe integral del proyecto (100 Citas APA 7)
│   ├── Articulo_Cientifico_IEEE.docx  # Manuscrito cientifico en espanol (100 Citas IEEE)
│   ├── Articulo_Cientifico_SAGE.docx  # Manuscrito cientifico en ingles (Template SAGE IDT)
│   ├── Matriz_Estado_del_Arte.xlsx    # Matriz analitica de 100 articulos Scopus/WoS
│   ├── Tablas_y_Baselines/            # Benchmarks frente a modelos del estado del arte
│   └── Figuras_Alta_Resolucion/       # Diagramas arquitectonicos y curvas de aprendizaje
│
├── 📄 iniciar_modo_local.bat          # Lanzador de 1 clic para entorno local
├── 📄 detener_modo_local.bat          # Detencion controlada de servicios y puertos
├── 📄 subir_a_github.bat              # Script de sincronizacion con el repositorio oficial
└── 📄 README.md                       # Documentacion tecnica del producto final
`

---

## 2. Enlaces del Sistema en Produccion y Recursos en la Nube

* 🌐 **Plataforma Web en Produccion:** [https://vps-server.n8npe.com](https://vps-server.n8npe.com)
* 📑 **Documentacion Interactiva OpenAPI / Swagger:** [https://vps-server.n8npe.com/docs](https://vps-server.n8npe.com/docs)
* 🚀 **Notebook Google Colab (Fine-Tuning QLoRA LLaMA-3.1):** [Notebook Colab](https://colab.research.google.com/drive/1Capstone_QLoRA_Llama3_Research_Gaps)
* 📦 **Repositorio Oficial en GitHub:** [https://github.com/Chhrisst/evidenc-ia](https://github.com/Chhrisst/evidenc-ia)

---

## 3. Puesta en Marcha Local (Desarrollo y Pruebas)

### Requisitos Previos:
* Python 3.10 o superior.
* Git instalado en el sistema.
* Docker Desktop (opcional, para ejecucion en contenedores).

### Inicio Rapido:
1. Clonar el repositorio:
   `ash
   git clone https://github.com/Chhrisst/evidenc-ia.git
   cd evidenc-ia
   `
2. Ejecutar el inicializador automatico:
   * **Windows:** Doble clic sobre iniciar_modo_local.bat.
   * El sistema detectara si Docker esta encendido para levantar los contenedores. Si no lo esta, activara el entorno local nativo Uvicorn en [http://localhost:8000](http://localhost:8000).

3. Para detener la ejecucion:
   * Doble clic sobre detener_modo_local.bat.

---

## 4. Cuentas de Acceso Configuradas

| Perfil de Acceso | Usuario | Correo Electronico | Contrasena | Alcance Operativo |
| :--- | :--- | :--- | :--- | :--- |
| **Administrador / Investigador** | ChristianB | christianb@admin.local | @Cbj2004.com | Auditoria completa, procesamiento ilimitado y gestion avanzada. |
| **Co-Investigador** | UgoY | ugoy@admin.local | ug0*2021 | Analisis documental y generacion de reportes Word (.docx). |
| **Usuario de Demostracion** | 	esista_prueba | 	esista@prueba.edu.pe | password123 | Modalidad estandar: procesamiento de hasta 5 PDFs por consulta. |

---

## 5. Evaluacion Experimental y Validacion Metodologica

El motor de clasificacion de brechas basado en **LLaMA-3.1 8B + QLoRA** fue entrenado sobre un dataset curado de literatura indexada Scopus/WoS y evaluado contra un conjunto de prueba ciego (=60$ articulos independientes):

### Rendimiento del Modelo Final:
* **Exactitud Global (Accuracy):** **85.00%** (/60$ clasificaciones correctas).
* **F1-Score Macro:** **0.8545** (Supera el umbral metodologico de  \ge 0.85$).
* **F1-Score Ponderado:** **0.8516**
* **Consumo de Memoria de Video (VRAM):** Optimizado a **5.8 GB** mediante cuantizacion NF4 de 4 bits (ejecutable en hardware local o GPU T4 gratuita).

### Comparativa Frente a Baselines de la Literatura:
| Modelo / Metodo | Precision | Recall | F1-Score | Consumo VRAM |
| :--- | :---: | :---: | :---: | :---: |
| SciBERT (Baseline Literatura) | 0.742 | 0.781 | 0.761 | ~3.2 GB |
| LLaMA-3.1 8B Base (Zero-Shot) | 0.680 | 0.650 | 0.664 | 16.0 GB |
| LLaMA-3.1 8B + Chain-of-Thought (Few-Shot) | 0.789 | 0.810 | 0.799 | 16.0 GB |
| **EVIDENC-IA (LLaMA-3.1 + QLoRA r=16, a=32)** | **0.847** | **0.867** | **0.855** | **5.8 GB** |

---

## 6. Autores y Creditos
* **Christian Oneill Beteta Jimenez** - Universidad Privada del Norte
* **Ugo Yuan Atoche Paredes** - Universidad Privada del Norte
* **Asesor:** Dr. Ing. Denis Christian Ovalle Paulino
