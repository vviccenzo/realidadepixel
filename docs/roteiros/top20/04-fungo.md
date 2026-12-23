# 04. O fungo que transforma em zumbi

- **Inspiração (só referência interna, não citar no vídeo):** o jogo e a série do fungo que cria zumbis.
- **Título no vídeo:** "Fungo zumbi existe?" / "Ficção científica na vida real"
- **Duração estimada:** ~97 s (256 palavras com a voz a +15%)
- **Veredito:** impossível em humanos (real em formigas)

## ROTEIRO

```
# gancho
E se um fungo crescesse no seu cérebro e te virasse zumbi? Na vida real, isso existe... em formigas. E o fungo nem entra no cérebro. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# formiga
Na floresta tropical, um fungo invade a formiga e muda o comportamento dela. Ela sai do ninho, sobe numa planta e morde uma folha com toda a força. Ali ela morre... e um talo de fungo brota da cabeça dela.

# precisao
E é tudo calculado. A formiga morde do lado norte da planta, a uns vinte e cinco centímetros do chão, quase sempre perto do meio-dia: o ponto perfeito de umidade pro fungo. E o cérebro dela fica intacto. O fungo toma os músculos.

# calor
E no humano? O nosso corpo é quente demais. A gente vive a uns trinta e sete graus, e a maioria dos fungos não cresce nesse calor. Pesquisadores testaram quase cinco mil tipos: a cada grau acima de trinta, mais uns seis por cento deles param de crescer.

# febre
E a gente ainda tem a febre, que deixa mais fungos de fora. Pra dar certo, um fungo teria que aguentar esse calor... e pilotar um corpo muito mais complexo que o de uma formiga.

# placar
Nota do Uót: impossível em gente. Mas não conta isso pras formigas.

# loop
E o Remo? Acordou andando torto, de olho meio fechado... achou que virou zumbi. Mediu a temperatura: trinta e sete graus. Quente demais pra maioria dos fungos. Era só segunda de manhã. E você: também acorda zumbi na segunda?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: entrou o fato mais forte do tema, que faltava: o fungo não invade o cérebro da formiga, toma os músculos (Fredericksen et al., PNAS 2017, [PMC5703306](https://pmc.ncbi.nlm.nih.gov/articles/PMC5703306)); gancho antecipa isso; a cena `formiga` perdeu a frase que repetia o gancho; cena `febre` encurtada.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** gancho mais curto, com o Uót e "nossa cobaia"; a promessa "nem entra no cérebro" agora se fecha em `precisao` (o fungo toma os músculos); `febre` sem repetição; placar de 5 s. O loop paga o "a não ser que": o Remo mede 37 graus, quente demais pro fungo. Termina com pergunta.

**Contagem de palavras:** 256 (gancho:39, formiga:40, precisao:43, calor:48, febre:35, placar:12, loop:39; padrão v2, sem os nomes de cena).

**Pergunta de virada:** "E no humano?" na cena `calor`; a frase seguinte é "O nosso corpo é quente demais", sobre o corpo humano, então cabe. Nas cenas das formigas não há pergunta (o assunto já é o bicho).

**Cuidado da marca:** nada de crianças na parte de ficção; zumbis em silhueta, sem sangue nem mordida em pessoas.

## DESIGN

### Paleta e acento por capítulo

| Cena | Selo | Acento (hex) | Cenário |
| --- | --- | --- | --- |
| gancho | (sem selo) | âmbar `#F2A83B` | cidade abandonada ao entardecer, mato nas calçadas, esporos no ar |
| formiga | `1 FORMIGA` | verde `#5FD068` | chão da floresta tropical, folhas grandes, luz filtrada |
| precisao | `2 MIRA` | rosa `#E85A9B` | planta vista de lado com régua, bússola e sol a pino |
| calor | `3 CALOR` | ciano `#4CC9E8` | laboratório com placas de cultura e termômetro gigante |
| febre | `4 FEBRE` | lilás `#A77BE8` | quarto do Remo, ele de cobertor e termômetro |
| placar | `PLACAR` | âmbar `#F2A83B` | painel do Watt |
| loop | (sem selo) | âmbar `#F2A83B` | cozinha do Remo de manhã cedo, janela clara |

### Visual (original)

- **Remo fantasiado:** jaqueta escura com mochila e máscara de filtro cinza no pescoço, lanterna na mão. Sem roupa de personagem, sem cabeça em forma de "flor de fungo" estilo jogo.
- **O "infectado" da ficção:** só silhueta escura ao longe, com fios finos verde-claros (`#9FD86B`) saindo dos ombros, nada de cabeça rachada em pétalas (o design famoso). Aparece por 2 s e vira sombra.
- **Formiga:** formiga carpinteira marrom-escura, grande, olhos pretos brilhantes; quando infectada, manchas creme nas juntas.
- **Fungo da formiga:** talo fino creme-amarelado saindo da nuca, com uma bolinha na ponta (como na natureza).
- **Placas de cultura:** círculos de vidro com colônias coloridas que somem quando o termômetro sobe.

### Por cena

**gancho**
- Tela: cidade abandonada, esporos (pontinhos amarelos) flutuando. O Remo de máscara anda devagar.
- Anima: em "crescesse no seu cérebro", contorno de cabeça em raio X com fios verdes crescendo (holo); em "zumbi", silhueta ao longe vira a cabeça de repente (squeak); em "em formigas", nuvem de esporos atravessa a tela e corta para uma formiga. Watt antes de 3 s.
- Impacto: em "dá a nota", o Remo puxa a máscara para o rosto e o Watt pula no canto (seal).
- LAB: `FUNGO ZUMBI` / `EXISTE?`

**formiga** — `1 FORMIGA`
- Tela: trilha de formigas; uma sai da fila, cambaleia, sobe numa planta.
- Anima: em "muda o comportamento", a formiga sai da fila em zigue-zague; em "sobe numa planta", subida com passos (step); em "morde uma folha", close na mandíbula travando (catch); em "talo de fungo brota", o talo cresce da nuca em 1 s, com mola.
- Impacto: brotar do talo com som gosmento curto (gulp).
- LAB: `SÓ EXISTE` / `EM FORMIGA` ; `MORDE A FOLHA` / `E MORRE`
- Watt: agulha 0,35.

**precisao** — `2 MIRA`
- Tela: planta em corte lateral, régua vertical "25 CM", bússola com "N" e o sol no alto do céu.
- Anima: em "lado norte", a bússola gira e a formiga desliza para o lado norte (scan); em "vinte e cinco centímetros", a régua mede e trava; em "meio-dia", o sol sobe ao topo e a sombra encurta; em "toma os músculos", raio X da formiga: cérebro aceso e intacto, fios do fungo só nas pernas e na mandíbula.
- Impacto: em "ponto perfeito", alvo de mira aparece sobre a formiga (holo).
- LAB: `LADO NORTE` / `A 25 CM` ; `MORDIDA PERTO` / `DO MEIO-DIA` ; `CÉREBRO INTACTO`
- Watt: agulha 0,4.

**calor** — `3 CALOR`
- Tela: termômetro gigante "37 GRAUS"; prateleira com dezenas de placas de cultura; contador "4.802 FUNGOS".
- Anima: em "trinta e sete graus", o termômetro sobe; em "a cada grau acima de trinta", o termômetro sobe de 30 a 37 em 7 degraus e, a cada degrau, algumas placas apagam (seis por cento por grau), com tique-tique.
- Impacto: em "param de crescer", última fileira apaga em cascata (avalanche).
- LAB: `CORPO A` / `37 GRAUS` ; `QUASE 5 MIL` / `FUNGOS TESTADOS` ; `-6% POR GRAU`
- Watt: agulha 0,15.

**febre** — `4 FEBRE`
- Tela: o Remo de cobertor, termômetro na boca, bolsa de gelo na cabeça. Ao lado, comparação: cérebro de formiga (pontinho) e cérebro humano (grande, enrugado).
- Anima: em "febre", o termômetro do Remo sobe e mais colônias em volta dele somem (zap); em "aguentar esse calor", um fungo resistente (gota laranja com óculos escuros) resiste... até aparecer o cérebro humano enorme e ele encolher (fail).
- Impacto: em "muito mais complexo", "X" grande vermelho (stamp). Nada de mostrar a febre como algo bom de provocar: é defesa natural, não dica.
- LAB: `FEBRE:` / `ARMA DO CORPO` ; `CÉREBRO MUITO` / `MAIS COMPLEXO`
- Watt: agulha 0,05.

**placar** (~5 s)
- Sem lista de itens: carimbo `IMPOSSÍVEL` (stamp, 'big'); em "pras formigas", uma formiga passa por baixo do carimbo, nervosa.

**loop**
- Tela: cozinha de manhã. O Remo anda torto até a cafeteira, um olho meio fechado, braços caídos; ele se olha no reflexo da chaleira e leva um susto.
- Impacto: em "mediu a temperatura", termômetro na boca marca "37" (scan) e um esporo amarelo que entrava pela janela dá meia-volta; em "segunda de manhã", aparece um calendário "SEGUNDA" (stamp) e ele boceja (laugh curto). Último quadro igual ao primeiro do gancho (loop), sem quadro preto nem clarão.

### Selos de capítulo
`1 FORMIGA`, `2 MIRA`, `3 CALOR`, `4 FEBRE`

## FONTES

- O fungo faz a formiga subir numa planta e morder uma folha; depois, um talo sai da cabeça: [National Geographic](https://nationalgeographic.com/animals/article/cordyceps-zombie-fungus-takes-over-ants)
- Formigas mortas no lado norte das plantas, a ~25 cm do chão, onde a umidade é ideal: [Andersen et al., American Naturalist 2009](https://pure.psu.edu/en/publications/the-life-of-a-dead-ant-the-expression-of-an-adaptive-extended-phe/)
- Saída do ninho e mordida sincronizada perto do meio-dia solar: [Hughes et al., BMC Ecology 2011](https://pmc.ncbi.nlm.nih.gov/articles/3118224); [Penn State](https://www.psu.edu/news/research/story/getting-bottom-zombie-ant-phenomenon)
- Corpo humano a ~37 °C é quente demais para a maioria dos fungos: [NPR 2023](https://www.npr.org/2023/01/30/1151868673/the-last-of-us-cordyceps-zombie-fungus-real)
- 4.802 cepas testadas; cada grau acima de 30 °C exclui mais ~6% delas; a febre pode aumentar essa exclusão: [Robert e Casadevall, J. Infect. Dis. 2009](https://pubmed.ncbi.nlm.nih.gov/19827944/)
- Conta: um palmo de adulto tem ~20 cm, então 25 cm é "pouco mais que um palmo" (medida comum, estimativa).
