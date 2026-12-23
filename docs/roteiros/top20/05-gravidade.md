# 05. Treinar em gravidade 100 vezes maior

- **Inspiração (só referência interna, não citar no vídeo):** a sala/nave de treino com gravidade aumentada de um anime de luta clássico.
- **Título no vídeo:** "Treinar com 100x a gravidade?" / "Ficção científica na vida real"
- **Duração estimada:** ~97 s (254 palavras com a voz a +15%)
- **Veredito:** impossível (100 g esmaga; o que funciona é carga aos poucos)

## ROTEIRO

```
# gancho
E se você treinasse com cem vezes a gravidade da Terra, pra sair derrubando montanha? O recorde humano não chega nem à metade disso... e durou um segundo. O Remo, nossa cobaia, testa... e o Uót, nosso medidor, dá a nota.

# peso
Primeiro, a conta. O Remo pesa setenta quilos. Com cem vezes a gravidade, ele pesaria sete toneladas... o mesmo que um caminhão pequeno. E o coração teria que bombear um sangue cem vezes mais pesado até a cabeça.

# recorde
E o recorde de verdade? Em mil novecentos e cinquenta e quatro, um médico da Força Aérea americana freou num trenó-foguete com quarenta e seis vírgula dois g. Durou pouco mais de um segundo... e ele saiu com hematomas e ficou cego por um tempo.

# desmaio
E o perigo começa muito antes. Em testes com pilotos, quatro vírgula sete g, da cabeça aos pés, já podem fazer alguém desmaiar: o sangue não sobe até o cérebro. Cem g é mais de vinte vezes isso. O herói apagaria antes do primeiro passo.

# piloto
E o que funciona? Pilotos de caça treinam numa centrífuga, que aumenta a gravidade aos poucos. Com roupa especial e apertando os músculos, o treino vai no máximo até nove g. Pra ficar forte, não precisa mudar a gravidade: basta aumentar o peso aos poucos.

# placar
Nota do Uót: impossível. Cem g não treina ninguém: esmaga.

# loop
E o Remo? Ligou a gravidade no dez, só pra testar... e virou tapete. Desligou tudo, levantou... e pegou um halter pequeno. Esse treino funciona. E você: entraria nessa sala?
```

> **Revisão de 17/12/2026 aplicada ao roteiro.** Mudanças nesta revisão: gancho antecipa o recorde; 4,7 g agora vem com o contexto (testes com pilotos); loop trocou a gravidade 2 por 10, porque com 2 g ninguém vira tapete e a piada contradizia o episódio. Design do loop: o mostrador vai só até o 10.
> O design segue o da primeira versão; as deixas de animação que mudaram com o texto devem ser conferidas na hora de montar o episódio.


> **Revisão padrão v2 (18/12/2026):** gancho mais curto, com o Uót e "nossa cobaia"; "E no humano?" virou "E o recorde de verdade?" (o episódio inteiro já é sobre o corpo humano); saiu o "onze vezes" (fica só o "mais de vinte vezes" do desmaio); placar de 5 s. O loop mostra o que funciona: o Remo desliga a sala e pega um halter. Termina com pergunta.

**Contagem de palavras:** 254 (gancho:41, peso:38, recorde:45, desmaio:45, piloto:45, placar:10, loop:30; padrão v2, sem os nomes de cena).

**Pergunta de virada:** nenhuma "E no humano?". A cena `recorde` abre com "E o recorde de verdade?": o episódio inteiro já é sobre o corpo humano, então "E no humano?" ficaria vazio. Na cena `piloto` a pergunta é "E o que funciona?", porque o assunto é um equipamento (centrífuga).

**Cuidado da marca:** a cena do desmaio e o loop não podem parecer desafio para imitar; nada de "segure a respiração" ou dicas de treino extremo.

## DESIGN

### Paleta e acento por capítulo

| Cena | Selo | Acento (hex) | Cenário |
| --- | --- | --- | --- |
| gancho | (sem selo) | âmbar `#F2A83B` | sala de treino redonda e metálica, painel de gravidade na parede, janela para o espaço |
| peso | `1 PESO` | verde `#5FD068` | mesma sala, balança gigante no chão |
| recorde | `2 RECORDE` | rosa `#E85A9B` | deserto ao meio-dia com trilho comprido e trenó-foguete |
| desmaio | `3 DESMAIO` | ciano `#4CC9E8` | fundo escuro com o corpo do Remo em corte (raio X do sangue) |
| piloto | `4 PILOTO` | lilás `#A77BE8` | hangar com centrífuga de braço longo girando |
| placar | `PLACAR` | âmbar `#F2A83B` | painel do Watt |
| loop | (sem selo) | âmbar `#F2A83B` | sala de treino do gancho |

### Visual (original)

- **Remo fantasiado:** regata cinza-grafite e calça de treino escura, faixa de pulso laranja nos dois braços, toalha no pescoço. Sem quimono laranja e azul, sem cabelo espetado, sem símbolo nas costas.
- **Sala de treino:** cápsula redonda de metal azul-acinzentado com rebites, painel de botões com um mostrador grande de 1 a 100 (não o painel famoso de cúpula); luz âmbar quando liga.
- **Trenó-foguete:** carrinho prata sobre trilho, com bico de foguete laranja; o médico é uma figura genérica de capacete e macacão branco (não o Remo).
- **Centrífuga:** braço longo branco com cabine na ponta, girando em volta de um eixo; o Remo dentro, de roupa verde-oliva de piloto com calças infláveis.

### Por cena

**gancho**
- Tela: o Remo na cápsula, alongando; painel na parede.
- Anima: em "cem vezes a gravidade", o mostrador gira de 1 a 100 com clique (step) e a luz fica vermelha; em "derrubando montanha", corte rápido de um soco imaginário que racha uma montanha ao fundo da janela. Watt antes de 3 s.
- Impacto: em "dá a nota", o chão vibra (avalanche baixinho) e o Watt pula no canto.
- LAB: `100 VEZES` / `A GRAVIDADE?`

**peso** — `1 PESO`
- Tela: balança gigante; o Remo sobe e o visor marca "70 KG"; depois "7.000 KG" com um caminhão pequeno aparecendo no outro prato.
- Anima: em "setenta quilos", visor normal; em "sete toneladas", o número dispara (cada zero entra com step) e o caminhão desce no outro prato, equilibrando; em "sangue cem vezes mais pesado", raio X mostra gotas caindo pesadas para os pés; em "até a cabeça", o coração pisca vermelho, esforçado.
- Impacto: em "caminhão pequeno", o ponteiro bate no fim e treme (catch).
- LAB: `70 KG VIRA` / `7 TONELADAS` ; `PESO DE UM` / `CAMINHÃO`
- Watt: agulha 0,3.

**recorde** — `2 RECORDE`
- Tela: deserto, trilho comprido; trenó-foguete; contador de "g" no canto.
- Anima: em "mil novecentos e cinquenta e quatro", data em carimbo de época; em "trenó-foguete", o trenó dispara com rastro de fogo (whoosh); em "freou", trava com nuvem de poeira e o contador mostra "46,2 G"; em "cego por um tempo", a tela escurece por um instante e volta embaçada.
- Impacto: em "quarenta e seis vírgula dois", tremida forte de tela (shatter curto).
- LAB: `1954: 46,2 G` ; `POUCO MAIS DE` / `1 SEGUNDO` ; `HEMATOMAS E` / `CEGUEIRA`
- Watt: agulha 0,2.

**desmaio** — `3 DESMAIO`
- Tela: corpo do Remo em corte, coluna de sangue vermelho do coração até a cabeça; medidor "G" ao lado; o mostrador de 100 em fantasma.
- Anima: em "quatro vírgula sete g", o sangue escorre para as pernas e a cabeça fica cinza (scan); em "não sobe até o cérebro", setinhas tentam subir e caem; em "primeiro passo", o Remo da ficção cai de cara (bounce, sem se machucar); em "vinte vezes", 20 medidores de 4,7 empilham até 100.
- Impacto: em "desmaiar", a tela inteira vira cinza e volta (fail).
- LAB: `4,7 G:` / `JÁ PODE APAGAR` ; `100 G =` / `+20 VEZES ISSO`
- Watt: agulha 0,05.

**piloto** — `4 PILOTO`
- Tela: centrífuga girando no hangar; o Remo na cabine com a roupa inflável; medidor sobe "3... 6... 9 G" e trava.
- Anima: em "aumenta a gravidade aos poucos", a velocidade da centrífuga cresce em degraus; em "apertando os músculos", as pernas e a barriga do Remo ficam tensas e a roupa infla (whoosh de ar); em "nove g", o medidor trava com faixa vermelha; em "aumentar o peso aos poucos", corte para o Remo na academia empilhando anilhas de 1 em 1.
- Impacto: em "nove g", stamp "LIMITE DO TREINO".
- LAB: `TREINO VAI` / `ATÉ 9 G`  ; `MAIS PESO,` / `AOS POUCOS`
- Watt: agulha sobe para 0,25 (o caminho real).

**placar** (~5 s)
- Sem lista de itens: carimbo `IMPOSSÍVEL` (stamp, 'big'); em "esmaga", o carimbo amassa um halter de brinquedo.

**loop**
- Tela: sala de treino do gancho. O Remo gira o mostrador até o 10, confiante; ele achata no chão como um tapete (formas viram uma panqueca com a cara dele), piscando.
- Impacto: em "virou tapete", squeak e poeira; em "desligou tudo", o mostrador volta ao 1 e ele se descola do chão; em "halter pequeno", ele levanta um halter com uma mão, sorrindo (bounce), e o Watt faz 'wow'. Último quadro igual ao primeiro do gancho (loop), sem quadro preto nem clarão.

### Selos de capítulo
`1 PESO`, `2 RECORDE`, `3 DESMAIO`, `4 PILOTO`

## FONTES

- 1954: médico da Força Aérea dos EUA aguentou 46,2 g por pouco mais de um segundo num trenó-foguete, com hematomas e cegueira temporária: [US Air Force](https://www.af.mil/News/Article-Display/Article/555822/60-years-later-earning-the-title-the-fastest-man-on-earth/)
- Com 4,7 g (da cabeça aos pés) um piloto já pode desmaiar, porque o sangue não chega ao cérebro: [Whinnery e Forster, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3710154)
- Centrífuga: alunos são treinados até no máximo 9 g, com o aumento de força aos poucos e a manobra de contração muscular: [AFRL, ficha da centrífuga humana](https://www.afrl.af.mil/About-Us/Fact-Sheets/Fact-Sheet-Display/Article/2333796/711-hpw-human-rated-centrifuge/); [US Air Force](https://www.af.mil/News/Article-Display/Article/1595781/only-dod-human-rated-centrifuge-gains-full-operational-capability/)
- Roupa anti-g com bolsas de ar na barriga e nas pernas: [Air & Space Forces Magazine](https://www.airandspaceforces.com/article/1091glock/)
- Contas: 70 kg × 100 = 7.000 kg = 7 toneladas (caminhão pequeno é comparação aproximada); 100 ÷ 4,7 = 21,3 ("mais de vinte vezes"); 100 ÷ 9 = 11,1 ("onze vezes").
