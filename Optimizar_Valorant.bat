@echo off
setlocal
REM Ejecuta optimización para Valorant

set SCRIPT=%~dp0valorant_optimizer.py

where python >nul 2>nul
if errorlevel 1 (
  echo No se encontró Python en el PATH.
  echo Instala Python o ejecuta: py %SCRIPT%
  goto :EOF
)

REM Intentar ejecutar como admin para que los cambios se apliquen correctamente
whoami /groups | find "S-1-5-32-544" >nul
if errorlevel 1 (
  echo Se recomienda ejecutar como Administrador.
)

python "%SCRIPT%"

echo.
echo Optimización de Valorant completada. Revisa los mensajes anteriores.
pause
