"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from novo import W, ST, DURATION as D
S = ST
EV = [(0.0, 'whoosh', 0.0), (1.2, 'whoosh', 0.2), (W('Você', 'gancho') - 0.3, 'step', 0.0), (W('Você', 'gancho') + 0.6, 'whoosh', 0.2),
      (W('Você', 'gancho') + 1.5, 'whoosh', 0.2), (W('envelheceu', 'gancho') - 0.4, 'holo', 0.3), (W('O', 'gancho'), 'scan', 0.0),
      (W('O', 'gancho', 1), 'holo', 0.0),
      (S['gps'], 'seal', 0), (W('celular', 'gps'), 'bounce', -0.3), (W('Os', 'gps'), 'whoosh', 0.0), (W('trinta', 'gps'), 'stamp', -0.2),
      (W('dez', 'gps'), 'squeak', 0.0), (W('bairro', 'gps'), 'fail', 0.0),
      (S['gravidade'], 'seal', 0), (W('sete', 'gravidade'), 'step', -0.3), (W('quarenta', 'gravidade'), 'bounce', 0.3), (W('Ou', 'gravidade'), 'holo', 0.0),
      (S['cabeca'], 'seal', 0), (W('trinta', 'cabeca'), 'scan', 0.2), (W('O', 'cabeca'), 'zap', 0.2), (W('Sua', 'cabeca'), 'scan', 0.0),
      (W('noventa', 'cabeca'), 'stamp', -0.2), (W('noventa', 'cabeca') + 0.5, 'laugh', 0.0),
      (S['buraco'], 'seal', 0), (W('sessenta', 'buraco'), 'scan', 0.0), (W('Pra', 'buraco'), 'whoosh', 0.0), (W('gira', 'buraco'), 'zap', 0.0),
      (W('uma', 'buraco', 1), 'scan', 0.2), (W('Qualquer', 'buraco') + 1.0, 'fail', 0.0),
      (W('tempo', 'placar') + 0.5, 'stamp', 0.2), (W('Uma', 'placar') + 0.5, 'stamp', 0.2), (W('Planeta', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar') + 0.6, 'stamp', 0),
      (W('voltou', 'loop'), 'avalanche', 0.2), (W('boleto', 'loop'), 'stamp', 0.0), (W('A', 'loop'), 'whoosh', -0.2), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['gps'], 'hook'), (S['gps'], S['gravidade'], 'ch1'), (S['gravidade'], S['cabeca'], 'ch2'), (S['cabeca'], S['buraco'], 'ch3'),
        (S['buraco'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
