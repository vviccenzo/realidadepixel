# 09. Encolher até o tamanho de uma formiga

- **Inspiração (não citar no vídeo):** o herói que encolhe com um traje (e a pílula de encolher de um seriado mexicano).
- **Veredito:** impossível
- **Duração estimada:** ~102 s (edge-tts a +15%, ~2,6 palavras por segundo, com as pausas das reticências)
- **Slug:** `encolher` · fatos em `conhecimento/episodios/encolher.md`

## ROTEIRO

```
# gancho
E se você encolhesse até o tamanho de uma formiga? Meio centímetro, passando por baixo da porta... Só que encolher cobra caro: no peso, no cérebro e no calor. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# massa
De um metro e setenta e cinco pra meio centímetro, o Remo fica trezentas e cinquenta vezes menor... e o volume, quarenta e três milhões de vezes. Com os mesmos setenta quilos, ele seria quase dois milhões de vezes mais denso que o metal mais denso.

# atomos
E se o peso encolher junto? Aí o problema é o cérebro: átomo não encolhe. Pra caber, o Remo teria que perder quase todos os átomos, inclusive os do cérebro. Sobraria um Remo de um vírgula seis miligrama. Um grão de areia... tentando pensar.

# formiga
Pequeno tem vantagem: quanto menor, mais forte pro tamanho. O pescoço de uma formiga aguenta cinco mil vezes o peso dela. O Remo encolhido ficaria trezentas e cinquenta vezes mais forte pro tamanho... só que um torrão de açúcar pesa mais de mil vezes ele. O torrão nem mexe.

# frio
E tem o frio. O menor mamífero do mundo, um musaranho de um grama e oito, tem o coração batendo até mil e quinhentas vezes por minuto pra se manter quente. O Remo-formiga seria mil vezes mais leve... e esfriaria ainda mais rápido.

# placar
Nota do Uót: impossível. Átomo não encolhe, e cérebro não cabe.

# loop
E o Remo? Encolheu, sentou no açucareiro... e uma formiga carregou ele pro formigueiro. Achou que era farelo. Pelo menos alguém ali tinha força de formiga. E você: o que faria com meio centímetro?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: erro de conta corrigido: a densidade dá quase dois MILHÕES de vezes o ósmio, não duas mil (o volume final é 1,63 mm³, não 1,63 cm³); o Remo-formiga não levanta o torrão (o torrão pesa mais de mil vezes o Remo), então a cena `formiga` virou a quebra de expectativa e o gancho perdeu o torrão; saiu "350 vezes mais pele por grama". LAB de `massa`: `1,9 MILHÃO DE VEZES` / `MAIS DENSO QUE METAL` passa de 16 caracteres; usar `1,9 MILHÃO X` / `MAIS DENSO`.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** gancho promete os três preços que o vídeo cobra (peso, cérebro e calor), com o Uót e "nossa cobaia"; `formiga` explica por que o torrão não mexe (encolhido, o Remo fica só 350 vezes mais forte pro tamanho, e o torrão pesa mais de mil vezes ele); placar de 5 s. No loop a formiga carrega só o Remo, e o vídeo termina com pergunta.

**Contagem de palavras:** 269 (gancho:42, massa:46, atomos:44, formiga:49, frio:43, placar:11, loop:34; padrão v2, sem os nomes de cena).

## DESIGN

**Paleta e cenários**
- Base: piso de cozinha (azulejo bege `#e9d8a6` com rejunte `#bfa77a`), madeira de mesa `#9c6644`, açúcar branco `#fdfcf7`, formiga marrom-avermelhada `#7f2f1d`.
- Acento por capítulo: 1 MASSA `#adb5bd` (metal) · 2 ÁTOMOS `#7b2cbf` (roxo) · 3 FORMIGA `#e85d04` (laranja) · 4 FRIO `#48cae4` (azul-gelo) · placar `#8ecae6`.
- Cenários: gancho = cozinha vista do chão, fresta da porta gigante; massa = laboratório com balança; átomos = fundo escuro com grade de átomos; formiga = chão da cozinha perto do açucareiro; frio = folhagem à noite com termômetro; placar = laboratório; loop = mesa da cozinha e formigueiro.

**Visual do poder (original)**
- Remo "encolhido": roupa escura de sempre + cinto largo cinza com um botão redondo verde-limão `#b5e48c` no meio e duas antenas curtas de metal no capacete-tiara. **Nada** de capacete fechado com viseira, nada de traje vermelho e preto, nada de pílula. Encolher acontece apertando o botão do cinto.
- Formiga: estilizada em 3 partes, marrom-avermelhada, olhos pretos grandes, simpática; sem roupas/personagem.
- Musaranho: bolinha cinza-marrom com focinho comprido e rosado, rabo fino, coraçãozinho vermelho pulsando visível.

**Por cena**
- **gancho** — Remo aperta o botão do cinto (`zap`), encolhe em 3 pulos (mola) até virar pontinho; câmera mergulha até o nível do chão. Em "por baixo da porta", ele passa na fresta. `stamp` em "dá a nota", com o Watt pulando no canto.
- **massa** — painel 1: Remo de 1,75 m ao lado do Remo de 5 mm, com lupa; "x350" entre eles. Em "quarenta e três milhões", um cubo grande se divide em cubinhos (grade explode). Em "se os setenta quilos ficassem", o Remo-mini cai na balança e ela afunda o prato até o chão (`avalanche` grave); ao lado, uma barra de ósmio pequena com o texto "1,9 MILHÃO X".
- **átomos** — painel 2: zoom no braço do Remo até bolinhas (átomos) — elas **não** diminuem quando ele encolhe; em vez disso, bolinhas saem voando pra fora (`toss` em cascata). Em "inclusive os do cérebro", o cérebro do Remo vira um pontinho piscando. Em "um vírgula seis miligrama", balança de precisão mostra "1,6 MG"; um grão de areia ao lado.
- **formiga** — painel 3: formiga levanta uma folha; o pescoço dela brilha laranja e um medidor sobe até "5.000X". Em "quanto menor, mais forte", seção de músculo (círculo) vs. volume (cubo) diminuem em ritmos diferentes, o cubo cai mais rápido. Em "trezentas e cinquenta vezes mais forte", Remo-mini abraça um torrão de açúcar e faz força; em "o torrão nem mexe", ele escorrega e cai sentado (`fail`).
- **frio** — painel 4: noite; o musaranho aparece com o coração batendo em ritmo acelerado (quadros alternados rápidos), contador de BPM corre até 1.500. Em "mil vezes mais leve", balança: musaranho num prato, Remo-mini no outro, quase nada. Em "esfriaria ainda mais rápido", Remo-mini fica azul nas bordas e treme; ondinhas de calor saem dele (`cough` leve de frio).
- **placar** (~5 s) — sem lista de itens: carimbo do veredito com `stamp` 'big' e o Watt reagindo.
- **loop** — Remo-mini sobe no açucareiro e senta na borda; uma formiga chega, cheira (antenas mexendo) e carrega só o Remo nas costas pro formigueiro (`squeak` do Remo); o torrão fica para trás. Em "força de formiga", a formiga flexiona uma perninha, toda orgulhosa. Na pergunta, o Remo acena das costas da formiga. Último quadro igual ao primeiro do gancho (loop), sem quadro preto nem clarão.

**Títulos de tela (LAB)**
- massa: `350 VEZES` / `MENOR` · `VOLUME` / `÷ 43 MILHÕES` · `1,9 MILHÃO X` / `MAIS DENSO`
- átomos: `ÁTOMO NÃO` / `ENCOLHE` · `SOBRA 1,6 MG` · `CÉREBRO` / `QUASE NADA`
- formiga: `PESCOÇO AGUENTA` / `5.000X O PESO` · `MENOR = MAIS` / `FORTE` · `TORRÃO:` / `NEM MEXE`
- frio: `MAMÍFERO: 1,8 G` · `1.500 BATIDAS` / `POR MINUTO` · `REMO: 1.000X` / `MAIS LEVE`

**Selos de capítulo:** `1 MASSA` · `2 ÁTOMOS` · `3 FORMIGA` · `4 FRIO` · `PLACAR`

**Placar:** só o veredito IMPOSSÍVEL (sem itens; ~5 s).

## FONTES

- Pescoço de formiga aguenta até 5.000 vezes o peso dela antes de romper (Ohio State): [https://news.osu.edu/with-their-amazing-necks-ants-dont-need-high-hopes-to-do-heavy-lifting/](https://news.osu.edu/with-their-amazing-necks-ants-dont-need-high-hopes-to-do-heavy-lifting/)
- Ósmio, o elemento mais denso: 22,59 g/cm³: [https://periodic-table.rsc.org/element/76/osmium](https://periodic-table.rsc.org/element/76/osmium)
- Musaranho-etrusco, menor mamífero por massa: ~1,8 g; coração até 1.511 batidas por minuto (J Exp Biol 1996): [https://cob.silverchair.com/jeb/article-pdf/199/12/2579/3392400/jexbio_199_12_2579.pdf](https://cob.silverchair.com/jeb/article-pdf/199/12/2579/3392400/jexbio_199_12_2579.pdf)
- Massa média de 1,8 g: [https://en.wikipedia.org/wiki/Etruscan_shrew](https://en.wikipedia.org/wiki/Etruscan_shrew)
- Conta: 1,75 m ÷ 5 mm = 350; volume ÷ 350³ = 42,9 milhões (~43); 70 L ÷ 42,9 milhões = 1,63 mm³ (0,00163 cm³) → 70.000 g ÷ 0,00163 cm³ ≈ 42,9 milhões de g/cm³ ÷ 22,59 ≈ 1,9 milhão de vezes o ósmio ("quase dois milhões de vezes"; corrigido na revisão de 17/12) (conta, sem link)
- Conta: 70 kg ÷ 42,9 milhões = 1,63 mg ("um vírgula seis miligrama"); 1,8 g ÷ 1,63 mg ≈ 1.100 ("mil vezes mais leve"); pele por grama × 350 (área/volume escala com 1/tamanho) (conta, sem link)
- Conta/física: força do músculo ∝ área da seção (tamanho²), peso ∝ volume (tamanho³); encolhendo 350 vezes, a força pro próprio tamanho sobe 350 vezes ("trezentas e cinquenta vezes mais forte pro tamanho") (conta, sem link)
- Conta (padrão v2): torrão de açúcar de ~2 g (estimativa comum, sem fonte específica) ÷ 1,63 mg ≈ 1.200 ("mais de mil vezes ele"); mesmo 350 vezes mais forte pro tamanho, o Remo não levanta algo com mais de mil vezes o próprio peso (conta, sem link)

**Números tirados por falta de fonte:** "Um humano do tamanho de uma formiga esfriaria em instantes" (a confirmar na ficha) virou só a conta da pele por grama, sem tempo. Número de neurônios de formiga (~250 mil) não achei fonte direta: não usei.
