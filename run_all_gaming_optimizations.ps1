# Script maestro para ejecutar todas las optimizaciones de Windows 11 para gaming
# Ejecutar como Administrador

Write-Host "=== INICIANDO OPTIMIZACIÓN COMPLETA PARA GAMING ===" -ForegroundColor Cyan

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Definition

$scripts = @(
    "service_analyzer.ps1",
    "disable_unused_hardware.ps1",
    "remove_xbox_services.ps1",
    "win11_gaming_visual_power.ps1",
    "remove_bloatware.ps1",
    "network_gaming_optimization.ps1",
    "registry_gaming_tweaks.ps1",
    "disable_scheduled_tasks.ps1"
)

foreach ($script in $scripts) {
    $fullPath = Join-Path $scriptPath $script
    if (Test-Path $fullPath) {
        Write-Host "\n--- Ejecutando $script ---" -ForegroundColor Yellow
        try {
            & $fullPath
        } catch {
            Write-Host "✗ Error ejecutando $script : $_" -ForegroundColor Red
        }
    } else {
        Write-Host "No se encontró $script, saltando..." -ForegroundColor Gray
    }
}

Write-Host "\n=== OPTIMIZACIÓN COMPLETA FINALIZADA ===" -ForegroundColor Green
Write-Host "Reinicia tu PC para aplicar todos los cambios." -ForegroundColor Yellow
