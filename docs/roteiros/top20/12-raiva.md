# 12. Ficar gigante e verde de raiva

- **Título do vídeo:** A raiva pode te transformar num gigante verde?
- **Inspiração (não citar no vídeo):** o cientista que vira um gigante verde quando fica com raiva.
- **Ficha no estoque:** nº 21
- **Duração estimada:** ~110 s (voz edge-tts a +15%)
- **Veredito:** impossível

## ROTEIRO

```
# gancho
E se a raiva te transformasse num gigante verde? Três metros, levantando um carro... e depois voltando ao normal. O problema não é a raiva: é de onde vêm quatrocentos e trinta quilos de corpo. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# adrenalina
Primeiro, a raiva. Quando você fica bravo, o corpo solta adrenalina: o coração dispara, a pressão sobe, tudo pronto pra briga. Mas crescer? Nem um milímetro.

# massa
E o tamanho? Um gigante parrudo de três metros pesa uns quinhentos quilos. Saindo de setenta, faltam quatrocentos e trinta quilos: o peso de seis pessoas, aparecendo em segundos. Nenhum corpo cria matéria do nada. O Remo teria que comer esse peso antes: uns mil e setecentos hambúrgueres.

# forca
E o carro? Um carro pequeno pesa uns mil quilos. O recorde humano no levantamento terra é de quinhentos e onze quilos: metade de um carro. E quem levantou foi um atleta enorme, depois de anos de treino... não num acesso de raiva.

# volta
E voltar ao normal? Os quatrocentos e trinta quilos teriam que sumir em segundos. Pra onde? Não dá pra evaporar carne num estalo. Pra ser possível, o gigante teria que ser uma armadura com motores, vestida por fora... e aí já não é raiva, é engenharia.

# placar
Nota do Uót: impossível. A raiva te deixa vermelho, não verde.

# loop
E o Remo? Ficou com muita raiva... e só ficou vermelho. A camisa nem rasgou: só suou. E você: qual poder a gente testa no próximo? Comenta aí.
```

> **Revisão de 17/12/2026:** cenas até `volta` com o texto revisado pelo usuário (chegou cortado no placar). Em 18/12/2026 o placar foi encurtado para 30 palavras; o loop ficou como na primeira versão. O recorde do levantamento terra foi atualizado para 511 kg (setembro de 2026, com cinta e macacão de competição): [Wikipedia, lista de recordes](https://en.wikipedia.org/wiki/List_of_national_deadlift_record_holders); [Mexico Times](https://x.com/mexicotimes/article/2096507254673424659).


> **Revisão padrão v2 (18/12/2026):** roteiro refeito a partir da análise do usuário: 430 kg em todo o vídeo, carro fechado com conta (1.000 kg contra o recorde de 511), capítulo da raiva sem o desvio do infarto, hambúrgueres para dar escala, armadura com motores, placar de ~5 s, Watt apresentado no gancho, "nossa cobaia" e final com pergunta para os comentários.

**Contagem de palavras (v1):** 291 (gancho:35, adrenalina:57, massa:51, forca:53, volta:44, placar:30, loop:21)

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

**forca** — Selo `3 FORÇA`. Barra de levantamento terra com anilhas grandes; contador sobe até 511 KG. Ao lado, 7 silhuetas de adultos de 70 kg empilhadas em degrau (conta 511 ÷ 70 ≈ 7,3). Atleta original (homem grande genérico, macacão azul-escuro, sem rosto identificável) ergue a barra em "quinhentos e onze" (*catch*). Em "anos de treino" calendário passa folhas rápido (*whoosh*).
- LAB: `RECORDE: 511 KG` · `2026` · `MAIS DE 7 / ADULTOS`
- Impacto: barra travando no alto + flash.

**volta** — Selo `4 VOLTA`. O gigante desinfla e uma seta pergunta "430 KG → ?" (*squeak*). Em "evaporar carne num estalo" nuvem de fumaça com X por cima (*fail*). Em "armadura que infla" o gigante vira uma roupa inflável com válvula nas costas, o Remo pequeno dentro dela acenando (*bounce*).
- LAB: `430 KG / SOMEM PRA ONDE?` · `SÓ COM ARMADURA / INFLÁVEL`
- Impacto: válvula soltando ar (*squeak* longo).

**placar**
- `ok` RAIVA ACELERA O CORAÇÃO
- `meio` FORÇA DE RECORDE (só com treino)
- `x` +400 KG EM SEGUNDOS
- Carimbo `IMPOSSÍVEL`.

**loop** — Remo bufando no estacionamento, fica vermelho (tom de pele vai para `#FF8080`), estufa o peito, a camisa nem mexe, gotas de suor pulam (*squeak*). "A não ser que..." os olhos dele ficam verdes por 2 quadros.

## FONTES
- Raiva solta adrenalina, acelera o coração e sobe a pressão; raiva intensa mais que dobrou o risco de infarto nas 2 horas seguintes (estudo de Harvard) — [Harvard Health, "Anger: Heartbreaking at any age"](https://www.health.harvard.edu/heart-health/anger-heartbreaking-at-any-age); [Harvard Health, "Understanding the stress response"](https://www.health.harvard.edu/staying-healthy/understanding-the-stress-response)
- Recorde de levantamento terra: 511 kg, setembro de 2026, com cinta e macacão de competição (antes: 510 kg em 2025, [Guinness](https://www.guinnessworldrecords.com/world-records/heaviest-deadlift.html)) — fontes na nota de revisão acima.
- Conta: 500 − 70 = 430 kg; 430 ÷ 70 ≈ 6 pessoas; 511 ÷ 70 ≈ 7,3 adultos.
- Removido: "a força sobe um pouco por segundos" (sem fonte com número).
