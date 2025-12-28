# Script para optimizar Windows 11: Visual y Energía para Juegos
# Ejecutar como Administrador

Write-Host "=== OPTIMIZACIÓN VISUAL Y ENERGÍA PARA GAMING ===" -ForegroundColor Cyan

# 1. Poner plan de energía en Alto Rendimiento
Write-Host "Configurando plan de energía: Alto Rendimiento..." -ForegroundColor Yellow
powercfg -setactive SCHEME_MIN

# 2. Desactivar animaciones y efectos visuales innecesarios
Write-Host "Desactivando animaciones y efectos visuales..." -ForegroundColor Yellow
$visualTweaks = @{
    "HKCU:\Control Panel\Desktop" = @{
        "UserPreferencesMask" = ([byte[]](0x90,0x12,0x03,0x80,0x10,0x00,0x00,0x00))
    }
    "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\VisualEffects" = @{
        "VisualFXSetting" = 2
    }
    "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" = @{
        "ListviewAlphaSelect" = 0
        "TaskbarAnimations" = 0
        "ListviewShadow" = 0
        "ListviewWatermark" = 0
        "TaskbarTransparancy" = 0
    }
}
foreach ($path in $visualTweaks.Keys) {
    foreach ($name in $visualTweaks[$path].Keys) {
        Set-ItemProperty -Path $path -Name $name -Value $visualTweaks[$path][$name] -ErrorAction SilentlyContinue
    }
}

# 3. Desactivar transparencia
Write-Host "Desactivando transparencia..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize" -Name "EnableTransparency" -Value 0 -ErrorAction SilentlyContinue

# 4. Desactivar sugerencias y notificaciones
Write-Host "Desactivando sugerencias y notificaciones..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\ContentDeliveryManager" -Name "SystemPaneSuggestionsEnabled" -Value 0 -ErrorAction SilentlyContinue
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\PushNotifications" -Name "ToastEnabled" -Value 0 -ErrorAction SilentlyContinue

# 5. Desactivar GameDVR y GameBar
Write-Host "Desactivando GameDVR y GameBar..." -ForegroundColor Yellow
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\GameDVR" -Name "AppCaptureEnabled" -Value 0 -ErrorAction SilentlyContinue
Set-ItemProperty -Path "HKCU:\System\GameConfigStore" -Name "GameDVR_Enabled" -Value 0 -ErrorAction SilentlyContinue
Set-ItemProperty -Path "HKCU:\Software\Microsoft\GameBar" -Name "ShowStartupPanel" -Value 0 -ErrorAction SilentlyContinue

Write-Host "\n=== Optimización visual y de energía completada ===" -ForegroundColor Green
Write-Host "Reinicia tu PC para aplicar todos los cambios." -ForegroundColor Yellow
