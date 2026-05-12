param(
  [switch]$Reload = $true
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $PSScriptRoot
$venvPath = Join-Path $PSScriptRoot ".venv311"
$pythonExe = Join-Path $venvPath "Scripts\python.exe"

if (-not (Test-Path $pythonExe)) {
  Write-Host "Creando entorno Python 3.11 (.venv311)..." -ForegroundColor Cyan
  py -3.11 -m venv $venvPath
}

Write-Host "Instalando/verificando dependencias..." -ForegroundColor Cyan
& $pythonExe -m pip install -r (Join-Path $PSScriptRoot "requirements.txt")

$args = @("-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000")
if ($Reload) {
  $args += "--reload"
}

Write-Host "Iniciando backend en http://127.0.0.1:8000 ..." -ForegroundColor Green
& $pythonExe @args
