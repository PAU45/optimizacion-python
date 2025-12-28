import os
import sys
import statistics
import time

HOSTS = [
    '8.8.8.8',      # Google DNS
    '1.1.1.1',      # Cloudflare DNS
    'steamcommunity.com',
]
COUNT = 10
TIMEOUT = 2000  # ms


def ping(host, count=COUNT, timeout=TIMEOUT):
    rtts = []
    lost = 0
    for _ in range(count):
        # Windows ping: -n count, -w timeout(ms)
        # We send 1 packet per iteration for fine-grained stats
        cmd = f'ping {host} -n 1 -w {timeout}'
        proc = os.popen(cmd)
        out = proc.read()
        proc.close()
        # Parse time=XXms
        ms = None
        for line in out.splitlines():
            line = line.strip()
            if 'Tiempo=' in line or 'tiempo=' in line or 'time=' in line or 'Average' in line:
                # Spanish/English formats
                for token in line.replace('=', ' ').replace('<', ' ').split():
                    if token.endswith('ms'):
                        val = token.replace('ms', '')
                        try:
                            ms = float(val)
                        except:
                            pass
                break
        if ms is None:
            lost += 1
        else:
            rtts.append(ms)
        time.sleep(0.1)
    return rtts, lost

def tcp_probe(host, port=443, count=COUNT, timeout_ms=2000):
    import socket
    rtts = []
    lost = 0
    for _ in range(count):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(timeout_ms / 1000.0)
            start = time.perf_counter()
            s.connect((host, port))
            s.close()
            ms = (time.perf_counter() - start) * 1000.0
            rtts.append(ms)
        except Exception:
            lost += 1
        time.sleep(0.1)
    return rtts, lost


def summarize(host, rtts, lost, count):
    if rtts:
        avg = statistics.mean(rtts)
        med = statistics.median(rtts)
        stdev = statistics.pstdev(rtts)
    else:
        avg = med = stdev = float('nan')
    loss_pct = (lost / count) * 100.0
    return {
        'host': host,
        'count': count,
        'received': len(rtts),
        'lost': lost,
        'loss_pct': loss_pct,
        'avg_ms': avg,
        'median_ms': med,
        'jitter_ms': stdev,
    }


def recommend_lerp(avg_ms, jitter_ms, loss_pct):
    # Simple heuristic based on average ping and jitter/loss
    if loss_pct > 10 or jitter_ms > 30:
        ratio = 3
    elif avg_ms <= 40 and jitter_ms <= 15 and loss_pct <= 2:
        ratio = 1
    elif avg_ms <= 80 and jitter_ms <= 25 and loss_pct <= 5:
        ratio = 2
    else:
        ratio = 3
    lerp = ratio / 66.0
    return ratio, lerp


def main():
    print('\n========================================')
    print(' TEST DE RED PARA L4D2 (PING/JITTER/LOSS)')
    print('========================================\n')
    all_stats = []
    for host in HOSTS:
        print(f'Probando {host}...')
        rtts, lost = ping(host)
        # Fallback si ICMP bloqueado: medir latencia via TCP connect
        if len(rtts) == 0:
            rtts, lost = tcp_probe(host if host.replace('.', '').isdigit() else host.split(':')[0])
        stats = summarize(host, rtts, lost, COUNT)
        all_stats.append(stats)
        print(f"  packets: {stats['received']}/{stats['count']} recibidos, perdida {stats['loss_pct']:.1f}%")
        print(f"  ping medio: {stats['avg_ms']:.1f} ms, mediana: {stats['median_ms']:.1f} ms, jitter: {stats['jitter_ms']:.1f} ms\n")

    # Aggregate heuristic using the best host (lowest avg ms)
    valid = [s for s in all_stats if s['received'] > 0]
    if not valid:
        print('No fue posible medir ping (todo perdido). Revisa tu conexion.')
        return 1
    best = min(valid, key=lambda s: s['avg_ms'])
    ratio, lerp = recommend_lerp(best['avg_ms'], best['jitter_ms'], best['loss_pct'])

    print('========================================')
    print(' RECOMENDACION DE LERP PARA L4D2')
    print('========================================')
    print(f" Basado en el mejor host: {best['host']}")
    print(f" Ping medio: {best['avg_ms']:.1f} ms, Jitter: {best['jitter_ms']:.1f} ms, Perdida: {best['loss_pct']:.1f}%")
    print(f" -> cl_updaterate 66, cl_cmdrate 66")
    print(f" -> cl_interp_ratio {ratio}  (lerp ~ {lerp:.5f} s)")
    print(" -> cl_interp 0  (dejar que el motor derive desde ratio/updaterate)")
    print('\nConsejo: si notas microcortes o rubberbanding, sube ratio en 1.')
    print('Para servidores con reglas especificas, tus valores pueden ser forzados.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
