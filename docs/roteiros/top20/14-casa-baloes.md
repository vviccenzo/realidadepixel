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
