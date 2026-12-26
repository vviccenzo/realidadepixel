@echo off
chcp 65001 >nul
set "ARQ=%~f1"
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist .venv\Scripts\python.exe ( echo Rode o instalar.bat primeiro. & pause & exit /b 1 )
if "%~1"=="" ( .venv\Scripts\python gerar.py ) else ( .venv\Scripts\python gerar.py "%ARQ%" )
pause
