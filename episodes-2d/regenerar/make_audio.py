"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_regenerar
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'whoosh', 0.2), (W('ferida'), 'scan', 0.1), (W('Corte'), 'seal', 0.2), (W('até'), 'holo', 0.2), (W('nasce'), 'catch', 0.1),
      (W('Um', 'gancho'), 'bounce', 0.1), (W('órgão'), 'holo', 0.1),
      (tO, 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['salamandra'], 'seal', 0), (W('Se', 'salamandra'), 'whoosh', 0.1), (W('células', 'salamandra'), 'scan', 0.1),
      (W('coringa', 'salamandra'), 'holo', 0.2), (W('osso', 'salamandra'), 'catch', 0.1), (W('músculo', 'salamandra'), 'catch', 0.1),
      (W('nervo', 'salamandra'), 'catch', 0.1), (W('Em', 'salamandra'), 'toss', 0.1), (W('Em', 'salamandra') + 0.8, 'toss', 0.1),
      (W('sem', 'salamandra'), 'holo', 0.2),
      (S['verme'], 'seal', 0), (W('Em', 'verme'), 'stamp', 0.1), (W('cortou', 'verme'), 'shatter', -0.1), (W('Um', 'verme'), 'scan', 0.1),
      (W('refez', 'verme'), 'bounce', 0.2), (W('farelo', 'verme') + 0.4, 'squeak', 0.1), (W('pessoa', 'verme'), 'bounce', 0.1),
      (S['figado'], 'seal', 0), (W('fígado', 'figado'), 'holo', 0.1), (W('metade', 'figado'), 'whoosh', 0.1), (W('seis', 'figado'), 'seal', 0.1),
      (W('oitenta', 'figado'), 'scan', 0.1), (W('Um', 'figado'), 'fail', 0), (W('cicatriz', 'figado'), 'fail', -0.1),
      (S['cicatriz'], 'seal', 0), (W('fechar', 'cicatriz'), 'zap', 0.1), (W('A', 'cicatriz'), 'holo', 0.1),
      (W('Pra', 'cicatriz'), 'squeak', 0), (W('trocar', 'cicatriz'), 'squeak', 0), (W('salamandra', 'cicatriz', 1), 'squeak', 0),
      (W('Cientistas', 'cicatriz') + 0.6, 'bounce', 0.1), (W('ninguém', 'cicatriz'), 'fail', 0),
      (W('fígado', 'placar') + 0.5, 'scan', 0.2), (W('Corte', 'placar') + 0.5, 'fail', 0.2), (W('Braço', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Cortou', 'loop'), 'squeak', 0.1), (W('esperando', 'loop'), 'step', 0), (W('Três', 'loop'), 'toss', 0.1), (W('Três', 'loop') + 0.5, 'laugh', -0.2),
      (W('A', 'loop'), 'holo', 0.3), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['salamandra'], 'hook'), (S['salamandra'], S['verme'], 'ch1'), (S['verme'], S['figado'], 'ch2'), (S['figado'], S['cicatriz'], 'ch3'),
        (S['cicatriz'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
