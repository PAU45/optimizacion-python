#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Optimizador de Windows 11 para Gaming
Ejecutar como Administrador
"""

import subprocess
import sys
import os
import ctypes
from pathlib import Path

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def is_admin():
    """Verifica si el script se ejecuta como administrador"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def clear_screen():
    """Limpia la pantalla"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Imprime el encabezado del menú"""
    clear_screen()
    print(f"{Colors.CYAN}{Colors.BOLD}")
    print("╔═══════════════════════════════════════════════════════════╗")
    print("║     OPTIMIZADOR DE WINDOWS 11 PARA GAMING                ║")
    print("║     Versión 1.0 - Ejecutar como Administrador            ║")
    print("╚═══════════════════════════════════════════════════════════╝")
    print(f"{Colors.RESET}\n")

def run_powershell_script(script_content, script_name):
    """Ejecuta un script de PowerShell"""
    print(f"\n{Colors.YELLOW}Ejecutando: {script_name}...{Colors.RESET}\n")
    
    try:
        # Crear archivo temporal con BOM UTF-8
        temp_file = Path(f"temp_{script_name.replace(' ', '_')}.ps1")
        temp_file.write_text(script_content, encoding='utf-8-sig')
        
        # Ejecutar el script con codificación correcta para Windows en español
        result = subprocess.run(
            ['powershell', '-ExecutionPolicy', 'Bypass', '-File', str(temp_file)],
            capture_output=True,
            text=True,
            encoding='cp850',  # Codificación de consola Windows español
            errors='replace'   # Reemplaza caracteres problemáticos
        )
        
        # Mostrar salida
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(f"{Colors.RED}{result.stderr}{Colors.RESET}")
        
        # Eliminar archivo temporal
        try:
            temp_file.unlink()
        except:
            pass
        
        print(f"\n{Colors.GREEN}✓ {script_name} completado{Colors.RESET}")
        return True
        
    except Exception as e:
        print(f"{Colors.RED}✗ Error al ejecutar {script_name}: {str(e)}{Colors.RESET}")
        return False

def optimizar_servicios():
    """Script 1: Analizar y optimizar servicios de Windows"""
    script = r'''
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "   ANALIZADOR Y OPTIMIZADOR DE SERVICIOS" -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

$ServiciosBasura = @{
    "DiagTrack" = "Rastreo diagnóstico (Telemetría Microsoft)";
    "dmwappushservice" = "Servicio de actualización de aplicaciones";
    "TabletInputService" = "Servicio de entrada tablet";
    "WMPNetworkSvc" = "Servicio de red del reproductor multimedia";
    "MapsBroker" = "Servicio de mapas descargados";
    "lfsvc" = "Servicio de localización";
    "RetailDemo" = "Modo de demostración comercial";
    "RemoteRegistry" = "Registro remoto";
    "TrkWks" = "Seguimiento de vínculos distribuidos";
    "WSearch" = "Búsqueda de Windows (opcional)";
    "WerSvc" = "Servicio de informes de errores";
    "DusmSvc" = "Servicio de datagramas de usuario";
    "PcaSvc" = "Servicio de evaluación de compatibilidad";
    "SharedAccess" = "Servicio de uso compartido de conexión";
    "SysMain" = "Prefetch (para SSD)";
    "BTAGService" = "Servicio de etiquetas de audio Bluetooth";
    "RmSvc" = "Administrador de radio";
    "GraphicsPerfSvc" = "Servicio de rendimiento de gráficos";
    "AJRouter" = "Servicio de enrutamiento AllJoyn";
    "wisvc" = "Servicio de Windows Insider";
    "WbioSrvc" = "Servicio biométrico de Windows";
    "upnphost" = "UPnP Device Host";
    "ClipSvc" = "Servicio de portapapeles en la nube";
}

Write-Host "ANALIZANDO SERVICIOS DE WINDOWS..." -ForegroundColor Yellow
Write-Host ""

$servicios = Get-Service
Write-Host "[1] SERVICIOS ACTIVOS INNECESARIOS" -ForegroundColor Red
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
    Write-Host "✓ No hay servicios innecesarios activos" -ForegroundColor Green
}
Write-Host ""

Write-Host "[2] SERVICIOS YA DESHABILITADOS" -ForegroundColor Green
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Green
$contador = 0

foreach ($servicio in $servicios) {
    if ($ServiciosBasura.ContainsKey($servicio.Name) -and $servicio.Status -eq "Stopped") {
        $contador++
        Write-Host "✓ $($servicio.Name) - ($($servicio.StartType))" -ForegroundColor Green
    }
}

if ($contador -eq 0) {
    Write-Host "- No hay servicios deshabilitados" -ForegroundColor Gray
}
Write-Host ""

Write-Host "[3] RESUMEN" -ForegroundColor Blue
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Blue
Write-Host "Servicios analizados: $($servicios.Count)" -ForegroundColor Gray
Write-Host "Servicios innecesarios activos: $($serviciosActivos.Count)" -ForegroundColor Yellow
Write-Host ""

if ($serviciosActivos.Count -gt 0) {
    Write-Host "¿Desabilitar estos servicios? (S/N): " -ForegroundColor Cyan -NoNewline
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
        Write-Host "Optimización completada." -ForegroundColor Green
    }
}
'''
    run_powershell_script(script, "Optimización de Servicios")

def optimizar_red():
    """Script 2: Optimizar red para gaming"""
    script = r'''
Write-Host "=== OPTIMIZACIÓN DE RED PARA GAMING ===" -ForegroundColor Cyan

Write-Host "Desactivando Nagle Algorithm..." -ForegroundColor Yellow
$adapters = Get-NetAdapter | Where-Object { $_.Status -eq 'Up' }
foreach ($adapter in $adapters) {
    $regPath = "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces\$($adapter.InterfaceGuid)"
    New-ItemProperty -Path $regPath -Name "TcpAckFrequency" -PropertyType DWord -Value 1 -Force -ErrorAction SilentlyContinue | Out-Null
    New-ItemProperty -Path $regPath -Name "TCPNoDelay" -PropertyType DWord -Value 1 -Force -ErrorAction SilentlyContinue | Out-Null
    Write-Host "✓ Optimizado adaptador: $($adapter.Name)" -ForegroundColor Green
}

Write-Host "Desactivando limitación QoS..." -ForegroundColor Yellow
New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\Psched" -Force -ErrorAction SilentlyContinue | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\Psched" -Name "NonBestEffortLimit" -Value 0 -Type DWord -Force -ErrorAction SilentlyContinue
Write-Host "✓ QoS optimizado" -ForegroundColor Green

Write-Host "Configurando parámetros TCP..." -ForegroundColor Yellow
netsh int tcp set global autotuninglevel=normal
netsh int tcp set global rss=enabled
netsh int tcp set global chimney=enabled
netsh int tcp set global dca=enabled
netsh int tcp set global netdma=enabled
Write-Host "✓ Parámetros TCP configurados" -ForegroundColor Green

Write-Host "`n=== Optimización de red completada ===" -ForegroundColor Green
'''
    run_powershell_script(script, "Optimización de Red")

def deshabilitar_tareas():
    """Script 3: Deshabilitar tareas programadas"""
    script = r'''
Write-Host "=== DESHABILITANDO TAREAS PROGRAMADAS INNECESARIAS ===" -ForegroundColor Cyan

$tasks = @(
    "\Microsoft\Windows\Application Experience\Microsoft Compatibility Appraiser",
    "\Microsoft\Windows\Application Experience\ProgramDataUpdater",
    "\Microsoft\Windows\Autochk\Proxy",
    "\Microsoft\Windows\Customer Experience Improvement Program\Consolidator",
    "\Microsoft\Windows\Customer Experience Improvement Program\UsbCeip",
    "\Microsoft\Windows\DiskDiagnostic\Microsoft-Windows-DiskDiagnosticDataCollector",
    "\Microsoft\Windows\Maps\MapsUpdateTask",
    "\Microsoft\Windows\Power Efficiency Diagnostics\AnalyzeSystem",
    "\Microsoft\Windows\Windows Error Reporting\QueueReporting",
    "\Microsoft\Windows\Feedback\Siuf\DmClient",
    "\Microsoft\Windows\Shell\FamilySafetyMonitor"
)

$deshabilitadas = 0
foreach ($task in $tasks) {
    try {
        $result = schtasks /Change /TN "$task" /Disable 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ $task" -ForegroundColor Green
            $deshabilitadas++
        }
    } catch {
        Write-Host "- $task (no encontrada)" -ForegroundColor Gray
    }
}

Write-Host "`n=== $deshabilitadas tareas deshabilitadas ===" -ForegroundColor Green
'''
    run_powershell_script(script, "Deshabilitar Tareas Programadas")

def deshabilitar_hardware():
    """Script 4: Deshabilitar servicios de hardware innecesario"""
    script = r'''
Write-Host "=== DESHABILITANDO SERVICIOS DE HARDWARE INNECESARIOS ===" -ForegroundColor Cyan

$ServiciosDeshabilitar = @(
    "WbioSrvc",
    "SensorService",
    "lfsvc",
    "TabletInputService",
    "AJRouter",
    "wisvc",
    "upnphost",
    "GraphicsPerfSvc",
    "RetailDemo"
)

$deshabilitados = 0
foreach ($service in $ServiciosDeshabilitar) {
    try {
        $svc = Get-Service -Name $service -ErrorAction SilentlyContinue
        if ($svc) {
            Stop-Service -Name $service -Force -ErrorAction SilentlyContinue
            Set-Service -Name $service -StartupType Disabled -ErrorAction SilentlyContinue
            Write-Host "✓ $service deshabilitado" -ForegroundColor Green
            $deshabilitados++
        }
    } catch {
        Write-Host "- $service (no disponible)" -ForegroundColor Gray
    }
}

Write-Host "`n=== $deshabilitados servicios deshabilitados ===" -ForegroundColor Green
'''
    run_powershell_script(script, "Deshabilitar Hardware Innecesario")

def optimizar_registro():
    """Script 5: Optimizar registro para gaming"""
    script = r'''
Write-Host "=== OPTIMIZACIÓN DEL REGISTRO PARA GAMING ===" -ForegroundColor Cyan

Write-Host "Aumentando prioridad de programas en primer plano..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\PriorityControl" -Name "Win32PrioritySeparation" -Value 38 -Type DWord -Force
Write-Host "✓ Prioridad optimizada" -ForegroundColor Green

Write-Host "Desactivando hibernación..." -ForegroundColor Yellow
powercfg -h off
Write-Host "✓ Hibernación desactivada" -ForegroundColor Green

Write-Host "Optimizando gestión de memoria..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management" -Name "DisablePagingExecutive" -Value 1 -Type DWord -Force
Write-Host "✓ Memoria optimizada" -ForegroundColor Green

Write-Host "Desactivando Delivery Optimization..." -ForegroundColor Yellow
New-Item -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\DeliveryOptimization\Config" -Force -ErrorAction SilentlyContinue | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\DeliveryOptimization\Config" -Name "DODownloadMode" -Value 0 -Type DWord -Force
Write-Host "✓ Delivery Optimization desactivado" -ForegroundColor Green

Write-Host "`n=== Optimización del registro completada ===" -ForegroundColor Green
'''
    run_powershell_script(script, "Optimización del Registro")

def eliminar_bloatware():
    """Script 6: Eliminar aplicaciones preinstaladas"""
    script = r'''
Write-Host "=== ELIMINANDO BLOATWARE DE WINDOWS 11 ===" -ForegroundColor Cyan

$apps = @(
    "Microsoft.XboxApp",
    "Microsoft.XboxGameOverlay",
    "Microsoft.XboxGamingOverlay",
    "Microsoft.GetHelp",
    "Microsoft.Getstarted",
    "Microsoft.MicrosoftSolitaireCollection",
    "Microsoft.MicrosoftStickyNotes",
    "Microsoft.MixedReality.Portal",
    "Microsoft.People",
    "Microsoft.SkypeApp",
    "Microsoft.WindowsAlarms",
    "Microsoft.WindowsCamera",
    "Microsoft.WindowsFeedbackHub",
    "Microsoft.WindowsMaps",
    "Microsoft.ZuneMusic",
    "Microsoft.ZuneVideo",
    "Microsoft.BingWeather",
    "Microsoft.Todos",
    "Microsoft.PowerAutomateDesktop"
)

$eliminadas = 0
foreach ($app in $apps) {
    try {
        $pkg = Get-AppxPackage -Name $app -AllUsers -ErrorAction SilentlyContinue
        if ($pkg) {
            Get-AppxPackage -Name $app -AllUsers | Remove-AppxPackage -ErrorAction SilentlyContinue
            Get-AppxProvisionedPackage -Online | Where-Object {$_.DisplayName -eq $app} | Remove-AppxProvisionedPackage -Online -ErrorAction SilentlyContinue
            Write-Host "✓ $app eliminado" -ForegroundColor Green
            $eliminadas++
        }
    } catch {
        Write-Host "- $app (no encontrado)" -ForegroundColor Gray
    }
}

Write-Host "`n=== $eliminadas aplicaciones eliminadas ===" -ForegroundColor Green
'''
    run_powershell_script(script, "Eliminar Bloatware")

def eliminar_xbox():
    """Script 7: Eliminar servicios de Xbox"""
    script = r'''
Write-Host "=== ELIMINANDO SERVICIOS DE XBOX ===" -ForegroundColor Cyan

$XboxServices = @(
    "XboxNetApiSvc",
    "XboxGipSvc",
    "xbgm"
)

$eliminados = 0
foreach ($service in $XboxServices) {
    try {
        $svc = Get-Service -Name $service -ErrorAction SilentlyContinue
        if ($svc) {
            Stop-Service -Name $service -Force -ErrorAction SilentlyContinue
            Set-Service -Name $service -StartupType Disabled -ErrorAction SilentlyContinue
            Write-Host "✓ $service deshabilitado" -ForegroundColor Green
            $eliminados++
        }
    } catch {
        Write-Host "- $service (no disponible)" -ForegroundColor Gray
    }
}

Write-Host "`n=== $eliminados servicios de Xbox deshabilitados ===" -ForegroundColor Green
'''
    run_powershell_script(script, "Eliminar Servicios Xbox")

def optimizar_visual():
    """Script 8: Optimización visual y energía"""
    script = r'''
Write-Host "=== OPTIMIZACIÓN VISUAL Y ENERGÍA ===" -ForegroundColor Cyan

Write-Host "Configurando plan de energía: Alto Rendimiento..." -ForegroundColor Yellow
powercfg -setactive SCHEME_MIN
Write-Host "✓ Plan de energía configurado" -ForegroundColor Green

Write-Host "Desactivando efectos visuales..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\VisualEffects" -Name "VisualFXSetting" -Value 2 -ErrorAction SilentlyContinue
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" -Name "TaskbarAnimations" -Value 0 -ErrorAction SilentlyContinue
Write-Host "✓ Efectos visuales desactivados" -ForegroundColor Green

Write-Host "Desactivando transparencia..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize" -Name "EnableTransparency" -Value 0 -ErrorAction SilentlyContinue
Write-Host "✓ Transparencia desactivada" -ForegroundColor Green

Write-Host "Desactivando GameDVR y GameBar..." -ForegroundColor Yellow
New-Item -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\GameDVR" -Force -ErrorAction SilentlyContinue | Out-Null
New-Item -Path "HKCU:\System\GameConfigStore" -Force -ErrorAction SilentlyContinue | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\GameDVR" -Name "AppCaptureEnabled" -Value 0 -ErrorAction SilentlyContinue
Set-ItemProperty -Path "HKCU:\System\GameConfigStore" -Name "GameDVR_Enabled" -Value 0 -ErrorAction SilentlyContinue
Write-Host "✓ GameDVR y GameBar desactivados" -ForegroundColor Green

Write-Host "`n=== Optimización visual completada ===" -ForegroundColor Green
'''
    run_powershell_script(script, "Optimización Visual y Energía")

def prioridad_valorant():
    """Script 9: Establecer prioridad alta a VALORANT"""
    script = r'''
Write-Host "=== CONFIGURANDO PRIORIDAD PARA VALORANT ===" -ForegroundColor Cyan

$name = 'VALORANT'
$p = Get-Process -Name $name -ErrorAction SilentlyContinue

if ($p) {
    $p.PriorityClass = 'High'
    Write-Host "✓ Prioridad de VALORANT establecida en Alta" -ForegroundColor Green
} else {
    Write-Host "- VALORANT no está en ejecución" -ForegroundColor Yellow
    Write-Host "  Ejecuta este script mientras juegas para aplicar la prioridad" -ForegroundColor Yellow
}
'''
    run_powershell_script(script, "Prioridad VALORANT")

def optimizacion_completa():
    """Ejecuta todas las optimizaciones"""
    print(f"\n{Colors.YELLOW}¿Ejecutar TODAS las optimizaciones? (S/N): {Colors.RESET}", end='')
    if input().upper() == 'S':
        optimizar_servicios()
        input(f"\n{Colors.CYAN}Presiona Enter para continuar...{Colors.RESET}")
        optimizar_red()
        input(f"\n{Colors.CYAN}Presiona Enter para continuar...{Colors.RESET}")
        deshabilitar_tareas()
        input(f"\n{Colors.CYAN}Presiona Enter para continuar...{Colors.RESET}")
        deshabilitar_hardware()
        input(f"\n{Colors.CYAN}Presiona Enter para continuar...{Colors.RESET}")
        optimizar_registro()
        input(f"\n{Colors.CYAN}Presiona Enter para continuar...{Colors.RESET}")
        eliminar_bloatware()
        input(f"\n{Colors.CYAN}Presiona Enter para continuar...{Colors.RESET}")
        eliminar_xbox()
        input(f"\n{Colors.CYAN}Presiona Enter para continuar...{Colors.RESET}")
        optimizar_visual()
        
        print(f"\n{Colors.GREEN}{Colors.BOLD}")
        print("╔═══════════════════════════════════════════════════════╗")
        print("║  ✓ OPTIMIZACIÓN COMPLETA FINALIZADA                  ║")
        print("║  ⚠ REINICIA TU PC PARA APLICAR TODOS LOS CAMBIOS     ║")
        print("╚═══════════════════════════════════════════════════════╝")
        print(f"{Colors.RESET}")

def mostrar_menu():
    """Muestra el menú principal"""
    print(f"{Colors.BOLD}OPCIONES DE OPTIMIZACIÓN:{Colors.RESET}\n")
    
    opciones = [
        ("1", "Analizar y Optimizar Servicios", Colors.GREEN),
        ("2", "Optimizar Red para Gaming", Colors.CYAN),
        ("3", "Deshabilitar Tareas Programadas", Colors.YELLOW),
        ("4", "Deshabilitar Hardware Innecesario", Colors.BLUE),
        ("5", "Optimizar Registro del Sistema", Colors.MAGENTA),
        ("6", "Eliminar Bloatware (Apps Preinstaladas)", Colors.RED),
        ("7", "Eliminar Servicios de Xbox", Colors.YELLOW),
        ("8", "Optimización Visual y Energía", Colors.CYAN),
        ("9", "Prioridad Alta para VALORANT", Colors.GREEN),
        ("0", "🚀 OPTIMIZACIÓN COMPLETA (Todas las anteriores)", Colors.BOLD + Colors.GREEN),
        ("", "", ""),
        ("R", "Reiniciar PC", Colors.YELLOW),
        ("S", "Salir", Colors.RED)
    ]
    
    for num, desc, color in opciones:
        if num:
            print(f"  {color}[{num}]{Colors.RESET} {desc}")
        else:
            print()

def reiniciar_pc():
    """Reinicia el PC"""
    print(f"\n{Colors.YELLOW}¿Reiniciar el PC ahora? (S/N): {Colors.RESET}", end='')
    if input().upper() == 'S':
        print(f"{Colors.GREEN}Reiniciando en 10 segundos...{Colors.RESET}")
        subprocess.run(['shutdown', '/r', '/t', '10'])
    else:
        print(f"{Colors.CYAN}Reinicio cancelado{Colors.RESET}")

def main():
    """Función principal"""
    if not is_admin():
        print(f"{Colors.RED}✗ ERROR: Este script requiere permisos de Administrador{Colors.RESET}")
        print(f"{Colors.YELLOW}Haz clic derecho en el archivo y selecciona 'Ejecutar como administrador'{Colors.RESET}")
        input("\nPresiona Enter para salir...")
        sys.exit(1)
    
    while True:
        print_header()
        mostrar_menu()
        
        print(f"\n{Colors.CYAN}Selecciona una opción: {Colors.RESET}", end='')
        opcion = input().strip().upper()
        
        if opcion == '1':
            optimizar_servicios()
        elif opcion == '2':
            optimizar_red()
        elif opcion == '3':
            deshabilitar_tareas()
        elif opcion == '4':
            deshabilitar_hardware()
        elif opcion == '5':
            optimizar_registro()
        elif opcion == '6':
            eliminar_bloatware()
        elif opcion == '7':
            eliminar_xbox()
        elif opcion == '8':
            optimizar_visual()
        elif opcion == '9':
            prioridad_valorant()
        elif opcion == '0':
            optimizacion_completa()
        elif opcion == 'R':
            reiniciar_pc()
        elif opcion == 'S':
            print(f"\n{Colors.GREEN}¡Gracias por usar el optimizador!{Colors.RESET}\n")
            sys.exit(0)
        else:
            print(f"\n{Colors.RED}Opción no válida{Colors.RESET}")
        
        input(f"\n{Colors.CYAN}Presiona Enter para volver al menú...{Colors.RESET}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Operación cancelada por el usuario{Colors.RESET}\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}Error inesperado: {str(e)}{Colors.RESET}\n")
        input("Presiona Enter para salir...")
        sys.exit(1)