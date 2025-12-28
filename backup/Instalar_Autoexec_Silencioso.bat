@echo off
REM Instalacion silenciosa de autoexec.cfg a la ruta fija de L4D2
REM Requiere permisos de Administrador para escribir en Program Files (x86)

setlocal
set TARGET="C:\Program Files (x86)\Steam\steamapps\common\Left 4 Dead 2\left4dead2\cfg"
set SRC="%~dp0autoexec.cfg"

if not exist %TARGET% (
  mkdir %TARGET% >nul 2>&1
)

copy /Y %SRC% %TARGET%\autoexec.cfg >nul 2>&1
if errorlevel 1 (
  echo ERROR: No se pudo copiar el archivo.
  echo Causa probable: falta de permisos de administrador.
  echo Solucion: Ejecuta este .bat como Administrador (clic derecho > Ejecutar como administrador).
  echo Ruta destino: %TARGET%
  pause
  exit /b 1
)

echo ✓ autoexec.cfg instalado en: %TARGET%\autoexec.cfg

echo Sugerencia: dentro del juego usa F6/F7/F8 para cambiar el lerp.

echo Listo.
exit /b 0
