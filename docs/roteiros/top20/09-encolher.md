# 09. Encolher até o tamanho de uma formiga

- **Inspiração (não citar no vídeo):** o herói que encolhe com um traje (e a pílula de encolher de um seriado mexicano).
- **Veredito:** impossível
- **Duração estimada:** ~120 s (edge-tts a +15%, ~2,6 palavras por segundo, com as pausas das reticências)
- **Slug:** `encolher` · fatos em `conhecimento/episodios/encolher.md`

## ROTEIRO

```
# gancho
E se você encolhesse até o tamanho de uma formiga? Meio centímetro de altura, passando por baixo da porta... Só que encolher tem dois preços: o seu peso e o seu cérebro. O Remo, nosso cobaia, vai testar.

# massa
Primeiro: pra onde vai o seu peso? De um metro e setenta e cinco pra meio centímetro, o Remo fica trezentas e cinquenta vezes menor. E o volume cai quarenta e três milhões de vezes. Se os setenta quilos ficassem... o Remo seria quase dois milhões de vezes mais denso que o metal mais denso que existe.

# atomos
E se o peso encolher junto? Aí aparece outro problema: átomo não encolhe. Pra ficar desse tamanho, o Remo teria que jogar fora quase todos os átomos do corpo... inclusive os do cérebro. Sobraria um Remo de um vírgula seis miligrama. Um grão de areia... tentando pensar.

# formiga
Mas pequeno também tem vantagem. O pescoço de uma formiga aguenta até cinco mil vezes o peso dela antes de romper. Não é mágica: a força depende da grossura do músculo, e o peso, do volume. Quanto menor, mais forte pro próprio tamanho. Só que o Remo-formiga pesa quase nada... e um torrão de açúcar pesa mais de mil vezes ele. O torrão nem mexe.

# frio
E tem o frio. O menor mamífero do mundo, um musaranho de um grama e oito, precisa do coração batendo até mil e quinhentas vezes por minuto pra se manter quente. O Remo-formiga seria mil vezes mais leve que ele... e perderia calor ainda mais rápido.

# placar
Placar do Watt: encolher com o mesmo peso, não. Força de formiga, sim... mas não pro torrão. Ficar quente sendo mamífero, não. Veredito: impossível... átomo não encolhe, e o cérebro não cabe.

# loop
E o Remo? Encolheu, subiu no açucareiro... e uma formiga carregou ele pro formigueiro. Achou que era farelo. A não ser que...
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: erro de conta corrigido: a densidade dá quase dois MILHÕES de vezes o ósmio, não duas mil (o volume final é 1,63 mm³, não 1,63 cm³); o Remo-formiga não levanta o torrão (o torrão pesa mais de mil vezes o Remo), então a cena `formiga` virou a quebra de expectativa e o gancho perdeu o torrão; saiu "350 vezes mais pele por grama". LAB de `massa`: `1,9 MILHÃO DE VEZES` / `MAIS DENSO QUE METAL` passa de 16 caracteres; usar `1,9 MILHÃO X` / `MAIS DENSO`.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


**Contagem de palavras:** 314 (contagem automática da versão revisada).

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
- **gancho** — Remo aperta o botão do cinto (`zap`), encolhe em 3 pulos (mola) até virar pontinho; câmera mergulha até o nível do chão. Em "por baixo da porta", ele passa na fresta; em "torrão de açúcar", levanta um cubo de açúcar com uma mão (`bounce`). `stamp` em "vai testar".
- **massa** — painel 1: Remo de 1,75 m ao lado do Remo de 5 mm, com lupa; "x350" entre eles. Em "quarenta e três milhões", um cubo grande se divide em cubinhos (grade explode). Em "se os setenta quilos ficassem", o Remo-mini cai na balança e ela afunda o prato até o chão (`avalanche` grave); ao lado, uma barra de ósmio pequena com o texto "1.900X MAIS DENSO".
- **átomos** — painel 2: zoom no braço do Remo até bolinhas (átomos) — elas **não** diminuem quando ele encolhe; em vez disso, bolinhas saem voando pra fora (`toss` em cascata). Em "inclusive os do cérebro", o cérebro do Remo vira um pontinho piscando. Em "um vírgula seis miligrama", balança de precisão mostra "1,6 MG"; um grão de areia ao lado.
- **formiga** — painel 3: formiga levanta uma folha; o pescoço dela brilha laranja e um medidor sobe até "5.000X". Em "grossura do músculo", seção de músculo (círculo) vs. volume (cubo) diminuem em ritmos diferentes, o cubo cai mais rápido. Remo-mini levanta o açúcar: `bounce`.
- **frio** — painel 4: noite; o musaranho aparece com o coração batendo em ritmo acelerado (quadros alternados rápidos), contador de BPM corre até 1.500. Em "mil vezes mais leve", balança: musaranho num prato, Remo-mini no outro, quase nada. Em "mais pele por grama", Remo-mini fica azul nas bordas e treme; ondinhas de calor saem dele (`cough` leve de frio).
- **placar** — itens com `scan`, veredito com `stamp`.
- **loop** — Remo-mini sobe no açucareiro, senta num cubo; uma formiga chega, cheira (antenas mexendo) e carrega Remo + cubo nas costas pro formigueiro (`squeak` do Remo). "A não ser que..." = Remo, sendo carregado, olha pro botão do cinto e estica o dedo (`holo`).

**Títulos de tela (LAB)**
- massa: `350 VEZES` / `MENOR` · `VOLUME` / `÷ 43 MILHÕES` · `1.900X MAIS` / `DENSO QUE METAL`
- átomos: `ÁTOMO NÃO` / `ENCOLHE` · `SOBRA 1,6 MG` · `CÉREBRO` / `QUASE NADA`
- formiga: `PESCOÇO AGUENTA` / `5.000X O PESO` · `MENOR = MAIS` / `FORTE` · `AÇÚCAR: OK`
- frio: `MAMÍFERO: 1,8 G` · `1.500 BATIDAS` / `POR MINUTO` · `REMO: 1.000X` / `MAIS LEVE` · `350X MAIS PELE` / `POR GRAMA`

**Selos de capítulo:** `1 MASSA` · `2 ÁTOMOS` · `3 FORMIGA` · `4 FRIO` · `PLACAR`

**Placar (ícones)**
- ENCOLHER COM O MESMO PESO — x
- FORÇA DE FORMIGA — ok (se fosse pequeno de verdade)
- FICAR QUENTE SENDO MAMÍFERO — x
- Veredito: IMPOSSÍVEL

## FONTES

- Pescoço de formiga aguenta até 5.000 vezes o peso dela antes de romper (Ohio State): [https://news.osu.edu/with-their-amazing-necks-ants-dont-need-high-hopes-to-do-heavy-lifting/](https://news.osu.edu/with-their-amazing-necks-ants-dont-need-high-hopes-to-do-heavy-lifting/)
- Ósmio, o elemento mais denso: 22,59 g/cm³: [https://periodic-table.rsc.org/element/76/osmium](https://periodic-table.rsc.org/element/76/osmium)
- Musaranho-etrusco, menor mamífero por massa: ~1,8 g; coração até 1.511 batidas por minuto (J Exp Biol 1996): [https://cob.silverchair.com/jeb/article-pdf/199/12/2579/3392400/jexbio_199_12_2579.pdf](https://cob.silverchair.com/jeb/article-pdf/199/12/2579/3392400/jexbio_199_12_2579.pdf)
- Massa média de 1,8 g: [https://en.wikipedia.org/wiki/Etruscan_shrew](https://en.wikipedia.org/wiki/Etruscan_shrew)
- Conta: 1,75 m ÷ 5 mm = 350; volume ÷ 350³ = 42,9 milhões (~43); 70 kg em 70 L ÷ 42,9 mi = 1,63 cm³ → 42.900 g/cm³ ÷ 22,59 = 1.900× o ósmio ("quase duas mil vezes") (conta, sem link)
- Conta: 70 kg ÷ 42,9 milhões = 1,63 mg ("um vírgula seis miligrama"); 1,8 g ÷ 1,63 mg ≈ 1.100 ("mil vezes mais leve"); pele por grama × 350 (área/volume escala com 1/tamanho) (conta, sem link)
- Conta/física: força do músculo ∝ área da seção (tamanho²), peso ∝ volume (tamanho³) (conta, sem link)

**Números tirados por falta de fonte:** "Um humano do tamanho de uma formiga esfriaria em instantes" (a confirmar na ficha) virou só a conta da pele por grama, sem tempo. Número de neurônios de formiga (~250 mil) não achei fonte direta: não usei.
