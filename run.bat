@echo off
REM Script de un clic para Windows: instala dependencias y genera el .docx
setlocal enabledelayedexpansion

cd /d "%~dp0"
echo ================================================
echo  Generador de anteproyecto - Universidad Continental
echo  Pachamarca, Huancavelica - 2026
echo ================================================
echo.

REM Verifica que Python este instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado o no esta en el PATH.
    echo Descargalo desde https://www.python.org/downloads/ y marca "Add to PATH".
    pause
    exit /b 1
)

echo [1/4] Verificando entorno virtual...
if not exist ".venv\Scripts\python.exe" (
    echo [1/4] Creando entorno virtual .venv ...
    python -m venv .venv
    if errorlevel 1 (
        echo [ERROR] No se pudo crear el entorno virtual.
        pause
        exit /b 1
    )
)

echo [2/4] Activando entorno virtual...
call ".venv\Scripts\activate.bat"

echo [3/4] Instalando dependencias...
python -m pip install --upgrade pip >nul
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] No se pudieron instalar las dependencias.
    pause
    exit /b 1
)

echo [4/4] Generando el documento .docx ...
python "docs\anteproyecto\generate_docx.py" --output "docs\anteproyecto\output\anteproyecto_completo.docx"
if errorlevel 1 (
    echo [ERROR] Fallo la generacion del documento.
    pause
    exit /b 1
)

echo.
echo ================================================
echo  [OK] Documento generado correctamente.
echo  Abrelo en: docs\anteproyecto\output\anteproyecto_completo.docx
echo ================================================
echo.
explorer "docs\anteproyecto\output"
pause
