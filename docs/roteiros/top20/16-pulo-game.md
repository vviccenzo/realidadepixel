# 16. Pular como o encanador do game

- **Inspiração (não citar no vídeo):** o encanador de boné do game de plataforma clássico, que pula várias vezes a própria altura e dá cabeçada em blocos.
- **Título genérico:** "O pulo do herói do videogame".
- **Duração estimada:** ~115 s (307 palavras, voz a +15%).
- **Pergunta de virada:** "E num bicho grande?" (a frase seguinte é sobre bichos e um estudo) e "E no humano?" (a frase seguinte é sobre o corpo do Remo pulando).
- **Por que é/não é possível e o que precisaria:** pulo alto de verdade só existe em bicho minúsculo com mola (catapulta); em bicho grande o músculo vence a mola. Pra um humano subir 5 m, precisaria sair do chão a 36 km/h e aguentar a queda na mesma velocidade; só dá mudando a gravidade (na Lua, 6x mais alto).

## ROTEIRO

```
# gancho
E se você pulasse como o encanador do videogame? Subir várias vezes a própria altura, dar cabeçada num bloco de tijolo... e cair de pé, inteiro. O Remo, nosso cobaia, vai testar.

# recorde
Primeiro, o recorde. O salto em altura mais alto da história é de dois metros e quarenta e cinco, em mil novecentos e noventa e três... e ninguém passou até hoje. É mais alto que uma porta. Mas é com corrida, técnica e o corpo deitado por cima da barra... não com a cabeça pra cima.

# pulga
Quem pula de verdade é a pulga. Com menos de dois milímetros, ela sai do chão a quase dois metros por segundo. Isso dá uns dezoito centímetros de altura: cem vezes o próprio corpo. A arrancada passa de cem vezes a gravidade... e dura cerca de um milésimo de segundo.

# mola
O segredo nem é músculo: é uma mola. A pulga trava a perna, carrega a mola devagar... e solta tudo de uma vez, como um estilingue. E num bicho grande? Não adianta. Um estudo de dois mil e dezenove mostrou: acima de um certo tamanho, o músculo pula mais alto que a mola.

# humano
E no humano? Pra subir cinco metros, três vezes a sua altura, você sairia do chão a trinta e seis quilômetros por hora, direto pra cima. E cairia dos mesmos cinco metros: chega no chão nessa velocidade, a de um carro na rua. Pra dar certo, só mudando o mundo: na Lua, com um sexto da gravidade, o pulo vai seis vezes mais alto.

# placar
Placar do Watt: pular várias vezes a altura, só sendo pulga. Mola nas pernas, só em bicho pequeno. Cair de cinco metros inteiro, não. Veredito: o pulo do encanador é impossível... no jogo, a gravidade é do tamanho que o programador quiser.

# loop
E o Remo? Pulou pra bater no bloco... e bateu a cabeça no teto. A não ser que...
```

**Contagem:** 307 palavras (gancho 32, recorde 56, pulga 50, mola 53, humano 64, placar 42, loop 18).

## DESIGN

### Paleta e acentos
| Cena | Cenário | Acento |
|---|---|---|
| gancho | fase de plataforma pixelada: céu azul-turquesa, morros verdes arredondados, blocos de tijolo flutuando | `#F2B33D` (dourado) |
| 1 recorde | pista de atletismo ao entardecer, sarrafo e colchão azul | `#E0603A` (laranja-terra) |
| 2 pulga | macro "microscópio": fundo creme com pelos de cachorro gigantes como troncos | `#7FC8A9` (verde-água) |
| 3 mola | laboratório com lousa e mola de brinquedo gigante | `#B57EDC` (lilás) |
| 4 humano | cidade (prédio de 2 andares) e depois a Lua cinza com a Terra no céu | `#5DA9E9` (azul) |
| placar/loop | sala do Watt (padrão da série) / fase de plataforma com teto | `#F2B33D` |

### Visual original do Remo "herói de plataforma"
- Remo com **boné laranja-queimado sem letra nem símbolo**, aba virada pra trás; camiseta verde-musgo e bermuda cáqui com bolsos (nada de macacão, nada de bigode, nada de luvas brancas).
- Tênis de cano alto amarelo-mostarda com sola grossa (o "pulo" vem dos tênis).
- Blocos do jogo: **tijolos cor de terracota com um parafuso desenhado no meio** (nunca ponto de interrogação, moeda ou estrela). Ao bater, cai uma porca de parafuso girando, não moeda.
- Inimigos/cano verde/cogumelo: **não usar**.

### Cenas
**gancho (0-11 s):** Remo corre da esquerda pra direita na fase, para, agacha (antecipação em mola) e salta 3 vezes a altura dele na palavra "Subir"; arco de pulo com rastro de pontilhado. Na palavra "cabeçada" bate a cabeça no bloco (som **bounce** + tremida de 2 quadros; o bloco sobe 3 px e volta). Na palavra "inteiro", cai de pé com squash (achata 15%) e dá joinha. Selo "O PULO" entra com **stamp** em "vai testar".

**1 recorde:** painel 1 = sarrafo com régua vertical; um atleta genérico (silhueta cinza-azulada) passa de costas por cima do sarrafo ("o corpo deitado"). Painel 2 = porta comum (2,10 m) ao lado do sarrafo (2,45 m): a régua compara (anima subindo na palavra "porta"). Impacto: **stamp** do número "2,45 M" em "noventa e três".
- Títulos: `RECORDE: 2,45 M` / `DESDE 1993` / `MAIS ALTO QUE / UMA PORTA` / `DE COSTAS, NÃO / DE PÉ`.

**2 pulga:** zoom de microscópio (círculo de lente). Pulga original estilizada: corpo marrom-avermelhado em gota, pernas traseiras dobradas em Z. Painel com régua "1,8 MM". Na palavra "sai do chão", ela dispara (1 quadro de borrão + **whoosh**) e um medidor mostra "18 CM". Gráfico de barras: corpo (1 bloquinho) x pulo (100 bloquinhos empilhados, sobem em 1 s). Em "cem vezes a gravidade", medidor de G pisca vermelho (**zap**).
- Títulos: `PULGA: 1,8 MM` / `SOBE 18 CM` / `100 VEZES / O CORPO` / `MAIS DE 100 G / EM 1 MILÉSIMO`.

**3 mola:** corte lateral da perna da pulga: um trinco segura a perna; músculo (barra vermelha) enche devagar a mola (lilás), trinco abre em "de uma vez" (**toss** + flash). Remo ao lado com estilingue de brinquedo puxando e soltando. Em "num bicho grande", aparece um canguru estilizado (verde-oliva, original) tentando usar mola gigante que entorta (**fail**). Gráfico: linha "mola" x linha "músculo" que se cruzam conforme o tamanho cresce (anima em "acima de um certo tamanho").
- Títulos: `TRAVA, CARREGA / E SOLTA` / `MOLA, NÃO / MÚSCULO` / `ESTUDO 2019: / GRANDE = MÚSCULO`.
- Selo: `3 MOLA`.

**4 humano:** Remo ao lado de um prédio de 2 andares com marcação "5 M". Velocímetro aparece em "trinta e seis" com ponteiro subindo (**scan**). Na queda, ponteiro de novo e um carro estilizado passa ao fundo em "carro na rua". Corte (**whoosh**) para a Lua: Remo com capacete de vidro pula e sobe devagar 6x mais alto (curva lenta, flutua) em "seis vezes".
- Títulos: `5 M = 3 REMOS` / `SAIR A 36 KM/H` / `CAI A 36 KM/H` / `LUA: GRAVIDADE / 6X MENOR`.

**placar:** padrão Watt. Itens: `PULAR 3X A ALTURA` (meio: "só pulga"), `MOLA NAS PERNAS` (meio: "só bicho pequeno"), `CAIR DE 5 M` (x). Veredito: **IMPOSSÍVEL** com **stamp**.

**loop:** fase de plataforma dentro de uma sala: Remo pula pra bater no bloco, mas o teto está mais baixo; bate a cabeça no teto em "teto" (**bounce** + estrelinhas originais em forma de parafuso girando), fica tonto (parado vivo, balançando). "A não ser que..." Remo olha pra Lua pela janela.

### Selos de capítulo
`1 RECORDE` · `2 PULGA` · `3 MOLA` · `4 HUMANO`

### Placar (ícones)
| Item | Ícone |
|---|---|
| Pular várias vezes a altura | meio (só pulga) |
| Mola nas pernas | meio (só bicho pequeno) |
| Cair de 5 m inteiro | x |
| Veredito | IMPOSSÍVEL |

## FONTES
- Recorde de salto em altura, 2,45 m, Salamanca, 27/07/1993, ainda vale: [Guinness](https://www.guinnessworldrecords.com/world-records/highest-high-jump-(male)); [World Athletics, perfil do atleta](https://worldathletics.org/athletes/_/14169305).
- Pulga de 1,8 mm sai do chão a até 1,9 m/s; arrancada de 100 a 150 g: [Sutton e Burrows, J. Exp. Biol. 2011 (PubMed)](https://pubmed.ncbi.nlm.nih.gov/21307071/); [Scientific American](https://www.scientificamerican.com/blog/observations/flea-films-find-feet-first-formula-for-fast-fleeing-video/); [Cambridge, Zoologia](https://www.zoo.cam.ac.uk/node/727).
- Da posição parada ao ar em cerca de 1 milésimo de segundo; mecanismo de mola (catapulta) carregada devagar e solta de uma vez: [Cambridge](https://www.cam.ac.uk/research/news/mystery-of-how-fleas-jump-resolved); [Scientific American, "Too small for big muscles"](https://www.scientificamerican.com/article/too-small-for-big-muscles-tiny-animals-use-springs/).
- Acima de certo tamanho, músculo pula mais alto que mola: [Sutton et al. 2019, "Why do large animals never actuate their jumps with latch-mediated springs?"](https://pmc.ncbi.nlm.nih.gov/articles/PMC6907395/).
- Gravidade da Lua ~1/6 da Terra; mesmo pulo ~6x mais alto: [Space.com](https://www.space.com/how-high-can-jump-on-other-worlds).
- **Contas:** altura da pulga h = v²/2g = 1,9²/(2 x 9,8) = 0,18 m; 18 cm / 1,8 mm = 100 corpos. Remo de ~1,75 m: 3 alturas = 5,25 m ("cinco metros"); v = raiz(2 x 9,8 x 5,25) = 10,1 m/s = 36 km/h (mesma velocidade na volta, sem ar).
- **Tirado por falta de fonte:** "a pulga sobe 23 vezes o corpo" do estoque (não consegui confirmar o 23; troquei pela conta a partir dos 1,9 m/s).
