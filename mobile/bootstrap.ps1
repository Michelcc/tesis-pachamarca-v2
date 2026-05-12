# Genera carpetas nativas (android/, ios/, ...) sin borrar lib/ ni pubspec.yaml.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Get-Command flutter -ErrorAction SilentlyContinue)) {
    Write-Host "Instala Flutter stable y anadelo al PATH: https://docs.flutter.dev/get-started/install/windows" -ForegroundColor Red
    exit 1
}
flutter create . --project-name agro_pachamarca --org pe.edu.continental
flutter pub get
Write-Host "Listo. Ejecuta: flutter run" -ForegroundColor Green
