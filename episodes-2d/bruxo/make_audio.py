"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import epB
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho'); tEr = W('E', 'reflexo', 1); tEp = W('E', 'preco', 1)
EV = [(0.0, 'whoosh', 0.2), (0.4, 'zap', 0.5), (1.3, 'holo', 0.2), (2.5, 'catch', 0.3), (2.6, 'whoosh', 0.4), (3.2, 'stamp', 0.3),
      (3.6, 'avalanche', -0.3), (5.2, 'whoosh', 0.5), (5.6, 'stamp', 0.2), (5.62, 'zap', 0.1),
      (tO, 'whoosh', -0.2), (tO + 0.8, 'stamp', -0.2), (tO + 0.9, 'cough', 0), (W('testar', 'gancho'), 'squeak', 0),
      (S['fabrica'] + 0.6, 'gulp', 0), (S['fabrica'] + 1.3, 'gulp', 0), (S['fabrica'] + 2.0, 'gulp', 0),
      (W('três', 'fabrica') + 0.1, 'fail', -0.2), (W('tira', 'fabrica') + 0.3, 'zap', 0.2), (W('coloca', 'fabrica'), 'catch', 0.2),
      (W('entrega', 'fabrica'), 'whoosh', 0.3), (W('entrega', 'fabrica') + 1.3, 'stamp', 0.2),
      (S['olhos'], 'seal', 0), (S['olhos'] + 1.2, 'scan', 0.2), (W('espelho', 'olhos'), 'holo', 0.2),
      (W('E', 'olhos'), 'gulp', 0.2), (W('Teste', 'olhos'), 'fail', 0),
      (S['musculo'], 'seal', 0), (W('camundongos', 'musculo'), 'bounce', 0.2), (W('E', 'musculo') + 1.5, 'scan', 0.2),
      (S['coracao'], 'seal', 0), (W('Atleta', 'coracao'), 'scan', -0.2), (W('recorde', 'coracao'), 'stamp', 0.1),
      (S['reflexo'], 'seal', 0)] + [(S['reflexo'] + 1.0 + k * 3.0, 'zap', 0.4) for k in range(int((tEr - S['reflexo'] - 1.0) / 3.0) + 1)] + [
      (tEr + 1.0 + k * 2.4, 'bounce', -0.2) for k in range(int((S['preco'] - tEr - 1.0) / 2.4) + 1)] + [
      (S['preco'] + 0.6, 'stamp', 0.2), (W('Três', 'preco') + 0.4, 'stamp', 0.2), (tEp, 'avalanche', 0),
      (W('coração', 'placar') + 0.5, 'catch', 0.2), (W('Músculo', 'placar') + 0.5, 'stamp', 0.2), (W('Olhos', 'placar') + 0.5, 'stamp', 0.2),
      (W('Reflexo', 'placar') + 0.5, 'fail', 0.2), (W('Veredito', 'placar'), 'fail', 0),
      (W('ligou', 'loop'), 'zap', 0.1), (W('achou', 'loop') + 0.3, 'avalanche', -0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['fabrica'], 'hook'), (S['fabrica'], S['olhos'], 'ch1'), (S['olhos'], S['musculo'], 'ch2'), (S['musculo'], S['coracao'], 'ch3'),
        (S['coracao'], S['reflexo'], 'ch1'), (S['reflexo'], S['preco'], 'ch2'), (S['preco'], S['placar'], 'ch3'),
        (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
