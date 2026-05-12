@echo off
setlocal
cd /d "%~dp0"

echo ============================================
echo  Agro Pachamarca - Inicio completo (local)
echo ============================================

if not exist "backend\.venv311\Scripts\python.exe" goto :recreate_venv

rem Si el venv fue copiado de otra PC, python.exe puede apuntar a una ruta inexistente.
"backend\.venv311\Scripts\python.exe" --version >nul 2>&1
if errorlevel 1 goto :recreate_venv
goto :venv_ready

:recreate_venv
echo [backend] Recreando entorno Python local...
if exist "backend\.venv311" rmdir /s /q "backend\.venv311"
set "PY_CMD="

py -3.11 --version >nul 2>&1
if not errorlevel 1 set "PY_CMD=py -3.11"

if not defined PY_CMD (
  py -3 --version >nul 2>&1
  if not errorlevel 1 set "PY_CMD=py -3"
)

if not defined PY_CMD (
  py --version >nul 2>&1
  if not errorlevel 1 set "PY_CMD=py"
)

if not defined PY_CMD (
  python --version >nul 2>&1
  if not errorlevel 1 set "PY_CMD=python"
)

if not defined PY_CMD (
  echo [ERROR] No se encontro Python. Instala Python 3.x y marca "Add to PATH".
  pause
  exit /b 1
)

echo [backend] Usando: %PY_CMD%
%PY_CMD% -m venv "backend\.venv311"
if errorlevel 1 (
  echo [ERROR] No se pudo crear .venv311 con %PY_CMD%.
  pause
  exit /b 1
)

:venv_ready

echo [backend] Instalando/verificando dependencias...
"backend\.venv311\Scripts\python.exe" -m pip install -r "backend\requirements.txt"
if errorlevel 1 (
  echo [ERROR] Fallo instalacion backend.
  pause
  exit /b 1
)

echo [mobile] Instalando/verificando dependencias npm...
cd /d "%~dp0mobile"
if not exist "node_modules" (
  call "C:\Program Files\nodejs\npm.cmd" install
  if errorlevel 1 (
    echo [ERROR] Fallo npm install.
    pause
    exit /b 1
  )
)

echo [run] Abriendo backend en nueva ventana...
start "Agro Backend" cmd /k "cd /d %~dp0backend && set ADMIN_DASHBOARD_TOKEN=cambiar-en-produccion-pachamarca && .venv311\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

echo [run] Abriendo Expo en nueva ventana (LAN + API Render)...
start "Agro Mobile Expo" cmd /k "cd /d %~dp0mobile && set EXPO_PUBLIC_API_BASE_URL=https://agro-pachamarca-api.onrender.com && C:\Program Files\nodejs\npm.cmd run start -- --lan"

echo.
echo Listo. Espera que levanten ambas ventanas.
echo Backend: http://127.0.0.1:8000/docs
echo Admin:   http://127.0.0.1:8000/admin/panel?token=cambiar-en-produccion-pachamarca
echo.
pause
