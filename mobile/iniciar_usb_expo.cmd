@echo off
setlocal
cd /d "%~dp0"

echo ============================================
echo  Expo por USB (Android) + API local
echo ============================================

set "ADB=%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe"
if not exist "%ADB%" (
  echo [ERROR] No se encontro adb en: %ADB%
  pause
  exit /b 1
)

echo [1/3] adb reverse 8081 (Expo Metro)...
"%ADB%" reverse tcp:8081 tcp:8081

echo [2/3] adb reverse 8000 (Backend API)...
"%ADB%" reverse tcp:8000 tcp:8000

echo [3/3] Iniciando Expo...
set EXPO_PUBLIC_API_BASE_URL=http://127.0.0.1:8000
call "C:\Program Files\nodejs\npm.cmd" run start
