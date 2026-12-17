"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(0.3, 'step', 0.3), (1.6, 'step', 0.3), (W('fóssil', 'gancho') - 0.3, 'holo', -0.3), (W('abrir', 'gancho'), 'step', 0.0), (W('abrir', 'gancho') + 0.4, 'step', 0.1),
      (W('gigantes', 'gancho'), 'avalanche', 0.2), (W('gigantes', 'gancho') + 0.1, 'laugh', 0.3), (W('O', 'gancho') + 0.4, 'shatter', -0.3),
      (W('O', 'gancho', 1), 'holo', 0.0),
      (S['dna'], 'seal', 0), (S['dna'] + 0.6, 'scan', 0.2), (W('metade', 'dna'), 'toss', 0.2), (W('metade', 'dna') + 0.1, 'shatter', 0.2),
      (W('metade', 'dna', 1), 'whoosh', 0.1), (W('metade', 'dna', 2), 'whoosh', 0.1), (W('novo', 'dna'), 'toss', 0.1), (W('novo', 'dna', 1), 'toss', 0.1),
      (S['prazo'], 'seal', 0)] + [(S['prazo'] + 0.4 + k * 0.4, 'step', 0.0) for k in range(6)] + [
      (W('seis', 'prazo') + 0.6, 'shatter', 0.3), (W('O', 'prazo'), 'holo', -0.2), (W('E', 'prazo'), 'whoosh', 0.0), (W('quase', 'prazo'), 'stamp', 0.0),
      (W('Não', 'prazo'), 'shatter', 0.0),
      (S['lobo'], 'seal', 0), (W('Entre', 'lobo'), 'bounce', 0.2), (W('edições', 'lobo'), 'zap', 0.0), (W('edições', 'lobo') + 0.6, 'zap', 0.1),
      (W('catorze', 'lobo'), 'scan', 0.0), (W('editados', 'lobo'), 'stamp', 0.0), (W('Não', 'lobo'), 'whoosh', -0.2),
      (S['galinha'], 'seal', 0), (W('aves', 'galinha'), 'holo', 0.0), (W('bloquearam', 'galinha'), 'step', 0.0), (W('bloquearam', 'galinha') + 0.4, 'step', 0.0),
      (W('focinho', 'galinha'), 'scan', 0.0), (W('nasceram', 'galinha'), 'fail', 0.0)] + [
      (W('Pra', 'galinha') + 0.6 + k * 0.45, 'step', 0.1) for k in range(10)] + [
      (W('DNA', 'placar') + 0.5, 'fail', 0.2), (W('Bicho', 'placar') + 0.5, 'stamp', 0.2), (W('Galinha', 'placar') + 0.5, 'stamp', 0.2),
      (W('Veredito', 'placar') + 0.6, 'stamp', 0),
      (W('era', 'loop'), 'whoosh', 0.0), (W('frango', 'loop'), 'gulp', 0.0), (W('A', 'loop'), 'holo', 0.0), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['dna'], 'hook'), (S['dna'], S['prazo'], 'ch1'), (S['prazo'], S['lobo'], 'ch2'), (S['lobo'], S['galinha'], 'ch3'),
        (S['galinha'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
