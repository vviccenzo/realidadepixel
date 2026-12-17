# Kit de voz: realidadepixel

Este kit é para o Claude Code rodar numa máquina isolada, **sem acesso ao repositório**. Tudo o que é preciso está aqui. Responda ao usuário em português (PT-BR).

Objetivo: gerar a narração com o ElevenLabs, obter o tempo de cada palavra para a legenda com efeito de leitura, mixar voz, música e efeitos no padrão da série, e colocar o áudio nos vídeos.

## Conteúdo do kit

| Arquivo | Para que serve |
|---|---|
| `ANIMACAO.md` | **Como as animações são feitas, em detalhe** (leia junto com este) |
| `motor/` | Motor completo + episódio de exemplo funcionando (`epd.py`, monstro digital) e o Remo oficial (`remo2.py`) |
| `voz.py` | Ferramenta única: `tts`, `alinhar`, `mix`, `mux`, `medir` |
| `roteiro-exemplo.txt` | Formato do roteiro, com cenas e tags do ElevenLabs v3 |
| `requirements.txt` | numpy, pillow, scipy e requests |
| `README.md` | Este guia |

Requisitos: Python 3.10 ou mais novo, `ffmpeg` e `ffprobe` no PATH, e `pip install -r requirements.txt`. Para o subcomando `tts`, a variável `ELEVENLABS_API_KEY` precisa estar definida.

---

## 1. Como os vídeos são gerados (contexto)

A série "Ficção científica na vida real" (@realidadepixel) é feita de vídeos verticais em pixel art, gerados 100% por código Python. O motor fica no repositório do usuário; aqui está só o que importa para o áudio.

**Imagem**
- A arte é desenhada em 270x480 e ampliada 4x por vizinho mais próximo, até 1080x1920, a 30 fps.
- Os personagens são modelos 3D feitos de formas matemáticas (SDF), renderizados com sombreamento em 4 tons e quantizados para uma paleta de cerca de 22 cores. Animam a 12 fps, misturando poses.
- Todo episódio tem o personagem fixo **Remo, "o cobaia"**: branco, barba rala, roupa preta, cabelo emo preto com pontas, mecha azul e crachá laranja. É sempre ele quem passa pelas situações.
- Cada quadro sai de uma função `frame(t)`. O resultado vai direto para o ffmpeg, encodado assim:
  `libx264 -b:v 12M -minrate 12M -maxrate 12M -bufsize 12M -x264-params nal-hrd=cbr:force-cfr=1 -pix_fmt yuv420p -r 30`
- O vídeo é renderizado em partes (`partA`, `partB`), juntadas com o concat demuxer e `-c copy`. O áudio entra no fim, com `-c:v copy`.

**O tempo depende do texto falado.** O motor lê dois arquivos:
- `words.json`: lista de `{"w": "palavra", "t0": s, "t1": s}`, com a pontuação dentro da palavra (`"dragão?"`). Alimenta a legenda: até 6 palavras, em 2 linhas, na faixa y 274 da arte. A palavra falada fica na cor de destaque, as já ditas em branco e as próximas em cinza.
- `scenes.json`: `{"nome_da_cena": inicio_em_s, ..., "_end": duracao_total}`. Define quando cada cenário, animação e título começa.

Os efeitos sonoros (`som2.py`) e a música (`musica2.py`) são sintetizados por código a partir dos mesmos tempos de cena. A música é um pad calmo a 84 bpm, em tom menor, com silêncios antes das revelações.

**Os seis vídeos sem narração** (tartaruga, bolso, digital, pião, bolinha e tornado) foram cronometrados com uma fala estimada de cerca de 2,6 palavras por segundo. A legenda já existe, mas não há voz.

## 2. Regras de áudio da série (obrigatórias)

- Loudness integrado de **-14 LUFS (±0,3)** e **true peak ≤ -1 dBTP**.
- Saída em **AAC 48 kHz estéreo, 256k**. O vídeo nunca é re-encodado para trocar o áudio: usar `-c:v copy`.
- **0,3 a 0,5 s de silêncio antes de cada revelação** (número surpresa ou veredito).
- A voz manda: a música fica em -13 dB e abaixa sozinha quando há fala (sidechain). Os efeitos ficam em -8 dB.
- Cadeia da voz: mono, passa-alta em 80 Hz, compressor leve (3:1 a partir de -20 dB) e depois estéreo.
- Limitador com oversampling a 192 kHz e limite de 0,75. O ganho final é ajustado em até 6 passadas até chegar a -14 LUFS. O `voz.py mix` já faz tudo isso.

## 3. Formato do roteiro para o ElevenLabs

- Uma cena por bloco, com cabeçalho `# nome`. O nome deve ser igual ao da cena no código do episódio.
- Use só as tags `[serious]` e `[dramatic]`. Elas vão para o TTS, mas são removidas da legenda.
- Reticências (`...`) marcam pausas.
- **Números escritos por extenso** ("dois mil e dezenove"), para a voz ler certo.
- O episódio sempre abre com a pergunta e logo diz que o Remo vai testar.
- Cada cena traz um número surpreendente e a pergunta "E no humano?", com respostas variadas.
- O final é um placar e um loop ("A não ser que...").

## 4. Fluxos

### A) Gerar a voz pela API (recomendado)
```bash
export ELEVENLABS_API_KEY=...
python voz.py tts roteiro.txt --voice <VOICE_ID> --model eleven_v3 --saida voz.wav
```
- O script faz **uma chamada por cena** no endpoint `POST /v1/text-to-speech/{voice_id}/with-timestamps`. O retorno traz o áudio em base64 e um alinhamento com caracteres, inícios e fins em segundos.
- Os caracteres viram palavras: as `[tags]` são descartadas e os tempos são deslocados pelo início de cada cena.
- Entre cenas entra um respiro de 0,45 s, ajustável em `--respiro`; no fim, uma cauda de 0,8 s, ajustável em `--cauda`.
- Saídas: `voz.wav`, `words.json` e `scenes.json`, com tempos reais.
- Gerar por cena permite refazer uma cena só, e a borda de cada cena sai exata.
- Se a API recusar `eleven_v3` ou o alinhamento vier vazio, teste `--model eleven_multilingual_v2`.

### B) Áudio baixado do site, sem tempos
```bash
python voz.py alinhar "audio dragao.mp3" roteiro.txt
```
- O script corta a fala por silêncio (RMS de 20 ms, limiar de -38 dB, junta pausas menores que 0,25 s) e distribui as palavras do roteiro nos trechos por programação dinâmica, pesando sílabas e pontuação.
- Saídas: `words.json`, `segs.json` e `scenes.json`.
- **Confira a lista impressa** (trecho → palavras). Se uma frase cair no trecho errado, ajuste `--limiar` (por exemplo -42 ou -34) ou `--gap-min`.
- Já foi testado no áudio real do episódio supersoldado: os inícios de cena caíram a menos de 0,2 s dos tempos corrigidos à mão.

### C) Mixar e colocar no vídeo
```bash
python voz.py mix --voz voz.wav --musica musica.wav --sfx sfx.wav --saida mix.wav
python voz.py mux video_sem_audio.mp4 mix.wav --saida final.mp4
python voz.py medir final.mp4      # esperado: cerca de -14 LUFS e ≤ -1 dBTP
```
- `--musica` e `--sfx` são opcionais. Sem eles, sai só a voz, já masterizada.
- Para tirar o áudio de um vídeo existente: `ffmpeg -i in.mp4 -an -c:v copy video_sem_audio.mp4`.

## 5. Limitação importante: voz nova em vídeo já pronto

Os seis vídeos sem narração têm a animação, os títulos e a legenda presos aos tempos estimados. Uma voz real quase nunca bate com esses tempos. Há duas saídas:

1. **Teste rápido, nesta máquina:** gerar a voz com o fluxo A e comparar o `scenes.json` novo com a duração de cada cena do vídeo. Cena a cena, encaixar a fala com `atempo` entre 0,9 e 1,1, ou com silêncio, e só então fazer o `mix` e o `mux`. Serve para avaliar a voz, mas a legenda já gravada no vídeo não acompanha a fala.
2. **Versão final, na máquina com o repositório:** levar `words.json` e `scenes.json` gerados aqui para a pasta do episódio e renderizar de novo. O motor redistribui cenas, legenda e efeitos a partir desses arquivos. Efeitos com tempo absoluto no código (`EV` em `make_audio*.py`) precisam ser recalculados relativos ao início da cena.

Para episódios novos, como o do dragão, o caminho certo é sempre: roteiro → `voz.py tts` → `words.json`/`scenes.json` → render.

## 6. Checklist de teste na máquina isolada

1. `python voz.py tts roteiro-exemplo.txt --voice <ID>`: abrir `words.json` e conferir se as palavras e os tempos fazem sentido. Nenhuma `[tag]` pode aparecer.
2. Ouvir `voz.wav`. As pausas de `...` devem existir e os números devem sair por extenso.
3. `python voz.py mix --voz voz.wav`, depois `python voz.py medir mix.wav`: o resultado deve ficar entre -14,3 e -13,7 LUFS, com pico ≤ -1 dBTP.
4. `mux` num dos vídeos sem áudio e assistir os primeiros 10 s.
5. Relatar ao usuário: duração de cada cena (voz real contra vídeo), problemas de pronúncia e custo em caracteres usados.

## 7. Como o motor usa o words.json (para quem for adaptar)

Este é o resumo da regra real da legenda (`subtitles()` no motor):
- Palavras em MAIÚSCULAS, em blocos de até 6, que cabem em 2 linhas de 178 px na escala 2.
- O bloco fecha em `.`, `?` ou `:`, e em `...` quando já tem 2 ou mais palavras.
- Um bloco aparece de `t0 - 0,05 s` da primeira palavra até o menor valor entre o início do próximo bloco e `t1 + 0,7 s` da última.
- Cor: com `t0 <= t < max(t1, t0 + 0,12)`, a palavra está em destaque (cor do capítulo). Com `t >= t1`, fica branca. Antes disso, cinza.

Por isso o `words.json` precisa manter a pontuação colada na palavra, e as palavras não podem ter `[tags]`.

## Alternativa grátis: edge-tts (`voz_edge.py`)

Gera os mesmos `voz.wav`, `words.json` e `scenes.json` do `voz.py tts`, sem chave de API e sem custo, usando as vozes neurais da Microsoft (Edge "Ler em voz alta"). Os tempos de cada palavra vêm do próprio serviço, então não é preciso `alinhar`.

```bash
pip install edge-tts numpy pillow
python voz_edge.py tts roteiro.txt --voice pt-BR-AntonioNeural --rate=+10% --respiro 0.8 --cauda 1.2
python voz_edge.py vozes                      # vozes em português
python voz_edge.py previa voz.wav words.json scenes.json   # vídeo de teste só com a legenda
```

- As tags `[serious]`/`[dramatic]` são removidas (o edge-tts não as entende); use `--rate` e `--pitch`.
- Serviço não oficial: sem cota publicada e pode mudar sem aviso. Para volume grande com garantia, use o Azure Speech.
- Episódio que usa `bounds.json` (como a tartaruga): gere `bounds.json` a partir do `scenes.json` (`[[inicio, inicio_da_proxima, nome], ...]`, a última termina em `_end - 0.25`).
