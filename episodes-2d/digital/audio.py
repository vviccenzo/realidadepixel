import json, subprocess, som2, musica2
ST = json.load(open('scenes.json')); D = ST['_end']
SEGS = [(0, ST['usina'], 'hook'), (ST['usina'], ST['bacteria'], 'ch1'), (ST['bacteria'], ST['telhado'], 'ch2'),
        (ST['telhado'], ST['placar'], 'ladder'), (ST['placar'], ST['piada'], 'verdict'), (ST['piada'], D, 'ch3')]
SIL = [(54.9, 55.6)]
EV = [(0.0, 'holo', 0.2), (2.2, 'bounce', 0.3), (2.9, 'bounce', 0.3), (3.6, 'bounce', 0.3), (ST['usina'], 'whoosh', 0), (ST['usina'], 'stamp', 0),
      (9.8, 'zap', 0.3), (10.6, 'zap', 0.3), (11.5, 'zap', 0.3), (15.2, 'stamp', -0.2), (16.4, 'fail', 0), (16.6, 'squeak', -0.2),
      (ST['dna'], 'whoosh', 0), (21.6, 'scan', 0.2), (24.3, 'seal', 0), (27.0, 'fail', 0),
      (ST['bacteria'], 'whoosh', 0), (ST['bacteria'], 'stamp', 0), (32.2, 'scan', 0.2), (34.1, 'stamp', 0.1), (36.1, 'seal', 0.3),
      (ST['servidor'], 'whoosh', 0), (40.4, 'holo', 0.2), (44.0, 'seal', 0.2), (46.0, 'fail', 0), (48.7, 'squeak', -0.2),
      (ST['telhado'], 'whoosh', 0), (52.3, 'zap', 0), (52.4, 'holo', 0), (53.6, 'zap', 0), (53.7, 'avalanche', 0), (54.9, 'shatter', 0), (55.0, 'fail', 0), (56.0, 'cough', -0.2),
      (ST['placar'], 'whoosh', 0), (59.8, 'fail', 0.2), (61.0, 'stamp', 0.2), (63.0, 'stamp', 0.2), (65.0, 'fail', 0.2), (66.4, 'seal', 0),
      (ST['piada'], 'whoosh', 0)] + [(ST['piada'] + 0.3 + k * 1.2, 'squeak', -0.3) for k in range(5)] + [(73.0, 'holo', -0.3), (73.6, 'gulp', -0.3), (75.2, 'laugh', 0)]
som2.MUSIC = False; som2.build(D, SEGS, SIL, EV, D - 0.3)
musica2.build(D, SEGS, SIL, (ST['telhado'] + 1.5, 54.9), D - 0.3, 'musica.wav')
def run(c): return subprocess.run(c, capture_output=True, text=True).stderr
mix = lambda g: ['ffmpeg', '-y', '-v', 'info', '-i', 'musica.wav', '-i', 'som2.wav', '-filter_complex',
    f'[0]volume=-13dB[m];[1]volume=-8dB[s];[m][s]amix=inputs=2:normalize=0,volume={g}dB,aresample=192000,alimiter=limit=0.75:attack=2:release=60:level=false,aresample=48000[o]',
    '-map', '[o]', '-ar', '48000', '-ac', '2', 'mix.wav']
def meas():
    e = run(['ffmpeg', '-i', 'mix.wav', '-af', 'loudnorm=print_format=summary', '-f', 'null', '-'])
    I = float([l for l in e.splitlines() if 'Input Integrated' in l][0].split()[-2]); TP = float([l for l in e.splitlines() if 'Input True Peak' in l][0].split()[-2]); return I, TP
g = 0.0
for it in range(6):
    run(mix(g)); I, TP = meas(); print(g, I, TP)
    if abs(I + 14) < 0.3 and TP <= -1: break
    g += -14 - I
