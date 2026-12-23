from ep_exterminador import *
from audio_base import montar
EV = [(.1, 'scan', .2), (g('pele'), 'holo', .2), (g('percebe'), 'laugh', -.2), (g('Por'), 'whoosh', 0), (g('baixo'), 'zap', 0, 'big'), (g('metal'), 'stamp', 0), (g('Já'), 'holo', 0), (g('fizeram'), 'whoosh', .1), (g('viva'), 'catch', .1, 'big'), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['pele'], 'seal', 0), (p_('células'), 'bounce', 0), (p_('cultivaram'), 'gulp', 0), (p_('pele', 1), 'holo', 0), (p_('vestiram'), 'whoosh', .1), (p_('sorriu'), 'catch', .1, 'big'), (p_('bochecha'), 'squeak', .1),
      (S['cola'], 'seal', 0), (k_('escorrega') - .5, 'squeak', .1), (k_('escorrega'), 'fail', .1), (k_('fiozinhos'), 'scan', 0), (k_('furinhos'), 'stamp', 0, 'big'), (k_('encheram'), 'gulp', 0), (k_('entra'), 'whoosh', 0), (k_('segura'), 'squeak', 0), (k_('botão'), 'catch', 0),
      (S['corte'], 'seal', 0), (c_('vestiram'), 'whoosh', 0), (c_('Cortaram'), 'zap', 0, 'big'), (c_('cobriram'), 'step', 0)] + [(c_('em') + i * .12, 'bounce', -.3 + .1 * i) for i in range(7)] + [(c_('fechou'), 'catch', 0, 'big'),
      (S['falta'], 'seal', 0), (f_('disfarçado'), 'holo', .2), (f_('sangue'), 'fail', 0), (f_('comida'), 'stamp', 0), (f_('dura') - .4, 'shatter', .1, 'big'), (f_('sente'), 'scan', 0), (f_('cócega'), 'squeak', 0),
      (n_('Nota'), 'scan', .3), (n_('parte'), 'stamp', 0, 'big'), (n_('existe'), 'catch', .1), (n_('disfarce'), 'fail', .1),
      (l_('Foi'), 'step', 0), (l_('mão'), 'step', 0), (l_('pele'), 'squeak', 0, 'big'), (l_('luva'), 'laugh', 0), (l_('descobriria'), 'scan', .1), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
