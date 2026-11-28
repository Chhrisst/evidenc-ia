@echo off
chcp 65001 >nul
title DETENER MODO LOCAL - Capstone
color 0C
echo ========================================================
echo       DETENIENDO SERVICIOS LOCALES - CAPSTONE AI
echo ========================================================
echo.

:: 1. Detener Docker si estuviese corriendo
where docker >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    cd /d "%~dp0Desarrollo\webapp"
    docker compose down 2>nul
)

:: 2. Detener procesos Python/Uvicorn que ocupen el puerto 8000
echo Deteniendo servidores web locales en puerto 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000') do (
    taskkill /F /PID %%a 2>nul
)

echo.
echo [✓] Todos los servicios locales han sido detenidos correctamente.
pause
