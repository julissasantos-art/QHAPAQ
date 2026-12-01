@echo off
setlocal
title QHAPAQ TRAVEL - INTEGRADO
cd /d "%~dp0"
where.exe py >nul 2>&1
if errorlevel 1 (
  echo No se encontro Python. Instala Python 3.10 o superior.
  pause
  exit /b 1
)
py iniciar_qhapaq.py
pause
