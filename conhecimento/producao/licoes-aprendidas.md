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

## Estilo edit (25/12/2026, `edit-kit/`)

- Texto fica fora da câmera: tremida, zoom e brilho só na imagem. Cartão entra com efeito em 0,1 s e depois para.
- Transição lateral rápida sem borrão forte piscava (6 flashes por segundo). Borrar mais resolveu.
- Render em partes: juntar com a mesma compressão em todas e conferir o ritmo dos quadros. Antes o corte escorregava 2 a 3 quadros.
- Medir o render de verdade, não só um quadro isolado: os números ficaram bem diferentes.
- Cabelo do Remo: volume largo atrás parece cogumelo e tufo curto no topo parece gominho. Lados curtos, nuca rente, topo liso.

## Direção e velocidade (26/12/2026, `edit-kit/`)

- Cena sem relação com a fala, rosto de tapa-buraco e zoom automático passam despercebidos por quem monta. Agora o kit confere: ver `direcao-de-cena.md`.
- O corte tem que cair na palavra em que o assunto muda, não na metade do tempo da frase.
- O gargalo do render não era só o EffectCraft: ir e voltar de arquivo PNG e desenhar o mesmo boneco de novo também pesavam. `direto.py` faz tudo na memória e o boneco pronto fica guardado em `_cache/bonecos`.
- Roteiro trocado por outro com menos falas quebrava ao ler a narração antiga. A leitura antiga agora é descartada.
- Cena que recebe o relógio das palavras precisa ter `m` como segundo argumento. Decidir pela quantidade de argumentos quebrou cenas antigas.

## Refazer vídeos e canal de jogos (26/12/2026, `edit-kit/`)

- Os roteiros de antes da regra de checar duas vezes têm erro: o da rampa culpava o motor pelo bico. Refazer inclui checar de novo, em outros sites.
- `~` esconde a legenda da primeira frase. Só usar se o cartão já estiver na tela desde o começo: sem som, o gancho some.
- Conferir quadros no meio de cada plano, não só o primeiro: o martelo batia de baixo para cima e o prato estourava de branco.
- Número ou rótulo dentro da cena fica entre y 160 e 330. Acima o cartão cobre, abaixo a legenda cobre.
- A conferência do fim com o começo contava cartão e legenda, e reprovava emenda certa em fundo claro. Agora olha só a imagem.
- Vídeo sobre jogo: o clima tem que lembrar o jogo citado (cor, luz, câmera, tipo de golpe, lugar do placar). A primeira caverna de Hollow Knight saiu azul e alegre demais e foi recusada. Personagem e cenário continuam desenho nosso.

## Curta 3D "88" (DeLorean, 27/12/2026)

- **Prévia em 270x480 antes do render final:** 600 quadros em cerca de 25 min na nuvem. Em 1080x1920 com 40 amostras, um quadro levou de 4 a 7 min no processador: final só com placa de vídeo.
- **Água batendo na roda pisca:** muitas gotas claras trocando de lugar a cada quadro reprovaram no teste de flashes (`filme/flashes.py`). Reduzir a quantidade de gotas resolve; medir sempre no vídeo editado.
- **Render na placa do usuário:** um quadro por vez, retomável, com `filme/vigia.py` lendo a temperatura entre os quadros e durante eles.
- **`start /b` em arquivo .bat desliga o Ctrl+C:** chamar o programa direto e baixar a prioridade por dentro dele.
