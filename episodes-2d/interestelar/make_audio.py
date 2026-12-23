from ep_interestelar import *
from audio_base import montar
EV = [(.1, 'avalanche', 0), (g('hora'), 'holo', 0), (g('sete'), 'stamp', 0, 'big'), (g('corre'), 'whoosh', -.2), (g('onda'), 'avalanche', -.3, 'big'), (g('envelheceu'), 'fail', .1), (g('Isso'), 'holo', 0), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['gps'], 'seal', 0), (p_('celular'), 'holo', .1), (p_('Os'), 'whoosh', 0), (p_('trinta'), 'scan', 0), (p_('erraria'), 'whoosh', .1), (p_('dez'), 'stamp', .1, 'big'),
      (S['gravidade'], 'seal', 0), (v_('fraca'), 'holo', 0), (v_('quanto'), 'squeak', 0), (v_('devagar'), 'scan', 0), (v_('Pesou') + .1, 'stamp', 0, 'big'), (v_('Pesou') + .12, 'avalanche', 0),
      (S['cabeca'], 'seal', 0), (c_('puseram'), 'step', .2), (c_('puseram') + .4, 'step', .2), (c_('trinta'), 'scan', 0), (c_('cima'), 'catch', .1, 'big'), (c_('cabeça'), 'zap', 0), (c_('pés'), 'bounce', .1), (c_('noventa'), 'holo', 0),
      (S['buraco'], 'seal', 0), (b_('sete'), 'whoosh', 0), (b_('sessenta'), 'stamp', 0), (b_('sessenta', 1), 'zap', 0, 'big'), (b_('buraco'), 'avalanche', 0, 'big'), (b_('girando'), 'whoosh', 0), (b_('limite'), 'scan', .2), (b_('Um'), 'step', 0), (b_('fecha'), 'catch', .1),
      (n_('Nota'), 'scan', .3), (n_('parte'), 'stamp', 0, 'big'), (n_('tempo'), 'catch', .1), (n_('planeta'), 'fail', .1),
      (l_('Ficou'), 'holo', 0), (l_('voltou'), 'avalanche', 0), (l_('sete'), 'stamp', 0), (l_('Com'), 'avalanche', 0, 'big'), (l_('juros'), 'fail', 0), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
