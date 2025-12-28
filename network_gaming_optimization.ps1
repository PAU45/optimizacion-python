# Script para optimizar red para juegos en Windows 11
# Ejecutar como Administrador

Write-Host "=== OPTIMIZACIÓN DE RED PARA GAMING ===" -ForegroundColor Cyan

# 1. Desactivar Nagle (mejora latencia TCP)
Write-Host "Desactivando Nagle Algorithm..." -ForegroundColor Yellow
$adapters = Get-NetAdapter | Where-Object { $_.Status -eq 'Up' }
foreach ($adapter in $adapters) {
    $regPath = "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces\$($adapter.InterfaceGuid)"
    New-ItemProperty -Path $regPath -Name "TcpAckFrequency" -PropertyType DWord -Value 1 -Force -ErrorAction SilentlyContinue
    New-ItemProperty -Path $regPath -Name "TCPNoDelay" -PropertyType DWord -Value 1 -Force -ErrorAction SilentlyContinue
}

# 2. Desactivar limitación de ancho de banda para QoS
Write-Host "Desactivando limitación de ancho de banda para QoS..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\Psched" -Name "NonBestEffortLimit" -Value 0 -Type DWord -Force -ErrorAction SilentlyContinue

# 3. Desactivar auto-tuning de TCP
Write-Host "Desactivando auto-tuning TCP..." -ForegroundColor Yellow
netsh int tcp set global autotuninglevel=disabled

# 4. Desactivar heurísticas de TCP
Write-Host "Desactivando heurísticas TCP..." -ForegroundColor Yellow
netsh int tcp set heuristics disabled

# 5. Habilitar rendimiento de red para juegos
Write-Host "Ajustando parámetros de red para gaming..." -ForegroundColor Yellow
netsh int tcp set global rss=enabled
netsh int tcp set global chimney=enabled
netsh int tcp set global dca=enabled
netsh int tcp set global netdma=enabled

Write-Host "\n=== Optimización de red completada. Reinicia tu PC para aplicar los cambios. ===" -ForegroundColor Green
