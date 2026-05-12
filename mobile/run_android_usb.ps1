param(
  [string]$DeviceId = ""
)

$ErrorActionPreference = "Stop"

$adb = Join-Path $env:LOCALAPPDATA "Android\Sdk\platform-tools\adb.exe"
if (-not (Test-Path $adb)) {
  throw "No se encontró adb en: $adb"
}

Write-Host "Configurando tunel USB (adb reverse)..." -ForegroundColor Cyan
if ($DeviceId -and $DeviceId.Trim().Length -gt 0) {
  & $adb -s $DeviceId reverse tcp:8000 tcp:8000
} else {
  & $adb reverse tcp:8000 tcp:8000
}

Write-Host "Ejecutando Flutter en Android (URL API local 127.0.0.1)..." -ForegroundColor Green
if ($DeviceId -and $DeviceId.Trim().Length -gt 0) {
  flutter run --no-pub -d $DeviceId
} else {
  flutter run --no-pub
}
