from ep_skate import *
from audio_base import montar
EV = [(.1, 'whoosh', 0), (g('voador') - .2, 'zap', 0), (g('quinze'), 'holo', -.1), (g('cadê'), 'fail', 0), (g('Calma'), 'whoosh', .2), (g('existe'), 'catch', .1, 'big'), (g('pegadinha'), 'squeak', 0), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['ima'], 'seal', 0), (i_('flutua'), 'zap', 0, 'big'), (i_('Dentro'), 'holo', .1), (i_('travado'), 'stamp', .1), (i_('E'), 'scan', 0), (i_('duzentos'), 'shatter', .1, 'big'),
      (S['pista'], 'seal', 0), (p_('esconderam'), 'whoosh', 0), (p_('duzentos'), 'holo', 0), (p_('Saiu'), 'whoosh', 0), (p_('acabou'), 'stamp', .1, 'big'), (p_('acabou') + .1, 'fail', .1), (p_('dez'), 'scan', .2), (p_('desce'), 'squeak', 0),
      (S['jato'], 'seal', 0), (j_('jato') - .3, 'avalanche', .1, 'big'), (j_('Em'), 'whoosh', 0), (j_('turbinas') - .3, 'avalanche', 0), (j_('trinta'), 'holo', -.1), (j_('vinte'), 'holo', .1),
      (S['mar'], 'seal', 0), (m_('bebe'), 'gulp', .1), (m_('muito'), 'gulp', .1), (m_('barco'), 'step', 0), (m_('encher'), 'gulp', .2), (m_('errou'), 'fail', 0), (m_('Tchibum') - .1, 'avalanche', .2, 'big'), (m_('Tchibum') + .5, 'cough', .2),
      (n_('Nota'), 'scan', .3), (n_('possível'), 'stamp', 0, 'big'), (n_('pista'), 'holo', .1), (n_('combustível'), 'avalanche', .1),
      (l_('Pegou'), 'whoosh', 0), (l_('pulou'), 'toss', 0), (l_('pista') + .15, 'stamp', 0, 'big'), (l_('pista') + .25, 'whoosh', .3), (l_('pista') + .9, 'avalanche', .3, 'big'), (l_('ímã', 1), 'holo', -.2), (l_('jato'), 'avalanche', .2), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('possível') - .35, n_('possível') - .05)])
