"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_desviar
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho', 1)
EV = [(0.0, 'whoosh', 0.2), (W('tiro', 'gancho'), 'zap', 0.3), (W('tempo', 'gancho'), 'holo', 0.1), (W('dobra', 'gancho'), 'whoosh', -0.4),
      (W('passa', 'gancho'), 'whoosh', 0.3), (tO, 'step', 0), (tO + 0.9, 'catch', 0.1), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['reflexo'], 'seal', 0), (W('luz', 'reflexo'), 'scan', 0.1), (W('três', 'reflexo') + 0.2, 'catch', 0.1), (W('só', 'reflexo'), 'scan', 0.1),
      (W('só', 'reflexo') + 0.5, 'fail', 0),
      (S['bala'], 'seal', 0), (W('Uma', 'bala'), 'zap', -0.3), (W('Uma', 'bala') + 0.05, 'whoosh', 0.3), (W('Uma', 'bala') + 1.85, 'whoosh', 0.3),
      (W('trezentos', 'bala'), 'scan', 0.1), (W('Faz', 'bala'), 'whoosh', 0.2), (W('oitenta', 'bala'), 'stamp', 0.1), (W('chega', 'bala'), 'zap', -0.3),
      (W('chega', 'bala') + 0.3, 'shatter', 0), (W('dezoito', 'bala'), 'stamp', 0.1),
      (S['mosca'], 'seal', 0), (W('A', 'mosca') - 0.3, 'scan', 0.1), (W('gente', 'mosca') - 0.2, 'scan', 0.1), (W('pegar', 'mosca') - 1.0, 'whoosh', -0.3),
      (W('pegar', 'mosca') + 0.6, 'fail', 0), (W('Mas', 'mosca') + 0.3, 'stamp', 0.1),
      (S['longe'], 'seal', 0), (W('Distância', 'longe'), 'zap', -0.4), (W('começa', 'longe'), 'step', 0), (W('começa', 'longe') + 0.4, 'step', 0),
      (W('adivinhar', 'longe'), 'scan', 0.1), (W('não', 'longe'), 'seal', 0.1),
      (W('ver', 'placar') + 0.5, 'stamp', 0.2), (W('Desviar', 'placar') + 0.5, 'stamp', 0.2), (W('Desviar', 'placar', 1) + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Desviou', 'loop') - 0.5, 'toss', 0.1), (W('Desviou', 'loop'), 'whoosh', -0.4), (W('testa', 'loop'), 'bounce', 0.1), (W('testa', 'loop') + 0.3, 'fail', 0),
      (W('A', 'loop'), 'holo', 0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['reflexo'], 'hook'), (S['reflexo'], S['bala'], 'ch1'), (S['bala'], S['mosca'], 'ch2'), (S['mosca'], S['longe'], 'ch3'),
        (S['longe'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
