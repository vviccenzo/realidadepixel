# Direção de cena: o que mostrar, quando cortar, quando mexer a câmera

Regras do estilo edit, escritas em 26/12/2026 depois de três reclamações sobre os vídeos: pergunta com cena aleatória, rosto do Remo sem motivo e zoom desnecessário. O `edit-kit/direcao.py` confere as marcadas com **[confere]**.

## O que estava errado no kit
- O rosto servia de tapa-buraco: entrava em toda frase que não tinha cena própria.
- A câmera dava um soco de zoom a cada ~2 s e pulsava na batida, com ou sem motivo.
- Um em cada três cortes era chicote, e todo corte tremia.
- Frase longa era cortada na metade do tempo, não na palavra em que o assunto muda.

## Regras

### 1. A imagem mostra o que a frase diz
- **[confere]** A cena precisa ter relação com uma palavra da frase. Se for escolha de propósito, escreva o motivo: `planeta(lugar)`.
- Pergunta mostra **a coisa perguntada**. "Dá pra viver de batata?" mostra a batata, não o Remo pensando.
- A resposta mostra **a prova**: o broto que nasceu, a conta que fecha.
- Lista falada aparece item por item, cada um na sua palavra (`m('cálcio')` na cena).
- Teste rápido: sem som, a sequência ainda conta a história?

### 2. Corte na palavra
- O corte entra na palavra em que o assunto muda, 0,07 s antes (`cena@palavra`).
- **[confere]** Plano com menos de 0,7 s reprova; com mais de 6,5 s, aviso.
- Mesmo assunto continua na mesma cena. Trocar de imagem sem trocar de ideia parece aleatório.
- Chicote só na troca de capítulo. O resto é corte seco.

### 3. Rosto só com emoção
- **[confere]** `rosto` precisa de motivo: `duvida`, `surpresa`, `riso` ou `serio`. No máximo dois por vídeo e nunca na abertura.
- Reação vem **depois** do que foi visto. Bom lugar: a pergunta final ao público.

### 4. Câmera parada é o normal
| Movimento | Use quando | Escreva |
|---|---|---|
| parada | quase sempre | `cena` |
| aproxima devagar | uma dúvida cresce ou um detalhe importa | `cena>` |
| afasta devagar | revelar tamanho ou quantidade | `cena<` |
| vai de um ponto a outro | a frase liga duas coisas | `cena#a>b` |
| fecha no detalhe | a frase fala daquela parte | `cena#ponto` |
| soco com tremida | o momento forte do trecho | `cena!` |

**[confere]** No máximo 5 socos por vídeo, e câmera em movimento em até um terço dos planos.

### 5. Roteiro puxado por "mas" e "por isso"
- Entre duas frases tem que caber "mas" ou "por isso". Se só cabe "e aí", a frase está sobrando ou fora de lugar.
- Comece pelo que a pessoa acha que sabe e depois quebre essa ideia.
- A fala explica o porquê; a imagem mostra o quê. Fala que só descreve a imagem é desperdício.
- Curiosidade solta que não ajuda a explicar atrapalha. Piada só se carrega a ideia.
- Pergunta aberta no começo tem resposta clara no fim.

## De onde vêm as regras

**Pesquisa de aprendizagem (evidência melhor)**
- Tirar o que não ajuda e pôr palavra e imagem juntas na hora certa melhora o aprendizado: coerência em 23 de 23 testes, contiguidade no tempo em 8 de 8. [Mayer](https://www.cambridge.org/core/books/abs/multimedia-learning/science-of-instruction-determining-what-works-in-multimedia-learning/42AFD700BB12A65BA6DCDDA833326B33)
- Detalhe interessante e irrelevante atrapalha: [58 estudos](https://news.wsu.edu/press-release/2020/03/19/seductive-details-inhibit-learning). Uma revisão de 2026, com 50 estudos, achou efeito negativo pequeno: [resumo](https://www.eurekalert.org/news-releases/1127304)
- Rosto de quem ensina: pequeno ganho em lembrar, nenhum em aplicar, e menos tempo olhando o que importa: [35 estudos](https://www.deutsche-digitale-bibliothek.de/item/PBOMPA7MBJFP5UZOZIZ5TTKBWQG7UUP3)
- Partir do erro comum das pessoas funcionou melhor que só explicar, no doutorado de Derek Muller (Veritasium): [reportagem](https://thejournal.com/articles/2015/05/05/watching-videos-does-not-necessarily-lead-to-learning.aspx)

**Prática do ofício (opinião de profissionais, não medição)**
- Emoção e história pesam mais que continuidade na hora do corte: [regra de seis de Murch](https://www.studiobinder.com/blog/walter-murch-rule-of-six/)
- O rosto ganha sentido pela imagem que veio antes: [efeito Kuleshov](https://www.studiobinder.com/blog/kuleshov-effect/)
- Câmera se move por um motivo da história: [No Film School](https://nofilmschool.com/2018/06/key-good-camera-movement-motivation), [PremiumBeat](https://www.premiumbeat.com/blog/cinematography-tip-motivated-camera-movement/)
- "Mas" e "por isso" entre as cenas: [regra de South Park em ensaio em vídeo](https://nofilmschool.com/2015/04/tony-zhou-storytelling-video-essay-f-fake-therefore-but-and-then)
- Narração não descreve o óbvio da imagem: [Videomaker](https://www.videomaker.com/article/f8/1798-narration-writing/)
- Manter o assunto perto de onde o olho já estava: [Artlist](https://artlist.io/blog/eye-trace-and-rule-of-six-editing/)

**Limites.** A maior parte foi lida em resumo de busca, não no artigo inteiro. Os estudos são de aula em vídeo, não de vídeo vertical curto. Os números das regras (0,7 s, 6,5 s, 5 socos, um terço) são escolha nossa: ajuste quando houver retenção real dos vídeos publicados.
