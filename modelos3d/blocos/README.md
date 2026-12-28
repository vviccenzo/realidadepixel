# Remo de blocos (teste em estilo de jogo de blocos)

Curta de 6,2 s, vertical, 30 q/s: o Remo corre numa pista flutuante, pula o vão, comemora, leva uma bola gigante nas costas e desmonta.
Design original: nada de logo, rosto padrão ou itens do Roblox. Mantém do Remo o topete espetado, a mecha azul, a barba e o crachá laranja.

| Comando | O que faz |
|---|---|
| `python blocos.py quadros 720 14` | modela, anima e renderiza (`0-92` ou `10,20` no fim escolhe quadros; pula os prontos; `FIOS=2` limita o processador) |
| `python som.py som.wav` | som original, preso aos tempos da animação |
| `python editar.py quadros som.wav saida.mp4 720` | edição no EffectCraft; grava também o `.ecproj` |
| `python pixel.py saida.mp4 saida-pixel.mp4` | versão com o filtro pixel da série (48 cores, 360x640 ampliado 3x) |

- Os tempos da história ficam em `PULO, POUSO, PARA, HIT, CAI, QUICA`; imagem e som usam os mesmos.
- A atuação é uma lista de poses (`K`) com molas por canal: mãos e cabeça chegam depois do tronco.
- Precisa de `pip install bpy numpy scipy pillow` e do ffmpeg.
