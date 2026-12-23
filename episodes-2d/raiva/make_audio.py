"""efeitos (som2, sem música) + trilha (musica2), com tempos tirados da narração. Padrão v2: momentos grandes com 'big'."""
import shutil, sys
sys.argv = ['x']
import som2, musica2
import ep_raiva as R
from novo import W, ST, DURATION as D
S = ST
g = lambda p, k=0: W(p, 'gancho', k)
a = lambda p, k=0: W(p, 'adrenalina', k)
m = lambda p, k=0: W(p, 'massa', k)
f = lambda p, k=0: W(p, 'forca', k)
v = lambda p, k=0: W(p, 'volta', k)
p_ = lambda p, k=0: W(p, 'placar', k)
l = lambda p, k=0: W(p, 'loop', k)
ST_ = R.STEP
tTr = g('transformasse'); tGi = g('gigante'); tLev = g('levantando'); tGrab = tLev + 0.3; tUp = tLev + 1.1; tVo = g('voltando'); tS = tVo + 0.35
EV = [(0.25, 'cough', -0.1)]
# gancho: cresce em 4 passos, gola rasga, carro acima da cabeça, carro no chão, encolhe
EV += [(tTr + i * ST_, 'bounce', 0.2) for i in range(4)] + [(tTr + 0.5, 'shatter', -0.3), (tTr + 4 * ST_, 'stamp', 0.1, 'big')]
EV += [(tGi, 'whoosh', 0.1), (g('Três'), 'holo', -0.2), (tGrab, 'catch', 0.2), (tGrab + 0.2, 'avalanche', -0.2), (tUp, 'stamp', 0.0, 'big'),
       (tVo + 0.28, 'stamp', 0.2)] + [(tS + i * ST_, 'squeak', 0.1) for i in range(4)]
EV += [(g('O'), 'whoosh', -0.2), (g('quatrocentos'), 'holo', 0.1), (g('Remo'), 'toss', 0), (g('testa'), 'catch', 0),
       (g('Uót'), 'laugh', 0.4), (g('medidor') + 0.2, 'bounce', 0.4), (g('dá'), 'scan', 0.3)]
# adrenalina: monitor calmo, raiva, gota entra no coração, coração dispara, régua
tCo = a('coração')
EV += [(S['adrenalina'], 'seal', 0), (a('bravo'), 'cough', 0), (a('adrenalina'), 'gulp', 0), (a('adrenalina') + 0.9, 'catch', 0.1),
       (a('pressão'), 'zap', 0.2), (a('briga'), 'whoosh', -0.1), (a('Mas'), 'scan', 0), (a('milímetro'), 'fail', 0)]
EV += [(tCo + i * 0.42, 'step', 0.1) for i in range(8)]   # batimento acelerado
# massa: gigante cai na gangorra, 6 pessoas, cronômetro, nada vira matéria, hambúrgueres
EV += [(S['massa'], 'seal', 0), (m('gigante') + 0.1, 'stamp', 0.3), (m('quinhentos'), 'holo', 0.1), (m('faltam'), 'whoosh', 0.1)]
EV += [(m('peso') + 0.05 + i * 0.27, 'bounce', 0.15 + 0.05 * i) for i in range(6)]
EV += [(m('aparecendo'), 'scan', 0.1), (m('nada'), 'fail', 0)]
EV += [(m('comer') + i * 0.3, 'toss', -0.1 + 0.03 * i) for i in range(8)] + [(m('hambúrgueres'), 'zap', 0), (m('hambúrgueres') + 1.0, 'gulp', 0)]
# força: carro chega, recorde (barra já com 511), metade, anos, o Remo não ergue nada
tQ = f('quinhentos')
EV += [(S['forca'], 'seal', 0), (f('E'), 'whoosh', 0.3), (f('mil'), 'stamp', 0.2), (f('O'), 'step', -0.2), (f('O') + 0.25, 'step', -0.2),
       (tQ + 0.6, 'stamp', 0.0, 'big'), (tQ + 0.3, 'avalanche', -0.1), (f('metade'), 'holo', 0.2), (f('E', 1) + 0.55, 'stamp', -0.1)]
EV += [(f('anos') + i * 0.16, 'toss', 0.2) for i in range(6)] + [(f('não') + 0.35, 'squeak', 0), (f('não') + 0.8, 'fail', 0)]
# volta: encolhe, 430 kg pra onde, carne vira fumaça, armadura montando com motores
tAr = v('armadura')
EV += [(S['volta'], 'seal', 0), (v('Os'), 'holo', 0.1)] + [(v('sumir') + i * ST_, 'squeak', 0.1) for i in range(4)]
EV += [(v('onde'), 'bounce', 0.3), (v('estalo'), 'catch', 0.2), (v('estalo') + 0.05, 'whoosh', 0.2), (v('estalo') + 0.3, 'fail', 0.2)]
EV += [(tAr - 0.1 + i * 0.25, 'stamp', 0) for i in range(4)] + [(v('motores'), 'scan', 0.2), (v('vestida'), 'toss', 0.2), (v('engenharia'), 'zap', 0)]
# placar: carimbo IMPOSSÍVEL (com silêncio leve antes), vermelho sim, verde não
EV += [(p_('Nota'), 'scan', 0.3), (p_('impossível'), 'stamp', 0.0, 'big'), (p_('vermelho'), 'zap', 0), (p_('verde') + 0.1, 'fail', 0.2)]
# loop: raiva, fica vermelho (punch), camisa inteira, suor, comenta aí
EV += [(l('Ficou'), 'cough', 0), (l('vermelho') - 0.05, 'zap', 0, 'big'), (l('rasgou'), 'catch', 0.2), (l('suou'), 'squeak', 0),
       (l('suou') + 0.4, 'squeak', -0.2), (l('Comenta'), 'bounce', 0.2), (l('Comenta') + 0.1, 'laugh', 0.4)]
SEGS = [(0, S['adrenalina'], 'hook'), (S['adrenalina'], S['massa'], 'ch1'), (S['massa'], S['forca'], 'ch2'), (S['forca'], S['volta'], 'ch3'),
        (S['volta'], S['placar'], 'ladder'), (S['placar'], S['loop'], 'verdict'), (S['loop'], D + 1, 'hook')]
SIL = [(p_('impossível') - 0.35, p_('impossível') - 0.05)]   # silêncio leve (25%) antes do veredito
som2.MUSIC = False
som2.build(D, SEGS, SIL, EV, final_t=D - 0.4); shutil.move('som2.wav', 'sfx.wav')
musica2.build(D, SEGS, SIL, (S['placar'] - 1.0, S['placar']), D - 0.6, 'musica.wav'); print('ok', D, len(EV))
