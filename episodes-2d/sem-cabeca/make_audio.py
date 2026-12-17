"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import importlib
importlib.import_module('ep_sem-cabeca')
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'step', 0)] + [(0.3 + k * 0.7, 'step', -0.1) for k in range(int((W('fogo') - 0.6) / 0.7))] + [
      (W('fogo'), 'whoosh', 0.3), (W('fogo') + 0.3, 'holo', 0.1), (tO, 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['galo'], 'seal', 0), (W('cortou', 'galo'), 'whoosh', 0), (W('não', 'galo'), 'squeak', 0.1), (W('dezoito', 'galo'), 'toss', 0.1),
      (W('dezoito', 'galo') + 0.6, 'toss', 0.1), (W('viajou', 'galo'), 'scan', 0.1), (W('livro', 'galo') + 0.4, 'stamp', 0.1),
      (S['como'], 'seal', 0), (W('machado', 'como'), 'whoosh', 0.1), (W('veia', 'como'), 'scan', 0.1), (W('tronco', 'como'), 'holo', 0.2),
      (W('respirar', 'como'), 'zap', 0), (W('conta-gotas', 'como'), 'gulp', 0), (W('conta-gotas', 'como') + 0.7, 'gulp', 0),
      (W('engordou', 'como') + 0.5, 'bounce', 0.1), (W('meio', 'como'), 'bounce', 0.2),
      (S['barata'], 'seal', 0), (W('barata', 'barata'), 'squeak', 0), (W('semanas', 'barata'), 'toss', 0.1), (W('furinhos', 'barata'), 'scan', 0),
      (W('fecha', 'barata'), 'seal', 0.1), (W('nervos', 'barata'), 'scan', 0.2), (W('fome', 'barata'), 'fail', -0.1),
      (S['fogo'], 'seal', 0), (W('Nenhum', 'fogo'), 'fail', 0), (W('engasgado', 'fogo'), 'cough', 0),
      (W('Pra', 'fogo'), 'whoosh', 0), (W('alguém', 'fogo', 1), 'gulp', 0),
      (W('viver', 'placar') + 0.5, 'scan', 0.2), (W('Barata', 'placar') + 0.5, 'scan', 0.2), (W('Fogo', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Perdeu', 'loop'), 'squeak', 0), (W('raiva', 'loop'), 'zap', 0), (W('fumaça', 'loop'), 'laugh', -0.2),
      (W('A', 'loop'), 'holo', 0.3), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['galo'], 'hook'), (S['galo'], S['como'], 'ch1'), (S['como'], S['barata'], 'ch2'), (S['barata'], S['fogo'], 'ch3'),
        (S['fogo'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
