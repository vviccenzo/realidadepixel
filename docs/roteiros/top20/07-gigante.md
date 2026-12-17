# 07. Virar um gigante de 15 metros

- **Inspiração (não citar no vídeo):** os gigantes de um anime de muralhas (sem o design deles).
- **Veredito:** impossível
- **Duração estimada:** ~120 s (edge-tts a +15%, ~2,6 palavras por segundo, com as pausas das reticências)
- **Slug:** `gigante` · fatos em `conhecimento/episodios/gigante.md`

## ROTEIRO

```
# gancho
E se você crescesse até quinze metros de altura? Mais alto que um prédio de cinco andares, cada passo tremendo a cidade inteira... Só que o primeiro passo já daria errado. O Remo, nosso cobaia, vai testar.

# peso
O Remo tem um metro e setenta e cinco e setenta quilos. Pra chegar a quinze metros, ele fica oito vezes e meia mais alto. Só que o corpo cresce pra cima, pros lados e pra frente... e o peso sobe mais de seiscentas vezes. O Remo gigante pesaria quarenta e quatro toneladas... uns trinta carros.

# osso
Agora, o osso. Ele engrossa só em duas direções: fica setenta e quatro vezes mais largo. Mas carrega seiscentas vezes mais peso. Ou seja, cada pedacinho de osso aguenta oito vezes e meia mais pressão. É como andar o dia inteiro com mais sete Remos nas costas.

# recorde
E no humano? O homem mais alto da história tinha dois metros e setenta e dois. Andava com aparelho nas pernas... e morreu aos vinte e dois anos, de uma infecção que começou numa bolha causada pelo próprio aparelho. Com só um metro a mais que a gente... o corpo já sofria.

# colunas
Então, como existe gigante? A baleia-azul chega a cento e noventa toneladas... mas é a água que segura o peso dela. Em terra, os maiores dinossauros passavam de sessenta toneladas... com pernas grossas feito colunas. Pra ficar de pé, o gigante precisaria de outro esqueleto... não de um corpo humano esticado.

# placar
Placar do Watt: quarenta e quatro toneladas em terra, só com pernas de coluna. Andar com ossos de gente, não. Veredito: impossível... o corpo humano não foi feito pra crescer assim.

# loop
E o Remo? Cresceu quinze metros, deu o primeiro passo... e a canela fez crec. Agora ele é o maior paciente do hospital. A não ser que...
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: "o maior dinossauro pesava 57 toneladas" virou "os maiores passavam de sessenta" (o recordista aceito é estimado em 65 a 75 t: Paul, Annals of Carnegie Museum 2019); gancho antecipa o problema; frases de enchimento cortadas. LAB de `colunas`: `DINOSSAURO` / `+60 TONELADAS`.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


**Contagem de palavras:** 308 (contagem automática da versão revisada).

## DESIGN

**Paleta e cenários**
- Base: céu nublado `#9fb3c8`, muro de pedra `#7d6e5d`, verde de campo `#588157`; sombra fria `#1b263b`.
- Acento por capítulo: 1 PESO `#f4a261` (laranja de balança) · 2 OSSO `#e9ecef` (branco-osso) · 3 RECORDE `#c1121f` (vermelho de alerta) · 4 COLUNAS `#2a9d8f` (verde-azulado de oceano/pré-história) · placar `#8ecae6`.
- Cenários: gancho = cidadezinha com muro baixo, câmera de baixo pra cima; peso = laboratório com balança gigante; osso = fundo de raio X azul-escuro; recorde = sala de museu com fita métrica na parede; colunas = meia tela oceano (baleia) / meia tela planície (dinossauro); placar = laboratório; loop = rua com hospital ao fundo.

**Visual do poder (original)**
- Remo gigante: o mesmo Remo (cabelo escuro, roupa escura), só que escalado, com a camiseta esticada e rasgando na costura do ombro, tênis estourado. Pele normal, **sem** músculos expostos, sem dentes à mostra, sem o rosto inexpressivo de gigante de anime: ele sorri sem jeito. Nuvem passando na altura do peito.
- Baleia-azul: cinza-azulado com manchas claras, silhueta comprida, nada de estilo cartoon de franquia.
- Dinossauro: pescoçudo genérico (titanossauro) bege com listras marrons nas costas, pernas desenhadas como colunas grossas.
- Homem mais alto: **não** desenhar retrato; usar silhueta neutra cinza ao lado de uma régua e do Remo.

**Por cena**
- **gancho** — Remo normal; na palavra "crescesse" ele estica em 3 tempos (mola, passa do ponto e volta), câmera recua. Em "cinco andares", prédio de 5 andares aparece ao lado como régua. Em "tremendo" cada passo dá tremida + poeira: `step` grave. `stamp` em "vai testar".
- **peso** — painel 1: Remo de 1,75 m vira contorno e cresce até 15 m ao lado de um medidor "x8,6". Em "pra cima, pros lados e pra frente" um cubinho estica nas 3 direções (3 setas, uma por vez). Balança: ponteiro gira e trava em "44 TONELADAS"; ao lado, 30 carrinhos empilham em grade (`toss` em cascata).
- **osso** — painel 2: corte do osso da canela visto de cima: círculo cresce "x74" enquanto a pilha de peso em cima cresce "x630" (barra muito maior). Em "oito vezes e meia", ponteiro de pressão entra no vermelho. Em "mais sete Remos", 7 Remos pequenos pulam um a um nas costas do Remo (`bounce` a cada um), ele treme.
- **recorde** — painel 3: régua na parede; Remo (1,75) ao lado da silhueta (2,72). Em "aparelho nas pernas" a silhueta ganha suportes metálicos nas pernas (contorno simples). Em "morreu aos vinte e dois anos", luz da sala baixa um tom, sem efeito sonoro chamativo (só um `holo` grave e curto). Nada de imagem forte.
- **colunas** — painel 4: baleia nada; em "é a água que segura", setas azuis de empuxo empurram pra cima. Corte pra terra: dinossauro anda devagar, cada passo `step`; zoom nas pernas-coluna lado a lado com a canela fina do Remo gigante. Em "outro esqueleto", esqueleto do Remo se compara com esqueleto do dinossauro (`scan`).
- **placar** — itens entram com `scan`, veredito com `stamp`.
- **loop** — Remo gigante dá um passo, close na canela com rachadura branca piscando: `shatter` curto. Corte: Remo deitado no estacionamento do hospital com gesso do tamanho de um ônibus, enfermeiros pequenos com escada. "A não ser que..." = Remo olha pro dinossauro de brinquedo e pras próprias pernas (`holo`).

**Títulos de tela (LAB)**
- peso: `1,75 M` / `PARA 15 M` · `8,6 VEZES` / `MAIS ALTO` · `PESO X 630` · `44 TONELADAS`
- osso: `OSSO X 74` · `PESO X 630` · `PRESSÃO X 8,6` · `+7 REMOS` / `NAS COSTAS`
- recorde: `2,72 METROS` · `APARELHO` / `NAS PERNAS` · `MORREU AOS 22`
- colunas: `BALEIA` / `190 TONELADAS` · `A ÁGUA SEGURA` · `DINOSSAURO` / `57 TONELADAS` · `PERNA DE` / `COLUNA`

**Selos de capítulo:** `1 PESO` · `2 OSSO` · `3 RECORDE` · `4 COLUNAS` · `PLACAR`

**Placar (ícones)**
- 44 TONELADAS EM TERRA — meio (só com pernas de coluna)
- OSSOS DE GENTE — x
- Veredito: IMPOSSÍVEL

## FONTES

- Homem mais alto da história: 2,72 m; usava aparelho nas pernas e morreu aos 22 anos de infecção iniciada numa bolha causada pelo aparelho: [https://www.guinnessworldrecords.com/news/2022/6/the-tragic-death-of-robert-wadlow-the-tallest-man-ever-708849?fs=e](https://www.guinnessworldrecords.com/news/2022/6/the-tragic-death-of-robert-wadlow-the-tallest-man-ever-708849?fs=e)
- Baleia-azul: até 190 toneladas: [https://guinnessworldrecords.com/world-records/115537-largest-animal](https://guinnessworldrecords.com/world-records/115537-largest-animal)
- Maior dinossauro (titanossauro): ~57 toneladas (Natural History Museum, Londres); estimativa antiga de 69 t foi revisada pra 50 a 57 t: [https://nhm.ac.uk/discover/dino-directory/patagotitan.html](https://nhm.ac.uk/discover/dino-directory/patagotitan.html)
- Conta (quadrado-cubo): 15 ÷ 1,75 = 8,57; peso × 8,57³ = 630 → 70 kg × 630 = 44 t; área do osso × 8,57² = 73,5 (~74); pressão × 8,57 (~8,5); "mais sete Remos" = 8,5 vezes o peso, ou seja, o próprio peso + 7,5 (conta, sem link)
- Conta: 15 m ÷ 3 m por andar = 5 andares; 44 t ÷ ~1,4 t por carro popular ≈ 31 carros ("uns trinta") (conta, sem link)

**Números tirados por falta de fonte:** Nenhum número tirado. O "coração de 200 kg" da baleia (ficha) não entrou por falta de espaço.
