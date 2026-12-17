"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_gravidade
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'whoosh', 0.2)] + [(W('cem', 'gancho') + k * 0.13, 'step', 0.1) for k in range(11)] + [
      (W('derrubar', 'gancho') - 0.1, 'whoosh', 0.2), (W('derrubar', 'gancho') + 0.1, 'shatter', -0.1), (W('Na', 'gancho', 1) + 0.3, 'scan', 0.1),
      (tO, 'whoosh', -0.2), (W('testar', 'gancho'), 'seal', 0.1), (W('testar', 'gancho') + 0.05, 'avalanche', -0.4),
      (S['peso'], 'seal', 0), (W('setenta', 'peso'), 'stamp', 0.1), (W('sete', 'peso') + 0.15, 'step', 0.1), (W('sete', 'peso') + 0.5, 'step', 0.1),
      (W('sete', 'peso') + 0.85, 'step', 0.1), (W('caminhão', 'peso'), 'catch', 0.1), (W('Cada', 'peso'), 'scan', 0.1), (W('coração', 'peso'), 'gulp', 0),
      (S['recorde'], 'seal', 0), (W('mil', 'recorde'), 'stamp', 0.1), (W('trenó-foguete', 'recorde'), 'whoosh', 0.3), (W('freou', 'recorde'), 'avalanche', -0.1),
      (W('quarenta', 'recorde'), 'shatter', 0), (W('cego', 'recorde'), 'fail', 0),
      (S['desmaio'], 'seal', 0), (W('quatro', 'desmaio'), 'scan', 0.1), (W('desmaiar', 'desmaio'), 'fail', 0), (W('não', 'desmaio'), 'squeak', 0.1),
      (W('primeiro', 'desmaio') + 0.4, 'bounce', 0.1), (W('vinte', 'desmaio'), 'avalanche', -0.3),
      (S['piloto'], 'seal', 0), (W('aumenta', 'piloto'), 'whoosh', 0.1), (W('aumenta', 'piloto') + 0.5, 'whoosh', 0.1), (W('apertando', 'piloto'), 'whoosh', -0.2),
      (W('nove', 'piloto'), 'stamp', 0.1), (W('onze', 'piloto'), 'scan', 0.1), (W('Pra', 'piloto') + 0.9, 'toss', 0.1), (W('Pra', 'piloto') + 2.5, 'toss', 0.1),
      (W('treinar', 'placar') + 0.5, 'stamp', 0.2), (W('Aguentar', 'placar') + 0.5, 'fail', 0.2), (W('Ficar', 'placar') + 0.5, 'stamp', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Ligou', 'loop') + 0.3, 'step', 0.1), (W('Ligou', 'loop') + 0.7, 'step', 0.1), (W('virou', 'loop'), 'squeak', 0), (W('virou', 'loop') + 0.05, 'avalanche', -0.3),
      (W('A', 'loop'), 'zap', 0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['peso'], 'hook'), (S['peso'], S['recorde'], 'ch1'), (S['recorde'], S['desmaio'], 'ch2'), (S['desmaio'], S['piloto'], 'ch3'),
        (S['piloto'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
