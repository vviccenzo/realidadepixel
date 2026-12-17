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
