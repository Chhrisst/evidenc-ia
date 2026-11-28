@echo off
title Tunel SSH hacia Oracle VPS - Capstone Ollama
echo ========================================================
echo   INICIANDO TUNEL SSH INVERSO (OLLAMA PC -> ORACLE VPS)
echo ========================================================
echo.
echo Tu PC conectara el puerto 11434 local al puerto 11434 del VPS.
echo Mantén esta ventana abierta mientras quieras que la web en la nube use la IA de tu PC.
echo.
echo Presiona Ctrl+C para detener el túnel cuando termines.
echo ========================================================
echo.

ssh -o ServerAliveInterval=60 -o ServerAliveCountMax=3 -i "C:\Users\Christ\Documents\Servers\Oracle Cloud\Keys\Private Key\ssh-key-2026-09-24.key" -R 0.0.0.0:11434:localhost:11434 ubuntu@150.136.172.213

pause
