@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Preparando o gerador de videos (so precisa rodar uma vez)...
set PY=
where py >nul 2>nul && set PY=py -3
if not defined PY where python >nul 2>nul && set PY=python
if not defined PY (
  echo Falta o Python. Vou tentar instalar.
  winget install -e --id Python.Python.3.13 --accept-source-agreements --accept-package-agreements
  echo.
  echo Feche esta janela e abra o instalar.bat de novo.
  pause & exit /b 1
)
where ffmpeg >nul 2>nul
if errorlevel 1 (
  echo Falta o ffmpeg. Vou tentar instalar.
  winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements
  echo.
  echo Feche esta janela e abra o instalar.bat de novo.
  pause & exit /b 1
)
if not exist .venv\Scripts\python.exe %PY% -m venv .venv
if errorlevel 1 ( echo Nao consegui criar a pasta .venv & pause & exit /b 1 )
.venv\Scripts\python -m pip install -q --upgrade pip
.venv\Scripts\python -m pip install -q numpy pillow scipy edge-tts opencv-python-headless
if errorlevel 1 ( echo A instalacao das bibliotecas falhou. Veja a mensagem acima. & pause & exit /b 1 )
set PYTHONUTF8=1
.venv\Scripts\python gerar.py testar
echo.
echo Pronto. Agora abra o gerar.bat
pause
