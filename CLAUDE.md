# realidadepixel: instruções para o Claude

Vídeos verticais (1080x1920, 30 fps) em pixel art da série **"Ficção científica na vida real"** (@realidadepixel), gerados 100% por código. Responda ao usuário em **português (PT-BR)**.

## Antes de qualquer coisa

1. Leia `README.md` e `conhecimento/README.md`.
2. **Consulte `conhecimento/` antes de pesquisar na internet.** Só pesquise o que faltar, e depois **registre o que achou** (fato + número + link da fonte) no arquivo do episódio em `conhecimento/episodios/`.
3. Fatos marcados como "link não registrado" precisam ser confirmados antes de ir para um vídeo novo.

## Regras fixas (não quebrar)

- **Nada de franquias:** (desde 23/12/2026 o usuário liberou citar obras pelo nome; veja o fim de `conhecimento/restricoes-e-marca.md`) nenhum nome, símbolo ou design de personagem existente (anime, jogos, filmes). Mesmo com imagem de referência do usuário, crie um design original. Veja `conhecimento/restricoes-e-marca.md`.
- **Manter o filtro pixel** (paleta de 48 cores, pontilhado, render interno 360x640 ampliado 3x). Decisão do usuário: o problema eram as formas geométricas, não o filtro. Use modelagem orgânica (`episodes/bruxo/organic.js`).
- **Animação viva, nunca pose parada misturada:** quadros-chave com curvas, atraso em cadeia, molas e "parado vivo" (`episodes/bruxo/anim.js`; estudo em `conhecimento/animacao/`). Personagem não se ajoelha nem trava sem motivo.
- **Didática:** uma ideia por trecho, texto grande, números explicados com comparações do dia a dia. Informação "largada" na tela é o erro mais criticado.
- **Áudio final:** cerca de -14 LUFS, pico abaixo de -1 dB (comando em `conhecimento/producao/pipeline-e-audio.md`).

## Motor 2D em Python (motor atual dos vídeos)

Os episódios desde o supersoldado usam o **motor 2D em Python** (`motor2d/`), e não o motor JS de `episodes/`. **Leia `docs/motor-2d.md` antes de mexer em animação.**

- Arte em 270x480 ampliada 4x; personagens em formas 3D (SDF) com sombreamento de 4 tons; animação a 12 fps; paleta fechada por episódio.
- Personagem fixo: **Remo, o cobaia**. O design oficial é a variante D: `motor2d/remo2.py`, função `remo_canon()`.
- Exemplo completo: `cd motor2d && python epd.py --frames 1,9.5` (stills) e `python epd.py 0 75.79 video` (render).
- Voz (ElevenLabs), legenda e mixagem: `tools/voz/voz.py` (guia em `tools/voz/README.md`).
- Código de cada episódio já feito: `episodes-2d/<ep>/` e os `.tar.gz` em `_novos/`.

## Fluxo de trabalho

1. Para episódio novo: roteiro primeiro (ver `docs/roteiros/` como exemplo) e aprovação do usuário antes do vídeo.
2. Confira **quadros soltos** antes do render completo: `node render.mjs <ep> --frames 3,12.5` e olhe os PNGs em `episodes/<ep>/stills/` (enquadramento vertical, texto legível, personagem não atravessa objetos).
3. Render completo: `node render.mjs <ep>` → `episodes/<ep>/out.mp4`. Depois, uma folha de contato com 1 quadro por segundo para revisar.
4. Registre erros novos e soluções em `conhecimento/producao/licoes-aprendidas.md`.
5. Publicar: commit e push para `origin main` (github.com/vviccenzo/realidadepixel), ou `publicar-no-github.bat "mensagem"`.

## Portões de verificação (pedido do usuário em 25/12/2026)

- Todo fato de roteiro é pesquisado **duas vezes na internet, com sites diferentes na segunda passada**. Vale para qualquer vídeo novo.
- No quadro de jogos (`jogos/`) isso é obrigatório pelo programa: leia `tools/portoes/README.md`. Só enviar `pronto.mp4`, que nasce depois dos seis portões. Não afrouxar `regras.json` para um vídeo passar.

## Mapa

- `common/`: motor compartilhado (quadro, paleta, materiais, personagem, HUD, fonte, áudio).
- `episodes/<ep>/`: `timeline.js` (roteiro em dados), `scenes.js`/`scene.js`, `fx.js`, `models.js`; o bruxo tem `anim.js`, `hero.js` e `organic.js`.
- `conhecimento/`: pesquisas, fontes, técnicas e lições.
- `publicar/`: painel local que prepara os vídeos para cada rede (a publicação é manual, decisão do usuário em 25/12/2026); regras em `conhecimento/monetizacao-e-redes.md`.
- `docs/melhorias.md`: melhorias pendentes do código.
- `tools/teste-sem-filtro/`: comparação sem o filtro pixel.

Primeira vez: `npm install` e depois `npm run setup` (Chromium do Playwright). A fonte não tem `$ ♪ ≈ ✓`: escreva por extenso.
