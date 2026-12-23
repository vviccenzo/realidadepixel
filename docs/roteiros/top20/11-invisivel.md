# 11. Ficar invisível

- **Título do vídeo:** Dá pra ficar invisível e ainda enxergar?
- **Inspiração (não citar no vídeo):** heróis invisíveis dos quadrinhos e a capa de invisibilidade de uma saga de bruxos.
- **Ficha no estoque:** nº 29
- **Duração estimada:** ~100 s (voz edge-tts a +15%)
- **Veredito:** impossível (para uma pessoa que quer enxergar)

## ROTEIRO

```
# gancho
E se você ficasse invisível? Passar pelos outros sem ninguém ver... Parece o poder perfeito. Mas tem uma pegadinha: quem fica invisível fica cego. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# olho
Primeiro, o olho. Ficar invisível é deixar a luz passar direto pelo corpo. Só que, pra enxergar, o fundo do olho precisa segurar a luz: cada célula da retina absorve um pouquinho dela e avisa o cérebro. Se a luz atravessa... a retina não recebe nada. A pessoa invisível fica cega.

# capa
E a capa que esconde? Em dois mil e seis, cientistas fizeram uma: anéis de cobre, com doze centímetros, desviando micro-ondas em volta de um cilindro. Só que numa faixa só de onda, e no plano. Pra esconder gente, teria que desviar todas as cores, de todos os lados... e aí nenhuma luz chegaria no olho.

# ra
E num bicho? A rã de vidro chega perto. Quando dorme, ela esconde quase noventa por cento do sangue vermelho dentro do fígado, que é espelhado. Assim, fica até três vezes mais transparente. Mas o fígado brilhante continua lá. Transparente, sim... invisível, não.

# precisaria
Então, o que precisaria pra dar certo? Um corpo todo transparente, menos a retina, que teria que continuar escura pra pegar a luz. Ou seja: sobrariam dois pontinhos escuros flutuando no ar.

# placar
Nota do Uót: impossível. Pra enxergar, seu olho precisa aparecer.

# loop
E o Remo? Ficou invisível... e saiu andando cego, direto num poste. A não ser que... ele deixe só os olhos aparecendo. Ele enxerga... e a rua inteira vê dois olhos passeando sozinhos. E você: preferia ser invisível ou enxergar?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: gancho entrega a pegadinha de cara ("quem fica invisível fica cego"), em vez de só prometer; cenas `ra` e `precisaria` enxugadas; placar encurtado.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** "E no humano?" vazio cortado do capítulo do olho; "até 3 vezes" mais transparente (o máximo da fonte); placar de ~5 s; o loop paga o "a não ser que": só os olhos do Remo aparecem e a rua vê dois olhos passeando, mais pergunta para os comentários. Gancho com "nossa cobaia" e o Uót.

**Contagem de palavras (v2):** 269 (gancho:37, olho:51, capa:56, ra:43, precisaria:32, placar:10, loop:40)

## DESIGN

**Paleta geral:** azuis frios de laboratório + transparências feitas com pontilhado (o "invisível" é o Remo desenhado só com contorno pontilhado claro, 1 px, e o fundo aparecendo através).

| Capítulo | Acento (hex) | Cenário |
|---|---|---|
| gancho | `#7FE3FF` (ciano vidro) | rua da cidade à noite, poste aceso, vitrine |
| 1 OLHO | `#FF5A5A` (vermelho retina) | laboratório escuro, painel de anatomia do olho |
| 2 CAPA | `#FFB347` (cobre) | bancada de laboratório com antena de micro-ondas |
| 3 RÃ | `#7CFF8A` (verde folha) | floresta úmida à noite, folha grande vista de baixo |
| 4 PRECISA | `#7FE3FF` | mesma rua do gancho, de noite |
| placar | `#FFD34D` (amarelo Watt) | laboratório padrão do placar |
| loop | `#7FE3FF` | mesma rua do gancho |

**Visual original do poder:** o Remo usa um macacão cinza-claro com faixas diagonais ciano e luvas brancas (nada de capa de tecido, nada de óculos escuros, nada de ataduras). Quando fica invisível, o corpo vira um "fantasma de pontilhado": só o contorno em `#7FE3FF` a 1 px, que pisca 2 vezes e some de baixo pra cima. A capa da cena 2 NÃO é tecido: é um anel de placas de cobre em pé (como uma coroa de circuito impresso), cor cobre com trilhas verdes, totalmente diferente de capa mágica. A rã é original: corpo verde-limão translúcido (pontilhado), olhos dourados grandes, fígado prata brilhante no meio da barriga.

### Cena a cena

**gancho** — Remo anda na calçada, as pessoas (silhuetas simples) passam. Em "invisível" o corpo dele some em varredura vertical (som: *holo*). Em "entrar em qualquer lugar" a porta de uma loja abre sozinha (*whoosh*). Em "pegadinha" tudo congela e aparece um ponto de interrogação grande (*stamp*). Em "nossa cobaia" ele reaparece de leve e acena; em "o Uót" o Watt pisca no canto.
- Selo: nenhum (gancho).

**olho** — Selo `1 OLHO`. Painel 1: corte de um olho grande (esfera branca, íris, cristalino, retina vermelha no fundo). Raio de luz amarelo entra pela pupila: em "segurar a luz" o raio para na retina e as células (bastõezinhos) acendem uma a uma em cascata, mandando faíscas pro "cérebro" (*scan*). Em "Se a luz atravessa" o olho vira pontilhado transparente e o raio passa direto, saindo pelo outro lado (*whoosh*). Em "fica cega" a tela escurece em vinheta e o Remo invisível bate a mão no ar (*fail*).
- LAB: `RETINA / SEGURA A LUZ` · `LUZ ATRAVESSA / = CEGO`
- Impacto: escurecida de vinheta + tremida leve em "cega".

**capa** — Selo `2 CAPA`. Bancada: cilindro de cobre no centro, anéis concêntricos de placas em volta. Ondas de micro-ondas (linhas senoidais laranja) vêm da esquerda; em "desviando" as linhas contornam o anel e se fecham do outro lado (animação das linhas curvando, 1 s). Régua aparece embaixo marcando 12 CM em "doze centímetros". Em "faixa só de onda" aparece um arco-íris de 7 cores; só a faixa laranja desvia, as outras batem no anel e espalham (*shatter*). Em "nenhuma luz chegaria no olho" um olho pequeno ao lado do cilindro fica escuro (*fail*).
- LAB: `2006 / CAPA DE COBRE` · `12 CENTÍMETROS` · `SÓ MICRO-ONDAS`
- Impacto: as cores batendo e espalhando.

**rã** — Selo `3 RÃ`. Folha vista por baixo, rã translúcida dormindo. Contador de hemácias (bolinhas vermelhas) correndo pelas patas; em "esconde" as bolinhas escorrem para o fígado prata em 1,5 s, com contador `90%` subindo (*gulp*). Medidor de transparência sobe de 1X até 3X (*bounce*). Em "o fígado brilhante continua lá" o fígado dá um brilho (*holo*).
- LAB: `90% DO SANGUE / NO FÍGADO` · `TRANSPARÊNCIA / ATÉ 3 VEZES`
- Impacto: brilho do fígado.

**precisaria** — Selo `4 PRECISA`. O Remo invisível de frente; tudo em pontilhado, só os dois pontinhos das retinas ficam pretos e sólidos. Em "dois pontinhos escuros" zoom nos dois pontos flutuando (*holo*).
- LAB: `SÓ A RETINA / FICA ESCURA` · `2 PONTINHOS / NO AR`
- Impacto: zoom seco nos dois pontos.

**placar** — ~5 s, sem lista de itens (o placar não repete os capítulos). Em "Nota do Uót" o Watt fica sério e cai o carimbo `IMPOSSÍVEL` (*stamp*, 'big').

**loop** — Rua do gancho, Remo invisível (contorno pontilhado) anda de braços esticados, bate no poste (*step* + *bounce*), o poste balança; uma silhueta passa e não vê nada. Em "A não ser que..." só os dois olhos do Remo ficam sólidos (o resto segue pontilhado); ele desvia do poste e segue; as silhuetas da rua param, apontam e se assustam com os dois olhos passeando sozinhos (*squeak*). Último quadro: a mesma calçada do primeiro quadro do gancho (loop).

## FONTES
- Retina: as células fotorreceptoras absorvem a luz (o fóton) para iniciar a visão — [Webvision, NCBI Bookshelf NBK52768](https://www.ncbi.nlm.nih.gov/books/NBK52768/)
- Capa de 2006 (Schurig et al., Science 314:977): anéis de metamaterial de cobre, 12 cm, micro-ondas, faixa estreita, 2D — [Duke Today](https://today.duke.edu/2006/10/cloakdemo.html); [resumo Science/ADS](https://ui.adsabs.harvard.edu/abs/10.1126/science.1133628/abstract)
- Rã de vidro: ~89% das hemácias no fígado durante o descanso, transparência 2 a 3 vezes maior; fígado com cristais refletores (Taboada et al., Science 2022) — [Duke Pratt](https://pratt.duke.edu/news/glassfrogs-hide-red-blood-cells-their-liver-become-transparent/); [AMNH](https://amnh.org/about/press-center/glassfrogs-transparency)
- "Invisível fica cego": raciocínio a partir do fato da retina (não é número).
