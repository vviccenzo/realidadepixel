from ep_velozes import *
from audio_base import montar
EV = [(.1, 'avalanche', 0), (g('arrancam'), 'stamp', 0, 'big'), (g('cofre'), 'whoosh', -.2), (g('arrastam'), 'avalanche', 0), (g('Dá'), 'holo', 0), (g('Um'), 'step', 0), (g('conta'), 'scan', .1), (g('chorar'), 'fail', 0, 'big'), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['peso'], 'seal', 0), (p_('com'), 'squeak', .1), (p_('milhões'), 'catch', .1), (p_('daria') + .6, 'stamp', .1, 'big')] + [(p_('É') + i * .11, 'bounce', -.2 + .04 * i) for i in range(10)] + [(p_('roda'), 'fail', .2),
      (S['pneu'], 'seal', 0), (S['pneu'] + .3, 'avalanche', 0), (u_('pneu'), 'stamp', -.1), (u_('agarrar'), 'squeak', 0), (u_('Passou'), 'avalanche', 0, 'big'), (u_('patina'), 'squeak', -.1), (u_('agarra'), 'stamp', -.2, 'big'),
      (S['conta'], 'seal', 0), (c_('velocidade'), 'scan', -.1), (c_('menos'), 'fail', 0), (c_('quatro'), 'stamp', 0), (c_('alcançava'), 'step', -.2), (c_('andando'), 'laugh', .1), (c_('igual'), 'whoosh', 0), (c_('sete'), 'zap', 0, 'big'),
      (S['truque'], 'seal', 0), (k_('gravaram'), 'holo', .1), (k_('arrastaram'), 'avalanche', -.1), (k_('verdade'), 'catch', 0), (k_('quatro'), 'stamp', -.1), (k_('oco') - .2, 'squeak', 0), (k_('picape'), 'shatter', 0, 'big'),
      (n_('Nota'), 'scan', .3), (n_('parte'), 'stamp', 0, 'big'), (n_('até'), 'catch', .1), (n_('fugir'), 'fail', .1),
      (l_('Amarrou'), 'step', 0), (l_('pisou'), 'avalanche', 0), (l_('só'), 'shatter', .1, 'big'), (l_('só') + .7, 'bounce', 0), (l_('puxando'), 'holo', -.2), (l_('largava'), 'whoosh', .2), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
