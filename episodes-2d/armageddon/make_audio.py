from ep_armageddon import *
from audio_base import montar
EV = [(.1, 'avalanche', .1, 'big'), (g('gigante'), 'whoosh', 0), (g('pôr'), 'squeak', 0), (g('dentro'), 'gulp', .1), (g('racha'), 'shatter', 0, 'big'), (g('racha') + .1, 'avalanche', 0), (g('salva'), 'catch', -.2), (g('Daria'), 'holo', 0), (g('conta'), 'fail', .1), (g('outro'), 'whoosh', .1), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['bomba'], 'seal', 0), (b_('asteroide'), 'whoosh', 0), (b_('mil'), 'scan', 0), (b_('quase'), 'holo', 0), (b_('Brasília'), 'catch', -.1), (b_('calcularam'), 'scan', .1), (b_('bilhão') - .2, 'avalanche', .1), (b_('bilhão') + .7, 'stamp', .1, 'big'),
      (S['pedacos'], 'seal', 0), (p_('Rachou') + .2, 'shatter', 0), (p_('continuam'), 'whoosh', 0), (p_('duas', 1), 'stamp', -.1, 'big'), (p_('duas', 1) + .25, 'stamp', .2, 'big'),
      (S['batida'], 'seal', 0), (v_('NASA'), 'whoosh', -.1), (v_('bateu'), 'stamp', .1, 'big'), (v_('bateu') + .1, 'shatter', .1), (v_('Jogou'), 'whoosh', 0), (v_('hora'), 'scan', 0), (v_('pedra'), 'holo', .1), (v_('meta'), 'scan', 0), (v_('segundos'), 'bounce', -.2), (v_('Mudou'), 'whoosh', 0), (v_('trinta'), 'catch', .1, 'big'),
      (S['cedo'], 'seal', 0), (c_('cedo'), 'catch', 0), (c_('empurrãozinho'), 'stamp', .2), (c_('vira'), 'whoosh', 0), (c_('enorme'), 'catch', -.2), (c_('Deixou'), 'fail', 0), (c_('nem'), 'whoosh', -.1), (c_('lugar'), 'avalanche', -.2, 'big'),
      (n_('Nota'), 'scan', .3), (n_('parte'), 'stamp', 0, 'big'), (n_('Bomba'), 'fail', .1), (n_('Batida'), 'catch', .1),
      (l_('Desviou') + .3, 'stamp', 0), (l_('direto'), 'whoosh', .1), (l_('dele'), 'avalanche', .1, 'big'), (l_('dele') + .05, 'shatter', .1), (l_('bomba'), 'holo', -.2), (l_('batida'), 'holo', .2), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
