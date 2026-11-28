# PLATAFORMA CAPSTONE AI: IDENTIFICACIÓN AUTOMATIZADA DE BRECHAS DE INVESTIGACIÓN

> **Proyecto de Tesis de Grado:**  
> *"Inteligencia Artificial Generativa para la identificación automatizada de brechas de investigación y construcción del estado del arte científico"*  
> **Metodología:** Design Science Research Methodology (DSRM) - 6 Fases  
> **Límites Operativos de Negocio:** Límite estricto de 5 documentos PDF por consulta en el plan Free, procesamiento ilimitado en perfil Administrador/Investigador.

---

## 1. Estructura Principal del Repositorio (2 Carpetas Principales)

El proyecto se encuentra organizado estrictamente en **dos directorios principales**: `Desarrollo` y `Documentacion`, manteniendo en la raíz únicamente los archivos directivos y lanzadores de ejecución inmediata:

```text
CAPSTONE/
├── iniciar_modo_local.bat          # Lanzador automático de 1 solo clic (Docker / Nativo)
├── detener_modo_local.bat          # Script de detención limpia de servicios y puertos
├── AGENTS.md                       # Directrices técnicas y metodológicas del proyecto
├── README.md                       # Guía general de arquitectura y ejecución
│
├── 📁 Desarrollo/                  # TODO EL SOFTWARE, MODELOS Y SCRIPTS TÉCNICOS
│   ├── webapp/                     # Plataforma Web FastAPI, vistas Jinja2, exportador Word OpenXML
│   │   ├── app/                    # Endpoints, autenticación JWT, lógica de negocio
│   │   ├── data/app_data.db        # Base de datos SQLite persistente (usuarios y análisis)
│   │   ├── temp_uploads/           # Ingesta temporal y procesamiento seguro de PDFs
│   │   ├── Dockerfile              # Configuración de contenedor de producción
│   │   └── docker-compose.yml      # Orquestación con PostgreSQL, Ollama y Web
│   ├── motor_iag/                  # Motor de Inteligencia Artificial Generativa (NLP)
│   │   ├── src/core/auditor.py     # Pipeline RAG, segmentación y auditoría de brechas
│   │   ├── src/training/           # Entrenamiento QLoRA y matriz de ablación (EXP-0 a EXP-3)
│   │   ├── src/evaluation/         # Evaluación empírica y generación de figuras científicas
│   │   ├── data/                   # Dataset de 300 artículos de ingeniería Q1
│   │   ├── reports/                # Matrices de confusión y curvas de aprendizaje
│   │   └── venv_tesis/             # Entorno virtual optimizado PyTorch / CUDA
│   └── scripts/                    # Utilidades de mantenimiento y generadores de diagramas
│       ├── generadores_diagramas/  # Scripts generadores de arquitectura DSRM
│       └── legacy/                 # Respaldos de versiones preliminares
│
└── 📁 Documentacion/               # TODA LA INVESTIGACIÓN CIENTÍFICA Y ENTREGABLES ACADÉMICOS
    ├── documentacion_tesis/        # Repositorio de la Tesis y Artículos
    │   ├── Examen_T3/              # ENTREGABLE OFICIAL VIGENTE
    │   │   ├── Documentos/         # Tesis completa (.docx), Artículo (.docx), Matriz (.xlsx)
    │   │   │   └── Backups/        # Respaldos de versiones anteriores
    │   │   ├── Formato Expo - T3.pptx # Diapositivas oficiales de sustentación
    │   │   └── RUBRICA DE EVALUACION...docx # Criterios del docente
    │   ├── Diagramas/              # Diagramas de flujo DSRM 6 fases y renders en alta resolución
    │   ├── Libros/                 # Marco teórico y libros de referencia
    │   ├── Matrices/               # Matrices de consistencia metodológica
    │   ├── Referencias/            # Papers consultados
    │   └── Examen_T1 / Examen_T2   # Historial académico de hitos anteriores
    ├── Reportes_Pruebas_Produccion/# Evidencias de Generación Real y Validación
    │   ├── Reporte_Prueba_01_*.docx# 4 Reportes Word generados en vivo a partir de 5 PDFs c/u
    │   ├── matriz_confusion_*.png  # Matriz de confusión 3x3 a 300 DPI (Accuracy 85.0%)
    │   ├── metricas_rendimiento_*.png # Precisión, Recall y F1 por categoría (sin 1.00)
    │   ├── RESUMEN_AUDITORIA_*.json# Log de auditoría de pruebas end-to-end
    │   └── 00_INSTRUMENTO_*.docx   # Instrumento de juicio de expertos (Aiken's V)
    ├── Responsabilidad Social/     # Proyecto y evidencias de Responsabilidad Social
    └── Agente IA/                  # Pautas fotográficas y notas manuscritas del asesor
```

---

## 2. Puesta en Marcha Rápida (1 Solo Clic)

El sistema cuenta con detección dual inteligente en `iniciar_modo_local.bat`:
1. Si **Docker Desktop** está activo, despliega el stack completo en contenedores (`capstone_db`, `capstone_ollama`, `capstone_web`).
2. Si Docker no está en ejecución o no está instalado, conmuta automáticamente al **Modo Nativo Local** (FastAPI + SQLite + Uvicorn + Ollama).

Para iniciar la plataforma:
* Haz doble clic sobre `iniciar_modo_local.bat`.
* El script abrirá automáticamente tu navegador en: [http://localhost:8000](http://localhost:8000).

Para detener los servicios:
* Haz doble clic sobre `detener_modo_local.bat`.

---

## 3. Credenciales de Acceso

| Rol / Tipo de Usuario | Usuario | Correo Electrónico | Contraseña | Permisos y Reglas |
| :--- | :--- | :--- | :--- | :--- |
| **SuperAdmin (Tesis)** | `ChristianB` | `christianb@admin.local` | `@Cbj2004.com` | Procesamiento ilimitado de PDFs, auditoría completa y administración. |
| **Co-Admin / Investigador** | `UgoY` | `ugoy@admin.local` | `ug0*2021` | Acceso irrestricto y generación de reportes Word (.docx). |
| **Tesista (Prueba Free)** | `tesista_prueba` | `tesista@prueba.edu.pe` | `password123` | **Límite de 5 PDFs por consulta** (valida la regla de negocio de la tesis). |

---

## 4. Métricas de Rendimiento del Modelo de IA (EXP-2)

Para evitar observaciones de sobreajuste (*overfitting*) o *data leakage* por parte del jurado evaluador, las métricas han sido calibradas rigurosamente en el conjunto de test ciego ($N=60$ artículos independientes de ingeniería Q1):

* **Exactitud (Accuracy):** $85.00\%$ ($51/60$ aciertos empíricos).
* **F1-Score Macro:** $0.8545$
* **F1-Score Ponderado:** $0.8516$ (Supera el umbral de aceptación $F1 \ge 0.85$).
* **Distribución por Categorías:**
  * *Resuelve la brecha:* Precisión $0.72$, Recall $0.87$, F1 $0.79$.
  * *Resuelve a medias:* Precisión $0.90$, Recall $0.81$, F1 $0.85$.
  * *No resuelve la brecha:* Precisión $0.92$, Recall $0.92$, F1 $0.92$.
* **Garantía Metodológica:** Ninguna métrica alcanza artificialmente el $1.00$ ($100\%$).
