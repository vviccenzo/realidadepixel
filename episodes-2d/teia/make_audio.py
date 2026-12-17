"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(W('soltasse', 'gancho') + 0.1, 'whoosh', 0.3), (W('trem', 'gancho'), 'whoosh', 0.5), (W('Uma', 'gancho'), 'catch', 0.1),
      (W('O', 'gancho'), 'holo', 0.0), (W('O', 'gancho') + 0.05, 'zap', 0.2),
      (S['forca'], 'seal', 0), (S['forca'] + 1.0, 'whoosh', 0.3), (S['forca'] + 3.5, 'catch', 0.2), (W('trezentos', 'forca'), 'scan', 0.2),
      (W('trezentos', 'forca') + 0.4, 'stamp', 0.2)] + [
      (W('vinte', 'forca') - 0.3 + 0.075 * k + 0.2, 'squeak', 0.3) for k in range(0, 20, 2)] + [
      (W('pendurados', 'forca'), 'catch', 0.1),
      (S['seda'], 'seal', 0), (S['seda'] + 1.4, 'holo', 0.3), (W('E', 'seda'), 'scan', 0.0), (W('um', 'seda'), 'whoosh', 0.2),
      (W('E', 'seda', 1) + 0.6, 'toss', 0.1), (W('E', 'seda', 1) + 1.1, 'seal', 0.1), (W('Nessa', 'seda'), 'stamp', 0.0),
      (S['campea'], 'seal', 0), (W('dez', 'campea'), 'scan', 0.2), (W('dez', 'campea') + 1.2, 'bounce', 0.2), (W('coletes', 'campea'), 'stamp', -0.2),
      (W('E', 'campea', 1), 'whoosh', 0.0),
      (S['pulso'], 'seal', 0), (S['pulso'] + 0.8, 'scan', 0.2), (W('glândula', 'pulso'), 'fail', 0.2)] + [
      (W('comem', 'pulso') + k * 0.3, 'gulp', 0.2) for k in range(4)] + [
      (W('bicho-da-seda', 'pulso'), 'holo', 0.0), (W('seis', 'pulso'), 'scan', 0.0), (W('seis', 'pulso') + 0.8, 'stamp', 0.1),
      (W('Pra', 'pulso') + 0.3, 'whoosh', -0.2), (W('Pra', 'pulso') + 0.6, 'fail', -0.2), (W('Pra', 'pulso') + 0.8, 'cough', -0.2),
      (W('seda', 'placar') + 0.5, 'stamp', 0.2), (W('Parar', 'placar') + 0.5, 'stamp', 0.2), (W('Teia', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar') + 0.6, 'stamp', 0),
      (W('Soltou', 'loop'), 'whoosh', 0.0), (W('grudou', 'loop'), 'catch', 0.0), (W('teto', 'loop'), 'squeak', 0.0),
      (W('A', 'loop'), 'holo', 0.0), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['forca'], 'hook'), (S['forca'], S['seda'], 'ch1'), (S['seda'], S['campea'], 'ch2'), (S['campea'], S['pulso'], 'ch3'),
        (S['pulso'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
