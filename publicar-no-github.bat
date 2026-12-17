@echo off
rem Publica as mudancas no repositorio github.com/vviccenzo/realidadepixel
cd /d "%~dp0"
where git >nul 2>nul || (echo [erro] Git nao encontrado: winget install Git.Git & pause & exit /b 1)
where gh >nul 2>nul || (echo [erro] GitHub CLI nao encontrado: winget install GitHub.cli & pause & exit /b 1)
gh auth status >nul 2>nul || gh auth login
gh auth setup-git >nul 2>nul
if not exist .git git init -b main
git config user.name >nul 2>nul || git config user.name "vviccenzo"
git config user.email >nul 2>nul || git config user.email "vviccenzo@users.noreply.github.com"
git remote get-url origin >nul 2>nul || git remote add origin https://github.com/vviccenzo/realidadepixel.git
git add -A
set MSG=%*
if "%MSG%"=="" set MSG=Atualizacao
git commit -m "%MSG%"
git branch -M main
git push -u origin main
if errorlevel 1 (echo. & echo [erro] O push falhou. Leia a mensagem acima. & pause & exit /b 1)
echo.
echo Publicado: https://github.com/vviccenzo/realidadepixel
pause
