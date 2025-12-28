import os
import subprocess
import sys
import shutil
import ctypes

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def set_power_plan():
    # Set High Performance plan if available, else Ultimate Performance if present
    candidates = {
        "381b4222-f694-41f0-9685-ff5bb260df2e": "High performance",
        "e9a42b02-d5df-448d-aa00-03f14749eb61": "Ultimate Performance",
    }
    for guid, name in candidates.items():
        res = run(f"powercfg /L")
        if guid.lower() in res.stdout.lower():
            run(f"powercfg /S {guid}")
            return f"Power plan set: {name}"
    return "Power plan unchanged (candidate not found)"

def disable_xbox_game_bar():
    # Disable Xbox Game Bar and GameDVR
    cmds = [
        r'reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\GameDVR" /v AppCaptureEnabled /t REG_DWORD /d 0 /f',
        r'reg add "HKCU\\System\\GameConfigStore" /v GameDVR_Enabled /t REG_DWORD /d 0 /f',
        r'reg add "HKCU\\Software\\Microsoft\\GameBar" /v ShowStartupPanel /t REG_DWORD /d 0 /f',
        r'reg add "HKCU\\Software\\Microsoft\\GameBar" /v Enabled /t REG_DWORD /d 0 /f',
    ]
    out = []
    for c in cmds:
        res = run(c)
        out.append(res.returncode)
    return "Xbox Game Bar/GameDVR disabled" if all(code == 0 for code in out) else "Xbox Game Bar/GameDVR change partial"

def set_gpu_preference_valorant():
    # Set GPU preference to High Performance for VALORANT and RiotClientServices if supported
    # Windows stores per-app GPU preferences in HKCU\Software\Microsoft\DirectX\UserGpuPreferences
    apps = [
        r"C:\\Riot Games\\VALORANT\\live\\VALORANT.exe",
        r"C:\\Riot Games\\Riot Client\\RiotClientServices.exe",
    ]
    set_any = False
    for app in apps:
        if os.path.exists(app):
            cmd = fr'reg add "HKCU\\Software\\Microsoft\\DirectX\\UserGpuPreferences" /v "{app}" /t REG_SZ /d "GpuPreference=2;" /f'
            res = run(cmd)
            if res.returncode == 0:
                set_any = True
    return "GPU preference set (High Performance)" if set_any else "GPU preference skipped (executables not found)"

def clean_temp():
    paths = [os.environ.get("TEMP"), os.environ.get("TMP"), r"C:\\Windows\\Temp"]
    removed = 0
    for p in paths:
        if not p:
            continue
        if os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                for f in files:
                    fp = os.path.join(root, f)
                    try:
                        os.remove(fp)
                        removed += 1
                    except Exception:
                        pass
    return f"Temp files removed: {removed}"

def set_process_priority_hint():
    # Create a task to set priority to 'High' when VALORANT starts via PowerShell script
    script_path = os.path.join(os.getcwd(), "set_valorant_priority.ps1")
    script = (
        "$name = 'VALORANT';\n"
        "$p = Get-Process -Name $name -ErrorAction SilentlyContinue;\n"
        "if ($p) { $p.PriorityClass = 'High' }\n"
    )
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(script)
    return f"Priority helper created: {script_path}"

def main():
    if not is_admin():
        print("Se requieren permisos de administrador para aplicar todos los cambios.")
    results = []
    try:
        results.append(set_power_plan())
    except Exception as e:
        results.append(f"Power plan error: {e}")
    try:
        results.append(disable_xbox_game_bar())
    except Exception as e:
        results.append(f"Game Bar error: {e}")
    try:
        results.append(set_gpu_preference_valorant())
    except Exception as e:
        results.append(f"GPU pref error: {e}")
    try:
        results.append(clean_temp())
    except Exception as e:
        results.append(f"Temp clean error: {e}")
    try:
        results.append(set_process_priority_hint())
    except Exception as e:
        results.append(f"Priority hint error: {e}")

    print("\n".join(results))
    print("\nNotas:")
    print("- Vanguard limita cambios de servicios o kernel; evitamos ajustes que puedan provocar bloqueos.")
    print("- Ajusta configuraciones in-game: 1080p, sin VSync, FPS limit según tu monitor, sombras/efectos bajos.")
    print("- Configura panel NVIDIA/AMD: modo rendimiento, Low Latency/Anti-Lag, desactivar escalado si no lo usas.")

if __name__ == "__main__":
    main()
