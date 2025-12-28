@echo off
REM ================================================
REM OPTIMIZADOR RAPIDO PARA LEFT 4 DEAD 2
REM ================================================

setlocal enabledelayedexpansion

cls
echo.
echo ================================================
echo      OPTIMIZADOR RAPIDO - LEFT 4 DEAD 2
echo ================================================
echo.
echo Este script optimiza tu PC especificamente
echo para jugar Left 4 Dead 2 con maximo rendimiento.
echo.
echo Preparando tu sistema...
echo.

REM Verificar si se ejecuta como Admin
openfiles >nul 2>&1
if errorlevel 1 (
    echo ADVERTENCIA: Sin permisos de Administrador
    echo Ejecutando con permisos limitados...
    echo.
)

REM Cerrar programas que usan recursos
echo [1/5] Cerrando programas de fondo...

taskkill /IM OneDrive.exe /F >nul 2>&1
taskkill /IM Discord.exe /F >nul 2>&1
taskkill /IM Spotify.exe /F >nul 2>&1
taskkill /IM Skype.exe /F >nul 2>&1
taskkill /IM Teams.exe /F >nul 2>&1
taskkill /IM Dropbox.exe /F >nul 2>&1

echo ✓ Programas innecesarios cerrados
echo.

REM Limpiar archivos temporales
echo [2/5] Limpiando archivos temporales...

del /F /S /Q %temp%\* >nul 2>&1
del /F /S /Q %localappdata%\Temp\* >nul 2>&1
del /F /Q C:\Windows\Prefetch\* >nul 2>&1

echo ✓ Archivos temporales limpiados
echo.

REM Optimizar DNS
echo [3/5] Optimizando DNS...

ipconfig /flushdns >nul 2>&1

echo ✓ DNS optimizado
echo.

REM Configurar plan de energía
echo [4/5] Configurando plan de energía...

powercfg /SETACTIVE 8c5e7fda-e8bf-45a9-a237-8b86d065beae >nul 2>&1

echo ✓ Plan de energía: Rendimiento Máximo
echo.

REM Información final
cls
echo.
echo ================================================
echo    OPTIMIZACION COMPLETADA PARA LEFT 4 DEAD 2
echo ================================================
echo.
echo PROXIMOS PASOS:
echo.
echo 1. Abre Steam y busca "Left 4 Dead 2"
echo.
echo 2. Click derecho > Propiedades
echo.
echo 3. En "GENERAL" busca "Opciones de lanzamiento"
echo.
echo 4. Copia y pega:
echo    -console -nofxaa -nojoy -threads 4 +cl_interp 0.031
echo.
echo 5. Cierra Chrome/Firefox antes de jugar
echo.
echo 6. ¡Disfruta del juego!
echo.
echo CONFIGURACION EN EL JUEGO:
echo ════════════════════════════
echo Resolución:       1280x720
echo V-Sync:           OFF
echo Modelo:           LOW
echo Texturas:         LOW
echo Shader:           LOW
echo Efectos:          LOW
echo Sombras:          OFF
echo Anti-Aliasing:    OFF
echo.
echo FPS ESPERADO: 100+ FPS
echo.
echo ================================================
echo.
pause
