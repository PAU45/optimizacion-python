# Script para deshabilitar tareas programadas innecesarias en Windows 11
# Ejecutar como Administrador

Write-Host "=== DESHABILITANDO TAREAS PROGRAMADAS INNECESARIAS ===" -ForegroundColor Cyan

# Lista de tareas a deshabilitar (telemetría, recopilación de datos, OneDrive, etc)
$tasks = @(
    "\Microsoft\Windows\Application Experience\Microsoft Compatibility Appraiser",
    "\Microsoft\Windows\Application Experience\ProgramDataUpdater",
    "\Microsoft\Windows\Autochk\Proxy",
    "\Microsoft\Windows\Customer Experience Improvement Program\Consolidator",
    "\Microsoft\Windows\Customer Experience Improvement Program\KernelCeipTask",
    "\Microsoft\Windows\Customer Experience Improvement Program\UsbCeip",
    "\Microsoft\Windows\DiskDiagnostic\Microsoft-Windows-DiskDiagnosticDataCollector",
    "\Microsoft\Windows\Maintenance\WinSAT",
    "\Microsoft\Windows\Maps\MapsUpdateTask",
    "\Microsoft\Windows\Power Efficiency Diagnostics\AnalyzeSystem",
    "\Microsoft\Windows\Windows Error Reporting\QueueReporting",
    "\Microsoft\Windows\WindowsUpdate\Automatic App Update",
    "\Microsoft\Windows\Feedback\Siuf\DmClient",
    "\Microsoft\Windows\Feedback\Siuf\DmClientOnScenarioDownload",
    "\Microsoft\Windows\Shell\FamilySafetyMonitor",
    "\Microsoft\Windows\Shell\FamilySafetyRefresh",
    "\Microsoft\Windows\Shell\FamilySafetyUpload",
    "\Microsoft\Windows\OneDrive\Standby-Task"
)

foreach ($task in $tasks) {
    try {
        Write-Host "Deshabilitando $task..." -ForegroundColor Yellow
        schtasks /Change /TN "$task" /Disable | Out-Null
    } catch {
        Write-Host "✗ Error al deshabilitar $task : $_" -ForegroundColor Red
    }
}

Write-Host "\n=== Tareas programadas innecesarias deshabilitadas. Reinicia tu PC para finalizar. ===" -ForegroundColor Green
