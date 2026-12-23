"""efeitos (som2) + trilha (musica2), com tempos tirados da narração (padrão v2: momentos grandes com 'big')"""
import shutil, sys
sys.argv = ['x']
import som2, musica2
from ep_delorean import *
EV = [(1.7, 'step', 0), (2.0, 'step', .1), (2.45, 'catch', .1), (tAc, 'avalanche', 0), (tAc + .75, 'whoosh', -.2), (g('hora') - .1, 'zap', .3), (tSum, 'shatter', .2, 'big'), (tSum + .05, 'zap', .2, 'big'),
      (tSum + .75, 'bounce', .2), (tSum + 1.55, 'bounce', .2), (g('Remo'), 'toss', -.2), (g('Uót'), 'laugh', .4), (g('dá'), 'scan', .3),
      (S['carro'], 'seal', 0), (S['carro'] + .1, 'whoosh', -.3), (c_('o'), 'holo', -.2), (c_('O'), 'holo', .2), (tIno, 'zap', 0), (tAbr, 'whoosh', .1), (tAbr + .3, 'catch', .1), (tCv, 'stamp', -.1), (tEle - .15, 'catch', 0),
      (tEle, 'avalanche', 0), (c_('sim'), 'catch', .2), (tVel, 'scan', 0), (tPar, 'stamp', .1), (c_('sete'), 'fail', .1),
      (S['energia'], 'seal', 0), (e_('máquina'), 'zap', -.2), (e_('um'), 'scan', .1), (tGw, 'stamp', 0, 'big'), (tRe, 'whoosh', 0), (e_('reator'), 'holo', .2), (e_('usina'), 'gulp', 0), (tJu + .4, 'scan', 0), (tDz + .2, 'stamp', 0, 'big'), (e_('acelerando'), 'avalanche', 0),
      (S['futuro'], 'seal', 0), (f_('já'), 'catch', 0), (tQua, 'holo', -.2), (f_('devagar'), 'squeak', .2), (tCos, 'whoosh', 0), (f_('oitocentos'), 'scan', -.2), (f_('dois'), 'stamp', .1, 'big'), (tPul, 'whoosh', .2), (tPul + .1, 'zap', .2), (f_('rodar'), 'scan', 0), (f_('luz'), 'stamp', 0),
      (S['passado'], 'seal', 0), (b_('Aí'), 'fail', 0), (tMat, 'holo', 0), (b_('atalho'), 'whoosh', .2), (tMin, 'zap', .2, 'big'), (tPre, 'scan', 0), (tNum, 'squeak', .2), (b_('ninguém'), 'fail', -.2), (tHaw, 'whoosh', 0), (tPro + .3, 'stamp', .2),
      (p_('Nota'), 'scan', .3), (tPt, 'stamp', 0, 'big'), (tFu, 'catch', .2), (tPa, 'holo', .2), (p_('ninguém'), 'cough', -.2),
      (S['loop'], 'whoosh', 0), (tDi, 'scan', 0), (tCh, 'shatter', 0), (tCh + .3, 'whoosh', .1), (tCh + .8, 'step', 0), (tCh + 1.1, 'step', 0), (l_('trilionésimos'), 'holo', -.2), (tMu, 'toss', .3), (l_('multa'), 'fail', 0, 'big'),
      (l_('passado'), 'holo', -.2), (l_('futuro', 1), 'holo', .2), (tCom, 'bounce', .2), (tCom + .1, 'laugh', .4)]
SEGS = [(0, S['carro'], 'hook'), (S['carro'], S['energia'], 'ch1'), (S['energia'], S['futuro'], 'ch2'), (S['futuro'], S['passado'], 'ch3'), (S['passado'], S['placar'], 'ladder'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(tPt - .35, tPt - .05)]
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - .4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1, S['placar']), D - .6, 'musica.wav'); print('ok', D, len(EV))
