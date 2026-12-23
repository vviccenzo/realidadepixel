from ep_round6 import *
from audio_base import montar
EV = [(.9 * i + .45, 'step', 0) for i in range(4)] + [(.1, 'whoosh', 0), (g('aguenta'), 'catch', .1), (g('quebra'), 'shatter', .1, 'big'), (g('errado'), 'shatter', 0, 'big'), (g('caiu'), 'whoosh', 0), (g('Dá'), 'holo', 0), (g('truque'), 'zap', .1), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['sorte'], 'seal', 0), (a_('dezoito'), 'holo', 0), (a_('cara'), 'toss', .1), (a_('Metade'), 'catch', .1), (a_('mil') - .3, 'stamp', 0, 'big'), (a_('primeiro'), 'gulp', -.1), (a_('péssimo'), 'fail', 0)] + [(a_('seguidos') + i * (a_('mil') - .3 - a_('seguidos')) / 18, 'bounce', -.3 + .035 * i) for i in range(18)] + [
      (S['fila'], 'seal', 0), (f_('quebrou'), 'squeak', .1), (f_('pula'), 'whoosh', 0), (f_('outro'), 'catch', .1), (f_('dezesseis'), 'holo', 0), (f_('nove'), 'fail', -.1, 'big'), (f_('sete'), 'bounce', .1), (f_('último'), 'zap', -.1),
      (S['vidro'], 'seal', 0), (v_('boxe'), 'whoosh', .1), (v_('aquecido'), 'avalanche', 0), (v_('esfriado'), 'shatter', 0, 'big'), (v_('espremida'), 'squeak', 0), (v_('quatro'), 'bounce', .1), (v_('dez'), 'stamp', .1),
      (S['truque'], 'seal', 0), (k_('escondidas'), 'holo', .2), (k_('ninguém'), 'fail', -.1), (k_('óculos'), 'catch', -.2), (k_('aparecem') - .3, 'zap', .2, 'big'), (k_('certa'), 'scan', 0), (k_('entrega'), 'whoosh', 0),
      (n_('Nota'), 'scan', .3), (n_('possível'), 'stamp', 0, 'big'), (n_('sorte'), 'fail', .1), (n_('óculos'), 'catch', .1),
      (l_('Pôs'), 'catch', 0), (l_('achou'), 'holo', .1), (l_('pulou'), 'whoosh', 0), (l_('errado') + .1, 'shatter', .1, 'big'), (l_('escuro'), 'fail', 0), (l_('lugar'), 'holo', .1), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('possível') - .35, n_('possível') - .05)])
