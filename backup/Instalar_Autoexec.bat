@echo off
REM ================================================
REM INSTALADOR AUTOMÁTICO DE AUTOEXEC.CFG
REM Copia automáticamente el archivo a L4D2
REM ================================================

setlocal enabledelayedexpansion

cls
echo.
echo ================================================
echo  INSTALADOR AUTOEXEC.CFG - LEFT 4 DEAD 2
echo ================================================
echo.
echo Este programa instalara automaticamente la
echo configuracion optimizada en tu L4D2
echo.
pause

REM Buscar instalación de Steam
echo.
echo [1/4] Buscando instalación de Left 4 Dead 2...
echo.

REM Rutas comunes de Steam
set "L4D2_PATH=C:\Program Files (x86)\Steam\steamapps\common\Left 4 Dead 2"
set "L4D2_PATH_ALT=C:\Program Files\Steam\steamapps\common\Left 4 Dead 2"
set "CFG_PATH=!L4D2_PATH!\left4dead2\cfg"
set "CFG_PATH_ALT=!L4D2_PATH_ALT!\left4dead2\cfg"

REM Verificar si existe la carpeta
if exist "!CFG_PATH!" (
    echo ✓ Encontrada instalación en ruta predeterminada
    set "TARGET_PATH=!CFG_PATH!"
) else (
    if exist "!CFG_PATH_ALT!" (
        echo ✓ Encontrada instalación en ruta alternativa
        set "TARGET_PATH=!CFG_PATH_ALT!"
    ) else (
        REM Intentar crear carpeta cfg si base existe
        if exist "!L4D2_PATH!\left4dead2" (
            mkdir "!L4D2_PATH!\left4dead2\cfg" >nul 2>&1
            if exist "!L4D2_PATH!\left4dead2\cfg" (
                set "TARGET_PATH=!L4D2_PATH!\left4dead2\cfg"
                echo ✓ Carpeta cfg creada en ruta predeterminada
            )
        ) else (
            if exist "!L4D2_PATH_ALT!\left4dead2" (
                mkdir "!L4D2_PATH_ALT!\left4dead2\cfg" >nul 2>&1
                if exist "!L4D2_PATH_ALT!\left4dead2\cfg" (
                    set "TARGET_PATH=!L4D2_PATH_ALT!\left4dead2\cfg"
                    echo ✓ Carpeta cfg creada en ruta alternativa
                )
            )
        )

        if not defined TARGET_PATH (
            echo.
            echo No se detecto automaticamente la ruta. Puedes ingresar tu ruta.
            set /p CUSTOM_PATH="Escribe la ruta completa a left4dead2\\cfg y presiona ENTER: "
            if exist "%CUSTOM_PATH%" (
                set "TARGET_PATH=%CUSTOM_PATH%"
            ) else (
                echo.
                echo ERROR: Ruta invalida.
                echo.
                echo Soluciones:
                echo 1. Instala L4D2 en Steam
                echo 2. Verifica la ruta: C:\Program Files (x86)\Steam\steamapps\common\Left 4 Dead 2\left4dead2\cfg\
                echo 3. Copia manualmente: %~dp0autoexec.cfg -> TU_RUTA\left4dead2\cfg\
                echo.
                pause
                exit /b 1
            )
        )
    )
)

echo.
echo [2/4] Copiando autoexec.cfg...
echo.

REM Copiar el archivo (sobrescribir)
copy /Y "%~dp0autoexec.cfg" "!TARGET_PATH!\autoexec.cfg" >nul 2>&1

if errorlevel 1 (
    echo ERROR: No se pudo copiar el archivo
    echo.
    echo Posible solución:
    echo 1. Cierra Steam completamente
    echo 2. Cierra Left 4 Dead 2
    echo 3. Intenta de nuevo
    echo.
    pause
    exit /b 1
)

echo ✓ Archivo copiado exitosamente
echo.

REM Verificar que se copió correctamente
echo [3/4] Verificando instalación...
echo.

if exist "!TARGET_PATH!\autoexec.cfg" (
    echo ✓ autoexec.cfg verificado en:
    echo   !TARGET_PATH!\autoexec.cfg
) else (
    echo ERROR: El archivo no se copió correctamente
    echo.
    pause
    exit /b 1
)

echo.
echo [4/4] Completado exitosamente
echo.
echo ================================================
echo  INSTALACION EXITOSA
echo ================================================
echo.
echo PROXIMOS PASOS:
echo.
echo 1. Abre Steam
echo 2. Inicia Left 4 Dead 2
echo 3. El archivo se ejecutará automáticamente
echo.
echo VERIFICAR QUE FUNCIONÓ:
echo 1. En el juego, presiona ` (backtick)
echo 2. Escribe: fps_max
echo 3. Debería mostrar: fps_max = "0"
echo.
echo Si ves eso, ¡está todo correcto!
echo.
echo Sugerencia: usa F6/F7/F8 para cambiar lerp rapido (ver consola)
echo.
echo ================================================
echo.
pause
