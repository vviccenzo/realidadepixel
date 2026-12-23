from ep_teia import *
from audio_base import montar
EV = [(.1, 'avalanche', .2), (g('trem'), 'whoosh', .2), (g('só'), 'zap', -.1), (3.1, 'stamp', .1, 'big'), (g('fio'), 'squeak', 0), (g('difícil'), 'holo', 0), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['forca'], 'seal', 0), (S['forca'] + .2, 'whoosh', .3), (f_('quatro'), 'holo', .2), (f_('segurar'), 'scan', 0), (f_('mil'), 'stamp', 0, 'big')] + [(f_('trinta') - .1 + i * .15, 'bounce', -.2 + .04 * i) for i in range(10)] + [(f_('pendurados'), 'squeak', 0),
      (S['seda'], 'seal', 0), (s_('seda'), 'scan', -.2), (s_('pouco'), 'catch', -.1), (s_('um'), 'holo', .1), (s_('faixa'), 'stamp', 0), (s_('acertou'), 'catch', .1, 'big'),
      (S['campea'], 'seal', 0), (c_('absorver'), 'avalanche', 0, 'big'), (c_('absorver') + .3, 'squeak', 0), (c_('uma'), 'step', 0), (c_('Madagascar'), 'holo', 0), (c_('dez'), 'zap', 0), (c_('dez') + .4, 'stamp', .1), (c_('coletes'), 'toss', -.2),
      (S['pulso'], 'seal', 0), (S['pulso'] + .4, 'scan', .1), (p_('glândula'), 'fail', 0)] + [(p_('comem') + i * .28, 'gulp', 0) for i in range(4)] + [(p_('genes'), 'zap', -.2), (p_('bicho-da-seda'), 'catch', -.2), (p_('fez'), 'whoosh', 0), (p_('seis'), 'zap', .2), (p_('fábrica'), 'holo', 0), (p_('lagarta'), 'bounce', -.1, 'big'),
      (n_('Nota'), 'scan', .3), (n_('parte'), 'stamp', 0, 'big'), (n_('teia'), 'catch', .1), (n_('reprova'), 'fail', .1),
      (l_('Encheu'), 'scan', 0), (l_('mirou'), 'toss', 0), (l_('teto'), 'whoosh', 0), (l_('grudou'), 'catch', 0, 'big'), (l_('teia'), 'squeak', 0), (l_('mira'), 'fail', .1), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
