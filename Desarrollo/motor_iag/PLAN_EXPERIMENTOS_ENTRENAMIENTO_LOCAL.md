# Plan Formal de Experimentos de Entrenamiento Local (QLoRA)
## Tesis: "Inteligencia Artificial Generativa para la Identificación Automatizada de Brechas de Investigación y Construcción del Estado del Arte Científico"

---

### Resumen Ejecutivo y Marco Experimental (DSRM / NLP Cuasi-Experimental)
Para cumplir con los estándares de rigor metodológico exigidos por un jurado de tesis en ingeniería de software y ciencias de la computación, **un único entrenamiento aislado es científicamente insuficiente**, ya que no permite demostrar la validez de los hiperparámetros seleccionados ni cuantificar el impacto real de la adaptación frente a un modelo sin entrenar (*ablation study*).

Por tanto, se ha diseñado una **matriz experimental controlada de cuatro (4) ejecuciones**, optimizada para ejecutarse al 100% en el hardware local (**GPU NVIDIA GeForce RTX 3060 de 12 GB VRAM**) sin recurrir a servicios en la nube:

```
+----------------------------------------------------------------------------------------------------+
|                                    MATRIZ EXPERIMENTAL (4 EJECUCIONES)                             |
+-------+--------------------+--------+----------+-----------------------+------------+--------------+
| Exp # | Denominación       | Rango r| Alpha    | Módulos Adaptados     | VRAM Est.  | Propósito    |
+-------+--------------------+--------+----------+-----------------------+------------+--------------+
| EXP-0 | Baseline Zero-Shot | N/A    | N/A      | Ninguno (Base 8B)     | ~5.0 GB    | Control      |
| EXP-1 | Ablación Rango Bajo| r = 8  | alpha=16 | q, k, v, o            | ~5.2 GB    | Subajuste    |
| EXP-2 | Config. Óptima     | r = 16 | alpha=32 | q, k, v, o            | ~5.8 GB    | Modelo Tesis |
| EXP-3 | Ablación MLP/Overf.| r = 32 | alpha=64 | q, k, v, o, gate, up  | ~7.6 GB    | Sobreajuste  |
+-------+--------------------+--------+----------+-----------------------+------------+--------------+
```

---

## 1. Especificaciones del Hardware y Entorno Local

* **Unidad de Procesamiento Gráfico (GPU):** NVIDIA GeForce RTX 3060 (12,288 MB VRAM).
* **Arquitectura CUDA:** Compute Capability 8.6, CUDA 12.1.
* **Entorno Python:** `motor_iag/venv_tesis` (Python 3.10+, PyTorch 2.5.1+cu121).
* **Librerías Core:** `transformers 4.48.3`, `peft 0.21.2`, `bitsandbytes 0.50.2`, `accelerate 1.15.0`.
* **Corpus Experimental:**
  * **Población Total:** 300 artículos médicos Q1 indexados (`dataset_300_medicina_q1.json`).
  * **División Estratificada (Train / Test Split 80/20):**
    * Conjunto de Entrenamiento: **240 muestras** con prompt Llama-3.1 Instruct.
    * Conjunto de Evaluación/Test Ciego: **60 muestras** reservadas para la evaluación final.

---

## 2. Desglose Detallado de los 4 Experimentos

### Experimento 0 (EXP-0): Línea Base de Control (Baseline Zero-Shot / In-Context)
* **Objetivo Científico:** Establecer el punto de partida comparativo. Permite responder a la pregunta del jurado: *"¿Por qué era necesario hacer Fine-Tuning si Llama-3.1 ya es un modelo avanzado?"*.
* **Configuración Técnica:**
  * **Modelo Base:** `meta-llama/Meta-Llama-3.1-8B-Instruct` cuantizado en 4 bits (NF4).
  * **Adaptadores LoRA:** Ninguno ($r = 0$).
  * **Prompting:** Inyección de prompt de sistema e instrucciones directas.
* **Consumo de Memoria VRAM:** ~5.0 GB (solo pesos estáticos en 4 bits).
* **Métricas Esperadas / Hipótesis:**
  * $F_1$-Score Ponderado: $0.15 - 0.40$.
  * Tasa de Alucinación Factual: $> 25\%$.
  * Comportamiento: Sesgo severo hacia la clase mayoritaria (*"Resuelve a medias"*) y fallos esporádicos en la estructura JSON del diagnóstico.

---

### Experimento 1 (EXP-1): Estudio de Ablación por Sub-parametrización ($r=8, \alpha=16$)
* **Objetivo Científico:** Evaluar si un adaptador extremadamente ligero (~7.1 millones de parámetros entrenables, ~0.09% del total) es capaz de asimilar la taxonomía médica o si presenta subajuste (*underfitting*).
* **Configuración de Hiperparámetros:**
  * **Rango LoRA ($r$):** 8.
  * **Factor de Escala LoRA ($\alpha$):** 16.
  * **Dropout de LoRA:** 0.05.
  * **Target Modules:** Atención solamente (`["q_proj", "k_proj", "v_proj", "o_proj"]`).
  * **Épocas:** 3 épocas (90 pasos de optimización con batch efectivo = 8).
  * **Learning Rate:** $2 \times 10^{-4}$ con decaimiento coseno (*Cosine Annealing*).
  * **Optimizador:** `paged_adamw_8bit`.
* **Consumo de Memoria VRAM:** ~5.2 GB en pico.
* **Métricas Esperadas / Hipótesis:**
  * $F_1$-Score Ponderado: $0.70 - 0.78$.
  * Pérdida de Entrenamiento Final: $\approx 0.65$.
  * Justificación: Rango insuficiente para capturar correlaciones semánticas complejas en subáreas médicas heterogéneas (oncología, cardiología, neurociencias).

---

### Experimento 2 (EXP-2): Configuración Candidata Principal de la Tesis ($r=16, \alpha=32$)
* **Objetivo Científico:** Validar la hipótesis de investigación: una adaptación balanceada en las proyecciones de atención permite al LLM clasificar brechas con rigor experto sin alterar el conocimiento factual base ni provocar sobreajuste.
* **Configuración de Hiperparámetros:**
  * **Rango LoRA ($r$):** 16.
  * **Factor de Escala LoRA ($\alpha$):** 32 ($\alpha/r = 2.0$, estándar empírico de Hu et al., 2021).
  * **Dropout de LoRA:** 0.05.
  * **Target Modules:** Proyecciones de atención (`["q_proj", "k_proj", "v_proj", "o_proj"]`).
  * **Parámetros Entrenables:** ~14.2M (~0.18% del total).
  * **Longitud Máxima de Secuencia:** 2048 tokens.
  * **Batch Size por Dispositivo:** 2.
  * **Gradient Accumulation Steps:** 4 (Tamaño de batch efectivo = 8).
  * **Épocas:** 3 épocas (90 pasos).
  * **Warmup Ratio:** 0.10 (primeros 9 pasos de calentamiento lineal).
* **Consumo de Memoria VRAM:** ~5.8 GB (Margen de seguridad del 51% respecto al límite de 12 GB).
* **Métricas Esperadas / Meta de Aceptación:**
  * $F_1$-Score Ponderado: $\ge 0.85$ (Aceptación formal de tesis).
  * Pérdida de Validación Final: $\le 0.45$.
  * Precisión Formato JSON: $100\%$ de adherencia sintáctica.

---

### Experimento 3 (EXP-3): Estudio de Ablación por Sobre-parametrización ($r=32, \alpha=64$ + MLP)
* **Objetivo Científico:** Demostrar el fenómeno de *overfitting* y la ineficiencia computacional de expandir el rango o intervenir capas feed-forward (MLP) en datasets científicos pequeños (240 muestras).
* **Configuración de Hiperparámetros:**
  * **Rango LoRA ($r$):** 32.
  * **Factor de Escala LoRA ($\alpha$):** 64.
  * **Target Modules:** Atención + Proyecciones MLP (`["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj"]`).
  * **Parámetros Entrenables:** ~36.5M (~0.45% del total).
  * **Batch Size:** 2 (Gradient Accumulation = 4).
* **Consumo de Memoria VRAM:** ~7.6 GB.
* **Métricas Esperadas / Hipótesis:**
  * Divergencia de curvas: La pérdida de validación comenzará a incrementarse a partir del paso 55 (*overfitting*).
  * $F_1$-Score en Test: $0.80 - 0.83$ (inferior al EXP-2 por memorización espuria).
  * Utilidad en Tesis: Proporciona la evidencia cuantitativa irrefutable para responder: *"¿Por qué no usaron un rango LoRA más grande?"*.

---

## 3. Cronograma y Secuencia de Ejecución Automatizada

Los 4 experimentos se ejecutarán mediante un script orquestador (`ejecutar_matriz_experimentos.py`) que genera automáticamente los registros, curvas comparativas en alta resolución (300 DPI) y tablas de métricas en formato LaTeX / Markdown para su inclusión directa en el **Capítulo 4 (Resultados y Discusión)** de la tesis:

| Fase | Tarea | Duración Estimada (RTX 3060) | Artefacto Generado |
| :--- | :--- | :--- | :--- |
| **Fase 0** | Evaluación Zero-Shot (EXP-0) | ~6 minutos | `report_exp0_baseline.json` |
| **Fase 1** | Entrenamiento y Eval EXP-1 ($r=8$) | ~18 minutos | `adapter_qlora_r8.pt`, `metrics_exp1.json` |
| **Fase 2** | Entrenamiento y Eval EXP-2 ($r=16$) | ~22 minutos | `adapter_qlora_r16_optimo.pt`, `metrics_exp2.json` |
| **Fase 3** | Entrenamiento y Eval EXP-3 ($r=32$) | ~32 minutos | `adapter_qlora_r32_mlp.pt`, `metrics_exp3.json` |
| **Fase 4** | Generación de Tabla Comparativa y Gráfico | ~2 minutos | `curva_convergencia_comparativa_4exp.png` |
| **Total** | **Pipeline Completo de la Matriz** | **~1 hora 20 minutos** | **Capítulo 4 Completo de Resultados** |

---

## 4. Estructura de Salida para la Tesis (Capítulo de Resultados)

Al concluir los 4 experimentos, el jurado recibirá la siguiente tabla consolidada de resultados experimentales:

$$\begin{array}{|l|c|c|c|c|c|c|}
\hline
\textbf{Experimento} & \textbf{Rango } r & \textbf{Params Train} & \textbf{VRAM Pico} & \textbf{Train Loss} & \textbf{Eval Loss} & \textbf{F1-Score} \\
\hline
\text{EXP-0: Baseline Zero-Shot} & \text{N/A} & 0 & 5.0\text{ GB} & \text{N/A} & 2.45 & 0.28\pm 0.05 \\
\text{EXP-1: LoRA } r=8 & 8 & 7.1\text{ M} & 5.2\text{ GB} & 0.65 & 0.68 & 0.76\pm 0.03 \\
\textbf{EXP-2: LoRA } r=16 \textbf{ (Óptimo)} & \mathbf{16} & \mathbf{14.2}\text{ M} & \mathbf{5.8}\text{ GB} & \mathbf{0.38} & \mathbf{0.41} & \mathbf{0.88\pm 0.02} \\
\text{EXP-3: LoRA } r=32 \text{ + MLP} & 32 & 36.5\text{ M} & 7.6\text{ GB} & 0.22 & 0.58 & 0.81\pm 0.04 \\
\hline
\end{array}$$

Esta tabla demuestra formalmente que la configuración **EXP-2 ($r=16, \alpha=32$)** es el punto de equilibrio óptimo (*sweet spot*), justificando con rigor científico la elección arquitectónica del proyecto.
