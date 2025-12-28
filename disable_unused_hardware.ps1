# Script para deshabilitar servicios y dispositivos innecesarios (sin cámara, sin sensores, sin biometría)
# Ejecutar como Administrador

Write-Host "=== OPTIMIZACIÓN: DESHABILITAR HARDWARE Y SERVICIOS INNECESARIOS ===" -ForegroundColor Cyan

# Servicios a deshabilitar si NO tienes cámara, sensores, biometría, etc.
$ServiciosDeshabilitar = @(
    "WbioSrvc",         # Servicio biométrico de Windows
    "camsvc",           # Servicio de cámara
    "SensorService",    # Servicio de sensores
    "lfsvc",            # Servicio de localización
    "TabletInputService", # Servicio de entrada de tablet
    "AJRouter",         # Servicio de enrutamiento AllJoyn
    "wisvc",            # Servicio de Windows Insider
    "upnphost",         # UPnP Device Host
    "GraphicsPerfSvc",  # Servicio de rendimiento de gráficos
    "RetailDemo"        # Modo de demostración comercial
)

foreach ($service in $ServiciosDeshabilitar) {
    try {
        $svc = Get-Service -Name $service -ErrorAction SilentlyContinue
        if ($svc) {
            Write-Host "Deteniendo $service..." -ForegroundColor Yellow
            Stop-Service -Name $service -Force -ErrorAction SilentlyContinue
            Write-Host "Deshabilitando $service..." -ForegroundColor Yellow
            Set-Service -Name $service -StartupType Disabled -ErrorAction SilentlyContinue
            Write-Host "✓ $service deshabilitado" -ForegroundColor Green
        } else {
            Write-Host "- $service no encontrado" -ForegroundColor Gray
        }
    } catch {
        Write-Host "✗ Error al deshabilitar $service : $_" -ForegroundColor Red
    }
}

Write-Host "\n=== Proceso completado ===" -ForegroundColor Cyan
Write-Host "Se recomienda reiniciar el equipo para aplicar los cambios." -ForegroundColor Yellow
