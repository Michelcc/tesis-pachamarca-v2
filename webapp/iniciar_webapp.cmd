@echo off
setlocal enableextensions
cd /d "%~dp0"

echo === Agro Pachamarca - Webapp (Node.js + Express + Pug + IA local) ===
echo.

where node >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Node.js no esta instalado.
  echo         Descargalo desde https://nodejs.org/ ^(version LTS^)
  pause
  exit /b 1
)

set "NPM_CMD=%ProgramFiles%\nodejs\npm.cmd"
if not exist "%NPM_CMD%" set "NPM_CMD=npm.cmd"

if not exist node_modules (
  echo Instalando dependencias por primera vez ^(npm install^)...
  call "%NPM_CMD%" install --no-audit --no-fund
  if errorlevel 1 (
    echo [ERROR] npm install fallo. Revisa el log.
    pause
    exit /b 1
  )
)

if not exist .env (
  echo Generando .env desde .env.example...
  copy /Y .env.example .env >nul
)

echo.
echo Servidor en http://localhost:3000
echo Usuario demo: agricultor / demo2026
echo Admin:        admin / admin2026
echo Pulsa Ctrl+C para detener.
echo.
node app.js

endlocal
