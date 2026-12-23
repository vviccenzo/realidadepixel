from ep_jurassic import *
from audio_base import montar
EV = [(.1, 'avalanche', .2, 'big'), (g('mosquito'), 'squeak', 0), (g('sangue'), 'gulp', 0), (g('sai'), 'holo', .1), (g('parque'), 'stamp', 0, 'big'), (g('inteiro'), 'avalanche', 0), (g('Dá'), 'holo', 0), (g('problema'), 'scan', .1), (g('validade'), 'stamp', .1), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['ambar'], 'seal', 0), (a_('mosquito'), 'squeak', 0), (a_('procuraram'), 'scan', 0), (a_('insetos'), 'bounce', .1), (a_('dez'), 'holo', -.2), (a_('novinho'), 'avalanche', .2), (a_('Quanto'), 'scan', .1), (a_('Nada'), 'fail', 0, 'big'),
      (S['prazo'], 'seal', 0), (p_('desfaz') - .3, 'shatter', -.1), (p_('quinhentos'), 'stamp', 0), (p_('livro'), 'catch', .1), (p_('metade', 1), 'whoosh', .1, 'big'), (p_('metade', 2), 'whoosh', .1), (p_('gelo'), 'holo', 0), (p_('acabou'), 'fail', 0, 'big'),
      (S['idade'], 'seal', 0), (i_('sumiram'), 'whoosh', 0), (i_('sessenta'), 'scan', 0)] + [(i_('É') + i * .09, 'bounce', -.3 + .05 * i) for i in range(10)] + [(i_('sapo') - .3, 'squeak', .2), (i_('tapam'), 'holo', 0), (i_('não', 1), 'fail', 0),
      (S['galinha'], 'seal', 0), (c_('são'), 'avalanche', .2, 'big'), (c_('embriões'), 'scan', 0), (c_('cresceu'), 'zap', 0, 'big'), (c_('Eles'), 'fail', 0), (c_('bota'), 'gulp', .1), (c_('bota') + .35, 'bounce', .2),
      (n_('Nota'), 'scan', .3), (n_('impossível'), 'stamp', 0, 'big'), (n_('mosquito'), 'squeak', .1), (n_('venceu'), 'stamp', .1),
      (l_('Abriu'), 'whoosh', .1), (l_('galinha') - .1, 'stamp', .1, 'big'), (l_('galinha', 1), 'squeak', -.2, 'big'), (l_('verdade'), 'squeak', -.1), (l_('gostou'), 'laugh', 0), (l_('compraria'), 'catch', .1), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('impossível') - .35, n_('impossível') - .05)])
