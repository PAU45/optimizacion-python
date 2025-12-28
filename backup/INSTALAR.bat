@echo off
REM ================================================
REM INSTALADOR - OPTIMIZADOR DE PC PARA JUEGOS
REM ================================================

setlocal enabledelayedexpansion

cls
echo.
echo ================================================
echo   INSTALADOR DEL OPTIMIZADOR DE PC
echo ================================================
echo.
echo Este programa verificara que todo este listo
echo para ejecutar las herramientas de optimizacion.
echo.
pause

cls
echo.
echo [1/4] Verificando Python...
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python NO esta instalado
    echo.
    echo Solución:
    echo 1. Ve a https://www.python.org/downloads/
    echo 2. Descarga la version mas reciente
    echo 3. Durante la instalacion MARCA "Add Python to PATH"
    echo 4. Ejecuta este instalador de nuevo
    echo.
    pause
    exit /b 1
)

python --version
echo ✓ Python encontrado
echo.
pause

cls
echo.
echo [2/4] Verificando psutil...
echo.

python -c "import psutil" >nul 2>&1
if errorlevel 1 (
    echo ERROR: psutil NO esta instalado
    echo.
    echo Instalando psutil...
    echo.
    
    pip install psutil
    
    if errorlevel 1 (
        echo.
        echo ERROR: No se pudo instalar psutil
        echo.
        echo Intenta manualmente abriendo PowerShell como Admin y ejecuta:
        echo   pip install psutil
        echo.
        pause
        exit /b 1
    )
)

python -c "import psutil; print('psutil version:', psutil.__version__)"
echo ✓ psutil verificado
echo.
pause

cls
echo.
echo [3/4] Verificando archivos...
echo.

set faltantes=0

if not exist "%~dp0optimizador_pc_juegos.py" (
    echo ✗ Falta: optimizador_pc_juegos.py
    set /a faltantes=faltantes+1
) else (
    echo ✓ optimizador_pc_juegos.py
)

if not exist "%~dp0configurador_juegos.py" (
    echo ✗ Falta: configurador_juegos.py
    set /a faltantes=faltantes+1
) else (
    echo ✓ configurador_juegos.py
)

if not exist "%~dp0monitor_rendimiento.py" (
    echo ✗ Falta: monitor_rendimiento.py
    set /a faltantes=faltantes+1
) else (
    echo ✓ monitor_rendimiento.py
)

if not exist "%~dp0Optimizar_PC_Juegos.bat" (
    echo ✗ Falta: Optimizar_PC_Juegos.bat
    set /a faltantes=faltantes+1
) else (
    echo ✓ Optimizar_PC_Juegos.bat
)

if !faltantes! gtr 0 (
    echo.
    echo ERROR: Faltan !faltantes! archivo(s)
    echo.
    echo Asegúrate de que todos los archivos estan en la carpeta:
    echo %~dp0
    echo.
    pause
    exit /b 1
)

echo.
echo ✓ Todos los archivos presentes
echo.
pause

cls
echo.
echo [4/4] Verificando permisos...
echo.

openfiles >nul 2>&1
if errorlevel 1 (
    echo ADVERTENCIA: No tienes permisos de Administrador
    echo.
    echo Para mejor funcionamiento:
    echo 1. Click derecho en CMD
    echo 2. Selecciona "Ejecutar como administrador"
    echo.
    pause
) else (
    echo ✓ Tienes permisos de Administrador
    echo.
)

cls
echo.
echo ================================================
echo    INSTALACION COMPLETADA EXITOSAMENTE
echo ================================================
echo.
echo PROXIMOS PASOS:
echo.
echo 1. Lee el archivo INICIO_RAPIDO.md
echo 2. Ejecuta MENU.bat
echo 3. Selecciona opcion 1 (Optimizacion completa)
echo.
echo IMPORTANTE:
echo - Ejecuta siempre como Administrador
echo - Reinicia PC despues de optimizar
echo - Cierra navegadores antes de jugar
echo.
echo Para preguntas, revisa GUIA_OPTIMIZACION.md
echo.
pause

REM Abre el archivo de inicio rapido
start "" "%~dp0INICIO_RAPIDO.md"

exit /b 0
