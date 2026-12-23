from ep_casa import *
from audio_base import montar
from eventos import eventos
EV = eventos("""
gancho | amarra squeak; sai whoosh 0 ! ; Quantos squeak -.2; casa#1 holo; Já whoosh; três catch 0 ! ; Remo toss; Uót laugh .4
feito | * seal; trezentos avalanche 0 ! ; cinco scan; subiu whoosh 0 ! ; três catch; hora scan .2
balao | * seal; festa fail; Cada squeak; 2,4#0 stamp ; porta catch .2; Juntos whoosh; prédio stamp .2 ! ; leve bounce
helio | * seal; litro squeak; grama catch; clipe bounce; Cada squeak; sete stamp; Trezentos whoosh; duas stamp 0 !
festa | * seal; Cada squeak; catorze catch; casinha whoosh; cento avalanche 0 ! ; sua squeak; Pesa stamp 0 ! ; praticamente stamp 0 !
placar | Nota scan .3; parte stamp 0 ! ; Casinha catch -.1; sua fail .1
loop | Amarrou squeak; subiu whoosh 0 ! ; cachorro bounce; Com squeak; dando laugh; tchau catch; você holo; amarraria bounce; balão bounce; Comenta laugh .3
""".replace('2,4#0 stamp ;', ''))
EV.append((b_('2,4 M'), 'stamp', 0))
montar(sorted(EV, key=lambda e: e[0]), [(n_('parte') - .35, n_('parte') - .05)])
