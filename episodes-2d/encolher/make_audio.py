"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(0.0, 'whoosh', 0.2), (0.85, 'zap', 0.3), (1.05, 'bounce', 0.2), (1.45, 'bounce', 0.1), (1.85, 'bounce', 0.0),
      (W('Meio', 'gancho'), 'whoosh', 0.1), (W('porta', 'gancho'), 'squeak', 0), (W('peso', 'gancho'), 'stamp', 0.1), (W('cérebro', 'gancho'), 'holo', 0.1),
      (W('O', 'gancho'), 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['massa'], 'seal', 0), (W('trezentas', 'massa'), 'scan', 0.1)] + [(W('E', 'massa') + 0.3 + k * 0.4, 'zap', 0.0) for k in range(5)] + [
      (W('Se', 'massa') + 0.9, 'avalanche', -0.2), (W('quase', 'massa'), 'holo', 0.1), (W('denso', 'massa'), 'stamp', 0.1),
      (S['atomos'], 'seal', 0), (W('encolhe', 'atomos'), 'scan', 0.1)] + [(W('Pra', 'atomos') + k * 0.25, 'toss', 0.0) for k in range(10)] + [
      (W('cérebro', 'atomos'), 'fail', 0), (W('Sobraria', 'atomos') + 1.0, 'stamp', 0.1), (W('pensar', 'atomos'), 'squeak', 0),
      (S['formiga'], 'seal', 0), (S['formiga'] + 1.2, 'holo', 0.1), (W('cinco', 'formiga'), 'zap', 0.2), (W('grossura', 'formiga'), 'scan', 0.1),
      (W('Só', 'formiga') + 0.3, 'bounce', 0.1), (W('torrão', 'formiga', 1), 'fail', 0),
      (S['frio'], 'seal', 0)] + [(W('coração', 'frio') + k * 0.35, 'step', -0.2) for k in range(10)] + [
      (W('O', 'frio', 1) + 0.3, 'catch', 0.1), (W('perderia', 'frio'), 'cough', 0),
      (S['placar'], 'seal', 0), (W('encolher', 'placar') + 0.5, 'fail', 0.1), (W('Força', 'placar') + 0.5, 'scan', 0.1), (W('Ficar', 'placar') + 0.5, 'fail', 0.1),
      (W('Veredito', 'placar'), 'stamp', 0.2),
      (W('subiu', 'loop'), 'bounce', 0), (W('formiga', 'loop'), 'step', -0.2), (W('carregou', 'loop'), 'squeak', 0.1), (W('Achou', 'loop'), 'laugh', 0),
      (W('A', 'loop'), 'holo', 0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['massa'], 'hook'), (S['massa'], S['atomos'], 'ch1'), (S['atomos'], S['formiga'], 'ch2'), (S['formiga'], S['frio'], 'ch3'),
        (S['frio'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
