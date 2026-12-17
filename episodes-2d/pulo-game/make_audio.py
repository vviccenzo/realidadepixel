"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_pulo
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'whoosh', 0.2), (0.4, 'step', 0), (0.8, 'step', 0), (1.2, 'step', 0), (1.6, 'step', 0), (2.0, 'step', 0),
      (W('Subir', 'gancho'), 'whoosh', 0.2), (W('cabeçada', 'gancho') - 0.45, 'whoosh', 0.2), (W('cabeçada', 'gancho'), 'bounce', 0.1),
      (W('cabeçada', 'gancho') + 0.1, 'squeak', 0.2), (W('inteiro', 'gancho'), 'catch', 0), (tO, 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['recorde'], 'seal', 0), (S['recorde'] + 1.4, 'whoosh', 0.2), (W('noventa', 'recorde'), 'stamp', 0.1), (W('porta', 'recorde') - 0.4, 'scan', 0.1),
      (W('Mas', 'recorde') + 0.3, 'whoosh', 0.2),
      (S['pulga'], 'seal', 0), (W('sai', 'pulga'), 'whoosh', 0.3), (W('sai', 'pulga') + 2.4, 'whoosh', 0.3), (W('dezoito', 'pulga'), 'scan', 0.1),
      (W('cem', 'pulga'), 'avalanche', -0.3), (W('cem', 'pulga', 1), 'zap', 0.1),
      (S['mola'], 'seal', 0), (W('carrega', 'mola'), 'squeak', 0.1), (W('vez', 'mola'), 'toss', 0.1), (W('estilingue', 'mola'), 'toss', -0.2),
      (W('Não', 'mola'), 'fail', 0), (W('acima', 'mola'), 'scan', 0.1),
      (S['humano'], 'seal', 0), (W('subir', 'humano'), 'whoosh', 0.2), (W('trinta', 'humano'), 'scan', 0.1), (W('E', 'humano', 1), 'whoosh', -0.2),
      (W('chega', 'humano'), 'avalanche', -0.3), (W('carro', 'humano') - 0.3, 'whoosh', 0.4), (W('Pra', 'humano', 1), 'whoosh', 0.1),
      (W('seis', 'humano') - 1.6, 'whoosh', -0.3), (W('seis', 'humano'), 'holo', 0.2),
      (W('pular', 'placar') + 0.5, 'stamp', 0.2), (W('Mola', 'placar') + 0.5, 'stamp', 0.2), (W('Cair', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Pulou', 'loop') + 0.3, 'whoosh', 0.2), (W('teto', 'loop'), 'bounce', 0.1), (W('teto', 'loop') + 0.1, 'squeak', 0.1), (W('A', 'loop'), 'holo', 0.2),
      (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['recorde'], 'hook'), (S['recorde'], S['pulga'], 'ch1'), (S['pulga'], S['mola'], 'ch2'), (S['mola'], S['humano'], 'ch3'),
        (S['humano'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
