# 03. Trazer dinossauro de volta pelo DNA

- **Inspiração (só referência interna, não citar no vídeo):** o filme do parque de dinossauros clonados a partir de DNA no âmbar.
- **Título no vídeo:** "Dinossauro de volta pelo DNA?" / "Ficção científica na vida real"
- **Duração estimada:** ~100 s (264 palavras com a voz a +15%)
- **Veredito:** impossível para dinossauros (em parte para bichos extintos há pouco, e só como cópia editada)

## ROTEIRO

```
# gancho
E se desse pra trazer um dinossauro de volta? Tirar o DNA de um fóssil e abrir um parque de gigantes de verdade. O problema: DNA tem prazo de validade. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# dna
Primeiro, o DNA estraga. Medindo ossos de aves extintas, cientistas viram que, a cada quinhentos e vinte e um anos, metade do DNA de um osso se desfaz. É como uma pilha de livros que perde metade das páginas... e depois metade do que sobrou, de novo e de novo.

# prazo
Mesmo no frio ideal, depois de seis vírgula oito milhões de anos não sobra nenhum pedaço inteiro. E os dinossauros sumiram há sessenta e seis milhões... quase dez vezes esse prazo. Não sobra nem uma letra.

# lobo
E na vida real, o que já deu pra fazer? Nasceram filhotes de lobo com vinte edições em catorze genes, pra imitar um lobo extinto. Mas a própria cientista-chefe admitiu: são lobos-cinzentos editados. Não é o bicho antigo de volta.

# galinha
E tem um atalho: as aves são dinossauros. Em dois mil e quinze, cientistas bloquearam duas proteínas em embriões de galinha... e o bico virou um focinho parecido com o de dinossauro. Os embriões nem nasceram. Pra ter um dinossauro, seria preciso montar o bicho gene por gene, sem o DNA original.

# placar
Nota do Uót: impossível. Esse DNA passou da validade.

# loop
E o Remo? Achou um osso de dinossauro na cozinha... era do frango do almoço. Mas espera: frango é ave. E ave é dinossauro. Então ele achou mesmo! E você: frango conta como dinossauro?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: gancho ganhou o conflito ("DNA tem prazo de validade"); entrou o recorde real de DNA lido (2 milhões de anos, Kjær et al., Nature 2022) no lugar das "cem mil metades"; "o próprio cientista-chefe" corrigido para "a própria cientista-chefe".
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** gancho com o Uót e "nossa cobaia"; `prazo` ficou com um número só para o limite (6,8 milhões de anos; saiu o recorde de 2 milhões); `lobo` sem datas; placar de 5 s. O loop paga o "a não ser que": o osso do frango é mesmo de dinossauro, porque ave é dinossauro. Termina com pergunta.

**Contagem de palavras:** 264 (gancho:43, dna:50, prazo:36, lobo:40, galinha:52, placar:9, loop:34; padrão v2, sem os nomes de cena).

**Pergunta de virada:** "E na vida real, o que já deu pra fazer?" na cena `lobo`; a frase seguinte é um fato de laboratório (filhotes de lobo editados), não o corpo humano, por isso nada de "E no humano?".

## DESIGN

### Paleta e acento por capítulo

| Cena | Selo | Acento (hex) | Cenário |
| --- | --- | --- | --- |
| gancho | (sem selo) | âmbar `#F2A83B` | portão de parque na selva, ao pôr do sol |
| dna | `1 DNA` | verde `#5FD068` | escavação no deserto com osso exposto |
| prazo | `2 PRAZO` | rosa `#E85A9B` | linha do tempo gigante no chão de um museu |
| lobo | `3 LOBO` | ciano `#4CC9E8` | floresta nevada à noite, cerca de reserva |
| galinha | `4 GALINHA` | lilás `#A77BE8` | laboratório com chocadeira e ovos sob luz |
| placar | `PLACAR` | âmbar `#F2A83B` | painel do Watt |
| loop | (sem selo) | âmbar `#F2A83B` | cozinha do Remo |

### Visual (original)

- **Remo fantasiado:** colete cáqui de campo com muitos bolsos, chapéu de abas largas verde-oliva, lanterna de cabeça. Sem logotipo, sem portão de madeira com tochas, sem o letreiro famoso.
- **O dinossauro da abertura:** terópode médio original, verde-musgo com listras cor de ferrugem nas costas, penugem curta no pescoço e nos braços (como a ciência mostra hoje), olhos laranja. Nada de crânio escuro com chifres do vilão famoso; silhueta mais magra, de ave.
- **Portão do parque:** arco de metal verde com placa em branco (sem texto), lâmpadas âmbar.
- **Lobo editado:** lobo grande de pelo branco-creme, como o das fotos reais, sem roupa ou efeitos; filhotes fofos.
- **Embrião de galinha:** dentro de um ovo transparente em raio X, crânio com focinho arredondado em vez de bico pontudo.

### Por cena

**gancho**
- Tela: o Remo na frente do portão, dinossauro passando atrás da grade.
- Anima: em "DNA de dentro de um fóssil", uma dupla hélice brilhante sai de um osso (holo); em "parque", o portão abre (step pesado); em "gigantes de verdade", o dinossauro rosna e a câmera treme. Watt antes de 3 s.
- Impacto: em "dá a nota", o Watt pula no canto (holo).
- LAB: `DINOSSAURO` / `PELO DNA?`

**dna** — `1 DNA`
- Tela: osso de ave extinta sendo escovado; pilha de livros que encolhe ao lado; contador "521 ANOS".
- Anima: em "quinhentos e vinte e um anos", a dupla hélice perde metade dos degraus (pedaços caem como confete); em "pilha de livros", metade das páginas voa (whoosh), depois metade de novo, em ritmo, presa a "de novo e de novo".
- Impacto: a cada metade, um "toss" curto.
- LAB: `A CADA 521 ANOS` / `METADE SOME` ; `METADE DA` / `METADE...`
- Watt: agulha 0,4.

**prazo** — `2 PRAZO`
- Tela: linha do tempo no chão do museu. Marco "6,8 MILHÕES" perto do Remo; o Remo caminha e caminha até o marco "66 MILHÕES", lá longe.
- Anima: em "seis vírgula oito", a fita de DNA no marco vira poeira; em "sessenta e seis", câmera faz pan rápido pela linha (whoosh) até o marco distante, com o dinossauro desbotado; em "quase dez vezes", dez réguas de 6,8 em fila cobrem o caminho.
- Impacto: em "nem uma letra", as letras A, T, C, G caem e quebram (shatter).
- LAB: `LIMITE:` / `6,8 MILHÕES` ; `DINOSSAUROS:` / `66 MILHÕES` ; `QUASE 10X` / `O PRAZO`
- Watt: agulha despenca para 0,05.

**lobo** — `3 LOBO`
- Tela: floresta nevada; três filhotes brancos brincando. Painel "20 EDIÇÕES / 14 GENES" com 14 quadradinhos que acendem.
- Anima: em "vinte edições", 20 tracinhos de tesoura (zap) cortam e colam pedaços de um cromossomo; em "catorze genes", 14 quadrados acendem; em "lobos-cinzentos editados", um carimbo "EDITADO" aparece sobre o filhote (stamp).
- Impacto: em "não é o bicho antigo", o fantasma do lobo extinto se desfaz ao lado do filhote.
- LAB: `20 EDIÇÕES` / `14 GENES` ; `É LOBO-CINZENTO` / `EDITADO`
- Watt: agulha 0,25.

**galinha** — `4 GALINHA`
- Tela: galinha no laboratório; árvore genealógica simples ligando dinossauro e ave; ovo em raio X.
- Anima: em "as aves são dinossauros", a silhueta da galinha se transforma em dinossauro e volta (holo); em "duas proteínas", dois ícones de chave são bloqueados com cadeado; em "focinho", o bico do embrião encolhe e arredonda (scan); em "nem nasceram", o ovo apaga devagar.
- Impacto: em "gene por gene", peças de quebra-cabeça montando um dinossauro, uma por uma (step), incompleto.
- LAB: `AVES SÃO` / `DINOSSAUROS` ; `2015: FOCINHO` / `NO EMBRIÃO`
- Watt: agulha 0,15.

**placar** (~5 s)
- Sem lista de itens: só o carimbo `IMPOSSÍVEL` (stamp, 'big') sobre uma etiqueta de validade `VENCIDO`.

**loop**
- Tela: cozinha. O Remo, de chapéu de explorador, escova um osso no prato com pincel, todo sério; a câmera abre e mostra o frango assado pela metade.
- Impacto: em "frango do almoço", gulp e cara de decepção; em "frango é ave. E ave é dinossauro", a sombra do frango na parede vira a silhueta do terópode (holo, 'big'); em "achou mesmo!", o Remo ergue o osso como troféu e o Watt faz 'wow'. Último quadro igual ao primeiro do gancho (loop), sem quadro preto nem clarão.

### Selos de capítulo
`1 DNA`, `2 PRAZO`, `3 LOBO`, `4 GALINHA`

## FONTES

- Meia-vida do DNA em ossos: 521 anos (ossos de moa, ave extinta da Nova Zelândia): [Allentoft et al., Proc. R. Soc. B 2012](https://pubmed.ncbi.nlm.nih.gov/23055061/)
- Mesmo a -5 °C, nenhuma ligação inteira após ~6,8 milhões de anos: [Nature News 2012](https://www.nature.com/articles/nature.2012.11555)
- Dinossauros não avianos extintos há ~66 milhões de anos; aves descendem de dinossauros: [Natural History Museum, Londres](https://www.nhm.ac.uk/discover/dinosaur-extinction); [AMNH, aves são dinossauros](https://www.amnh.org/exhibitions/fighting-dinos/birds-living-dinosaurs)
- Filhotes de lobo com 20 edições em 14 genes (nascidos em 2024 e 2025); o cientista-chefe da empresa disse que são lobos-cinzentos editados: [NPR](https://www.npr.org/2025/04/08/nx-s1-5355686/dire-wolf-extinct-colossal-biosciences); [Live Science](https://www.livescience.com/animals/extinct-species/our-animals-are-gray-wolves-colossal-didnt-de-extinct-dire-wolves-chief-scientist-clarifies)
- 2015: bloqueio de duas proteínas (FGF e Wnt) deixou embriões de galinha com focinho parecido com o de dinossauros; os embriões não chegaram a nascer: [Yale News](https://news.yale.edu/2015/05/12/tweaking-beak-retracing-bird-s-beak-its-dinosaur-origins-laboratory); [NPR](https://www.npr.org/sections/thetwo-way/2015/05/12/406256185/how-bird-beaks-got-their-start-as-dinosaur-snouts)
- Contas: 66 ÷ 6,8 = 9,7 ("quase dez vezes"); 66.000.000 ÷ 521 = ~126.700 meias-vidas ("mais de cem mil metades").
