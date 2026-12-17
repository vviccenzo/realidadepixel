# 02. O estalo que some com tudo: quão forte é um estalar de dedos?

- **Inspiração (só referência interna, não citar no vídeo):** o vilão roxo da luva com pedras que estala os dedos.
- **Título no vídeo:** "O estalo que apaga tudo?" / "Ficção científica na vida real"
- **Duração estimada:** ~115 s (288 palavras com a voz a +15%)
- **Veredito:** impossível (com luva de metal, nem o estalo sai direito)

## ROTEIRO

```
# gancho
E se um estalar de dedos apagasse metade de tudo? Na ficção, um vilão de luva brilhante faz isso num segundo. Só que a ciência testou o estalo com luva de metal... e o resultado estraga o plano. O Remo, nosso cobaia, vai testar.

# rapido
Primeiro, a velocidade. Cientistas filmaram estalos com câmeras ultrarrápidas. Um estalo inteiro dura uns sete milésimos de segundo... vinte vezes mais rápido que uma piscada. Antes do seu olho terminar de fechar, o dedo já saiu do polegar, bateu na palma e fez o barulho.

# aceleracao
E é recorde. O dedo gira a sete mil e oitocentos graus por segundo. Se ele não parasse na palma, daria mais de vinte voltas num segundo. E a arrancada é quase três vezes maior que a do braço de um arremessador profissional. É o movimento mais acelerado do corpo humano já medido.

# atrito
O segredo é o atrito. O dedo trava no polegar, acumula força e solta de uma vez, como um elástico. Com o dedo escorregadio, ele não trava. Com borracha, ele agarra demais e perde velocidade. O estalo só funciona com o atrito na medida certa.

# luva
E a luva? Os cientistas testaram com dedais de metal, pra imitar uma luva de armadura. O estalo perdeu velocidade de forma drástica. Ou seja: com a luva de metal, o estalo mal sai. Pra funcionar, a luva teria que ter a ponta dos dedos de pele.

# placar
Placar do Watt: estalo ultrarrápido, sim. Estalar de luva de metal, quase nada. Sumir com metade de tudo, não. Veredito: impossível... a luva que daria o poder é o que estraga o estalo.

# loop
E o Remo? Estalou os dedos de luva... e ninguém ouviu nada. Nem o próprio Remo. A não ser que...
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: gancho antecipa o teste com luva de metal (era o melhor fato e só aparecia na cena 4); saiu "E no humano, tem algo mais rápido? Não."; "um milhão e meio de graus por segundo ao quadrado" virou "quase três vezes o braço de um arremessador" (o número certo é 1,6 milhão e ninguém visualiza a unidade); "já medido" no superlativo.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


**Contagem de palavras:** 294 (contagem automática da versão revisada).

**Pergunta de virada:** nenhuma "E no humano?". Na cena `aceleracao` a revisão tirou "E no humano, tem algo mais rápido? Não." e a cena começa direto no fato ("E é recorde."). Na cena `luva` a pergunta é "E a luva?", porque o assunto é o objeto.

## DESIGN

### Paleta e acento por capítulo

| Cena | Selo | Acento (hex) | Cenário |
| --- | --- | --- | --- |
| gancho | (sem selo) | âmbar `#F2A83B` | espaço com planeta ao fundo, plataforma de pedra flutuante |
| rapido | `1 RAPIDEZ` | verde `#5FD068` | laboratório escuro com câmera ultrarrápida e luz de estúdio |
| aceleracao | `2 GIRO` | rosa `#E85A9B` | mesmo laboratório, tela grande com transferidor |
| atrito | `3 ATRITO` | ciano `#4CC9E8` | bancada com potes de creme e luvas de borracha |
| luva | `4 LUVA` | lilás `#A77BE8` | oficina de metal com bigorna e dedais pendurados |
| placar | `PLACAR` | âmbar `#F2A83B` | painel do Watt |
| loop | (sem selo) | âmbar `#F2A83B` | plataforma do gancho, silêncio total |

### Visual do poder (original)

- **Remo fantasiado:** capa curta cinza-chumbo sobre a roupa escura e uma manopla só na mão esquerda, feita de placas de cobre (`#C27A3E`) e prata, com três cristais quadrados (verde-água, branco e laranja) em fila no dorso da mão, não nos dedos. Nada de roxo, nada de dourado, nada de seis pedras, nada de capacete. O Remo continua com cara de Remo (sem queixo marcado).
- **Efeito do "sumiço":** na ficção da abertura, objetos ao redor (pedras, um cone, uma planta) se desfazem em quadradinhos de pixel que sobem, em vez de pó/cinza.
- **Dedais:** dedais de cobre como os do estudo, com brilho laranja.

### Por cena

**gancho**
- Tela: o Remo na plataforma de pedra, planeta ao fundo, manopla brilhando.
- Anima: em "estalar de dedos", close na mão (zap); em "metade de tudo", metade dos objetos da cena se desmancha em pixels que sobem; em "quão forte", corte seco para o Remo sem capa no laboratório, segurando a mão nua. Watt entra antes de 3 s.
- Impacto: em "vai testar", flash e estalo seco (catch).
- LAB: `O ESTALO QUE` / `APAGA TUDO?`

**rapido** — `1 RAPIDEZ`
- Tela: câmera ultrarrápida apontada para a mão do Remo; cronômetro "0,007 S"; ao lado, um olho gigante piscando em câmera lenta.
- Anima: em "sete milésimos", o estalo toca inteiro em 1 quadro e depois em câmera lenta (dedo desliza do polegar, bate na palma); em "vinte vezes", 20 estalos cabem dentro de uma única piscada (contador de 1 a 20 enquanto a pálpebra desce devagar).
- Impacto: em "fez o barulho", onda de som em anel saindo da palma (catch).
- LAB: `7 MILÉSIMOS` / `DE SEGUNDO` ; `20 VEZES MAIS` / `QUE PISCAR`
- Watt: agulha 0,5.

**aceleracao** — `2 GIRO`
- Tela: transferidor gigante atrás da mão; contador de graus girando; à direita, silhueta de um arremessador (boné sem logo) com o braço girando, barra comparativa.
- Anima: em "sete mil e oitocentos", o contador de graus voa de 0 a 7800; em "vinte voltas", o dedo vira um ponteiro e dá 20 voltas rápidas (whoosh); em "arremessador", as duas barras sobem e a do dedo passa a do braço.
- Impacto: em "mais acelerado do corpo", medalha "TOP 1" carimbada na ponta do dedo (stamp).
- LAB: `7.800 GRAUS` / `POR SEGUNDO` ; `+1,5 MILHÃO` / `DE ACELERAÇÃO` ; `MAIS QUE UM` / `ARREMESSADOR`
- Watt: agulha 0,55.

**atrito** — `3 ATRITO`
- Tela: diagrama do dedo travado no polegar como um elástico esticado (mola desenhada entre os dois). Três versões lado a lado: dedo com creme (escorregadio), dedo nu (médio), dedo com borracha (agarra).
- Anima: em "como um elástico", a mola se estica e solta (bounce); em "escorregadio", o dedo desliza antes de carregar e sai fraco (fail); em "borracha", o dedo gruda, treme e sai lento; em "medida certa", a versão do meio estala forte, com faixa verde num medidor de atrito "pouco / certo / muito".
- Impacto: medidor de atrito acende no meio (holo).
- LAB: `POUCO ATRITO:` / `ESCORREGA` ; `MUITO ATRITO:` / `TRAVA` ; `NA MEDIDA CERTA`
- Watt: agulha 0,5.

**luva** — `4 LUVA`
- Tela: o Remo coloca dedais de cobre; gráfico de velocidade com duas barras (dedo nu, dedo com dedal), a segunda despencando.
- Anima: em "dedais de metal", três dedais encaixam nos dedos com clique (step); em "perdeu velocidade de forma drástica", a barra cai como elevador (avalanche); em "mal sai", o Remo estala e só sai um "tic" fraco, com fumacinha.
- Impacto: em "ponta dos dedos de pele", a manopla aparece em fantasma com as pontas dos dedos cortadas, mostrando pele (scan).
- LAB: `DEDAIS DE METAL` ; `VELOCIDADE` / `DESPENCA` ; `LUVA PRECISA` / `DE PONTA NUA`
- Watt: agulha cai para 0,1.

**placar**
- Itens: `ESTALO RÁPIDO` (ok) ; `COM LUVA` (meio, "quase nada") ; `SUMIR COM TUDO` (x).
- Veredito `IMPOSSÍVEL` carimbado em vermelho.

**loop**
- Tela: o Remo de manopla, plataforma de pedra. Ele estala com força: nenhum som, nada some. Um grilo (pixel) faz cri-cri ao fundo.
- Impacto: em "nem o próprio Remo", ele encosta a orelha na manopla, confuso; em "A não ser que...", um dos cristais pisca.

### Selos de capítulo
`1 RAPIDEZ`, `2 GIRO`, `3 ATRITO`, `4 LUVA`

## FONTES

- Estalo dura ~7 ms, cerca de 20 vezes mais rápido que piscar: [Science News](https://sciencenews.org/article/finger-snap-physics-new-high-speed-video-thanos)
- Rotação de 7.800 graus por segundo e aceleração de 1,6 milhão de graus por segundo ao quadrado, a maior do corpo humano, mais que o braço de um arremessador profissional: [PopSci](https://www.popsci.com/science/finger-snapping-physics/); [Georgia Tech](https://chbe.gatech.edu/news/2021/11/oh-snap-record-breaking-motion-our-fingertips)
- Zona "na medida certa" do atrito: pouco atrito (dedos lubrificados) não armazena energia; muito atrito (borracha) reduz velocidade e aceleração; dedais de metal reduzem a velocidade de forma drástica: [Georgia Tech](https://chbe.gatech.edu/news/2021/11/oh-snap-record-breaking-motion-our-fingertips); [Acharya et al., J. R. Soc. Interface 2021 (PDF)](https://par.nsf.gov/servlets/purl/10302108)
- Conta: 7.800 ÷ 360 = 21,7 voltas por segundo ("mais de vinte").
