# Episódio C — "Um relógio que te vira alienígena?" (prompt mestre v3, corte de 90 s)

```
EPISODE
TOPIC: Um relógio de pulso conseguiria transformar uma pessoa em outra espécie?
FICTION: Uma pessoa (personagem original) aperta um relógio (design original) e em 1 s vira um gigante de cristal (criatura original) de 3 m e 210 kg.
HOOK NUMBER: a transformação pede ~3.000x a bateria do relógio
SOURCE: bateria de um relógio grande (~2,2 Wh = ~7.800 J)
CHAIN: 1) bateria (elétrica) > 2) sinal para o corpo > 3) reescrever o DNA de ~37 trilhões de células > 4) ribossomos fabricam proteína nova (química, ATP) > 5) tecido com outra forma
LOSSES: quase toda a energia química vira calor
REQUIRED vs AVAILABLE: refazer 10,6 kg de proteína em 1 s pede 20 a 36 MJ; o relógio tem 7,8 kJ
HERO OBJECTS: relógio (caixa, bateria, placa, antena), célula (núcleo, DNA, ribossomos, mitocôndrias), gigante de cristal, pessoa
COUNTER: potência mínima da transformação, em kW (20.000 kW em tempo real)
VERDICT: Não: falta ~3.000x de energia, e o calor te cozinharia antes
TWIST: virar um alien 3x mais pesado exige +140 kg de massa; por E = mc², ~200 mil bombas de Hiroshima
DURATION: 90 seconds (45 s story at half pace), 1080x1920, 30 fps
ON-SCREEN LANGUAGE: Brazilian Portuguese, with full accents
WATERMARK: @vixenzo
```

## Números (com faixas onde a fonte varia)
| Grandeza | Valor |
|---|---|
| Bateria de relógio grande | ~2,2 Wh = ~7.800 J |
| Proteína no corpo | 10,6 kg (15,1% de 70 kg) |
| Aminoácidos | 10.600 g ÷ ~110 g/mol ≈ 96 mol |
| Custo de encaixe | 4,2 a 5,9 ATP por aminoácido |
| Energia do ATP na célula | 47 a 64 kJ/mol |
| Energia para refazer a proteína | 96 × 4,2 × 50 ≈ 20 MJ até 96 × 5,9 × 64 ≈ 36 MJ |
| Lacuna | 20 MJ ÷ 7,8 kJ ≈ 2.600x até 36 MJ ÷ 7,8 kJ ≈ 4.600x → "~3.000x" |
| Em 1 s | 20 a 36 MW de potência (contador usa o mínimo, 20.000 kW) |
| Calor | 13,1 a 15,3 MJ levam 70 kg de 37 a 100 °C; os 4,9 a 23,3 MJ restantes fervem 2,2 a 10,3 kg de água (2.260 kJ/kg) → "o corpo chega a 100 °C e ferve 2 a 10 kg de água" |
| Comparação | 20 MJ ≈ queimar ~0,6 L de gasolina em 1 s |
| Virada | +140 kg × c² = 1,26 × 10¹⁹ J ÷ 63 TJ ≈ 200 mil Hiroshimas |
| Células | ~37,2 trilhões no total, ~70% são hemácias (sem núcleo, sem DNA) → ~10 trilhões com DNA |

Contador = 20.000 kW ÷ fator (4x = 5.000, 32x = 625, 64x = 313).

## Capítulos (história de 45 s; tempos do vídeo = ×2)
| # | História | Pergunta | Afirmação | Câmera / revelação | Fluxo | Velocidade |
|---|---|---|---|---|---|---|
| 1 FICÇÃO | 0–8 | COMO É NA FICÇÃO? | gancho: "UM RELÓGIO QUE TE VIRA ALIENÍGENA? PEDE 3.000X A BATERIA"; vira gigante de 3 m, 210 kg | órbita; aperta o relógio, clarão, transformação | luz | real |
| 2 FONTE | 8–15 | DE ONDE VIRIA? | bateria de ~7.800 J | aproxima no pulso, corte do relógio | elétrica: bateria → placa → antena → corpo | real |
| 3 CADEIA | 15–24 | O QUE TERIA DE MUDAR? | reescrever DNA de 37 trilhões de células; ~5 ATP por aminoácido | mergulho na célula: núcleo, DNA, ribossomos | química (ATP) + sinal; calor ramifica | 4x, 32x, 64x |
| 4 CUSTO | 24–31 | QUANTO SE PERDE? | 20 a 36 MJ em 1 s → +80 a +170 °C | corpo inteiro, nuvens de calor | calor | real |
| 5 LACUNA | 31–38 | QUANTO FALTA? | precisa 20.000 kJ, tem 7,8 kJ (escala log) = ~0,6 L de gasolina em 1 s | painel | orçamento | real |
| 6 VEREDITO | 38–45 | FUNCIONA? | NÃO · ~3.000x; virada E = mc² | plano geral | — | real |

## Cortes
- 90 s: STRETCH = 2, BPM_VIDEO = 120.
- 120 s: STRETCH = 8/3, BPM_VIDEO = 90 (configuração atual do timeline.js).

## Revisão independente aplicada
- Temperatura: o corpo não passa de 100 °C; o excedente ferve 2 a 10 kg de água.
- Contador em câmera lenta explicado ("4X MAIS LENTO: 20.000 ÷ 4 = 5.000 KW"); unidade "KW MÍN. P/ MUDAR".
- Virada E = mc² movida para o capítulo 5; veredito "FALTA 3.000X OU MAIS".
- Mostrador escondido no capítulo 2 para mostrar bateria, placa e antena; marcadores nunca caem dentro de outros rótulos.
- Transformação dura exatamente 1 s de vídeo; corpo inteiro no capítulo 4; calor mais visível.
- "~10 trilhões de células" com DNA; jargão: ATP = combustível da célula, escala log = cada linha 10x.
- Repetição de "7.800 J" reduzida. Mantida a duração de 45 s de história para entregar os cortes pedidos de 90 s e 120 s.

## Revisão 3: didática e movimento
- Relógio: pulseira em elos fechada em volta do antebraço, com alças e fivela por baixo; preso ao antebraço (não à mão).
- Atuação por keyframes com follow-through (ombro > cotovelo > punho atrasam), easing com leve overshoot e camada viva: respiração, troca de peso, olhares, ofegar no calor.
- Gestos: toque no relógio antes do clique; gigante olha as mãos, guarda, rugido; volta tonto; enxuga a testa, se abana, curva-se no calor; mão no queixo no gráfico; surpresa no +140 kg; olha o relógio, nega com a cabeça e dá de ombros no veredito.
- Widgets: caixas de 70 kg caindo (1 > 3X, total 210 kg); termômetro 37 > 100 °C, bolhas e contador de água fervida (2 a 10 kg); vapor saindo da cabeça; escada X10 X10 X10 X2,6 no gráfico antes do ~3.000X.

## Revisão 4: passo a passo nos capítulos 2 e 3
- Capítulo 2 vira 4 passos (bateria, placa, antena, "vamos entrar no corpo") e o capítulo 3 vira 5 passos (núcleo, DNA, ribossomo, mitocôndria/ATP, calor + conta).
- Um rótulo por vez, anel pulsante no item explicado, legenda numerada embaixo com progresso e texto digitado.
- Removidos: caixa "BATERIA > PLACA / SINAL > CORPO", caixa do ribossomo e os 3 medidores de kW (o contador no topo já mostra o valor). Fluxos entram junto do passo correspondente.

## Corte "reel" (episodes/reel, 36 s)
Inspirado na análise de um reel de referência: um mundo contínuo, sem painéis; rótulos de 1-2 palavras com fio fino; só uma pílula de tempo no canto (1 SEGUNDO DEPOIS, VOLTA, CÂMERA LENTA, SE TIVESSE ENERGIA, PAUSA, REAL).
Roteiro: aperta o botão > gancho: 1 s depois a pessoa ferve > volta > zoom pixelado para um corte lateral da pele sob o relógio > sinal da bateria chega às células > DNA, proteína, ATP > sem energia, bateria zera > "se tivesse energia": enxurrada, células mudam (cristal), calor, 37 > 100 °C, ferve > pausa com o único número (pede 20 MJ, tem 7,8 kJ, falta 3.000X) > volta ao real: relógio pifou > zoom out: continua humano > cartela final.
