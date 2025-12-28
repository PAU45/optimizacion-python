@echo off
REM ================================================
REM MENU PRINCIPAL - OPTIMIZADOR DE PC PARA JUEGOS
REM ================================================

:menu
cls
echo.
echo ================================================
echo   OPTIMIZADOR DE PC PARA VIDEOJUEGOS v1.0
echo   i3 4ta Gen + 8GB RAM + Grafica Integrada
echo ================================================
echo.
echo MENU PRINCIPAL:
echo.
echo   1. Ejecutar optimizacion completa (RECOMENDADO)
echo   2. Abrir configurador de juegos
echo   3. Optimizar para Left 4 Dead 2
echo   4. Instalar AUTOEXEC.CFG en L4D2 (AUTOMATICO)
echo   5. Abrir monitor de rendimiento
echo   6. Ver guia de Left 4 Dead 2
echo   7. Optimizar Minecraft (JVM y guia)
echo   8. Abrir carpeta del optimizador
echo   9. Salir
echo.
set /p opcion="Selecciona una opcion (1-9): "

if "%opcion%"=="1" goto optimizar
if "%opcion%"=="2" goto configurador
if "%opcion%"=="3" goto left4dead2
if "%opcion%"=="4" goto instalar_autoexec
if "%opcion%"=="5" goto monitor
if "%opcion%"=="6" goto guia_l4d2
if "%opcion%"=="7" goto minecraft
if "%opcion%"=="8" goto carpeta
if "%opcion%"=="9" goto salir

echo.
echo ERROR: Opcion invalida. Presiona cualquier tecla...
pause >nul
goto menu

:optimizar
cls
echo.
echo ========================================
echo EJECUTANDO OPTIMIZACION COMPLETA
echo ========================================
echo.
echo Este proceso:
echo - Cerrara programas innecesarios
echo - Limpiara archivos temporales
echo - Optimizara memoria y CPU
echo - Configurara Windows para juegos
echo.
echo IMPORTANTE: Se requieren permisos de ADMINISTRADOR
echo.
pause

python "%~dp0optimizador_pc_juegos.py"
goto menu

:configurador
cls
echo.
echo ========================================
echo CONFIGURADOR DE JUEGOS ESPECIFICOS
echo ========================================
echo.

python "%~dp0configurador_juegos.py"
goto menu

:monitor
cls
echo.
echo ========================================
echo MONITOR DE RENDIMIENTO EN TIEMPO REAL
echo ========================================
echo.

python "%~dp0monitor_rendimiento.py"
if errorlevel 1 (
	echo.
	echo Hubo un problema ejecutando el monitor.
	echo Asegurate de tener Python instalado y el paquete psutil.
	echo Para instalar psutil: pip install psutil
	echo Si usas Microsoft Store Python, intenta: py -m pip install psutil
	pause
)
goto menu

:left4dead2
cls
echo.
echo ========================================
echo OPTIMIZACION RAPIDA - LEFT 4 DEAD 2
echo ========================================
echo.

python "%~dp0optimizador_pc_juegos.py"
timeout /t 2 /nobreak >nul

call "%~dp0Optimizar_Left4Dead2.bat"
goto menu

:instalar_autoexec
cls
echo.
echo ========================================
echo INSTALAR AUTOEXEC.CFG EN LEFT 4 DEAD 2
echo ========================================
echo.

call "%~dp0Instalar_Autoexec.bat"
goto menu

:guia_l4d2
cls
echo.
echo Abriendo guia de Left 4 Dead 2...
echo.

start "" "%~dp0LEFT4DEAD2_GUIA.txt"

timeout /t 2 /nobreak >nul
goto menu

:minecraft
cls
echo.
echo ========================================
echo MINECRAFT - OPTIMIZACION Y JVM ARGS
echo ========================================
echo.

echo Abriendo guia y parametros recomendados...
start "" "%~dp0MINECRAFT_OPTIMIZACION.md"
start "" "%~dp0minecraft_jvm_args.txt"
start "" "%~dp0Optimizar_Minecraft.bat"

timeout /t 2 /nobreak >nul
goto menu

:guia
cls
echo.
echo Abriendo guia de optimizacion...
echo.

REM Intenta abrir el archivo con el programa predeterminado
start "" "%~dp0GUIA_OPTIMIZACION.md"

timeout /t 3 /nobreak >nul
goto menu

:carpeta
REM Abre la carpeta actual en explorador
explorer "%~dp0"
goto menu

:salir
cls
echo.
echo ========================================
echo  GRACIAS POR USAR EL OPTIMIZADOR
echo ========================================
echo.
echo Recuerda:
echo - Ejecuta optimizacion cada semana
echo - Cierra navegadores antes de jugar
echo - Monitorea temperatura
echo.
echo Para mejor rendimiento:
echo - Considera agregar SSD
echo - Upgrade a 16GB RAM
echo.
pause
exit /b 0
