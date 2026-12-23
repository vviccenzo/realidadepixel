# 19. Correr mais rápido que o som

- **Inspiração (não citar no vídeo):** o herói velocista de uniforme vermelho.
- **Título genérico:** "O corredor mais rápido que o som".
- **Duração estimada:** ~100 s (269 palavras, voz a +15%).
- **Pergunta de virada:** "E o corpo aguenta?" no trecho 3 (v2: o "E no humano?" ficava vazio, porque o vídeo inteiro já é sobre o corpo humano). No trecho do ar não há pergunta de virada ("E o ar?" já é a pergunta).
- **Por que é/não é possível e o que precisaria:** a energia sobe com o quadrado da velocidade (28x mais rápido = ~780x mais energia), o limite do corpo é o tempo de contato do pé (no máximo ~60 km/h) e, no som, o ar empurra com quase 7 toneladas e forma onda de choque. Precisaria de um pé que empurra mais rápido que qualquer músculo e de um corpo que aguente o vento de um avião supersônico.

## ROTEIRO

```
# gancho
E se você corresse mais rápido que o som? Gritar, sair correndo... e chegar antes do próprio grito. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# recorde
Primeiro, o recorde. O humano mais rápido já medido chegou a quarenta e quatro quilômetros por hora, no melhor trecho de uma corrida de cem metros. É a velocidade de um carro na rua do bairro. O som, no ar, anda a mil duzentos e trinta e cinco por hora... quase vinte e oito vezes mais.

# energia
E a energia? Ela cresce com o quadrado da velocidade. Duas vezes mais rápido pede quatro vezes mais energia. Vinte e oito vezes mais rápido pede vinte e oito vezes vinte e oito: umas setecentas e oitenta vezes mais.

# pe
E o corpo aguenta? O freio está no pé. Um estudo de dois mil e dez mostrou que o velocista fica menos de um décimo de segundo com o pé no chão... e o limite é o tempo pra empurrar, não a força. Pela conta dos cientistas, o máximo fica em uns sessenta por hora.

# ar
E o ar? Na velocidade do som, o vento no peito empurraria com quase sete toneladas... o peso de uns seis carros. E na frente do corpo nasceria uma onda de choque: o estrondo sônico.

# placar
Nota do Uót: impossível. O corpo trava lá pelos sessenta por hora.

# loop
E o Remo? Gritou e saiu correndo... e o grito chegou primeiro. A não ser que... ele pegue um avião mais rápido que o som. Aí, sim: chega antes do próprio barulho. Sentadinho. E você: com essa velocidade, ia pra onde?
```

> **Revisão padrão v2 (18/12/2026):** Gancho só promete "chegar antes do próprio grito"; "E no humano?" trocado por "E o corpo aguenta?"; a conta 28 × 28 é dita; o 60 km/h vem "pela conta dos cientistas"; cortados os 92% do arrasto (segundo número para o ar); placar de ~5 s; loop novo: o grito ganha, a não ser que ele pegue um avião mais rápido que o som (chega antes do próprio barulho), mais pergunta.

**Contagem de palavras (v2):** 269 (gancho:31, recorde:56, energia:39, pe:55, ar:35, placar:12, loop:41)

## DESIGN

### Paleta e acentos
| Cena | Cenário | Acento |
|---|---|---|
| gancho | avenida da cidade de manhã, prédios baixos e semáforo | `#C6F432` (verde-limão do rastro) |
| 1 recorde | pista de 100 m com placas de distância | `#FFD23F` (amarelo) |
| 2 energia | laboratório com bateria gigante e gráfico | `#EE4266` (rosa-vermelho) |
| 3 pé | close no chão da pista, câmera lenta | `#3BCEAC` (verde-água) |
| 4 ar | túnel de vento cinza-azulado | `#540D6E` (roxo escuro) com linhas brancas |
| placar/loop | sala do Watt / quarto do Remo com despertador | `#C6F432` |

### Visual original do corredor (Remo no gancho)
- Macacão **grafite com faixas verde-limão nas laterais** (nada de vermelho, nada de raio no peito, nada de capacete com asinhas). No peito, nenhum símbolo.
- Óculos de corrida curvos com lente espelhada verde; tênis brancos com sola verde.
- Rastro de velocidade: **linhas retas verde-limão com pontilhado**, não raios elétricos.

### Cenas
**gancho:** Remo na largada; grita em "Gritar" (balão com "AAH") e dispara em "sair correndo" (**whoosh** + rastro limão). Em "chegar antes do próprio grito", ele chega e olha pra trás esperando o balão "AAH". Selo "SOM" com **stamp** em "dá a nota".

**1 recorde:** velocista genérico (silhueta azul-marinho) corre; velocímetro sobe até "44,7 KM/H" em "quarenta e quatro" (**scan**). Carrinho na rua do bairro ao lado no mesmo ritmo. Em "mil duzentos e trinta e cinco", uma onda de som (arcos concêntricos) passa por eles como um raio e o placar de barras mostra 1 bloco x 28 blocos (sobem em cascata, **avalanche**).
- Títulos: `RECORDE: / 44,7 KM/H` / `SOM: / 1.235 KM/H` / `28 VEZES / MAIS RÁPIDO`.

**2 energia:** gráfico de curva quadrática (y = x²) desenhando-se da esquerda pra direita. Marcadores: "2X = 4X" pisca em "quatro vezes", "28 X 28 = 780X" no topo em "setecentas e oitenta" (**zap** + tremida).
- Títulos: `2X MAIS RÁPIDO / = 4X ENERGIA` / `28X MAIS RÁPIDO / = 780X ENERGIA`.
- Selo: `2 ENERGIA`.

**3 pé:** câmera lenta: pé do Remo toca a pista, contador de tempo "0,1 S" aparece; anima o pé tocando e saindo (quadros-chave de pisada em 3 quadros). Em "o tempo pra empurrar, não a força", ícone de cronômetro grande vence um ícone de músculo (balança pende pro cronômetro, **step**). Velocímetro marca "60 KM/H" e trava (**seal**).
- Títulos: `PÉ NO CHÃO: / MENOS DE 0,1 S` / `LIMITE: TEMPO, / NÃO FORÇA` / `MÁXIMO: / CERCA DE 60 KM/H`.

**4 ar:** túnel de vento: linhas de ar batendo no Remo. Em "quase sete toneladas", seis carrinhos empilhados caem em cima de uma seta empurrando o peito do Remo (**avalanche** + tremida). Em "onda de choque", um cone branco se forma na frente dele e explode em anéis (**shatter** com flash de 1 quadro).
- Títulos: `NO SOM: QUASE / 7 TONELADAS` / `= 6 CARROS` / `ONDA DE CHOQUE`.

**placar:** ~5 s, sem lista de itens (o placar não repete os capítulos). Em "Nota do Uót" cai o carimbo `IMPOSSÍVEL` (**stamp**, 'big') e o Watt reage.

**loop:** avenida do gancho; Remo grita (balão "AAH") e dispara, mas o balão "AAH" passa por ele e chega primeiro na esquina (**whoosh**); ele para, bufando. Em "pegue um avião mais rápido que o som" corte para o céu: o Remo sentadinho na janela de um avião supersônico original (sem marca), que passa antes do próprio estrondo (cone branco atrás, **shatter** leve); ele acena. Último quadro emenda com a avenida do gancho.

### Selos de capítulo
`1 RECORDE` · `2 ENERGIA` · `3 PÉ` · `4 AR`

### Placar
Só o carimbo `IMPOSSÍVEL` (~5 s). Sem lista de itens.

## FONTES
- Velocidade máxima do recordista: 44,72 km/h no trecho mais rápido dos 100 m: [Physics Today](https://physicstoday.aip.org/news/the-physics-of-usain-bolts-world-record-sprint).
- Velocidade do som a 20 °C: ~343 m/s = 1.235 km/h: [Wikipedia, Speed of sound](https://en.wikipedia.org/wiki/Speed_of_sound); [Sengpiel Audio](https://sengpielaudio.com/calculator-speedsound.htm).
- Limite da corrida é o tempo mínimo de contato do pé, não a força; contato de ~0,11 s no estudo, menos de 0,1 s em velocistas de elite: [Weyand et al. 2010, J. Appl. Physiol. (PubMed)](https://pubmed.ncbi.nlm.nih.gov/20093666/); [SMU](https://www.smu.edu/News/2013/peter-weyend-popular-science-5june2013).
- 35 a 40 mph (56 a 64 km/h, "uns sessenta") podem ser biologicamente possíveis: [Phys.org, release do estudo](https://phys.org/news/2010-01-human-mph-biologically.pdf). Atenção: o número é do release, não do resumo do artigo.
- Cd = 1,2, área de 0,8 m², densidade do ar 1,215 kg/m³; ~92% da energia do recordista vai para vencer o arrasto: [Hernández Gómez et al. 2013, Eur. J. Phys.](https://iopscience.iop.org/article/10.1088/0143-0807/34/5/1227); [arXiv 1305.3947](https://ar5iv.arxiv.org/html/1305.3947).
- Acima da velocidade do som se formam ondas de choque, ouvidas como estrondo sônico: [NASA](https://www.nasa.gov/image-detail/nasa-captures-supersonic-shock-interaction-6-2); [NASA, explicação do estrondo sônico](https://www.nasa.gov/blogs/quesst/2026/08/10/nasa-x-59-explainer-science-of-sonic-booms/).
- **Contas:** 1.235 / 44,72 = 27,6 ("quase vinte e oito"); 28² = 784 ("setecentas e oitenta vezes"); arrasto no som = 0,5 x 1,215 x 343² x 1,2 x 0,8 = 68.600 N = peso de ~7.000 kg ("quase sete toneladas"); 7 t / ~1,15 t por carro popular = ~6 carros.
