# 06. O herói de um soco só

- **Inspiração (não citar no vídeo):** o herói de capa que vence qualquer luta com um único soco (anime de comédia e ação).
- **Veredito:** impossível
- **Duração estimada:** ~96 s (edge-tts a +15%, ~2,6 palavras por segundo, com as pausas das reticências)
- **Slug:** `soco` · fatos em `conhecimento/episodios/soco.md`

## ROTEIRO

```
# gancho
E se um único soco seu acabasse com qualquer luta? Um soco só, e o inimigo voa pro outro lado da cidade. Só que o soco mais rápido da natureza... é de um camarão. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# boxe
Primeiro, o soco de verdade. Pesquisadores puseram boxeadores olímpicos pra socar um boneco cheio de sensores. A média foi de três mil e quatrocentos newtons... como levar trezentos e cinquenta quilos num instante. E a mão chegou a nove metros por segundo, uns trinta e três quilômetros por hora.

# elite
Os melhores do mundo chegam a quatro mil e oitocentos newtons... quase meia tonelada. E o inimigo voando? Pela física do arremesso, pra voar só um quilômetro, ele teria que sair a uns cem metros por segundo: mais de dez vezes a mão do boxeador. E toda força volta: um soco desses quebraria primeiro o seu braço.

# camarao
E o soco mais rápido da natureza? É de um camarão de poucos centímetros. A garra dele sai a vinte e três metros por segundo, mais que o dobro da mão do boxeador. E o martelo tem casca do mesmo mineral dos seus ossos, com amortecedor por dentro. Bate, bate... e não quebra.

# placar
Nota do Uót: impossível. O campeão do soco ainda é um camarão.

# loop
E o Remo? Deu o soco definitivo na parede... e a parede venceu. Agora ele luta de mão enfaixada, com um camarão de guarda-costas no aquário. E você: aposta no Remo ou no camarão?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: correção: o camarão não tem o soco mais forte (1.000 N é menos que os 3.400 N do boxeador), tem o mais rápido; saiu o "mais de mil newtons"; gancho antecipa o camarão; placar encurtado.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** o gancho promete "o inimigo voa pro outro lado da cidade", e agora isso se fecha com conta em `elite`: pra voar 1 km, ele teria que sair a ~100 m/s, mais de 10 vezes a mão do boxeador. Saiu o "E no humano?" vazio de `boxe`; Uót e "nossa cobaia" no gancho; placar de 5 s. O loop paga com o camarão de guarda-costas e termina com pergunta.

**Contagem de palavras:** 252 (gancho:47, boxe:49, elite:57, camarao:53, placar:12, loop:34; padrão v2, sem os nomes de cena).

## DESIGN

**Paleta e cenários**
- Paleta base do episódio: asfalto `#2b2d42`, céu de fim de tarde `#f4a261` > `#e76f51`, pele/sombras em 4 tons do Remo; branco de impacto `#fff4e0`.
- Acento por capítulo: 1 BOXE `#e63946` (vermelho de ringue) · 2 ELITE `#ffb703` (ouro) · 3 CAMARÃO `#06d6a0` (verde-água de recife) · placar `#8ecae6`.
- Cenários: gancho = rua de cidade ao pôr do sol, prédio ao fundo; boxe = laboratório com boneco de testes; elite = ringue escuro com um holofote; camarão = fundo de recife azul-esverdeado; placar = laboratório; loop = quarto do Remo com parede de tijolo.

**Visual do poder (original)**
- Remo "herói de um soco": macacão cinza-grafite com faixa diagonal laranja `#f77f00` no peito, luvas vermelho-tijolo curtas, capa curta mostarda rasgada em zigue-zague, **sem** símbolo no peito (só a faixa). Cabelo escuro do Remo continua (nada de careca), expressão de tédio exagerado.
- Inimigo do gancho: robô-caixa genérico de 3 olhos verdes, sem referência a nenhum monstro conhecido.
- Camarão: corpo listrado turquesa e magenta, olhos em haste, garra-martelo dobrada como canivete (pivô visível, círculo branco na ponta = "martelo").
- Boneco de testes: manequim cinza com cabeça redonda e pontinhos amarelos (sensores).

**Por cena**
- **gancho** — Remo fantasiado, de costas pro robô; na palavra "soco só" o braço sai com mola (antecipação 3 quadros, estiramento, recuo). Robô voa em arco até sumir atrás dos prédios; brilho estrela no céu. Impacto: flash branco 2 quadros + tremida forte + `whoosh` > `shatter` (vidro de janela). Em "dá a nota", o Watt pula no canto: `stamp`.
- **boxe** — painel 1: boneco com sensores; boxeador (silhueta genérica, luva azul) soca em loop. Medidor de barra sobe até 3.427 N em "três mil e quatrocentos"; ao lado, uma pilha de sacos de cimento empilhando até "350 KG". Em "nove metros por segundo" um velocímetro gira até 33 km/h. Impacto: `zap` na batida do soco, tremida leve.
- **elite** — painel 2: medidor sobe acima da barra anterior até 4.800 N ("meia tonelada" = ícone de carro pequeno na balança). Em "toda força volta", setas iguais e opostas (vermelha saindo do punho, azul voltando pro braço); a mão do Remo pisca vermelho. Em "o inimigo voando?", mapa da cidade visto de cima com um arco de 1 km; velocímetro do inimigo pede 100 M/S ao lado da barra da mão (9 M/S), que fica mais de 10 vezes menor (`fail`). Em "quebraria primeiro o seu braço", braço com rachadura desenhada (`fail`).
- **camarão** — painel 3: recife; camarão dobra a garra, trava (pausa 4 quadros, "clique") e dispara em "vinte e três metros por segundo" com bolha de cavitação branca. Comparativo em barras: MÃO 9 M/S x GARRA 23 M/S. Em "mesmo mineral dos seus ossos", zoom no martelo com camadas (casca dura clara, miolo listrado = amortecedor), dente e osso pequenos ao lado. Em "Bate, bate", 3 marteladas rápidas numa concha: `bounce` x2, `shatter` na concha (não no martelo).
- **placar** (~5 s) — sem lista de itens: carimbo do veredito com `stamp` 'big' e o Watt reagindo. Título: `CAMPEÃO:` / `UM CAMARÃO`.
- **loop** — Remo soca a parede de tijolo; a parede nem mexe, mão vira estrela de dor (`fail`). Em "mão enfaixada", corte pra mão enfaixada com fita gigante e cara de orgulho; em "camarão de guarda-costas", ele carrega um aquário debaixo do braço e o camarão dá uma martelada no vidro (`catch`). Na pergunta, Remo e camarão encaram a câmera lado a lado. Último quadro igual ao primeiro do gancho (loop), sem quadro preto nem clarão.

**Títulos de tela (LAB)**
- boxe: `3.427 NEWTONS` · `~350 KG` / `NUM INSTANTE` · `MÃO A 9 M/S` · `33 KM/H`
- elite: `4.800 NEWTONS` · `MEIA TONELADA` · `VOAR 1 KM:` / `100 M/S` · `TODA FORÇA` / `VOLTA`
- camarão: `GARRA 23 M/S` · `MAIS QUE O` / `DOBRO DA MÃO` · `MINERAL DO` / `SEU OSSO` · `NÃO QUEBRA`

**Selos de capítulo:** `1 BOXE` · `2 ELITE` · `3 CAMARÃO` · `PLACAR`

**Placar:** só o veredito IMPOSSÍVEL (sem itens; ~5 s).

## FONTES

- Soco olímpico: média 3.427 N; mão a 9,14 m/s (7 boxeadores olímpicos, boneco Hybrid III): [https://pubmed.ncbi.nlm.nih.gov/16183766/](https://pubmed.ncbi.nlm.nih.gov/16183766/)
- Boxeadores de elite: até 4.800 N (citado no mesmo estudo): [https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037](https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037)
- Camarão: garra a até 23 m/s (Patek, Korff e Caldwell 2004): [https://www.sciencedaily.com/releases/2004/04/040421233921.htm](https://www.sciencedaily.com/releases/2004/04/040421233921.htm)
- Camarão: golpe de mais de 1.000 N: [https://www.nationalgeographic.com/science/article/the-mantis-shrimp-has-the-worlds-fastest-punch](https://www.nationalgeographic.com/science/article/the-mantis-shrimp-has-the-worlds-fastest-punch)
- Martelo do camarão: face de hidroxiapatita (mineral de ossos e dentes) e laterais que amortecem (Weaver et al., Science 2012): [https://physicsworld.com/a/secret-of-super-power-shrimp-revealed](https://physicsworld.com/a/secret-of-super-power-shrimp-revealed)
- Conta: 3.427 N ÷ 9,81 = 349 kgf (~350 kg); 4.800 N ÷ 9,81 = 489 kgf (~meia tonelada); 9,14 m/s × 3,6 = 32,9 km/h (~33); 23 ÷ 9,14 = 2,5 (mais que o dobro) (conta, sem link)
- Conta (padrão v2): "voar pro outro lado da cidade" = 1 km. Alcance máximo de um arremesso, sem resistência do ar, a 45°: d = v² ÷ g → v = √(9,8 × 1.000) ≈ 99 m/s ("uns cem metros por segundo"; com o ar, seria preciso ainda mais); 99 ÷ 9,14 ≈ 10,8 ("mais de dez vezes a mão do boxeador") (conta, sem link)
- "Toda força volta": terceira lei de Newton (ação e reação), física básica (conta, sem link)

**Números tirados por falta de fonte:** "Acelerações de 10 mil g" (só fonte secundária; o estudo original dá 6.300 a 8.000 g) e "um soco que derruba prédio precisaria de milhões de vezes mais energia" (sem conta confiável): ficaram fora.
