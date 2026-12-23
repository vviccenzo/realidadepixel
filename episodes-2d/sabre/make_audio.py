from ep_sabre import *
from audio_base import montar
from eventos import eventos
EV = eventos("""
gancho | Istár zap -.1; corta whoosh; corta+.1 shatter .2 ! ; manteiga stamp .2; ninguém holo; Uma zap; corta#1 scan; Remo toss; Uót laugh .4
laser | * seal; laser scan; Só zap 0 ! ; bater stamp .2; ar whoosh; invisível fail; Ou fail; fura shatter .2 ! 
plasma | * seal; gás holo; tocha zap; vinte whoosh; mil stamp 0 ! ; três catch .2; corta zap; chapa shatter 0 ! ; cinco scan
segurar | * seal; livre whoosh; some fail 0 ! ; prender holo; ímã stamp; câmara stamp; gasto scan; sessenta stamp 0 ! ; oitocentos avalanche 0 ! ; num whoosh; cabo zap
duelo | * seal; Duas zap -.2; cruzam whoosh; direto fail 0 ! ; barulho whoosh; choque whoosh; Cientistas scan; grudar catch 0 ! ; nuvem holo; absoluto shatter
placar | Nota scan .3; impossível stamp 0 ! ; Cortar catch; Parar fail
loop | Ligou zap; lanterna fail 0 ! ; Jogou whoosh; lâmina holo 0 ! ; que zap -.2; cor zap; seria zap .2; Comenta laugh .3
""".replace('absoluto shatter', ''). replace('holo; \n', 'holo\n'))
montar(EV, [(n_('impossível') - .35, n_('impossível') - .05)])
