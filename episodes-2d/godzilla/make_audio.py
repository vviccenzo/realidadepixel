from ep_godzilla import *
from audio_base import montar
from eventos import eventos
EV = eventos("""
gancho | Godzíla avalanche ; mar gulp; pisa stamp 0 ! ; cidade stamp; inteira stamp 0 ! ; ele whoosh; caísse whoosh; caísse+.75 avalanche 0 ! ; caísse+.72 stamp 0 ! ; Um scan; Remo toss; Uót laugh .4
peso | * seal; Pega step; quatro scan -.2; oito stamp; estica squeak; cem stamp 0 ! ; vinte holo; largo squeak; comprido squeak .2; quinze stamp 0 ! 
osso | * seal; engrossa squeak; seiscentas catch; Peso stamp; Força fail; vinte stamp 0 ! ; mais shatter; cama squeak; vinte#1 bounce; quatro bounce; pessoas bounce; cima avalanche 0 !
agua | * seal; Porque gulp; gigante whoosh; segura holo; maior whoosh; cento scan
praia | * seal; areia step; esmaga stamp 0 ! ; consegue cough; monstro squeak; mais avalanche; seiscentas stamp 0 !
placar | Nota scan .3; impossível stamp 0 ! ; desaba+.25 avalanche 0 ! ; boiava gulp
loop | Cresceu squeak; metros stamp; primeiro step; passo step; caiu whoosh; caiu+.4 avalanche .1 ! ; Godzíla stamp -.2; King stamp .2; Comenta laugh .3
""")
montar(EV, [(n_('impossível') - .35, n_('impossível') - .05)])
