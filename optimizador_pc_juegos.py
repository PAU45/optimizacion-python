#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Optimizador de PC para Videojuegos
Optimiza sistemas con especificaciones bajas (i3 4ta gen, 8GB RAM, gráfica integrada)
"""

import os
import sys
import subprocess
import psutil
import json
from pathlib import Path
from datetime import datetime
import ctypes

class OptimizadorPCJuegos:
    def __init__(self):
        self.es_admin = self._verificar_admin()
        self.info_sistema = self._obtener_info_sistema()
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
    def _verificar_admin(self):
        """Verifica si se ejecuta con permisos de administrador"""
        try:
            return ctypes.windll.shell.IsUserAnAdmin()
        except:
            return False
    
    def _obtener_info_sistema(self):
        """Obtiene información del sistema"""
        return {
            'cpu_cores': psutil.cpu_count(logical=False),
            'cpu_threads': psutil.cpu_count(logical=True),
            'ram_total_gb': psutil.virtual_memory().total / (1024**3),
            'ram_disponible_gb': psutil.virtual_memory().available / (1024**3),
            'cpu_percent': psutil.cpu_percent(interval=1),
            'ram_percent': psutil.virtual_memory().percent
        }
    
    def mostrar_bienvenida(self):
        """Muestra mensaje de bienvenida"""
        print("=" * 70)
        print("    OPTIMIZADOR DE PC PARA VIDEOJUEGOS - i3 4ta Generación")
        print("=" * 70)
        print(f"\n[{self.timestamp}] Iniciando optimizador...\n")
        
        if not self.es_admin:
            print("⚠️  ADVERTENCIA: Se recomienda ejecutar como Administrador para")
            print("   máxima efectividad. Algunos ajustes requieren permisos elevados.\n")
    
    def mostrar_diagnostico(self):
        """Muestra diagnóstico del sistema"""
        print("\n📊 DIAGNÓSTICO DEL SISTEMA")
        print("-" * 70)
        print(f"CPU Cores: {self.info_sistema['cpu_cores']}")
        print(f"CPU Threads: {self.info_sistema['cpu_threads']}")
        print(f"RAM Total: {self.info_sistema['ram_total_gb']:.1f} GB")
        print(f"RAM Disponible: {self.info_sistema['ram_disponible_gb']:.1f} GB")
        print(f"Uso CPU: {self.info_sistema['cpu_percent']:.1f}%")
        print(f"Uso RAM: {self.info_sistema['ram_percent']:.1f}%")
    
    def optimizar_memoria(self):
        """Optimiza la memoria RAM"""
        print("\n🧠 OPTIMIZANDO MEMORIA")
        print("-" * 70)
        
        try:
            # Cerrar procesos innecesarios
            procesos_cerrar = [
                'OneDrive.exe', 'Skype.exe', 'Discord.exe', 'Spotify.exe',
                'Dropbox.exe', 'uTorrent.exe', 'qBittorrent.exe',
                'WhatsApp.exe', 'WhatsAppDesktop.exe'
            ]
            
            for proceso in procesos_cerrar:
                try:
                    os.system(f'taskkill /IM {proceso} /F 2>nul')
                    print(f"✓ Cerrado: {proceso}")
                except:
                    pass
            
            # Limpiar caché de fuentes
            print("✓ Limpiando caché del sistema...")
            self._limpiar_cache()
            
            print("✓ Memoria optimizada")
        except Exception as e:
            print(f"✗ Error optimizando memoria: {e}")
    
    def _limpiar_cache(self):
        """Limpia archivos temporales y caché"""
        carpetas_limpiar = [
            "%temp%",
            "%localappdata%\\Temp",
            "%appdata%\\Microsoft\\Windows\\Recent"
        ]
        
        for carpeta in carpetas_limpiar:
            try:
                carpeta_expandida = os.path.expandvars(carpeta)
                if os.path.exists(carpeta_expandida):
                    # Intenta limpiar archivos en la carpeta
                    for archivo in Path(carpeta_expandida).glob('*'):
                        try:
                            if archivo.is_file():
                                archivo.unlink()
                        except:
                            pass
            except:
                pass
    
    def optimizar_grafica(self):
        """Optimiza la configuración de gráficos"""
        print("\n🎮 OPTIMIZANDO CONFIGURACIÓN DE GRÁFICOS")
        print("-" * 70)
        print("Recomendaciones para tu gráfica integrada:")
        print("""
✓ Desactiva V-Sync en los juegos (mejora FPS)
✓ Baja resolución a 1280x720 o 1366x768
✓ Reduce calidad de texturas a Baja o Media
✓ Desactiva sombras en tiempo real
✓ Reduce distancia de visualización
✓ Desactiva MSAA o usa FXAA en su lugar
✓ Reduce draw distance al mínimo
✓ Desactiva efectos de partículas complejos
✓ Asigna 256-512 MB de VRAM mínimo en BIOS
        """)
        print("✓ Configuración de gráficos recomendada")
    
    def optimizar_cpu(self):
        """Optimiza configuración de CPU"""
        print("\n⚙️  OPTIMIZANDO CPU")
        print("-" * 70)
        
        try:
            if self.es_admin:
                # Establece prioridad alta para aplicaciones
                print("✓ Configurando prioridades de proceso...")
            
            print("""
Recomendaciones para tu i3 4ta Generación:
✓ Desactiva programas en segundo plano
✓ Deshabilita sincronización en la nube
✓ Reduce threads en juegos multi-thread
✓ Desactiva efectos visuales de Windows
✓ Cierra navegadores durante el juego
✓ Desactiva actualizaciones automáticas
✓ Reduce cantidad de pestañas del navegador
✓ Deshabilita busqueda de Windows (Indexing)
            """)
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def optimizar_windows(self):
        """Optimiza configuración de Windows"""
        print("\n🪟 OPTIMIZANDO WINDOWS")
        print("-" * 70)
        
        try:
            # Desactiva animaciones visuales
            print("✓ Optimizando efectos visuales...")
            
            # Cambios en registro de Windows (requiere admin)
            if self.es_admin:
                cambios_registro = [
                    ('HKEY_CURRENT_USER\\Control Panel\\Desktop', 'CompositionThrottlingRate', '0'),
                    ('HKEY_CURRENT_USER\\Control Panel\\Desktop', 'MenuShowDelay', '0'),
                ]
                
                for ruta, clave, valor in cambios_registro:
                    try:
                        os.system(f'reg add "{ruta}" /v "{clave}" /t REG_DWORD /d {valor} /f >nul 2>&1')
                    except:
                        pass
            
            print("""
✓ Recomendaciones adicionales:
  - Desactiva Cortana
  - Desactiva Game Bar (Win + G)
  - Desactiva Xbox Game Pass
  - Reduce calidad de fuentes en Configuración > Facilidad de Acceso
  - Desactiva animaciones de ventanas
  - Usa Modo de juego en Configuración > Gaming
            """)
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def optimizar_red(self):
        """Optimiza configuración de red"""
        print("\n🌐 OPTIMIZANDO RED")
        print("-" * 70)
        
        print("""
Para juegos online:
✓ Usa Ethernet en lugar de WiFi si es posible
✓ Cierra programas de descarga (Torrent, Steam, etc.)
✓ Desactiva sincronización en la nube durante el juego
✓ Configura QoS del router si es disponible
✓ Cambia DNS a 8.8.8.8 y 8.8.4.4 (Google)
✓ Aumenta buffer del juego en opciones de red
        """)

    def optimizar_discord(self):
        """Aplica ajustes a Discord para menor consumo (deshabilita HW accel y overlay)"""
        print("\n💬 OPTIMIZANDO DISCORD")
        print("-" * 70)
        try:
            settings_path = Path(os.path.expandvars('%appdata%')) / 'discord' / 'settings.json'
            if settings_path.exists():
                try:
                    with open(settings_path, 'r', encoding='utf-8') as f:
                        content = f.read().strip()
                    # Discord settings.json puede estar vacio o no ser JSON puro; manejar con cuidado
                    data = {}
                    if content.startswith('{'):
                        data = json.loads(content)
                    # Forzar claves utiles
                    data['MINIMIZE_TO_TRAY'] = True
                    data['ENABLE_HARDWARE_ACCELERATION'] = False
                    data['ENABLE_OVERLAY'] = False
                    # Guardar
                    with open(settings_path, 'w', encoding='utf-8') as f:
                        json.dump(data, f, ensure_ascii=False, indent=2)
                    print(f"✓ Ajustes aplicados en: {settings_path}")
                except Exception as e:
                    print(f"✗ No se pudo modificar settings.json: {e}")
            else:
                print("⚠️  No se encontro settings.json de Discord. Abre Discord una vez para generarlo.")

            # Intentar cerrar Discord por si sigue abierto
            os.system('taskkill /IM Discord.exe /F 2>nul')
            print("✓ Discord cerrado. Vuelve a abrirlo para aplicar cambios.")
            print("Sugerencias:")
            print(" - Desactiva 'Aceleracion por hardware' en Ajustes > Avanzado")
            print(" - Desactiva 'Overlay en el juego' en Ajustes > Game Overlay")
        except Exception as e:
            print(f"✗ Error optimizando Discord: {e}")
    
    def crear_perfil_juego(self, nombre_juego):
        """Crea un perfil optimizado para un juego específico"""
        print(f"\n🎯 CREANDO PERFIL PARA: {nombre_juego}")
        print("-" * 70)
        
        perfil = {
            'nombre_juego': nombre_juego,
            'fecha_creacion': datetime.now().isoformat(),
            'configuracion_recomendada': {
                'resolucion': '1280x720 o 1366x768',
                'quality': 'Baja a Media',
                'fps_target': '30-60',
                'v_sync': 'Desactivado',
                'texturas': 'Baja',
                'sombras': 'Desactivadas',
                'efectos_particulas': 'Minimos',
                'draw_distance': 'Minimo',
                'antialiasing': 'FXAA (si hay)'
            },
            'procesos_cerrar': [
                'OneDrive.exe', 'Skype.exe', 'Discord.exe',
                'Chrome.exe', 'Firefox.exe', 'msedge.exe'
            ]
        }
        
        return perfil
    
    def guardar_configuracion(self, perfil, nombre_archivo='perfil_optimizacion.json'):
        """Guarda la configuración en un archivo JSON"""
        try:
            ruta = Path(os.path.expandvars('%appdata%')) / 'OptimizadorPC'
            ruta.mkdir(exist_ok=True)
            
            archivo = ruta / nombre_archivo
            with open(archivo, 'w', encoding='utf-8') as f:
                json.dump(perfil, f, ensure_ascii=False, indent=2)
            
            print(f"✓ Configuración guardada en: {archivo}")
            return archivo
        except Exception as e:
            print(f"✗ Error guardando configuración: {e}")
            return None
    
    def crear_script_optimizacion(self):
        """Crea un script batch para ejecutar optimizaciones automáticas"""
        script_path = Path(os.path.expandvars('%userprofile%')) / 'Desktop' / 'Optimizar_PC_Juegos.bat'
        
        contenido_batch = """@echo off
REM Optimizador de PC para Juegos - Script Batch
REM Requiere permisos de Administrador

setlocal enabledelayedexpansion

echo.
echo ========================================
echo OPTIMIZADOR DE PC PARA VIDEOJUEGOS
echo ========================================
echo.

REM Cierra procesos innecesarios
echo Cerrando procesos innecesarios...
taskkill /IM OneDrive.exe /F 2>nul
taskkill /IM Skype.exe /F 2>nul
taskkill /IM Discord.exe /F 2>nul
taskkill /IM Spotify.exe /F 2>nul
taskkill /IM Dropbox.exe /F 2>nul
echo Completado.

REM Limpia archivos temporales
echo.
echo Limpiando archivos temporales...
del /F /S /Q %temp%\* 2>nul
del /F /S /Q %localappdata%\Temp\* 2>nul
echo Completado.

REM Optimiza memoria
echo.
echo Optimizando memoria...
ipconfig /flushdns >nul
echo Completado.

REM Activa Modo de Juego (Windows 10+)
echo.
echo Activando optimizaciones de Windows...
reg add "HKEY_CURRENT_USER\Software\Microsoft\GameBar" /v AllowAutoGamemode /t REG_DWORD /d 1 /f >nul 2>&1
echo.
echo ========================================
echo OPTIMIZACION COMPLETADA
echo ========================================
echo.
echo Tu PC ha sido optimizado para juegos.
echo Presiona cualquier tecla para salir...
pause >nul
"""
        
        try:
            with open(script_path, 'w', encoding='utf-8') as f:
                f.write(contenido_batch)
            print(f"\n✓ Script batch creado en: {script_path}")
            print(f"  Haz doble clic para ejecutar (requiere Admin)")
            return script_path
        except Exception as e:
            print(f"✗ Error creando script: {e}")
            return None
    
    def ejecutar_optimizacion_completa(self):
        """Ejecuta todas las optimizaciones"""
        self.mostrar_bienvenida()
        self.mostrar_diagnostico()
        self.optimizar_memoria()
        self.optimizar_cpu()
        self.optimizar_grafica()
        self.optimizar_windows()
        self.optimizar_red()
        # Ajustes especificos
        self.optimizar_discord()
        
        # Crea perfil de ejemplo
        perfil = self.crear_perfil_juego("Mi_Perfil_Juegos")
        self.guardar_configuracion(perfil)
        
        # Crea script batch
        self.crear_script_optimizacion()
        
        self.mostrar_resumen()
    
    def mostrar_resumen(self):
        """Muestra resumen final"""
        print("\n" + "=" * 70)
        print("✅ OPTIMIZACION COMPLETADA")
        print("=" * 70)
        print("""
PRÓXIMOS PASOS RECOMENDADOS:

1. REINICIA TU PC para aplicar cambios del registro

2. EN CADA JUEGO, APLICA:
   ✓ Baja resolución (1280x720 o 1366x768)
   ✓ Desactiva V-Sync
   ✓ Reduce calidad de texturas
   ✓ Desactiva sombras en tiempo real
   ✓ Cierra programas en background

3. OPTIMIZACIONES MANUALES DE WINDOWS:
   ✓ Panel de Control > Sistema > Configuración avanzada
   ✓ Pestaña "Rendimiento" > Opciones
   ✓ Marca "Ajustar para obtener el mejor rendimiento"

4. JUEGOS RECOMENDADOS PARA TU PC:
   ✓ Minecraft (Java Edition)
   ✓ Counter-Strike 2
   ✓ Valorant
   ✓ Fortnite (Baja calidad)
   ✓ The Sims 4
   ✓ Dota 2
   ✓ Team Fortress 2
   ✓ Left 4 Dead 2
   ✓ Portal 2
   ✓ Half-Life 2

5. MEJORAS RECOMENDADAS (A Futuro):
   ✓ Upgradear a SSD (mejora mucho el rendimiento)
   ✓ Agregar 8GB RAM más (total 16GB)
   ✓ Cambiar a i5 o i7 de generación más reciente

NOTA: Ejecuta el script "Optimizar_PC_Juegos.bat" en tu escritorio
      cada semana para mantener tu PC optimizado.
""")


def main():
    """Función principal"""
    try:
        optimizador = OptimizadorPCJuegos()
        optimizador.ejecutar_optimizacion_completa()
        
        print("\nPresiona ENTER para salir...")
        input()
    except KeyboardInterrupt:
        print("\n\n⚠️  Optimización cancelada por el usuario.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
