@echo off
title Painel de publicacao
cd /d "%~dp0"
where node >nul 2>nul || (echo Falta o Node.js. No terminal: winget install OpenJS.NodeJS.LTS & pause & exit /b 1)
node painel.cjs
if errorlevel 1 pause
