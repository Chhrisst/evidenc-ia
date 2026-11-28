@echo off
title TUNEL SECUNDARIO NGROK - Capstone Web
color 0B
echo ========================================================
echo     TUNEL SECUNDARIO NGROK (ACCESO DIRECTO DESDE PC)
echo ========================================================
echo.
echo Este script expone tu web local (puerto 8000) a internet con HTTPS.
echo.

where ngrok >nul 2>nul
if %errorlevel% neq 0 (
    echo [AVISO] ngrok no esta instalado en el sistema o no esta en el PATH.
    echo Puedes descargarlo gratis desde: https://ngrok.com/download
    echo Luego ejecuta: ngrok config add-authtoken TU_TOKEN
    echo.
    pause
    exit /b
)

echo Iniciando tunel en http://localhost:8000...
echo Copia la URL HTTPS que aparezca en pantalla para compartirla.
echo.
ngrok http 8000
pause
