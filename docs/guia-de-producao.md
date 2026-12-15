# Visão geral

A série responde, em vídeos verticais de 45 segundos, se um poder ou
tecnologia da ficção funcionaria na vida real, sempre com um veredito
numérico no final. Cada episódio é gerado por código pelo Claude Opus
5.5 a partir de um único prompt mestre, trocando só a ficha do episódio.

| Item           | Padrão da série                                                                                   |
|----------------|---------------------------------------------------------------------------------------------------|
| Formato        | 1080x1920, 30 fps, 45 s                                                                           |
| Estilo         | Pixel art 16-bit de cortes 3D detalhados, fundo azul-marinho/roxo                                 |
| Estrutura      | Gancho em 2 s, 5 a 7 capítulos em forma de pergunta, veredito final                               |
| HUD fixo       | Velocidade de reprodução, barra de 7 segmentos, contador ao vivo com unidade                      |
| Explicação     | Fluxos de partículas mostrando energia ou movimento passando pelas peças, com conversões e perdas |
| Áudio          | Chiptune em camadas e efeitos sintetizados no próprio código                                      |
| Idioma na tela | Português do Brasil, com acentos                                                                  |
| Marca d’água   | @vixenzo, canto inferior esquerdo                                                                 |

A referência visual é o estilo dos reels de engenharia do perfil
@engineeredwithin1. O método dele não é público; o prompt deste guia é
uma reconstrução a partir de prints e de práticas documentadas para o
Opus 5.5.

# Como o vídeo é feito

O Opus 5.5 não gera vídeo: ele escreve um programa que desenha cada
quadro, e um navegador sem interface mais o FFmpeg transformam isso em
MP4. Por isso o prompt precisa rodar no Claude Code; no chat sai só a
página HTML de prévia.

1.  **Pesquisa e roteiro.** O modelo levanta a ciência real e escreve
    `storyboard.md` com capítulos, números e eventos de som.
2.  **Modelagem.** Cada objeto é construído em Three.js e aprovado numa
    folha de ângulos (`assets/sheet_<name>.png`) antes de qualquer
    animação.
3.  **Cena.** O 3D é renderizado em 360x640, reduzido a uma paleta fixa
    de 48 cores com dithering e ampliado 3x sem suavização.
4.  **Fluxos e HUD.** `flow.js` guarda a cadeia de causa e efeito como
    dados; o HUD e os rótulos são uma camada 2D na mesma grade de
    pixels.
5.  **Linha do tempo.** Uma única função `render(t)` desenha qualquer
    quadro a partir do tempo, o que deixa o resultado idêntico a cada
    execução.
6.  **Áudio.** Música e efeitos são sintetizados com Web Audio a partir
    da mesma lista de eventos da imagem e exportados em
    `soundtrack.wav`.
7.  **Render.** `render.mjs` usa Playwright para capturar os quadros e o
    FFmpeg junta tudo em `out.mp4`.
8.  **Autorrevisão.** O modelo abre um quadro por segundo, confere a
    lista de qualidade e corrige antes de entregar.

Requisitos na máquina: Claude Code com Opus 5.5 em esforço alto,
Node.js, Playwright com Chromium e FFmpeg.

# Passo a passo de um episódio

Um episódio novo exige só preencher a ficha, colar o prompt mestre e
revisar duas vezes: nos modelos e no vídeo final.

1.  Escolha a ideia no banco de ideias e preencha a ficha de episódio.
2.  Crie uma pasta nova para o episódio e abra o Claude Code nela, com
    Opus 5.5 em esforço alto.
3.  Anexe os prints de referência do estilo (os quatro do reel da escova
    elétrica).
4.  Cole o prompt mestre com o bloco do topo trocado pelos dados da
    ficha.
5.  Leia o `storyboard.md` assim que ele sair e confira os números;
    corrigir aqui é muito mais barato que depois do render.
6.  Olhe as folhas em `assets/`. Se algum objeto ainda parecer uma forma
    lisa, use o prompt de ajuste de modelo antes de deixar animar.
7.  Assista ao `out.mp4` com som e passe o checklist de revisão.
8.  Corrija com os prompts de ajuste, um problema por vez.
9.  Registre no fim deste guia o que precisou de correção, para o prompt
    mestre absorver.

Guarde cada episódio em sua própria pasta. Paleta, fonte e HUD podem ser
copiados de um episódio aprovado para o seguinte; nesse caso, diga no
prompt:
`Reuse palette.js, font.js and hud.js from ../<previous-episode> unchanged.`

# Ficha de episódio

A ficha define o que muda de um episódio para outro; tudo que não está
nela vem do prompt mestre. Preencha em português e cole no topo do
prompt, no lugar do bloco `EPISODE`.

| Campo                 | O que escrever                                                               |
|-----------------------|------------------------------------------------------------------------------|
| TOPIC                 | A pergunta do episódio, em uma frase                                         |
| FICTION               | O que a ficção mostra: quem usa, o que acontece na tela                      |
| HOOK NUMBER           | O número mais surpreendente, que abre o vídeo                                |
| SOURCE                | De onde viria a energia ou o efeito no mundo real                            |
| CHAIN                 | As etapas de causa e efeito, da fonte ao resultado, em ordem                 |
| LOSSES                | Onde a energia se perde e o que isso causa                                   |
| REQUIRED vs AVAILABLE | Quanto o poder exigiria e quanto o sistema real entrega                      |
| HERO OBJECTS          | Os 2 a 4 objetos que precisam de modelagem detalhada                         |
| COUNTER               | O que o contador do HUD mede e em que unidade                                |
| VERDICT               | A conclusão em uma frase, com o número decisivo                              |
| TWIST                 | Opcional: o que tornaria possível, ou o efeito colateral que a ficção ignora |

Modelo em branco para copiar:

    EPISODE
    TOPIC:
    FICTION:
    HOOK NUMBER:
    SOURCE:
    CHAIN: 1) ... > 2) ... > 3) ... > 4) ... > 5) ...
    LOSSES:
    REQUIRED vs AVAILABLE:
    HERO OBJECTS:
    COUNTER:
    VERDICT:
    TWIST:
    DURATION: 45 seconds, 1080x1920, 30 fps
    ON-SCREEN LANGUAGE: Brazilian Portuguese, with full accents
    WATERMARK: @vixenzo

Campos que você não souber podem ficar como `research this`; a etapa de
pesquisa do prompt preenche e você confere no `storyboard.md`.

# Prompt mestre (v3)

Este é o prompt completo da série; por episódio, troque apenas o bloco
`EPISODE` do topo pela ficha preenchida. A v3 é a v2 com a estrutura
“ficção contra realidade” embutida e ainda não foi rodada.

    You are a motion designer + creative developer. Build a vertical pixel-art
    science explainer video, fully from code, with synthesized music and sound
    effects. Deliver a finished MP4. It is one episode of a series that tests
    whether a fictional power or sci-fi technology could work in real life.

    EPISODE
    TOPIC: [the question of the episode]
    FICTION: [what fiction shows]
    HOOK NUMBER: [most surprising number]
    SOURCE: [where the energy/effect would come from in reality]
    CHAIN: [stage 1 > stage 2 > stage 3 > stage 4 > stage 5]
    LOSSES: [where energy is lost and what that causes]
    REQUIRED vs AVAILABLE: [what the power needs vs what reality delivers]
    HERO OBJECTS: [2-4 objects that need detailed modeling]
    COUNTER: [what the HUD counter measures, with unit]
    VERDICT: [one-sentence conclusion with the decisive number]
    TWIST: [optional: what would make it possible, or the ignored side effect]
    DURATION: 45 seconds, 1080x1920, 30 fps
    ON-SCREEN LANGUAGE: Brazilian Portuguese, with full accents
    WATERMARK: @vixenzo

    REFERENCE: the attached screenshots show the target level of detail,
    shading and HUD style. Match that level of craft; do not copy the content.
    Any field marked "research this" is yours to fill in section 0.

    == 0. RESEARCH AND SCRIPT FIRST ==
    Before any code, work out the real science: structures, how energy or
    motion is transmitted, and real numbers with units. Every number on
    screen must be correct and mutually consistent. Where the EPISODE block
    gives a number, verify it and correct it if it is wrong; say so in the
    storyboard. Never invent a figure: if a value is uncertain, show a range.
    Write storyboard.md with 5-7 chapters, in this series structure:
    1) THE FICTION: the power performed as fiction shows it, at real speed.
    2) THE SOURCE: where the energy or effect would have to come from.
    3) THE CHAIN: how it would travel and convert, stage by stage.
    4) THE COST: losses and side effects on the user and surroundings.
    5) THE GAP: required vs available, drawn to true scale.
    6) THE VERDICT: blunt answer with the decisive number, plus the twist.
    Rules for the script:
    - First 2 seconds: a hook that states the question and the hook number.
    - Each chapter = one question banner + one hard claim with a number +
      its consequence. No filler, no vague statements ("a lot", "very fast").
    - Each chapter must set up the next: the output of one stage is the
      input of the following one.
    - Labels: max 6 words. Info boxes: max 3 lines.
    For each chapter also list: start/end time, camera move, parts revealed,
    the flow shown (section 4), playback speed, sound events.

    == 1. LOOK ==
    Chunky 16-bit pixel art of detailed 3D cutaways.
    - Render the 3D scene with Three.js (installed locally, no CDN) to a
      360x640 render target, upscale 3x with nearest-neighbor. No
      anti-aliasing, no smooth gradients, no blur anywhere.
    - Post-process: quantize to a fixed 48-color palette defined once in
      palette.js; each material gets a ramp of 4-5 shades; 4x4 ordered
      (Bayer) dithering between shades.
    - Lighting: key light + colored rim light + dithered contact shadows and
      ambient occlusion in crevices. Add a 1px dark outline pass on
      silhouettes and a 1px highlight on top edges.
    - Dark navy/purple background with sparse drifting pixel particles.
    - Outer casings/skin become a translucent shell with a 1px light outline
      when the camera goes inside.
    - Fast motion is shown with 2-3 dithered ghost copies.

    == 2. MODEL QUALITY BAR (most important section) ==
    Bare primitives are forbidden:
    - No visible object may be a single capsule, sphere, cylinder or box.
      Primitives are only allowed as hidden helpers or tiny sub-details.
    - Build silhouettes with LatheGeometry, ExtrudeGeometry with bevels,
      TubeGeometry along curves, and custom BufferGeometry. Every hero
      object has at least 25 separate sub-parts; secondary objects at
      least 10.
    - Every surface carries detail: seams, screws, grooves, vents, ridges,
      wires, printed markings, wear. Author small pixel textures in code
      (arrays or canvas) at a texel density matching screen pixels.
    - Mechanical parts: real gear teeth, shafts with keys, bearings with
      balls, coils with individual windings, PCBs with components.
    - People: an articulated character with at least 40 parts: head with
      face, hair and ears, neck, torso with clothing folds, hands with
      separate fingers, shoes with soles. Correct proportions, readable
      pose, weight on the feet. Animate with a rig, not by sliding blocks.
      Use original character designs; never reproduce an existing
      character, costume or logo.
    - Anatomy/biology cutaways: real structures, not blobs. Muscles as
      tapered bundles of striated fibers with tendons attached to bones;
      bones with joints; organs with recognizable shape, lobes and
      vessels; nerves and vessels as branching tubes.
    - Scale and placement must be anatomically or mechanically plausible.

    Approval gate, before any animation:
    1) For each object, render assets/sheet_<name>.png: 4 angles plus a
       close-up, at final resolution and palette.
    2) Open the sheet, compare against the reference screenshots and write
       the 5 weakest points (too smooth, too few parts, unreadable
       silhouette, flat shading, missing surface detail).
    3) Fix them and re-render. Do at least 2 full passes per object.
       Continue only when a viewer could name the object from the sheet
       alone with no label.

    == 3. HUD AND GRAPHICS (2D layer on the same pixel grid) ==
    Always visible at the top:
    - Left pill: playback speed ("VELOCIDADE REAL", "4x MAIS LENTO").
    - Center: 7-segment bar that empties as the footage slows.
    - Right pill: live counter with unit label, green digits on dark, always
      consistent with the speed pill.
    Other elements:
    - Opening title banner: cream panel, gold border, striped end caps,
      heavy slab-serif pixel font, key words in red, red subtitle strip.
    - Chapter banners: same style, smaller, numbered red round badge.
    - Part callouts: cream label boxes in caps, 1px leader line ending in a
      small square marker that tracks the part in 3D.
    - Inset panels: analog gauge, mini graph, or magnified detail view.
    - Verdict stamp in the last chapter: large, on the beat.
    - Watermark, small, lower left.
    Layout rules:
    - All text uses a bitmap pixel font drawn by code that includes every
      accented glyph the language needs.
    - Text never leaves its panel: measure the string, size the panel to
      it, with 3px padding.
    - No 2D element may cover the part it describes or another 2D element.
      Compute bounding boxes each frame and move callouts to free space.
    - Keep the bottom 20% and right 15% free of key content.

    == 4. FLOWS (the explanation itself) ==
    Each chapter shows a process happening, not a labeled still.
    - Model the topic as a causal chain of at least 5 linked stages (source
      > conversion > transmission > output > losses). Keep it in flow.js as
      data: nodes, paths, rates, units.
    - Draw the flow as streams of pixel particles traveling along 3D
      splines through the actual parts. Color-code by type (chemical,
      electrical, mechanical, heat, light) with a small legend.
    - At every conversion node: particles change color, a counter shows
      input and output with units, and the lost fraction branches off
      visibly (e.g. heat puffs leaving the body).
    - Particle density and speed are proportional to the real quantities.
    - Use branching, merging and feedback loops where the real system has
      them. At least two chapters show two flows at once.
    - Keep a persistent "budget" bar that fills or drains as the story
      advances, so the final verdict is visible as a number gap.
    - In THE GAP chapter, show required vs available side by side with bars
      drawn to true ratio, using a log scale with tick labels when the gap
      is huge, plus one everyday comparison for the required amount.

    == 5. ANIMATION ==
    - One global function render(t) draws the whole frame from time alone:
      no requestAnimationFrame state, no Math.random without a fixed seed.
      Expose window.seek(t).
    - A speed track maps video time to process time. Start at real speed,
      step down (4x, 32x, 64x slower) as the camera pushes inside. HUD and
      counters follow this track.
    - Camera: slow orbits, push-ins, cutaway reveals and cuts on the beat.
      Each chapter has at least one camera move and one reveal.
    - Secondary motion everywhere: parts vibrate, fibers contract, cables
      sway, the character breathes and shifts weight.
    - Banners and labels pop in with a 3-frame overshoot, on the beat.
    - Layer order: background > particles > models > shell > flow > FX >
      callouts > HUD > banners.

    == 6. AUDIO (synthesized in code, no external files) ==
    Build with Web Audio in an OfflineAudioContext and export soundtrack.wav
    from the same events list that drives the picture.
    - Tempo 120 BPM. Cuts, banner pops and label reveals land on beats.
    - Music, chiptune, in layers that enter one by one: 1) square-wave
      bass, 2) triangle pad/arps, 3) pulse lead melody with A/B sections,
      4) noise-channel drums. Sparse intro, one more layer per chapter,
      bass + drums only in the slowest slow-motion, full mix for the finale.
      Compose an original melody; do not quote existing themes.
    - SFX layer: whoosh on camera moves, blip on label reveal, thunk on
      banner, tick per counter step, power-down sweep on each slowdown,
      rising sweep back to real speed, a distinct sound per flow type,
      a heavy stamp hit on the verdict.
    - Process layer: a tone whose pitch and rate follow the speed track and
      the flow rate.
    - Mix: music ducks 4 dB under SFX hits, master limiter, peak -1 dBFS,
      0.5 s fade in, 1 s fade out.

    == 7. RENDER PIPELINE ==
    - index.html plays in real time with audio for preview.
    - render.mjs: Playwright (headless Chromium) calls seek(frame/30) and
      screenshots every frame to PNG; ffmpeg muxes frames + soundtrack.wav
      into out.mp4 (H.264, yuv420p, AAC 192k).
    - Output must be identical on every run.

    == 8. SELF-REVIEW BEFORE DELIVERING ==
    Render one still per second, open them and check:
    - No object reads as a plain primitive; detail survives at final size.
    - Text legible, inside its panel, inside safe areas, covering nothing.
    - Callouts attached to the right parts.
    - Counters match the speed pill and the flow data.
    - Every chapter shows a moving flow with visible conversion and loss.
    - Every on-screen number matches storyboard.md.
    - No blurry or anti-aliased edges.
    - Audio has no clipping and hits line up with the events list.
    Fix what fails, re-render, and report what you changed.

    Deliver: out.mp4, index.html, storyboard.md, assets/ sheets, sources.

# Prompts de ajuste

Corrija um problema por vez, na mesma sessão do Claude Code, anexando o
print do defeito; refazer uma parte isolada custa muito menos que
regenerar o vídeo. Troque o que está entre `<>`.

**Objeto liso ou geométrico**

    Redo only the <name> model. It still reads as primitives (see screenshot).
    Rebuild it with at least 25 sub-parts and surface detail, run the approval
    gate again, show me the new sheet before re-rendering the video.

**Personagem duro**

    Redo only the character. Give it a proper rig, fingers, face and clothing
    folds, and animate with weight shifts and anticipation. Show the sheet and
    a 2-second motion test first.

**Fluxo pobre ou parado**

    Rework the flow in chapter <n>. Add the missing stages <a, b>, show the
    conversion at each node with input/output counters, and branch the losses
    visibly. Keep everything else unchanged.

**Texto vazando ou cobrindo algo**

    Fix layout at <mm:ss>: <element> overlaps <element>. Enforce the layout
    rules with bounding-box checks on every frame and re-render.

**Número errado**

    The value <x> at <mm:ss> is wrong; the correct value is <y> because
    <reason>. Update storyboard.md, flow.js and every counter that depends on
    it, then re-render.

**Música fraca**

    Rewrite only the music: a 16-bar original melody with A/B sections in
    <key>, stronger bass line, and a clear build into the verdict. Keep the
    events list and all SFX unchanged.

**Efeitos fora de sincronia**

    SFX are late at <mm:ss>. Derive every sound start time from the same
    events list as the picture and re-export soundtrack.wav.

**Ritmo arrastado**

    Chapter <n> drags. Cut it to <s> seconds, keep its claim and number, and
    move the freed time to chapter <m>.

**Gancho fraco**

    Rewrite the first 2 seconds: open on the fiction performed at full speed
    with the hook number on screen by frame 20.

**Reaproveitar a base em um episódio novo**

    New episode in this folder's sibling. Reuse palette.js, font.js, hud.js
    and the render pipeline unchanged; build only new models, flow and
    storyboard for the EPISODE block below.

# Checklist de revisão

Um episódio só é publicado quando passa em todos os itens abaixo,
assistido no celular e com som.

**Ciência**

- [ ] Cada número na tela bate com o `storyboard.md` e com uma fonte que
  você conferiu
- [ ] Unidades corretas e iguais do começo ao fim
- [ ] O contador do HUD é coerente com a velocidade de reprodução
- [ ] O veredito decorre dos números mostrados, sem salto

**Imagem**

- [ ] Nenhum objeto parece cápsula, esfera ou caixa lisa
- [ ] Dá para reconhecer cada objeto sem ler o rótulo
- [ ] Bordas nítidas, sem borrão nem suavização
- [ ] Texto legível, com acentos, dentro das placas
- [ ] Nada importante nos 20% de baixo nem nos 15% da direita
- [ ] Rótulos apontam para a peça certa e não cobrem o que descrevem

**Explicação**

- [ ] O gancho aparece nos 2 primeiros segundos
- [ ] Todo capítulo tem um fluxo em movimento, com conversão e perda
  visíveis
- [ ] Cada capítulo entrega uma afirmação com número
- [ ] A comparação entre necessário e disponível está em escala real

**Áudio**

- [ ] Música entra em camadas e cresce até o veredito
- [ ] Efeitos caem junto com cortes, placas e rótulos
- [ ] Sem estouro nem cortes secos no início e no fim

**Direitos**

- [ ] Personagens, trajes e símbolos são originais, sem copiar obra
  existente
- [ ] Melodia original, sem citar tema conhecido

# Banco de ideias

Dezesseis temas já com o ângulo científico que sustenta o episódio; o
primeiro, o raio de energia, já foi produzido. Os ângulos são pontos de
partida escritos de memória, sem números: os valores saem da etapa de
pesquisa do prompt e precisam ser conferidos no `storyboard.md`.

| Ideia            | Pergunta do episódio                       | O que a física cobra                                                                                      | Objetos principais                                  |
|------------------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| Raio de energia  | Um corpo humano consegue disparar um raio? | Potência do metabolismo contra a potência do feixe; só parte vira movimento, o resto vira calor           | Corpo em corte, músculos, feixe                     |
| Voo sem asas     | O que seguraria uma pessoa no ar?          | Para subir é preciso empurrar algo para baixo; potência para pairar e de onde ela viria                   | Corpo, coluna de ar, fonte de empuxo                |
| Supervelocidade  | Dá para correr mais rápido que o som?      | Arrasto e aquecimento pelo ar, energia para acelerar, quantidade de comida, como frear                    | Corredor, onda de choque, tênis e solo              |
| Invisibilidade   | Uma pessoa invisível enxergaria?           | A luz teria de contornar o corpo; se nada absorve luz, a retina também não                                | Olho em corte, raios de luz, capa                   |
| Teletransporte   | Quanta informação tem um corpo?            | Ler e transmitir o estado de cada átomo; tempo de envio; cópia ou original                                | Scanner, feixe de dados, câmara de chegada          |
| Espada de luz    | Por que a lâmina para em um metro?         | Luz não para sozinha; plasma precisa de confinamento; calor irradiado na mão de quem segura               | Cabo em corte, célula de energia, lâmina            |
| Telecinese       | O que empurra o objeto?                    | Força à distância exige um campo; a reação volta para quem empurra                                        | Cérebro, objeto, linhas de campo                    |
| Encolher         | Para onde vai a massa?                     | Massa mantida dá densidade absurda; massa removida muda respiração, voz e perda de calor                  | Corpo em duas escalas, pulmão, átomos               |
| Ficar gigante    | Os ossos aguentam?                         | Peso cresce com o volume, resistência com a área; coração e dissipação de calor                           | Esqueleto, fêmur em corte, coração                  |
| Campo de força   | O que um escudo de energia pararia?        | Campos desviam partículas carregadas, não qualquer coisa; a energia absorvida precisa ir para algum lugar | Emissor, bolha, projétil                            |
| Visão de calor   | O olho aguenta ser um laser?               | Potência óptica necessária, eficiência da fonte e o calor que sobra dentro da cabeça                      | Olho em corte, feixe, alvo                          |
| Poder de gelo    | Para onde vai o calor retirado?            | Congelar é mover calor, não destruí-lo; quem congela precisa despejar esse calor                          | Mão, ar úmido, cristais, fluxo de calor             |
| Andar em paredes | Mãos grudariam o peso de um adulto?        | Adesão cresce com a área de contato, peso com o volume; como a lagartixa resolve                          | Ponta do dedo ampliada, parede, pelos microscópicos |
| Regeneração      | Quanto custa refazer um braço em segundos? | Velocidade de divisão celular, matéria-prima, energia e calor gerado                                      | Tecido em corte, células, vasos                     |
| Parar o tempo    | O que você veria com o tempo parado?       | Luz parada não chega ao olho; ar parado vira parede; nenhum som                                           | Relógio, fótons, moléculas de ar                    |
| Armadura voadora | Onde cabe a energia?                       | Densidade de energia de baterias e combustíveis, calor dos motores, aceleração que o corpo tolera         | Armadura em corte, reator, propulsores              |

Critério para uma ideia nova entrar: ela precisa de uma cadeia de pelo
menos cinco etapas que possa ser desenhada, e de um número necessário e
um disponível para comparar no final.

# Lições aprendidas e versões

O prompt está na terceira versão; só a primeira foi testada em vídeo, e
o defeito dela (objetos geométricos) é o que as versões seguintes
atacam.

| Versão | Data       | O que mudou                                                                                                                                                                   | Resultado                                                                                                               |
|--------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| v3     | 13/12/2026 | Bloco `EPISODE`, estrutura ficção contra realidade em seis capítulos, carimbo de veredito, regra de personagens e melodia originais                                           | Ainda não rodada                                                                                                        |
| v2     | 13/12/2026 | Primitivas proibidas, mínimo de peças por objeto, aprovação por folha de ângulos, fluxos com conversão e perda, roteiro mais incisivo, regras de layout, 360x640 com 48 cores | Ainda não rodada                                                                                                        |
| v1     | 13/12/2026 | Primeira versão: pixel art 3D em 270x480, HUD, áudio sintetizado, render por Playwright e FFmpeg                                                                              | Vídeo “raio de energia” gerado; objetos saíram como cápsulas e esferas, texto vazando da placa e caixa cobrindo o braço |

O que já se sabe:

- Sem exigir modelagem, o modelo monta tudo com primitivas. A exigência
  precisa vir com números (mínimo de peças) e com uma etapa de aprovação
  antes da animação.
- Anexar prints de referência ajuda mais que descrever o estilo em
  palavras.
- Se o áudio não for pedido em detalhe, sai vídeo mudo ou música fraca.
- Imagem e som precisam nascer da mesma lista de eventos, senão perdem a
  sincronia.
- Layout de texto precisa de regra explícita: medir a frase, dimensionar
  a placa e checar sobreposição.

Ao terminar cada episódio, acrescente uma linha na tabela com o que
precisou de ajuste; quando o mesmo ajuste aparecer duas vezes, ele entra
no prompt mestre.

# Fontes

Páginas usadas para entender como o Opus 5.5 produz vídeo por código:

- [Claude Opus 5.5 Video Prompts That Actually Look
  Good](https://apimaster.ai/blog/claude-opus-5-5-video-prompts): código
  que desenha cada quadro, Chromium e FFmpeg para o MP4
- [Pixel-art wizard casts a
  spell](https://loveimage.ai/ai-videos/opus-5-5/pixel-wizard):
  resolução lógica baixa, escala inteira, paleta fixa
- [Mastering AI motion graphics with Opus
  5.5](https://oakgen.ai/youtube-summaries/mastering-ai-motion-graphics-with-opus-5-5-747ZnEtsRbg):
  beat grid e faixas separadas de música, efeitos e imagem
- [Opus 5.5 video prompts](https://awesomeclaude.ai/opus-video-prompts):
  importância de pedir áudio explicitamente
- [Claude Opus 5.5 Motion
  Design](https://aiidelist.com/blog/opus-5-5-motion-design.md): ciclo
  de gerar, inspecionar, criticar e revisar
