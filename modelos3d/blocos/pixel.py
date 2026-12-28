"""Filtro pixel da série sobre um vídeo pronto: 360x640, 48 cores, pontilhado, ampliado 3x. python pixel.py entra.mp4 sai.mp4"""
import sys, subprocess, numpy as np
from scipy.cluster.vq import kmeans2
from scipy.spatial import cKDTree
W, H = 360, 640; a, b = sys.argv[1:3]; raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a, '-vf', f'scale={W}:{H}:flags=area,eq=contrast=1.06:saturation=1.08', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; X = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
# paleta única para o vídeo inteiro (não treme); cores raras, como a mecha e o crachá, pesam mais
rg = np.random.default_rng(1); s = X[::6].reshape(-1, 3); q, i = np.unique(s // 12, axis=0, return_index=True); am = np.vstack([s[rg.integers(0, len(s), 24000)], np.repeat(s[i], 4, 0)]).astype(float); P = np.clip(np.round(kmeans2(am, 48, iter=30, minit='++', seed=3)[0]), 0, 255).astype(np.uint8)
B = np.array([[0, 2], [3, 1]]); B = np.block([[4 * B, 4 * B + 2], [4 * B + 3, 4 * B + 1]]); D = np.tile((B + .5) / 16 - .5, (H // 4, W // 4))[..., None] * 15; K = cKDTree(P.astype(float))
o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', a, '-map', '0:v', '-map', '1:a', '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', b], stdin=subprocess.PIPE)
for f in X: o.stdin.write(P[K.query((f + D).reshape(-1, 3), workers=-1)[1]].reshape(H, W, 3).tobytes())
o.stdin.close(); o.wait()
