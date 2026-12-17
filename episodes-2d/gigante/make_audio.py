"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_gigante
from novo import W, ST, DURATION as D
S = ST
tT = W('tremendo', 'gancho')
EV = [(0.0, 'whoosh', 0.2), (W('crescesse', 'gancho'), 'whoosh', 0.3), (W('crescesse', 'gancho') + 0.45, 'bounce', 0.1), (W('crescesse', 'gancho') + 0.9, 'bounce', 0.2),
      (W('prédio', 'gancho'), 'holo', 0.2)] + [(tT + k * 0.4, 'step', 0.1) for k in range(5)] + [
      (W('Só', 'gancho') + 0.1, 'fail', 0), (W('O', 'gancho'), 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['peso'], 'seal', 0), (W('Pra', 'peso'), 'holo', 0.2), (W('cima', 'peso'), 'zap', 0.1), (W('lados', 'peso'), 'zap', 0.1), (W('frente', 'peso'), 'zap', 0.1),
      (W('peso', 'peso'), 'stamp', 0.1), (W('O', 'peso', 1) + 0.3, 'scan', 0.2)] + [
      (W('trinta', 'peso') - 0.4 + k * 0.05, 'toss', 0.1) for k in range(0, 30, 3)] + [
      (S['osso'], 'seal', 0), (S['osso'] + 1.6, 'scan', 0.1), (W('Mas', 'osso'), 'whoosh', 0.1), (W('oito', 'osso') + 0.3, 'fail', 0)] + [
      (W('sete', 'osso') - 0.3 + k * 0.2, 'bounce', 0.1) for k in range(7)] + [
      (S['recorde'], 'seal', 0), (S['recorde'] + 1.2, 'scan', 0.1), (W('aparelho', 'recorde'), 'holo', 0.1), (W('morreu', 'recorde'), 'holo', -0.4),
      (S['colunas'], 'seal', 0), (W('água', 'colunas'), 'gulp', 0.1), (W('Em', 'colunas'), 'whoosh', 0.1)] + [
      (W('Em', 'colunas') + k * 1.43, 'step', 0.0) for k in range(4)] + [
      (W('Pra', 'colunas'), 'scan', 0.2),
      (S['placar'], 'seal', 0), (W('quarenta', 'placar') + 0.2, 'scan', 0.1), (W('Andar', 'placar') + 0.5, 'fail', 0.1), (W('Veredito', 'placar'), 'stamp', 0.2),
      (W('Cresceu', 'loop') + 1.2, 'step', 0.1), (W('Cresceu', 'loop') + 1.7, 'step', 0.1), (W('crec', 'loop'), 'shatter', -0.1),
      (W('Agora', 'loop'), 'whoosh', 0), (W('A', 'loop'), 'holo', 0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['peso'], 'hook'), (S['peso'], S['osso'], 'ch1'), (S['osso'], S['recorde'], 'ch2'), (S['recorde'], S['colunas'], 'ch3'),
        (S['colunas'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
