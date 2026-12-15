# realidadepixel

Vídeos verticais (1080x1920) em pixel art sobre **ficção científica na vida real**, gerados 100% por código: cena, personagens, textos, música e efeitos sonoros. Um comando gera o MP4 final.

> **Antes de pesquisar na internet, consulte [`conhecimento/`](conhecimento/README.md).** Ali estão os fatos, números e fontes de cada episódio, o estudo de animação, as técnicas de modelagem e as lições de produção.

## Como funciona

```
timeline.js  ──►  quadro = render(tempo)  ──►  Chromium sem janela  ──►  ffmpeg  ──►  out.mp4
(roteiro em dados)   Three.js 3D + desenho 2D pixel a pixel        (30 fps)     (1080x1920 + áudio)
                     paleta fixa de 48 cores
                     música e efeitos sintetizados a partir da mesma lista de eventos
```

- **Cada quadro é uma função do tempo.** Renderizar duas vezes dá o mesmo arquivo.
- **O som sai dos mesmos dados da imagem.** Cada rótulo, corte e explosão vira um evento da `timeline.js`, e o áudio é gerado a partir dessa lista.
- **Resolução interna de 360x640** (ou 180x320 nos episódios 2D), ampliada sem suavizar.

## Requisitos

- Node.js 20 ou mais novo. Não precisa instalar ffmpeg (vem pelo `ffmpeg-static`) nem ter placa de vídeo.

```bash
npm install
npm run setup          # baixa o Chromium do Playwright (só na primeira vez)
```

## Comandos

```bash
node render.mjs bruxo                    # vídeo completo -> episodes/bruxo/out.mp4
node render.mjs bruxo --frames 3,12.5    # só alguns quadros (PNG) -> episodes/bruxo/stills/
node render.mjs reel --stills            # um quadro por segundo
```

A finalização do áudio (cerca de -14 LUFS, pico abaixo de -1 dB) e a conferência estão em [conhecimento/producao/pipeline-e-audio.md](conhecimento/producao/pipeline-e-audio.md).

## Estrutura

```
common/              motor compartilhado (quadro, linha do tempo, paleta, materiais, personagem, HUD, fonte, áudio)
episodes/
  bruxo/             virar bruxo mutante (1:12, 3D): modelagem orgânica + sistema de animação
    anim.js          quadros-chave, atraso em cadeia, molas, parado vivo, ciclos, limites anatômicos
    hero.js          atuação do personagem cena a cena
    organic.js       ruído, deformação, árvores, pedras, grama, cogumelos
  mente/             ler mentes (1:30, 2D)
  pulo/              gamedev: física do pulo na Unity (2:42, tutorial com código na tela)
  dragao/            virar dragão (51 s, 3D + cartões 2D)
  feixe/ fogo/       feixe de energia e fogo pelas mãos (reels de 37 s)
  reel/ relogio/     relógio alienígena (reel e aula)
  raio/ zenite/      raio da mão, Onda Zênite
conhecimento/        base de conhecimento (pesquisas, fontes, lições, técnicas)
docs/
  roteiros/          roteiros com prévias animadas (abrir no navegador)
  guia-de-producao.md, como-criar-episodio.md
  melhorias.md       pontos de melhoria do código, para analisar
tools/
  teste-sem-filtro/  renderiza cenas sem o filtro pixel (comparação)
render.mjs           renderizador offline
new-episode.mjs      cria um episódio novo a partir de um modelo
publicar-no-github.bat
```

## Episódio novo

```bash
node new-episode.mjs superman-voando      # copia o modelo "reel"
```

Passo a passo: [docs/como-criar-episodio.md](docs/como-criar-episodio.md).
