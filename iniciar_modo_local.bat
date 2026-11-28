@echo off
chcp 65001 >nul
title PLATAFORMA CAPSTONE AI - Despliegue Local
color 0A
echo ======================================================================
echo        PLATAFORMA CAPSTONE AI - IDENTIFICACION DE BRECHAS Y RAG
echo ======================================================================
echo.

cd /d "%~dp0Desarrollo\webapp"

:: 1. Agregar ruta de Docker al PATH si existe localmente
if exist "C:\Program Files\Docker\Docker\resources\bin\docker.exe" (
    set "PATH=C:\Program Files\Docker\Docker\resources\bin;%PATH%"
)

:: 2. Verificar si el comando docker existe en el PATH del sistema
where docker >nul 2>&1
if errorlevel 1 (
    echo [1/3] Docker no se encuentra instalado en el sistema.
    echo  -^> Activando automaticamente MODO NATIVO LOCAL de alta velocidad...
    goto modo_nativo
)

:: 3. Verificar si el demonio Docker Desktop esta activo
echo [1/3] Verificando estado de Docker Desktop...
docker info >nul 2>&1
if errorlevel 1 (
    echo  -^> Docker Desktop no se encuentra en ejecucion.
    echo  -^> Activando automaticamente MODO NATIVO LOCAL de alta velocidad...
    goto modo_nativo
)

:: 4. Si Docker esta disponible y corriendo
echo  -^> Docker Desktop DETECTADO Y ACTIVO.
echo     Levantando stack completo en contenedores Docker:
echo     1. Base de datos PostgreSQL (capstone_db - puerto 5432)
echo     2. Motor IA Ollama GPU Local (capstone_ollama - puerto 11434)
echo     3. Plataforma Web FastAPI (capstone_web - http://localhost:8000)
echo.
docker compose up -d --build
echo.
echo ======================================================================
echo  ESTADO DE LOS CONTENEDORES DOCKER:
echo ======================================================================
docker compose ps
echo.
echo Abriendo la plataforma en el navegador: http://localhost:8000
start "" http://localhost:8000
pause
exit /b 0

:modo_nativo
echo.
echo ======================================================================
echo  MODO NATIVO LOCAL (Python + SQLite Persistente)
echo ======================================================================
echo     1. Base de Datos: SQLite Persistente (Desarrollo/webapp/data/app_data.db)
echo     2. Motor IA y Auditor: Llama 3.1 8B QLoRA (Local / Ollama)
echo     3. Servidor Web: FastAPI + Uvicorn (http://localhost:8000)
echo.

:: Detectar ejecutable de Python (preferir venv_tesis si existe, sino python global)
set "PYTHON_EXE=python"
if exist "%~dp0Desarrollo\motor_iag\venv_tesis\Scripts\python.exe" (
    set "PYTHON_EXE=%~dp0Desarrollo\motor_iag\venv_tesis\Scripts\python.exe"
)

echo [2/3] Verificando servicio de IA Ollama...
where ollama >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    tasklist /FI "IMAGENAME eq ollama.exe" 2>NUL | find /I /N "ollama.exe">NUL
    if "%ERRORLEVEL%"=="1" (
        echo  -^> Iniciando servidor Ollama en segundo plano...
        start "Ollama AI Engine" /MIN cmd /c "ollama serve"
        timeout /t 2 /nobreak >nul
    ) else (
        echo  -^> Servidor Ollama ya se encuentra activo.
    )
) else (
    echo  -^> Ollama CLI no detectado en PATH. Usando motor IAG interno en Python.
)

echo.
echo [3/3] Iniciando Servidor Web FastAPI en http://localhost:8000 ...
echo.
echo Presione Ctrl+C en esta ventana para detener el servidor web.
echo ======================================================================
ping 127.0.0.1 -n 2 >nul
start "" http://localhost:8000
"%PYTHON_EXE%" -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
pause
