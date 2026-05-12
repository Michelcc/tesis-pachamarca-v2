#requires -Version 5.1
<#
.SYNOPSIS
    Genera el anteproyecto de tesis en formato Word usando python-docx.

.DESCRIPTION
    Crea un entorno virtual de Python, instala dependencias y ejecuta el
    script generate_docx.py. Adecuado para Windows + PowerShell.

.EXAMPLE
    PS> .\setup.ps1
#>
[CmdletBinding()]
param(
    [string]$Output = "docs\anteproyecto\output\anteproyecto_completo.docx"
)

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  Generador de anteproyecto - Universidad Continental" -ForegroundColor Cyan
Write-Host "  Pachamarca, Huancavelica - 2026" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "[ERROR] Python no esta instalado." -ForegroundColor Red
    Write-Host "Descarga desde https://www.python.org/downloads/ marcando 'Add to PATH'." -ForegroundColor Yellow
    exit 1
}

$pythonVersion = python --version
Write-Host "[OK] $pythonVersion detectado" -ForegroundColor Green

if (-not (Test-Path ".venv\Scripts\Activate.ps1")) {
    Write-Host "[1/4] Creando entorno virtual .venv ..." -ForegroundColor Cyan
    python -m venv .venv
}

Write-Host "[2/4] Activando entorno virtual..." -ForegroundColor Cyan
& .\.venv\Scripts\Activate.ps1

Write-Host "[3/4] Instalando dependencias..." -ForegroundColor Cyan
python -m pip install --upgrade pip --quiet
python -m pip install -r requirements.txt

Write-Host "[4/4] Generando documento $Output ..." -ForegroundColor Cyan
python docs\anteproyecto\generate_docx.py --output $Output

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host " [OK] Documento generado correctamente." -ForegroundColor Green
Write-Host " Ruta: $Output" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green

Start-Process explorer (Split-Path -Parent $Output)
