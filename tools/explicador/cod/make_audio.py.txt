from ep_titanic import *
from audio_base import montar
EV = [(.2, 'cough', -.2), (g('subido'), 'toss', -.1), (g('subido') + .45, 'avalanche', 0), (g('porta'), 'stamp', 0), (g('Espaço'), 'holo', 0), (g('só'), 'fail', 0), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['agua'], 'seal', 0), (S['agua'] + .3, 'scan', -.2), (a_('dois'), 'stamp', .1, 'big'), (a_('congelava'), 'step', .2), (a_('sal'), 'bounce', .2), (a_('calor'), 'whoosh', 0), (a_('vinte'), 'zap', .1, 'big'), (a_('Quem'), 'scan', -.2), (a_('quinze'), 'holo', .1), (a_('trinta'), 'stamp', 0),
      (S['porta'], 'seal', 0), (S['porta'] + .1, 'whoosh', -.2), (p_('mais'), 'holo', .1), (p_('boiar'), 'bounce', 0), (p_('afunda') - .1, 'stamp', 0), (p_('Sobe'), 'toss', .2), (p_('Sobe') + .2, 'catch', .2), (p_('desce'), 'avalanche', .1), (p_('três'), 'stamp', .1, 'big'), (p_('cobre'), 'gulp', 0),
      (S['teste'], 'seal', 0), (S['teste'] + .3, 'catch', -.2), (t_('especialista'), 'holo', 0), (t_('dublês'), 'bounce', .1), (t_('dublês') + .15, 'bounce', .2), (t_('Primeiro'), 'catch', -.2), (t_('afundou') - .3, 'avalanche', 0), (t_('Reprovado'), 'stamp', 0, 'big'), (t_('Reprovado') + .2, 'fail', 0),
      (S['jeito'], 'seal', 0), (j_('joelhos'), 'bounce', 0), (j_('peito'), 'holo', .2), (j_('Melhorou'), 'catch', 0), (j_('tremer'), 'squeak', 0), (j_('esquentar'), 'zap', 0), (j_('colete') - .3, 'toss', 0), (j_('colete') + .45, 'catch', .1), (j_('talvez'), 'stamp', 0, 'big'),
      (n_('Nota'), 'scan', .3), (n_('parte'), 'stamp', 0, 'big'), (n_('posição'), 'holo', .1), (n_('sorte'), 'bounce', .1),
      (l_('Subiu'), 'step', 0), (l_('Subiu') + .5, 'bounce', .2), (l_('água') - .2, 'avalanche', 0), (l_('água') + .5, 'gulp', 0), (l_('colete'), 'catch', .2), (l_('Sobrou'), 'laugh', .3), (l_('dividia'), 'holo', -.2), (l_('ficava'), 'holo', .2), (l_('Comenta'), 'bounce', .2)]
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
