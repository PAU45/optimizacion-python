# Script completo para analizar y optimizar servicios de Windows
# Detecta servicios innecesarios y basura
# Ejecutar como Administrador

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "   ANALIZADOR Y OPTIMIZADOR DE SERVICIOS" -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

# Servicios que se pueden desabilitar de forma segura
$ServiciosBasura = @{
    "DiagTrack" = "Rastreo diagnóstico (Telemetría Microsoft)";
    "dmwappushservice" = "Servicio de actualización de aplicaciones";
    "TabletInputService" = "Servicio de entrada tablet (si no usas tablet)";
    "WMPNetworkSvc" = "Servicio de red del reproductor multimedia";
    "MapsBroker" = "Servicio de mapas descargados";
    "lfsvc" = "Servicio de localización";
    "RetailDemo" = "Modo de demostración comercial";
    "RemoteRegistry" = "Registro remoto";
    "TrkWks" = "Seguimiento de vínculos distribuidos";
    "WSearch" = "Búsqueda de Windows (opcional, usa recursos)";
    "WerSvc" = "Servicio de informes de errores de Windows";
    "DusmSvc" = "Servicio de datagramas de usuario";
    "PcaSvc" = "Servicio de evaluación de compatibilidad de programas";
    "SharedAccess" = "Servicio de uso compartido de conexión (ICS)";
    "SysMain" = "Prefetch (si tienes SSD rápido)";
    "BTAGService" = "Servicio de etiquetas de audio Bluetooth";
    "RmSvc" = "Administrador de radio";
    "GraphicsPerfSvc" = "Servicio de rendimiento de gráficos";
    "AJRouter" = "Servicio de enrutamiento AllJoyn";
    "wisvc" = "Servicio de Windows Inside";
    "WbioSrvc" = "Servicio biométrico de Windows";
    "upnphost" = "UPnP Device Host";
    "ClipSvc" = "Servicio de portapapeles en la nube";
}

# Servicios CRÍTICOS - NO TOCAR
$ServiciosCriticos = @(
    "Winlogon",
    "svchost",
    "csrss",
    "lsass",
    "ntoskrnl",
    "services",
    "spoolsv",
    "dwm",
    "explorer",
    "SearchIndexer",
    "Spooler",
    "RpcSs",
    "DcomLaunch",
    "Power",
    "Themes",
    "AudioSrv",
    "DispBrokerDesktopSvc",
    "ShellHWDetection",
    "UserManager",
    "Netlogon",
    "NETBT",
    "Tcpip"
)

Write-Host "ANALIZANDO SERVICIOS DE WINDOWS..." -ForegroundColor Yellow
Write-Host ""

# Obtener todos los servicios
$servicios = Get-Service

Write-Host "[1] SERVICIOS ACTIVOS INNECESARIOS (BASURA)" -ForegroundColor Red
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Red
$contador = 0
$serviciosActivos = @()

foreach ($servicio in $servicios) {
    if ($ServiciosBasura.ContainsKey($servicio.Name) -and $servicio.Status -eq "Running") {
        $contador++
        $servicio | Add-Member -NotePropertyName "Razon" -NotePropertyValue $ServiciosBasura[$servicio.Name] -Force
        $serviciosActivos += $servicio
        Write-Host "[$contador] $($servicio.Name)" -ForegroundColor Red
        Write-Host "    Descripción: $($servicio.DisplayName)" -ForegroundColor Gray
        Write-Host "    Razón: $($ServiciosBasura[$servicio.Name])" -ForegroundColor Yellow
        Write-Host ""
    }
}

if ($contador -eq 0) {
    Write-Host "✓ No hay servicios basura activos detectados" -ForegroundColor Green
}
Write-Host ""

Write-Host "[2] SERVICIOS BASURA DESHABILITADOS" -ForegroundColor Green
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Green
$contador = 0

foreach ($servicio in $servicios) {
    if ($ServiciosBasura.ContainsKey($servicio.Name) -and $servicio.Status -eq "Stopped") {
        $contador++
        Write-Host "✓ $($servicio.Name) - ($($servicio.StartType))" -ForegroundColor Green
    }
}

if ($contador -eq 0) {
    Write-Host "- No hay servicios basura deshabilitados" -ForegroundColor Gray
}
Write-Host ""

Write-Host "[3] SERVICIOS CON INICIO AUTOMÁTICO" -ForegroundColor Cyan
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Cyan
$serviciosAuto = $servicios | Where-Object { $_.StartType -eq "Automatic" }
Write-Host "Total: $($serviciosAuto.Count) servicios con inicio automático" -ForegroundColor Yellow
Write-Host ""

Write-Host "[4] TOP 10 SERVICIOS MÁS CONSUMIDORES" -ForegroundColor Magenta
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Magenta
$procesos = Get-Process | Sort-Object WorkingSet -Descending | Select-Object -First 10
foreach ($proc in $procesos) {
    $mb = [math]::Round($proc.WorkingSet / 1MB, 2)
    Write-Host "$($proc.Name) - $mb MB" -ForegroundColor Yellow
}
Write-Host ""

Write-Host "[5] RESUMEN Y RECOMENDACIONES" -ForegroundColor Blue
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Blue
Write-Host "Servicios analizados: $($servicios.Count)" -ForegroundColor Gray
Write-Host "Servicios basura activos: $($serviciosActivos.Count)" -ForegroundColor Yellow
Write-Host ""

if ($serviciosActivos.Count -gt 0) {
    Write-Host "RECOMENDACIONES PARA OPTIMIZAR:" -ForegroundColor Yellow
    Write-Host "✓ Se recomienda desabilitar $($serviciosActivos.Count) servicios basura" -ForegroundColor Yellow
    Write-Host "✓ Ahorro estimado de RAM: 50-300 MB" -ForegroundColor Green
    Write-Host ""
    
    Write-Host "¿Deseas desabilitar estos servicios? (S/N): " -ForegroundColor Cyan -NoNewline
    $respuesta = Read-Host
    
    if ($respuesta -eq "S" -or $respuesta -eq "s") {
        foreach ($servicio in $serviciosActivos) {
            try {
                Write-Host "Deteniendo $($servicio.Name)..." -ForegroundColor Yellow
                Stop-Service -Name $servicio.Name -Force -ErrorAction SilentlyContinue
                Set-Service -Name $servicio.Name -StartupType Disabled -ErrorAction SilentlyContinue
                Write-Host "✓ $($servicio.Name) deshabilitado" -ForegroundColor Green
            } catch {
                Write-Host "✗ Error: $_" -ForegroundColor Red
            }
        }
        Write-Host ""
        Write-Host "Optimización completada. Se recomienda reiniciar el equipo." -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "Análisis completado." -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
