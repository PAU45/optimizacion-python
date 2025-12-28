# Script para eliminar servicios de Xbox de Windows
# Ejecutar como Administrador

Write-Host "=== Eliminando Servicios de Xbox ===" -ForegroundColor Cyan

# Lista de servicios de Xbox a eliminar
$XboxServices = @(
    "XboxNetApiSvc",      # Xbox Live Networking Service
    "XboxGipSvc",         # Xbox Accessory Management Service
    "xbgm"                # Xbox Game Monitoring
)

# Detener y desabilitar servicios
foreach ($service in $XboxServices) {
    try {
        $svc = Get-Service -Name $service -ErrorAction SilentlyContinue
        if ($svc) {
            Write-Host "Deteniendo $service..." -ForegroundColor Yellow
            Stop-Service -Name $service -Force -ErrorAction SilentlyContinue
            
            Write-Host "Deshabilitando $service..." -ForegroundColor Yellow
            Set-Service -Name $service -StartupType Disabled -ErrorAction SilentlyContinue
            
            Write-Host "✓ $service eliminado" -ForegroundColor Green
        } else {
            Write-Host "- $service no encontrado" -ForegroundColor Gray
        }
    } catch {
        Write-Host "✗ Error al eliminar $service : $_" -ForegroundColor Red
    }
}

Write-Host "`n=== Proceso completado ===" -ForegroundColor Cyan
Write-Host "Se recomienda reiniciar el equipo para aplicar los cambios." -ForegroundColor Yellow
