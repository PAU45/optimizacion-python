import os
import sys
import textwrap

# Paths relative to script or frozen EXE
BASE_DIR = os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else os.path.abspath(__file__))

OPT_DIR = BASE_DIR

def clear():
    os.system('cls')

def pause():
    os.system('pause')

def print_header(title):
    clear()
    print("\n========================================")
    print(f"{title}")
    print("========================================\n")

# --- On-demand resource writers ---
L4D2_AUTOEXEC_CONTENT = textwrap.dedent("""
// AUTOEXEC - Rendimiento y jugabilidad
fps_max 0
mat_vsync 0
r_shadows 0
r_lod -1
cl_detailfade 400
cl_detaildist 1200
cl_forcepreload 1
mat_queue_mode 2

// Red
rate 60000
cl_cmdrate 66
cl_updaterate 66
cl_interp 0.033
cl_interp_ratio 1

// Jugabilidad
fov_desired 90
sensitivity 2.5

// Audio
snd_mix_async 1
snd_async_fully_async 1

// Miscelaneo
func_break_max_pieces 0
r_worldlights 0
""")

MINECRAFT_JVM_ARGS = textwrap.dedent("""
-Xms2G -Xmx4G -XX:+UseG1GC -XX:MaxGCPauseMillis=100 -XX:+UseStringDeduplication -XX:+UnlockExperimentalVMOptions -XX:+ParallelRefProcEnabled -XX:+AlwaysPreTouch
""")

MINECRAFT_GUIDE = textwrap.dedent("""
Guia rapida de optimizacion Minecraft (8GB RAM):
1) Instala Fabric + Sodium + Lithium + Starlight (o OptiFine si prefieres)
2) En el Launcher: Instalaciones > tu perfil > Editar > Mas opciones > JVM Arguments
   Pega los argumentos recomendados (archivo minecraft_jvm_args.txt)
3) Asigna memoria: Xms=2G, Xmx=4G
4) En opciones graficas: desactiva VSync, nubes, sombras; usa Fast/Fancy segun gusto.
5) Usa resolucion 720p/900p si necesitas mas FPS.
""")

def write_file(name, content):
    path = os.path.join(OPT_DIR, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return path

# --- Actions ---

def run_optimizer():
    print_header('Optimizacion completa')
    try:
        import optimizador_pc_juegos as opt
        opt.OptimizadorPCJuegos().ejecutar_optimizacion_completa()
    except Exception as e:
        print('Error ejecutando optimizador:', e)
        print('Asegurate de tener Python con permisos y dependencias (psutil).')
    pause()

def run_monitor():
    print_header('Monitor de rendimiento')
    try:
        import monitor_rendimiento as mon
        mon.MonitorRendimiento().mostrar_dashboard()
    except Exception as e:
        print('Error ejecutando monitor:', e)
        print('Instala psutil si falta: pip install psutil')
    pause()

def l4d2_optimize():
    print_header('Left 4 Dead 2 - Autoexec')
    autoexec = write_file('autoexec.cfg', L4D2_AUTOEXEC_CONTENT)
    print('autoexec.cfg generado en:', autoexec)
    installer = os.path.join(OPT_DIR, 'Instalar_Autoexec.bat')
    if os.path.exists(installer):
        os.system(f'"{installer}"')
    else:
        print('No se encontro Instalar_Autoexec.bat. Copia manual al cfg del juego.')
    pause()

def minecraft_optimize():
    print_header('Minecraft - Optimizacion')
    jvm_path = write_file('minecraft_jvm_args.txt', MINECRAFT_JVM_ARGS)
    guide_path = write_file('MINECRAFT_OPTIMIZACION.md', MINECRAFT_GUIDE)
    print('Archivos creados:')
    print('-', jvm_path)
    print('-', guide_path)
    # Try launching official launcher
    launchers = [
        r"C:\\Program Files\\Minecraft Launcher\\MinecraftLauncher.exe",
        os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Programs', 'Minecraft Launcher', 'MinecraftLauncher.exe')
    ]
    started = False
    for exe in launchers:
        if exe and os.path.exists(exe):
            os.system(f'start "" "{exe}"')
            started = True
            break
    if not started:
        print('Abre el Launcher manualmente y coloca los JVM Args del archivo.')
    pause()

# --- Menu ---

def menu():
    while True:
        clear()
        print('========================================')
        print(' OPTIMIZADOR DE PC PARA VIDEOJUEGOS (EXE)')
        print(' i3 4ta Gen + 8GB RAM + iGPU')
        print('========================================\n')
        print('1) Optimizacion completa (Windows)')
        print('2) Monitor de rendimiento (CPU/GPU/RAM)')
        print('3) Left 4 Dead 2 (autoexec)')
        print('4) Minecraft (JVM + guia)')
        print('5) Salir')
        choice = input('\nSelecciona una opcion (1-5): ').strip()
        if choice == '1':
            run_optimizer()
        elif choice == '2':
            run_monitor()
        elif choice == '3':
            l4d2_optimize()
        elif choice == '4':
            minecraft_optimize()
        elif choice == '5':
            break
        else:
            print('Opcion invalida.')
            pause()

if __name__ == '__main__':
    menu()
