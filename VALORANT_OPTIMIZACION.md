# Optimización de VALORANT (Segura)

Este documento resume ajustes seguros para mejorar rendimiento y latencia sin interferir con Riot Vanguard.

## Ajustes del sistema
- Modo de energía: Alto rendimiento o Ultimate Performance.
- Desactivar Xbox Game Bar y GameDVR para reducir capturas y overlays.
- Preferencia de GPU (Windows): High Performance para `VALORANT.exe` y `RiotClientServices.exe`.
- Limpieza de temporales: elimina archivos en `%TEMP%` y `C:\\Windows\\Temp` periódicamente.

## Panel de GPU
- NVIDIA: Modo de energía "Máximo rendimiento preferido", Low Latency Mode "On/Ultra", G-SYNC desactivado si no lo usas.
- AMD: Anti-Lag activado, Modo rendimiento, Chill desactivado, Radeon Super Resolution sólo si ayuda.

## Configuraciones del juego
- Resolución nativa, VSync off, FPS limit 240/144/120 según monitor.
- Gráficos: sombras y efectos en bajo; texturas medio si VRAM lo permite.
- Desactivar filtros de nitidez si causan latencia.

## Notas de seguridad
- Vanguard puede bloquear o causar problemas si se modifican servicios del sistema o drivers: evita tweaks agresivos.
- No desactives servicios críticos ni toques claves de kernel.

## Uso
1. Ejecuta `Optimizar_Valorant.bat` (preferible como Administrador).
2. Reinicia el PC si cambiaste el plan de energía.
3. Verifica que `VALORANT.exe` usa la GPU dedicada.

## Reversión
- Xbox Game Bar: establece `Enabled=1` y `AppCaptureEnabled=1` en el registro.
- Power plan: vuelve a "Equilibrado" con `powercfg /S` y el GUID correspondiente.
