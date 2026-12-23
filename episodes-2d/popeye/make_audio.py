from ep_popeye import *
from audio_base import montar
from eventos import eventos
EV = eventos("""
gancho | abre squeak -.2; lata catch; fica whoosh; forte stamp 0 ! ; Espinafre holo; Cientistas scan; proibir stamp 0 ! ; proibir+.05 fail; Remo toss; Uót laugh .4
teste | * seal; Quarenta bounce; seis bounce; homens avalanche; treinou squeak; dez stamp; Uns catch -.2; Outros holo .2; saber fail .2; músculo catch -.2 ! ; força catch .2 !
proibir | * seal; bem bounce; aviso zap 0 ! ; lista whoosh; doping stamp 0 ! ; bombas scan
dose | * seal; abrir squeak; Calma fail 0 ! ; até whoosh; quatro avalanche 0 ! ; quilos stamp; café bounce -.2; almoço bounce; janta bounce .2; hora squeak; dez holo; treino stamp
ferro | * seal; ferro stamp -.2; Dizem scan; errou squeak; errou+.3 fail; dez stamp 0 ! ; Só whoosh; procurar scan; nunca stamp 0 ! ; mito stamp; também stamp 0 !
placar | Nota scan .3; parte stamp 0 ! ; substância catch; latinha fail
loop | Comeu gulp 0 ! ; quilos gulp; vez cough; foi step; toda step .1; banheiro stamp .2 ! ; come catch -.2; passa fail .2; Comenta laugh .3
""")
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
