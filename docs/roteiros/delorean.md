# O DeLorean na vida real

- **Título do vídeo:** O DeLorean viajaria no tempo de verdade?
- **Pedido do usuário (23/12/2026):** carro igual ao do filme. É uma exceção, só deste episódio, à regra "nada de franquias". O nome do filme e os personagens continuam fora do vídeo.
- **Duração estimada:** ~100 s (275 palavras, voz a +15%)
- **Veredito:** em parte
- **Status:** roteiro e desenho aprovados em 23/12/2026; vídeo gerado (`episodes-2d/delorean/`)

## ROTEIRO

```
# gancho
E se o DeLorean viajasse no tempo de verdade? Acelerar até cento e quarenta e dois por hora... e sumir, deixando só fogo no asfalto. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# carro
Primeiro, o carro. O DeLorean existe: lataria de aço inox, portas que abrem pra cima e só cento e trinta cavalos. Ele chega nos cento e quarenta e dois, sim. O engraçado é que o velocímetro de fábrica parava antes, em cento e trinta e sete.

# energia
E a energia? No filme, a máquina pede um vírgula vinte e um gigawatts. É mais do que um reator nuclear inteiro, desses de usina. Pra juntar isso só com motor de DeLorean, você precisaria de mais de doze mil carros acelerando ao mesmo tempo.

# futuro
E viajar pro futuro? Isso já existe! Quanto mais rápido você anda, mais devagar o seu tempo passa. Um cosmonauta ficou oitocentos e setenta e nove dias em órbita... e voltou dois centésimos de segundo no futuro. Pra pular trinta anos, o DeLorean teria que rodar um ano inteiro quase na velocidade da luz.

# passado
E voltar pro passado? Aí complica. A matemática até desenha um atalho, o buraco de minhoca. Só que, pra ficar aberto, ele precisa de energia negativa... numa quantidade que ninguém sabe produzir. E o físico Stephen Hawking apostava que a natureza proíbe essa viagem.

# placar
Nota do Uót: em parte. Pro futuro, um tiquinho. Pro passado, ninguém sabe como.

# loop
E o Remo? Dirigiu uma hora a cento e quarenta e dois... e chegou trinta trilionésimos de segundo no futuro. Junto com uma multa. E você: iria pro passado ou pro futuro? Comenta aí.
```

**Contagem de palavras:** 275

## DESIGN

O carro está pronto em `episodes-2d/delorean/carro.py` (`python3 carro.py` gera `stills/carro.png`): perfil, porta aberta, bobinas acesas com rastro de fogo, traseira com placa, capacitor e mostradores. Escala de 40 px por metro; o Remo fica com ~70 px.

| Cena | Acento | O que aparece |
|---|---|---|
| gancho | `#58B8FF` | Estacionamento à noite, asfalto molhado. O carro acelera, as bobinas acendem, clarão azul (punch) e sobram dois rastros de fogo e a placa girando no chão. O Watt pula em "Uót". |
| carro | `#C2CAD2` | Oficina clara. A porta sobe em "abrem pra cima". Rótulos INOX e 130 CV. Velocímetro real com o ponteiro batendo no fim da escala: 137. |
| energia | `#FFB040` | Capacitor em close, mostrador 1,21 GW. Reator com 1 GW ao lado. Fila de DeLoreans até o horizonte, contador 12.000 (punch). |
| futuro | `#58E070` | Estação em órbita, dois relógios lado a lado, painel +0,02 S. Depois, o carro entre estrelas esticadas: 1 ANO no carro, 30 ANOS na Terra. |
| passado | `#C77DFF` | Buraco de minhoca abrindo; fecha em cima do para-choque quando falta energia negativa. Placa de trânsito "proibido voltar". |
| placar | `#FFD34D` | Carimbo EM PARTE com punch. |
| loop | `#58B8FF` | O Remo sai do carro, olha o relógio, e o Watt entrega a multa. Volta para o quadro do gancho. |

## FONTES E CONTAS
Ver `conhecimento/episodios/delorean.md`.
