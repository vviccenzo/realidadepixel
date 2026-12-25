# Lições aprendidas (erros que já aconteceram)

## Câmera e composição no vertical

- **O campo horizontal é estreito.** Com o campo vertical de 30° em 9:16, a câmera enxerga só uns 17° na horizontal. Dois personagens lado a lado não cabem. Alinhe-os na direção do olhar da câmera: câmera por cima do ombro do herói, olhando para o monstro.
- **Faixas do quadro:** os títulos ocupam o topo (de y 96 até uns 180, em 360x640) e a interface do Reels ocupa a parte de baixo (abaixo de y 512). A ação importante fica entre 180 e 460.
- **Objetos atravessando o personagem ou a câmera:** gere cenários com zonas livres. No bruxo, a floresta exclui árvores da clareira entre o herói e o monstro e do caminho da câmera, e pedras e cogumelos ficam fora da linha por onde ele caminha. Um tropeço precisa de causa (a raiz atravessada).
- **Ação fora do quadro:** se a câmera ainda está se movendo durante a ação principal (sacar a espada), a ação some. Termine o movimento de câmera antes da ação.
- **Batidas e quedas** leem melhor de lado. A câmera de trás serve para a largada, mas não para o impacto, então ela migra para o lado durante a corrida.

## Direção e rotação do personagem

- O personagem olha para o **+x local**. Com `rotation.y = θ`, ele olha para (cos θ, 0, −sin θ).
- Com a câmera em +z olhando −z: `rot = -π/2` deixa o personagem de frente para a câmera, e `rot = 0` deixa ele de perfil.
- **Testar a rotação renderizando 3 variações lado a lado** sai mais rápido que tentar deduzir.
- O ombro usa Euler XYZ e o cotovelo dobra no z local. Para o **bíceps duplo de frente** (braço para o lado, antebraço para cima): `shR [-1.45, -1.57, 0]`, `elR 1.85`, e `shL [1.45, 1.57, 0]`, `elL 1.85`. Sem o giro de ±1,57 no eixo y, o antebraço dobra para a frente em vez de subir.

## Explicação

- Uma ideia por cena, com letra grande e números com unidade e "de quê" (veja [../formatos.md](../formatos.md)).
- Contas que são estimativas próprias (por exemplo 8.849 m ÷ 10⁸ ≈ 0,09 mm) precisam ser marcadas como conta própria quando apresentadas.

## Visual

- Formas geométricas puras (esfera, cone, caixa) parecem desenho infantil. Use ruído, deformação e detalhes secundários ([../visual/modelagem-organica.md](../visual/modelagem-organica.md)).
- Uma pele cinza de barba por fazer (`stubble`) em close parece máscara. Não use.
- Na conversão para material PBR (teste sem filtro), escolher a cor no meio da rampa escurece a pele. Use um índice mais claro para a pele.
- O contorno do `postProcess` (`common/scenebase.js`) pinta de preto o chão visto quase de lado, perto do horizonte: a profundidade muda tanto de um pixel para o outro que tudo vira borda. Aparece na abertura do bruxo (3,6 s), sob o braço esquerdo do monstro. No teste com Blender foi resolvido tirando o chão do mapa de contorno; no motor ainda está pendente.
- Nos quadros do Blender, modificador de subdivisão em copa de árvore é recalculado a cada quadro (13 s em vez de 3 s). Aplicar na malha uma vez só.

## Motor 2D: articulações do `put` vêm ~15 px acima do desenho (17/12/2026)

- **Erro:** no bruxo 2D a espada flutuava solta e o brilho dos olhos caía no cabelo. `inf['wrL']`, `inf['head']` etc. (retorno de `epsm.put`) ficam cerca de 15 px acima do pixel real (calibrado com um material marcador no olho e na mão).
- **Solução:** `J(inf, k)` em `episodes-2d/bruxo/epB.py` soma 15 px no y. Para os olhos, o caçador usa material branco puro só nos olhos e o quadro acha esses pixels (`find_eyes`); se a pose esconde os olhos, acha o topo da pele do rosto.
- **Cuidado:** `borracha/epR.py` usava `inf['wrL']` direto para o braço de borracha; corrigido em 17/12/2026 (soma 15 px no y).
- **Animação:** objeto preso à mão precisa sair da posição real da mão e seguir quadros-chave (saque das costas, guarda viva, golpe com antecipação). Nada de trocar de pose de uma vez.

## Roteiro: padrões da revisão do top 20 (17/12/2026)

Revisão dos roteiros 01 a 13 do top 20 (`docs/roteiros/top20/`). Erros que se repetiam e a regra para evitar:

1. **Gancho sem promessa:** 30+ palavras sem fato. Pergunta na primeira frase, uma imagem só e uma frase que antecipa a virada.
2. **Fato mais forte escondido ou ausente:** listar os fatos por surpresa antes de escrever; o primeiro da lista entra no gancho.
3. **Números demais por cena:** um número falado por cena, no máximo dois; o resto só na tela.
4. **Unidade que ninguém visualiza** (newton, gigapascal, graus por segundo ao quadrado): falar a comparação e deixar a unidade na tela.
5. **Frase de enchimento depois do fato:** se não traz dado novo nem piada, sai.
6. **Superlativo errado:** conferir o que o estudo mediu ("mais rápido" e não "mais forte"; "mais tenaz" e não "mais resistente") e dizer "já medido".
7. **Recorde que envelhece:** toda frase com "recorde", "maior" ou "mais" é pesquisada de novo no dia da gravação; a tela mostra o ano.
8. **Conta de cabeça:** toda conta roda em código, com as unidades escritas (o encolher errou a densidade por mil: mm³ tratado como cm³).
9. **Pergunta de virada forçada:** "E no humano?" só quando a frase seguinte fala do corpo; senão a cena começa direto no fato.
10. **Placar que repete o episódio:** três itens de duas ou três palavras e o veredito, em até 30 palavras.
11. **Veredito previsível** (9 de 13 "impossível"): abrir pelo que já existe e fechar com contagem ("um de três").
12. **Piada que contradiz a ciência:** o loop usa um número que o episódio sustenta (2 g não vira ninguém em tapete).
13. **Forma sempre igual:** três capítulos como padrão; o quarto só quando é a virada.
14. **Tela carregada:** no máximo dois títulos por cena.
15. **Fonte secundária:** citar o artigo; matéria de divulgação só como apoio.
16. **Detalhes que escapam** (gênero de quem é citado, selo diferente entre tabelas, duração que não bate): uma passada final só de consistência.

Duração: o Instagram aceita Reels de até 3 minutos, então 100 a 120 s não é barrado. Para testar ~85 s, cada roteiro revisado tem uma cena candidata a corte.

## Cenário de "fase de videogame" lembra franquia (pulo-game, 17/12/2026)
- Erro: céu azul + morros verdes redondos + nuvens brancas + blocos de tijolo flutuando + chão xadrez = cara de jogo de plataforma famoso, mesmo sem "?" nem cano.
- Solução: trocar a combinação inteira, não só um item: céu de entardecer (roxo/laranja), mesas angulosas escuras, chão em camadas, caixote de metal rebitado no lugar do tijolo.

## Articulações em escala diferente de ~0,8 (raiva, 18/12/2026)
- Erro: o `info` de `rig.render` não multiplica as posições das articulações pela escala; a correção de +15 px do `kit.J` só acerta perto da escala 0,8. Em personagem inflado (gigante) ou encolhido, objeto preso na mão sai do lugar.
- Solução: calcular a posição real da articulação na escala usada (ver `putc()` em `episodes-2d/raiva/ep_raiva.py`).

## DeLorean (23/12/2026)

- **Número decimal na legenda:** "um vírgula vinte e um gigawatts" virava "UM VÍRGULA 21 GW". `numerar()` em `episodes-2d/delorean/padrao2.py` agora junta em "1,21 GW". Copiar esse arquivo para os próximos episódios.
- **Palavra solta na linha de cima:** "E / SÓ 130 CAVALOS" acontecia quando só sobravam palavras de ligação. Corrigido em `linhas()` no mesmo arquivo.
- **Render em 4 partes paralelas** (`render.sh`) leva cerca de 50 s para 103 s de vídeo.
- **Pronúncia de "DeLorean":** o edge-tts (Antonio) lia "dji-lorian". No texto falado, escrever **"Delórean"**; o `DISPLAY` de `padrao2.py` devolve "DELOREAN" na legenda (mesmo truque do Uót/WATT). Para nome estrangeiro, gerar amostras com grafias diferentes antes da narração completa.

## Lote "temas com obras" (23/12/2026)

- `titanic/objetos.py` reúne cenários e objetos comuns (espaço, lab, quintal, Terra, Sol, explosão, casa, cidade); `titanic/eventos.py` escreve os efeitos sonoros em texto (cena | palavra efeito).
- "um por cento" virava "1 POR 100" na legenda: juntar em `1%` no `words.json`. Números tipo "trezentos bilhões" viram fila de zeros: trocar por `300` + `BILX` (o `DISPLAY` mostra BILHÕES).
- `putc(rot=)` conta quartos de volta, não graus. Para cair de verdade, usar `girado()`.
- Tremida com `np.roll` puxava a cor da borda oposta: a borda agora repete a linha vizinha.
- Personagem fora da estufa ou da nave precisa de capacete.
- Personagem em escala acima de 0,9 saía com o topo da cabeça cortado reto: a tela do `sprite()` (`epsm.py`) agora cresce com a escala.
- Personagem de capacete não se resolve trocando a cor do cabelo (o rosto fica exposto): desenhar por cima da articulação `head`, como o `elmo()` de `ferro/`. Trocar também o material `pele` para cobrir braços e mãos.
- Contagem na tela deve bater com o número falado (800 carros = 800 desenhos).
- `line()` grossa e inclinada vira polígono: para cápsula ou lâmina, usar máscara de distância ao segmento.
- "dois metros e quarenta" vira "2 M / E 40" na legenda: juntar em `2,4 M` no `words.json`.

## Onda 1 e o diretor (24/12/2026)

- **Falta de detalhe:** o usuário comparou com o DeLorean ("muito mais trabalhado"). Mínimo agora: objeto principal com muitas peças, cenário com camadas, traje com acessórios. Ver `docs/diretor.md`.
- **Cenário parado atrás de quem corre:** o motor desloca as camadas sozinho. Não montar corrida sem isso.
- **"milhões de pelinhos" virava "1.000.000 DE PELINHOS"** e "dois mil, trezentos e quatro" virava "2000, 304": corrigido em `_motor/padrao2.py`.
- **Personagem em pé em cima do rio ou do mar:** usar `pier`, `selva` ou `praia`; `rio`, `lago` e `mar` são só água.
- **Painel com mais de umas 16 letras** encolhe até ficar ilegível: encurtar o texto.
- **Trança, corda e gancho** precisam encostar no ponto de onde saem (janela, parede).

## Diretor e catálogo (ondas 1 e 2, dez/2026)

- **Canto do Watt:** o diretor desvia sozinho objetos e personagens do canto do medidor; não precisa mais acertar isso no roteiro.
- **Título de capítulo:** até 14 letras. **Painel:** até 17; acima disso a letra encolhe e fica ilegível no celular.
- **Mexeu no motor com fila rodando?** Importar o módulo antes de sair (`python3 _motor/valida.py <ep>`): um erro de sintaxe derruba todos os renders seguintes.
- **`_motor/valida.py`** desenha cada objeto e pose do roteiro sem precisar da voz e pega argumento errado em segundos. Não testa os cenários: isso só aparece na folha de contato.
- **Cenário de água** (`mar`, `rio`, `lago`): personagem de pé precisa de `pier`; o diretor já o coloca em cima dele.
- **Aspas na fala** viram "?" na legenda (a fonte não tem o sinal). Escrever sem aspas.
- **Objeto genérico engana:** uma lista de compras no papel de laudo médico passou no roteiro e só foi vista na folha. Conferir se o desenho diz a mesma coisa que a fala.

## Diretor: o que costuma dar errado (ondas 3 a 6)

- Narração sem aspas nem apóstrofo; argumento de objeto dentro da cena também sem aspas, e rótulo de barra sem sublinhado.
- Painel com mais de 16 letras encolhe até ficar ilegível; título de cima com mais de 4 linhas (título + obra) trava o render. Rodar a folha de cenas pega os dois.
- `ok` e `xis` caem em cima do rótulo da direita em `barras` e `osso-tempo`: não usar nesses.
- `corre` e `ninja` em cenário fechado mostram esteira; para correr de verdade, usar cidade ou campo.
- O nome do objeto engana (relogio marca hora aleatória, planeta-azul não é a Terra, medula é um osso cortado). Olhar a folha antes de mandar para o render e conferir se a hora, o planeta e o rótulo batem com a fala.
- `altura(NOME=1.50)` é em metros; `g.t` escreve centralizado no x.
- `capa` recebe comprimento e largura como fator (perto de 1), não em pixels: capa(vermelho, 34, 30) cobre a tela.

## Peças de traje e objetos: unidades (onda 7)

- `emblema(m, 'circulo', 3, 1.2)`: tamanho é fator perto de 1. Com 4 a 7, vira uma cruz gigante que cobre o Remo.
- `saiote` usa comprimento em pixels (8 a 14); `capa` usa fator perto de 1.
- Placa com até 16 letras; acima disso o texto encolhe e fica ilegível. Título (sem a obra) com até umas 18 letras.
- `xis` e `ok` tampam o rótulo da direita em gráficos: não usar em `barras`, `osso-tempo`, `baco-bajau`.
- Objeto genérico (veia, peixe, régua) no lugar do certo confunde: se a fala é específica, desenhar a peça.
- Mudança em arquivo do motor com fila rodando: testar numa cópia e trocar de uma vez, porque o próximo vídeo já carrega o arquivo novo.

## Portões de verificação (25/12/2026)
A segunda pesquisa e a leitura crítica mudaram os roteiros de jogos já escritos:
- "Três recargas e acabou a munição" era falso: sobra o pente que está na arma. Conta simples também precisa ser refeita.
- "Correndo o tiro se espalha" vale para fuzil; quase toda pistola perdoa. Dizer o limite na fala.
- Troca em "um segundo" é regra de treino; os sites que medem usam até 3 s.
- "Você" mudava de pessoa no meio do desarme falso. Trocar de lado só com aviso.
- Relógio e placar da tela voltavam no tempo entre uma cena e outra: conferir a sequência na folha de quadros.

## Jogos: lições dos vídeos 02 a 06 (25/12/2026)

- **Definir o nome do canal antes de renderizar.** Os seis primeiros vídeos terão de ser gerados de novo só para receber o nome.
- Título e aviso de abate disputam o topo da tela: o rótulo "o que ele vê" fica à esquerda (y 42) e o abate à direita (y 34).
- Dois bonecos na mesma linha se escondem: deslocar o de trás uns 0,5 m para o público ver que são dois.
- Palavra entre aspas na fala chega com aspas nos tempos: `armas.js` e `comum.js` já tiram; não buscar `"vou"` com aspas.
- Planta de cima: usar escala que encha o quadro, senão os rótulos cobrem os bonecos.
