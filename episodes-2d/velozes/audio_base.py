"""monta sfx.wav e musica.wav a partir dos eventos do episódio"""
import shutil, sys
def montar(EV, SIL, segs=('hook', 'ch1', 'ch2', 'ch3', 'ladder', 'verdict', 'hook')):
    sys.argv = ['x']
    import som2, musica2, novo as N
    D = N.DURATION; o = N.ORDEM; S = N.ST
    SEGS = [(S[k], (S[o[i + 1]] if i + 1 < len(o) else D + 1), segs[i]) for i, k in enumerate(o)]; SEGS[0] = (0,) + SEGS[0][1:]
    p = S['placar']; som2.MUSIC = False
    som2.build(D, SEGS, SIL, sorted(EV), final_t=D - .4); shutil.move('som2.wav', 'sfx.wav')
    musica2.build(D, SEGS, SIL, (p - 1, p), D - .6, 'musica.wav'); print('ok', D, len(EV))
