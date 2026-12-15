# Pipeline de produção

## Render

```bash
node render.mjs <episodio>                    # vídeo completo -> episodes/<ep>/out.mp4
node render.mjs <episodio> --frames 3,12.5    # quadros soltos -> episodes/<ep>/stills/
```

- O mundo é desenhado em 360x640 e ampliado 3x (vizinho mais próximo) para 1080x1920 a 30 quadros/s.
- Os episódios 2D ("pulo", "mente") desenham o mundo em baixa resolução (180x320 ampliado 2x, por exemplo) e os textos em resolução cheia.
- O modo de cada trecho vem de `fx.js`: `worldMode(t)` devolve `'3d'`, `'2d'` ou `'card'`.
- Um episódio 2D precisa de `T.makeProcessAudio` na timeline, mesmo que vazio, ou o render quebra.
- O render completo de 72 s em 3D leva cerca de 5 min na nuvem (2 núcleos, sem GPU).

## Finalização do áudio e do arquivo

O MP4 do render sai grande (cerca de 150 MB). A versão de entrega é reencodada com limitador de pico:

```bash
ffmpeg -i episodes/<ep>/out.mp4 -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p \
  -af "aresample=192000,alimiter=limit=0.78:level=false:attack=1:release=50,aresample=48000" \
  -c:a aac -b:a 192k entrega.mp4
```

- **Meta:** cerca de -14 LUFS integrados, com pico abaixo de -1 dB. Os episódios ficaram entre -13,5 e -14,4 LUFS, com pico de -1,2 a -1,7 dB.
- O `loudnorm` linear não conseguiu manter o pico abaixo de -1 dB, por isso a cadeia usa `alimiter` com sobreamostragem (192 kHz).
- **Medir:** `ffmpeg -i entrega.mp4 -af ebur128=peak=true -f null -` (linhas `I:` e `Peak:`).

## Conferência antes de entregar

1. **Quadros soltos** nos momentos com mais coisa na tela, antes do render completo.
2. **Folha de contato** do vídeo final: `ffmpeg -i v.mp4 -vf "fps=1,scale=180:320,tile=12x6" -frames:v 1 folha.jpg` (use `fps=2` para animação).
3. Para conferir detalhes como pés e mãos, amplie e recorte quadros: `scale=360:640,crop=...`.

## Fonte bitmap

A fonte 5x7 (`common/font.js`) não tem todos os caracteres. Já foram acrescentados `³ √ f µ`. Ainda faltam pelo menos `$`, `♪`, `≈` e `✓`. Um caractere que falta vira `?` na tela. Troque por texto ("DE DÓLARES", "~") ou desenhe o símbolo com retângulos (o ✓ e o ✗ do episódio "mente" são desenhados).

## Publicar no GitHub

Dê dois cliques em `publicar-no-github.bat` (ou rode `publicar-no-github.bat "mensagem"`). O script faz commit de tudo e envia para o repositório privado `vviccenzo/realidadepixel`. Vídeos, bundles, stills e áudio ficam fora do Git (`.gitignore`).
