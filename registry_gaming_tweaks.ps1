# Script para optimizar el registro de Windows 11 para juegos
# Ejecutar como Administrador

Write-Host "=== OPTIMIZACIÓN DEL REGISTRO PARA GAMING ===" -ForegroundColor Cyan

# 1. Prioridad máxima para juegos en foreground
Write-Host "Aumentando prioridad de juegos en primer plano..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\PriorityControl" -Name "Win32PrioritySeparation" -Value 38 -Type DWord -Force -ErrorAction SilentlyContinue

# 2. Desactivar hibernación
Write-Host "Desactivando hibernación..." -ForegroundColor Yellow
powercfg -h off

# 3. Desactivar paginación de memoria para controladores de kernel
Write-Host "Desactivando paginación de memoria para drivers..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management" -Name "DisablePagingExecutive" -Value 1 -Type DWord -Force -ErrorAction SilentlyContinue

# 4. Desactivar mitigaciones de Spectre/Meltdown (opcional, mejora FPS pero reduce seguridad)
Write-Host "Desactivando mitigaciones de Spectre/Meltdown (opcional)..." -ForegroundColor Yellow
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management" /v FeatureSettingsOverride /t REG_DWORD /d 3 /f
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management" /v FeatureSettingsOverrideMask /t REG_DWORD /d 3 /f

# 5. Desactivar optimización de entrega (Delivery Optimization)
Write-Host "Desactivando Delivery Optimization..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\DeliveryOptimization\Config" -Name "DODownloadMode" -Value 0 -Type DWord -Force -ErrorAction SilentlyContinue

Write-Host "\n=== Tweaks de registro aplicados. Reinicia tu PC para finalizar. ===" -ForegroundColor Green
