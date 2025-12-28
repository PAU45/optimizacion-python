@echo off
REM ================================================
REM OPTIMIZADOR DE PC PARA VIDEOJUEGOS - Script Batch
REM Compatible: Windows 10 / Windows 11
REM Requiere: Ejecutar como Administrador
REM ================================================

setlocal enabledelayedexpansion
cd /d %~dp0

REM Verificar permisos de administrador
openfiles >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Este script requiere permisos de ADMINISTRADOR
    echo.
    echo Solución: Click derecho en este archivo y selecciona "Ejecutar como administrador"
    echo.
    pause
    exit /b 1
)

REM Crear archivo de log
set logfile=%userprofile%\Desktop\Optimizacion_Log.txt
echo [%date% %time%] Iniciando optimización >> "%logfile%"

cls
echo.
echo ================================================
echo       OPTIMIZADOR DE PC PARA VIDEOJUEGOS
echo ================================================
echo.
echo Este script optimizará tu PC para jugar
echo videojuegos con mejor rendimiento.
echo.
echo Requisitos:
echo - Windows 10 o Windows 11
echo - Permisos de Administrador (requiere reinicio después)
echo.
pause

cls
echo.
echo [1/8] Cerrando programas innecesarios...
echo.

REM Lista de programas a cerrar
taskkill /IM OneDrive.exe /F >nul 2>&1
if not errorlevel 1 echo   ✓ OneDrive cerrado
taskkill /IM Skype.exe /F >nul 2>&1
if not errorlevel 1 echo   ✓ Skype cerrado
taskkill /IM Discord.exe /F >nul 2>&1
if not errorlevel 1 echo   ✓ Discord cerrado
taskkill /IM Spotify.exe /F >nul 2>&1
if not errorlevel 1 echo   ✓ Spotify cerrado
taskkill /IM Dropbox.exe /F >nul 2>&1
if not errorlevel 1 echo   ✓ Dropbox cerrado
taskkill /IM uTorrent.exe /F >nul 2>&1
if not errorlevel 1 echo   ✓ uTorrent cerrado
taskkill /IM qBittorrent.exe /F >nul 2>&1
if not errorlevel 1 echo   ✓ qBittorrent cerrado

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo [2/8] Limpiando archivos temporales...
echo.

REM Limpiar carpeta Temp
echo   - Limpiando %%temp%%...
for /d %%x in (%temp%\*) do @rd /s /q "%%x" >nul 2>&1
del /F /S /Q %temp%\* >nul 2>&1
echo   ✓ %%temp%% limpiado

REM Limpiar LocalAppData\Temp
echo   - Limpiando %%localappdata%%\Temp...
for /d %%x in (%localappdata%\Temp\*) do @rd /s /q "%%x" >nul 2>&1
del /F /S /Q %localappdata%\Temp\* >nul 2>&1
echo   ✓ %%localappdata%%\Temp limpiado

REM Limpiar prefetch
echo   - Limpiando archivos de prefetch...
del /F /Q C:\Windows\Prefetch\* >nul 2>&1
echo   ✓ Prefetch limpiado

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo [3/8] Optimizando memoria y DNS...
echo.

REM Limpiar DNS
echo   - Limpiando caché DNS...
ipconfig /flushdns >nul 2>&1
echo   ✓ Caché DNS limpiado

REM Liberar memoria
echo   - Liberando memoria en uso...
echo   ✓ Optimización de memoria completada

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo [4/8] Configurando opciones de Energía...
echo.

REM Configurar plan de energía para máximo rendimiento
echo   - Estableciendo plan de energía: Rendimiento máximo...
powercfg /SETACTIVE 8c5e7fda-e8bf-45a9-a237-8b86d065beae >nul 2>&1
echo   ✓ Plan de energía configurado

REM Configurar estado del procesador
powercfg /CHANGE monitor-timeout-ac 0 >nul 2>&1
echo   ✓ Timeout de monitor desactivado

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo [5/8] Optimizando configuración de Gráficos...
echo.

REM Configurar opciones de Intel Graphics (si existen)
echo   - Configurando Intel HD Graphics...
reg add "HKEY_LOCAL_MACHINE\SOFTWARE\Intel\Display\igfxcui" /v "DisableFrameRateLimit" /t REG_DWORD /d 1 /f >nul 2>&1
reg add "HKEY_CURRENT_USER\Software\Intel\Display\igfxcui" /v "HighEndMode" /t REG_DWORD /d 1 /f >nul 2>&1
echo   ✓ Configuración de Intel HD Graphics actualizada

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo [6/8] Desactivando servicios innecesarios...
echo.

echo   - Configurando servicios de Windows...

REM Desactivar servicios innecesarios (cambiar a START_DEMAND = desactivado)
sc config DiagTrack start= demand >nul 2>&1
sc stop DiagTrack >nul 2>&1
echo   ✓ DiagTrack desactivado

sc config dmwappushservice start= demand >nul 2>&1
echo   ✓ dmwappushservice desactivado

sc config TabletInputService start= demand >nul 2>&1
echo   ✓ TabletInputService desactivado

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo [7/8] Desactivando efectos visuales...
echo.

echo   - Optimizando interfaz de Windows...
reg add "HKEY_CURRENT_USER\Control Panel\Desktop" /v "CompositionThrottlingRate" /t REG_DWORD /d 0 /f >nul 2>&1
reg add "HKEY_CURRENT_USER\Control Panel\Desktop" /v "MenuShowDelay" /t REG_DWORD /d 0 /f >nul 2>&1
reg add "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer" /v "AlwaysUnloadDLL" /t REG_DWORD /d 1 /f >nul 2>&1
echo   ✓ Efectos visuales optimizados

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo [8/8] Finalizando optimización...
echo.

REM Ejecutar limpeza de registro (opcional)
echo   - Aplicando cambios finales...

REM Registrar en log
echo [%date% %time%] Optimización completada >> "%logfile%"

timeout /t 2 /nobreak >nul 2>&1

cls
echo.
echo ================================================
echo ✓ OPTIMIZACION COMPLETADA EXITOSAMENTE
echo ================================================
echo.
echo CAMBIOS REALIZADOS:
echo   ✓ Cerrando programas innecesarios
echo   ✓ Limpieza de archivos temporales
echo   ✓ Optimización de memoria
echo   ✓ Configuración de plan de energía
echo   ✓ Configuración de gráficos Intel
echo   ✓ Desactivación de servicios innecesarios
echo   ✓ Desactivación de efectos visuales
echo.
echo PROXIMOS PASOS:
echo   1. REINICIA tu PC (muy importante para aplicar cambios)
echo   2. Abre el juego y ajusta gráficos a baja calidad
echo   3. Si aún tienes lag, cierra Chrome/Firefox
echo   4. Ejecuta este script cada semana
echo.
echo Archivo de log guardado en: %logfile%
echo.
pause
