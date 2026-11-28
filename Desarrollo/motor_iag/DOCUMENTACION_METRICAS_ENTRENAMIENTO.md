# Documentación Técnica: Métricas, Indicadores y Pipeline de Entrenamiento / Evaluación DSRM

Este documento define la base metodológica y formal para el entrenamiento (Fine-Tuning / Adaptación RAG) y la evaluación cuasi-experimental del modelo de Inteligencia Artificial para la tesis:
> **"Inteligencia Artificial Generativa para la identificación automatizada de brechas de investigación y construcción del estado del arte científico"**

---

## 1. Justificación Metodológica: ¿Entrenamiento (SFT/LoRA) o RAG + Few-Shot?
En la literatura moderna de procesamiento de lenguaje natural científico (NLP) y bajo la metodología **DSRM**:
* **El conocimiento documental no se 'graba' en los pesos del modelo:** Entrenar un LLM memorizando papers produce alucinaciones cuando la literatura cambia.
* **La arquitectura óptima:** Se utiliza **RAG (Retrieval-Augmented Generation)** con embeddings de alta densidad (**BAAI/bge-m3**) para inyectar el contexto documental verídico, y **Supervised Fine-Tuning (SFT con LoRA/QLoRA)** o **In-Context Learning con Taxonomía Estricta** en el LLM (**Llama 3.1 8B**) para enseñarle el *formato de razonamiento y clasificación de brechas*.

---

## 2. Taxonomía de Clasificación de Brechas de Investigación
Cada una de las 300 muestras médicas se evalúa bajo una taxonomía tripartita estándar:

| Clase | Etiqueta | Criterio Metodológico |
| :--- | :--- | :--- |
| **Clase 1** | `Resuelve la brecha` | El corpus analizado proporciona evidencia concluyente, tamaño de muestra suficiente y metodología reproducible que cubre el vacío identificado en el estado del arte. |
| **Clase 2** | `Resuelve a medias` | El corpus aborda la problemática pero presenta limitaciones explícitas: población reducida, diseño observacional no causal, falta de validación clínica cruzada o resultados no generalizables. |
| **Clase 3** | `No resuelve la brecha` | Los artículos solo confirman la existencia del problema o utilizan métodos obsoletos sin aportar una solución efectiva; el vacío de investigación persiste abierto. |

---

## 3. Métricas e Indicadores Cuantitativos

### A. Métricas de Recuperación del Motor RAG (Embeddings + Vector DB)
Evalúan qué tan bien el sistema selecciona los fragmentos clave de los PDFs médicos antes de pasárselos al LLM:

1. **Precision@K ($P@K$):**
   $$\text{Precision@K} = \frac{|\text{Fragmentos Relevantes Recuperados} \cap \text{Top-K}|}{K}$$
   *Mide la pureza del contexto inyectado (evita ruido irrelevante en el prompt).*

2. **Recall@K ($R@K$):**
   $$\text{Recall@K} = \frac{|\text{Fragmentos Relevantes Recuperados} \cap \text{Top-K}|}{|\text{Total de Fragmentos Relevantes en el Documento}|}$$
   *Mide la capacidad de no omitir limitaciones metodológicas críticas.*

3. **Mean Reciprocal Rank (MRR):**
   $$\text{MRR} = \frac{1}{|Q|} \sum_{i=1}^{|Q|} \frac{1}{\text{rank}_i}$$
   *Evalúa qué tan arriba en el ranking aparece el párrafo donde los autores declaran la brecha/limitación.*

---

### B. Métricas del Motor de Inferencia y Clasificación (LLM Llama 3.1)
Evalúan la exactitud de la IA frente a las 300 muestras anotadas:

1. **Matriz de Confusión Multiclase ($3 \times 3$):**
   Permite contrastar la predicción del modelo frente a la etiqueta validada por expertos.

2. **$F_1$-Score Ponderado (Macro/Weighted):**
   $$F_1 = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$$
   *Meta de aceptación científica en tesis de ingeniería:* $F_1 \ge 0.85$.

3. **Tasa de Alucinación Factual ($H_R$ - Hallucination Rate):**
   $$H_R = \frac{\text{Número de afirmaciones o citas no sustentadas en los PDFs}}{\text{Total de afirmaciones generadas en el reporte}} \times 100\%$$
   *Meta:* $H_R \le 5\%$ (gracias al anclaje RAG).

---

### C. Métrica de Validez Metodológica (Juicio de Expertos)
Evaluación con docentes/investigadores médicos e ingenieros mediante el coeficiente **V de Aiken**:
$$V = \frac{S}{n(c - 1)}$$
Donde:
* $S = \sum (s_i)$: suma de las diferencias entre la calificación asignada y la mínima posible.
* $n$: número de jueces evaluadores.
* $c$: número de valores de la escala Likert.
* **Criterio de validez:** $V \ge 0.80$ con significancia $p < 0.05$.
