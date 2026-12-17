"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_soco
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho'); tS = W('soco', 'gancho', 1)
EV = [(0.0, 'whoosh', 0.2), (0.6, 'step', 0), (1.2, 'step', 0), (1.8, 'step', 0), (tS - 0.05, 'whoosh', 0.2), (tS + 0.05, 'zap', 0.1), (tS + 0.1, 'shatter', -0.1),
      (tS + 1.6, 'holo', 0.3), (W('camarão', 'gancho') - 0.3, 'bounce', 0.1), (tO, 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['boxe'], 'seal', 0), (S['boxe'] + 1.75, 'zap', 0.1), (S['boxe'] + 2.0, 'avalanche', -0.2)] + [
      (W('E', 'boxe') + 0.4 + k * 1.2, 'zap', 0.1) for k in range(int((S['elite'] - W('E', 'boxe') - 1) / 1.2))] + [
      (W('três', 'boxe'), 'scan', 0.1), (W('trezentos', 'boxe'), 'stamp', 0.1), (W('nove', 'boxe'), 'scan', 0.1),
      (S['elite'], 'seal', 0)] + [(S['elite'] + 0.4 + k * 1.2, 'zap', 0.1) for k in range(int((W('toda', 'elite') - S['elite'] - 1) / 1.2))] + [
      (W('quatro', 'elite'), 'scan', 0.1), (W('meia', 'elite'), 'stamp', 0.1), (W('toda', 'elite') - 0.25, 'zap', 0.1), (W('sua', 'elite'), 'squeak', 0.1),
      (W('faixa', 'elite'), 'catch', 0.1), (W('Um', 'elite') + 0.95, 'zap', 0.1), (W('braço', 'elite'), 'fail', 0),
      (S['camarao'], 'seal', 0), (W('garra', 'camarao') + 0.4, 'catch', 0.1)] + [(W('vinte', 'camarao') + k * 1.6, 'zap', 0.2) for k in range(3)] + [
      (W('dobro', 'camarao'), 'scan', 0.1), (W('martelo', 'camarao'), 'holo', 0.2), (W('ossos', 'camarao'), 'stamp', 0.1),
      (W('Bate', 'camarao'), 'bounce', 0.1), (W('bate', 'camarao'), 'bounce', 0.1), (W('bate', 'camarao') + 0.35, 'shatter', 0),
      (W('soco', 'placar') + 0.5, 'scan', 0.2), (W('Derrubar', 'placar') + 0.5, 'scan', 0.2), (W('Soco', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Deu', 'loop') + 0.6, 'zap', 0.1), (W('venceu', 'loop') - 0.2, 'fail', 0), (W('Agora', 'loop'), 'catch', 0.1), (W('A', 'loop'), 'holo', 0.2),
      (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['boxe'], 'hook'), (S['boxe'], S['elite'], 'ch1'), (S['elite'], S['camarao'], 'ch2'), (S['camarao'], S['placar'], 'ch3'),
        (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
