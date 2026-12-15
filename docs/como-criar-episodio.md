# Como criar um episódio

Estilo recomendado: **reel**, com 30 a 45 s, uma história contínua, sem painéis, e rótulos de 1 ou 2 palavras.

## 1. Pergunta e contas
- A pergunta precisa caber em uma linha: "E se um relógio te virasse alienígena?"
- Faça as contas com fontes: energia necessária, energia disponível e a razão entre elas (o "falta 3.000X"). Anote tudo em `storyboard.md`, com links.
- Escolha **um** número principal. Ele aparece uma vez só, no momento da pausa.

## 2. História (storyboard.md)
| Parte | Duração | O que acontece |
|---|---|---|
| Gancho | 0–4 s | Ação + o resultado chocante ("1 SEGUNDO DEPOIS") |
| Volta | 1–2 s | Rebobina e o zoom entra no lugar onde acontece |
| Mecanismo | 10–14 s | 4 a 6 passos, um de cada vez, cada um com um rótulo de 1-2 palavras |
| E se... | 5–6 s | A versão impossível acontecendo e o que ela causaria |
| Pausa | 3 s | O número principal |
| Real | 2–3 s | O que acontece de verdade |
| Saída | 3 s | Zoom out, reação do personagem e tela final |

Regras:
- No máximo **um** rótulo na tela por vez.
- Nenhum quadro parado por mais de 1,5 s. Sempre tem algo se mexendo: partículas, câmera ou personagem.
- Começo e fim no mesmo plano (antes e depois).

## 3. Código
```bash
node new-episode.mjs <nome>
```
Arquivos do episódio:
- `timeline.js`: tempos (`B`), câmeras 3D, rótulos (`TAGS`), indicador de tempo (`PILLS`), eventos de som e música.
- `scene.js` e `models.js`: personagem e objetos 3D. A atuação é definida em `PERSON_TRACK`, com quadros-chave de pose.
- `xsection.js`: o mundo 2D do "dentro", desenhado pixel a pixel com a paleta. Para um tema novo, é aqui que fica o trabalho criativo.
- `fx.js`: efeitos 3D, transições, rótulos, a pausa com o número e a tela final.

## 4. Conferir antes do render completo
```bash
node render.mjs <nome> --frames 1,3,8,14,20,25,30
```
Olhe os quadros com mais coisa na tela. Confira:
- se algum texto foi cortado;
- se algum rótulo cobre o que ele aponta;
- se a câmera atravessa algum objeto.

## 5. Render e revisão
```bash
node render.mjs <nome>
```
- **Duração:** precisa ser exata.
- **Áudio:** pico em −1 dBFS, sem amostras saturadas. A mixagem já é normalizada.
- **Revisão independente:** peça a alguém (ou a um agente novo) que assista sem o roteiro e anote o que não entendeu.
