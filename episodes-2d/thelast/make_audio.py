from ep_thelast import *
from audio_base import montar
EV = [(.1, 'avalanche', .2), (g('real'), 'stamp', .1, 'big'), (g('Ele'), 'step', 0), (g('sai'), 'squeak', 0), (g('cabeça'), 'shatter', 0, 'big'), (g('Será'), 'whoosh', .2), (g('gente'), 'fail', 0), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['formiga'], 'seal', 0), (S['formiga'] + .6, 'whoosh', 0), (a_('invade'), 'zap', 0), (a_('muda'), 'holo', .1), (a_('larga'), 'step', -.2), (a_('sobe'), 'step', 0), (a_('morde') + .05, 'stamp', 0, 'big'), (a_('morre'), 'fail', 0), (a_('talo'), 'squeak', 0), (a_('brota'), 'shatter', 0),
      (S['precisao'], 'seal', 0), (r_('vinte'), 'scan', -.2), (r_('meio-dia'), 'holo', -.1), (r_('úmido'), 'gulp', .1), (r_('entra'), 'scan', 0), (r_('músculos'), 'zap', 0, 'big'), (r_('puxa'), 'squeak', 0),
      (S['calor'], 'seal', 0), (c_('quente'), 'whoosh', 0, 'big'), (c_('corpo'), 'scan', .2), (c_('não'), 'cough', .1)] + [(c_('Testaram') + i * .12, 'bounce', -.2 + .05 * i) for i in range(7)] + [(c_('seis'), 'stamp', 0), (c_('param'), 'fail', 0),
      (S['febre'], 'seal', 0), (f_('febre'), 'whoosh', 0), (f_('barra'), 'cough', 0), (f_('esquenta', 1), 'avalanche', 0), (f_('acostuma'), 'catch', .1, 'big'), (f_('basta'), 'fail', 0), (f_('aprender'), 'squeak', 0), (f_('E', 1), 'step', -.2), (f_('formiga'), 'laugh', .1),
      (n_('Nota'), 'scan', .3), (n_('impossível'), 'stamp', 0, 'big'), (n_('Mas'), 'step', .3), (n_('formigas'), 'holo', .2),
      (l_('Acordou'), 'step', 0), (l_('torto'), 'squeak', 0), (l_('zumbi'), 'fail', 0), (l_('Mediu'), 'scan', .1), (l_('meio', 1), 'catch', 0), (l_('segunda-feira'), 'stamp', 0, 'big'), (l_('você'), 'holo', 0), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('impossível') - .35, n_('impossível') - .05)])
