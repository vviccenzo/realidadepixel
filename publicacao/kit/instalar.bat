@echo off
rem Confere o que falta e faz o publicar-agora.bat abrir junto com o Windows. Para desfazer: instalar.bat remover
cd /d "%~dp0"
set "ATALHO=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\programar-videos.bat"
if /i "%~1"=="remover" (del "%ATALHO%" 2>nul & echo Removido. & pause & exit /b 0)
where node >nul 2>nul || (echo [falta] Node.js: winget install OpenJS.NodeJS.LTS & pause & exit /b 1)
where claude >nul 2>nul || (echo [falta] Claude Code no terminal: winget install Anthropic.ClaudeCode & pause & exit /b 1)
if not exist videos mkdir videos
> "%ATALHO%" echo @echo off
>> "%ATALHO%" echo call "%~dp0publicar-agora.bat"
echo Pronto. Ao ligar o computador, a programacao abre sozinha.
echo Agora rode o publicar-agora.bat uma vez e fique por perto para liberar as permissoes.
pause
