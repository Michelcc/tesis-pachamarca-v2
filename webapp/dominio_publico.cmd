@echo off
setlocal enableextensions
cd /d "%~dp0"

echo === Agro Pachamarca - Dominio publico (HTTPS gratis via SSH) ===
echo.

where node >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Node.js no esta instalado.
  echo         Descargalo desde https://nodejs.org/ ^(version LTS^)
  pause
  exit /b 1
)

where ssh >nul 2>nul
if errorlevel 1 (
  echo [ERROR] OpenSSH no esta instalado.
  echo         En Windows 10/11 ve a:
  echo         Configuracion ^> Aplicaciones ^> Caracteristicas opcionales ^> Cliente OpenSSH
  pause
  exit /b 1
)

set "NPM_CMD=%ProgramFiles%\nodejs\npm.cmd"
if not exist "%NPM_CMD%" set "NPM_CMD=npm.cmd"

if not exist node_modules (
  echo Instalando dependencias por primera vez ^(npm install^)...
  call "%NPM_CMD%" install --no-audit --no-fund
  if errorlevel 1 (
    echo [ERROR] npm install fallo.
    pause
    exit /b 1
  )
)

if not exist .env (
  copy /Y .env.example .env >nul
)

echo Arrancando webapp en http://localhost:3000 ...
start "Agro Pachamarca - Webapp local" cmd /c "node app.js"

echo Esperando 6 segundos para que el servidor levante...
timeout /t 6 /nobreak >nul

echo.
echo Levantando tunel publico HTTPS via localhost.run (SSH)...
echo.
echo La URL publica aparecera abajo y sera del tipo:
echo     https://XXXXXXXXXXXX.lhr.life
echo.
echo No requiere "tunnel password" ni signup. Comparte esa URL con quien
echo quieras. Pulsa Ctrl+C aqui para cerrar el tunel publico.
echo.

ssh -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=30 -R 80:localhost:3000 nokey@localhost.run

endlocal
