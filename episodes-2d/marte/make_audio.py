from ep_marte import *
from audio_base import montar
from eventos import eventos
EV = eventos("""
gancho | sozinho whoosh; planta squeak; planta+.3 bounce .1; morrer bounce .2; viver holo; Já scan; nasceu catch 0 ! ; Remo toss; Uót laugh .4
teste | * seal; terra holo; salgada avalanche; morreu fail 0 ! ; algumas squeak; deram catch 0 ! 
frio | * seal; Em whoosh; sessenta fail; ar whoosh; menos stamp 0 ! ; congela shatter 0 ! ; Então seal; fechada catch
veneno | * seal; veneno zap 0 ! ; chamado scan; lavar gulp; lavando whoosh; saiu fail; água#1 catch; ouro bounce
prato | * seal; Agora holo; Um scan; dias stamp; Comia bounce; vinte avalanche 0 ! ; Em whoosh; sete stamp 0 ! ; cálcio fail -.2; vitamina fail; gordura fail .2; Por catch; sempre fail
placar | Nota scan .3; parte stamp 0 ! ; Plantar catch; Viver fail
loop | Colheu squeak; batata catch; comeu gulp 0 ! ; estoque gulp; dia cough 0 ! ; frita holo -.2; cozida holo .2; purê holo -.2; Comenta laugh .3
""")
montar(EV, [(n_('parte') - .35, n_('parte') - .05)])
