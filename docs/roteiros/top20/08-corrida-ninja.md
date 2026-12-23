# 08. Correr de braços pra trás como ninja

- **Inspiração (não citar no vídeo):** a corrida de braços esticados pra trás de um anime ninja.
- **Veredito:** possível, mas não é vantagem (deixa mais lento)
- **Duração estimada:** ~103 s (edge-tts a +15%, ~2,6 palavras por segundo, com as pausas das reticências)
- **Slug:** `corrida-ninja` · fatos em `conhecimento/episodios/corrida-ninja.md`

## ROTEIRO

```
# gancho
Correr com os braços esticados pra trás, feito ninja... deixa você mais rápido? A ciência testou correr sem balançar os braços. E o resultado é o contrário. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# recorde
Primeiro, o mais rápido de verdade. No trecho mais veloz do recorde dos cem metros, em dois mil e nove, o velocista chegou a quarenta e quatro vírgula sete quilômetros por hora... balançando os braços com toda a força.

# bracos
E por que balançar? A cada passo, a perna gira o quadril pra um lado... e o braço do outro lado segura o tronco pra ele não torcer. Pesquisadores puseram treze corredores pra correr com as mãos atrás das costas. Gastaram três por cento mais energia.

# vento
E o vento? A pose não corta o ar? Na velocidade de um velocista, vencer o ar gasta uns treze por cento da energia. Só que esconder os braços tira só um pedacinho da área que bate no ar. O ganho é quase nada.

# vacuo
O que corta o vento de verdade é correr um metro atrás de outra pessoa. Num teste na pista, isso quase zerou o vento e economizou seis e meio por cento de oxigênio. O ninja ganharia mais escondido atrás de alguém... do que escondendo os braços.

# placar
Nota do Uót: possível. Mas a pose ninja te deixa mais lento.

# loop
E o Remo? Correu feito ninja, braço pra trás... e tropeçou. Sem a mão pra apoiar, quem freou foi a cara. Na segunda vez, correu colado atrás de um amigo, balançando os braços. Chegou inteiro. E você: corre de ninja ou de velocista?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: gancho antecipa o resultado do teste; saiu a comparação com o carro e a regra do dobro da velocidade (dois números a menos na cena `vento`); placar encurtado.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** gancho com o Uót e "nossa cobaia"; saiu o "+13%" das mãos na cabeça, que se confundia com os 13% do vento (fica só o +3% das mãos atrás das costas, a pose mais perto da ninja); placar de 5 s. O loop paga o "a não ser que": na segunda vez o Remo corre atrás de um amigo e chega inteiro. Termina com pergunta.

**Contagem de palavras:** 270 (gancho:40, recorde:39, bracos:46, vento:44, vacuo:46, placar:12, loop:43; padrão v2, sem os nomes de cena).

## DESIGN

**Paleta e cenários**
- Base: verde de floresta `#2d6a4f`, terra `#a98467`, pista de atletismo `#bc4b51` com faixas brancas, céu `#cde4f0`.
- Acento por capítulo: 1 RECORDE `#ffd166` (amarelo cronômetro) · 2 BRAÇOS `#ef476f` (rosa-vermelho) · 3 VENTO `#90e0ef` (azul-ar) · 4 VÁCUO `#06d6a0` (verde) · placar `#8ecae6`.
- Cenários: gancho = floresta com troncos passando rápido (paralaxe); recorde = pista de atletismo à tarde; braços = laboratório com esteira; vento = túnel de vento cinza com fumaça; vácuo = pista com dois corredores em fila; placar = laboratório; loop = trilha de terra na floresta.

**Visual do poder (original)**
- Remo "ninja": roupa escura de sempre + faixa de pano verde-musgo `#6a994e` na testa (sem placa de metal, sem símbolo), cachecol laranja-queimado comprido que tremula atrás, sandálias de corda. Nada de bandana com protetor metálico, nada de colete de uma vila específica.
- Velocista: silhueta genérica de atleta com regata amarela sem número/marca, sem a pose famosa de comemoração.

**Por cena**
- **gancho** — Remo corre de braços pra trás, tronco a 45 graus; troncos passam em paralaxe, linhas de velocidade. Em "feito ninja" o cachecol tremula forte (`whoosh`). Em "em segundos", um contador de 3 s pisca. `stamp` em "dá a nota", com o Watt pulando no canto.
- **recorde** — painel 1: pista; o atleta atravessa a tela da esquerda pra direita; velocímetro sobe e trava em 44,7 em "quarenta e quatro vírgula sete"; à direita, placa de trânsito "40" e um carro corre ao lado empatado. Em "balançando os braços", câmera congela o atleta e destaca os braços em amarelo (`scan`).
- **braços** — painel 2: vista de cima do corredor; quadril gira pra um lado (seta vermelha), braço oposto vai pro outro (seta azul) — as duas setas se anulam em "pra ele não torcer". Em "mãos atrás das costas", corredor na esteira com as mãos atrás; ombros e quadril passam a balançar mais (amplitude aumenta). Barras de energia: NORMAL 100 / COSTAS 103, a segunda aparecendo em "três por cento" (`zap`).
- **vento** — painel 3: Remo-ninja no túnel de vento; linhas de fumaça desviando do corpo. Torta mostrando 13% (fatia azul) em "treze por cento". Em "só um pedacinho", os braços se escondem e a silhueta frontal perde uma faixa fina (contorno piscando).
- **vácuo** — painel 4: dois corredores em fila na pista; o da frente leva as linhas de vento, o de trás fica numa "bolha" verde sem linhas. Em "seis e meio por cento", medidor de oxigênio desce (`seal`). Fecho: Remo-ninja corre atrás de um corredor comum, com cara de esperto.
- **placar** (~5 s) — sem lista de itens: carimbo do veredito com `stamp` 'big' e o Watt reagindo.
- **loop** — Remo corre de braços pra trás, pé engancha numa raiz; quadro congelado no ar com os braços ainda pra trás; queda de cara: `fail` + tremida + poeira. Em "na segunda vez", ele corre colado atrás de um corredor comum, balançando os braços, na bolha verde sem linhas de vento de `vácuo`; em "chegou inteiro", cruza uma faixa de chegada e sorri (`seal`). Na pergunta, o Watt mostra duas plaquinhas: NINJA / VELOCISTA. Último quadro igual ao primeiro do gancho (loop), sem quadro preto nem clarão.

**Títulos de tela (LAB)**
- recorde: `44,7 KM/H` · `100 METROS` / `EM 2009` · `BRAÇOS` / `BALANÇANDO`
- braços: `BRAÇO SEGURA` / `O TRONCO` · `MÃOS NAS` / `COSTAS: +3%`
- vento: `AR: 13%` / `DA ENERGIA` · `BRAÇO ESCONDIDO` / `QUASE NADA`
- vácuo: `1 METRO ATRÁS` · `-6,5%` / `DE OXIGÊNIO` · `SE ESCONDER` / `FUNCIONA`

**Selos de capítulo:** `1 RECORDE` · `2 BRAÇOS` · `3 VENTO` · `4 VÁCUO` · `PLACAR`

**Placar:** só o veredito POSSÍVEL, MAS MAIS LENTO (sem itens; ~5 s).

## FONTES

- Recorde dos 100 m (2009): trecho mais rápido a 44,72 km/h de média: [https://physicstoday.aip.org/news/the-physics-of-usain-bolts-world-record-sprint](https://physicstoday.aip.org/news/the-physics-of-usain-bolts-world-record-sprint)
- Correr sem balançar os braços: 13 corredores; mãos atrás das costas +3% de energia, braços cruzados no peito +9%, mãos na cabeça +13%; sem o braço, ombro e quadril giram mais (Arellano e Kram, J Exp Biol 2014): [https://cob.silverchair.com/jeb/article/217/14/2456/12120/The-metabolic-cost-of-human-running-is-swinging](https://cob.silverchair.com/jeb/article/217/14/2456/12120/The-metabolic-cost-of-human-running-is-swinging)
- Mesmo estudo, cópia aberta: [https://pmc.ncbi.nlm.nih.gov/articles/PMC4296200](https://pmc.ncbi.nlm.nih.gov/articles/PMC4296200)
- Resistência do ar: ~13% da energia na velocidade de sprint; consumo cresce com o quadrado da velocidade do vento; correr 1 m atrás de outro corredor quase elimina o ar e reduz o oxigênio em 6,5% (velocidade de meia distância) (Pugh, J Physiol 1971): [https://pubmed.ncbi.nlm.nih.gov/5574828/](https://pubmed.ncbi.nlm.nih.gov/5574828/)
- Conta: arrasto ∝ v², então 2× a velocidade = 4× o vento (conta, sem link)

**Números tirados por falta de fonte:** Nenhum número sem fonte. Atenção: o 6,5% do vácuo foi medido em ritmo de meia distância (não de sprint); o roteiro diz só "num teste na pista" e não compara diretamente com os 3%.
