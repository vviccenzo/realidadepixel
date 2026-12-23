from ep_estrela import *
from audio_base import montar
from eventos import eventos
EV = eventos("""
gancho | Estrela holo -.2; tiro zap ! ; explode avalanche .2 ! ; mirasse scan .2; Dá holo; conta scan; precisa squeak; Remo toss; Uót laugh .4
cola | * seal; gravidade gulp; Quebrou shatter ! ; caem whoosh; junta stamp; jogar avalanche ! ; nunca whoosh
conta | * seal; Estudantes holo; Sol scan; semana catch ! ; Sete bounce; tiro zap ! ; tiro+.35 avalanche .2 !
bomba | * seal; maior stamp .1; MILX avalanche ! ; juntar scan -.1; Levaria whoosh; 300 stamp ! ; universo catch
ferver | * seal; Pra holo; nada fail .2; Os scan; ferver gulp ! ; mar whoosh; Gasta stamp; centenas catch
placar | Nota scan .3; impossível stamp 0 ! ; falta squeak
loop | Apertou step; botão stamp; acabou+.35 fail 0 ! ; você holo; planeta bounce; Comenta laugh .3
""")
montar(EV, [(n_('impossível') - .35, n_('impossível') - .05)])
