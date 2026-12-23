# 20. Viver sem cabeça

- **Inspiração (não citar no vídeo como personagem de obra):** a mula sem cabeça do folclore brasileiro. É lenda popular de domínio público, sem franquia; o roteiro fala só em "a lenda da mula", sem contar a história original da lenda.
- **Título genérico:** "Dá pra viver sem cabeça?".
- **Duração estimada:** ~100 s (267 palavras, voz a +15%).
- **Pergunta de virada:** "E tem bicho que vai mais longe?" (a frase seguinte é sobre a barata, um bicho; o "na vida real" saiu porque o galo já é real). Sem "E no humano?": o tema é um bicho.
- **Por que é/não é possível e o que precisaria:** o galo viveu porque sobrou o tronco cerebral (respiração e coração) e alguém o alimentava; a barata vive semanas porque respira pelo corpo e tem nervos em cada parte. Fogo, nenhum bicho solta. Pra mula existir, teria que manter a base do cérebro e ter alguém cuidando dela todo dia.

## ROTEIRO

```
# gancho
E se um bicho vivesse sem cabeça? Como a mula da lenda, que galopa à noite sem cabeça e com fogo no lugar dela. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# galo
Em mil novecentos e quarenta e cinco, um fazendeiro cortou a cabeça de um galo pro jantar... e o galo não morreu. Ele viveu mais dezoito meses, viajou o país como atração e foi parar no livro dos recordes.

# como
Mas como? O machado passou longe da veia grossa do pescoço e deixou quase todo o tronco cerebral, a base do cérebro. É ela que manda respirar e bater o coração. O galo comia por um conta-gotas, direto na garganta. Ele até engordou: de um quilo pra mais de três e meio.

# barata
E tem bicho que vai mais longe? Tem: a barata. Sem cabeça, ela vive semanas. Respira por furinhos no corpo todo, o corte fecha sozinho... e cada parte do corpo tem seus próprios nervos. No fim, ela morre de fome.

# fogo
E o fogo no pescoço? Nenhum bicho solta fogo. E viver sem cabeça tem preço: o galo dependia de alguém pra comer... e morreu engasgado. Pra mula da lenda viver, ela teria que manter a base do cérebro... e ter alguém cuidando dela todo dia.

# placar
Nota do Uót: em parte. A mula é lenda, mas o galo foi real.

# loop
E o Remo? Perdeu a cabeça... de raiva, só isso. E soltou fumaça pelas orelhas. A não ser que... o Uót cuide dele, igual ao galo: água no conta-gotas, e a fumaça apaga. E você: qual lenda a gente testa?
```

> **Revisão padrão v2 (18/12/2026):** Galo sem o "Estados Unidos" e barata enxuta; "E na vida real, tem bicho..." virou "E tem bicho que vai mais longe?" (o galo já era real); placar de ~5 s; loop paga o "a não ser que" (o Uót cuida do Remo com conta-gotas, como no galo, e a fumaça apaga) e termina com pergunta. Gancho com "nossa cobaia" e o Uót.

**Contagem de palavras (v2):** 267 (gancho:37, galo:39, como:52, barata:40, fogo:45, placar:14, loop:40)

## DESIGN

### Paleta e acentos
| Cena | Cenário | Acento |
|---|---|---|
| gancho | campo do interior à noite, lua cheia, cerca de madeira e porteira | `#FF7B25` (fogo laranja) |
| 1 galo | fazenda dos anos 1940 em tons sépia, celeiro e cepo de madeira | `#E9C46A` (palha) |
| 2 como | corte anatômico estilizado sobre fundo azul-escuro de "raio X" | `#4CC9F0` (ciano) |
| 3 barata | cozinha vista de baixo, piso xadrez gigante | `#8AB17D` (verde-oliva) |
| 4 fogo | quarto de hotel simples à noite, abajur | `#FF7B25` |
| placar/loop | sala do Watt / sala do Remo | `#FF7B25` |

### Visual original da mula (gancho)
- Mula **marrom-acinzentada com crina curta cor de cobre**, ferraduras prateadas soltando faísca no chão; no lugar da cabeça, chama **laranja e amarela com miolo branco** que tremula a cada 2 quadros. Sem cabeça cortada à mostra, sem sangue (pescoço some dentro da chama).
- Nada de figura humana na história original, nada de criança. Remo aparece só como cobaia: de lanterna na mão, atrás da porteira, assustado.
- **Galo (cenas 1 e 2):** galo de penas brancas com cauda preta, **sem cabeça mostrada de forma gráfica**: o pescoço termina num toco arredondado com curativo branco (tom de humor, não de terror). Conta-gotas de vidro com bulbo vermelho.
- **Barata:** estilizada, marrom-caramelo, "fofa" (olhos não existem, ela já está sem cabeça; desenhar um curativo no lugar).

### Cenas
**gancho:** a mula atravessa o campo galopando da direita pra esquerda (ciclo de galope em 6 quadros), faíscas nas ferraduras (**step** a cada pisada). Em "fogo no lugar dela", a chama cresce (**whoosh**). Remo atrás da porteira treme. Selo `SEM CABEÇA` (10 caracteres) com **stamp** em "dá a nota".

**1 galo:** cena sépia com moldura de foto antiga. O galo anda pelo terreiro sem cabeça em "não morreu" (**squeak** cômico). Calendário vira 18 folhas rápido em "dezoito meses" (**toss**). Mapa dos Estados Unidos com pontinhos acendendo em "viajou o país"; troféu/livro grosso com selo em "livro dos recordes" (**stamp**).
- Títulos: `1945: GALO / SEM CABEÇA` / `VIVEU MAIS / 18 MESES` / `VIROU RECORDE`.

**2 como:** corte estilizado do pescoço: linha tracejada do machado passa, a veia grossa (azul) fica intacta e acende em "passou longe da veia". Tronco cerebral destacado em ciano pulsando em "a base do cérebro"; ícones de pulmão e coração batendo ligados por linhas em "respirar e bater o coração". Conta-gotas pinga na garganta em "conta-gotas" (**gulp**). Balança: "1 KG" sobe para "3,5 KG" em "engordou" (**bounce**).
- Títulos: `SOBROU A BASE / DO CÉREBRO` / `ELA MANDA / RESPIRAR` / `COMIA POR / CONTA-GOTAS` / `DE 1 KG PRA / 3,5 KG`.

**3 barata:** barata sem cabeça andando pelo piso (ciclo de 6 patas). Calendário com "SEMANAS" (**toss**). Em "furinhos no corpo todo", pontinhos nas laterais do corpo puxam ar (setas animadas entrando). Em "fecha o corte", curativo aparece (**seal**). Em "seus próprios nervos", 3 bolinhas de nervo acendem em sequência nos segmentos (**scan**).
- Títulos: `BARATA SEM / CABEÇA: SEMANAS` / `RESPIRA PELO / CORPO` / `NERVOS EM / CADA PARTE`.

**4 fogo:** volta a mula de fogo; um X vermelho cruza a chama em "nenhum bicho solta fogo" (**fail**), a chama apaga numa fumacinha. Corte para o quarto de hotel: silhueta do galo no escuro, tosse em "engasgado" (**cough**), abajur se apaga (sem mostrar morte de forma gráfica). Em "alguém cuidando dela todo dia", a mula aparece com o Remo segurando um conta-gotas gigante.
- Títulos: `FOGO? / NENHUM BICHO` / `MORREU / ENGASGADO` / `PRECISA DE / CUIDADO DIÁRIO`.

**placar:** ~5 s, sem lista de itens (o placar não repete os capítulos). Em "Nota do Uót" cai o carimbo `EM PARTE` (**stamp**, 'big') e o Watt reage.

**loop:** Remo discute com o computador travado, fica vermelho em "de raiva", sai fumaça pelas orelhas (partículas cinza subindo, **laugh** curto). Em "o Uót cuide dele" o Watt flutua até o Remo com um conta-gotas e pinga água na boca dele (**gulp**); a fumaça apaga com um chiado e o Remo sorri. Último quadro emenda com o campo do gancho.

### Selos de capítulo
`1 GALO` · `2 COMO` · `3 BARATA` · `4 FOGO`

### Placar
Só o carimbo `EM PARTE` (~5 s). Sem lista de itens.

## FONTES
- 1945, EUA: galo que viveu 18 meses sem cabeça; recorde do Guinness; alimentado com conta-gotas direto na garganta; morreu engasgado num hotel/motel no Arizona: [Guinness](https://www.guinnessworldrecords.com/news/2024/2/the-unbelievable-tale-of-the-chicken-that-lived-headless-for-over-a-year-764825.html); [Guinness, recorde](https://guinnessworldrecords.com/world-records/74471-longest-surviving-headless-chicken).
- O machado não acertou a veia jugular e deixou a maior parte do tronco cerebral; o galo viajou como atração: [Wikipedia, Mike the Headless Chicken](https://en.wikipedia.org/wiki/Mike_the_Headless_Chicken); [Snopes](https://www.snopes.com/fact-check/mike-the-headless-chicken).
- Engordou de ~2,5 libras (~1,1 kg) para quase 8 libras (~3,6 kg): [Scientific American](https://www.scientificamerican.com/blog/running-ponies/meet-miracle-mike-the-chicken-who-lived-for-18-months-without-his-head/).
- Barata sem cabeça vive semanas: respira por furos em cada segmento, circulação aberta de baixa pressão que deixa o corte coagular, gânglios nervosos em cada segmento; morre de fome ou infecção: [Scientific American](https://www.scientificamerican.com/article/fact-or-fiction-cockroach-can-live-without-head/).
- **Observação:** "o tronco cerebral controla respiração e batimento" é anatomia básica (também no Snopes). "Nenhum bicho solta fogo" já foi tratado no episódio do dragão/fogo.
