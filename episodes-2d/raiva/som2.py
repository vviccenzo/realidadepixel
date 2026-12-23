"""Trilha estéreo com arco + efeitos por evento (regras de som). Melodia e ritmo entre 200 Hz e 5 kHz."""
import numpy as np, wave, math
SR = 48000
BUILD = (52.8, 54.0)
MUSIC = True
def note(m): return 440 * 2 ** ((m - 69) / 12)
def env(n, a=0.004, d=0.18):
    k = np.arange(n) / SR; return np.minimum(1, k / a) * np.exp(-k / d)
def osc(kind, f, n, duty=0.5):
    t = np.arange(n) / SR; ph = (t * f) % 1
    if kind == 'sq': return np.where(ph < duty, 1.0, -1.0)
    if kind == 'tri': return 2 * np.abs(2 * ph - 1) - 1
    if kind == 'saw': return 2 * ph - 1
    return np.sin(2 * np.pi * f * t)
def hp(x, a=0.995):   # passa-alta simples (tira grave)
    y = np.zeros_like(x); prev = 0; px = 0
    for i in range(0, len(x), 1): pass
    return x - np.convolve(x, np.ones(64) / 64, 'same')

def build(dur, segs, silences, events, final_t):
    n = int(dur * SR); L = np.zeros(n); R = np.zeros(n)
    def add(sig, t0, pan=0.0, g=1.0):
        i0 = int(t0 * SR)
        if i0 >= n or i0 < 0: return
        m = min(len(sig), n - i0)
        L[i0:i0 + m] += sig[:m] * g * (1 - max(0, pan)); R[i0:i0 + m] += sig[:m] * g * (1 + min(0, pan))
    beat = 0.6; step = beat / 2
    # frígio em Mi (E F G A B C D): tema do deserto
    theme = [64, 65, 67, 65, 64, 62, 64, -1, 64, 65, 67, 71, 69, 67, 65, 64]
    var = {'hook': (0, 'sq', 0.25), 'ch1': (2, 'sq', 0.5), 'ch2': (5, 'tri', 0.5), 'ch3': (-2, 'sq', 0.125), 'verdict': (0, 'sq', 0.25)}
    chords = [[52, 56, 59], [53, 57, 60], [55, 59, 62], [53, 57, 60]]
    rng = np.random.default_rng(2)
    nst = int(dur / step)
    def chap(t):
        for (a, b, c) in segs:
            if a <= t < b: return c
        return 'verdict'
    for i in range(nst if MUSIC else 0):
        t = i * step
        if any(a <= t < b for a, b in silences): continue
        if t >= final_t: break
        c = chap(t); tr, wave_, duty = var[c]
        build_k = 1.0
        if BUILD[0] <= t < BUILD[1]: build_k = 1.0 + (t - BUILD[0]) / (BUILD[1] - BUILD[0])   # crescimento antes do veredito
        # melodia (oitava 5-6, 330-1300 Hz)
        m = theme[i % 16]
        if m > 0:
            nn = int(step * 0.9 * SR)
            sig = osc(wave_, note(m + 12 + tr), nn, duty) * env(nn, 0.003, 0.14)
            add(sig * 0.10 * build_k, t, pan=-0.25)
        # contracanto / arpejo (oitava acima, 600-2500 Hz)
        ch = chords[(i // 8) % 4]
        a = ch[i % 3] + 24 + tr
        nn = int(step * 0.5 * SR)
        add(osc('sq', note(a), nn, 0.125) * env(nn, 0.002, 0.05) * 0.045 * build_k, t, pan=0.35)
        # baixo leve (apoio)
        if i % 2 == 0:
            nn = int(step * 1.6 * SR)
            add(osc('tri', note(ch[0] - 12 + tr), nn) * env(nn, 0.004, 0.2) * 0.07, t)
        # ritmo: chimbal e caixa (ruído filtrado, 2-6 kHz) + bumbo curto
        nn = int(0.03 * SR)
        hh = rng.uniform(-1, 1, nn); hh = hh - np.convolve(hh, np.ones(6) / 6, 'same')
        add(hh * env(nn, 0.001, 0.01) * 0.12, t, pan=0.2)
        if i % 4 == 2:
            nn = int(0.1 * SR); sn = rng.uniform(-1, 1, nn); sn = sn - np.convolve(sn, np.ones(4) / 4, 'same')
            add(sn * env(nn, 0.001, 0.04) * 0.16, t)
        if i % 4 == 0:
            nn = int(0.08 * SR); tt = np.arange(nn) / SR
            add(np.sin(2 * np.pi * (180 + 300 * np.exp(-tt * 40)) * tt) * env(nn, 0.001, 0.04) * 0.25, t)
        if build_k > 1 and i % 1 == 0:
            nn = int(0.05 * SR); sn = rng.uniform(-1, 1, nn)
            add(sn * env(nn, 0.001, 0.02) * 0.08 * build_k, t + step / 2)
    # acorde final que resolve (tônica)
    for m in ((64, 67, 71, 76) if MUSIC else ()):
        nn = int(1.2 * SR)
        add(osc('sq', note(m), nn, 0.25) * env(nn, 0.005, 0.5) * 0.06, final_t)
    # efeitos
    def fx(kind):
        if kind == 'whoosh':
            nn = int(0.4 * SR); s = rng.uniform(-1, 1, nn); s = s - np.convolve(s, np.ones(8) / 8, 'same')
            return s * np.sin(np.linspace(0, np.pi, nn)) * 0.25
        if kind == 'catch':
            nn = int(0.12 * SR); tt = np.arange(nn) / SR
            return (np.sin(2 * np.pi * 420 * tt) * 0.5 + rng.uniform(-1, 1, nn) * 0.4) * env(nn, 0.001, 0.03) * 0.6
        if kind == 'seal':
            nn = int(0.5 * SR); return (osc('sq', 1046, nn, 0.25) + osc('sq', 1568, nn, 0.25)) * env(nn, 0.002, 0.16) * 0.09
        if kind == 'holo':
            nn = int(0.35 * SR); tt = np.arange(nn) / SR
            return osc('sq', 1, nn) * 0 + np.sign(np.sin(2 * np.pi * np.cumsum(700 + 1600 * tt / tt[-1]) / SR)) * env(nn, 0.01, 0.2) * 0.06
        if kind == 'zap':
            nn = int(0.22 * SR); tt = np.arange(nn) / SR
            return np.sign(np.sin(2 * np.pi * np.cumsum(2400 * np.exp(-tt * 9) + 300) / SR)) * env(nn, 0.001, 0.1) * 0.12
        if kind == 'squeak':
            nn = int(0.12 * SR); tt = np.arange(nn) / SR
            return np.sin(2 * np.pi * np.cumsum(1800 + 900 * np.sin(tt * 60)) / SR) * env(nn, 0.002, 0.06) * 0.15
        if kind == 'gulp':
            nn = int(0.25 * SR); tt = np.arange(nn) / SR
            return np.sin(2 * np.pi * np.cumsum(500 - 260 * tt / tt[-1]) / SR) * env(nn, 0.005, 0.1) * 0.3
        if kind == 'bounce':
            nn = int(0.15 * SR); tt = np.arange(nn) / SR
            return osc('tri', 1, nn) * 0 + np.sin(2 * np.pi * np.cumsum(900 + 500 * tt / tt[-1]) / SR) * env(nn, 0.002, 0.06) * 0.15
        if kind == 'scan':
            nn = int(0.8 * SR); tt = np.arange(nn) / SR
            return osc('sq', 1, nn) * 0 + np.sign(np.sin(2 * np.pi * (1200 + 300 * np.sin(tt * 30)) * tt)) * env(nn, 0.02, 0.5) * 0.04
        if kind == 'fail':
            nn = int(0.4 * SR); return osc('saw', 220, nn) * env(nn, 0.002, 0.25) * 0.15 + osc('sq', 233, nn, 0.5) * env(nn, 0.002, 0.25) * 0.08
        if kind == 'stamp':
            nn = int(0.3 * SR); tt = np.arange(nn) / SR
            return (np.sin(2 * np.pi * (200 + 240 * np.exp(-tt * 30)) * tt) + rng.uniform(-1, 1, nn) * 0.3 * np.exp(-tt * 60)) * env(nn, 0.001, 0.12) * 0.55
        if kind == 'shatter':
            nn = int(0.5 * SR); s = rng.uniform(-1, 1, nn); s = s - np.convolve(s, np.ones(3) / 3, 'same')
            return s * env(nn, 0.001, 0.15) * 0.3
        if kind == 'avalanche':
            nn = int(1.0 * SR); s = rng.uniform(-1, 1, nn); s = s - np.convolve(s, np.ones(30) / 30, 'same') * 0.5
            return s * np.sin(np.linspace(0, np.pi, nn)) * 0.28
        if kind == 'cough':
            nn = int(0.12 * SR); s = rng.uniform(-1, 1, nn); return s * env(nn, 0.002, 0.04) * 0.25
        if kind == 'laugh':
            out = np.zeros(int(0.6 * SR))
            for j in range(4):
                nn = int(0.09 * SR); seg = osc('sq', 1300 - j * 80, nn, 0.25) * env(nn, 0.002, 0.04) * 0.09
                out[int(j * 0.13 * SR):int(j * 0.13 * SR) + nn] += seg
            return out
        if kind == 'step':
            nn = int(0.06 * SR); s = rng.uniform(-1, 1, nn); s = s - np.convolve(s, np.ones(3) / 3, 'same'); return s * env(nn, 0.001, 0.02) * 0.2
        if kind == 'toss':
            nn = int(0.1 * SR); tt = np.arange(nn) / SR; return np.sin(2 * np.pi * np.cumsum(600 + 900 * tt / tt[-1]) / SR) * env(nn, 0.002, 0.05) * 0.08
        return np.zeros(10)
    # padrão v2: hierarquia. Momentos grandes (4º item 'big') sobem; cliques miúdos descem.
    PEQ = {'step', 'scan', 'holo', 'toss', 'squeak', 'cough', 'gulp', 'seal'}
    for ev in events:
        t0, kind, pan = ev[:3]
        g = 1.5 if (len(ev) > 3 and ev[3] == 'big') else (0.45 if kind in PEQ else 0.8)
        add(fx(kind), t0, pan, g)
    st = np.stack([L, R], 1)
    st = np.tanh(st * 1.3) * 0.8
    w = wave.open('som2.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(st, -1, 1) * 32000).astype(np.int16).tobytes()); w.close()
