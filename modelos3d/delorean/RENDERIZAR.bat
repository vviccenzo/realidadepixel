@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
echo DeLorean "88" - versao final
echo Feche jogos, Blender e outros programas pesados antes de comecar.
echo.
where uv >nul 2>nul || powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/install.ps1 | iex"
where uv >nul 2>nul || ( echo Nao consegui instalar o uv. Me avise. & pause & exit /b 1 )
echo Na primeira vez baixa o Blender em modulo, uns 340 MB.
uv run --no-project --python 3.13 --with bpy==5.3.1 --with numpy --with pillow python filme\final.py
echo.
pause
