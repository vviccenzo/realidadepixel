"""Teste de flashes do edit-kit (mesma conta de edit.py), a 24 q/s: python flashes.py video.mp4. É uma aproximação nossa, não um laudo."""
import sys, subprocess, numpy as np
F = 24; b = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', 'scale=54:96:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
L = (np.frombuffer(b, np.uint8).reshape(-1, 96 * 54) / 255.) ** 2.2; n, p = L.shape; U = np.zeros((n, p), bool); D = U.copy(); d = np.zeros(p, int); lo = L[0].copy(); hi = L[0].copy()
for i in range(1, n):
    x = L[i]; u = (d <= 0) & (x - lo >= .1) & (lo < .8); v = (d >= 0) & (hi - x >= .1) & (x < .8) & ~u; U[i] = u; D[i] = v; hi = np.where(u, x, np.where(v, x, np.maximum(hi, x))); lo = np.where(v, x, np.where(u, x, np.minimum(lo, x))); d = np.where(u, 1, np.where(v, -1, d))
c = np.cumsum(np.vstack([np.zeros((1, p), int), U | D]), 0); A = np.array([((c[min(n, i + F)] - c[i]) // 2 > 3).mean() for i in range(n)]); ev = []
for i in range(1, n):
    for q, M in ((1, U), (-1, D)):
        if M[max(0, i - 1):i + 1].any(0).mean() >= .25 and not (ev and ev[-1][1] == q): ev.append((i, q))
fl = max([(len([1 for j, _ in ev if i <= j < i + F]) // 2, round(i / F, 2)) for i, _ in ev] or [(0, 0)])
print(f'flashes em 1 s (limite 3): {fl[0]} em {fl[1]} s | area que pisca mais de 3x por segundo (limite 25%): {A.max() * 100:.0f}% em {A.argmax() / F:.1f} s | ' + ('PASSOU' if fl[0] <= 3 and A.max() <= .25 else 'REPROVADO'))
