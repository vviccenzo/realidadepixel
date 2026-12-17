"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import epR as R
from novo import W, ST, DURATION as D
S = ST
EV = [(0.0, 'whoosh', 0.3), (0.5, 'gulp', 0), (1.2, 'zap', 0), (1.4, 'whoosh', 0.4), (3.1, 'bounce', 0.3),
      (W('levar', 'gancho') + 0.4, 'stamp', 0.3), (W('levar', 'gancho') + 0.5, 'bounce', 0.3), (W('testar', 'gancho'), 'squeak', 0),
      (S['fruta'], 'seal', 0), (S['fruta'] + 1.8, 'gulp', 0), (S['fruta'] + 4.0, 'shatter', -0.2), (W('Pra', 'fruta'), 'holo', 0.2),
      (W('Pra', 'fruta') + 2.5, 'catch', 0.2), (W('Já', 'fruta'), 'stamp', 0.2), (W('Mas', 'fruta'), 'scan', 0.2),
      (W('E', 'fruta') + 0.5, 'step', 0), (W('Então', 'fruta') + 1.4, 'zap', 0.2), (W('Então', 'fruta') + 1.6, 'whoosh', 0.3),
      (S['esticar'], 'seal', 0), (W('E', 'esticar') + 0.8, 'whoosh', 0.3), (W('Só', 'esticar') + 0.8, 'fail', 0.2),
      (W('Com', 'esticar'), 'scan', 0.2), (W('Pra', 'esticar') + 0.9, 'bounce', 0.3), (W('Pra', 'esticar') + 1.2, 'cough', -0.2),
      (S['soco'], 'seal', 0)] + [(S['soco'] + k * 2.2 + 0.05, 'zap', 0.3) for k in range(int((W('E', 'soco') - S['soco']) / 2.2) + 1)] + [
      (W('E', 'soco'), 'step', 0), (W('E', 'soco') + 0.4, 'step', 0), (W('E', 'soco') + 0.8, 'step', 0),
      (W('Pra', 'soco'), 'whoosh', 0.3), (W('Pra', 'soco') + 0.9, 'fail', -0.2),
      (S['choque'], 'seal', 0), (S['choque'] + 1.5, 'scan', 0.3)] + [(W('Mas', 'choque') + k * 1.6, 'avalanche', 0) for k in range(int((W('E', 'choque', 1) - W('Mas', 'choque')) / 1.6) + 1)] + [
      (W('E', 'choque', 1), 'zap', -0.2), (W('E', 'choque', 1) + 0.5, 'zap', 0.2),
      (W('fruta', 'placar') + 0.5, 'stamp', 0.2), (W('Esticar', 'placar') + 0.5, 'stamp', 0.2), (W('Soco', 'placar') + 0.5, 'catch', 0.2), (W('Aguentar', 'placar') + 0.5, 'stamp', 0.2),
      (W('Veredito', 'placar'), 'fail', 0), (S['loop'] + 0.6, 'squeak', -0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['fruta'], 'hook'), (S['fruta'], S['esticar'], 'ch3'), (S['esticar'], S['soco'], 'ch1'), (S['soco'], S['choque'], 'ch2'), (S['choque'], S['placar'], 'ch3'),
        (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
