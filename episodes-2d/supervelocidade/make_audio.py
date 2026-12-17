"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_supervelocidade
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'step', 0), (W('Atravessar'), 'whoosh', 0.3), (W('Atravessar') + 0.7, 'whoosh', 0.1), (W('piscar'), 'whoosh', 0.1),
      (W('chegar') + 0.6, 'squeak', 0), (W('grito'), 'laugh', -0.2), (tO, 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['recorde'], 'seal', 0), (S['recorde'] + 1.6, 'scan', 0.1), (W('quarenta', 'recorde'), 'scan', 0.2), (W('É', 'recorde'), 'step', 0),
      (W('O', 'recorde', 1), 'whoosh', 0.3), (W('quase', 'recorde'), 'avalanche', -0.2),
      (S['energia'], 'seal', 0), (W('cresce', 'energia'), 'scan', 0.1), (W('quatro', 'energia'), 'stamp', 0.1),
      (W('setecentas', 'energia'), 'zap', 0.3), (W('É', 'energia') + 0.4, 'avalanche', -0.1),
      (S['pe'], 'seal', 0), (W('Um', 'pe'), 'step', 0.1), (W('Um', 'pe') + 0.9, 'step', 0.1), (W('Um', 'pe') + 1.8, 'step', 0.1),
      (W('menos', 'pe'), 'scan', 0.1), (W('limite', 'pe') + 0.3, 'step', 0.2), (W('sessenta', 'pe'), 'seal', 0.2), (W('Pra', 'pe'), 'fail', 0),
      (S['ar'], 'seal', 0), (W('quase', 'ar'), 'scan', 0.1), (W('sete', 'ar'), 'avalanche', 0.1), (W('peso', 'ar'), 'stamp', 0),
      (W('choque', 'ar'), 'shatter', 0.2), (W('estrondo', 'ar'), 'avalanche', 0.1),
      (W('correr', 'placar') + 0.5, 'scan', 0.2), (W('Sessenta', 'placar') + 0.5, 'scan', 0.2), (W('Velocidade', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0), (W('avião', 'placar') - 0.6, 'whoosh', 0.1),
      (W('Correu', 'loop'), 'whoosh', 0.3), (W('despertador', 'loop'), 'squeak', 0.1), (W('Mas', 'loop') + 0.3, 'fail', 0),
      (W('A', 'loop'), 'holo', 0.3), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['recorde'], 'hook'), (S['recorde'], S['energia'], 'ch1'), (S['energia'], S['pe'], 'ch2'), (S['pe'], S['ar'], 'ch3'),
        (S['ar'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
