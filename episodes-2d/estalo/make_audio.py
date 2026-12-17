"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
tM = W('metade', 'gancho')
EV = [(W('estalar', 'gancho'), 'zap', 0.2), (tM - 0.05, 'catch', 0.0), (tM + 0.1, 'shatter', 0.3), (W('Na', 'gancho'), 'holo', 0.0),
      (W('Só', 'gancho'), 'whoosh', -0.2), (W('estraga', 'gancho'), 'fail', 0.0), (W('estraga', 'gancho') + 0.1, 'cough', 0.0),
      (W('O', 'gancho'), 'zap', 0.0), (W('O', 'gancho') + 0.9, 'catch', 0.0),
      (S['rapido'], 'seal', 0)] + [(S['rapido'] + 0.9 + k * 1.6, 'catch', 0.2) for k in range(int((W('Um', 'rapido') - S['rapido'] - 0.9) / 1.6) + 1)] + [
      (W('sete', 'rapido'), 'catch', 0.0), (W('sete', 'rapido') + 0.4, 'scan', 0.0), (W('vinte', 'rapido'), 'whoosh', 0.2),
      (W('saiu', 'rapido'), 'whoosh', 0.0), (W('bateu', 'rapido'), 'step', 0.0), (W('barulho', 'rapido'), 'catch', 0.0),
      (S['aceleracao'], 'seal', 0), (W('sete', 'aceleracao'), 'scan', 0.0), (W('Se', 'aceleracao') + 0.8, 'whoosh', 0.0), (W('Se', 'aceleracao') + 2.0, 'whoosh', 0.2),
      (W('arremessador', 'aceleracao'), 'toss', 0.0), (W('É', 'aceleracao') + 0.4, 'stamp', 0.2),
      (S['atrito'], 'seal', 0), (W('solta', 'atrito'), 'bounce', 0.0), (W('solta', 'atrito') + 0.1, 'catch', 0.0),
      (W('escorregadio', 'atrito') + 0.3, 'fail', 0.0), (W('agarra', 'atrito'), 'squeak', 0.0), (W('O', 'atrito', 2) + 0.6, 'catch', 0.0),
      (W('O', 'atrito', 2) + 0.7, 'holo', 0.0), (W('O', 'atrito', 2) + 2.0, 'catch', 0.0),
      (S['luva'], 'seal', 0), (W('dedais', 'luva'), 'step', 0.0), (W('dedais', 'luva') + 0.3, 'step', 0.1), (W('dedais', 'luva') + 0.6, 'step', 0.2),
      (W('O', 'luva') + 0.6, 'avalanche', 0.0), (W('mal', 'luva'), 'step', 0.0), (W('mal', 'luva') + 0.1, 'cough', 0.0), (W('Pra', 'luva'), 'scan', 0.0),
      (W('estalo', 'placar') + 0.5, 'stamp', 0.2), (W('Estalar', 'placar') + 0.5, 'stamp', 0.2), (W('Sumir', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar') + 0.6, 'stamp', 0),
      (W('ninguém', 'loop'), 'squeak', 0.4), (W('ninguém', 'loop') + 1.0, 'squeak', 0.4), (W('A', 'loop'), 'holo', 0.0), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['rapido'], 'hook'), (S['rapido'], S['aceleracao'], 'ch1'), (S['aceleracao'], S['atrito'], 'ch2'), (S['atrito'], S['luva'], 'ch3'),
        (S['luva'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05), (W('Estalou', 'loop') + 0.4, W('Nem', 'loop'))]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
