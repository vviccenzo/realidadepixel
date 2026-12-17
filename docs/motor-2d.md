# Como as animações são feitas (motor 2D da realidadepixel)

Este guia descreve o motor em detalhe. O código completo e funcionando está em `motor2d/`, e o episódio de exemplo é o "monstro digital" (`epd.py`).

Teste rápido, de dentro de `motor2d/`:
```bash
pip install numpy pillow scipy
python epd.py --frames 1,9.5,53.7     # salva PNGs 1080x1920 em motor2d/stills/
python epd.py 0 75.79 video           # renderiza o episódio inteiro -> video.mp4 (sem áudio)
```

---

## 1. Visão geral: um quadro é uma função do tempo

```
frame(t) -> imagem 270x480 RGB (arte) -> ampliada 4x (vizinho mais próximo) -> 1080x1920
```

- Não existe timeline de editor. **Cada quadro é calculado do zero** a partir de `t`, em segundos.
- O vídeo é um laço de `f = 0..N` que chama `frame(f/30)` e manda os bytes crus para o ffmpeg pelo stdin.
- Tudo é determinístico. A aleatoriedade usa `np.random.default_rng(int(t*15))`, então o mesmo `t` sempre gera o mesmo quadro.
- Vantagens: dá para renderizar qualquer instante isolado (`--frames`), dividir o vídeo em partes paralelas e mudar uma cena sem tocar nas outras.

Ordem de desenho dentro de `frame(t)`, sempre a mesma:
1. Descobrir a cena: `sc_at(t)` → `(t0, t1, lugar, capítulo)`. `u = t - t0` é o tempo local da cena.
2. Fundo: `BG[lugar].copy()`, pré-renderizado uma única vez, mais o balanço de câmera `np.roll(img, round(2*sin(0.4t)), 1)`.
3. `ambient(img, lugar, t)`: o que se mexe no cenário (estrelas piscando, fumaça, luzes, nuvens).
4. Bloco da cena (`if place == ...`): personagens, objetos, efeitos.
5. Watt, o mascote-medidor no canto, que dá o veredito, com humor e agulha que mudam com a cena.
6. Texto: selo de capítulo (`SEALS`) ou título e subtítulo (`LAB`), legenda com efeito de leitura e `@realidadepixel`.
7. Tremor de tela (se houver), com `np.roll` de ±2 px.
8. **Quantização** para a paleta do episódio mais a cor de destaque do capítulo (`ep.quantize`).
9. Registro das caixas de texto e de ocupação para a checagem automática.

## 2. Tela, áreas seguras e coordenadas

- A arte tem 270x480 (`AW, AH`), e 1 px de arte vira 4x4 no vídeo.
- **Zona segura:** x 30–240, y 67–312. Texto e coisas importantes ficam só aqui.
- **Coluna direita** (x > 225 e y > 210) fica livre: é onde o Reels e o TikTok põem os botões.
- **Faixa de baixo** (y > 312) é coberta pela interface do app. Só cenário.
- **Chão:** `GROUND = 262`. Os personagens são posicionados pelo pé: o motor acha a última linha opaca do sprite e encosta no chão.
- **Título:** começa em y 82 e precisa terminar até y 146 (`assert`). Fica no máximo em 2 linhas, em escala 3 se couber numa linha, senão escala 2.
- **Legenda:** caixa a partir de y 274, com 178 px de largura, centralizada.
- **Letras** com no mínimo escala 2 (12 px de altura na arte, cerca de 48 px no vídeo), e no máximo 7 palavras por tela.

## 3. Personagens: modelos 3D de formas matemáticas (SDF), renderizados em pixel

O arquivo central é `rig.py`.

### 3.1 Esqueleto
`skeleton(P)` transforma uma **pose** (dicionário) em posições de juntas 3D:
- Raiz, pélvis, peito, pescoço e cabeça. Ombro → cotovelo → pulso nos braços `L`/`R`; quadril → joelho → tornozelo nas pernas.
- Comprimentos fixos: braço 15,5 + 12,5; coxa 24,5; canela 23. A pélvis fica 55 unidades acima da raiz.
- Rotações em cadeia: `Rpel` → `Rch` (peito) → `Rhd` (cabeça). Cada uma é `roty·rotz·rotx` dos ângulos da pose.
- **Pé no chão automático:** se `ground=True` (padrão), o esqueleto é calculado uma vez, o tornozelo mais baixo é encontrado e a raiz sobe ou desce para encostá-lo. Por isso um agachamento não afunda o personagem no chão.

A pose padrão é `POSE0`. Todos os ângulos estão em radianos:

| chave | significado |
|---|---|
| `pel`, `chest`, `head` | `(inclinação frente/trás, giro, inclinação lateral)` |
| `armL/armR` | `(balanço para a frente, abertura lateral, dobra do cotovelo ≥ 0,15)` |
| `legL/legR` | `(balanço para a frente, abertura, dobra do joelho ≥ 0,1)` |
| `footL/footR` | inclinação do pé |
| `hips_y` | sobe ou desce o quadril (respiração, agachar) |
| `blink`, `eyes` | piscar; deslocamento do olhar |
| `cape`, `glow`, `hand` | extras de alguns personagens |

Crie poses com `P(**k)`, que copia `POSE0` e troca só as chaves passadas. As poses-chave de referência ficam em `poses.KEY`: `PARADO`, `PASSO`, `ANTECIPAÇÃO`, `AÇÃO`, `ACOMODAÇÃO` e `ESQUIVA`.

### 3.2 Corpo: lista de (material, função de distância)
Um **builder** recebe a pose e devolve `(L, J)`:
- `L` é uma lista de `(nome_do_material, f)`, em que `f(p)` devolve a distância com sinal de cada ponto `p` (N×3) até a superfície da peça.
- `J` são as juntas.
- Primitivas: `sd_capsule(p, a, b, ra, rb)` para membros afinando, `sd_ell(p, c, raios, R)` para elipsoides (cabeça, músculos), `sd_box(p, c, meia_medida, raio_canto, R)` para blocos arredondados.
- União: o renderizador escolhe a peça mais próxima (mínimo).
- Furos (capuz, boca): `np.maximum(a, -b)`.
- Escala local, como a cabeça maior do Remo: `_scaled(f, centro, s)` em `remo2.py`.
- **Cuidado com lambdas em laço:** capture as variáveis como argumento padrão (`lambda p, a=J['hpL'], b=J['knL']: ...`). Sem isso, todas as peças pegam o último valor do laço. Esse bug já aconteceu.

Builders prontos:
- `remo2.remo_canon()`: o Remo oficial (variante D).
- `digi.remo_st1` e `remo_st2`: estágios de transformação.
- `aliens*.py`: criaturas.
- `rig.merchant`, `jerboa` etc.: exemplos antigos.

Para criar um personagem, parta de `rig.parts(P)`, troque materiais, remova peças e acrescente as novas.

### 3.3 Materiais: 4 tons cada
`rig.MAT[nome]` guarda 4 cores, da sombra (fria) à luz (quente). Para registrar um material novo:
```python
aliens._m('escama', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
```
Use só cores da paleta do episódio; qualquer outra é forçada para a cor mais próxima na quantização.

### 3.4 Renderizador (`rig.render`)
- Projeção **ortográfica**. `yaw` gira o personagem: 0 é de frente, π/2 é perfil. O padrão das cenas é `YAW = π/2·0,62`, um 3/4.
- **Sphere tracing:** para cada pixel, o raio anda de z = 60 para trás, pela distância mínima até a superfície, em até 80 passos, até chegar a menos de `0,12/scale`.
- A normal é calculada por diferenças finitas (e = 0,35). A luz fixa é `LIGHT = (-0,55, 0,62, 0,56)`, vinda do alto à esquerda, de frente.
- **Toon em 4 tons:** `tom = floor((lam·0,5+0,5)·4,2 − 0,35)`, limitado a 0–3. Bordas viradas para o lado (`n.z < 0,35`) e iluminadas recebem o tom 3, que funciona como rim light.
- **Linhas internas:** onde a profundidade salta mais de 3,5 entre pixels vizinhos, o pixel da frente recebe o tom mais escuro do material, só no lado da sombra.
- **Contorno escuro só no lado da sombra.** O lado iluminado fica sem contorno. Isso dá volume sem parecer recortado.
- Retorna uma imagem RGBA e `info`, a posição 2D de cada junta (por exemplo `info['wrL']`, o pulso esquerdo), usada para ancorar efeitos.

### 3.5 Cache de sprites e 12 fps
- `sprite(build, pose, scale, yaw)` guarda o resultado num dicionário. A chave é `build.__name__` mais a pose serializada.
- **Cada builder precisa ter nome único**; o `remo2.make` já cuida disso.
- O vídeo roda a 30 fps, mas **os personagens animam a 12 fps**. `keyp` e `q12(t)` arredondam o tempo para múltiplos de 1/12, então de 2 a 3 quadros de vídeo seguidos reutilizam o mesmo sprite do cache. Isso dá o "ritmo de desenho animado" e deixa o render rápido.
- Objetos que se movem (efeitos, câmera, partículas) andam a 30 fps.

### 3.6 Colocar o personagem na cena (`put`)
```python
inf, bbox = put(img, REMO, pose, x, ground=GROUND, flip=False, scale=0.8, rot=0, shadow=True, sq=1.0)
```
- `x` é o centro horizontal. O pé encosta em `ground`.
- **Sombra projetada:** cada pixel opaco é copiado em `ink`, deslocado `0,55·altura` para a direita e achatado para `0,22`. Fica só perto do chão.
- `sq`: estica ou achata na vertical (squash and stretch), mantendo a base.
- `rot`: gira 90°, para personagem deitado.
- No lado direito, um pixel sim, um não, recebe uma borda clara que separa o personagem do fundo.
- Retorna a posição das juntas na tela e a caixa ocupada. Coloque a caixa em `occ` com `O(put(...))` para a checagem de colisão.

## 4. Animação: como dar vida

### 4.1 Poses-chave e interpolação
```python
p = keyp([(0, IDLE), (0.3, ANTECIPA), (0.6, ACAO), (1.4, ACAO), (1.8, IDLE)], u)
```
- `keyp` amostra a 12 fps, acha o par de chaves e mistura com `mixp(a, b, ease(u))`. Números e tuplas são interpolados; valores booleanos trocam na metade.
- `ease` é smoothstep e `eout` (sai rápido) serve para impactos, ambos em `ep.py`. Para quedas, use `px.ein`.
- Para trocar de pose sem salto: `mixp(pose_atual, pose_nova, ease((u - t_ini)/0.3))`.

### 4.2 Ações prontas (`pose_for(acao, u, t)`)
`idle`, `look` (vira a cabeça), `lookup`, `shrug` (dá de ombros), `flex` (mostra o músculo, com antecipação), `pull`, `recoil` (leva um susto ou um golpe), `blind` (tateia), `strain` (faz força), `walk` (ciclo de 0,8 s alternando PASSO e o espelho) e `hop`.

### 4.3 Regras que evitam animação morta (aprendidas com erro)
- **Nada parado por mais de 1,5 s.** O mínimo é `breathe(pose, t)`: alterna 2 quadros de respiração a cada 0,5 s e pisca por 2/12 s a cada 3,1 s.
- **Nunca "pose travada que vira mistura":** toda ação segue antecipação → ação → segurar → acomodação. Exemplo: `flex`.
- O personagem **não se ajoelha nem se abaixa sem motivo**, e não atravessa objetos. Confira nos stills.
- **Câmera viva:** o fundo balança ±2 px.
- O Watt e o cenário têm movimento próprio: flutuar com `sin(t*4)` e `ambient()`.
- **Impacto:** 1 quadro de clarão (`flash`) e tremor `np.roll(img, ±2, 0)` em quadros alternados por cerca de 0,25 s.
- **Cada cena num lugar diferente**, com fundo próprio.

### 4.4 Sequência de transformação (padrão da série)
Exemplo real, a cena `telhado` em `epd.py`:

| u (s) | o que acontece |
|---|---|
| 0 – 1,6 | Remo segurando o aparelho, respirando (`breathe(HOLD)`) |
| 1,6 – 2,45 | ergue o braço (`mixp` para `UP`); um disco de luz cresce no pulso (`info['wrL']`); 1 quadro de clarão no fim |
| 2,45 – 3,65 | **meio caminho** (`remo_st1`), pose `flex`, faíscas (`sparkles`) |
| 3,65 – 4,95 | **forma completa** (`remo_st2`, escala 0,72), braço animado por `sin`, mais faíscas |
| 4,95 – 5,8 | **falha:** alterna forma completa, meio e humano a 20 Hz, com `glitch_rows` (faixas deslocadas) |
| 5,8 em diante | Remo humano dá de ombros, com fumaça saindo da mão |

O Watt muda de humor junto: `wow` durante a transformação e `squint` na falha.

### 4.5 Efeitos 2D desenhados direto (`ep.py`, `epd.py`)
- Primitivas: `rect`, `line`, `disc` (círculo com contorno), `blit` (cola RGBA).
- Efeitos: `sparkles`, `smoke`, `glitch_rows`, e ícones como `heart_icon`, `padlock`, `battery`, `stamp_x` e `qmark`.
- Números e placares: retângulo `ink` com borda, texto em escala 2, e ✓ ou ✗ desenhados com 2 `line` de espessura 3.

## 5. Cenários
- Cada lugar tem um `build_<lugar>()` que monta **uma vez** uma imagem 270x480: céu em faixas (`bands`), silhuetas, chão (`floor`) e objetos fixos.
- O que se mexe vai em `ambient(img, lugar, t)`: estrelas que piscam com `(t*k + j) % 1`, luzes, partículas.
- Estilo: céu em 3 a 5 faixas de cor da paleta, horizonte com silhuetas, chão a partir de cerca de y 250.

## 6. Texto e legenda
- Fonte bitmap em `font.json`: tem acentos do português, mas não tem `$ ♪ ≈ ✓`: escreva por extenso. Use `ep.text(img, s, x, y, cor, escala)` e `tw(s, escala)` para medir a largura.
- `title(img, principal, cor, sub)`: centralizado entre x 30 e 225.
- `LAB = [(t0, t1, título, sub, 'acc'|'white')]` controla o que aparece em cada momento.
- `SEALS = {t: '1 NOME DO CAPÍTULO'}` mostra um selo colorido por 1,2 s na abertura de cada capítulo.
- Legenda (`subtitles`): lê `words.json`. As regras estão no README da voz.
- Toda caixa de texto vai para `ep.BOXES`, usada na checagem.

## 7. Cor: paleta fechada + destaque por capítulo
- `epsm.COLS` tem cerca de 22 cores fixas (tinta, roxos, azuis, cinzas, pele, marrons, fogo, branco) e vira `ep.BASE`.
- `ACCS = {capítulo: cor}` define a cor de destaque de cada capítulo (gancho âmbar, capítulo 1 verde, capítulo 2 rosa...).
- `ep.quantize(img, destaque)` monta, uma vez por destaque, uma tabela 32x32x32 que leva qualquer RGB para a cor mais próxima da paleta, e aplica a todos os pixels.
- Resultado: tudo, inclusive o 3D, fica com cara de pixel art de paleta limitada.

## 8. Linha do tempo de um episódio
Arquivos de dados no topo do script do episódio (`epd.py`):
- `scenes.json`: início de cada cena, gerado pela voz ou por `gen_words.py`.
- `SC = [(início, fim, lugar, capítulo)]`.
- `LAB`, `SEALS` e `NEEDLE` (a agulha do Watt, de 0 = impossível a 1 = fácil, que muda a cada descoberta).
- **Use tempos relativos ao início da cena** (`ST['cena'] + 1.2`). Assim, quando a voz muda, tudo acompanha. Tempos absolutos, como `52.3`, quebram ao trocar o áudio.

Estrutura de roteiro em cenas:
1. **Gancho**: a pergunta, com ação já no quadro 0. O Remo é apresentado como cobaia, e o Watt aparece em menos de 3 s.
2. Cada cena: um fato real com **um número surpresa**, depois "E no humano?" com uma resposta variada.
3. **Tentativa de transformação**: humano → meio caminho → forma completa → falha.
4. **Placar** (✓/✗ por item).
5. **Piada e loop** ("A não ser que...").

## 9. Render, checagem e entrega
```bash
python epd.py --frames 0,3,12.5          # stills para revisar antes do render completo
python epd.py 0 40 partA & python epd.py 40 75.79 partB; wait   # partes em paralelo
printf "file 'partA.mp4'\nfile 'partB.mp4'\n" > l.txt
ffmpeg -f concat -safe 0 -i l.txt -c copy video.mp4
python checks.py                          # lê partA.pkl + partB.pkl
ffmpeg -i video.mp4 -vf "fps=1/2,scale=270:480,tile=6x4" -frames:v 1 contato.png   # folha de contato
```
- Encode: H.264 a 12 Mbps CBR (`nal-hrd=cbr`), 30 fps, yuv420p, `scale=1080:1920:flags=neighbor`. Cada parte é gravada como `.tmp.mp4` e renomeada só se o ffmpeg terminar sem erro.
- `checks.py` acusa texto fora da zona segura, texto na coluna direita e texto sobre personagem ou sobre outro texto. **Entregue só com 0 / 0 / 0.**
- Olhe os stills e a folha de contato de verdade: enquadramento, texto legível, personagem atravessando objeto, cena parada.
- Trilha: `musica2.build(...)` e `som2.build(...)` (veja `trilha_exemplo.py`). Depois, `voz.py mix` e `voz.py mux`.
- Capa: um quadro marcante do gancho, com o título grande.

## 10. Erros já cometidos (não repetir)
- Lambda em laço capturando a variável errada: use argumentos padrão.
- Caixa de ocupação usando o tamanho do canvas do sprite em vez da área opaca, o que gerava colisões falsas.
- Título colidindo com personagem grande: limite a escala do personagem ou mova-o para baixo.
- Personagem que cresce e invade o título: limite o crescimento.
- Texto em escala 1 (pequeno demais): o mínimo é escala 2.
- Legenda quebrando no meio da frase: termine frases com pontuação no roteiro.
- Builders com o mesmo `__name__` trocam de sprite entre si por causa do cache.
- Nenhum nome, símbolo ou design de franquia: todos os designs são originais.
