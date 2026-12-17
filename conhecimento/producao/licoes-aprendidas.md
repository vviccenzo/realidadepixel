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
- **Cuidado:** `borracha/epR.py` usa `inf['wrL']` direto para o braço de borracha, então ele sai um pouco acima da mão.
- **Animação:** objeto preso à mão precisa sair da posição real da mão e seguir quadros-chave (saque das costas, guarda viva, golpe com antecipação). Nada de trocar de pose de uma vez.
