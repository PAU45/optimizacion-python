#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configurador de Juegos Específicos
Proporciona configuraciones óptimas para juegos populares
Compatible con i3 4ta Gen + 8GB RAM + Gráfica integrada
"""

import json
from pathlib import Path

class ConfiguradorJuegos:
    """Proporciona configuraciones optimizadas para juegos específicos"""
    
    def __init__(self):
        self.juegos = self._cargar_configuraciones()
    
    def _cargar_configuraciones(self):
        """Carga configuraciones de juegos"""
        return {
            'Minecraft': {
                'resolucion': '1024x768',
                'configuracion': {
                    'Render Distance': '4-6',
                    'Graphics Mode': 'Fast',
                    'Particles': 'Minimal',
                    'Smooth Lighting': 'Off',
                    'Use VBOs': 'On',
                    'Mipmaps': '0',
                    'Anisotropic Filtering': '1',
                    'AA': 'Off'
                },
                'jvm_args': '-Xmx4G -Xms2G -XX:+UseG1GC -XX:MaxGCPauseMillis=200',
                'fps_esperado': '60+',
                'nota': 'El juego Java es mejor que Bedrock en sistemas débiles'
            },
            'Counter-Strike 2': {
                'resolucion': '1280x960',
                'configuracion': {
                    'Brightness': 'Máximo',
                    'Color Correction': 'Desactivada',
                    'FPS': 'Ilimitados',
                    'V-Sync': 'Desactivado',
                    'Model Detail': 'Low',
                    'Texture Detail': 'Low',
                    'Effect Detail': 'Low',
                    'Shader Detail': 'Low',
                    'Motion Blur': 'Desactivado',
                    'World LOD Detail': 'Low'
                },
                'launch_options': '-console -nofxaa -nojoy -threads 4',
                'fps_esperado': '100-150',
                'nota': 'Uno de los juegos más optimizados, recomendado'
            },
            'Valorant': {
                'resolucion': '1280x720',
                'configuracion': {
                    'Calidad Gráfica': 'Muy Baja',
                    'Brillo': 'Máximo',
                    'Texturas': 'Muy Baja',
                    'Detalles de objetos': 'Muy Baja',
                    'Detalles de fondo': 'Muy Baja',
                    'Efectos de partículas': 'Muy Baja',
                    'V-Sync': 'Desactivado',
                    'Filtrado anisotrópico': 'Desactivado'
                },
                'fps_esperado': '100-120',
                'nota': 'Juego muy optimizado, corre bien incluso en PCs débiles'
            },
            'Fortnite': {
                'resolucion': '1280x720',
                'configuracion': {
                    'Window Mode': 'Windowed',
                    'Resolution': '1280x720',
                    'Render Distance': 'Near',
                    'Textures': 'Low',
                    'Effects': 'Low',
                    'Post Processing': 'Low',
                    'Shadows': 'Off',
                    'Anti-Aliasing': 'Low',
                    'Ambient Occlusion': 'Off',
                    'Motion Blur': 'Off',
                    'Directional Shadows': 'Off'
                },
                'fps_esperado': '40-60',
                'nota': 'Requiere gráficos bajos. Cierra navegadores'
            },
            'League of Legends': {
                'resolucion': '1366x768',
                'configuracion': {
                    'Window Size': '1366x768',
                    'Resolution': '1366x768',
                    'Anti-Aliasing': 'Off',
                    'Effects Quality': 'Very Low',
                    'Environment Quality': 'Very Low',
                    'Shadows': 'Off',
                    'Fog of War Clarity': 'High',
                    'Character Inking': 'Low'
                },
                'fps_esperado': '80-120',
                'nota': 'Juego muy optimizado para esta configuración'
            },
            'Dota 2': {
                'resolucion': '1280x720',
                'configuracion': {
                    'Rendering': 'OpenGL',
                    'Rendering API': 'OpenGL',
                    'Multicore': 'Enabled',
                    'Shader Quality': 'Low',
                    'Texture Quality': 'Low',
                    'Effect Quality': 'Low',
                    'Ambient Creatures': 'Disabled',
                    'Cartoon Shading': 'Off',
                    'Net Graph': 'On (para monitoreo)'
                },
                'fps_esperado': '60-100',
                'nota': 'Muy optimizado, genera poco calor'
            },
            'GTA V': {
                'resolucion': '1024x768',
                'configuracion': {
                    'DirectX Version': 'DirectX 10',
                    'FXAA': 'Off',
                    'MSAA': 'Off',
                    'Population Variety': 'Very Low',
                    'Population Density': 'Very Low',
                    'Distance Scaling': 'Very Low',
                    'Texture Quality': 'Low',
                    'Shader Quality': 'Low',
                    'Shadow Quality': 'Very Low',
                    'Reflection Quality': 'Very Low',
                    'Water Quality': 'Low',
                    'Particles Quality': 'Low',
                    'Grass Quality': 'Very Low',
                    'Depth of Field': 'Off',
                    'Anisotropic Filtering': 'Off'
                },
                'fps_esperado': '30-45',
                'nota': 'Juego pesado, requiere muchos ajustes'
            },
            'Terraria': {
                'resolucion': '1366x768',
                'configuracion': {
                    'Brightness': 'Máximo',
                    'Quality': 'Baja',
                    'Parallax': 'Off',
                    'Lighting': 'Fast',
                    'Water Quality': 'Low',
                    'FPS': 'Sin límite'
                },
                'fps_esperado': '60+',
                'nota': 'Juego muy ligero, corre sin problemas'
            },
            'Stardew Valley': {
                'resolucion': '1366x768',
                'configuracion': {
                    'Fullscreen': 'Desactivado (Windowed)',
                    'UIScale': 'Normal'
                },
                'fps_esperado': '60+',
                'nota': 'Juego muy ligero, pixel art optimizado'
            },
            'Team Fortress 2': {
                'resolucion': '1280x720',
                'configuracion': {
                    'Model Detail': 'Low',
                    'Texture Detail': 'Low',
                    'Shader Detail': 'Low',
                    'Effect Detail': 'Low',
                    'Water Detail': 'Low',
                    'Shadow Detail': 'Off',
                    'Particle Effects': 'Low',
                    'Facial Animation': 'Off',
                    'FPS': 'Sin límite'
                },
                'launch_options': '-console -nofxaa -threads 4 -nojoy',
                'fps_esperado': '100+',
                'nota': 'Juego muy optimizado, altamente recomendado'
            },
            'Portal 2': {
                'resolucion': '1024x768',
                'configuracion': {
                    'Model Detail': 'Low',
                    'Texture Quality': 'Low',
                    'Shader Effects': 'Low',
                    'Water Effects': 'Low',
                    'Shadow Quality': 'Off',
                    'MSAA': 'Off'
                },
                'fps_esperado': '60+',
                'nota': 'Juego de Valve bien optimizado'
            },
            'Half-Life 2': {
                'resolucion': '1024x768',
                'configuracion': {
                    'Model Detail': 'Low',
                    'Texture Detail': 'Low',
                    'Shader Detail': 'Low',
                    'Effect Detail': 'Low',
                    'Shadow Detail': 'Low'
                },
                'fps_esperado': '60+',
                'nota': 'Juego clásico, excelente rendimiento'
            },
            'Left 4 Dead 2': {
                'resolucion': '1280x720',
                'configuracion': {
                    'DirectX Version': 'DirectX 9',
                    'Model Detail': 'Low',
                    'Texture Detail': 'Low',
                    'Shader Detail': 'Low',
                    'Effect Detail': 'Low',
                    'Shadow Detail': 'Off',
                    'Water Detail': 'Low',
                    'MSAA': 'Off',
                    'FXAA': 'Off',
                    'Motion Blur': 'Off',
                    'Decals': 'Low',
                    'Ragdolls': 'Simple',
                    'Blood': 'Low'
                },
                'launch_options': '-console -nofxaa -nojoy -threads 4 +cl_interp 0.031',
                'fps_esperado': '100+',
                'nota': 'Juego basado en Source muy optimizado. Excelente para tu PC. Requiere Steam.'
            }
        }
    
    def mostrar_menu(self):
        """Muestra menú de juegos"""
        print("\n" + "=" * 70)
        print("    CONFIGURADOR DE JUEGOS ESPECÍFICOS")
        print("=" * 70)
        print("\nJuegos disponibles:\n")
        
        for i, juego in enumerate(self.juegos.keys(), 1):
            print(f"  {i:2d}. {juego}")
        
        print(f"  {len(self.juegos) + 1:2d}. Ver todos")
        print(f"  {len(self.juegos) + 2:2d}. Salir")
        
        return input("\nSelecciona un juego (número): ").strip()
    
    def mostrar_configuracion(self, nombre_juego):
        """Muestra configuración detallada de un juego"""
        if nombre_juego not in self.juegos:
            print(f"❌ Juego '{nombre_juego}' no encontrado")
            return
        
        config = self.juegos[nombre_juego]
        
        print("\n" + "=" * 70)
        print(f"   CONFIGURACIÓN ÓPTIMA: {nombre_juego}")
        print("=" * 70)
        
        print(f"\n📺 RESOLUCIÓN RECOMENDADA: {config['resolucion']}")
        
        print("\n⚙️ CONFIGURACIÓN:")
        for clave, valor in config['configuracion'].items():
            print(f"   • {clave}: {valor}")
        
        if 'launch_options' in config:
            print(f"\n🚀 OPCIONES DE LANZAMIENTO (Steam):")
            print(f"   {config['launch_options']}")
        
        if 'jvm_args' in config:
            print(f"\n🔧 ARGUMENTOS JVM (Minecraft):")
            print(f"   {config['jvm_args']}")
        
        print(f"\n📊 FPS ESPERADO: {config['fps_esperado']}")
        print(f"\n💡 NOTA: {config['nota']}")
        
        # Instrucciones generales
        print("\n📝 INSTRUCCIONES:")
        print("   1. Cierra Chrome, Firefox, Discord antes de jugar")
        print("   2. Aplica las configuraciones listadas arriba en el juego")
        print("   3. Si aún tienes lag, baja aún más los gráficos")
        print("   4. Usa resolución 1280x720 como máximo")
        print("   5. Desactiva V-Sync siempre que sea posible")
    
    def mostrar_todos(self):
        """Muestra configuración de todos los juegos"""
        for juego in self.juegos.keys():
            self.mostrar_configuracion(juego)
            print("\n" + "-" * 70)
            input("Presiona ENTER para continuar...")
    
    def exportar_configuracion(self, nombre_juego):
        """Exporta configuración a archivo JSON"""
        if nombre_juego not in self.juegos:
            return False
        
        config = self.juegos[nombre_juego]
        
        try:
            ruta_salida = Path.home() / f"Configuracion_{nombre_juego.replace(' ', '_')}.json"
            
            with open(ruta_salida, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            
            print(f"\n✓ Configuración exportada a: {ruta_salida}")
            return True
        except Exception as e:
            print(f"✗ Error al exportar: {e}")
            return False
    
    def ejecutar(self):
        """Bucle principal de la aplicación"""
        while True:
            opcion = self.mostrar_menu()
            
            if opcion == str(len(self.juegos) + 2):
                print("\n¡Hasta luego!")
                break
            elif opcion == str(len(self.juegos) + 1):
                self.mostrar_todos()
            else:
                try:
                    idx = int(opcion) - 1
                    if 0 <= idx < len(self.juegos):
                        juego = list(self.juegos.keys())[idx]
                        self.mostrar_configuracion(juego)
                        
                        exportar = input("\n¿Deseas exportar esta configuración? (s/n): ").lower()
                        if exportar == 's':
                            self.exportar_configuracion(juego)
                    else:
                        print("❌ Opción inválida")
                except ValueError:
                    print("❌ Por favor, ingresa un número válido")
            
            input("\nPresiona ENTER para continuar...")


def main():
    """Función principal"""
    try:
        configurador = ConfiguradorJuegos()
        configurador.ejecutar()
    except KeyboardInterrupt:
        print("\n\nPrograma cancelado.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()
