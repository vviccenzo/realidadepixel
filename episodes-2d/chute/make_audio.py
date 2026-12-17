"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import epC as C
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho'); tR = W('chutou', 'velocidade'); tP = W('Pra', 'fogo'); tEf = W('E', 'fogo')
tEm = W('Em', 'curva'); tEc = W('E', 'curva'); tQ = W('quem', 'loop')
EV = [(0.0, 'whoosh', 0.3), (0.75, 'stamp', 0.2), (0.85, 'whoosh', 0.5), (1.0, 'zap', 0.3),
      (W('testar', 'gancho'), 'squeak', 0),
      (S['velocidade'], 'seal', 0)] + [(S['velocidade'] + k * 2.4 + 0.1, 'whoosh', 0.4) for k in range(int((W('E', 'velocidade') - S['velocidade']) / 2.4) + 1)] + [
      (S['velocidade'] + 1.2, 'scan', 0.2),
      (tR + 0.25, 'stamp', 0.1), (tR + 1.5, 'fail', -0.2),
      (S['fogo'], 'seal', 0)] + [(S['fogo'] + k * 2.0 + 0.1, 'whoosh', 0.3) for k in range(int((tP - S['fogo']) / 2.0) + 1)] + [
      (tP + k * 1.2 + 0.05, 'zap', 0.4) for k in range(int((tEf - tP) / 1.2) + 1)] + [
      (tEf + 0.4, 'scan', 0.2), (W('pede', 'fogo'), 'stamp', 0.2), (W('Nenhuma', 'fogo'), 'fail', 0),
      (S['bola'], 'seal', 0)] + [(S['bola'] + k * 0.9 + 0.2, 'bounce', -0.3) for k in range(int((W('Pra', 'bola') - S['bola']) / 0.9))] + [
      (W('Pra', 'bola'), 'whoosh', 0.3), (W('Pra', 'bola') + 2.2, 'avalanche', -0.2), (W('Só', 'bola'), 'whoosh', 0.2), (W('Só', 'bola') + 1.2, 'stamp', 0.2),
      (W('A', 'bola') + 0.8, 'stamp', 0.3), (W('A', 'bola') + 0.85, 'shatter', 0), (W('A', 'bola') + 1.4, 'cough', -0.2),
      (S['curva'], 'seal', 0), (S['curva'] + 1.0, 'holo', 0.2)] + [
      (tEm + k * 3.0 + 0.1, 'whoosh', 0.3) for k in range(int((tEc - tEm) / 3.0) + 1)] + [
      (tEc + k * 2.6 + 0.5, 'stamp', 0.2) for k in range(int((S['placar'] - tEc) / 2.6) + 1)] + [
      (W('chute', 'placar') + 0.5, 'catch', 0.2), (W('Bola', 'placar', 0) + 0.5, 'catch', 0.2), (W('Bola', 'placar', 1) + 0.5, 'catch', 0.2), (W('Bola', 'placar', 2) + 0.5, 'stamp', 0.2),
      (W('Veredito', 'placar'), 'fail', 0), (S['loop'] + 0.45, 'stamp', 0), (tQ, 'cough', -0.2), (tQ + 0.6, 'squeak', 0),
      (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['velocidade'], 'hook'), (S['velocidade'], S['fogo'], 'ch1'), (S['fogo'], S['bola'], 'ch2'), (S['bola'], S['curva'], 'ch1'), (S['curva'], S['placar'], 'ch3'),
        (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
