"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(0.0, 'whoosh', 0.2), (W('Jatos', 'gancho') + 0.3, 'whoosh', 0.4), (W('casca', 'gancho') + 0.15, 'stamp', 0.3), (W('voo', 'gancho'), 'whoosh', 0.4),
      (W('O', 'gancho'), 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['existe'], 'seal', 0), (W('existe', 'existe'), 'holo', 0.2)] + [
      (t_, 'zap', 0.1) for t_ in (W('duas', 'existe'), W('duas', 'existe') + 0.25, W('cada', 'existe'), W('cada', 'existe') + 0.25, W('costas', 'existe'))] + [
      (W('voa', 'existe'), 'whoosh', 0.3), (W('mil', 'existe'), 'avalanche', -0.2), (W('E', 'existe'), 'scan', 0.1),
      (S['recorde'], 'seal', 0), (S['recorde'] + 1.6, 'scan', 0.1), (W('Em', 'recorde', 1) + 0.3, 'scan', 0.2), (W('carro', 'recorde') - 0.3, 'whoosh', 0.3),
      (W('Mais', 'recorde'), 'stamp', 0.2),
      (S['tanque'], 'seal', 0), (S['tanque'] + 1.2, 'scan', 0), (W('música', 'tanque'), 'holo', 0.2), (W('combustível', 'tanque', 1), 'toss', 0.1),
      (W('pesa', 'tanque'), 'fail', 0), (W('Só', 'tanque') + 1.0, 'toss', 0.1), (W('Só', 'tanque') + 1.6, 'zap', 0.1),
      (S['blindagem'], 'seal', 0), (S['blindagem'] + 1.0, 'whoosh', 0.1), (W('cento', 'blindagem', 1), 'stamp', 0.3), (W('cento', 'blindagem', 1) + 0.1, 'avalanche', -0.3),
      (W('sobra', 'blindagem'), 'fail', 0), (W('leve', 'blindagem'), 'whoosh', 0.1),
      (S['placar'], 'seal', 0), (W('voar', 'placar') + 0.5, 'scan', 0.1), (W('Velocidade', 'placar') + 0.5, 'scan', 0.2), (W('Casca', 'placar') + 0.5, 'fail', 0.1),
      (W('Veredito', 'placar'), 'stamp', 0.2),
      (W('Ligou', 'loop') + 0.3, 'whoosh', 0.2), (W('tudo', 'loop'), 'zap', 0.2), (W('armadura', 'loop'), 'whoosh', 0.5), (W('A', 'loop'), 'holo', 0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['existe'], 'hook'), (S['existe'], S['recorde'], 'ch1'), (S['recorde'], S['tanque'], 'ch2'), (S['tanque'], S['blindagem'], 'ch3'),
        (S['blindagem'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
