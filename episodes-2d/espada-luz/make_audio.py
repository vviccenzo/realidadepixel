"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(0.0, 'whoosh', 0.2), (W('espada', 'gancho'), 'holo', 0.4), (W('espada', 'gancho') + 0.1, 'zap', 0.1), (W('corta', 'gancho') - 0.1, 'whoosh', 0.3),
      (W('corta', 'gancho') + 0.1, 'shatter', -0.1), (W('corta', 'gancho') + 0.9, 'avalanche', -0.3),
      (W('O', 'gancho'), 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['laser'], 'seal', 0), (W('laser', 'laser'), 'zap', 0.1), (W('quase', 'laser') - 0.5, 'whoosh', 0.1), (W('Ou', 'laser') + 0.5, 'zap', 0.2),
      (S['plasma'], 'seal', 0), (S['plasma'] + 1.5, 'holo', 0.2), (W('A', 'plasma') + 0.3, 'scan', 0.1), (W('três', 'plasma'), 'stamp', 0.1),
      (W('E', 'plasma') + 0.4, 'zap', 0.2), (W('cinco', 'plasma'), 'scan', 0.1), (W('espessura', 'plasma') + 0.2, 'shatter', -0.1),
      (S['segurar'], 'seal', 0), (S['segurar'] + 0.5, 'holo', 0.2), (W('esfria', 'segurar'), 'fail', 0), (W('Pra', 'segurar') + 0.2, 'zap', 0.1),
      (W('E', 'segurar'), 'whoosh', 0.1), (W('oitocentos', 'segurar'), 'avalanche', -0.1),
      (S['fotons'], 'seal', 0), (W('molécula', 'fotons') - 0.3, 'catch', 0.2), (W('Só', 'fotons') + 0.6, 'seal', 0.1), (W('dentro', 'fotons'), 'scan', 0.1),
      (S['placar'], 'seal', 0), (W('lâmina', 'placar') + 0.5, 'fail', 0.1), (W('Plasma', 'placar') + 0.5, 'scan', 0.1), (W('Lâmina', 'placar') + 0.5, 'fail', 0.1),
      (W('Veredito', 'placar'), 'stamp', 0.2),
      (W('Ligou', 'loop'), 'holo', 0.1), (W('lanterna', 'loop'), 'laugh', 0), (W('E', 'loop', 1) + 0.3, 'whoosh', 0), (W('E', 'loop', 1) + 1.3, 'whoosh', 0),
      (W('A', 'loop'), 'holo', 0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['laser'], 'hook'), (S['laser'], S['plasma'], 'ch1'), (S['plasma'], S['segurar'], 'ch2'), (S['segurar'], S['fotons'], 'ch3'),
        (S['fotons'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
