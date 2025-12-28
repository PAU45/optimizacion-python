#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Monitor de Rendimiento en Tiempo Real
Monitorea CPU, RAM, GPU, temperatura y FPS durante el juego
"""

import psutil
import time
import os
from collections import deque
from datetime import datetime

class MonitorRendimiento:
    """Monitorea el rendimiento del sistema en tiempo real"""
    
    def __init__(self, intervalo=1):
        self.intervalo = intervalo
        self.historial_cpu = deque(maxlen=60)
        self.historial_ram = deque(maxlen=60)
        self.historial_temp = deque(maxlen=60)
        self.procesos_criticos = []
    
    def _obtener_temperatura(self):
        """Intenta obtener temperatura de CPU"""
        try:
            temps = psutil.sensors_temperatures()
            if 'coretemp' in temps:
                return temps['coretemp'][0].current
            elif 'thermal' in temps:
                return temps['thermal'][0].current
            else:
                temps_list = list(temps.values())
                if temps_list:
                    return temps_list[0][0].current
        except:
            return None
    
    def _obtener_procesos_criticos(self):
        """Obtiene procesos que consumen más recursos"""
        procesos = []
        try:
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    if proc.info['cpu_percent'] > 5 or proc.info['memory_percent'] > 5:
                        procesos.append({
                            'nombre': proc.info['name'],
                            'cpu': proc.info['cpu_percent'],
                            'memoria': proc.info['memory_percent']
                        })
                except:
                    pass
        except:
            pass
        
        return sorted(procesos, key=lambda x: x['cpu'] + x['memoria'], reverse=True)[:5]
    
    def mostrar_barra(self, valor, maximo=100, ancho=30):
        """Crea una barra de progreso"""
        porcentaje = int((valor / maximo) * ancho)
        barra = '█' * porcentaje + '░' * (ancho - porcentaje)
        return f"[{barra}] {valor:.1f}%"
    
    def limpiar_pantalla(self):
        """Limpia la pantalla"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def mostrar_dashboard(self):
        """Muestra dashboard de monitoreo"""
        while True:
            try:
                self.limpiar_pantalla()
                
                # Obtener métricas
                cpu_percent = psutil.cpu_percent(interval=0.1)
                memory = psutil.virtual_memory()
                disk = psutil.disk_usage('/')
                temp = self._obtener_temperatura()
                procesos = self._obtener_procesos_criticos()
                
                # Actualizar históricos
                self.historial_cpu.append(cpu_percent)
                self.historial_ram.append(memory.percent)
                if temp:
                    self.historial_temp.append(temp)
                
                # Calcular promedios
                cpu_promedio = sum(self.historial_cpu) / len(self.historial_cpu) if self.historial_cpu else 0
                ram_promedio = sum(self.historial_ram) / len(self.historial_ram) if self.historial_ram else 0
                
                # Mostrar dashboard
                print("╔" + "═" * 68 + "╗")
                print("║" + " " * 68 + "║")
                print("║" + "  MONITOR DE RENDIMIENTO - OPTIMIZADOR PC JUEGOS".center(68) + "║")
                print("║" + " " * 68 + "║")
                print("╠" + "═" * 68 + "╣")
                
                # CPU
                print(f"║ 🔴 CPU:                                                            ║")
                print(f"║    Uso Actual:     {self.mostrar_barra(cpu_percent, 100, 40)}  ║")
                print(f"║    Promedio (1min):{self.mostrar_barra(cpu_promedio, 100, 38)}  ║")
                print(f"║    Cores:         {psutil.cpu_count(logical=False)} cores / {psutil.cpu_count(logical=True)} threads                              ║")
                print(f"║    Frecuencia:    {psutil.cpu_freq().current:.0f} MHz                             ║")
                
                # RAM
                print(f"║                                                                    ║")
                print(f"║ 🔵 MEMORIA RAM:                                                    ║")
                ram_usado = memory.used / (1024**3)
                ram_total = memory.total / (1024**3)
                print(f"║    Uso Actual:     {self.mostrar_barra(memory.percent, 100, 40)}  ║")
                print(f"║    Usado/Total:   {ram_usado:.1f}GB / {ram_total:.1f}GB                          ║")
                print(f"║    Disponible:    {memory.available / (1024**3):.1f}GB                               ║")
                
                # GPU
                print(f"║                                                                    ║")
                print(f"║ 🟢 GRÁFICA (Intel HD):                                             ║")
                print(f"║    VRAM: Compartida (512MB - 1GB recomendado)                     ║")
                print(f"║    Modo: Intel HD Graphics (Integrada)                            ║")
                
                # Temperatura
                if temp:
                    color_temp = "🟢" if temp < 60 else "🟡" if temp < 80 else "🔴"
                    print(f"║                                                                    ║")
                    print(f"║ {color_temp} TEMPERATURA CPU:                                                  ║")
                    print(f"║    {temp:.1f}°C {self.mostrar_barra(temp, 100, 40)}  ║")
                    if temp > 80:
                        print(f"║    ⚠️  ADVERTENCIA: Temperatura alta. Limpia ventiladores.        ║")
                
                # Disco
                print(f"║                                                                    ║")
                print(f"║ 💾 DISCO:                                                          ║")
                print(f"║    Uso:            {self.mostrar_barra(disk.percent, 100, 40)}  ║")
                
                # Procesos críticos
                print(f"║                                                                    ║")
                print(f"║ 📊 PROCESOS QUE CONSUMEN MÁS RECURSOS:                             ║")
                for i, proc in enumerate(procesos[:3], 1):
                    nombre_corto = proc['nombre'][:30]
                    print(f"║    {i}. {nombre_corto:<30} CPU: {proc['cpu']:>5.1f}% RAM: {proc['memoria']:>5.1f}%     ║")
                
                # Recomendaciones
                print(f"║                                                                    ║")
                print(f"║ 💡 RECOMENDACIONES:                                                ║")
                
                recomendaciones = []
                if cpu_percent > 80:
                    recomendaciones.append("   - CPU muy cargado: cierra programas en background")
                if memory.percent > 85:
                    recomendaciones.append("   - RAM casi llena: cierra Chrome/Firefox/Discord")
                if temp and temp > 85:
                    recomendaciones.append("   - Temperatura muy alta: limpia ventiladores")
                if disk.percent > 90:
                    recomendaciones.append("   - Disco casi lleno: elimina archivos temporales")
                
                if not recomendaciones:
                    recomendaciones.append("   - Tu PC está bien optimizado ✓")
                
                for rec in recomendaciones[:2]:
                    print(f"║{rec:<66}║")
                
                print("║                                                                    ║")
                print("╠" + "═" * 68 + "╣")
                print("║ Presiona CTRL+C para salir                                         ║")
                print("╚" + "═" * 68 + "╝")
                
                time.sleep(self.intervalo)
                
            except KeyboardInterrupt:
                print("\n\n✓ Monitor cerrado")
                break
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(1)
    
    def modo_juego(self, nombre_juego="Mi Juego"):
        """Modo especializado para monitoreo durante juego"""
        print(f"\n🎮 MONITOR EN MODO JUEGO: {nombre_juego}")
        print("Presiona CTRL+C para salir\n")
        
        tiempo_inicio = time.time()
        
        while True:
            try:
                self.limpiar_pantalla()
                
                cpu = psutil.cpu_percent(interval=0.1)
                memory = psutil.virtual_memory()
                temp = self._obtener_temperatura()
                
                tiempo_transcurrido = int(time.time() - tiempo_inicio)
                minutos = tiempo_transcurrido // 60
                segundos = tiempo_transcurrido % 60
                
                print(f"{'═' * 50}")
                print(f"🎮 MONITOR DE JUEGO: {nombre_juego}")
                print(f"⏱️  Tiempo: {minutos:02d}:{segundos:02d}")
                print(f"{'═' * 50}\n")
                
                print(f"CPU:     {cpu:>6.1f}% {self.mostrar_barra(cpu, 100, 25)}")
                print(f"RAM:     {memory.percent:>6.1f}% {self.mostrar_barra(memory.percent, 100, 25)}")
                if temp:
                    print(f"TEMP:    {temp:>6.1f}°C {self.mostrar_barra(temp, 100, 25)}")
                
                print(f"\nProcesos activos:")
                procesos = self._obtener_procesos_criticos()
                for proc in procesos[:5]:
                    print(f"  {proc['nombre'][:20]:<20} CPU: {proc['cpu']:>5.1f}%")
                
                print(f"\n{'═' * 50}")
                print("Presiona CTRL+C para salir")
                
                time.sleep(1)
                
            except KeyboardInterrupt:
                print("\n\n✓ Monitor de juego cerrado")
                break
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(1)


def main():
    """Función principal"""
    print("=" * 70)
    print("    MONITOR DE RENDIMIENTO - OPTIMIZADOR PC JUEGOS")
    print("=" * 70)
    print("\nModos disponibles:")
    print("  1. Dashboard completo (monitoreo continuo)")
    print("  2. Modo Juego (monitoreo durante juego)")
    print("  3. Salir")
    
    opcion = input("\nSelecciona una opción (1-3): ").strip()
    
    monitor = MonitorRendimiento(intervalo=1)
    
    if opcion == '1':
        monitor.mostrar_dashboard()
    elif opcion == '2':
        nombre_juego = input("Nombre del juego: ").strip() or "Mi Juego"
        monitor.modo_juego(nombre_juego)
    else:
        print("Saliendo...")


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
