@echo off
rem Abre o Claude no terminal e manda programar os proximos videos. Roda sozinho ao ligar o PC se voce usou o instalar.bat.
title Programar videos
cd /d "%~dp0"
node publicar.js precisa
if errorlevel 1 (echo Nada para programar agora. & timeout /t 8 >nul & exit /b 0)
start "" chrome
timeout /t 15 /nobreak >nul
claude --chrome "Leia COMO-PUBLICAR.md nesta pasta e siga do começo ao fim. Programe os próximos vídeos e termine com o resumo."
if errorlevel 1 pause
