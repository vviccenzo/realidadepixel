# 13. O planeta onde 1 hora vale 7 anos

- **Título do vídeo:** Dá pro tempo passar mais devagar?
- **Inspiração (não citar no vídeo):** o filme do planeta das ondas gigantes perto de um buraco negro.
- **Ficha no estoque:** nº 118
- **Duração estimada:** ~100 s (voz edge-tts a +15%)
- **Veredito:** em parte

## ROTEIRO

```
# gancho
E se existisse um planeta onde uma hora vale sete anos? Você desce, passa a tarde lá... e quando volta, todo mundo envelheceu. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# gps
E na vida real? Já acontece no seu celular. Os relógios dos satélites de GPS andam trinta e oito milionésimos de segundo por dia mais rápido que os daqui de baixo. Parece nada... mas, sem correção, o mapa erraria uns dez quilômetros por dia.

# gravidade
Por quê? A velocidade do satélite atrasa o relógio em sete milionésimos. Mas lá em cima a gravidade é mais fraca... e isso adianta quarenta e cinco. Quarenta e cinco menos sete: os trinta e oito. Ou seja: quanto mais forte a gravidade, mais devagar o tempo passa.

# cabeca
E aqui embaixo? Em dois mil e dez, cientistas puseram dois relógios atômicos com só trinta e três centímetros de diferença de altura. O de cima andou mais rápido. Sua cabeça envelhece mais rápido que seus pés... uns noventa bilionésimos de segundo numa vida inteira.

# buraco
E uma hora valendo sete anos? Sete anos têm umas sessenta mil horas. Então o tempo lá teria que andar sessenta mil vezes mais devagar. Só colado num buraco negro gigante, girando quase no limite máximo: falta uma parte em cem trilhões.

# placar
Nota do Uót: em parte. O tempo estica, mas aqui é bem pouquinho.

# loop
E o Remo? Passou uma hora no planeta... e voltou com sete anos de boleto atrasado. A não ser que... leve a família junto. Aí ninguém envelhece mais que ninguém... só cresce a pilha de boletos. E você: levaria quem?
```

> **Revisão padrão v2 (18/12/2026):** O "60 mil vezes" agora sai de conta dita no vídeo (7 anos ≈ 61 mil horas); a conta 45 − 7 = 38 foi para a narração; cortados "bairro errado" e a pergunta repetida do gancho; placar de ~5 s; loop paga o "a não ser que" (a família vai junto: ninguém envelhece, só os boletos) e termina com pergunta. Gancho com "nossa cobaia" e o Uót.

**Contagem de palavras (v2):** 268 (gancho:36, gps:44, gravidade:48, cabeca:45, buraco:42, placar:13, loop:40)

## DESIGN

**Paleta geral:** espaço profundo (azul-marinho `#0B1030` a preto), com acentos dourados de disco de acreção. O buraco negro é original: disco achatado em tons **magenta e laranja** com anel fino, inclinado de lado, sem o "halo dobrado" famoso; planeta é um mundo de dunas cor de areia (não oceano com ondas gigantes).

| Capítulo | Acento (hex) | Cenário |
|---|---|---|
| gancho | `#FF7A3D` (laranja disco) | órbita de um planeta de dunas, buraco negro no céu |
| 1 GPS | `#4DFFB8` (verde satélite) | Terra vista do espaço, satélite girando |
| 2 EFEITOS | `#A07CFF` (roxo) | lab com "lençol" de gravidade (grade deformada) |
| 3 CABEÇA | `#FFD34D` (dourado relógio) | laboratório com dois relógios em prateleiras |
| 4 BURACO | `#FF4FB0` (magenta) | espaço, buraco negro original e planeta pequeno |
| placar | `#FFD34D` | lab do placar |
| loop | `#FF7A3D` | sala da casa do Remo com caixa de correio |

**Visual original:** o Remo de astronauta com traje branco-creme, capacete redondo com viseira âmbar, faixa laranja no braço (sem logos, sem bandeiras). Nave original: cápsula oval com 2 asinhas curtas, não um anel giratório.

### Cena a cena

**gancho** — Nave pousa no planeta de dunas (*whoosh*). Relógio de pulso do Remo marca 1 H; ao fundo, um calendário gigante na Terra (inset) folheia 7 anos em 2 s (*whoosh* contínuo). Em "todo mundo envelheceu" inset mostra um vaso de planta virando árvore. Em "O Remo" ele dá tchau pela viseira.

**gps** — Selo `1 GPS`. Satélite orbita a Terra; relógio do satélite e relógio de um celular lado a lado; o do satélite adianta (ponteiro de microssegundos). Em "trinta e oito milionésimos" número aparece (*stamp*). Em "dez quilômetros por dia" mapa do celular com alfinete escorregando para longe, linha tracejada esticando (*squeak*).
- LAB: `+38 MILIONÉSIMOS / POR DIA` · `SEM CORREÇÃO: / 10 KM POR DIA`
- Impacto: alfinete despencando.

**gravidade** — Selo `2 EFEITOS`. Balança de dois pratos com setas: "VELOCIDADE −7" (seta para baixo, azul) e "GRAVIDADE FRACA +45" (seta para cima, verde). Em "adianta quarenta e cinco" o prato pende (*bounce*). Depois grade deformada (lençol) com uma bola pesada: relógios perto do buraco giram devagar, longe giram rápido (*holo*).
- LAB: `VELOCIDADE: −7` · `GRAVIDADE: +45` · `45 − 7 = 38`
- Impacto: grade afundando.

**cabeca** — Selo `3 CABEÇA`. Dois relógios atômicos (caixas metálicas com luz azul), um 33 cm acima (régua). Em "O de cima andou mais rápido" o de cima pisca mais rápido. O Remo de pé ao lado: setinha na cabeça (rápido) e nos pés (devagar) (*scan*). Em "noventa bilionésimos" aparece o número e o Remo dá de ombros (*laugh*).
- LAB: `33 CENTÍMETROS` · `CABEÇA ENVELHECE / MAIS RÁPIDO` · `90 BILIONÉSIMOS / NUMA VIDA`
- Impacto: flash leve no relógio de cima.

**buraco** — Selo `4 BURACO`. Buraco negro original gira (disco magenta e laranja animado); planeta minúsculo em órbita muito perto. Em "sessenta mil vezes" contador `X60.000`. Em "gira quase no limite" um velocímetro chega ao vermelho e fica tremendo no talo (*zap*). Em "uma parte em cem trilhões" o ponteiro mostra a fresta mínima com lupa (*scan*).
- LAB: `1 HORA = 7 ANOS` · `~60 MIL VEZES / MAIS LENTO` · `1 PARTE EM / 100 TRILHÕES`
- Impacto: tremida + zoom no velocímetro.

**placar** — ~5 s, sem lista de itens (o placar não repete os capítulos). Em "Nota do Uót" cai o carimbo `EM PARTE` (*stamp*, 'big') e o Watt reage.

**loop** — Remo chega em casa com o capacete na mão, abre a caixa de correio e cai uma avalanche de envelopes (*avalanche*); um envelope gigante "7 ANOS" na frente. Em "leve a família junto" corte para a nave: o Remo desce no planeta com a família (3 silhuetas); na volta, ninguém mudou de cara e a pilha de envelopes cresce até o teto (*avalanche*). Último quadro emenda com a nave do gancho.

## FONTES
- GPS: relógios dos satélites ganham ~38 µs/dia; velocidade −7 µs, gravidade +45 µs; sem correção, erro de ~10 km por dia — [Ohio State (Pogge)](https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps); [Smithsonian, Time and Navigation](https://timeandnavigation.si.edu/multimedia-asset/albert-einstein)
- NIST 2010: relógios com 33 cm de diferença de altura; ~90 bilionésimos de segundo em ~80 anos — [NIST](https://www.nist.gov/news-events/news/2010/09/nist-pair-aluminum-atomic-clocks-reveal-einsteins-relativity-personal); [Physics World](https://physicsworld.com/?p=21414)
- 1 hora = 7 anos exige buraco negro girando "menos que o máximo por cerca de uma parte em 100 trilhões" (Kip Thorne) — [Space.com, trecho do livro de Thorne](https://space.com/28077-science-of-interstellar-book-excerpt.html)
- Conta: 7 anos × 8.766 h/ano ≈ 61.000 vezes ("umas sessenta mil vezes").
- Não usado: "11 km por dia" (troquei pelo "uns 10 km" da Ohio State, que tem fonte).
