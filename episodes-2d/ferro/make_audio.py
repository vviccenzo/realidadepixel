from ep_ferro import *
from audio_base import montar
from eventos import eventos
EV = eventos("""
gancho | liga zap; jatos whoosh; sai whoosh .2 ! ; Dá holo; Já catch 0 ! ; voa whoosh; quatro scan; Remo toss; Uót laugh .4
traje | * seal; duas catch -.2; cada catch .2; uma catch; Juntas whoosh; mil stamp 0 ! ; mais avalanche; asa fail; empurrão whoosh 0 !
recorde | * seal; rápido whoosh; dezenove scan; cento stamp 0 ! ; Passa whoosh .3 !
tanque | * seal; bebem gulp; quatro scan; nove catch; acabou fail 0 ! ; acabou+.8 stamp; Leva bounce; mais#1 bounce; combustível bounce; pesa stamp 0 !
casca | * seal; empurram whoosh; cento catch; casca stamp; centímetro scan; cento#1 stamp 0 ! ; Sobram holo; onze fail; levantar squeak
placar | Nota scan .3; parte stamp 0 ! ; Voar catch -.1; armadura fail .2
loop | Ligou zap; jatos whoosh; armadura whoosh .2 ! ; ele fail; você holo; onde bounce; Comenta laugh .3
""")
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
