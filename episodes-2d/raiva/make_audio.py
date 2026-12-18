"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_raiva
from novo import W, ST, DURATION as D
S = ST
g = lambda p, k=0: W(p, 'gancho', k)
tT = g('transformasse'); tL = g('levantar'); tV = g('voltar'); tD = tV - 0.4
a = lambda p, k=0: W(p, 'adrenalina', k)
m = lambda p, k=0: W(p, 'massa', k)
f = lambda p, k=0: W(p, 'forca', k)
v = lambda p, k=0: W(p, 'volta', k)
l = lambda p, k=0: W(p, 'loop', k)
EV = [(0.0, 'whoosh', 0.2), (0.3, 'cough', -0.1),
      (tT + 0.05, 'bounce', 0.2), (tT + 0.6, 'bounce', 0.3), (tT + 0.67, 'shatter', -0.3), (tT + 0.8, 'bounce', 0.1),
      (tL + 0.4, 'avalanche', -0.3), (tD + 0.2, 'stamp', 0.2), (tV, 'squeak', 0.1), (g('O'), 'whoosh', -0.2), (g('quatrocentos'), 'holo', 0.1),
      (g('Remo') + 0.1, 'toss', 0),
      (S['adrenalina'], 'seal', 0), (a('cérebro'), 'scan', 0.0), (a('soltarem'), 'gulp', 0), (a('coração'), 'scan', 0.2),
      (a('milímetro'), 'fail', 0), (a('dobra'), 'stamp', 0.2), (a('nas'), 'holo', 0.1),
      (S['massa'], 'seal', 0), (m('gigante') + 0.1, 'stamp', 0.3)] + [
      (m('quatrocentos') + 0.2 + i * 0.35, 'step', 0.1) for i in range(6)] + [
      (m('aparecendo'), 'holo', 0.1), (m('Nenhum') + 0.8, 'fail', 0), (m('engolir') + 0.6, 'gulp', 0.1), (m('guardar'), 'squeak', 0),
      (S['forca'], 'seal', 0), (f('O') + 0.2, 'whoosh', -0.2), (f('quinhentos') + 0.7, 'catch', 0.3)] + [
      (f('É') + 0.1 + i * 0.2, 'step', 0) for i in range(7)] + [
      (f('anos'), 'whoosh', 0.2), (f('não'), 'fail', 0),
      (S['volta'], 'seal', 0), (v('Os'), 'holo', 0.1), (v('sumir'), 'squeak', 0.2), (v('Pra'), 'scan', 0),
      (v('evaporar'), 'whoosh', 0.1), (v('evaporar') + 0.7, 'fail', 0), (v('armadura'), 'bounce', 0.3), (v('armadura') + 0.9, 'squeak', -0.1),
      (W('raiva', 'placar') + 0.5, 'stamp', 0.2), (W('Força', 'placar') + 0.5, 'stamp', 0.2), (W('Quatrocentos', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0.3), (W('vermelho', 'placar'), 'zap', 0),
      (l('Ficou'), 'whoosh', -0.2), (l('vermelho') - 0.5, 'zap', 0.1), (l('suou') - 0.2, 'squeak', 0), (l('que') + 0.15, 'zap', 0.3),
      (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['adrenalina'], 'hook'), (S['adrenalina'], S['massa'], 'ch1'), (S['massa'], S['forca'], 'ch2'), (S['forca'], S['volta'], 'ch3'),
        (S['volta'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
