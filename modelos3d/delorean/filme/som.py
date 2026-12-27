"""Som original da curta "88", todo sintetizado: python som.py saida.wav"""
import sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; D = 25.0; N = int(SR * D); t = np.arange(N) / SR; R = np.random.default_rng(8)
def fil(x, tipo, f, o=2): return sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x)
def env(p): return np.interp(t, [a for a, _ in p], [b for _, b in p])
def sobe(a, b): return np.clip((t - a) / (b - a), 0, 1)
L = np.zeros(N); Rr = np.zeros(N)
def poe(x, g=1., pan=0., t0=0.):
    i = int(t0 * SR); x = x[:N - i]; L[i:i + len(x)] += x * g * np.sqrt((1 - pan) / 2) * 1.414; Rr[i:i + len(x)] += x * g * np.sqrt((1 + pan) / 2) * 1.414
br = lambda n=N: R.standard_normal(n)
# chuva: chiado largo + pingos; abafada dentro do carro (7 a 13 s e nos cortes de painel); some no silêncio do 88
fora = env([(0, .5), (.4, 1), (6.98, 1), (7.02, .25), (12.98, .25), (13.02, 1), (18.44, 1), (18.47, .3), (19.10, .3), (19.14, 1), (19.70, 1), (19.72, .3), (19.98, .3), (20.0, .0), (20.48, .0), (20.52, .8), (21.3, .2), (22.2, .9), (24.4, .9), (25, 0)])
for p in (-.8, .8):
    c = fil(br(), 'highpass', 900) * .035 + fil(br(), 'bandpass', [250, 1200]) * .035; ab = fil(c, 'lowpass', 500); poe(c * np.clip(fora, 0, 1) + ab * (fora > 0) * .8 * (fora < .5), 1, p)
for _ in range(900):
    q = R.uniform(0, 24.5); k = int(.02 * SR); f = R.uniform(1500, 5200); x = np.sin(2 * np.pi * f * np.arange(k) / SR) * np.exp(-np.arange(k) / SR * 260); poe(x, .03 * R.uniform(.2, 1) * np.interp(q, t[::480], fora[::480]), R.uniform(-.9, .9), q)
# motor: harmônicos de rotação com trocas de marcha
rot = env([(0, 14), (.7, 15), (.85, 60), (1.3, 88), (2.5, 92), (2.55, 48), (4, 86), (4.05, 58), (7, 92), (7.1, 66), (10, 88), (13, 100), (13.1, 78), (15.5, 104), (18, 122), (20, 140), (25, 140)])
fa = 2 * np.pi * np.cumsum(rot) / SR; m = sum(np.sin(fa * h + i) / h ** .85 for i, h in enumerate((.5, 1, 1.5, 2, 3, 4, 5, 6, 8))); m = np.tanh(m * 1.3 + .25 * fil(br(), 'lowpass', 900) * 2); gm = env([(0, .0), (.25, .10), (.7, .12), (.9, .30), (2.5, .30), (2.55, .34), (7, .30), (7.05, .13), (10, .11), (13, .08), (13.05, .26), (18, .34), (20, .38), (20.01, 0), (25, 0)])
poe(fil(m, 'lowpass', 2600) * gm * .55)
# pneu cantando
sq = env([(0, 760), (.8, 760), (1.4, 980), (2.6, 900)]) + 22 * np.sin(2 * np.pi * 31 * t); g = env([(0, 0), (.78, 0), (.9, 1), (2.1, .8), (2.8, 0), (25, 0)]); ph = 2 * np.pi * np.cumsum(sq) / SR; poe((np.sin(ph) + .5 * np.sin(2.01 * ph) + .3 * np.sin(3.02 * ph)) * g * .045 + fil(br(), 'bandpass', [600, 3000]) * g * .06, 1, .2)
# vento e passagem dos postes
poe(fil(br(), 'bandpass', [180, 800]) * env([(0, 0), (3.5, .02), (4, .10), (7, .13), (7.05, .03), (13, .03), (13.05, .16), (20, .26), (20.01, 0), (25, 0)]))
for q, p in ((4.35, -.6), (5.3, .6), (6.0, -.5), (6.7, .5), (16.1, -.7), (17.0, .7), (17.6, -.7)):
    k = int(.5 * SR); poe(fil(br(k), 'bandpass', [300, 2200]) * np.hanning(k) ** 2, .16, p, q - .25)
# lanternas, bipes dos mostradores, tique do velocímetro
def bip(f, d, dec=9): k = int(d * SR); x = np.arange(k) / SR; return (np.sin(2 * np.pi * f * x) + .3 * np.sign(np.sin(2 * np.pi * f * x))) * np.exp(-x * dec) * np.minimum(1, x * 800)
poe(bip(180, .12, 40), .25, 0, 2.66)
for i, q in enumerate((7.35, 7.85, 8.35)): poe(bip((880, 1108.7, 1318.5)[i], .35), .15, (-.3, 0, .3)[i], q); poe(bip(90, .15, 30), .3, 0, q)
for i in range(11): poe(bip(1900, .03, 120), .10, .2, 9 + i / 10)
for q in (18.79, 19.708): poe(bip(1480, .2, 14), .16, 0, q)
# capacitor: mesma fase do desenho (1,4u + 1,05u²)
u = np.clip(t - 10, 0, 3); fc = (1.4 * u + 1.05 * u * u); pu = (.5 - .5 * np.cos(2 * np.pi * fc)) ** 1.6; g = env([(0, 0), (9.99, 0), (10.02, .5), (13, 1), (13.02, 0), (25, 0)]); tom = 2 * np.pi * np.cumsum(110 + 70 * u / 3) / SR
poe((np.sin(tom) + .6 * np.sin(2 * tom) + .35 * np.sin(5.01 * tom)) * (.25 + pu) * g * .13); poe(fil(br(), 'bandpass', [2500, 7000]) * pu * g * .035)
# turbina: assobio subindo + jato
w = sobe(13.5, 15.2) ** 1.5; g = env([(0, 0), (13.5, 0), (14.6, .8), (18, 1), (20, 1.25), (20.01, 0), (25, 0)]); f = 300 + 1500 * w + 900 * sobe(15.5, 20); ph = 2 * np.pi * np.cumsum(f) / SR; poe((np.sin(ph) + .4 * np.sin(1.503 * ph) + .25 * np.sin(2.99 * ph)) * g * .045); poe(fil(br(), 'bandpass', [120, 1600]) * g * .11)
# raios
for q in np.concatenate([np.arange(16.5, 18, .11), np.arange(18, 18.4, .07), np.arange(19.42, 19.7, .05), np.arange(20.5, 21.1, .035)]):
    k = int(R.uniform(.03, .10) * SR); x = np.arange(k) / SR; z = fil(br(k), 'highpass', 1800) * np.exp(-x * 45) * (R.random(k) > .5) + .5 * np.sign(np.sin(2 * np.pi * 120 * x)) * np.exp(-x * 50); poe(z, .13 * R.uniform(.4, 1), R.uniform(-.9, .9), q + R.uniform(0, .04))
# música: pulso grave em ré menor, camadas entrando; 120 bpm
bt = .25; notas = [36.71, 36.71, 43.65, 36.71, 36.71, 34.65, 36.71, 32.70]
def baixo(f, d=.24): k = int(d * SR); x = np.arange(k) / SR; s = sum(np.sin(2 * np.pi * f * h * x) / h for h in range(1, 14)); return s * np.exp(-x * 9) * np.minimum(1, x * 300)
for i in range(int(20 / bt)):
    q = i * bt
    if q < 2.5: continue
    f = notas[(i // 8) % 8] * 2; g = .10 + .12 * min(1, (q - 2.5) / 15); g *= 1.25 if i % 4 == 0 else .8; poe(fil(baixo(f), 'lowpass', 350 + 2600 * (q / 20) ** 2), g, .25 * (-1) ** i, q)
def bumbo(): k = int(.45 * SR); x = np.arange(k) / SR; return np.sin(2 * np.pi * (46 * x + 9 * (1 - np.exp(-x * 28)))) * np.exp(-x * 8)
def chimbal(): k = int(.05 * SR); return fil(br(k), 'highpass', 7000) * np.exp(-np.arange(k) / SR * 90)
for q in np.arange(4, 7, 1.): poe(bumbo(), .45, 0, q)
for q in np.arange(9, 13, 1.): poe(bumbo(), .42, 0, q)
for q in np.arange(13, 18, .5): poe(bumbo(), .55, 0, q)
for q in np.arange(13, 20, .125): poe(chimbal(), .05 + .05 * (q > 15.5), .3 * np.sign(np.sin(q * 25)), q)
for q in (18, 18.458, 18.792, 19.125, 19.417, 19.708): poe(bumbo(), .8, 0, q); poe(fil(br(6000), 'bandpass', [800, 5000]) * np.exp(-np.arange(6000) / 900), .16, 0, q)
for f, a in ((73.42, 4), (87.31, 7), (110, 10), (146.83, 13), (174.61, 15.5), (220, 17)):      # cordas sintéticas
    g = np.where(t < 20, sobe(a, a + 2.5), 0) * (.5 + .5 * sobe(8, 20)); x = sum(np.sin(2 * np.pi * f * d * t + d * 9) for d in (.996, 1., 1.004)) + .4 * sum(np.sin(4 * np.pi * f * d * t) for d in (.997, 1.003)); poe(x * g * .020, 1, -.4 if int(f) % 2 else .4)
f = 200 * 2 ** (4 * sobe(16.5, 20) ** 1.3); poe(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.where(t < 20, sobe(16.5, 20) ** 2, 0) * .07); poe(fil(br(), 'highpass', 3000) * np.where(t < 20, sobe(17, 20) ** 3, 0) * .10)
# 88: silêncio com um "ping", sucção, estrondo
poe(bip(2093, 1.0, 4), .10, 0, 20.02); k = int(.42 * SR); poe(fil(br(k), 'bandpass', [400, 6000]) * np.linspace(0, 1, k) ** 4, .5, 0, 20.72)
k = int(3.6 * SR); x = np.arange(k) / SR; b = np.sin(2 * np.pi * (30 * x + 14 * (1 - np.exp(-x * 9)))) * np.exp(-x * 1.7) + fil(br(k), 'lowpass', 260) * np.exp(-x * 2.2) * 2.2 + fil(br(k), 'bandpass', [500, 5000]) * np.exp(-x * 7) * .7; poe(np.tanh(b * 1.5), .85, 0, 21.14)
# fogo e nota final
g = env([(0, 0), (21.4, 0), (21.7, 1), (23, .7), (24.4, .5), (25, 0)]); poe(fil(br(), 'bandpass', [90, 700]) * g * .13)
for _ in range(260):
    q = 21.6 + 3.2 * R.random(); k = int(.012 * SR); poe(fil(br(k), 'highpass', 1200) * np.exp(-np.arange(k) / SR * 400), .22 * R.random() ** 2 * np.interp(q, t[::480], g[::480]), R.uniform(-.8, .8), q)
g = env([(0, 0), (21.6, 0), (22.6, 1), (24.2, .8), (25, 0)])
for f in (36.71, 73.42, 110, 146.83): poe(np.sin(2 * np.pi * f * t) * g * .045)
# reverberação curta, limite
ir = R.standard_normal(int(1.4 * SR)) * np.exp(-np.arange(int(1.4 * SR)) / SR * 5); ir /= np.sqrt((ir ** 2).sum()); sai = []
for c in (L, Rr): c = fil(c, 'highpass', 26); sai.append(c + .10 * fftconvolve(c, ir)[:N])
y = np.stack(sai, 1); corta = ((t >= 20.0) & (t < 20.5)); y *= env([(0, 0), (.05, 1), (24.6, 1), (25, 0)])[:, None]; y = np.tanh(y / np.abs(y).max() * 1.9); wavfile.write(sys.argv[1], SR, (y * .8 * 32767).astype(np.int16))
