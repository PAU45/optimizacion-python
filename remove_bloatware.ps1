# Script para eliminar apps preinstaladas (bloatware) en Windows 11
# Ejecutar como Administrador

Write-Host "=== ELIMINANDO BLOATWARE DE WINDOWS 11 ===" -ForegroundColor Cyan

# Lista de apps a eliminar (puedes agregar más si lo deseas)
$apps = @(
    "Microsoft.XboxApp",
    "Microsoft.XboxGameOverlay",
    "Microsoft.XboxGamingOverlay",
    "Microsoft.XboxIdentityProvider",
    "Microsoft.XboxSpeechToTextOverlay",
    "Microsoft.GetHelp",
    "Microsoft.Getstarted",
    "Microsoft.Microsoft3DViewer",
    "Microsoft.MicrosoftOfficeHub",
    "Microsoft.MicrosoftSolitaireCollection",
    "Microsoft.MicrosoftStickyNotes",
    "Microsoft.MixedReality.Portal",
    "Microsoft.OneConnect",
    "Microsoft.People",
    "Microsoft.SkypeApp",
    "Microsoft.WindowsAlarms",
    "Microsoft.WindowsCamera",
    "microsoft.windowscommunicationsapps",
    "Microsoft.WindowsFeedbackHub",
    "Microsoft.WindowsMaps",
    "Microsoft.WindowsSoundRecorder",
    "Microsoft.ZuneMusic",
    "Microsoft.ZuneVideo",
    "Microsoft.YourPhone",
    "Microsoft.BingWeather",
    "Microsoft.MicrosoftEdge.Stable",
    "MicrosoftTeams",
    "Microsoft.OneDrive",
    "Microsoft.Cortana",
    "Microsoft.Todos",
    "Microsoft.News",
    "Microsoft.GamingApp",
    "Microsoft.PowerAutomateDesktop"
)

foreach ($app in $apps) {
    Write-Host "Eliminando $app..." -ForegroundColor Yellow
    Get-AppxPackage -Name $app -AllUsers | Remove-AppxPackage -ErrorAction SilentlyContinue
    Get-AppxProvisionedPackage -Online | Where-Object {$_.DisplayName -eq $app} | Remove-AppxProvisionedPackage -Online -ErrorAction SilentlyContinue
}

Write-Host "\n=== Bloatware eliminado. Reinicia tu PC para finalizar. ===" -ForegroundColor Green
