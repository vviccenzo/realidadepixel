# 18. Armadura voadora

- **Inspiração (não citar no vídeo):** o herói bilionário da armadura vermelha e dourada. O traje real citado é o de uma empresa britânica (não citar marca no vídeo).
- **Título genérico:** "A armadura voadora".
- **Duração estimada:** ~112 s (299 palavras, voz a +15%).
- **Pergunta de virada:** nenhuma "E no humano?" (o tema é tecnologia). As viradas são "o problema é o tanque" e "E a casca de metal?"; "E na vida real?" ficaria redundante porque o primeiro trecho já diz "isso existe".
- **Por que é/não é possível e o que precisaria:** voar com jatos já é real (4 min, 136 km/h). A blindagem é que mata: 1 cm de aço no corpo inteiro pesa quase todo o empurrão das turbinas. Precisaria de turbinas muito mais fortes (e mais combustível, que pesa) ou de uma casca leve como roupa.

## ROTEIRO

```
# gancho
E se você tivesse uma armadura voadora? Jatos nos braços, casca de aço e voo por cima da cidade, sem asa nenhuma. O Remo, nosso cobaia, vai testar.

# existe
Primeiro, a surpresa: isso existe. Um traje com cinco turbinas pequenas, duas em cada braço e uma nas costas, voa de verdade. Juntas, elas somam mil e cinquenta cavalos de potência... mais que dez carros de cem cavalos. E nada de asa: quem segura o piloto no ar é só o empurrão dos jatos.

# recorde
E é rápido. Em dois mil e dezessete, o recorde de velocidade com esse tipo de traje era de cinquenta e um quilômetros por hora. Em dois mil e dezenove, já era de cento e trinta e seis... mais rápido que carro na estrada. Mais que dobrou em só dois anos.

# tanque
O problema é o tanque. As turbinas bebem combustível tão rápido que um voo dura uns quatro minutos... mais ou menos o tempo de uma música. Pra cruzar a cidade de verdade, o traje teria que levar muito mais combustível. Só que combustível pesa... e aí precisa de mais turbina pra carregar.

# blindagem
E a casca de metal? As turbinas empurram cento e quarenta e quatro quilos. Uma pele de aço de só um centímetro, cobrindo o corpo inteiro, pesaria uns cento e trinta e três quilos. A blindagem sozinha já gasta quase toda a força... e não sobra nada pro piloto. Pra dar certo, precisaria de turbinas muito mais fortes, ou de uma casca leve como roupa.

# placar
Placar do Watt: voar com jatos, sim, por quatro minutos. Velocidade de estrada, sim. Casca de aço, não. Veredito: a armadura voadora é possível em parte... ela voa, mas só se for leve feito roupa.

# loop
E o Remo? Ligou os jatos com tudo... e a armadura voou sem ele. A não ser que...
```

**Contagem:** 299 palavras (gancho 28, existe 54, recorde 51, tanque 52, blindagem 65, placar 35, loop 18).

## DESIGN

### Paleta e acentos
| Cena | Cenário | Acento |
|---|---|---|
| gancho | telhados da cidade ao entardecer, antenas e caixas d'água | `#2EC4B6` (verde-petróleo dos jatos) |
| 1 existe | campo aberto com grama baixa, céu claro | `#FFB703` (chama amarela) |
| 2 recorde | lago com boias marcando um percurso | `#3A86FF` (azul) |
| 3 tanque | posto/hangar com galão e cronômetro gigante | `#FB5607` (laranja de alerta) |
| 4 blindagem | oficina de ferreiro com balança grande | `#8D99AE` (aço) |
| placar/loop | sala do Watt / quintal do Remo | `#2EC4B6` |

### Visual original da armadura (Remo no gancho)
- **Cores:** verde-petróleo e grafite fosco com detalhes cobre (nada de vermelho e dourado).
- **Silhueta:** mais "de oficina" que de herói: ombreiras arredondadas tipo capacete de mergulho, capacete com **visor horizontal único, redondo nas pontas** (nada de máscara com olhos recortados e boca em fenda), sem disco brilhando no peito. No peito, só uma placa com rebites.
- **Jatos:** cilindros curtos nos antebraços (como o traje real) e uma mochila com um bocal; chama amarela com miolo branco.
- **Traje real (cena 1 e 2):** piloto genérico de capacete branco e macacão preto, sem marca nem logotipo; turbinas cinza nos braços e nas costas.

### Cenas
**gancho:** Remo de armadura em cima de um telhado; flexiona os joelhos (antecipação), jatos acendem em "jatos nos braços" (**whoosh**), sobe em arco sobre a cidade em "voo por cima da cidade". Em "casca de aço", bate no peito e faz "clang" (**stamp**). Selo "ARMADURA" em "vai testar".

**1 existe:** piloto real no campo com 5 turbinas: elas acendem uma por uma em "duas em cada braço e uma nas costas" (contador 1 a 5 em cima). Em "mil e cinquenta cavalos", fileira de 10 carrinhos e meio aparece (ícones), um de cada vez (**avalanche**). Em "só o empurrão dos jatos", setas de empurrão apontam pra baixo e o piloto flutua (parado vivo, oscilando 2 px).
- Títulos: `5 TURBINAS` / `1.050 CAVALOS` / `= 10 CARROS / DE 100 CAVALOS` / `ASA? NENHUMA`.

**2 recorde:** gráfico de barras com dois anos: barra 2017 cresce até "51 KM/H"; barra 2019 cresce até "136 KM/H" e passa um carro de estrada desenhado ao lado (**whoosh**). Seta "x2" pisca em "mais que dobrou" (**stamp**).
- Títulos: `2017: 51 KM/H` / `2019: 136 KM/H` / `MAIS QUE DOBROU / EM 2 ANOS`.

**3 tanque:** cronômetro gigante começa em 4:00 e corre; ao lado uma barra de música tocando (ícone de fone, sem nota musical, a fonte não tem o símbolo) em "tempo de uma música". Em "combustível pesa", Remo adiciona galões nas costas e o voo afunda (**fail**); adiciona turbina, adiciona galão... ciclo em 3 passos.
- Títulos: `VOO: CERCA DE / 4 MINUTOS` / `= 1 MÚSICA` / `MAIS TANQUE = / MAIS PESO`.

**4 blindagem:** balança grande: no prato da esquerda, setas de empurrão "144 KG"; no da direita, cai uma casca de aço do tamanho do Remo "133 KG" em "cento e trinta e três" (**stamp** pesado + tremida). A balança quase empata; Remo tenta subir no prato e ela desce (**fail**). Em "leve como roupa", a casca vira um tecido que flutua.
- Títulos: `EMPURRÃO: / 144 KG` / `1 CM DE AÇO / NO CORPO: 133 KG` / `SOBRA: / QUASE NADA`.

**placar:** Itens: `VOAR COM JATOS` (ok, "4 minutos"), `VELOCIDADE` (ok, "136 km/h"), `CASCA DE AÇO` (x). Veredito: **EM PARTE** (**stamp**).

**loop:** quintal; Remo liga os jatos com tudo em "com tudo", a armadura dispara pra cima vazia (**whoosh**) e ele fica no chão com a roupa escura de sempre, olhando pra cima, com o capacete ainda na mão. Armadura vira um pontinho no céu. "A não ser que..." pontinho começa a voltar.

### Selos de capítulo
`1 EXISTE` · `2 RECORDE` · `3 TANQUE` · `4 CASCA`

### Placar (ícones)
| Item | Ícone |
|---|---|
| Voar com jatos | ok (4 minutos) |
| Velocidade de estrada | ok |
| Casca de aço | x |
| Veredito | EM PARTE |

## FONTES
- Traje de jato mais rápido: 136,89 km/h, 2019 (recorde mundial): [Guinness](https://www.guinnessworldrecords.com/world-records/494369-fastest-speed-in-a-body-controlled-jet-engine-powered-suit.html).
- Primeiro recorde, 2017: 51,53 km/h: [Guinness 2017](https://www.guinnessworldrecords.com/news/2017/11/video-real-life-iron-man-sets-jet-suit-speed-record-for-guinness-world-records-d-501623).
- Cinco microturbinas (duas em cada braço e uma nas costas), cerca de 1.050 cavalos, 144 kg de empuxo: [ASME, "Iron Man Lives"](https://asme.org/topics-resources/content/iron-man-lives); [Wikipedia, Daedalus Flight Pack](https://en.wikipedia.org/wiki/Daedalus_Flight_Pack). (Versões mais novas têm mais turbinas; o vídeo descreve a do recorde.)
- Voo típico de até ~4 minutos: [Flying Magazine](https://www.flyingmag.com/jet-suit-maker-demonstrates-high-flying-tech-in-military-applications/); [IMechE](https://imeche.org/news/news-article/feature-meet-the-man-who-defies-gravity).
- Área da pele de um adulto ~1,7 m²: [Citizendium, Body-surface area](https://www.citizendium.org/wiki/Body-surface_area); [Wikipedia, Body surface area](https://en.wikipedia.org/wiki/Body_surface_area).
- Densidade do aço comum: 7,85 g/cm³: [The Physics Factbook](https://hypertextbook.com/facts/2004/KarenSutherland.shtml).
- **Contas:** 1.050 cv / 100 cv = 10,5 carros; 136,9 / 51,5 = 2,7 ("mais que dobrou"); casca de aço = 1,7 m² x 0,01 m x 7.850 kg/m³ = 133 kg (contra 144 kg de empuxo total).
- **Observação:** "136 km/h é mais rápido que carro na estrada" usa o limite de rodovia brasileiro (até 110-120 km/h), sem número no vídeo.
