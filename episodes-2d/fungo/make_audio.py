"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_fungo
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'whoosh', 0.2), (W('cresce', 'gancho'), 'holo', 0.2), (W('atacar', 'gancho'), 'squeak', 0.2), (W('formigas', 'gancho') - 0.3, 'step', 0.1),
      (W('E', 'gancho', 1), 'scan', 0.1), (tO, 'whoosh', -0.2), (W('testar', 'gancho') + 0.1, 'seal', 0.1),
      (S['formiga'], 'seal', 0), (W('muda', 'formiga'), 'squeak', 0.1), (W('sobe', 'formiga'), 'step', 0), (W('sobe', 'formiga') + 0.3, 'step', 0),
      (W('sobe', 'formiga') + 0.6, 'step', 0), (W('morde', 'formiga') + 0.6, 'catch', 0.1), (W('morre', 'formiga'), 'fail', -0.1), (W('talo', 'formiga') + 0.3, 'gulp', 0.1),
      (S['precisao'], 'seal', 0), (W('norte', 'precisao'), 'scan', 0.1), (W('vinte', 'precisao') + 0.9, 'stamp', 0.1), (W('palmo', 'precisao'), 'toss', 0.1),
      (W('meio-dia', 'precisao') - 0.5, 'whoosh', 0.2), (W('ponto', 'precisao'), 'holo', 0.2),
      (S['calor'], 'seal', 0), (W('trinta', 'calor'), 'scan', 0.1), (W('Pesquisadores', 'calor'), 'stamp', 0.1)] + [
      (W('cada', 'calor') + k * (W('param', 'calor') - W('cada', 'calor')) / 7, 'step', 0.1) for k in range(7)] + [
      (W('param', 'calor'), 'avalanche', -0.2),
      (S['febre'], 'seal', 0), (W('febre', 'febre'), 'zap', 0.1), (W('aguentar', 'febre'), 'bounce', 0.1), (W('comandar', 'febre') + 0.4, 'fail', 0),
      (W('complexo', 'febre') + 0.7, 'stamp', 0.1), (W('E', 'febre', 1) + 0.6, 'scan', 0.1), (W('músculos', 'febre'), 'holo', 0.2),
      (W('controla', 'placar') + 0.5, 'stamp', 0.2), (W('aguenta', 'placar') + 0.5, 'stamp', 0.2), (W('Zumbi', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Acordou', 'loop'), 'step', 0), (W('Acordou', 'loop') + 0.8, 'step', 0), (W('achou', 'loop') + 0.4, 'squeak', 0.1),
      (W('segunda', 'loop'), 'stamp', 0.1), (W('segunda', 'loop') + 0.3, 'laugh', -0.2), (W('A', 'loop'), 'holo', 0.3), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['formiga'], 'hook'), (S['formiga'], S['precisao'], 'ch1'), (S['precisao'], S['calor'], 'ch2'), (S['calor'], S['febre'], 'ch3'),
        (S['febre'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
