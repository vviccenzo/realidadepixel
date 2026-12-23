from ep_transformers import *
from audio_base import montar
EV = [(.1, 'whoosh', -.2), (g('levanta'), 'squeak', 0), (g('vira'), 'shatter', 0), (g('robô'), 'stamp', 0, 'big'), (g('sai'), 'step', 0), (g('correndo'), 'step', .1), (g('correndo') + .35, 'step', -.1), (g('Peça'), 'squeak', 0), (g('roda'), 'scan', 0), (g('Isso'), 'holo', 0), (g('Existe'), 'catch', 0), (g('gente'), 'zap', 0, 'big'), (g('Remo'), 'toss', 0), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['turco'], 'seal', 0), (t_('pegou'), 'holo', 0), (t_('braços'), 'squeak', 0), (t_('hidráulicos'), 'gulp', 0), (t_('portas'), 'squeak', .1), (t_('cabeça'), 'catch', .1), (t_('fica'), 'avalanche', 0), (t_('pé'), 'stamp', 0, 'big'), (t_('ninguém'), 'fail', -.1), (t_('anda'), 'fail', .1),
      (S['japao'], 'seal', 0), (j_('quase'), 'whoosh', .2), (j_('duas'), 'bounce', 0), (j_('vira'), 'squeak', 0), (j_('minuto'), 'stamp', 0, 'big'), (j_('chega'), 'whoosh', 0), (j_('Ele'), 'step', 0), (j_('anda'), 'step', .1),
      (S['passo'], 'seal', 0), (p_('anda'), 'step', 0), (p_('cem'), 'scan', .1), (p_('hora'), 'step', 0), (p_('tartaruga'), 'squeak', 0), (p_('passa'), 'laugh', .2), (p_('fica'), 'squeak', 0), (p_('tombo') + .55, 'stamp', .1, 'big'), (p_('tombo') + .6, 'avalanche', .1), (p_('bem'), 'step', 0),
      (S['tamanho'], 'seal', 0), (z_('robô'), 'squeak', 0), (z_('enorme'), 'stamp', 0, 'big'), (z_('mesmo'), 'catch', 0), (z_('cresce'), 'whoosh', 0), (z_('fino'), 'holo', 0), (z_('primeiro'), 'whoosh', -.1), (z_('amassa'), 'shatter', 0, 'big'),
      (n_('Nota'), 'scan', .3), (n_('possível'), 'stamp', 0, 'big'), (n_('Virar'), 'squeak', .2), (n_('Correr'), 'fail', .1),
      (l_('Transformou'), 'squeak', 0), (l_('robô'), 'stamp', .1), (l_('multa'), 'stamp', 0, 'big'), (l_('vaga'), 'laugh', 0), (l_('ver'), 'squeak', .1), (l_('Comenta'), 'laugh', .3)]
montar(EV, [(n_('possível') - .35, n_('possível') - .05)])
