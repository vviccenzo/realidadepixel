# Formatos curtos para ensinar sobre jogos (estudo de 24/12/2026)

Quadro à parte da série de ficção científica: 22 a 28 s, uma regra por vídeo, cena na tela inteira, final que vira teste e emenda no começo. Esboços animados: `docs/roteiros/jogos/` (`fala.py` roteiros, `voz.py` narração, `cenas.js` animação, `fps.js` visão em primeira pessoa). Os áudios são gerados e não ficam no Git.

| Formato | Esboço | Fato e fonte |
|---|---|---|
| Truque escondido | Celeste, tempo do coiote | `JumpGraceTime = 0.1f` no [código](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) (conferido) |
| Aula sem palavra | Super Mario Bros. 1-1 | [Game Developer](https://gamedeveloper.com/design/how-miyamoto-built-i-super-mario-bros-i-legendary-world-1-1); [Iwata Asks](https://nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-New-Super-Mario-Bros-Wii/Volume-2/4-Adjusting-the-Map-in-a-Daily-Cycle/4-Adjusting-the-Map-in-a-Daily-Cycle-233027.html) |
| Por dentro do inimigo | Pac-Man, mira dos fantasmas | [Pac-Man Dossier](https://www.gamedeveloper.com/design/the-pac-man-dossier) |
| Defeito que virou regra | Space Invaders | [IEEE Spectrum](https://spectrum.ieee.org/space-invaders/particle-3) |
| Jogue melhor | Quina em jogo de primeira pessoa | [WPI, FDG 2024](https://web.cs.wpi.edu/~claypool/papers/peeker-fdg-24/paper.pdf). Não vale para Free Fire (terceira pessoa) |
| Quiz | Tetris, 12 peças entre barras | [Hard Drop](https://harddrop.com/wiki/Bag); [preprint](https://www.preprints.org/manuscript/202601.2206) |

- Fora o código do Celeste, as fontes foram lidas só pelos trechos da busca. Reler as páginas antes da versão final.
- O YouTube pode tirar a monetização de canal com vídeos que parecem feitos de um molde com pouca variação ([regra](https://support.google.com/youtube/answer/1311392)). Vale também para a série atual: variar abertura, estrutura e final.
- Não há dado confiável sobre duração ideal. Medir retenção, envios e comentários de um lote de 6.
- **Câmera do próprio jogo (pedido do usuário em 25/12/2026):** cada vídeo imita a visão do jogo de que fala: Counter-Strike em primeira pessoa (mira, arma, radar, vida), Mario em 8 bits de lado, Pac-Man no labirinto. O boneco com cara de 3D do motor não entra neste quadro.
- `fps.js` traça raios contra caixas com altura e corta o boneco coluna a coluna, então o ombro que aparece antes na quina sai do cálculo, não de desenho.

## Produção (25/12/2026)
- Motor em `jogos/motor/`: `mundo.js` (primeira pessoa com sombra de sol, profundidade por ponto, fuzil, painel e radar), `voz.py`, `render.cjs`, `som.py`. Um vídeo de 32 s renderiza em menos de 1 minuto.
- Ordem: `python3 motor/voz.py PASTA`, `node motor/render.cjs PASTA folha 1,5,9`, `node motor/render.cjs PASTA video`, `python3 motor/som.py PASTA`.
- As cenas são disparadas pela palavra falada (`quando('ombro')`), então mudar a voz não desalinha nada.
- Roteiros do lote 1: `jogos/roteiros.md`. O nome do canal novo não foi decidido; nenhum @ aparece no vídeo.
- Clarão de tiro na tela inteira só no primeiro tiro: piscar mais de 3 vezes por segundo pode fazer mal a quem é sensível a luz.

## Duração e monetização (conferido em 25/12/2026, por resumos de busca)
- **TikTok:** o Programa de Recompensas só paga vídeo original de **1 minuto ou mais** ([ajuda oficial](https://support.tiktok.com/pt_BR/business-and-creator/creator-rewards-program/creator-rewards-program.)). Conta: 18 anos, 10 mil seguidores e 100 mil visualizações em 30 dias (guias de terceiros; o Brasil está na lista). Dueto, costura e modo foto não contam.
- **YouTube Shorts:** nenhum mínimo de duração encontrado; máximo de 3 minutos ([ajuda oficial](https://support.google.com/youtube/answer/15424877)). Acima de 1 minuto, conteúdo com reivindicação de direito autoral é bloqueado: usar só trilha nossa.
- **YouTube em 1º/2/2027** (vários blogs citam anúncio de 10/08/2026; confirmar no Studio): entrada só por Shorts sobe de 10 para 20 milhões de visualizações em 90 dias, com mil inscritos, e o canal precisa manter 10 milhões em 90 dias para receber por Shorts.
- **Regra do quadro:** mirar 65 a 75 s, nunca menos de 62 s. Alongar com conteúdo (mais um caso, exceção, treino), nunca com enrolação. Os 182 vídeos da série passam todos de 61,5 s.
