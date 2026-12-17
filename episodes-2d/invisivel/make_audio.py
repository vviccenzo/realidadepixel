"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_invisivel
from novo import W, ST, DURATION as D
S = ST
tO = W('O', 'gancho')
EV = [(0.0, 'step', 0), (W('invisível'), 'holo', 0.3), (W('Passar'), 'step', 0), (W('ver'), 'whoosh', 0.1), (W('perfeito'), 'holo', 0.1),
      (W('pegadinha'), 'stamp', 0.2), (W('cego'), 'fail', 0), (tO, 'whoosh', -0.2), (W('testar', 'gancho'), 'stamp', 0.1),
      (S['olho'], 'seal', 0), (S['olho'] + 1.6, 'whoosh', 0), (W('segurar', 'olho'), 'scan', 0.1), (W('cérebro', 'olho'), 'zap', 0.1),
      (W('Se', 'olho'), 'whoosh', 0.1), (W('cega', 'olho'), 'fail', 0),
      (S['capa'], 'seal', 0), (W('Em', 'capa'), 'stamp', 0.1), (W('desviaram', 'capa'), 'holo', 0.2), (W('doze', 'capa'), 'scan', 0.1),
      (W('Só', 'capa'), 'shatter', -0.1), (W('cores', 'capa'), 'shatter', -0.2), (W('nenhuma', 'capa'), 'fail', 0),
      (S['ra'], 'seal', 0), (W('dorme', 'ra'), 'squeak', 0), (W('esconde', 'ra'), 'gulp', 0), (W('esconde', 'ra') + 0.7, 'gulp', 0),
      (W('Assim', 'ra') + 0.6, 'bounce', 0.1), (W('fígado', 'ra', 1), 'holo', 0.2), (W('não', 'ra'), 'fail', -0.1),
      (S['precisaria'], 'seal', 0), (W('Um', 'precisaria'), 'holo', 0.1), (W('menos', 'precisaria'), 'scan', 0.1),
      (W('sobrariam', 'precisaria'), 'holo', 0.3), (W('qualquer', 'precisaria') + 0.9, 'squeak', 0.1),
      (W('capa', 'placar') + 0.5, 'scan', 0.2), (W('Corpo', 'placar') + 0.5, 'scan', 0.2), (W('Invisível', 'placar') + 0.5, 'fail', 0.2),
      (W('Veredito', 'placar'), 'stamp', 0),
      (W('Ficou', 'loop'), 'holo', 0.2), (W('saiu', 'loop'), 'step', 0), (W('saiu', 'loop') + 0.5, 'step', 0), (W('poste', 'loop'), 'bounce', 0.2),
      (W('poste', 'loop') + 0.05, 'step', 0.2), (W('A', 'loop'), 'holo', 0.3), (D - 0.6, 'whoosh', 0)]
SEGS = [(0, S['olho'], 'hook'), (S['olho'], S['capa'], 'ch1'), (S['capa'], S['ra'], 'ch2'), (S['ra'], S['precisaria'], 'ch3'),
        (S['precisaria'], S['placar'], 'ch1'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(W('Veredito', 'placar') - 0.45, W('Veredito', 'placar') - 0.05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D)
