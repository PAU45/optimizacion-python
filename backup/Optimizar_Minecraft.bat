@echo off
REM ================================================
REM OPTIMIZAR MINECRAFT (Java Edition) - Sesión actual
REM Establece opciones Java para esta ventana y abre el Launcher
REM ================================================

setlocal

REM Memoria recomendada para 8GB RAM
set _JAVA_OPTIONS=-Xms2G -Xmx4G -XX:+UseG1GC -XX:MaxGCPauseMillis=100 -XX:+UseStringDeduplication -XX:+UnlockExperimentalVMOptions -XX:+ParallelRefProcEnabled -XX:+AlwaysPreTouch

echo.
echo ================================================
echo  Iniciando Minecraft con opciones optimizadas
echo  _JAVA_OPTIONS=%_JAVA_OPTIONS%
echo ================================================
echo.

REM Intentar abrir el Minecraft Launcher
REM Ruta común (Microsoft Store/Win32):
start "" "C:\Program Files\Minecraft Launcher\MinecraftLauncher.exe"
start "" "%LOCALAPPDATA%\Programs\Minecraft Launcher\MinecraftLauncher.exe"

REM Recordatorio útil
echo Si el Launcher ya esta abierto, cierra y vuelve a abrir desde esta ventana.
echo Coloca las JVM Args en Instalaciones > Editar > Mas opciones.
echo Consulta: MINECRAFT_OPTIMIZACION.md y minecraft_jvm_args.txt

echo.
pause
