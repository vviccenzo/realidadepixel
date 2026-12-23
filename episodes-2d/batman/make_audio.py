from ep_batman import *
from audio_base import montar
EV = [(g('pulasse') + .1, 'toss', 0), (g('capa') + .1, 'whoosh', 0), (g('abre'), 'stamp', 0, 'big'), (g('plana'), 'whoosh', .2), (g('problema'), 'fail', 0), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['voo'], 'seal', 0), (v_('cento'), 'holo', -.2), (v_('planaria') - .2, 'whoosh', -.1), (v_('trezentos'), 'stamp', .1, 'big'), (v_('São'), 'bounce', -.1), (v_('São') + .25, 'bounce', 0), (v_('São') + .5, 'bounce', .1), (v_('acertou'), 'catch', .2),
      (S['asa'], 'seal', 0), (a_('ar'), 'whoosh', 0), (a_('empurra'), 'whoosh', .1), (a_('quatro'), 'stamp', 0), (a_('metade'), 'scan', 0), (a_('bem'), 'avalanche', 0),
      (S['chao'], 'seal', 0), (S['chao'] + .3, 'whoosh', -.2), (h_('cento'), 'zap', 0), (h_('oitenta'), 'holo', 0), (h_('atropelado'), 'whoosh', 0), (h_('chão', 1) - .1, 'avalanche', 0, 'big'), (h_('chão', 1) - .08, 'stamp', 0, 'big'),
      (S['caixas'], 'seal', 0), (x_('conseguiu'), 'catch', 0), (x_('saltou'), 'toss', -.2), (x_('saltou') + .4, 'whoosh', 0), (x_('em') + .35, 'avalanche', .1, 'big'), (x_('dezoito'), 'holo', -.1), (x_('Não'), 'whoosh', 0), (x_('leva'), 'catch', .1),
      (n_('Nota'), 'scan', .3), (n_('parte'), 'stamp', 0, 'big'), (n_('voa'), 'catch', .1), (n_('pouso'), 'fail', .1),
      (l_('Pulou'), 'toss', 0), (l_('planou'), 'whoosh', 0), (l_('parede') + .1, 'stamp', .1, 'big'), (l_('parede') + .15, 'squeak', .1), (l_('Uót'), 'bounce', -.2), (l_('Da') + 1.2, 'squeak', 0), (l_('capa', 1), 'holo', -.2), (l_('elevador'), 'holo', .2), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
