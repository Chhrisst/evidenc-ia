@echo off
rem chcp 65001
cls
echo ==============================================================================
echo        AUTOMATIZACION: PUBLICACION DEL PROYECTO CAPSTONE EN GITHUB
echo ==============================================================================
echo.

:: 1. Solicitar la URL del repositorio remoto
set /p REPO_URL="Ingrese la URL de su nuevo repositorio GitHub (ej. https://github.com/Usuario/repo.git): "

if "%REPO_URL%"=="" (
    echo [ERROR] No ingreso ninguna URL. Operacion cancelada.
    pause
    exit /b
)

:: 2. Ubicarse en la raiz del proyecto
cd /d "C:\Users\Christ\Documents\CAPSTONE"

echo.
echo [1/6] Configurando archivo .gitignore para proteger archivos pesados y entornos virtuales...
(
echo # Entornos virtuales
echo venv/
echo venv_tesis/
echo .venv/
echo env/
echo.
echo # Caches y archivos temporales
echo __pycache__/
echo *.pyc
echo *.pyo
echo .pytest_cache/
echo temp_uploads/
echo *.tmp
echo *.log
echo.
echo # Archivos de sistema y backups locales
echo .gemini/
echo .agents/
echo scratch/
echo *.bak
echo *_BACKUP.docx
echo *_BACKUP.xlsx
echo.
echo # Carpetas de Office temporales
echo ~$*
) > .gitignore
echo     .gitignore creado exitosamente.

echo.
echo [2/6] Verificando e inicializando repositorio Git local...
if not exist ".git" (
    git init
    echo     Repositorio Git inicializado localmente.
) else (
    echo     Repositorio Git ya existia localmente.
)

echo.
echo [3/6] Indexando archivos del proyecto desempaquetado...
git add Desarrollo/
git add "Examen final/Avance/"
git add "Examen final/ENTREGA_DRIVE_NRC23801_TRABAJO_FINAL/"
git add .gitignore
git add README.md 2>nul

echo.
echo [4/6] Creando commit inicial de entrega...
git commit -m "Entrega Final Capstone Project: Sistema Inteligente de Identificacion de Brechas (DSRM, QLoRA, RAG)"

echo.
echo [5/6] Configurando rama principal 'main' y agregando enlace remoto...
git branch -M main
git remote remove origin 2>nul
git remote add origin %REPO_URL%

echo.
echo [6/6] Subiendo proyecto a GitHub...
git push -u origin main

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ==============================================================================
    echo  [EXITO] Proyecto subido exitosamente a GitHub en:
    echo  %REPO_URL%
    echo ==============================================================================
) else (
    echo.
    echo [ALERTA] Si le pidio autenticacion o dio error de token, inicie sesion con:
    echo          git push -u origin main
)

echo.
pause
