from ep_matrix import *
from audio_base import montar
EV = [(.1, 'whoosh', .2), (g('desviou'), 'whoosh', 0), (g('dobrando'), 'zap', 0, 'big'), (g('Tempo'), 'scan', 0), (g('raspando'), 'whoosh', -.1), (g('Mas'), 'holo', 0), (g('teria'), 'stamp', .1), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['reflexo'], 'seal', 0), (r_('acende'), 'zap', -.1, 'big'), (r_('leva'), 'scan', .1), (r_('segundo'), 'stamp', .1), (r_('começar'), 'step', 0),
      (S['bala'], 'seal', 0), (b_('pistola') - .1, 'stamp', .2, 'big'), (b_('anda'), 'whoosh', 0), (b_('trezentos'), 'holo', -.1), (b_('chega') - .3, 'stamp', .2), (b_('treze'), 'catch', 0), (b_('leva'), 'scan', 0), (b_('dezoito') - .5, 'whoosh', 0), (b_('dezoito') + .3, 'zap', 0, 'big'),
      (S['mosca'], 'seal', 0), (m_('mosca') - .1, 'squeak', 0, 'big'), (m_('percebe'), 'scan', 0), (m_('seu'), 'holo', -.1), (m_('chinelo'), 'whoosh', 0), (m_('Pra') + 2.3, 'stamp', 0, 'big'), (m_('quatro'), 'bounce', -.1), (m_('precisa'), 'avalanche', .1), (m_('dezoito'), 'fail', .1),
      (S['longe'], 'seal', 0), (f_('longe'), 'holo', 0), (f_('Enquanto'), 'stamp', .3), (f_('bala'), 'whoosh', 0), (f_('sete'), 'catch', 0, 'big'), (f_('tirar'), 'toss', 0), (f_('corpo'), 'whoosh', -.1),
      (n_('Nota'), 'scan', .3), (n_('impossível'), 'stamp', 0, 'big'), (n_('bala'), 'whoosh', .1), (n_('ganha'), 'catch', .1),
      (l_('Dobrou'), 'zap', 0), (l_('desviou'), 'toss', .3), (l_('bolinha'), 'whoosh', 0), (l_('coluna'), 'shatter', 0, 'big'), (l_('travou'), 'fail', 0), (l_('você'), 'holo', 0), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('impossível') - .35, n_('impossível') - .05)])
