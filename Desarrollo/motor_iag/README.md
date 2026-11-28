# Motor IAG: Auditoría Automatizada de Brechas de Investigación

Este repositorio contiene la implementación técnica del artefacto tecnológico desarrollado bajo la metodología **DSRM (Design Science Research Methodology de Roel Wieringa)** para la tesis:

> **"Inteligencia Artificial Generativa para la identificación automatizada de brechas de investigación y construcción del estado del arte científico"**

---

## 🏛️ Arquitectura Técnica en 3 Fases

```
[Documento Académico (PDF/BibTeX)]
                 │
                 ▼
┌────────────────────────────────────────────────────────┐
│ FASE 1: Ingesta y Extracción Estructurada              │
│ - PyMuPDF / pdfplumber para extracción de texto        │
│ - Segmentador heurístico y semántico de secciones:     │
│   (Problemática, Objetivos, Metodología, Resultados)   │
└────────────────────────┬───────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────┐
│ FASE 2: Vectorización y Almacenamiento Local           │
│ - Modelo de Embeddings: BAAI/bge-m3 (Dense + Sparse)   │
│ - Base de Datos Vectorial: ChromaDB persistente        │
│ - Indexación de metadatos estructurados                │
└────────────────────────┬───────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────┐
│ FASE 3: Motor de Inferencia y Auditoría (Local LLM)    │
│ - Motor: Llama 3 8B Instruct vía Ollama / vLLM         │
│ - Adaptación: SFT con LoRA/QLoRA (4-bit quantization)  │
│ - Taxonomía de Decisión:                               │
│   [1] Resuelve la brecha                               │
│   [2] Resuelve a medias                                │
│   [3] No resuelve la brecha                            │
└────────────────────────────────────────────────────────┘
```

---

## 💻 Especificaciones del Entorno Local

- **GPU:** NVIDIA GeForce RTX 3060 (12 GB GDDR6 VRAM)
- **CPU:** AMD Ryzen 7 5700G (8 Cores / 16 Threads)
- **RAM:** 16 GB DDR4
- **SO:** Windows 11 Pro 64-bit
- **Python:** 3.10.6
- **Inferencia:** Ollama Local Runtime + ChromaDB

---

## 📁 Estructura del Módulo

```text
motor_iag/
│
├── configs/             # Configuraciones en YAML (modelos, top-k, paths)
├── data/
│   ├── eval_papers/     # Papers de prueba para la evaluación cuasi-experimental
│   ├── processed/       # Extracciones intermedias en JSON estructurado
│   └── chroma_db/       # Base vectorial persistente local
│
├── src/
│   ├── ingestion/       # Lectores de PDF y formatos académicos (Fase 1)
│   ├── segmentation/    # Algoritmos de segmentación por secciones (Fase 2)
│   ├── embeddings/      # Conexión y computación local con BAAI/bge-m3
│   ├── core/            # Cliente Ollama y lógica del auditor de consistencia (Fase 3)
│   └── evaluation/      # Cálculo de Precision@K, Recall@K, F1 y Alucinaciones
│
├── notebooks/           # Jupyter Notebooks de exploración y pruebas de concepto
├── requirements.txt     # Dependencias de Python
└── README.md            # Este documento
```

---

## 📊 Métricas de Validación Experimental

1. **Métricas de Recuperación RAG:**
   $$\text{Precision@K} = \frac{|\text{Documentos Relevantes Recuperados} \cap \text{Top-K}|}{K}$$
   $$\text{Recall@K} = \frac{|\text{Documentos Relevantes Recuperados} \cap \text{Top-K}|}{|\text{Total de Documentos Relevantes}|}$$

2. **Métrica de Auditoría (Clasificación Tripartita):**
   $$F_1\text{-Score} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$$

3. **Métrica de Validez por Juicio de Expertos:**
   $$V = \frac{S}{n(c - 1)}$$
   *Criterio de aceptación:* $V \ge 0.80$ con $p < 0.05$.
