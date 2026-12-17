"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(0.3, 'toss', -0.2), (1.0, 'toss', 0.0), (W('voando', 'gancho'), 'bounce', 0.3), (W('voando', 'gancho') + 1.1, 'fail', 0.3),
      (W('Sem', 'gancho'), 'squeak', 0.0), (W('Quantos', 'gancho'), 'scan', 0.3), (W('O', 'gancho'), 'holo', 0.0),
      (S['feito'], 'seal', 0), (W('trezentos', 'feito'), 'whoosh', 0.2), (W('cinco', 'feito'), 'step', 0.2), (W('E', 'feito', 1), 'whoosh', 0.0),
      (W('três', 'feito') - 0.6, 'whoosh', -0.2), (W('três', 'feito') + 0.6, 'stamp', -0.3), (W('hora', 'feito'), 'holo', 0.3),
      (S['balao'], 'seal', 0), (S['balao'] + 1.0, 'whoosh', 0.3), (W('festa', 'balao') + 0.6, 'fail', 0.0), (W('Juntos', 'balao'), 'whoosh', 0.0),
      (W('dez', 'balao'), 'stamp', -0.2), (W('E', 'balao'), 'holo', 0.0),
      (S['helio'], 'seal', 0), (W('grama', 'helio'), 'squeak', 0.0), (W('Pra', 'helio') + 0.4, 'avalanche', -0.2), (W('milhão', 'helio'), 'stamp', 0.2),
      (W('sete', 'helio', 1), 'squeak', 0.0), (W('mais', 'helio'), 'shatter', 0.0), (W('mais', 'helio') + 0.6, 'shatter', 0.1), (W('praticamente', 'helio'), 'stamp', -0.2),
      (S['festa'], 'seal', 0), (W('catorze', 'festa', 1), 'squeak', 0.0), (W('setenta', 'festa') - 0.6, 'avalanche', 0.0), (W('E', 'festa', 1), 'fail', 0.0),
      (W('casa', 'placar') + 0.5, 'stamp', 0.2), (W('Casa', 'placar') + 0.5, 'fail', 0.2), (W('Viagem', 'placar') + 0.5, 'stamp', 0.2),
      (W('Veredito', 'placar') + 0.6, 'stamp', 0),
      (W('subiu', 'loop'), 'whoosh', 0.3), (W('Vazia', 'loop'), 'laugh', 0.3), (W('A', 'loop'), 'toss', -0.3), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['feito'], 'hook'), (S['feito'], S['balao'], 'ch1'), (S['balao'], S['helio'], 'ch2'), (S['helio'], S['festa'], 'ch3'),
        (S['festa'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
