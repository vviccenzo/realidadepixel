# 06. O herói de um soco só

- **Inspiração (não citar no vídeo):** o herói de capa que vence qualquer luta com um único soco (anime de comédia e ação).
- **Veredito:** impossível
- **Duração estimada:** ~110 s (edge-tts a +15%, ~2,6 palavras por segundo, com as pausas das reticências)
- **Slug:** `soco` · fatos em `conhecimento/episodios/soco.md`

## ROTEIRO

```
# gancho
E se um único soco seu acabasse com qualquer luta? Um soco só, e o inimigo voa pro outro lado da cidade. Só que o soco mais rápido da natureza não é de nenhum lutador... é de um camarão. O Remo, nosso cobaia, vai testar.

# boxe
Na ficção, um soco derruba um monstro. E no humano? Pesquisadores puseram boxeadores olímpicos pra socar um boneco cheio de sensores. A média foi de três mil e quatrocentos newtons... como levar trezentos e cinquenta quilos num instante. E a mão chegou a nove metros por segundo... uns trinta e três quilômetros por hora.

# elite
E os melhores do mundo? Chegaram a quatro mil e oitocentos newtons... quase meia tonelada. Mas tem um problema: toda força volta. O que acerta o outro... acerta também a sua mão. Por isso boxeador usa faixa e luva. Um soco capaz de derrubar prédio... quebraria primeiro o seu braço.

# camarao
E o soco mais rápido da natureza? É de um camarão de poucos centímetros. A garra dele sai a vinte e três metros por segundo, mais que o dobro da mão do boxeador. O segredo: o martelo dele tem uma casca do mesmo mineral dos seus ossos e dentes, com amortecedor por dentro. Bate, bate... e não quebra.

# placar
Placar do Watt: soco de meia tonelada, só com anos de treino. Derrubar com um golpe, só às vezes. Soco que destrói prédio, não. Veredito: impossível... e o soco mais rápido ainda é de um camarão.

# loop
E o Remo? Deu o soco definitivo na parede... e a parede venceu. Agora ele luta de mão enfaixada. A não ser que...
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: correção: o camarão não tem o soco mais forte (1.000 N é menos que os 3.400 N do boxeador), tem o mais rápido; saiu o "mais de mil newtons"; gancho antecipa o camarão; placar encurtado.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


**Contagem de palavras:** 272 (contagem automática da versão revisada).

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
- **gancho** — Remo fantasiado, de costas pro robô; na palavra "soco só" o braço sai com mola (antecipação 3 quadros, estiramento, recuo). Robô voa em arco até sumir atrás dos prédios; brilho estrela no céu. Impacto: flash branco 2 quadros + tremida forte + `whoosh` > `shatter` (vidro de janela). Em "vai testar", carimbo do laboratório: `stamp`.
- **boxe** — painel 1: boneco com sensores; boxeador (silhueta genérica, luva azul) soca em loop. Medidor de barra sobe até 3.427 N em "três mil e quatrocentos"; ao lado, uma pilha de sacos de cimento empilhando até "350 KG". Em "nove metros por segundo" um velocímetro gira até 33 km/h. Impacto: `zap` na batida do soco, tremida leve.
- **elite** — painel 2: medidor sobe acima da barra anterior até 4.800 N ("meia tonelada" = ícone de carro pequeno na balança). Em "toda força volta", setas iguais e opostas (vermelha saindo do punho, azul voltando pro braço); a mão do Remo pisca vermelho. Em "faixa e luva", faixa se enrola na mão (`catch`). Final: prédio de cartolina e um braço com rachadura desenhada: `fail`.
- **camarão** — painel 3: recife; camarão dobra a garra, trava (pausa 4 quadros, "clique") e dispara em "vinte e três metros por segundo" com bolha de cavitação branca. Comparativo em barras: MÃO 9 M/S x GARRA 23 M/S. Em "mesmo mineral dos seus ossos", zoom no martelo com camadas (casca dura clara, miolo listrado = amortecedor), dente e osso pequenos ao lado. Em "Bate, bate", 3 marteladas rápidas numa concha: `bounce` x2, `shatter` na concha (não no martelo).
- **placar** — Watt no laboratório com prancheta; itens entram um a um com `scan`, carimbo do veredito `stamp`.
- **loop** — Remo soca a parede de tijolo; a parede nem mexe, mão vira estrela de dor (`fail`), corte pra mão enfaixada com fita gigante e cara de orgulho. "A não ser que..." = Remo olha pro camarão num aquário em cima da mesa (`holo` suave).

**Títulos de tela (LAB)**
- boxe: `3.427 NEWTONS` · `~350 KG` / `NUM INSTANTE` · `MÃO A 9 M/S` · `33 KM/H`
- elite: `4.800 NEWTONS` · `MEIA TONELADA` · `TODA FORÇA` / `VOLTA` · `FAIXA E LUVA`
- camarão: `GARRA 23 M/S` · `MAIS DE 1.000` / `NEWTONS` · `MINERAL DO` / `SEU OSSO` · `NÃO QUEBRA`

**Selos de capítulo:** `1 BOXE` · `2 ELITE` · `3 CAMARÃO` · `PLACAR`

**Placar (ícones)**
- SOCO DE MEIA TONELADA — meio (só com treino)
- UM GOLPE DERRUBA — meio (só às vezes)
- SOCO QUE DESTRÓI PRÉDIO — x
- Veredito: IMPOSSÍVEL

## FONTES

- Soco olímpico: média 3.427 N; mão a 9,14 m/s (7 boxeadores olímpicos, boneco Hybrid III): [https://pubmed.ncbi.nlm.nih.gov/16183766/](https://pubmed.ncbi.nlm.nih.gov/16183766/)
- Boxeadores de elite: até 4.800 N (citado no mesmo estudo): [https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037](https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037)
- Camarão: garra a até 23 m/s (Patek, Korff e Caldwell 2004): [https://www.sciencedaily.com/releases/2004/04/040421233921.htm](https://www.sciencedaily.com/releases/2004/04/040421233921.htm)
- Camarão: golpe de mais de 1.000 N: [https://www.nationalgeographic.com/science/article/the-mantis-shrimp-has-the-worlds-fastest-punch](https://www.nationalgeographic.com/science/article/the-mantis-shrimp-has-the-worlds-fastest-punch)
- Martelo do camarão: face de hidroxiapatita (mineral de ossos e dentes) e laterais que amortecem (Weaver et al., Science 2012): [https://physicsworld.com/a/secret-of-super-power-shrimp-revealed](https://physicsworld.com/a/secret-of-super-power-shrimp-revealed)
- Conta: 3.427 N ÷ 9,81 = 349 kgf (~350 kg); 4.800 N ÷ 9,81 = 489 kgf (~meia tonelada); 9,14 m/s × 3,6 = 32,9 km/h (~33); 23 ÷ 9,14 = 2,5 (mais que o dobro) (conta, sem link)
- "Toda força volta": terceira lei de Newton (ação e reação), física básica (conta, sem link)

**Números tirados por falta de fonte:** "Acelerações de 10 mil g" (só fonte secundária; o estudo original dá 6.300 a 8.000 g) e "um soco que derruba prédio precisaria de milhões de vezes mais energia" (sem conta confiável): ficaram fora.
