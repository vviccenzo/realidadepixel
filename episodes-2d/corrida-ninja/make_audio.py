"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(0.0, 'whoosh', 0.3)] + [(k * 0.42, 'step', -0.1) for k in range(1, 26)] + [
      (W('feito', 'gancho'), 'whoosh', 0.4), (W('A', 'gancho'), 'scan', 0.1), (W('contrário', 'gancho'), 'fail', 0),
      (W('O', 'gancho'), 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['recorde'], 'seal', 0), (S['recorde'] + 1.5, 'whoosh', 0.2), (W('quarenta', 'recorde'), 'holo', 0.2), (W('sete', 'recorde'), 'stamp', 0.1),
      (W('balançando', 'recorde'), 'scan', 0.2),
      (S['bracos'], 'seal', 0), (W('quadril', 'bracos'), 'whoosh', 0), (W('braço', 'bracos'), 'whoosh', 0), (W('torcer', 'bracos'), 'catch', 0.1),
      (W('Pesquisadores', 'bracos'), 'holo', 0.1), (W('três', 'bracos'), 'zap', 0.1), (W('treze', 'bracos', 1), 'zap', 0.2),
      (S['vento'], 'seal', 0), (S['vento'] + 0.5, 'whoosh', 0.2), (W('treze', 'vento'), 'zap', 0.1), (W('esconder', 'vento'), 'scan', 0.1), (W('nada', 'vento'), 'fail', 0),
      (S['vacuo'], 'seal', 0), (W('Correr', 'vacuo'), 'whoosh', 0.1), (W('seis', 'vacuo'), 'seal', 0.1), (W('O', 'vacuo'), 'laugh', 0),
      (S['placar'], 'seal', 0), (W('correr', 'placar') + 0.5, 'scan', 0.1), (W('Cortar', 'placar') + 0.5, 'fail', 0.1), (W('Correr', 'placar') + 0.5, 'scan', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0.2)] + [(S['loop'] + 1.0 + k * 0.42, 'step', -0.1) for k in range(int((W('tropeçou', 'loop') - S['loop'] - 1.0) / 0.42))] + [
      (W('tropeçou', 'loop'), 'squeak', 0), (W('tropeçou', 'loop') + 0.6, 'fail', 0), (W('tropeçou', 'loop') + 0.6, 'avalanche', -0.2),
      (W('A', 'loop'), 'holo', 0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['recorde'], 'hook'), (S['recorde'], S['bracos'], 'ch1'), (S['bracos'], S['vento'], 'ch2'), (S['vento'], S['vacuo'], 'ch3'),
        (S['vacuo'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
