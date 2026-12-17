"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import epE
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'whoosh', 0.2), (1.3, 'avalanche', -0.2), (1.5, 'whoosh', 0.4), (2.8, 'stamp', 0.2), (3.25, 'holo', 0.3), (3.4, 'zap', 0.2),
      (tO, 'whoosh', -0.2), (tO + 0.3, 'cough', 0), (W('testar', 'gancho'), 'squeak', 0),
      (S['agua'], 'seal', 0), (S['agua'] + 1.3, 'gulp', 0), (S['agua'] + 2.5, 'gulp', 0), (S['agua'] + 3.7, 'gulp', 0),
      (W('Na', 'agua'), 'holo', 0.2), (W('E', 'agua'), 'whoosh', 0.2), (W('E', 'agua') + 1.0, 'scan', 0.2), (W('Só', 'agua'), 'stamp', 0.1),
      (S['futuro'], 'seal', 0), (S['futuro'] + 1.5, 'scan', 0.2), (W('A', 'futuro', 1), 'fail', 0), (W('E', 'futuro'), 'whoosh', 0.2)] + [
      (W('E', 'futuro') + 1.9 + k * 2.2, 'catch', 0.1) for k in range(int((S['voz'] - W('E', 'futuro') - 2) / 2.2) + 1)] + [
      (S['voz'], 'seal', 0), (S['voz'] + 1.8, 'scan', 0.1), (W('Sessenta', 'voz'), 'stamp', 0.1), (W('Os', 'voz'), 'zap', 0.1),
      (W('E', 'voz', 1) + 0.4, 'holo', 0.3), (W('E', 'voz', 1) + 2.0, 'fail', 0),
      (S['verme'], 'seal', 0), (S['verme'] + 1.3, 'squeak', 0), (W('Pra', 'verme'), 'avalanche', -0.2), (W('Só', 'verme') + 1.0, 'shatter', -0.1),
      (W('traje', 'placar') + 0.5, 'stamp', 0.2), (W('Ver', 'placar') + 0.5, 'stamp', 0.2), (W('Voz', 'placar') + 0.5, 'stamp', 0.2),
      (W('Verme', 'placar') + 0.5, 'fail', 0.2), (W('Veredito', 'placar'), 'fail', 0),
      (W('Gritou', 'loop') + 0.3, 'holo', 0.3), (W('sente', 'loop'), 'avalanche', -0.3), (W('chamou', 'loop'), 'avalanche', 0), (W('chamou', 'loop') + 0.1, 'whoosh', 0.3),
      (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['agua'], 'hook'), (S['agua'], S['futuro'], 'ch1'), (S['futuro'], S['voz'], 'ch2'), (S['voz'], S['verme'], 'ch3'),
        (S['verme'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
