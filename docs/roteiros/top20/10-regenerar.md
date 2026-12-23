# 10. Regenerar como o herói das garras

- **Inspiração (não citar no vídeo):** o mutante de garras de metal que se cura de tudo.
- **Veredito:** em parte
- **Duração estimada:** ~97 s (edge-tts a +15%, ~2,6 palavras por segundo, com as pausas das reticências)
- **Slug:** `regenerar` · fatos em `conhecimento/episodios/regenerar.md`

## ROTEIRO

```
# gancho
E se o seu corpo se curasse de qualquer ferida? Corte que fecha em segundos... até um braço que nasce de novo. Um bicho já faz isso. E um órgão seu também. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# salamandra
O campeão existe: uma salamandra mexicana que vive na água. Se ela perde uma pata, as células do toco voltam a ser "coringa" e montam uma pata nova inteira, com osso, músculo e nervo. Em algumas semanas. E sem cicatriz nenhuma.

# verme
E até onde isso vai? Em mil oitocentos e noventa e oito, um cientista cortou um verme achatado em pedacinhos. Um pedaço quase trezentas vezes menor que o verme... refez o bicho inteiro, com cabeça e tudo.

# figado
E no humano? A gente tem um campeão escondido: o fígado. Quem doa metade do fígado pra um transplante, em seis semanas já tem uns oitenta por cento do tamanho de volta. Mas só ele faz isso. Um dedo inteiro, um braço... não voltam.

# cicatriz
Por quê? O nosso corpo prefere fechar rápido com cicatriz, pra parar o sangue e as infecções. A salamandra não faz cicatriz... por isso consegue refazer. Cientistas já acharam algumas moléculas desse modo salamandra... mas ninguém ligou isso num humano.

# placar
Nota do Uót: em parte. Seu fígado é herói; o braço, não.

# loop
E o Remo? Cortou o dedo no papel... e ficou encarando, esperando fechar em segundos. Nada. Só um band-aid. Pelo menos, se precisar, o fígado dele volta. E você: que parte do corpo queria que voltasse?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: gancho antecipa a salamandra e o fígado; "um, duzentos e setenta e nove avos" virou "quase trezentas vezes menor"; "um dedo cortado" virou "um dedo inteiro" (ponta de dedo às vezes regenera); loop ajustado: corte de papel não faz nascer dedo.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** gancho com o Uót e "nossa cobaia"; `verme` encurtado; placar de 5 s. O loop sai do "três dias" sem fonte e fecha com o que é verdade: o dedo não regenera, mas o fígado volta. Termina com pergunta.

**Contagem de palavras:** 255 (gancho:45, salamandra:41, verme:37, figado:44, cicatriz:40, placar:12, loop:36; padrão v2, sem os nomes de cena).

## DESIGN

**Paleta e cenários**
- Base: laboratório verde-hospital `#cfe1d6`, água de lago `#3a7ca5`, pele/sombras do Remo, vermelho de corte `#d62828` (pouco, só traço fino, nada de sangue espirrando).
- Acento por capítulo: 1 SALAMANDRA `#ff8fab` (rosa) · 2 VERME `#a7c957` (verde-folha) · 3 FÍGADO `#9d0208` (vinho) · 4 CICATRIZ `#f4a261` (pêssego) · placar `#8ecae6`.
- Cenários: gancho = laboratório à noite; salamandra = aquário de lago com pedras; verme = bancada antiga com microscópio de latão (1898); fígado = sala de exame com tela de imagem; cicatriz = fundo escuro com "zoom" na pele; placar = laboratório; loop = escrivaninha do Remo com papéis.

**Visual do poder (original)**
- Remo "regenerador": roupa escura + jaqueta de couro marrom-claro aberta e luvas sem dedo verde-oliva; em vez de garras, um brilho verde-menta `#80ffdb` que percorre as feridas quando fecham. **Nada** de garras de metal, nada de costeletas/topete característico, nada de uniforme amarelo e azul.
- Salamandra: rosa-claro com brânquias em penacho vermelho de cada lado da cabeça, sorriso largo, rabo de remo.
- Verme achatado: listra marrom com dois "olhinhos" em formato de vesgo; pedaços em verde-folha quando regeneram.
- Fígado: forma estilizada de duas partes em vinho, sem realismo médico.

**Por cena**
- **gancho** — Remo se corta de leve no papel (traço fino), brilho verde fecha na hora (`seal`). Em "osso que cola", raio X de um osso trincado que se junta (`catch`). Em "braço que nasce de novo", silhueta de braço se desenha em contorno pontilhado. `stamp` em "dá a nota", com o Watt pulando no canto.
- **salamandra** — painel 1: salamandra no aquário; a pata da frente some num corte de câmera (sem mostrar corte), aparece o toco. Em "células... coringa", bolinhas multicoloridas se juntam no toco (botão). Em "osso, músculo e nervo", três camadas se desenham uma por vez (branco, vermelho, amarelo). Calendário passa folhas em "algumas semanas" (`toss` de folhas). Em "sem cicatriz", lupa passa pela pata nova: pele lisa, brilho (`holo`).
- **verme** — painel 2: bancada com data "1898". O verme é dividido por linhas pontilhadas em muitos pedaços; um pedacinho brilha "1/279" e cresce até o verme inteiro com cabeça (`bounce`). Em "um farelo de você", miniatura do Remo surge de um farelo (piada visual rápida).
- **fígado** — painel 3: silhueta neutra de pessoa com o fígado destacado; metade some em "doa metade"; barra de tamanho enche até 80% enquanto um calendário mostra "6 SEMANAS" (`seal`). Em "um dedo inteiro, um braço... não voltam", mão do Remo com contorno pontilhado de um dedo que não preenche, piscando cinza (`fail`).
- **cicatriz** — painel 4: zoom na pele; à esquerda (humano) fibras se cruzam rápido e fecham com uma faixa clara (cicatriz) em "fechar rápido"; à direita (salamandra) bolinhas-coringa crescem num botão. Em "trocar a cicatriz pelo modo salamandra", interruptor grande "CICATRIZ / SALAMANDRA" com a alavanca travada no meio (`squeak` do mecanismo). Em "algumas moléculas", 2 frascos brilhando na bancada.
- **placar** (~5 s) — sem lista de itens: carimbo do veredito com `stamp` 'big' e o Watt reagindo.
- **loop** — Remo se corta no papel e fica encarando o dedo, esperando; relógio de parede gira rápido; em "nada", o corte continua igual; em "só um band-aid", ele cola o band-aid, conformado. Em "o fígado dele volta", raio X na barriga: o fígado brilha verde-menta e dá uma piscadinha (`holo`). Na pergunta, o Watt aponta para a câmera. Último quadro igual ao primeiro do gancho (loop), sem quadro preto nem clarão.

**Títulos de tela (LAB)**
- salamandra: `PATA NOVA` / `INTEIRA` · `OSSO MÚSCULO` / `E NERVO` · `EM SEMANAS` · `ZERO CICATRIZ`
- verme: `ANO 1898` · `1/279 DO VERME` · `VERME INTEIRO` / `DE VOLTA`
- fígado: `DOA METADE` · `6 SEMANAS:` / `80% DE VOLTA` · `DEDO E BRAÇO` / `NÃO VOLTAM`
- cicatriz: `HUMANO:` / `CICATRIZ RÁPIDA` · `SALAMANDRA:` / `SEM CICATRIZ` · `MODO SALAMANDRA` / `DESLIGADO`

**Selos de capítulo:** `1 ANFÍBIO` · `2 VERME` · `3 FÍGADO` · `4 CICATRIZ` · `PLACAR`

**Placar:** só o veredito EM PARTE (sem itens; ~5 s).

## FONTES

- Salamandra mexicana (axolote) refaz a pata inteira em semanas, sem cicatriz: [https://www.nationalgeographic.com/health/article/axolotl-regrow-limbs-retinoic-acid-human-medicine](https://www.nationalgeographic.com/health/article/axolotl-regrow-limbs-retinoic-acid-human-medicine)
- Blastema: células do toco voltam a ser pouco especializadas; mamíferos cicatrizam em vez de regenerar; TGF-beta1 é necessário pro blastema (molécula achada): [https://www.scientificamerican.com/blog/guest-blog/regeneration-the-axolotl-story/](https://www.scientificamerican.com/blog/guest-blog/regeneration-the-axolotl-story/)
- Verme achatado: pedaço de 1/279 refez o verme inteiro (Morgan, 1898): [https://wi.mit.edu/news/new-tools-old-can-worms](https://wi.mit.edu/news/new-tools-old-can-worms)
- Doador vivo de fígado: retirada de 40 a 60%; em ~6 semanas o fígado volta a ~80% do tamanho (Mount Sinai): [https://mountsinai.org/care/transplant/services/living-donor/liver-surgery-recovery](https://mountsinai.org/care/transplant/services/living-donor/liver-surgery-recovery)
- Complemento: Mayo Clinic diz volume padrão em ~2 meses: [https://www.mayoclinic.org/tests-procedures/living-donor-transplant/multimedia/img-20203816](https://www.mayoclinic.org/tests-procedures/living-donor-transplant/multimedia/img-20203816)

**Números tirados por falta de fonte:** Nenhum. A ficha marcava "fígado se refaz em parte" como a confirmar: confirmado com o dado de doadores (Mount Sinai). Ponta de dedo que regenera em crianças ficou fora (regra de crianças).
