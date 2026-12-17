# Top 20: episódios 12 a 16 (para revisão)

---

# 12. Ficar gigante e verde de raiva

- **Título do vídeo:** A raiva pode te transformar num gigante verde?
- **Inspiração (não citar no vídeo):** o cientista que vira um gigante verde quando fica com raiva.
- **Ficha no estoque:** nº 21
- **Duração estimada:** ~110 s (voz edge-tts a +15%)
- **Veredito:** impossível

## ROTEIRO

```
# gancho
E se a raiva te transformasse num gigante verde? Ficar com três metros, levantar um carro... e depois voltar ao normal. O problema não é a raiva: é de onde vêm quatrocentos quilos de corpo. O Remo, nosso cobaia, vai testar.

# adrenalina
Primeiro, a raiva. E no humano? Quando você fica bravo, o cérebro manda as glândulas soltarem adrenalina no sangue. O coração dispara e a pressão sobe, tudo pronto pra briga. Só que o corpo não cresce nem um milímetro. E tem um preço: uma raiva forte mais que dobra o risco de infarto nas duas horas seguintes.

# massa
E o tamanho? Um adulto de setenta quilos virando um gigante de quinhentos precisa de quatrocentos e trinta quilos novos. É o peso de seis pessoas... aparecendo em segundos. Nenhum corpo cria matéria do nada. Ele teria que engolir esse peso todo antes... e ainda achar onde guardar.

# forca
E a força? O recorde no levantamento terra é de quinhentos e onze quilos, de dois mil e vinte e seis. É como erguer mais de sete adultos de uma vez. E quem fez isso foi um atleta enorme, depois de anos de treino... não num acesso de raiva.

# volta
E voltar ao normal? Os quatrocentos e trinta quilos teriam que sumir em segundos também. Pra onde? Não dá pra evaporar carne num estalo. Pra ser possível, o gigante teria que ser uma armadura que infla... e aí já não é raiva, é engenharia.

# placar
Placar do Watt: raiva que acelera o coração, sim. Força de recorde, só com anos de treino. Crescer quatrocentos quilos em segundos, não. Veredito: impossível... a raiva te deixa vermelho, não verde.

# loop
E o Remo? Ficou com muita raiva... e só ficou vermelho. A camisa nem rasgou, só suou. A não ser que...
```

> **Revisão de 17/12/2026 aplicada só até a cena `volta`:** o texto revisado chegou cortado no placar. O placar e o loop abaixo ainda são da primeira versão (o placar tem mais de 30 palavras e precisa encurtar). O recorde do levantamento terra foi atualizado para 511 kg (setembro de 2026, com cinta e macacão de competição): [Wikipedia, lista de recordes](https://en.wikipedia.org/wiki/List_of_national_deadlift_record_holders); [Mexico Times](https://x.com/mexicotimes/article/2096507254673424659).


**Contagem de palavras:** 293 (gancho:35, adrenalina:57, massa:51, forca:53, volta:44, placar:32, loop:21)

## DESIGN

**Paleta geral:** cinzas de academia + vermelho de alerta; o verde do "gigante" é um verde-oliva `#6FA83A` com sombras roxas (bem diferente do verde-esmeralda clássico).

| Capítulo | Acento (hex) | Cenário |
|---|---|---|
| gancho | `#6FA83A` (verde-oliva) | estacionamento de dia, carro compacto |
| 1 RAIVA | `#FF3B3B` (vermelho) | laboratório com monitor cardíaco |
| 2 MASSA | `#4DA3FF` (azul balança) | laboratório com balança gigante |
| 3 FORÇA | `#FFB000` (laranja) | academia com barra e anilhas |
| 4 VOLTA | `#6FA83A` | estacionamento do gancho |
| placar | `#FFD34D` | laboratório do placar |
| loop | `#FF3B3B` | mesmo estacionamento |

**Visual original do poder:** o Remo "gigante" é uma versão inflada da própria silhueta: verde-oliva, ombros arredondados, cabelo escuro arrepiado em 3 pontas, regata cinza rasgada só na gola e calça cargo cinza (nunca short roxo, nunca pele verde-esmeralda). Sem símbolo no peito. Olhos brancos com contorno roxo. O crescimento é mostrado como balão inflando em 3 passos (1x, 1,6x, 2,4x) com molas.

### Cena a cena

**gancho** — Remo normal no estacionamento, cara fechando. Em "transformasse" infla em 3 passos (*bounce* x3), a gola rasga (*shatter* leve). Em "levantar um carro" ergue o carro compacto acima da cabeça (*avalanche* curto). Em "voltar ao normal" desinfla como balão (*squeak*). Em "O Remo, nosso cobaia" ele ajeita a camiseta.

**adrenalina** — Selo `1 RAIVA`. Silhueta do corpo com cérebro e as glândulas (dois triangulinhos em cima dos rins). Em "soltarem adrenalina" gotas amarelas descem pelo sangue (*gulp*); monitor cardíaco acelera, número de batimentos sobe (*scan*). Em "não cresce nem um milímetro" régua ao lado da silhueta fica parada, com ponteiro tremendo em 0 (*fail*). Em "mais que dobra" barra de risco cresce de 1X para mais de 2X, cor vermelha (*stamp*).
- LAB: `ADRENALINA / NO SANGUE` · `CRESCE: 0 MM` · `RISCO DE INFARTO / MAIS QUE DOBRA` · `NAS 2 HORAS / SEGUINTES`
- Impacto: monitor apitando + tremida na barra de risco.

**massa** — Selo `2 MASSA`. Balança gigante: de um lado o Remo (70 KG), do outro o gigante (500 KG). Em "quatrocentos e trinta quilos novos" aparecem 6 silhuetas de pessoas caindo uma a uma no prato do gigante (*step* x6). Em "Nenhum corpo cria matéria do nada" símbolo de "0 + 0" com X (*fail*). Em "engolir esse peso" o Remo olha para uma pilha de pratos de comida do tamanho de um armário (*gulp*).
- LAB: `70 KG / VIRA 500 KG` · `+430 KG / = 6 PESSOAS` · `EM SEGUNDOS?`
- Impacto: a balança despencando.

**forca** — Selo `3 FORÇA`. Barra de levantamento terra com anilhas grandes; contador sobe até 510 KG. Ao lado, 7 silhuetas de adultos de 70 kg empilhadas em degrau (conta 510 ÷ 70 ≈ 7,3). Atleta original (homem grande genérico, macacão azul-escuro, sem rosto identificável) ergue a barra em "quinhentos e dez" (*catch*). Em "anos de treino" calendário passa folhas rápido (*whoosh*).
- LAB: `RECORDE: 510 KG` · `2025` · `MAIS DE 7 / ADULTOS`
- Impacto: barra travando no alto + flash.

**volta** — Selo `4 VOLTA`. O gigante desinfla e uma seta pergunta "430 KG → ?" (*squeak*). Em "evaporar carne num estalo" nuvem de fumaça com X por cima (*fail*). Em "armadura que infla" o gigante vira uma roupa inflável com válvula nas costas, o Remo pequeno dentro dela acenando (*bounce*).
- LAB: `430 KG / SOMEM PRA ONDE?` · `SÓ COM ARMADURA / INFLÁVEL`
- Impacto: válvula soltando ar (*squeak* longo).

**placar**
- `ok` RAIVA ACELERA O CORAÇÃO
- `meio` FORÇA DE RECORDE (só com treino)
- `x` +430 KG EM SEGUNDOS
- Carimbo `IMPOSSÍVEL`.

**loop** — Remo bufando no estacionamento, fica vermelho (tom de pele vai para `#FF8080`), estufa o peito, a camisa nem mexe, gotas de suor pulam (*squeak*). "A não ser que..." os olhos dele ficam verdes por 2 quadros.

## FONTES
- Raiva solta adrenalina, acelera o coração e sobe a pressão; raiva intensa mais que dobrou o risco de infarto nas 2 horas seguintes (estudo de Harvard) — [Harvard Health, "Anger: Heartbreaking at any age"](https://www.health.harvard.edu/heart-health/anger-heartbreaking-at-any-age); [Harvard Health, "Understanding the stress response"](https://www.health.harvard.edu/staying-healthy/understanding-the-stress-response)
- Recorde de levantamento terra: 510 kg, 6 de setembro de 2025 (Birmingham) — [Guinness World Records](https://www.guinnessworldrecords.com/world-records/heaviest-deadlift.html)
- Conta: 500 − 70 = 430 kg; 430 ÷ 70 ≈ 6 pessoas; 510 ÷ 70 ≈ 7,3 adultos.
- Removido: "a força sobe um pouco por segundos" (sem fonte com número).

---

# 13. O planeta onde 1 hora vale 7 anos

- **Título do vídeo:** Dá pro tempo passar mais devagar?
- **Inspiração (não citar no vídeo):** o filme do planeta das ondas gigantes perto de um buraco negro.
- **Ficha no estoque:** nº 118
- **Duração estimada:** ~120 s (voz edge-tts a +15%)
- **Veredito:** em parte

## ROTEIRO

```
# gancho
E se existisse um planeta onde uma hora vale sete anos? Você desce, passa a tarde lá... e quando volta, todo mundo envelheceu. O tempo pode mesmo passar mais devagar? O Remo, nosso cobaia, vai testar.

# gps
Parece ficção. E na vida real? Já acontece no seu celular. Os relógios dos satélites de GPS andam trinta e oito milionésimos de segundo por dia mais rápido que os daqui de baixo. Parece nada... mas, se ninguém corrigisse, o mapa erraria uns dez quilômetros por dia. Em poucas horas, você ia parar no bairro errado.

# gravidade
Por quê? São dois efeitos. A velocidade do satélite atrasa o relógio em sete milionésimos. Mas lá em cima a gravidade é mais fraca... e isso adianta quarenta e cinco. Ou seja: quanto mais forte a gravidade, mais devagar o tempo passa pra quem está perto dela.

# cabeca
E aqui embaixo? Em dois mil e dez, cientistas puseram dois relógios atômicos com só trinta e três centímetros de diferença de altura. O de cima andou mais rápido. Sua cabeça envelhece mais rápido que seus pés... uns noventa bilionésimos de segundo numa vida inteira.

# buraco
E uma hora valendo sete anos? É o tempo ficar umas sessenta mil vezes mais lento. Pra isso, o planeta teria que orbitar colado num buraco negro gigante... que gira quase no limite máximo, a uma parte em cem trilhões dele. Qualquer coisa a menos... e a conta não fecha.

# placar
Placar do Watt: tempo mais lento, sim, já medido. Uma hora valer sete anos, só colado num buraco negro girando no limite. Planeta pra visitar, não por enquanto. Veredito: em parte... o tempo estica de verdade, só que aqui é bem pouquinho.

# loop
E o Remo? Passou uma hora no planeta do tempo lento... e voltou com sete anos de boleto atrasado. A não ser que...
```

**Contagem de palavras:** 299 (gancho:36, gps:56, gravidade:47, cabeca:45, buraco:50, placar:42, loop:23)

## DESIGN

**Paleta geral:** espaço profundo (azul-marinho `#0B1030` a preto), com acentos dourados de disco de acreção. O buraco negro é original: disco achatado em tons **magenta e laranja** com anel fino, inclinado de lado, sem o "halo dobrado" famoso; planeta é um mundo de dunas cor de areia (não oceano com ondas gigantes).

| Capítulo | Acento (hex) | Cenário |
|---|---|---|
| gancho | `#FF7A3D` (laranja disco) | órbita de um planeta de dunas, buraco negro no céu |
| 1 GPS | `#4DFFB8` (verde satélite) | Terra vista do espaço, satélite girando |
| 2 EFEITOS | `#A07CFF` (roxo) | lab com "lençol" de gravidade (grade deformada) |
| 3 CABEÇA | `#FFD34D` (dourado relógio) | laboratório com dois relógios em prateleiras |
| 4 BURACO | `#FF4FB0` (magenta) | espaço, buraco negro original e planeta pequeno |
| placar | `#FFD34D` | lab do placar |
| loop | `#FF7A3D` | sala da casa do Remo com caixa de correio |

**Visual original:** o Remo de astronauta com traje branco-creme, capacete redondo com viseira âmbar, faixa laranja no braço (sem logos, sem bandeiras). Nave original: cápsula oval com 2 asinhas curtas, não um anel giratório.

### Cena a cena

**gancho** — Nave pousa no planeta de dunas (*whoosh*). Relógio de pulso do Remo marca 1 H; ao fundo, um calendário gigante na Terra (inset) folheia 7 anos em 2 s (*whoosh* contínuo). Em "todo mundo envelheceu" inset mostra um vaso de planta virando árvore. Em "O Remo" ele dá tchau pela viseira.

**gps** — Selo `1 GPS`. Satélite orbita a Terra; relógio do satélite e relógio de um celular lado a lado; o do satélite adianta (ponteiro de microssegundos). Em "trinta e oito milionésimos" número aparece (*stamp*). Em "dez quilômetros por dia" mapa do celular com alfinete escorregando para longe, linha tracejada esticando (*squeak*).
- LAB: `+38 MILIONÉSIMOS / POR DIA` · `SEM CORREÇÃO: / 10 KM POR DIA`
- Impacto: alfinete despencando.

**gravidade** — Selo `2 EFEITOS`. Balança de dois pratos com setas: "VELOCIDADE −7" (seta para baixo, azul) e "GRAVIDADE FRACA +45" (seta para cima, verde). Em "adianta quarenta e cinco" o prato pende (*bounce*). Depois grade deformada (lençol) com uma bola pesada: relógios perto do buraco giram devagar, longe giram rápido (*holo*).
- LAB: `VELOCIDADE: −7` · `GRAVIDADE: +45` · `45 − 7 = 38`
- Impacto: grade afundando.

**cabeca** — Selo `3 CABEÇA`. Dois relógios atômicos (caixas metálicas com luz azul), um 33 cm acima (régua). Em "O de cima andou mais rápido" o de cima pisca mais rápido. O Remo de pé ao lado: setinha na cabeça (rápido) e nos pés (devagar) (*scan*). Em "noventa bilionésimos" aparece o número e o Remo dá de ombros (*laugh*).
- LAB: `33 CENTÍMETROS` · `CABEÇA ENVELHECE / MAIS RÁPIDO` · `90 BILIONÉSIMOS / NUMA VIDA`
- Impacto: flash leve no relógio de cima.

**buraco** — Selo `4 BURACO`. Buraco negro original gira (disco magenta e laranja animado); planeta minúsculo em órbita muito perto. Em "sessenta mil vezes" contador `X60.000`. Em "gira quase no limite" um velocímetro chega ao vermelho e fica tremendo no talo (*zap*). Em "uma parte em cem trilhões" o ponteiro mostra a fresta mínima com lupa (*scan*).
- LAB: `1 HORA = 7 ANOS` · `~60 MIL VEZES / MAIS LENTO` · `1 PARTE EM / 100 TRILHÕES`
- Impacto: tremida + zoom no velocímetro.

**placar**
- `ok` TEMPO MAIS LENTO (já medido)
- `meio` 1 HORA = 7 ANOS (só num buraco negro)
- Carimbo `EM PARTE`.

**loop** — Remo chega em casa com o capacete na mão, abre a caixa de correio e cai uma avalanche de envelopes (*avalanche*); um envelope gigante "7 ANOS" na frente. "A não ser que..." o relógio de pulso dele volta 1 hora.

## FONTES
- GPS: relógios dos satélites ganham ~38 µs/dia; velocidade −7 µs, gravidade +45 µs; sem correção, erro de ~10 km por dia — [Ohio State (Pogge)](https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps); [Smithsonian, Time and Navigation](https://timeandnavigation.si.edu/multimedia-asset/albert-einstein)
- NIST 2010: relógios com 33 cm de diferença de altura; ~90 bilionésimos de segundo em ~80 anos — [NIST](https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal); [Physics World](https://physicsworld.com/?p=21414)
- 1 hora = 7 anos exige buraco negro girando "menos que o máximo por cerca de uma parte em 100 trilhões" (Kip Thorne) — [Space.com, trecho do livro de Thorne](https://space.com/28077-science-of-interstellar-book-excerpt.html)
- Conta: 7 anos × 8.766 h/ano ≈ 61.000 vezes ("umas sessenta mil vezes").
- Não usado: "11 km por dia" (troquei pelo "uns 10 km" da Ohio State, que tem fonte).

---

# 14. Casa voando com balões

- **Título do vídeo:** Quantos balões levantam uma casa?
- **Inspiração (não citar no vídeo):** a animação do velhinho que amarra balões na casa.
- **Ficha no estoque:** nº 50
- **Duração estimada:** ~110 s (voz edge-tts a +15%)
- **Veredito:** em parte

## ROTEIRO

```
# gancho
E se você amarrasse balões na sua casa e saísse voando? Sem avião, sem motor... só hélio e coragem. Quantos balões seriam precisos pra levantar uma casa inteira de verdade? O Remo, nosso cobaia, vai testar.

# feito
Parece desenho. E na vida real? Já fizeram! Em dois mil e onze, uma equipe amarrou trezentos balões numa casinha de uns cinco metros por cinco. E ela subiu de verdade... chegou a uns três mil metros de altura e ficou cerca de uma hora no ar.

# balao
Mas não eram balões de festa. Cada um tinha uns dois metros e quarenta: balão de meteorologia, maior que uma porta. Juntos, o cacho ficou da altura de um prédio de dez andares. E a casa era uma casinha leve, feita só pra voar.

# helio
Por que tanto balão? Um litro de hélio levanta só um grama. Pra erguer um carro de uma tonelada, você precisa de um milhão de litros. Cada balão daqueles, com uns sete mil litros, ergue uns sete quilos. Uma casa de tijolo pesa muito mais... o próprio produtor disse: praticamente impossível.

# festa
E com balão de festa? Um de trinta centímetros tem uns catorze litros de hélio... ou seja, levanta uns catorze gramas, sem contar a borracha. Pra erguer só aquele carro, seriam uns setenta mil balões de festa. E uma casa de verdade... muitas vezes isso.

# placar
Placar do Watt: casa leve voando com balões, sim, já fizeram. Casa de tijolo, não. Viagem longa, só uma hora no ar. Veredito: em parte... dá pra voar com uma casinha, não com a sua casa.

# loop
E o Remo? Amarrou trezentos balões na casa... e quem subiu foi só a casinha do cachorro. Vazia. A não ser que...
```

**Contagem de palavras:** 281 (gancho:36, feito:47, balao:44, helio:51, festa:45, placar:36, loop:22)

## DESIGN

**Paleta geral:** céu de fim de tarde (`#7EC8FF` a `#FFB37A`), balões em cores próprias. A casa é original: sobrado estreito **azul-petróleo com telhado laranja-tijolo e janela redonda**, sem varanda, sem chaminé torta, sem cores pastéis do filme. Balões em 5 cores (`#FF5A5A`, `#FFD34D`, `#4DFFB8`, `#4DA3FF`, `#C77DFF`) desenhados como esferas foscas com reflexo de 2 px.

| Capítulo | Acento (hex) | Cenário |
|---|---|---|
| gancho | `#FF5A5A` | bairro de casinhas, dia |
| 1 FEITO | `#4DA3FF` | deserto com pista de terra, depois céu alto |
| 2 BALÃO | `#4DFFB8` | campo aberto com prédio de 10 andares ao lado, para escala |
| 3 HÉLIO | `#FFD34D` | laboratório com balança e cilindros de hélio |
| 4 FESTA | `#C77DFF` (lilás) | o mesmo laboratório, céu de balões pela janela |
| placar | `#FFD34D` | lab do placar |
| loop | `#FF5A5A` | quintal do Remo |

**Visual original:** o Remo de explorador com colete cáqui e boné cinza (sem óculos de aviador, sem lenço, sem broche). Cachorro: vira-lata marrom original.

### Cena a cena

**gancho** — Remo puxa um cacho de balões do porta-malas e amarra na chaminé reta da casa (*toss*). Em "saísse voando" a casa treme e decola 10 px (*bounce*), cai de volta (*fail*). Em "Quantos balões" aparece ponto de interrogação em cima do cacho.

**feito** — Selo `1 FEITO`. Casinha azul pequena numa pista no deserto, 300 balões grandes (contador sobe de 0 a 300 em "trezentos"). Régua marca 5 M x 5 M. Em "subiu de verdade" a câmera acompanha a subida; altímetro lateral vai a 3.000 M (*whoosh*). Relógio de areia marca 1 HORA.
- LAB: `2011` · `300 BALÕES` · `3.000 METROS` · `1 HORA NO AR`
- Impacto: casa passando pelas nuvens com flash de sol.

**balao** — Selo `2 BALÃO`. Um balão de 2,4 m ao lado de uma porta e do Remo (escala). Em "prédio de dez andares" o cacho inteiro aparece ao lado de um prédio de 10 andares, mesma altura (*stamp*). Em "casinha leve" a casa é mostrada em corte: paredes finas de painel, quase vazia (*holo*).
- LAB: `CADA BALÃO / 2,4 METROS` · `CACHO = PRÉDIO / DE 10 ANDARES`
- Impacto: o zoom de escala com o prédio.

**helio** — Selo `3 HÉLIO`. Garrafa de 1 litro de hélio levantando um peso de 1 g numa balança (*squeak*). Em "carro de uma tonelada" um carro compacto genérico com 1.000 garrafas empilhadas virando "1 MILHÃO DE LITROS" (*avalanche*). Um balão grande com 7 kg pendurado (sacola). Em "casa de tijolo" a casa de tijolo afunda o chão e o cacho estoura parcialmente (*shatter*). Em "praticamente impossível" carimbo (*stamp*).
- LAB: `1 LITRO = 1 GRAMA` · `1 TONELADA: / 1 MILHÃO LITROS` · `1 BALÃO / ~7 QUILOS`
- Impacto: balões estourando.

**festa** — Selo `4 FESTA`. Um balão de festa de 30 cm (régua) levanta um clipe na balança: `14 G` (*squeak*). Em "setenta mil balões" o céu enche de balões pequenos em volta do carro, contador até 70.000 (*avalanche*). Em "muitas vezes isso" a casa de tijolo aparece ao lado e o contador gira sem parar com `???` (*fail*).
- LAB: `BALÃO DE FESTA / ~14 GRAMAS` · `1 CARRO = / 70 MIL BALÕES`
- Impacto: avalanche de balões.

**placar**
- `ok` CASA LEVE VOANDO
- `x` CASA DE TIJOLO
- `meio` VIAGEM LONGA (1 hora)
- Carimbo `EM PARTE`.

**loop** — Quintal: a casa não se mexe, mas a casinha do cachorro, também amarrada, sobe sozinha (*whoosh*); o cachorro fica no chão olhando pra cima e late (*laugh*). "A não ser que..." o Remo puxa mais um balão.

## FONTES
- 2011: 300 balões meteorológicos, casinha de ~16 x 16 pés (~5 x 5 m), ~10.000 pés (~3.000 m), ~1 hora no ar — [ArchDaily](https://www.archdaily.com/121243/balloon-house-takes-flight); [Phys.org](https://phys.org/news/2011-03-house-balloons-flies-world-video.pdf)
- Balões de ~8 pés (~2,4 m), cacho da altura de um prédio de dez andares — [Guinness World Records](https://www.guinnessworldrecords.com/world-records/largest-object-lifted-by-helium-balloons)
- Produtor: casa de verdade é "praticamente impossível" — [Make](https://makezine.com/article/home/fun-games/real-life-up-house-lifted-by-balloons) (registrado como confirmado no estoque)
- Hélio levanta ~1 grama por litro — [Smithsonian, How Things Fly](https://howthingsfly.si.edu/ask-an-explainer/what-equation-find-how-much-helium-you-have-have-displace-certain-amount-weight); [CNES: 1 m³ ergue ~1 kg](https://cnes.fr/en/node/4344)
- Conta: 1 t = 1.000.000 g → 1 milhão de litros; balão de 2,4 m: 4/3 × π × 1,2³ ≈ 7,2 m³ ≈ 7.200 L ≈ 7 kg de empuxo (antes de descontar o peso do próprio balão).
- Conta (balão de festa): 4/3 × π × 0,15³ ≈ 0,014 m³ ≈ 14 L ≈ 14 g de empuxo; 1.000.000 g ÷ 14 g ≈ 71.000 balões ("uns setenta mil").
- Não usado: peso de uma casa de tijolo em toneladas (só achei estimativas de fórum/blog).

---

# 15. Desviar de bala em câmera lenta

- **Título do vídeo:** Dá pra desviar de uma bala?
- **Inspiração (não citar no vídeo):** o herói de casaco preto que desvia de balas curvando o corpo.
- **Ficha no estoque:** nº 42
- **Duração estimada:** ~110 s (voz edge-tts a +15%)
- **Veredito:** impossível (de perto)

## ROTEIRO

```
# gancho
E se você desviasse de bala em câmera lenta? O tiro vem, o tempo quase para, você dobra o corpo pra trás... e a bala passa raspando. O Remo, nosso cobaia, vai testar.

# reflexo
Primeiro, a sua reação. E no humano? Quando uma luz acende, você leva uns duzentos e trinta e três milésimos de segundo pra reagir. É quase um quarto de segundo... e isso é só pra começar a se mexer, não pra terminar o movimento.

# bala
Agora, a bala. Uma pistola comum dispara a uns trezentos e setenta e cinco metros por segundo. Faz a conta: nesse quarto de segundo, ela anda uns oitenta e sete metros. A cinco metros de você, ela chega em treze milésimos. Seu reflexo teria que ser umas dezoito vezes mais rápido.

# mosca
E num bicho só? Alguém vê mesmo em câmera lenta? A mosca varejeira percebe umas trezentas piscadas de luz por segundo. A gente, umas sessenta e cinco. Ela vê o mundo umas quatro vezes mais picotado... por isso é tão difícil pegar uma. Mas nem quatro vezes chega perto de dezoito.

# longe
Então, o que precisaria? Distância. A mais de oitenta e sete metros, você até começa a se mexer antes de ela chegar. Mas teria que ver o tiro na hora, adivinhar pra onde ela vai... e tirar o corpo inteiro da frente. Na prática, quem escapa é quem não está na linha.

# placar
Placar do Watt: ver em câmera lenta, só a mosca, e um pouco. Desviar de longe, só a mais de oitenta e sete metros. Desviar de perto, não. Veredito: impossível... de perto, a bala sempre ganha.

# loop
E o Remo? Desviou em câmera lenta... de uma bolinha de papel. E levou ela na testa mesmo assim. A não ser que...
```

**Contagem de palavras:** 291 (gancho:33, reflexo:44, bala:51, mosca:52, longe:52, placar:36, loop:23)

## DESIGN

**Paleta geral:** cinza-grafite de galpão com luz fria, acento verde-limão só nos "rastros" de câmera lenta. Nada de chuva de código verde, nada de casaco preto longo nem óculos escuros pequenos: o Remo usa **jaqueta curta vermelho-vinho, calça cinza e tênis brancos**. A "câmera lenta" é mostrada com rastros (3 cópias do corpo em pontilhado ciano) e um relógio gigante cujo ponteiro desacelera.

| Capítulo | Acento (hex) | Cenário |
|---|---|---|
| gancho | `#B8FF3D` (verde-limão) | galpão vazio com pilastras, luz de cima |
| 1 REFLEXO | `#FFD34D` | laboratório com lâmpada e botão de reação |
| 2 BALA | `#FF7A3D` (laranja) | estande de tiro com régua de metros no chão |
| 3 MOSCA | `#4DFFB8` | cozinha ampliada, janela com sol |
| 4 LONGE | `#FF7A3D` | estande de tiro comprido, com pilastras |
| placar | `#FFD34D` | lab do placar |
| loop | `#B8FF3D` | escritório com mesa e papel amassado |

**Visual da bala:** projétil cinza-metálico com "rastro de ar" em anéis concêntricos (onda), sem arma aparecendo apontada para o Remo: o disparo é mostrado só como um flash fora de quadro e o projétil entrando em cena (nada de cena de violência; bala contra alvo de papel na cena 2).

### Cena a cena

**gancho** — Galpão. Flash fora de quadro (*zap*). Em "o tempo quase para" a tela ganha tom esverdeado e o relógio gigante desacelera; o Remo dobra o corpo pra trás em arco com rastros (*whoosh* grave lento). Em "passa raspando" o projétil passa por cima dele, anéis de ar ondulam a franja (*whoosh*). Em "O Remo, nosso cobaia" ele volta de pé e faz pose.

**reflexo** — Selo `1 REFLEXO`. Remo diante de uma lâmpada e um botão. Em "luz acende" a lâmpada acende (*scan*); cronômetro corre de 0 a 233 MS e só então a mão desce no botão (*catch*). Em "só pra começar a se mexer" a mão para no meio do caminho com "AINDA FALTA" (*fail*).
- LAB: `233 MILÉSIMOS` · `QUASE UM QUARTO / DE SEGUNDO`
- Impacto: lâmpada acendendo com flash.

**bala** — Selo `2 BALA`. Estande de tiro visto de lado, régua de metros no chão. Projétil cruza a tela (*whoosh*); velocímetro `375 M/S`. Em "oitenta e sete metros" a câmera recua mostrando o projétil já no fim da régua enquanto o cronômetro de reação ainda está em 233 MS (*stamp*). Em "cinco metros" alvo de papel a 5 m é furado em 13 MS (*shatter*). Contador `X18`.
- LAB: `375 METROS / POR SEGUNDO` · `EM 233 MS: / 87 METROS` · `A 5 METROS: / 13 MILÉSIMOS` · `PRECISA SER / 18 VEZES MAIS`
- Impacto: alvo rasgando + tremida.

**mosca** — Selo `3 MOSCA`. Mosca varejeira original (azul-metálico com asas transparentes pontilhadas) pousada na mesa. Duas "fitas de filme": a de cima (humano) com 65 quadros, a de baixo (mosca) com 300 quadros, passando ao mesmo tempo (*scan*). Em "tão difícil pegar uma" um chinelo genérico desce em câmera lenta e a mosca sai antes (*whoosh* + *fail*). Em "nem quatro vezes chega perto de dezoito" barras 4X e 18X lado a lado.
- LAB: `MOSCA: ~300 / POR SEGUNDO` · `HUMANO: ~65` · `4X NÃO É 18X`
- Impacto: chinelo batendo na mesa vazia.

**longe** — Selo `4 LONGE`. Régua comprida: o Remo a 87 m do alvo, o projétil vindo de longe (pontinho). Em "começa a se mexer" o cronômetro termina antes do projétil chegar e o Remo dá um passo (*step*). Em "adivinhar pra onde ela vai" aparecem três setas possíveis piscando (*scan*). Em "quem não está na linha" a linha tracejada da trajetória passa longe do Remo, atrás de uma pilastra (*seal*).
- LAB: `MAIS DE 87 / METROS` · `VER, ADIVINHAR / E SAIR` 
- Impacto: pilastra protegendo, poeira caindo.

**placar**
- `meio` VER EM CÂMERA LENTA (só a mosca)
- `meio` DESVIAR DE LONGE (mais de 87 m)
- `x` DESVIAR DE PERTO
- Carimbo `IMPOSSÍVEL`.

**loop** — Escritório: um colega (silhueta) joga bolinha de papel (*toss*); tudo fica verde e lento, o Remo dobra o corpo em arco com rastros... e a bolinha acerta a testa dele (*bounce*), o arco desmonta (*fail*). "A não ser que..." o relógio gigante começa a desacelerar de novo.

## FONTES
- Tempo de reação visual simples: ~233 ms — [PMC4374455](https://pmc.ncbi.nlm.nih.gov/articles/PMC4374455)
- Bala de pistola: ~375 m/s — [Wikipedia, Muzzle velocity](https://wikipedia.com/wiki/Muzzle_speed) (confirmado no estoque)
- Moscas varejeiras e libélulas: ~300 Hz; humanos ~65 Hz (British Ecological Society, 2022) — [ScienceDaily](https://www.sciencedaily.com/releases/2022/12/221220113053.htm)
- Conta: 375 × 0,233 ≈ 87 m; 5 ÷ 375 ≈ 0,0133 s = 13 ms; 233 ÷ 13 ≈ 18 vezes; 300 ÷ 65 ≈ 4,6 ("umas quatro vezes", arredondado para baixo).
- Observação: o número da mosca veio de um estudo apresentado em congresso (ainda sem artigo publicado na época); a fonte mais citada da imprensa dá ~250 contra ~60, a mesma proporção de ~4x.

---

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
