"""Som original do teste de blocos: python som.py saida.wav (tudo sintetizado)"""
import sys, numpy as np, blocos as B
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; D = B.N / B.FPS; n = int(SR * D); mix = np.zeros(n + SR * 2); rg = np.random.default_rng(4)
t_ = lambda d: np.arange(int(SR * d)) / SR
def fil(x, a, b=None): return sosfilt(butter(2, [a, b] if b else a, 'bandpass' if b else 'lowpass', fs=SR, output='sos'), x)
def poe(x, t, g=1.): i = int(t * SR); mix[i:i + len(x)] += x[:max(0, len(mix) - i)] * g
def tom(f0, f1, d, dec=8, forma='sen'):
    t = t_(d); f = f0 * (f1 / f0) ** (t / d); p = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(p) if forma == 'sen' else np.tanh(3 * np.sin(p)) * .6 if forma == 'quad' else 2 / np.pi * np.arcsin(np.sin(p)); return x * np.exp(-t * dec) * np.minimum(1, t * 400)
def plast(f, d=.12): t = t_(d); return (np.sin(2 * np.pi * f * t) + .6 * np.sin(2 * np.pi * f * 2.41 * t) + .35 * np.sin(2 * np.pi * f * 4.1 * t)) * np.exp(-t * 48) + fil(rg.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 120) * .7
# música: baixo e melodia de bloquinhos, 150 bpm, para seca na pancada
b = 60 / 150 / 2; hz = lambda m: 440 * 2 ** ((m - 69) / 12); mel = [72, 76, 79, 76, 81, 79, 76, 72, 74, 77, 81, 77, 84, 81, 79, 76, 72, 76, 79, 84]; bx = [48, 48, 53, 53, 55]
for i in range(17):
    t = i * b
    if t < B.HIT - .02:
        poe(tom(hz(mel[i]), hz(mel[i]), .22, 13, 'tri'), t, .20); poe(tom(hz(mel[i] + 12), hz(mel[i] + 12), .12, 26), t, .05)
        if i % 2 == 0: poe(tom(hz(bx[i // 4]), hz(bx[i // 4]), .3, 7, 'quad'), t, .15); poe(tom(150, 45, .16, 20), t, .34)
        else: x = rg.standard_normal(int(.07 * SR)); poe(fil(x, 5000, 12000) * np.exp(-t_(.07) * 60), t, .13)
# passos: um por contato do pé
for k in range(0, 12):
    t = (k * .5 + .25 - .06) / 2.55
    if 0 < t < B.PULO - .03: poe(plast(230 + 30 * (k % 2)), t, .34)
poe(tom(280, 900, .30, 6), B.PULO, .24); poe(fil(rg.standard_normal(int(.5 * SR)), 500, 2500) * np.sin(np.pi * t_(.5) / .5) ** 2, B.PULO + .05, .10)
poe(plast(170, .2), B.POUSO, .55); poe(tom(120, 50, .2, 16), B.POUSO, .4)
t = t_(.45); poe((np.sin(2 * np.pi * np.cumsum(1250 + 60 * np.sin(2 * np.pi * 31 * t) - 500 * t) / SR) * .5 + fil(rg.standard_normal(len(t)), 900, 3000) * .5) * np.sin(np.pi * t / .45) ** .7, 1.68, .13)       # freada
for h, m in ((2.40, 79), (2.75, 83), (3.09, 86)): [poe(tom(hz(m + j) * .97, hz(m + j), .22, 9, 'tri'), h, .13) for j in (0, 4, 7)]; poe(plast(260), min(h + .26, 3.27), .28 if h < 3.05 else 0)       # comemoração
t = t_(.68); poe(fil(rg.standard_normal(len(t)), 140, 700) * (t / .68) ** 2.2, B.HIT - .68, .75)            # bola chegando
poe(tom(330, 70, .42, 7), B.HIT, .85); poe(tom(900, 200, .15, 22, 'quad'), B.HIT, .28); poe(fil(rg.standard_normal(int(.12 * SR)), 300, 5000) * np.exp(-t_(.12) * 40), B.HIT, .7); poe(np.sin(2 * np.pi * 190 * t_(.7) * (1 + .02 * np.sin(2 * np.pi * 9 * t_(.7)))) * np.exp(-t_(.7) * 5), B.HIT, .22)
t = t_(B.CAI - B.HIT); poe(np.sin(2 * np.pi * np.cumsum(1300 * np.exp(-t * 1.6)) / SR) * np.minimum(1, t * 12), B.HIT + .02, .13)       # assobio da queda
poe(tom(140, 42, .35, 10), B.CAI, .8); poe(fil(rg.standard_normal(int(.2 * SR)), 200, 3500) * np.exp(-t_(.2) * 26), B.CAI, .55)
for k, (x, y, h, r, T1, v) in B.FIM.items():
    if k == 'peD': continue
    f = {'tronco': 150, 'cabeca': 190}.get(k, 300 + 45 * (hash(k[0]) % 5 if 0 else len(k)) + 40 * abs(v)); poe(plast(f, .15), B.CAI + T1, .34); poe(plast(f * 1.12), B.CAI + T1 + .26, .24); poe(plast(f * 1.2), B.CAI + T1 + .39, .10)
for b_ in (4.80, 4.93): poe(tom(1500, 1900, .05, 40), b_, .10)
t = t_(.36); poe(np.sin(2 * np.pi * np.cumsum(1500 - 1700 * t) / SR) * np.minimum(1, t * 8), B.QUICA - .36, .07)
poe(plast(520, .25), B.QUICA, .7); poe(tom(1050, 1020, .5, 8), B.QUICA, .30); poe(plast(330), B.QUICA + .40, .30); poe(plast(360), B.QUICA + .53, .14)
for i, m in enumerate((67, 66, 65)): x = tom(hz(m), hz(m) * (.94 if i == 2 else 1), .15 if i < 2 else .42, 2 if i < 2 else 4, 'quad'); poe(fil(x, 1500), 5.52 + i * .16, .15)      # trombone triste
x = mix[:n]; rv = np.zeros(n)
for d, g in ((.031, .14), (.047, .10), (.071, .07)): i = int(d * SR); rv[i:] += x[:-i] * g
x = np.tanh((x + rv) * 1.5); x[-1200:] *= np.linspace(1, 0, 1200); wavfile.write(sys.argv[1], SR, (np.stack([x, x], 1) / abs(x).max() * .766 * 32767).astype(np.int16))
