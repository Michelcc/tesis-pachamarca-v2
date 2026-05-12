@echo off
setlocal
cd /d "%~dp0"

echo ============================================
echo  Expo Go (modo LAN + API Render)
echo ============================================
echo.
echo Requiere celular y PC en la misma red Wi-Fi.
echo API por defecto: https://agro-pachamarca-api.onrender.com
echo.

if not exist "node_modules" (
  echo [1/2] Instalando dependencias npm...
  call "C:\Program Files\nodejs\npm.cmd" install
  if errorlevel 1 (
    echo [ERROR] Fallo npm install.
    pause
    exit /b 1
  )
)

echo [2/2] Iniciando Expo en LAN...
set EXPO_PUBLIC_API_BASE_URL=https://agro-pachamarca-api.onrender.com
call "C:\Program Files\nodejs\npm.cmd" run start -- --lan
