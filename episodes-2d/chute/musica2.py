"""Trilha mais calma: pads com acordes, baixo, arpejo suave com eco e bumbo leve (sem chimbal/caixa de chiptune)."""
import numpy as np, wave
from scipy.signal import lfilter
SR = 48000
def note(m): return 440 * 2 ** ((m - 69) / 12)
def build(dur, segs, silences, build_win, final_t, out):
    n = int(dur * SR); L = np.zeros(n); R = np.zeros(n)
    def add(sig, t0, pan=0.0, g=1.0):
        i0 = int(t0 * SR)
        if i0 >= n or i0 < 0: return
        m = min(len(sig), n - i0)
        L[i0:i0 + m] += sig[:m] * g * (1 - max(0, pan)); R[i0:i0 + m] += sig[:m] * g * (1 + min(0, pan))
    beat = 60 / 84; bar = beat * 4
    prog = {'calm': [(57, 'm'), (53, 'M'), (60, 'M'), (55, 'M')], 'tense': [(57, 'm'), (53, 'M'), (50, 'm'), (52, 'M')]}
    energy = {'hook': 1.0, 'ch1': 0.7, 'ch2': 0.6, 'ch3': 0.85, 'ladder': 0.8, 'verdict': 0.9}
    def chap(t):
        for a, b, c in segs:
            if a <= t < b: return c
        return 'verdict'
    def lp(x, fc):
        a = np.exp(-2 * np.pi * fc / SR); return lfilter([1 - a], [1, -a], x)
    nb = int(dur / bar) + 1
    rng = np.random.default_rng(3)
    for b in range(nb):
        t = b * bar
        if t >= final_t: break
        c = chap(t); e = energy[c]
        root, q = prog['tense' if c == 'verdict' else 'calm'][b % 4]
        chord = [root, root + (3 if q == 'm' else 4), root + 7]
        # pad
        nn = int((bar + 0.6) * SR); tt = np.arange(nn) / SR
        env = np.minimum(1, tt / 0.5) * np.minimum(1, np.maximum(0, (bar + 0.6 - tt) / 0.6))
        pad = np.zeros(nn)
        for m in chord:
            for d in (-0.003, 0.003):
                f = note(m) * (1 + d)
                pad += 2 * ((tt * f) % 1) - 1
        pad = lp(lp(pad, 900), 1400) * env * 0.05
        add(pad, t, pan=-0.2); add(pad, t + 0.012, pan=0.2)
        # baixo
        nn = int(bar * SR); tt = np.arange(nn) / SR
        bs = np.sin(2 * np.pi * note(root - 12) * tt) * np.exp(-tt / 1.6) * np.minimum(1, tt / 0.02)
        add(bs * 0.16, t)
        # arpejo em colcheias com eco
        for k in range(8):
            if e < 0.65 and k % 2: continue
            m = chord[[0, 1, 2, 1, 0, 2, 1, 2][k]] + 12
            nn = int(0.45 * SR); tt = np.arange(nn) / SR
            ph = (tt * note(m)) % 1
            sig = (2 * np.abs(2 * ph - 1) - 1) * np.exp(-tt / 0.18) * np.minimum(1, tt / 0.004)
            g = 0.05 * e
            pan = 0.35 if k % 2 else -0.35
            add(sig * g, t + k * beat / 2, pan)
            add(sig * g * 0.35, t + k * beat / 2 + beat * 0.75, -pan)
        # bumbo leve nos tempos 1 e 3
        for k in (0, 2):
            nn = int(0.25 * SR); tt = np.arange(nn) / SR
            kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt / 0.12)
            add(kick * 0.28 * e, t + k * beat)
    # crescimento antes do veredito
    a, b2 = build_win
    nn = int((b2 - a) * SR); tt = np.arange(nn) / SR
    sw = lp(rng.uniform(-1, 1, nn), 600) * (tt / (b2 - a)) ** 2 * 0.25
    add(sw, a)
    # acorde final
    nn = int(2.0 * SR); tt = np.arange(nn) / SR
    fin = sum(2 * ((tt * note(m)) % 1) - 1 for m in (57, 60, 64, 69))
    add(lp(fin, 1200) * np.exp(-tt / 0.9) * 0.06, final_t)
    # silêncios antes das revelações
    for s0, s1 in silences:
        i0, i1 = int(s0 * SR), int(s1 * SR); f = int(0.03 * SR)
        for X in (L, R):
            X[i0 - f:i0] *= np.linspace(1, 0, f); X[i0:i1] = 0; X[i1:i1 + f] *= np.linspace(0, 1, f)
    st = np.stack([L, R], 1); st /= max(1e-9, np.abs(st).max()) / 0.8
    w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
